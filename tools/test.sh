#!/usr/bin/env bash
## Lancia lint e test di Ren'Py senza aspettare la chiusura.
## Su questa macchina Ren'Py finisce i test in pochi secondi ma poi non esce:
## qui si legge l'output e si chiude il processo appena compare «Status:».
##
## Uso (dalla cartella del gioco):
##   tools/test.sh                      mostra l'uso, non lancia test
##   tools/test.sh segreto              solo il bivio del giorno 2
##   tools/test.sh --completo           tutto, a chiusura episodio: Ep. I, Ep. II e gioco_completo (~10 min)
##   tools/test.sh --ep2                i giorni 14-28 e la partita intera dell'Episodio 2
##   tools/test.sh --modificati         lint + solo le suite dei file non ancora committati
##   tools/test.sh lint                 solo il lint
## Variabile RENPY per un SDK diverso. Esce con 1 se qualcosa fallisce.

RENPY="${RENPY:-/c/Users/Jody/RenPy/renpy-8.5.3-sdk/renpy.exe}"
cd "$(dirname "$0")/.." || exit 1

if [ $# -eq 0 ] || [ "$1" = "--help" ]; then
    echo "Uso: tools/test.sh <suite> [altre suite] | lint | --completo | --ep2 | --modificati"
    echo "Esempio di verifica mirata: tools/test.sh segreto"
    exit 0
fi

## Suite dell'Episodio 2, un giorno ciascuna.
EP2="giorno14 giorno15 giorno16 giorno17 giorno18 giorno19 giorno20 giorno21 giorno22 giorno23 giorno24 giorno25 giorno26 giorno27 giorno28 ep2_teaser darius_domenica howard_faccende howard_faccende_flusso"

if [ "$1" = "--completo" ] && [ $# -eq 1 ]; then
    ## Chiusura di un episodio: anche le partite intere dell'Ep. II e del gioco di fila.
    set -- lint episodio1 debug_salta telefono $EP2 episodio2 gioco_completo
elif [ "$1" = "--ep2" ] && [ $# -eq 1 ]; then
    set -- $EP2 episodio2
elif [ "$1" = "--modificati" ] && [ $# -eq 1 ]; then
    ## Solo le suite toccate dai file cambiati dall'ultimo commit (modifiche e file nuovi).
    ## Immagini e audio da soli: basta il lint. core/, script, schermate: tutto.
    scelte="lint"
    aggiungi() { for x in "$@"; do case " $scelte " in *" $x "*) ;; *) scelte="$scelte $x";; esac; done; }
    for f in $( { git diff --name-only HEAD; git ls-files --others --exclude-standard game; } | sort -u ); do
        case "$f" in
            game/core/*|game/script.rpy|game/screens.rpy|game/options.rpy|game/gui.rpy|game/libs/*)
                aggiungi episodio1 debug_salta telefono $EP2 ;;
            game/episodio1/*|game/test/test_episodio1.rpy|game/test/checkpoint*)
                aggiungi episodio1 debug_salta ;;
            game/episodio2/ep2_giorno[0-9][0-9]*.rpy|game/test/test_giorno[0-9][0-9].rpy)
                n=$(echo "$f" | sed -E 's/.*giorno([0-9][0-9]).*/\1/')
                case " $EP2 " in *" giorno$n "*) aggiungi "giorno$n";; *) echo "(giorno $n: nessuna suite, solo lint)";; esac ;;
            game/episodio2/ep2_teaser.rpy|game/test/test_ep2_teaser.rpy) aggiungi ep2_teaser ;;
            game/episodio2/*) aggiungi $EP2 ;;
            game/percorsi/howard*|game/test/test_howard*) aggiungi howard_faccende howard_faccende_flusso ;;
            game/percorsi/*|game/nsfw/*) aggiungi $EP2 ;;
            game/test/test_*.rpy) aggiungi "$(grep -m1 -oE '^testsuite [a-z0-9_]+' "$f" | cut -d' ' -f2)" ;;
        esac
    done
    echo "Suite scelte: $scelte"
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
        mv "$parcheggio/test" game/ && trap - EXIT
        rmdir "$parcheggio" 2>/dev/null
        if grep -q -E "^game/.*:[0-9]+ " "$log"; then
            grep -E "^game/.*:[0-9]+ " "$log"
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
    grep -q "Status: PASSED" "$log" || esito=1
    echo "($((SECONDS - inizio)) s)"
done

rm -f "$log"
exit $esito
