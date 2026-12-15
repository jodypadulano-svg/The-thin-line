#!/usr/bin/env bash
## Lancia lint e test di Ren'Py senza aspettare la chiusura.
## Su questa macchina Ren'Py finisce i test in pochi secondi ma poi non esce:
## qui si legge l'output e si chiude il processo appena compare «Status:».
##
## Uso (dalla cartella del gioco):
##   tools/test.sh                      mostra l'uso, non lancia test
##   tools/test.sh segreto              solo il bivio del giorno 2
##   tools/test.sh --completo           tutto, a chiusura episodio: Ep. I, II, III e gioco_completo (~10 min)
##   tools/test.sh --ep2                i giorni 14-28 e la partita intera dell'Episodio 2
##   tools/test.sh --ep3                i giorni dal 29 in poi
##   tools/test.sh --modificati         lint + solo le suite dei file non ancora committati
##   tools/test.sh --elenco             dice che cosa lancerebbe --modificati, senza lanciarlo
## Con BASE=<commit> --modificati e --elenco confrontano con quel commit invece dell'ultimo.
##   tools/test.sh lint                 solo il lint
## Variabile RENPY per un SDK diverso. Esce con 1 se qualcosa fallisce.

RENPY="${RENPY:-/c/Users/Jody/RenPy/renpy-8.5.3-sdk/renpy.exe}"
cd "$(dirname "$0")/.." || exit 1

if [ $# -eq 0 ] || [ "$1" = "--help" ]; then
    echo "Uso: tools/test.sh <suite> [altre suite] | lint | --completo | --ep2 | --ep3 | --modificati | --elenco"
    echo "Esempio di verifica mirata: tools/test.sh segreto"
    exit 0
fi

## Suite dell'Episodio 2, un giorno ciascuna.
EP2="giorno14 giorno15 giorno16 giorno17 giorno18 giorno19 giorno20 giorno21 giorno22 giorno23 giorno24 giorno25 giorno26 giorno27 giorno28 ep2_teaser darius_domenica howard_faccende howard_faccende_flusso"

## Tutte le suite di un file di test.
suite_di() { grep -oE '^testsuite [a-z0-9_]+' "$1" 2>/dev/null | cut -d' ' -f2; }

## Suite dell'Episodio 3: i file di test dal giorno 29 in poi, anche quelli futuri.
EP3=""
ULTIMO=""
for f in game/test/test_giorno[0-9][0-9].rpy; do
    n=$(echo "$f" | sed -E 's/.*giorno([0-9][0-9]).*/\1/')
    [ "$n" -ge 29 ] && EP3="$EP3 $(suite_di "$f" | tr '\n' ' ')" && ULTIMO="giorno$n"
done

if [ "$1" = "--completo" ] && [ $# -eq 1 ]; then
    ## Chiusura di un episodio: anche le partite intere dell'Ep. II e del gioco di fila.
    set -- lint episodio1 debug_salta telefono telefono_casa $EP2 $EP3 episodio2 gioco_completo
elif [ "$1" = "--ep2" ] && [ $# -eq 1 ]; then
    set -- $EP2 episodio2
elif [ "$1" = "--ep3" ] && [ $# -eq 1 ]; then
    set -- $EP3
elif { [ "$1" = "--modificati" ] || [ "$1" = "--elenco" ]; } && [ $# -eq 1 ]; then
    ## Solo le suite toccate dai file cambiati dall'ultimo commit (modifiche e file nuovi).
    ## Immagini e audio da soli: basta il lint. L'Episodio 1 intero si rigioca solo se cambiano i suoi
    ## file, o con --completo (Jody, 10/12).
    scelte="lint"
    aggiungi() { for x in "$@"; do case " $scelte " in *" $x "*) ;; *) scelte="$scelte $x";; esac; done; }
    for f in $( { git diff --name-only "${BASE:-HEAD}"; git ls-files --others --exclude-standard game; } | sort -u ); do
        case "$f" in
            game/core/debug.rpy)
                aggiungi $ULTIMO ;;
            game/core/telefono*)
                aggiungi telefono telefono_casa $EP3 ;;
            game/core/*|game/script.rpy|game/screens.rpy|game/options.rpy|game/gui.rpy|game/libs/*)
                aggiungi telefono telefono_casa $EP2 $EP3 ;;
            game/episodio1/*|game/test/checkpoint*)
                aggiungi episodio1 debug_salta ;;
            game/test/test_episodio1.rpy)
                aggiungi episodio1 debug_salta telefono ;;
            game/test/test_episodio2.rpy)
                aggiungi episodio2 ;;
            game/episodio[23]/ep[23]_giorno[0-9][0-9]*.rpy)
                n=$(echo "$f" | sed -E 's/.*giorno([0-9][0-9]).*/\1/')
                trovate="$(suite_di "game/test/test_giorno$n.rpy")"
                if [ -n "$trovate" ]; then aggiungi $trovate; else echo "(giorno $n: nessuna suite, solo lint)"; fi ;;
            game/episodio2/ep2_teaser.rpy) aggiungi ep2_teaser ;;
            game/episodio2/*) aggiungi $EP2 ;;
            game/episodio3/*) aggiungi $EP3 ;;
            game/percorsi/inchiesta*)
                aggiungi giorno23 giorno24 giorno25 giorno26 $EP3 ;;
            game/percorsi/howard*) aggiungi howard_faccende howard_faccende_flusso $EP3 ;;
            game/percorsi/barbara*) aggiungi barbara_convocazioni $EP2 $EP3 ;;
            game/percorsi/*|game/nsfw/*) aggiungi $EP2 $EP3 ;;
            game/test/test_*.rpy) aggiungi $(suite_di "$f") ;;
        esac
    done
    echo "Suite scelte: $scelte"
    [ "$1" = "--elenco" ] && exit 0
    set -- $scelte
fi

esito=0
log="$(mktemp)"

for suite in "$@"; do
    if [ "$suite" = "lint" ]; then
        echo "=== lint"
        ## Il lint di 8.5.3 si blocca sulle testsuite: game/test esce durante il lint e poi rientra.
        parcheggio="$(mktemp -d)"
        mv game/test "$parcheggio/" && trap 'mv "$parcheggio/test" game/ 2>/dev/null' EXIT
        "$RENPY" . lint > "$log" 2>&1
        uscita=$?
        mv "$parcheggio/test" game/ && trap - EXIT
        rmdir "$parcheggio" 2>/dev/null
        ## Gli errori di sintassi arrivano come «File "game/…", line N:» e Ren'Py esce con 1:
        ## prima non venivano visti e il lint diceva «pulito» (14/12/2026).
        if grep -q -E '^game/.*:[0-9]+ |^File "game/' "$log" || [ "$uscita" -ne 0 ]; then
            grep -E -A2 '^game/.*:[0-9]+ |^File "game/' "$log" || tail -20 "$log"
            esito=1
        else
            echo "pulito"
        fi
        continue
    fi

    echo "=== $suite"
    inizio=$SECONDS
    "$RENPY" . test "$suite" > "$log" 2>&1 &
    pid=$!
    winpid="$(cat /proc/$pid/winpid 2>/dev/null)"
    ## Aspetta il riepilogo (o la fine del processo), al massimo 30 minuti (gioco_completo).
    while kill -0 "$pid" 2>/dev/null && ! grep -q "Status:" "$log"; do
        if [ $((SECONDS - inizio)) -gt 1800 ]; then
            echo "TIMEOUT dopo 30 minuti"
            esito=1
            break
        fi
        sleep 1
    done
    ## Lascia scrivere le ultime righe, poi chiudi Ren'Py.
    sleep 1
    if kill -0 "$pid" 2>/dev/null; then
        [ -n "$winpid" ] && taskkill //F //PID "$winpid" > /dev/null 2>&1
        kill "$pid" 2>/dev/null
    fi
    wait "$pid" 2>/dev/null
    grep -E "\[rpytest\] (Test cases|Status)|FAILED|Error|Traceback" "$log" | head -20
    ## Script che non si carica: niente «Status:», si mostra l'errore invece di tacere.
    if ! grep -q "Status:" "$log"; then
        grep -E -A2 '^File "game/' "$log" | head -12
        echo "NESSUN ESITO: Ren'Py non ha eseguito la suite"
    fi
    grep -q "Status: PASSED" "$log" || esito=1
    echo "($((SECONDS - inizio)) s)"
done

rm -f "$log"
exit $esito
