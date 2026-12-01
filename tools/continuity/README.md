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

