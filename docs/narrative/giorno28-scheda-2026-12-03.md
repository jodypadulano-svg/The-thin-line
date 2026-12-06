# Giorno 28 · domenica · scheda (bozza 03/12/2026)

**Stato: Q&A completato il 03/12 (risposte in «Q&A di Jody» in fondo); codice scritto il 03/12 in `ep2_giorno28.rpy` (test `giorno28` non eseguito); le righe [PROPOSTA] sono nel codice come bozza da confermare. Inquadrature, canzone e video da fare.** Le righe **[APPROVATO]** vengono dalle [decisioni approvate del 28](../pianificazione/giorno_28_decisioni_approvate_2026-11-28.md) (28–29/11), dallo [spostamento del confronto al 42](../pianificazione/spostamento_confronto_josh_giorno42_2026-11-28.md) (28/11) e dal [registro](../decisioni.md). Le righe **[PROPOSTA]** sono mie e aspettano il Q&A. Dove una riga e il registro differiscono, vale il registro. Nessun codice, CG o test.

**Regola 0:** nessuna riga di questa scheda deroga al vademecum. Punti da tenere d'occhio: **F2** (Josh non si oppone a Daniel nemmeno a parole: il disagio resta disagio, nessun «gliela farò pagare»), **F3** (niente dettagli anatomici oltre il canone nella scena d'intimità), **A2/A3** (ricordo d'infanzia), **A4** (lo sguardo di Sally sull'abito, già usato il 14), **L1** (Sally Spencer, 49 anni: la scheda `personaggi/madre-sara.md` dice ancora «cognome ed età da definire», vale il vademecum), **A6** (Hugo non compare). Vedi anche la domanda 6 sulle regole di lavoro §7.

Titolo **[APPROVATO 03/12]**: **«Sunday Best»** (l'abito della domenica dai genitori, il comportamento migliore davanti a Sally, la serata tranquilla prima del monitor).

## Fatti in ingresso (Continuity Engine)

- **Data:** domenica 28, ultimo giorno dell'Episodio 2. Niente lavoro, niente sessione d'inchiesta (registro, Inchiesta 28/11). Lunedì 29 inizia l'Episodio 3.
- **Superato (non va scritto):** confronto di Josh sul telefono con Suspicion ≥ 8 (spostato al 42, soglia da rivedere) e invito di Magnus alla villa (rinviato a circa il 65). Vedi «Allineamenti» in fondo.
- **Dal 27 (`ep2_giorno27.rpy`):** `ep2_d27_brava_ragazza` (Corruption −10) o sorriso allo specchio (+1); `ep2_d27_josh_non_come_prima` o Josh +10; `ep2_d27_resoconto` (pentita/felice/a_meta), `ep2_d27_troppo_vicina_<chiave>` / `ep2_d27_lascia_<chiave>`; `ep2_d27_tess`, `ep2_d27_tess_corretta`, `ep2_d27_bagno_racconta`; Mark ha tolto 3 di Suspicion se era > 0. Notte: Josh dorme col braccio su di lei, telefono 23:30–00:00.
- **Telefono:** `ex_t5` «Guess who I ran into» oggi scade dopo il 28. **[APPROVATO 03/12]** Il 28 **niente cellulare**; `ex_t5` resta disponibile **fino al 30** (cambiato il 03/12 in `tools/telefono/ex.txt` e, a mano, in `argomenti_ex.rpy`).
- **Biglietto minatorio:** arriva il 26 a chi ha `ep2_d22_inchiesta_accettata` (stessa condizione della chiamata `ep2_d26_busta`); può essere seguito da `inchiesta_abbandonata` e da `ep2_d26_busta_detta_barbara`. Nel ramo Barbara + abbandono il foglio è chiuso nel cassetto di Barbara.
- **Umiliazione di Josh:** nel codice (`ep2_giorno22.rpy`, lunedì 22) Daniel legge **alla riunione** la scheda del personaggio di D&D che Josh aveva mandato al posto del report («com'è andata coi draghi»). Non è avvenuta durante una serata di D&D. **[APPROVATO 03/12]** Nella scena vale il codice: «la riunione dei draghi»; la formulazione del 29/11 va corretta. Flag: `ep2_d22_consola_josh` / `ep2_d22_irritata_josh`, `ep2_d22_josh_dnd`.
- **Sally e Andrew:** visti solo al pranzo del 14 (a casa di Sara e Josh, con Hugo e Samantha). Sally ha guardato la scollatura dell'abito («I thought you'd save that one for an evening») e in cucina le ha detto di farsi «a plan of your own». Segreto di Sally con Hugo (I7): solo retroscena del 14, **non si rivela il 28**.
- **Howard:** ha la copia delle chiavi e la biancheria (Episodio 1). La telecamera non è mai stata nominata; quando sia stata installata resta da definire (decisioni del 28). Il 28 Howard **non deve sembrare sospetto**.
- **Giorni successivi già decisi:** 29 Magnus propone uno pseudonimo; Barbara l'articolo da una pagina se l'inchiesta non è attiva; Jessica al caffè; sera romanzo. 30 Howard e Josh litigano per gli **scatoloni sul pianerottolo** («lì da giorni»), cena con Josh tranquilla o tesa, telefono per il 31 se non c'è già un appuntamento. 42: confronto di Josh e incidente.
- **Codice:** `SOGLIA_GENTILE_CON_JOSH = 30` (🔒 Josh 30); `corruption()` minimo 0; scheletro del montaggio in `ep1_giorno13.rpy` (`quadro`, `battuta_montaggio`, pulsante «Skip epilogue»).

## Scaletta

### 1. Mattina · casa · partenza
- **[APPROVATO 03/12]** Scena breve, nessuna scelta. Sara si veste per il pranzo. **L'abito cambia con la fascia di Corruption** (stessa fascia del pranzo): bassa, l'abito sobrio della domenica; intermedia, l'abito del 14; alta, qualcosa di più deciso. Con `ep2_d27_brava_ragazza`, sempre l'abito sobrio e un pensiero: «Good girl. Starting with the dress.»
- **[PROPOSTA] Incastro col 30:** scendendo, due scatoloni chiusi accanto alla porta di Howard; Josh li scavalca e borbotta «Again?». Howard non compare, nessun indizio sul contenuto. Prepara il «lì da giorni» del 30 senza rendere Howard sospetto.

### 2. Pranzo · casa dei genitori di Sara
- **[APPROVATO]** Pranzo dai genitori di Sara con **Sally** e **Josh** (e Andrew, padrone di casa). Scena quotidiana, **niente nuova sequenza di consigli sentimentali**, niente grandi colpi di scena.
- **[APPROVATO] Bivio secondo la Corruption:** bassa → pranzo sereno, Sally riconosce la figlia di sempre · intermedia → Sally coglie più disinvoltura e ci scherza · alta → Sally nota un cambiamento più marcato, **senza condannarlo**.
  - **[APPROVATO 03/12] Soglie:** bassa < 20 · intermedia 20–39 · alta ≥ 40 (40 è la soglia dello sfottò del jazz club del 24). Il −10 dello specchio del 27 può far scendere di fascia: è voluto.
- **[PROPOSTA] Ricordo d'infanzia (A2, A3):** Andrew, impacciato, tira fuori un aneddoto: a otto anni Sara scriveva un «giornalino» di storie sul cane dei vicini e lo firmava con un nome inventato. Sally lo corregge su un dettaglio, lui cede subito. Nessuna scelta. **Incastro col 29:** il nome inventato prepara la proposta dello pseudonimo di Magnus.
- **[PROPOSTA] Cucina, dopo il pranzo** (richiamo al 14): Sally e Sara al lavello. Sally: «Did you make a plan of your own, then?» La sua battuta segue la fascia (bassa: soddisfatta che non sia cambiato niente; intermedia: scherza sulla figlia «suddenly so sure of herself»; alta: la guarda un attimo di troppo, «You look... well. Different. It suits you.», senza giudizio e senza alludere a sé). **[APPROVATO]** le tre risposte:
  - minimizzare («Nothing's changed, Mum.») → nessun effetto;
  - scherzare → nessun effetto;
  - aprirsi (il romanzo, il giudizio di Magnus, la palestra; mai gli uomini) → **[APPROVATO 03/12] Confidence +1**, flag `ep2_d28_sally_aperta`.
  - **[APPROVATO 03/12]** Nessun indizio sul segreto di Sally con Hugo, nessun retroscena.
  - Flag `ep2_d28_sally_risposta` (minimizza/scherza/apre) per l'Episodio 3, dove Sally può riconoscersi nella figlia.
- **[APPROVATO] Josh può reagire secondo la Suspicion.** **[PROPOSTA]** Josh è a tavola, non in cucina: se la fascia è intermedia o alta e Suspicion > 0, una riga di pensiero di Sara su come lui ride un secondo dopo gli altri; con Suspicion 0 ride con loro. Nessun effetto numerico, nessun accenno al 24.
- **[APPROVATO 03/12]** Niente telefono al pranzo (il 28 niente cellulare).

### 3. Pomeriggio · casa · romanzo e biglietto
- **[APPROVATO]** Rientrata a casa con Josh, Sara scrive il romanzo per una parte del pomeriggio.
  - **[APPROVATO 03/12]** Una CG e due righe; la pagina riflette la scelta allo specchio (sorriso: una pagina più audace che la sorprende; brava ragazza: una pagina gentile che le sembra un po' finta). La riscrittura vera nel nuovo tono resta rinviata, come già deciso il 27 (domanda 8).
- **[APPROVATO]** **Solo con il biglietto ricevuto** (`ep2_d22_inchiesta_accettata`), scelta: raccontarlo a Josh o no. Se glielo dice, Josh si preoccupa e ne parlano; se tace o non c'è biglietto, la conversazione salta.
  - **[APPROVATO 03/12] Effetti:** raccontarlo → **Josh +1**, flag `ep2_d28_busta_detta_josh` · tacere → nessun effetto, flag `ep2_d28_busta_taciuta`.
  - **[APPROVATO 03/12] Varianti di Josh:** inchiesta abbandonata → sollievo («Good. Then it's over.»); inchiesta attiva → **le chiede di lasciar perdere**. Nessuna scelta: Sara non promette niente e decide nei giorni successivi (il 29 le piste restano disponibili). **[PROPOSTA]** Flag `ep2_d28_josh_chiede_smettere`, letto il 29–30 se l'inchiesta continua. Se `ep2_d26_busta_detta_barbara`, Sara può dire che Barbara lo sa già.

### 4. Tardo pomeriggio · intimità
- **[APPROVATO]** Prima di cena, momento d'intimità. **In tutti i rami Josh è deconcentrato e non raggiunge l'erezione.** Il silenzio di Sara cambia solo la motivazione:
  - biglietto detto → Josh lo attribuisce alla paura per lei;
  - biglietto taciuto o assente → Josh lo attribuisce al disagio per l'umiliazione da parte di Daniel **alla riunione del 22** (la scheda di D&D letta ad alta voce; approvato 03/12). **F2:** Josh non dice che affronterà Daniel. **[PROPOSTA]** Con `ep2_d22_consola_josh`: «You were so good about it on Monday. I just can't stop hearing them laugh.»
- **[APPROVATO]** Sara può rassicurarlo o mostrare disappunto; niente lite grossa.
  - **[APPROVATO 03/12] Effetti** (come il 22): rassicurarlo 🔒 Josh 30 → **Josh +3** · disappunto → **Josh −3, Corruption +1**. Flag `ep2_d28_intimita` (rassicura/delusa).
  - **[PROPOSTA]** Nel ramo «disappunto + motivo Daniel», con Interest Daniel ≥ 25 (soglia «progredito» del 27), una riga di pensiero di Sara su Daniel, senza giudizio del narratore.
  - **[APPROVATO 03/12] Regia:** **scena esplicita di Sara**, per i patron. La parte esplicita va in **LM Studio** (Claude scrive solo struttura e brief, regole di lavoro §7). Vincoli del brief: Sara desidera e si gode il momento e sorride (§7, Patreon); **nessun esito positivo dell'atto con Josh** (decisione 29/11); F3 senza dettagli oltre il canone; Sara non prova disagio durante l'atto: il fallimento è di Josh, la reazione di Sara (rassicurare/disappunto) viene dopo che lui si è fermato.
  - **[APPROVATO 03/12] Sequenza:** (1) Josh le fa i preliminari orali, Sara è eccitata (esplicito); (2) lei lo prende in mano, ma lui non ha l'erezione (esplicito, F3); (3) scelta rassicurarlo / disappunto; (4) Josh va di là; (5) **Sara si masturba** (esplicito).
  - **[APPROVATO 03/12] A chi pensa:** il giocatore sceglie fra **Josh**, **nessuno in particolare** o **un altro personaggio**, che **scrive con la tastiera**. Chi viene pensato riceve **Interest +5** (nessun effetto con «nessuno in particolare»). Il montaggio alterna una CG di Sara che si masturba e una CG del volto di quella persona, **sempre più veloce** fino all'orgasmo.
  - **[APPROVATO 03/12] Nome scritto:** si riconoscono nome e cognome (maiuscole e minuscole indifferenti), niente soprannomi. **Nove percorsi visibili** (Josh, Simon, Jacob, Darius, Daniel, Joanie, Magnus, Howard, Barbara): +5, anche Barbara senza `sara_stagista` e i percorsi chiusi. **Hugo:** accettato, +5 **nascosto**, nessun riferimento al percorso segreto. **Personaggi noti senza percorso** (Roberta, Jessica, Mark, Samantha, Sally, Andrew, Tess…): accettati, volto mostrato, nessun Interest. Nome sconosciuto: la domanda si ripete. **[APPROVATO 03/12] CG dei volti:** solo primi piani ritagliati da CG già esistenti, per tutti; nessuna immagine nuova. Flag `ep2_d28_pensa` (chiave o `nessuno`).

### 5. Sera · cena e film
- **[APPROVATO]** Cenano insieme, **poi** guardano un film a casa. A cena **niente mercoledì 24**: il confronto è rimandato al 42. Clima relativamente tranquillo, in contrasto con il monitor finale.
- **[APPROVATO 03/12] Il film** è quello del loro primo appuntamento: Josh l'ha ritrovato e lo mette su senza dirlo. Recupera in piccolo la «sorpresa romantica legata al primo appuntamento» del calendario (Nuovo 9), senza una scena in più e senza scelte. Nessuna scelta; Sara si addormenta quasi sul divano.
  - Con `ep2_d27_josh_non_come_prima`: una riga di pensiero («It's the same film. It's not the same us.») · con Josh +10 al 27: Sara gli si stringe addosso.

### 6. Notte · letto
- **[APPROVATO 03/12]** Nessuna finestra telefonica: dopo il film Sara va a dormire.
- **[APPROVATO]** Sara si corica e si addormenta: punto di partenza del montaggio.

### 7. Epilogo · montaggio musicale
- **[APPROVATO]** Lungo montaggio malinconico nello stile dell'Episodio 1 (panoramiche laterali, pulsante «Skip epilogue»). Immagini: **Joanie e Simon** in palestra, intimità · **Magnus** che fissa una parete, stacco su **un'unica foto di Sara cerchiata di rosso** · **Roberta** di notte che si sfila serena un collare di pelle, lo posa sul comodino, spegne la luce · **Jacob** che guida di notte, e basta · **Darius** a casa che legge un libro normale · **Daniel** al pianoforte, virtuoso e abbandonato, circa 10 secondi, **il piano non si sente** · **Sara** che si corica e si addormenta.
- **[APPROVATO 03/12] Ordine:** Sara si addormenta è l'**ultima scena della giornata, prima del montaggio** (con la sua musica); poi parte la canzone e il montaggio si apre con **Magnus e la foto** (così il collegamento col monitor non è immediato) → Jacob → Darius → Daniel → Roberta → Joanie e Simon → nero → video del monitor. Nessuna battuta a schermo. Sulla parete di Magnus ~~solo la foto di Sara~~ **(cambiato 03/12, Jody)** tante foto in bianco e nero, tutte sfocate; l'unica a fuoco e a colori è quella di Sara, cerchiata di rosso.
- **[APPROVATO 03/12]** Darius legge *The Quiet Room* (il libro del 24) in tutti i rami; il manoscritto di Sara non si vede.
- **[APPROVATO 03/12]** **Canzone nuova con testo** `chiusura_ep2`, adatta a chiudere l'Episodio 2 (prompt in `docs/prompt-audio.md`). ~~Malinconica, voce femminile come `chiusura_ep1`~~ **(cambiato 03/12, Jody)** non malinconica, per non ripetere l'Episodio 1: Jody l'ha generata su Mureka, «Episode II», 2:31 (`game/audio/musica/chiusura_ep2.mp3`). Suona **una volta sola** sul montaggio e **finisce durante il video del monitor** (15 s): quadri allungati a ~132 s, sincronizzati sulla posizione del brano; con «Skip epilogue» la canzone salta al finale.
- Howard, Barbara, Hugo e Josh **non** sono nel montaggio (lista approvata). Va bene così: Howard assente non attira l'attenzione su di lui.

### 8. Cliffhanger
- **[APPROVATO]** Ambiente buio, primo piano di **un monitor con Sara addormentata nel suo letto**, ripresa in diretta da una telecamera nella sua camera. **Nessuno di chi guarda**: niente volto, mani, indizi. Taglio a nero, fine dell'Episodio 2. Il colpevole previsto (Howard) **non si rivela**; minaccia e telecamera restano trame distinte, senza confermare né smentire il nesso.
- **[APPROVATO 03/12] Regia:** **un breve video in coda al montaggio**, da cui si capisce che la ripresa è **in diretta**. **[PROPOSTA]** Inquadratura dall'angolo alto della camera (riferimento `casa_camera_mattina`), grana da videosorveglianza, Sara che respira e si gira nel sonno. Poi taglio a nero, fine dell'Episodio 2. **[APPROVATO 03/12] Nessun teaser** «Next time».

## Incastri con il 29–30 e oltre (tutti [PROPOSTA])
- Ricordo del giornalino firmato con un nome inventato → pseudonimo di Magnus il 29.
- Scatoloni accanto alla porta di Howard → litigio sul pianerottolo del 30 («lì da giorni»).
- `ep2_d28_busta_detta_josh` → il 29–30, se l'inchiesta è attiva, Josh può chiederle «Where are you today?» (riga, nessun effetto); il 30 a cena colora il «tranquilla/tesa».
- `ep2_d28_intimita` e il motivo «Daniel» → materiale per il confronto del 42, senza anticiparlo.
- `ep2_d28_sally_risposta` → Sally nell'Episodio 3 (eventuale riconoscersi nella figlia, I7).

## Flag
- **Letti:** `sara_corruption`, `josh_suspicion`, `interest_josh`, Interest Daniel, `ep2_d22_inchiesta_accettata`, `inchiesta_abbandonata`, `ep2_d26_busta_detta_barbara`, `ep2_d22_consola_josh`, `ep2_d27_brava_ragazza`, `ep2_d27_josh_non_come_prima`, `ep2_d27_tess` (telefono).
- **Scritti [PROPOSTA]:** `ep2_d28_sally_risposta`, `ep2_d28_sally_aperta`, `ep2_d28_busta_detta_josh`, `ep2_d28_busta_taciuta`, `ep2_d28_josh_chiede_smettere`, `ep2_d28_intimita`, `ep2_d28_motivo_josh` (busta/daniel), `ep2_d28_pensa`.

## Allineamenti documentali (fatti il 03/12 col codice)
- `docs/mese-1.md`, riga del 28: segnata come superata, rimanda a questa scheda.
- `calendario-giorni22-35`, righe del 28: sorpresa di Josh → film dopo cena; confronto/villa barrati.
- `giorno_28_decisioni_approvate`: «durante la serata di Dungeons & Dragons» → riunione del 22.
- Scheda del 27 e ledger `day-27`: consumatori del 28 corretti, `ex_t5` fino al 30.
- **Da fare:** `personaggi/madre-sara.md` (cognome ed età ora fissati dal vademecum, L1).

## Domande aperte
1. ~~Titolo~~ · 2. ~~Sorpresa di Josh~~ (risposte nel Q&A).
3. ~~Fasce di Corruption~~ (risposta nel Q&A).
4. ~~Umiliazione di Josh~~ (risposta nel Q&A).
5. ~~Biglietto~~ (risposta nel Q&A).
6. ~~Intimità, effetti e regia~~ (risposta nel Q&A).
6b. ~~Parte esplicita~~ (risposta nel Q&A).
7. ~~Sally~~ (risposta nel Q&A).
8. ~~Romanzo~~ (risposta nel Q&A).
9. ~~Montaggio~~ · 10. ~~Monitor~~ (risposte nel Q&A).
11. ~~Telefono~~ (risposta nel Q&A).
12. ~~Teaser~~ (risposta nel Q&A).
13. ~~Nome scritto~~ (risposta nel Q&A).
14. ~~Volti~~ (risposta nel Q&A).
15. ~~Sara si addormenta~~ (risposta nel Q&A).
16. ~~Canzone~~ (risposta nel Q&A).

Nessuna domanda aperta.

## Q&A di Jody (03/12)
1. **Titolo:** «Sunday Best».
2. **Sorpresa di Josh:** recuperata col film del primo appuntamento dopo cena.
3. **Fasce di Corruption:** < 20 / 20–39 / ≥ 40; l'abito della mattina segue la fascia.
4. **Umiliazione:** alla riunione del 22, come nel codice; correggere la pianificazione.
5. **Biglietto:** dirlo Josh +1; con l'inchiesta attiva Josh le chiede di smettere, senza scelta.
6. **Intimità:** rassicurarlo Josh +3 · disappunto Josh −3, Corruption +1; scena esplicita di Sara per i patron (LM Studio).
6b. **Parte esplicita:** preliminari orali di Josh, Sara eccitata; lei lo prende in mano, nessuna erezione; Josh va di là e Sara si masturba. A chi pensa: Josh, nessuno in particolare o un nome scritto con la tastiera; +5 a chi pensa; montaggio alternato Sara / volto, sempre più veloce.
7. **Sally:** aprirsi Confidence +1; nessun indizio su Hugo.
8. **Romanzo:** CG e due righe secondo lo specchio del 27; riscrittura ancora rinviata.
9. **Montaggio:** come proposto, ma con Magnus per primo.
10. **Monitor:** breve video in coda, si capisce che è in diretta; nuova canzone con testo per chiudere l'Episodio 2.
11. **Telefono:** il 28 niente cellulare; `ex_t5` scade il 30.
12. **Teaser:** niente.
13. **Nome scritto:** accettati tutti i personaggi noti; +5 ai nove percorsi (Hugo +5 nascosto), solo volto per gli altri; nomi sconosciuti ripetono la domanda.
14. **Volti:** riuso di CG esistenti per tutti.
15. **Sara si addormenta:** scena prima del montaggio, che si apre con Magnus.
16. **Canzone:** testo proposto da Claude, copre anche il video del monitor.

## Note tecniche (dopo il via)
- File `game/episodio2/ep2_giorno28.rpy`, `call ep2_d28` in `ep2_flusso.rpy` e chiusura dell'episodio (salvataggi compatibili: sistema di gioco §8), preset `debug_d28`, test `giorno28`, ledger `day-28` con consumatori 29, 30, 42 ed Episodio 3, controlli del Continuity Engine prima del commit.
- **Luogo nuovo:** casa dei genitori di Sara (sala da pranzo e cucina), da generare come riferimento. **Inquadrature nuove** (stima ~25): abito e scatoloni, tavola, ricordo di Andrew, cucina ×3 fasce, scrittura ×2, busta con Josh, intimità (inizio, preliminari, mano, reazione ×2, Sara sola, primi piani ritagliati da CG esistenti per il montaggio alternato), **due brief NSFW** in `docs/nsfw/brief/` (Josh; Sara da sola), cena, film, letto, 6 quadri del montaggio, **video del monitor**. Canzone con testo `chiusura_ep2`. Inserimento del nome con `renpy.input` e tabella dei nomi riconosciuti.
- Il 29 resta la verifica retrospettiva dell'inchiesta 22–28 (calendario, decisione del 03/12): il 28 non aggiunge piste.
