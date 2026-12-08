#!/usr/bin/env bash
## Controlli di fine lotto in un solo comando, con un'uscita breve: «ok» oppure solo gli errori.
## Continuity (check.py e unittest), poi lint e test Ren'Py delle suite dei file modificati.
##
## Uso (dalla cartella del gioco):
##   tools/prima_del_commit.sh                  continuity + tools/test.sh --modificati
##   tools/prima_del_commit.sh --completo       continuity + tools/test.sh --completo (chiusura episodio)
##   tools/prima_del_commit.sh lint giorno29    continuity + le suite indicate
## Esce con 1 se qualcosa fallisce. Non fa il commit.

cd "$(dirname "$0")/.." || exit 1
[ $# -eq 0 ] && set -- --modificati

esito=0
log="$(mktemp)"
trap 'rm -f "$log"' EXIT

## passo <nome> <comando...>: una riga se va bene, le ultime righe dell'output se fallisce.
passo() {
    local nome="$1"; shift
    local inizio=$SECONDS
    printf '%-24s ' "$nome"
    if "$@" > "$log" 2>&1; then
        echo "ok ($((SECONDS - inizio)) s)"
    else
        echo "ERRORE ($((SECONDS - inizio)) s)"
        grep -v "LF will be replaced by CRLF" "$log" | tail -25 | sed 's/^/    /'
        esito=1
    fi
}

passo "continuity check" python tools/continuity/check.py --base main
grep -E "^(REVIEW|ERROR)" "$log" | head -10 | sed 's/^/    /'
passo "continuity unittest" python -m unittest discover -s tools/continuity -p "test_*.py" -q
passo "Ren'Py ($*)" bash tools/test.sh "$@"
## Le suite passate in una riga, anche quando tutto va bene.
grep -E "^=== " "$log" | sed 's/^=== //' | tr '\n' ' ' | sed 's/^/    suite: /; s/ $/\n/'

if [ $esito -eq 0 ]; then echo "TUTTO OK"; else echo "CI SONO ERRORI"; fi
exit $esito
