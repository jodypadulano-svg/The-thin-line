# Continuity Engine — protocollo obbligatorio

Prima di modificare scene o telefono: leggere vademecum, decisioni, registro narrativo e telefonico, e ledger.json. Individuare i bivi in ingresso, gli eventi già avvenuti, le conoscenze di ogni personaggio, la data/ora, gli appuntamenti, il guardaroba e le CG. Distinguere fatti obbligatori, condizionali e non avvenuti. Non inventare raccordi senza approvazione.

Dopo la modifica aggiornare il ledger (dipendenze e fatti con condizione, produttore, consumatori, fonte). Le voci iniziali sono un indice incompleto, non certificazione di continuità. Aggiungere i nuovi giorni e file. Per ogni chat verificare prerequisiti, prima disponibilità, scadenza, ripresa, fascia oraria e storico. Per file generati controllare e aggiornare anche il sorgente in tools/telefono e rigenerare secondo le istruzioni del generatore; non sovrascrivere alla cieca le correzioni esistenti.

Eseguire da root:
    python tools/continuity/check.py --base main
    python -m unittest discover -s tools/continuity -p "test_*.py"

Leggere gli avvisi: non sono automaticamente bug. Controllare le dipendenze in uscita anche se non elencate (indice iniziale incompleto). Aggiungere una sentinella o un test comportamentale per ogni errore corretto. Non rimuovere sentinelle per far passare il controllo: documentare la modifica canonica autorizzata. I test Ren'Py restano necessari e seguono le regole di lavoro concordate. Segnalare i test non eseguiti.

I controlli automatici non provano raggiungibilità, correttezza semantica, coerenza visiva o psicologica. Le sentinelle confrontano righe esatte con il commit di riferimento, quindi una parafrasi può eluderle. I flag senza scrittura letterale sono avvisi perché possono essere scritti dinamicamente. Il repository deve avere la storia Git del commit di riferimento.

Registri di partenza: docs/revisione-narrativa.md e docs/revisione-incongruenze-telefono.md. La CI non blocca un merge senza protezione del ramo configurata.

## Controlli statici (01/12/2026)
`check.py` segnala come ERROR anche: «Josh» scritto a mano in una stringa visibile (usare `[nome_compagno]`); chat con `orario=` che nessuna `telefono_minuti_sessione` copre; intestazioni `vai()` con un giorno della settimana diverso da quello del giorno; frasi vietate dal canone elencate in `canone_vietato.txt` (una regex per riga, `regex | motivo`). Ogni correzione di canone aggiunge una riga a quel file.


## Grafo automatico (02/12/2026)
Il controllo `check.py` rigenera anche i grafi da tutti i file Ren'Py di gioco (esclusi test e traduzioni), senza modificare il codice narrativo. Per generare solo il grafo, dalla root:

    python tools/continuity/genera_grafo.py --root .

Aprire `docs/grafo_generato/README.md`: indice per giornata e per file condiviso, diagrammi Mermaid per label, `grafo.json` per analisi successive e `avvisi.txt` per i costrutti da verificare. I report sono locali e non versionati: rigenerarli dopo ogni lotto. Il vecchio `docs/grafo.md` rimane archivio narrativo, non fonte aggiornata dei bivi. I grafi sono statici: non risolvono i prerequisiti né simulano il telefono o le schermate; non dimostrano raggiungibilità né massimi reali delle statistiche. Gli avvisi sono informativi.

## Simulatore sperimentale delle scelte (02/12/2026)
Primo motore di esplorazione, separato dal controllo ordinario (per non rallentarlo). Usa lo stesso parser delle label del grafo e conserva stati, requisiti, chiamate/ritorni, flag e traccia delle scelte; deduplica stati identici. I risultati non sono una certificazione di raggiungibilita Ren'Py. I costrutti non modellati interrompono quel ramo, senza attribuirgli un punteggio inventato. Non vengono eseguiti Python arbitrario o funzioni Ren'Py.

Esempio di esecuzione dalla root:

    python tools/continuity/simulatore.py --entry ep1_d1 --until-day 1 --output docs/grafo_generato/simulazione-g1.json
    python tools/continuity/simulatore.py --until-day 25 --output docs/grafo_generato/simulazione-normale.json
    python tools/continuity/simulatore.py --until-day 25 --secrets --output docs/grafo_generato/simulazione-segreti.json

Exit 2 significa esplorazione incompleta: consultare blockers, pending e parser_warnings. Il limite --max-states e' configurabile. I massimi si riferiscono esclusivamente agli stati arrivati al termine o al confine richiesto e sono accompagnati dalle scelte. Non utilizzare i massimi parziali per tarare soglie definitive. Le prove automatiche includono bivi incompatibili, requisiti, segreto, call/return, budget, costrutti ignoti e giorno 1 reale. Da completare: telefono, eventi casuali, helper dinamici, schermate, parametri generici, fine label implicite, semantica completa dei menu/rollback, confronto con Ren'Py e verifica dei default complessi. Non modificare la trama per adattarla al simulatore.
