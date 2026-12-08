#!/usr/bin/env bash
## Dist in un solo comando: controlli, dist leggera, verifica dei pacchetti.
##   1. tools/prima_del_commit.sh (continuity, lint, test): se fallisce, niente dist
##   2. python tools/dist_leggera.py: copia, comprime, costruisce win/linux/mac in dist/<versione>
##      e controlla che nei pacchetti non ci sia niente di escluso (ESCLUDI_* nello script, oggi i giorni 29 e 30)
##
## Uso (dalla cartella del gioco):
##   tools/prepara_dist.sh                 test delle suite modificate (--modificati)
##   tools/prepara_dist.sh --completo      tutti i test, per la chiusura di un episodio
##   tools/prepara_dist.sh --senza-test    solo la dist, se i controlli sono appena passati
## Esce con 1 se qualcosa fallisce.

cd "$(dirname "$0")/.." || exit 1

if [ "$1" = "--senza-test" ]; then
    echo "Controlli saltati (--senza-test)."
else
    bash tools/prima_del_commit.sh "$@" || { echo "Dist non costruita: prima sistemare gli errori."; exit 1; }
fi

echo "=== dist leggera $(grep -m1 '^define config.version' game/options.rpy | cut -d'"' -f2)"
inizio=$SECONDS
python tools/dist_leggera.py || { echo "DIST FALLITA"; exit 1; }
echo "DIST PRONTA ($(( (SECONDS - inizio) / 60 )) min)"
