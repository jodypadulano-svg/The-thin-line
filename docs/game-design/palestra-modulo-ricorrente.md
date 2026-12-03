# Palestra — modulo ricorrente dal giorno 29

Decisione approvata dall'autore il 03/12/2026. Regola generale di game design, non scena di Jessica. Da implementare.

Ogni visita dal giorno 29 usa il seguente modulo ricorrente (chiarimento approvato 03/12):

1. **Evento quotidiano della palestra**, presente a ogni visita: una piccola situazione che renda vivo il luogo, indipendente dalla progressione di Simon, salvo eventuali eventi speciali compatibili con lo stato del gioco.
2. **Primo allenamento in coppia**, se non ancora svolto, con almeno 8 sessioni e Interest Simon almeno 25, salvo il blocco dei rifiuti. Proporlo nelle visite utili; il montaggio del primo allenamento resta unico.
3. **Allenamento effettivo:** se Sara ha già svolto il primo allenamento in coppia e prosegue quel percorso, usare un allenamento progressivo con Simon, di intensità crescente, organizzato per livelli sequenziali. Il livello 1 è il primo sviluppo successivo all'allenamento iniziale; seguono il livello 2, 3 e così via, senza saltare tappe. In assenza dell'allenamento in coppia, utilizzare un allenamento generico da un piccolo ciclo di 3–5 varianti riutilizzabili, sempre le stesse in rotazione. Non ripetere il montaggio iniziale nella stessa visita né negli allenamenti successivi.

Registrare una sola sessione effettiva per visita. La palestra senza progressione con Simon non produce automaticamente nuovi contenuti narrativi o ricompense di percorso: la varietà viene dagli eventi quotidiani ed eventuali eventi speciali. Resta il normale conteggio delle sessioni. Numero esatto di varianti generiche (3 o 5), esercizi, soglie dei livelli successivi, condizioni specifiche e contenuto degli eventi ancora da definire. Nessuna modifica al codice con questa nota.

Riferimento: [giorno 25](../narrative/giorno25-scheda-2026-12-01.md).

## Primo evento quotidiano — giorno 29 (approvato)

Tutti i tapis roulant sono occupati. Sara può aspettare che se ne liberi uno oppure iniziare dalla cyclette. Due varianti brevi, senza effetti sulle statistiche; evento riutilizzabile, indipendente da Simon e Joanie.

## Invito di Simon e limite dei rifiuti (approvato)

- Quando Sara ha almeno 8 sessioni e Interest Simon almeno 25, proporre l'allenamento insieme nelle visite in cui è disponibile, finché non scatta il blocco.
- Contare i rifiuti consecutivi espliciti dell'invito; una visita senza invito non costituisce un rifiuto. Accettare interrompe la serie di rifiuti. Non diminuire l'Interest per il solo rifiuto.
- Dopo due rifiuti consecutivi, **avvertire esplicitamente il giocatore prima di confermare il terzo** che rifiutare ancora renderà l'allenamento in coppia indisponibile per tutto il resto della partita. Esempio di testo UI inglese, da rifinire: «If you turn Simon down again, training together will no longer be available for the rest of this playthrough.»
- Il terzo rifiuto consecutivo attiva un blocco permanente per l'allenamento in coppia nella partita corrente. Non riproporre l'invito, né permettere di aggirare il blocco con una richiesta spontanea di Sara. Non bloccare automaticamente gli altri eventi del percorso di Simon.
- Nessuna implementazione in questa modifica; la presentazione esatta dell'avviso resta da definire.

Nota dell'autore: il giorno 29 può arrivare al massimo la seconda proposta del primo allenamento in coppia; il blocco al terzo rifiuto riguarda le visite successive. Da rispettare nella progettazione, senza introdurre retroattivamente nuovi inviti.
