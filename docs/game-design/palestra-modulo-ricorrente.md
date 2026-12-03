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

## Progressione ordinaria e tappe speciali con Simon (approvato 03/12/2026)

- Mantenere un ciclo semplice e riutilizzabile. Per ogni nuova visita programmata si progetta una piccola situazione quotidiana e, se necessario, un nuovo livello di allenamento con Simon; non creare ramificazioni complesse. Le visite di Sara per se stessa usano gli allenamenti generici ciclici e gli eventi quotidiani del pool, senza progressione narrativa automatica con Simon.
- Nelle sessioni effettivamente svolte con Simon, prevedere Interest Simon +1 o +2 secondo la scena; eventualmente una piccola scelta consente di ottenere +2 anziché +1. Nessun aumento automatico di Simon per il solo allenamento in solitaria. Non sommare due ricompense per la stessa sessione; conservare gli effetti specifici del primo allenamento già approvati.
- Dopo il primo allenamento in coppia, ciascuna tappa ordinaria presenta un diverso esercizio reale spiegato da Simon, con un grado di complicità che può variare. Sviluppo incrementale, senza costruire ogni volta una grande scena.
- Le tappe speciali di allenamento in coppia, con crescente intimità e complicità, si sbloccano in base a soglie di Interest Simon (interesse di Sara verso Simon), NON a intervalli o a un numero prefissato di allenamenti. Si svolgono durante una visita utile in palestra, nel percorso di coppia attivo, rispettando l'ordine delle tappe e senza ripetere quelle già svolte. Soglie esatte, contenuti e ricompense da concordare; nessuna soglia nuova fissata. Correzione esplicita dell'autore del 03/12/2026.

### Livello 1 — dorsali, lat machine (approvato)

Disponibile alla prima visita utile successiva al primo allenamento in coppia. Simon spiega a Sara la regolazione del fermacosce, il busto stabile e la trazione della barra verso la parte alta del petto, guidando il movimento con i gomiti. Sara inizialmente esegue male il movimento, Simon la corregge e alla serie successiva lei riesce meglio; lui si complimenta. Tono prevalentemente tecnico e professionale. Eventuale scelta breve e valore preciso (+1/+2) da definire nella sceneggiatura. Nessuna implementazione in questa modifica.
