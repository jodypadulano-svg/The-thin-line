# Correzioni dei giorni 17–35 — stato di lavoro

Questo registro permette di riprendere a mano il lavoro sulle [39 segnalazioni confermate](revisione-incrementale-17-35.md). Lo stato iniziale si riferisce ai file locali del 14 dicembre 2026; non rappresenta una nuova decisione narrativa.

**Corrette nel codice:** 39/39. Le 49 varianti CG necessarie per 18.3 sono state approvate e collegate. Continuity Engine (0 errori), 72 unit test, lint Ren'Py e suite dei giorni 17 e 18 passati. Le suite comportamentali degli altri giorni non sono state eseguite.

| Giorno | Segnalazioni | Stato |
|---|---|---|
| 17 | 17.1–17.5 | Tutte corrette nel codice. Controlli finali in attesa. |
| 18 | 18.1–18.8 | Tutte corrette; le 49 varianti sono nel [registro delle CG](progresso-cg-giorno18.md). I video sono riservati al top nero. Suite del giorno 18 passata. |
| 19 | 19.1–19.3 | Tutte corrette nel codice. Controlli finali in attesa. |
| 20 | 20.1 | Corretta nel codice. Controlli finali in attesa. |
| 21 | 21.1–21.3 | Tutte corrette nel codice. Controlli finali in attesa. |
| 22 | 22.1 | Corretta nel codice. Controlli finali in attesa. |
| 23 | 23.1 | Corretta nel codice. Controlli finali in attesa. |
| 24 | 24.1–24.2 | Tutte corrette nel codice. Controlli finali in attesa. |
| 25 | 25.1 | Corretta nel codice: rimossa la vibrazione errata. La scena conserva il testo dello squillo; non esiste ancora un effetto registrato per il telefono da scrivania. |
| 26 | 26.1 | Corretta nel modulo condiviso: missioni 2 e 8 senza ora fissa nei giorni riusati. Controlli finali in attesa. |
| 27 | 27.1 | Corretta nel codice. Controlli finali in attesa. |
| 28 | — | Nessun errore confermato |
| 29 | 29.1–29.2 | Tutte corrette nel codice, includendo i richiami alla palestra nei giorni 31 e 33. Controlli finali in attesa. |
| 30 | 30.1 | Corretta nel codice. Controlli finali in attesa. |
| 31 | 31.1–31.3 | Tutte corrette nel codice. Controlli finali in attesa. |
| 32 | 32.1 | Corretta nel codice: chiamata di Magnus prima della convocazione. Controlli finali in attesa. |
| 33 | 33.1 | Nuova CG del cappotto approvata e collegata; Sara si cambia prima dell'uscita. Controlli finali in attesa. |
| 34 | 34.1–34.3 | Tutte corrette nel codice; nuova CG del reading senza abito blu approvata e collegata. Controlli finali in attesa. |
| 35 | 35.1 | Nuova CG azzurra con tatuaggio approvata e collegata. Controlli finali in attesa. |

## Vincoli e verifiche

- Conservare le modifiche locali preesistenti. Non fare commit o push senza richiesta di Jody.
- Le CG nuove o corrette vengono prodotte da Jody secondo le regole di lavoro. Documentare esattamente i file necessari se non esistono alternative utilizzabili.
- Per ogni modifica narrativa o telefonica aggiornare `tools/continuity/ledger.json` e aggiungere una prova di regressione. Eseguire i controlli del Continuity Engine prima di dichiarare concluso un lotto.
- Test e lint Ren'Py: in attesa della scelta di Jody su quali eseguire e quando.

## Anteprime approvate da Jody e applicate

- 35.1 · Tatuaggio al polso di Greene nella variante azzurra: `C:\Users\Jody\.codex\generated_images\01a26cbc-9276-7731-ac74-85c786fe8f80\exec-b8e83a49-ed82-4196-9e58-c811822e49e2.png`.
- 34.2 · Maglione crema e gonna scura al reading quando l'abito blu non è stato acquistato: `C:\Users\Jody\.codex\generated_images\01a26cbc-9276-7731-ac74-85c786fe8f80\exec-cc20dd5f-3441-45f5-8749-849cfe659fc1.png`.
- 33.1 · Cappotto chiuso fuori dal locale di Jacob, utilizzabile sopra i due abiti dei rami riusati: `C:\Users\Jody\.codex\generated_images\01a26cbc-9276-7731-ac74-85c786fe8f80\exec-d2570be6-688e-4150-8dde-89453f0f029f.png`.

**18.3 · Estensione effettiva:** occorrono 49 nuove CG per distinguere tutti gli abiti. Il [registro delle CG del giorno 18](progresso-cg-giorno18.md) contiene il conteggio aggiornato, le anteprime approvate, i WebP collegati e tutte le varianti da produrre. Jody ha chiarito che i video sono un bonus esclusivo del top nero; il codice li riserva a quel ramo e usa la sequenza a immagini negli altri. Da Howard Sara si cambia già prima della scena. Le prime tre anteprime con seno troppo piccolo sono state scartate.

**In sospeso prima della chiusura del lotto:** completare 18.3, verificare gli aggiornamenti di `ledger.json`, aggiungere le sentinelle/prove di regressione ancora mancanti, concordare ed eseguire i controlli finali.

## Ultimo intervento

- 29.1–29.2: il conteggio della sessione precede i controlli sulla soglia, anche nei giorni 31 e 33; la scena dei progressi si svolge nel giorno effettivo dell'ottava sessione.
- 30.1 e 31.1–31.3: durata da Howard resa neutra, frase taciuta da Jacob, messaggi notturni di Darius e Jacob coerenti con data e scelta.
- 34.1 e 34.3: Joanie non viene più descritta come incapace di mettere «x»; il telefono viene usato prima che Sara si addormenti.
- 22.1–24.2: pensiero su Daniel solo se Sara ha pranzato con lui; ricordo di Simon limitato alle ripetizioni fatte; oroscopo riusabile anche dopo martedì mattina; Joanie non chiama «ultimo» un racconto finché il menu resta aperto.
- 25.1–27.1: eliminata la vibrazione del telefono fisso; missioni di Barbara senza ritorno a «prima di pranzo» nei giorni riusati; il bilancio di Daniel distingue spalla e semplice presenza al jazz club.
- 32.1: la telefonata di Magnus precede l'eventuale convocazione di Barbara.
- 20.1: la cena romantica non dichiara più due ore senza pensare ad altri dopo che Sara può leggere un messaggio.
- 21.1–21.3: ricordo del drink condizionale, risposta sui messaggi di Jacob basata sullo storico reale, descrizione della schermata senza ordine fittizio.
- 19.1–19.3: scambio reciproco dei numeri con Jacob, pensiero notturno compatibile con le scelte, domanda di Joanie che riconosce la confidenza del 16.
- 18.1: avviso sul pranzo senza svelare Magnus se il biglietto è segreto; lo storico del 19 non contiene più la mail di Magnus in quel ramo.
- 18.2 e 18.4–18.6: orario dopo il ballo, battute del ballo che non attribuiscono a Sara lo sfottò del «premio», sorpresa di Daniel e posizione a tavola di Sara da Howard allineati.
- 18.7–18.8: foto nello storico di Josh spostata alle 16:00; migrazione delle vecchie righe del 18 che non hanno ancora giorno e ora.
- 17.1: finestra telefonica 18:05–18:30 prima del ritiro del pacco da Howard; la scena di ritiro tiene conto della scelta di lasciarlo alla porta. Il test esistente riconosce la nuova finestra quando si presenta.
- 17.2: la chat di Joanie chiede se Sara abbia provato il top, senza negare l'apertura del pacco già mostrata.
- 17.3 e 17.4: chiusura comune dello shooting compatibile con ogni uscita e con la macchina già abbassata.
- 17.5: sequenza a tempo allineata ai momenti approvati: foglio 0:17, video della penna 0:38, firma 0:45. Il filmato della penna dura circa 5,17 secondi; la battuta successiva è collocata dopo di esso.
