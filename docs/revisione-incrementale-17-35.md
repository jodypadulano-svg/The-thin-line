# The Thin Line — Errori aperti dal giorno 17 al 35

Revisione iniziata il 14 dicembre 2026 su richiesta di Jody. Ogni giornata tiene conto delle scelte precedenti. Si esaminano i file locali, comprese le modifiche ancora da pubblicare. Le segnalazioni sono aperte e non autorizzano correzioni.

**Ultimo giorno esaminato** 35 · **Prossimo** nessuno · **Revisione completata** 14 dicembre 2026

## Giorno 17 — Picture Day

Lettura statica di Codex sullo stato locale del 14 dicembre, base Git `f7ac557`. Il file principale contiene 137 battute su tutti i rami, sopra la soglia di 120. Il conteggio esclude i menu, le chiamate Python e il modulo separato di Barbara.

### Telefono

1. **17.1 — La chat di Howard sul pacco è irraggiungibile.** Se il 14 Joanie ha ordinato il regalo e il 17 il corriere lo lascia a Howard, `howard_a6` richiede che il pacco sia ancora da lui. Sara passa obbligatoriamente a ritirarlo prima dell'unica sessione libera delle 22. Il ritiro cancella il requisito e fa scadere la chat. L'argomento successivo `howard_t12` resta distinto e disponibile. [Condizione A6](../game/percorsi/chat_howard.rpy#L16) · [Consegna e ritiro](../game/episodio2/ep2_giorno17.rpy#L176) · [Ordine delle scene](../game/episodio2/ep2_giorno17.rpy#L1).
2. **17.2 — Joanie può chiedere se Sara ha aperto il pacco dopo averne già discusso.** Alle 18:35 Sara apre la scatola, chiede delle spirali e Joanie le conferma lo scherzo. Se la sera Joanie prende l'iniziativa e viene estratto `amica_t4`, le chiede «have you opened it». Il requisito della chat è proprio aver ricevuto il top. Il problema riguarda l'apertura in entrata. [Scambio obbligatorio](../game/episodio2/ep2_giorno17.rpy#L219) · [Domanda](../game/percorsi/argomenti_amica.rpy#L488) · [Estrazione](../game/core/telefono_temporizzato.rpy#L121).

### Servizio fotografico

3. **17.3 — Sara raccoglie vestiti che indossa ancora.** Nel ramo glamour, se si ferma dopo il primo o il secondo scatto extra, Sara ha al massimo aperto altri due bottoni. La frase comune dice che raccoglie i vestiti. La prima volta che posa un capo sulla sedia è al terzo scatto. [Prime uscite](../game/episodio2/ep2_giorno17_barbara.rpy#L18) · [Uscita comune](../game/episodio2/ep2_giorno17_barbara.rpy#L98).
4. **17.4 — Il fotografo abbassa due volte la macchina.** Dopo il settimo scatto extra il fotografo l'ha già abbassata. Se Sara rifiuta l'invito in ufficio, il testo comune ripete lo stesso gesto senza che lui l'abbia rialzata. [Sequenza](../game/episodio2/ep2_giorno17_barbara.rpy#L86).
5. **17.5 — Il video della penna parte 21 secondi prima del momento approvato.** Nella versione a tempo della firma, il registro e il commento indicano il foglio a 0:17, la penna a 0:38 e la firma a 0:45. Il codice avvia `01_penna.webm` a 0:17, descrive già la penna in mano a 0:23 e a 0:38 mostra «Show me». La firma resta a 0:45. Scostamento dei tempi verificato nel codice, senza riprodurre il filmato. [Decisione](decisioni.md#L716) · [Sequenza a tempo](../game/episodio2/ep2_giorno17_barbara.rpy#L188).

**Da seguire il 18.** Verificare che cosa Barbara possa mostrare a Sara se non ha accettato nessuno scatto extra. Il 17 distingue il trucco glamour, ma non registra quanti scatti extra sono stati accettati. Non conteggiato fra i cinque problemi del 17.

**Verifiche.** Nessuna correzione. Nessun lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito per questa rilettura.

## Giorno 18 — Lunch Hour

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **316 battute** nel file giornaliero, di cui 292 istruzioni di dialogo, narrazione e pensiero e 24 testi nella sequenza del ballo, contando anche le due varianti condizionali. Esclusi opzioni, chiamate a `msg` e moduli esterni. Soglia di 120 superata anche senza la sequenza a tempo.

### Continuità dei percorsi

1. **18.1 — Il messaggio a Josh anticipa Magnus nel ramo del biglietto segreto.** Il 13 Sara può promettere di avvisare Josh del pranzo e poi nascondergli il biglietto. Se conferma il 15 e va al pranzo il 18, sull'autobus gli scrive che parlerà del libro e di Magnus, dandone per scontata l'identità. Il diario conserva il segreto e il 20 Josh viene trattato come se non ne sapesse ancora nulla. Anche lo storico del 19 cita già la mail e l'ora. [Promessa](../game/episodio1/ep1_giorno13.rpy#L528) · [Biglietto](../game/episodio1/ep1_giorno13.rpy#L650) · [Autobus](../game/episodio2/ep2_giorno18.rpy#L99) · [Storico](../game/core/telefono_casa.rpy#L99) · [Rivelazione](../game/episodio2/ep2_giorno20.rpy#L50).
2. **18.2 — Dopo il ballo si torna indietro di cinque minuti.** Se il 13 Sara chiude da sola la cerniera e il 18 accetta il ballo, Daniel le dice che sono le 14. Al ritorno dalla sequenza compare il cartello delle 13:55. Succede sia guardando la scena sia scegliendo la versione a clic. [Battuta](../game/episodio2/ep2_giorno18.rpy#L593) · [Cartello](../game/episodio2/ep2_giorno18.rpy#L246).
3. **18.3 — Le immagini ignorano l'abito scelto.** Con il vestito grigio, in redazione Sara porta la camicetta crema. Al tavolo indossa il top nero anche scegliendo gli abiti da lavoro o quando il regalo non è disponibile. Daniel può commentare il grigio subito prima. Verificate direttamente le due immagini locali. [Scelta](../game/episodio2/ep2_giorno18.rpy#L48) · [Redazione](../game/episodio2/ep2_giorno18.rpy#L128) · [Tavolo](../game/episodio2/ep2_giorno18.rpy#L191) · [CG redazione](../game/images/cg/ep2/d18_02_redazione.webp) · [CG tavolo](../game/images/cg/ep2/d18_05_tavolo.webp).
4. **18.4 — Il ballo e il ricordo dello sfottò si contraddicono.** Durante il ballo Sara dice che Josh le pesta i piedi e pensa di averlo detto apposta per provocare la risposta di Daniel. Se non sceglie anche il «premio» dopo il conto, `ep2_d18_sfotto_josh` rimane falso. Il 21 dice a Joanie «I didn't join in». È riproducibile anche scegliendo «Come on. Don't say that.» dopo il conto. [Ballo](../game/episodio2/ep2_giorno18.rpy#L555) · [Unico punto che registra la partecipazione](../game/episodio2/ep2_giorno18.rpy#L342) · [Confessione](../game/episodio2/ep2_giorno21.rpy#L249).
5. **18.5 — Daniel si sorprende per la prima volta due volte.** Con Interest Daniel almeno 12 all'arrivo, Sara gli ruba il pane e lo vede scoppiare in una risata di sorpresa. Nel ramo privato, con Corruption sopra 25 e «Go on, then», pochi minuti dopo il narratore dice che è la prima volta che Sara lo vede sorpreso. [Pane](../game/episodio2/ep2_giorno18.rpy#L308) · [Seconda reazione](../game/episodio2/ep2_giorno18.rpy#L397).
6. **18.6 — Sara si siede prima che Howard le offra la sedia.** Nel ramo ragù con macchia, Sara si siede a tavola e riceve il pane. Al ritorno dalla scena, Howard apparecchia, le indica dove sedersi e le tira fuori la sedia. Manca un passaggio in cui lei si rialza o cambia posto. [Fine della scena della macchia](../game/episodio2/ep2_giorno18.rpy#L840) · [Ritorno a cena](../game/episodio2/ep2_giorno18.rpy#L766).

### Telefono e salvataggi

7. **18.7 — Nello storico di Josh la foto del 17 è già fatta alle 13:05.** Raccordo emerso controllando la chat del 18. Il valore 785 è il minuto del primo messaggio, in cui Sara dice che l'hanno fotografata. Il servizio comincia alle 14. Il 18 entrambe le possibili aperture della chat di Josh recuperano lo storico fino al 17. [Ora e testo](../game/core/telefono_casa.rpy#L97) · [Calcolo dei minuti](../game/core/telefono_casa.rpy#L165) · [Servizio](../game/episodio2/ep2_giorno17.rpy#L134) · [Richiamo](../game/episodio2/ep2_giorno18.rpy#L102).
8. **18.8 — Il recupero degli orari salta i messaggi più vecchi di Josh.** Il codice riconosce le vecchie righe del 18 prive del campo giorno dal testo, ma usa quel riconoscimento per ordinarle. La migrazione T-061 richiede almeno cinque campi e il giorno già presente. Le righe più corte restano quindi senza giorno e, se mancava, senza ora nella chat. Riguarda solo quel formato storico. [Riconoscimento](../game/core/telefono_casa.rpy#L156) · [Migrazione](../game/core/telefono.rpy#L512) · [Visualizzazione](../game/core/telefono.rpy#L1238).

### Dubbi distinti dagli otto problemi

- **Sesta stampa di Barbara.** Anche senza foto extra il 17, il 18 compare una sesta stampa diversa. Barbara la gira e l'immagine la mostra coperta. Potrebbe essere un altro provino del ritratto ordinario. La sua provenienza resta ambigua. [Servizio](../game/episodio2/ep2_giorno17.rpy#L155) · [Stampe](../game/episodio2/ep2_giorno18.rpy#L619).
- **Sara sola sul divano.** Se resta per il tiramisù sente Josh rientrare prima di lei. Essere sola in salotto rimane possibile con Josh in un'altra stanza. [Rientro](../game/episodio2/ep2_giorno18.rpy#L808) · [Divano](../game/episodio2/ep2_giorno18.rpy#L692).

**Verifiche.** Nessuna correzione. Riletti i bivi e i relativi passaggi di telefono e diario. Nessuna partita o prova con vecchi salvataggi, nessuna riproduzione dei video. Lint, test Ren'Py, simulatore e controlli automatici del Continuity Engine non eseguiti.

## Giorno 19 — Same Bar, Friday

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **357 battute** nel file giornaliero principale, considerando tutti i rami. I moduli richiamati degli occhiolini e della scena finale sono stati letti, ma esclusi dal conteggio secondo le regole di lavoro. Soglia di 120 superata.

### Problemi confermati

1. **19.1 — Il telefono di Sara acquisisce il numero di Jacob senza che lui glielo dia.** Al Lantern Jacob porge il proprio telefono perché Sara vi inserisca *il suo* numero. Il ramo «Give him the number» chiama però `da_numero("ex")`, che aggiunge Jacob alla rubrica di Sara. Ne segue che Sara può scrivergli già nella sessione delle 00:55. Il giorno 21, nel ramo opposto, Joanie deve esplicitamente inserire il numero di Jacob nel telefono di Sara. [Scena](../game/episodio2/ep2_giorno19.rpy#L726) · [Funzione](../game/core/telefono.rpy#L342) · [Sessione](../game/episodio2/ep2_giorno19.rpy#L29) · [Inserimento il 21](../game/episodio2/ep2_giorno21.rpy#L309).
2. **19.2 — Il pensiero su Josh cancella ciò che è appena successo.** Dopo che Sara ha riso con Jacob, può ballare con lui, dargli il numero e mostrare attrazione. Tornata a casa pensa comunque che non ci sia «niente da raccontare» a Josh. La frase non dipende dalle scelte. [Ballo](../game/episodio2/ep2_giorno19.rpy#L702) · [Numero](../game/episodio2/ep2_giorno19.rpy#L726) · [Rientro](../game/episodio2/ep2_giorno19.rpy#L753).
3. **19.3 — Joanie chiede di nuovo che cosa avesse domandato Josh.** Se il 16 Sara si è confidata dopo il litigio, le ha già detto che Josh aveva chiesto della scena del romanzo. La sera del 19 Joanie dice «You didn't tell me what he asked», e Sara risponde come se fosse la prima volta. [Confidenza del 16](../game/episodio2/ep2_giorno16.rpy#L218) · [Dialogo del 19](../game/episodio2/ep2_giorno19.rpy#L234).

### Dubbi da chiarire

- Joanie chiama Jacob «twenty-six» mentre descrive i tradimenti. Oggi Jacob ha 31 anni e la separazione risale a quattro anni fa. Potrebbe riferirsi all'inizio dei tradimenti, prima della rottura. [Età canonica](vademecum-regole-fondamentali.md#L132) · [Battuta](../game/episodio2/ep2_giorno19.rpy#L288).
- Sara dice che il negozio con Samantha è «lo stesso» del giorno 13. Il luogo nel motore coincide, ma il dialogo precedente non fissa l'identità della boutique. [Giorno 13](../game/episodio1/ep1_giorno13.rpy#L55) · [Giorno 19](../game/episodio2/ep2_giorno19.rpy#L155).
- Se Sara ha nascosto a Josh il biglietto di Magnus, racconta comunque dell'editore a Samantha, sua madre. Può essere una scelta consapevole, ma il rischio che lei ne parli a Josh non viene affrontato. [Segreto](../game/episodio1/ep1_giorno13.rpy#L650) · [Samantha](../game/episodio2/ep2_giorno19.rpy#L170).
- Nel ramo degli occhiolini Sara lascia il reggiseno nella borsa di Joanie. Il giorno 20 non è mostrato il recupero. Potrebbe avvenire fuori scena. [Scelta](../game/episodio2/ep2_giorno19_occhiolini.rpy#L291).

**Verifiche.** Nessuna correzione. Esaminati i bivi principali, il modulo degli occhiolini, il finale forzato e la scena richiamata. Nessuna partita, riproduzione video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 20 — Page Fifty

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **187 battute** nel file giornaliero, sommando tutti i rami ed escludendo il modulo esterno della scena con Josh. Soglia di 120 superata.

### Problema confermato

1. **20.1 — Il ramo romantico nega un pensiero che può avvenire durante la stessa cena.** Se Sara sceglie «Be here, all the way», la narrazione dice che per due ore non pensa a nessuno fuori dal tavolo. La cena inizia alle 20:15. Alle 21:20 arriva un messaggio di Daniel o Joanie. Se il giocatore sceglie di leggerlo, Sara vede il mittente e pensa alla conversazione o alla domanda di Magnus, mentre la scelta romantica e il testo delle due ore restano invariati. [Inizio e scelta](../game/episodio2/ep2_giorno20.rpy#L360) · [Testo delle due ore](../game/episodio2/ep2_giorno20.rpy#L400) · [Messaggio e lettura](../game/episodio2/ep2_giorno20.rpy#L422) · [Ora nello storico](../game/core/telefono.rpy#L409).

### Dubbi da chiarire

- Se il 19 Sara non ha riso al ricordo degli undici caffè, Joanie chiama comunque Jacob «Coffee man» nel ramo pomeridiano. Il soprannome potrebbe derivare da ricordi condivisi precedenti non esplicitati. [Ramo del 19](../game/episodio2/ep2_giorno19.rpy#L602) · [Domanda del 20](../game/episodio2/ep2_giorno20.rpy#L312).
- Se l'11º occhiolino ha portato il reggiseno nella borsa di Joanie, il giorno 20 non mostra quando Sara lo recupera. Potrebbe averlo ripreso fuori scena. [Occhiolino](../game/episodio2/ep2_giorno19_occhiolini.rpy#L291).

**Verifiche.** Nessuna correzione. Riletti i bivi, il modulo della scena con Josh, le chat legate a Magnus e i raccordi con i giorni 18–19. Nessuna partita, riproduzione video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 21 — Lowercase

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **197 battute** nel file giornaliero, sommando tutti i rami. Soglia di 120 superata.

### Problemi confermati

1. **21.1 — Sara attribuisce a Jacob un drink che non le ha comprato.** Se il 19 Sara rifiuta l'offerta «All right. One» e non lo accusa del tradimento, il 21 può comunque raccontare a Joanie che Jacob ha ricordato la sua bevanda e l'ha ordinata per lei. Nel percorso giocato, Sara aveva già un bicchiere e Jacob non ha ordinato nulla. [Rifiuto del 19](../game/episodio2/ep2_giorno19.rpy#L637) · [Ricordo del 21](../game/episodio2/ep2_giorno21.rpy#L145).
2. **21.2 — Sara nega messaggi che possono essere già arrivati da Jacob.** Al pomeriggio Joanie chiede se Jacob le abbia scritto e Sara risponde «No». Se il 19 Sara gli ha dato il numero, può aprire una chat nella sessione delle 00:55 e ricevere una risposta. Può proseguire anche nella sessione del 20. Il dialogo del 21 non legge lo storico. È un effetto collegato anche al problema 19.1 sulla rubrica. [Numero](../game/episodio2/ep2_giorno19.rpy#L732) · [Sessione del 19](../game/episodio2/ep2_giorno19.rpy#L29) · [Sessione del 20](../game/episodio2/ep2_giorno20.rpy#L498) · [Domanda](../game/episodio2/ep2_giorno21.rpy#L132).
3. **21.3 — La descrizione dell'ordine delle chat non corrisponde alla schermata.** La notte si dice che Jacob è in cima alla lista, sopra Josh e Joanie. Nella schermata Josh viene sempre prima dei contatti, mentre Joanie è il primo contatto della rubrica e Jacob viene aggiunto in fondo. Non c'è un ordinamento per ultimo messaggio. [Testo](../game/episodio2/ep2_giorno21.rpy#L534) · [Schermata](../game/core/telefono.rpy#L1095) · [Rubrica iniziale](../game/core/telefono.rpy#L727).

### Dubbio da chiarire

- Se il pranzo con Daniel è stato annullato e Joanie non ne sapeva nulla, la sua lista presenta comunque la voce già cancellata. Potrebbe averne intuito l'esistenza, come suggerisce il testo. [Ramo](../game/episodio2/ep2_giorno21.rpy#L189).

**Verifiche.** Nessuna correzione. Riletti i bivi, gli scambi telefonici con Jacob, l'interfaccia della rubrica e il raccordo con i giorni 19–20. Nessuna partita, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 22 — Four Lines

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **143 battute** nel file giornaliero, sommando tutti i rami. Soglia di 120 superata. Controllate anche le convocazioni facoltative di Barbara e i raccordi con i giorni 18–21.

### Problema confermato

1. **22.1 — Sara ricorda il pranzo a due con Daniel anche se non c'è stato.** Scegliendo il ramo in cui il pranzo del 18 non viene confermato, oppure annullandolo, Sara può irritarsi con Josh dopo l'umiliazione al lavoro. Pensa di sapere «exactly what he's like at a table, ordering for two without the menu». Daniel ordina per due soltanto al pranzo del 18. Alla cena del giorno 3 ordinava per l'intero tavolo aziendale. [Pensiero](../game/episodio2/ep2_giorno22.rpy#L261) · [Pranzo condizionale](../game/episodio2/ep2_giorno18.rpy#L12) · [Ordine del 18](../game/episodio2/ep2_giorno18.rpy#L201) · [Cena del 3](../game/episodio1/ep1_giorno03.rpy#L186).

### Dubbi da chiarire

- Josh ha preparato la scheda del personaggio per mercoledì, anche se il 20 diceva «probably not» e accetta soltanto stasera. Potrebbe averlo fatto per interesse senza aver ancora deciso di andare. [Cena del 20](../game/episodio2/ep2_giorno20.rpy#L389) · [Racconto e decisione](../game/episodio2/ep2_giorno22.rpy#L221).
- Joanie chiede quando avrà Josh «on his own» e Sara pensa che oggi qualcun altro lo abbia già avuto così. Daniel lo ha umiliato davanti a venti persone, quindi la frase potrebbe riferirsi al suo potere su Josh anziché a un incontro a due. [Riunione](../game/episodio2/ep2_giorno22.rpy#L226) · [Pensiero](../game/episodio2/ep2_giorno22.rpy#L301).

**Verifiche.** Nessuna correzione. Nessuna partita, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 23 — In the Margins

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **102 battute** nel file giornaliero, sommando tutti i rami. Mancano **18 battute** alla soglia minima di 120 prevista dalle regole di lavoro. Nessuna aggiunta fatta.

### Problemi confermati

1. **23.1 — Simon ricorda un numero che Sara non aveva detto.** Se il 20 Sara si è allenata, il 23 Simon dice «You said eight on Saturday and did nine». Sabato Sara ha eseguito sei, sette, otto e nove ripetizioni, ma non ha annunciato l'obiettivo di otto. [Allenamento del 20](../game/episodio2/ep2_giorno20.rpy#L247) · [Ricordo del 23](../game/episodio2/ep2_giorno23.rpy#L247).
### Dubbi da chiarire

- Magnus chiede di leggere «the last page» e le consegna quarantanove pagine, dopo aver tenuto nel cassetto la cinquantesima. Potrebbe intendere l'ultima pagina *rimasta* o una copia di Sara. La scena non lo chiarisce. [Pagina trattenuta](../game/episodio2/ep2_giorno20.rpy#L174) · [Richiesta e consegna](../game/episodio2/ep2_giorno23.rpy#L219).
- La richiesta «Read the last page aloud» ritorna dopo la lettura del 20. Magnus può volerla sentire di nuovo dopo la revisione, ma non lo dice. [Prima lettura](../game/episodio2/ep2_giorno20.rpy#L150) · [Nuova richiesta](../game/episodio2/ep2_giorno23.rpy#L219).
- Il 23 manca una sessione libera del telefono. È presente una finestra per invitare qualcuno al mercoledì, coerente con la decisione registrata. Non emerge un obbligo esplicito di offrire anche chat libere quel giorno. [Finestra](../game/episodio2/ep2_giorno23.rpy#L329) · [Decisione](decisioni.md#L1527).

**Verifiche.** Nessuna correzione. Riletti i bivi dell'inchiesta, la scena con Magnus, palestra, cena, inviti e raccordi con i giorni 20–22. Nessuna partita, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 24 — Dice Night

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **254 battute** nel file giornaliero, sommando tutti i rami; moduli esterni esclusi. Soglia di 120 superata. Controllati anche l'invito del 23, i moduli dell'inchiesta, di Jacob, di Barbara e delle faccende di Howard.

### Problemi confermati

1. **24.1 — L'evento della redazione conserva il martedì se estratto mercoledì pomeriggio.** Se Sara non ha accettato l'inchiesta e l'evento casuale del 23 non è uscito, il 24 il lavoro ordinario ripete il tiro. L'evento dell'oroscopo colloca la scena nelle «Morning proofs», fa chiedere a Sara se due segni possono avere lo stesso «Tuesday» e le fa dire che avrà una conversazione difficile «at lunch». Ma la chiamata avviene nel pomeriggio di mercoledì, dopo il pranzo con Darius. La stessa scena può essere rinviata ulteriormente ai giorni 25–26. [Chiamata e fascia del 24](../game/episodio2/ep2_giorno24.rpy#L29) · [Tiro differibile](../game/episodio2/ep2_giorno23.rpy#L79) · [Battute e cartello](../game/episodio2/ep2_giorno23.rpy#L88).
2. **24.2 — Joanie chiama «ultimo» un racconto che può non esserlo.** Nel menu delle confidenze, se Sara parla prima di Darius e poi di Magnus, Joanie dice che la notizia più grande è stata raccontata «last». Il menu però riappare e Sara può ancora raccontare Jacob, Daniel o l'inchiesta dopo Magnus. [Risposta](../game/episodio2/ep2_giorno24.rpy#L588) · [Ritorno al menu](../game/episodio2/ep2_giorno24.rpy#L597).

**Verifiche.** Nessuna correzione. Nessuna partita, riproduzione video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito. Nessun dubbio aggiuntivo distinto dai due problemi confermati.

## Giorno 25 — Pair Work

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **111 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo il modulo esterno dell'inchiesta: **ne mancano 9** alla soglia minima di 120. Nessuna aggiunta fatta. Riletti i bivi della giornata e i moduli richiamati per inchiesta, palestra e redazione; confrontati gli effetti del 24 e gli stati della chat e del diario.

### Problema confermato

1. **25.1 — Il telefono fisso della redazione produce la vibrazione di uno smartphone.** La scena dice che squilla il telefono da scrivania e mostra Sara con la cornetta, ma chiama `suono("telefono_vibra")`. Il file esiste, la funzione lo riproduce e la licenza lo descrive come «Smartphone vibrating». È il dubbio già annotato nella revisione narrativa del 25, qui verificato sulle risorse locali. [Scena](../game/episodio2/ep2_giorno25.rpy#L134) · [Funzione audio](../game/core/audio.rpy#L48) · [Descrizione dell'effetto](licenze-audio.md#L45).

**Verifiche.** Nessuna correzione. L'evento dell'oroscopo rinviabile al 25 è già registrato come 24.1 e non viene contato di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito. Nessun ulteriore dubbio documentato.

## Giorno 26 — Old Pictures

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **144 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo i moduli esterni. Soglia di 120 superata. Controllati anche i moduli dell'inchiesta, delle convocazioni di Barbara e dei primi passi della visita a Howard, oltre agli esiti del 24–25.

### Problema confermato

1. **26.1 — Una convocazione può riportare la giornata a prima di pranzo.** Nel percorso investigativo, Sara può incontrare Dawn sul fiume alle 13:10. Solo *dopo* questa sessione il giorno 26 chiama `barbara_convocazione`. Se viene estratta la missione 2, la scena ricomincia «12:10 p.m.» e Barbara la congeda per il pranzo; con la missione 8 il cartello dice «Before lunch». Entrambe le missioni restano estraibili con i requisiti di Interest e Corruption e l'evento casuale. [Ordine delle chiamate](../game/episodio2/ep2_giorno26.rpy#L19) · [Dawn alle 13:10](../game/percorsi/inchiesta_caselle.rpy#L344) · [Estrazione](../game/percorsi/barbara_convocazioni.rpy#L77) · [Missione 2](../game/percorsi/barbara_convocazioni.rpy#L113) · [Missione 8](../game/percorsi/barbara_convocazioni.rpy#L154).

### Dubbio distinto

- Se Sara mostra la minaccia a Barbara e decide di continuare, Barbara le chiede di indicarle dove va prima di ogni spostamento. L'azione investigativa segue subito e può portarla al fiume o al caffè senza mostrare l'avviso. Potrebbe avvenire fuori scena; il codice non registra la comunicazione. [Richiesta](../game/episodio2/ep2_giorno26.rpy#L112) · [Sessione successiva](../game/episodio2/ep2_giorno26.rpy#L21).

**Verifiche.** Nessuna correzione. L'evento dell'oroscopo rinviabile al 26 è già registrato come 24.1 e non viene contato di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 27 — Double Exposure

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **113 battute** nel file giornaliero principale, considerando tutti i rami: **ne mancano 7** alla soglia minima di 120. Nessuna aggiunta fatta. Riletti il bilancio di tutte le persone, la telefonata di Hugo, Tess, il bowling e il bagno; confrontati appuntamenti, messaggi, diario e scelte dei giorni 24–26.

### Problema confermato

1. **27.1 — Il bilancio di Daniel ricorda una scena che può non essere avvenuta.** Se Sara è uscita con Daniel il 24 ma ha scelto di rimanere seduta senza appoggiare la testa sulla sua spalla, il 27 ricorda comunque «his mouth in my hair» e la sala che è scomparsa. Entrambi i dettagli appartengono soltanto al ramo della spalla. Inoltre il bilancio usa lo stesso ricordo del jazz club anche quando Sara non vi è andata: la condizione alternativa è soltanto Interest Daniel ≥ 25. [Ramo esclusivo della spalla](../game/episodio2/ep2_giorno24.rpy#L446) · [Ricordo e condizione](../game/episodio2/ep2_giorno27.rpy#L153) · [Invito facoltativo del 23](../game/episodio2/ep2_giorno23.rpy#L329).

**Verifiche.** Nessuna correzione. Il dubbio già documentato sul prossimo mercoledì con Joanie non viene duplicato: il 31 esiste un invito facoltativo per lei. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 28 — Sunday Best

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **103 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo le scene dei moduli esterni: **ne mancano 17** alla soglia minima di 120. Nessuna aggiunta fatta. Letti pranzo, scelta dell'abito, colloquio con Sally, romanzo, busta, intimità, scelta del volto, cena, film e montaggio finale; confrontati gli esiti dei giorni 22–27 e il ledger.

### Problemi confermati

Nessun nuovo problema confermato.

### Dubbi già documentati, non contati come errori

- Il «Again?» di Josh davanti agli scatoloni di Howard non ha un precedente mostrato; può riferirsi a scatoloni comparsi fuori scena. [Scena](../game/episodio2/ep2_giorno28.rpy#L71).
- «Typing like the house is on fire» compare anche dopo la scelta «brava ragazza» del 27, quando Sara scrive due pagine prudenti. Il testo non dice però che le abbia scritte lentamente. [Ramo del romanzo](../game/episodio2/ep2_giorno28.rpy#L174) · [Battuta di Josh](../game/episodio2/ep2_giorno28.rpy#L198).

**Verifiche.** Nessuna correzione. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 29 — Byline

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **137 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo i moduli esterni. Soglia di 120 superata. Riletti il ramo dell'articolo, il raccordo con l'inchiesta, Jessica, Magnus, Barbara, palestra e cena; confrontati ledger e progressione delle sessioni.

### Problemi confermati

1. **29.1 — I complimenti per l'ottava sessione diventano irraggiungibili dopo il 25.** La scena speciale dei progressi viene chiamata solo nel giorno 25. Se Sara arriva all'ottava sessione il 29 (per esempio dopo le sette sessioni possibili fino al 23, saltando la palestra del 25), `palestra_sessione()` aggiorna il contatore a 8 ma nessuna chiamata verifica `palestra_progressi_pronti()`. La scena e il flag `simon_progressi_fatto` non vengono più raggiunti nelle giornate successive. La soglia di otto per i complimenti è approvata. [Controllo limitato al 25](../game/episodio2/ep2_giorno25.rpy#L240) · [Contatore e soglia](../game/percorsi/palestra_sessioni.rpy#L18) · [Sessione del 29](../game/episodio3/ep3_giorno29.rpy#L253) · [Decisione](decisioni.md#L470).
2. **29.2 — Il primo allenamento in coppia slitta oltre l'ottava sessione.** Il 29 `palestra_coppia_pronta()` viene interrogata *prima* di `palestra_sessione()`. Se Sara arriva oggi alla soglia 8 e ha già Interest Simon ≥ 25, l'invito non compare; può comparire solo in una sessione successiva. Il 25 l'ordine è inverso e l'invito può arrivare nella stessa ottava sessione. [Ordine del 29](../game/episodio3/ep3_giorno29.rpy#L259) · [Ordine del 25](../game/episodio2/ep2_giorno25.rpy#L240) · [Requisiti](../game/percorsi/palestra_sessioni.rpy#L39).

**Verifiche.** Nessuna correzione. La convocazione di Barbara dopo una sessione investigativa che oltrepassa il pranzo ripete il problema 26.1 e non viene contata di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 30 — Common Ground

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **135 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo i moduli esterni. Soglia di 120 superata. Riletti il ramo dell'articolo, le piste dell'inchiesta richiamate, l'offerta del contratto, i bivi sul pianerottolo, le visite riusate di Howard, la cena, il voto del nano e gli inviti telefonici.

### Problema confermato

1. **30.1 — Venti minuti da Howard diventano un'ora.** Con almeno cinque visite precedenti e il Complesso della Crocerossina già attivo, Sara può entrare da Howard e vedere l'album. La scena dice che ne esce venti minuti dopo. A cena, la narrazione dello stesso ramo dice «the hour next door», pur senza un'altra attività tra album e rientro. [Accesso all'album](../game/episodio3/ep3_giorno30.rpy#L253) · [Venti minuti](../game/episodio3/ep3_giorno30.rpy#L311) · [Ora a cena](../game/episodio3/ep3_giorno30.rpy#L336).

**Verifiche.** Nessuna correzione. La discordanza tra gli scatoloni ancora fuori e la spiegazione «I just helped him» è già registrata come dubbio nella revisione narrativa; Sara potrebbe mentire, quindi non la conto come nuovo errore. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 31 — Called Shot

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **146 battute** nel file giornaliero principale, considerando tutti i rami; primi e secondi appuntamenti nei moduli esterni esclusi dal conteggio. Soglia di 120 superata. Riletti il flusso di giornata, inchiesta, palestra, rientri, telefono, il primo appuntamento riusato dal 24 e i secondi appuntamenti di ogni contatto, inclusi i due incontri di Jacob; confrontati ledger e scelte dei giorni 24–30.

### Problemi confermati

1. **31.1 — Jacob dice ad alta voce la frase che dovrebbe tacere.** Se Sara perde deliberatamente a biliardo dopo aver accettato la scommessa, Jacob dice «You missed that on purpose.» La riga narrativa immediatamente successiva afferma «He doesn't say it. She can see him not saying it». Anche la decisione approvata prescrive che se ne accorga senza dirlo. [Battuta e narrazione](../game/percorsi/jacob_incontri.rpy#L243) · [Decisione](decisioni.md#L425).
2. **31.2 — Il messaggio di Darius conosce già il giovedì.** Nel secondo appuntamento del mercoledì, Sara e Darius immaginano una donna su un manifesto che *progetta* di lasciare il lavoro giovedì; il dettaglio compare solo scegliendo «Play along». Alle 23:25 dello stesso mercoledì Darius scrive che la donna «left on Thursday. I checked», anche se giovedì non è ancora arrivato. Il messaggio appare anche se Sara ha scelto «Watch him do it» e non ha mai sentito il dettaglio. [Gioco condizionale](../game/percorsi/secondi_appuntamenti.rpy#L89) · [Messaggio](../game/episodio3/ep3_giorno31.rpy#L523) · [Ora](../game/core/telefono.rpy#L396).
3. **31.3 — I messaggi di Jacob ignorano la scelta di non scommettere.** Senza scommessa, Sara può imbucare ma Jacob non prepara né beve il drink alla granatina: il messaggio notturno dice comunque «Grenadine. Never again». Se invece sbaglia senza scommessa, non ballano, ma arriva «One song. I counted». Il codice del messaggio controlla la vittoria, non `jacob_2_scommessa` né il ballo. [Rami senza scommessa](../game/percorsi/jacob_incontri.rpy#L195) · [Esiti del colpo](../game/percorsi/jacob_incontri.rpy#L221) · [Messaggio](../game/episodio3/ep3_giorno31.rpy#L529).

### Dubbio distinto

- Nel ramo in camera con Howard Sara e Howard si siedono sul letto «with their shoes still on», ma all'uscita Sara «puts her shoes back on». Potrebbe essersele tolte durante la lunga conversazione, senza che il testo lo mostri. [Camera](../game/percorsi/secondi_appuntamenti.rpy#L251) · [Uscita](../game/percorsi/secondi_appuntamenti.rpy#L256).

**Verifiche.** Nessuna correzione. Il controllo della soglia palestra prima di contare la sessione ripete 29.2 e non viene contato di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 32 — Plus One

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **220 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo i moduli esterni. Soglia di 120 superata. Riletti il confronto su Darius, i pranzi alternativi, l'inchiesta, le convocazioni di Barbara, la scala di Howard con il pigiama, la confidenza a Joanie, la bacheca, il telefono e i raccordi con i giorni precedenti; confrontati scheda approvata, decisioni e ledger.

### Problema confermato

1. **32.1 — La telefonata delle 11:50 segue una scena delle 12:10.** Se Sara è stagista, la convocazione casuale di Barbara precede sempre la telefonata di Magnus nel flusso del 32. Quando viene estratta la missione 2, l'ingresso nell'ufficio di Barbara è marcato «12:10 p.m.» e la scena dura almeno dieci minuti, ma subito dopo Magnus chiama alle «11:50 a.m.». La missione 2 è estraibile se non ancora completata e con Interest Barbara ≥ 20 e Corruption ≥ 10. [Ordine del 32](../game/episodio3/ep3_giorno32.rpy#L151) · [Ora della missione](../game/percorsi/barbara_convocazioni.rpy#L113) · [Ora di Magnus](../game/episodio3/ep3_giorno32.rpy#L251) · [Estrazione](../game/percorsi/barbara_convocazioni.rpy#L27).

**Verifiche.** Nessuna correzione. Le altre scene richiamate non hanno prodotto nuove incongruenze confermate; l'eventuale inchiesta lunga che precede la convocazione ripete il problema 26.1 e non viene contata di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 33 — Blowing Smoke

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **104 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo i moduli esterni: **16 sotto la soglia di 120**. Riletti il bivio dell'inchiesta, il terrazzino e il fumo segreto, le convocazioni di Barbara, la scena di Joanie, la palestra, gli incontri di Jacob riusati e i messaggi serali; confrontati ledger, scheda approvata, diario, orari e CG locali.

### Problema confermato

1. **33.1 — L'abito di Sara cambia nelle CG durante l'uscita con Jacob.** Prima dell'invito serale Sara è in camicetta chiara e pantaloni grigi; la CG del locale chiuso la mostra ancora con camicetta chiara sotto il cappotto e pantaloni grigi. Nella CG subito successiva del primo incontro riusato dal 24 indossa un vestito verde, senza passaggio o cambio d'abito. Anche nel ramo del secondo incontro riusato dal 31 compare in maglia bordeaux e jeans. [Abito prima dell'invito](../game/episodio3/ep3_giorno33.rpy#L318) · [Ingresso del primo incontro](../game/percorsi/jacob_incontri.rpy#L47) · [Prima CG interna](../game/percorsi/jacob_incontri.rpy#L57) · [CG del secondo incontro](../game/percorsi/jacob_incontri.rpy#L182) · [Ingresso locale](../game/images/cg/ep3/d33_j4_chiuso.webp) · [Interno del primo incontro](../game/images/cg/ep2/jacob1_02_bancone.webp) · [Interno del secondo](../game/images/cg/ep3/d31_j1_biliardo.webp).

**Verifiche.** Nessuna correzione. Il controllo della soglia palestra prima di contare la sessione ripete 29.2 e non viene contato di nuovo. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 34 — Dress Rehearsal

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **116 battute** nel file giornaliero principale, considerando tutti i rami ed escludendo il modulo esterno di Howard: **4 sotto la soglia di 120**. Riletti telefonata e boutique, progressione di Howard con le scene riusate e lo step dell'abito, Darius, reading, notte e telefono; confrontati ledger, scheda approvata, scelte del 31–33 e CG locali.

### Problemi confermati

1. **34.1 — Sara dice che Joanie non mette mai un bacio nei messaggi, ma ne ha già ricevuto uno.** Se il 31 Sara è uscita con Joanie, il messaggio notturno di Joanie finisce con «x» sia al primo sia al secondo appuntamento. Sara può ugualmente consentire a Joanie di parlare con Josh il 32, ricevere il messaggio «Don't ask x» il 33 e il 34 affermare «You never put a kiss». [Messaggio del 31](../game/episodio3/ep3_giorno31.rpy#L525) · [Scelta del 32](../game/episodio3/ep3_giorno32.rpy#L519) · [Messaggio del 33](../game/episodio3/ep3_giorno33.rpy#L419) · [Battuta del 34](../game/episodio3/ep3_giorno34.rpy#L69).
2. **34.2 — L'abito blu notte compare anche se Sara non l'ha mai comprato.** Il 31 l'abito viene acquistato e registrato solo per il secondo appuntamento con Daniel. Il 34 la CG del reading mostra sempre Sara con l'abito blu notte, anche negli altri rami. La scheda approvata specifica che quell'abito vale solo se Sara lo possiede; altrimenti è previsto maglione con gonna. [Acquisto condizionale](../game/episodio3/ep3_giorno31.rpy#L355) · [CG incondizionata](../game/episodio3/ep3_giorno34.rpy#L281) · [Immagine](../game/images/cg/ep3/d34_e0_biglietti.webp) · [Scheda](narrative/giorno34-scheda-2026-12-12.md#L7).
3. **34.3 — Il telefono si apre dopo che Sara si è addormentata.** Scegliendo «Go home», la scena dice che Sara si addormenta per prima in braccio a Josh. La successiva scena notturna apre obbligatoriamente la sessione interattiva del telefono alle 23:15, senza risveglio o raccordo. Anche la decisione approvata descrive questo ramo come addormentamento abbracciati. [Sonno](../game/episodio3/ep3_giorno34.rpy#L308) · [Sessione](../game/episodio3/ep3_giorno34.rpy#L332) · [Apertura dello schermo](../game/core/telefono_temporizzato.rpy#L221) · [Decisione](decisioni.md#L50).

**Verifiche.** Nessuna correzione. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito.

## Giorno 35 — Friends Who Stay

Lettura statica di Codex sullo stato locale del 14 dicembre 2026, base Git `f7ac557`. **371 battute** nel file giornaliero, considerando tutti i rami; soglia di 120 superata. Riletti il pranzo con Hugo e tutte le sue scelte, l'abito, i tre stati di Daniel, il flashback, i baci, il brindisi, i tre sfottò, il ballo, Magnus, taxi e notte; confrontati ledger, scheda approvata, scelte dei giorni 31–34 e varianti delle CG locali. Nessun modulo narrativo esterno è chiamato dal file giornaliero.

### Problema confermato

1. **35.1 — Il tatuaggio di Greene manca nella variante azzurra della CG.** Il piccolo cerchio nero sull'interno del polso sinistro deve essere visibile nella CG in cui Greene alza il calice. Nella variante dell'abito nero è disegnato sulla pelle; in quella dell'abito azzurro il polso è coperto dalla manica e dal polsino, sul quale compare solo un elemento circolare simile a un gemello. Il codice seleziona la variante secondo l'abito scelto, quindi il segno canonico è visibile soltanto in un ramo. [Selezione della CG](../game/episodio3/ep3_giorno35.rpy#L408) · [Variante azzurra](../game/images/cg/ep3/d35_r5_calice_azzurro.webp) · [Variante nera](../game/images/cg/ep3/d35_r5_calice_nero.webp) · [Decisione](decisioni.md#L110).

### Dubbi distinti

- Il brindisi usa l'aneddoto dei camerieri anche se la telefonata del 32 non è avvenuta e la bozza nota era un elogio astratto. Daniel conosceva comunque il fatto e potrebbe aver cambiato il discorso da solo; perciò non lo conto come errore. [Telefonata condizionale](../game/episodio3/ep3_giorno32.rpy#L283) · [Brindisi incondizionato](../game/episodio3/ep3_giorno35.rpy#L659).
- Sara dice che Lily ha una spilla uguale, ma nelle CG in cui Lily appare non è visibile e non è menzionata prima. Potrebbe averla vista fra le scene o fuori inquadratura. [Lily](../game/episodio3/ep3_giorno35.rpy#L434) · [Battuta](../game/episodio3/ep3_giorno35.rpy#L878) · [CG Lily](../game/images/cg/ep3/d35_r6_lily.webp).

**Verifiche.** Nessuna correzione. Nessuna partita, riproduzione audio o video, lint, test Ren'Py, simulatore o controllo automatico del Continuity Engine eseguito. La versione finale del giorno non è stata verificata con test in questa revisione.

## Chiusura della revisione incrementale

Esaminati i giorni 17–35, uno per volta, confrontando i rispettivi bivi e i fatti dei giorni precedenti. Il registro conserva problemi confermati e dubbi separati, con riferimenti ai file. Nessuna segnalazione è stata corretta; nessun commit o push è stato eseguito. I test e il lint non sono stati concordati né eseguiti durante questa revisione; la versione finale del giorno 35 resta senza test eseguiti in questa sessione.
