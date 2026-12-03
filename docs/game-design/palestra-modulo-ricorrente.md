# Palestra — modulo ricorrente dal giorno 29

Decisione approvata dall'autore il 03/12/2026. Regola generale di game design, non scena di Jessica. Da implementare.

Ogni volta che Sara sceglie di andare in palestra dal giorno 29 in poi, la sessione usa un modulo riutilizzabile, articolato in:

- Allenamento generico, con conteggio della sessione effettiva.
- Un evento quotidiano generico a ogni visita, selezionato fra eventi compatibili con lo stato della storia: deve far percepire la palestra come un luogo vivo. Non deve necessariamente coinvolgere Simon o Joanie.
- Possibilità di allenamento in coppia con Simon se l'intesa è sufficiente. Se il primo allenamento non è ancora avvenuto, mantenere le condizioni già approvate (almeno 8 sessioni e Interest Simon almeno 25); recuperare la prima occasione quando raggiunte le condizioni. Il montaggio del primo allenamento resta unico.
- Se Sara si è già allenata in coppia con Simon, prevedere un nuovo evento che continui la progressione di quella relazione durante le successive occasioni di allenamento insieme, senza ripetere automaticamente il primo evento.

La regola si applica a tutte le visite future, non soltanto al giorno 29. Allenamento generico, evento quotidiano e sviluppo con Simon sono componenti distinte, non tre alternative obbligatorie. Le probabilità, le soglie per gli sviluppi successivi, il contenuto del pool casuale e la gestione degli eventi già visti restano da definire. Nessuna modifica al codice con questa nota.

Riferimento: [giorno 25](../narrative/giorno25-scheda-2026-12-01.md).

## Primo evento quotidiano — giorno 29 (approvato)

Tutti i tapis roulant sono occupati. Sara può aspettare che se ne liberi uno oppure iniziare dalla cyclette. Due varianti brevi, senza effetti sulle statistiche; evento riutilizzabile, indipendente da Simon e Joanie.

## Invito di Simon e limite dei rifiuti (approvato)

- Quando Sara ha almeno 8 sessioni e Interest Simon almeno 25, proporre l'allenamento insieme nelle visite in cui è disponibile, finché non scatta il blocco.
- Contare i rifiuti consecutivi espliciti dell'invito; una visita senza invito non costituisce un rifiuto. Accettare interrompe la serie di rifiuti. Non diminuire l'Interest per il solo rifiuto.
- Dopo due rifiuti consecutivi, **avvertire esplicitamente il giocatore prima di confermare il terzo** che rifiutare ancora renderà l'allenamento in coppia indisponibile per tutto il resto della partita. Esempio di testo UI inglese, da rifinire: «If you turn Simon down again, training together will no longer be available for the rest of this playthrough.»
- Il terzo rifiuto consecutivo attiva un blocco permanente per l'allenamento in coppia nella partita corrente. Non riproporre l'invito, né permettere di aggirare il blocco con una richiesta spontanea di Sara. Non bloccare automaticamente gli altri eventi del percorso di Simon.
- Nessuna implementazione in questa modifica; la presentazione esatta dell'avviso resta da definire.
