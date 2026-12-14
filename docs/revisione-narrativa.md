# The Thin Line — Registro delle possibili correzioni narrative

**Ambito:** giorni 1–24 inclusi, episodi 1 e 2; revisione giorno per giorno, dei bivi interni e della continuità con le giornate precedenti. Incluse le anomalie visive segnalate dall’autore.
**Data di apertura:** 30 novembre 2026. **Sorgente:** ramo `main` del repository GitHub.
**Stato:** revisione in corso. Le correzioni applicate sono indicate nelle rispettive voci. Le proposte devono essere riesaminate dall'autore prima dell'applicazione.

## Anomalie individuate

### N-001 — Data di chiusura del contratto Harrow
- **Classificazione:** contraddizione cronologica; priorità media.
- **Percorso:** tutti i percorsi; pranzo di famiglia del giorno 14.
- **Evidenze:** [giorno 12, righe 125 e 382](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno12.rpy#L125): venerdì, Josh deve restare al lavoro per il contratto e torna alle 20:10. [Giorno 13, righe 259–260](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L259): Daniel annuncia che il contratto è stato chiuso il giorno prima alle 20, cioè venerdì. [Giorno 14, scena `ep2_d14_pranzo`](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno14.rpy): Hugo parla correttamente di venerdì; Josh lo corregge dicendo che era giovedì. Anche l'eventuale difesa di Josh da parte di Sara rimanda a giovedì.
- **Correzione proposta:** conservare venerdì alle 20 come data canonica; far correggere a Josh l'attribuzione del merito a Daniel, non il giorno della chiusura. Adeguare anche il riferimento a giovedì nella variante in cui Sara lo difende. Preservare il senso della scena e la dinamica padre–figlio.
- **Stato:** sistemata. Al pranzo del giorno 14 Josh rivendica il lavoro sul contratto chiuso venerdì. Se Sara interviene, Josh riesce a finire la frase.

### N-002 — Quando Josh ha letto il manoscritto
- **Classificazione:** contraddizione cronologica; priorità bassa.
- **Percorso:** giorno 16, scelta di confidarsi con Joanie in cucina, indipendentemente dalla reazione al confronto del giorno 15.
- **Evidenze:** [giorno 15, righe 122–139](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno15.rpy#L122-L139): lunedì sera Josh dice «It was open yesterday. I sat down and read it.»; dunque la lettura risale a domenica. [Giorno 16, scena `ep2_d16_cena`](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno16.rpy): martedì Sara dice a Joanie che Josh ha letto il manoscritto «last night», cioè lunedì.
- **Correzione proposta:** distinguere la lettura della domenica dalla scoperta del lunedì. Esempio: «[nome_compagno] read the draft on Sunday. I only found out last night.»
- **Stato:** sistemata. Il martedì Sara dice a Joanie che Josh ha letto il manoscritto domenica, come lui le aveva raccontato lunedì sera.

### N-003 — Pranzo con Daniel annullato ma trattato come mai fissato
- **Classificazione:** contraddizione condizionale; priorità media.
- **Percorso:** giorno 13 «Maybe», giorno 15 litigio con Josh (pranzo confermato), giorno 18 scelta di annullarlo.
- **Evidenze:** [giorno 15, righe 194–209](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno15.rpy#L194-L209): Daniel conferma espressamente giovedì. [Giorno 18, righe 73–93 e 145–152](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno18.rpy#L145-L152): dopo l'annullamento, la scena del pranzo alla scrivania usa comunque «One day. Daniel never said which day.» se era stato scelto «Maybe».
- **Correzione proposta:** distinguere il pranzo mai fissato dal pranzo annullato; nel secondo caso Sara ripensa alla propria decisione di annullare, senza negare l'accordo.
- **Stato:** sistemata. Se Sara annulla il pranzo, alla scrivania ripensa alla scusa data a Daniel. Il pensiero sulla data compare solo se il suo "Maybe" resta in sospeso.

### N-004 — Ultimo messaggio di Josh: martedì oppure lunedì?
- **Classificazione:** contraddizione testuale e possibile incoerenza con telefono dinamico; priorità bassa.
- **Percorso:** giorno 18, pranzo confermato, promessa del giorno 13 di avvisare Josh.
- **Evidenze:** [giorno 18, righe 95–105](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno18.rpy#L95-L105): «The last message is from Tuesday, a photo of a sandwich. Nothing since Monday night.» Le due indicazioni si contraddicono nella stessa frase; il riferimento fisso potrebbe inoltre non rispettare eventuali conversazioni telefoniche precedenti.
- **Correzione proposta:** eliminare il riferimento rigido alla data dell'ultimo messaggio, oppure calcolarlo dallo storico reale. Mantenere la promessa di Sara di informarlo.
- **Stato:** sistemata. Sul bus Sara apre la chat di Josh per mantenere la promessa. La scena ora funziona con qualsiasi storico dei messaggi.

### N-005 — Barbara consiglia di fare colazione domani per un appuntamento di oggi
- **Classificazione:** contraddizione temporale nel dialogo; priorità bassa.
- **Percorso:** giorno 22, accettazione dell'inchiesta su Nadia Reyes.
- **Evidenze:** [giorno 22, righe 92–96](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno22.rpy#L92-L96): l'appuntamento è lunedì alle 13, Sara precisa «It's today»; Barbara risponde «Then you'd better eat a big breakfast tomorrow. You won't have lunch today.»
- **Correzione proposta:** «Then I hope you had a big breakfast. You won't have lunch today.» Salvo che l'autore intenda la frase originale come battuta surreale.
- **Stato:** sistemata. Barbara risponde "Then I hope you had a big breakfast." quando Sara scopre che l'appuntamento sul fiume si tiene quello stesso giorno.

### N-006 — Josh avrebbe evitato di chiedere delle pagine dopo il litigio
- **Classificazione:** incoerenza condizionale di dialogo; priorità media.
- **Percorso:** litigio del giorno 15, scelta di restare vicina a Josh a cena il giorno 16, mattina del giorno 20.
- **Evidenze:** [giorno 16, scena ep2_d16_cena](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno16.rpy): Josh dice che voleva sapere com'era andata e Sara lo invita a chiedere; lui domanda come si è sentita dopo l'invio. [Giorno 20, righe 53–54](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno20.rpy#L53-L54): il narratore sostiene che Josh non chiede delle pagine da lunedì. La frase può essere intesa come riferita al contenuto anziché all'invio, ma il testo non lo chiarisce.
- **Correzione proposta:** precisare che Josh non le ha chiesto di leggere le pagine, né del loro contenuto; in alternativa distinguere il percorso di riavvicinamento del martedì.
- **Stato:** sistemata. Dopo il litigio Josh evita di chiedere di leggere le pagine. Resta coerente anche la conversazione del martedì su come Sara si sia sentita dopo averle inviate.

### V-001 — Invito di Magnus per sabato: possibile scena di raccordo mancante
- **Classificazione:** verifica aperta, non contraddizione confermata; priorità media.
- **Evidenze:** il giorno 15 Sara invia le cinquanta pagine. Il giorno 18, righe 205–207, dice a Daniel di avere appuntamento sabato; anche il giorno 20 Josh ne è al corrente. Nei blocchi dei giorni 16–17 e nella chat principale di Magnus esaminati non è emerso un invito obbligatorio esplicito. Non è stato escluso che esista in un altro script, o che il salto temporale sia voluto.
- **Proposta:** verificare tutti gli altri file telefonici e l'eventuale invito già formulato al giorno 13; se manca, inserire un breve raccordo obbligatorio, anche solo narrato, valido anche senza pranzo con Daniel.
- **Stato:** sistemata. Al rientro dal lavoro del giorno 17 Magnus invita Sara via email in casa editrice per sabato alle dieci. Sara conferma in tutti i percorsi.

### N-007 — Giorno 1: doppia cena nel percorso con Josh
- **Classificazione:** contraddizione condizionale; priorità media.
- **Percorso:** sera del giorno 1, scelta «Close the laptop and spend the evening with him» (Josh ≥ 30), seguita da una delle due opzioni di cena.
- **Evidenze:** [giorno 1, righe 253–285](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno01.rpy#L253-L285). Sara propone divano e pasta, con CG dei due sul divano con ciotole di pasta. Subito dopo, senza condizione, compare il menu Dinner: Sara rimette la pasta in frigorifero e prepara il risotto, oppure ordina una pizza. Non è spiegato il passaggio fra i due pasti.
- **Correzione proposta:** nella prima scelta mostrare solo la decisione di trascorrere la serata con Josh, senza anticipare un pasto; lasciare al menu Dinner la scelta effettiva della cena. In alternativa, saltare il secondo menu se la pasta è già stata servita, valutando le conseguenze sulle statistiche. La stessa CG della pasta è riutilizzata per l'opzione pizza: controllare l'immagine prima di decidere se sostituirla.
- **Stato:** sistemata. La scelta sul portatile riguarda la serata con Josh. La cena si decide una sola volta, con il risotto in cucina o la pizza sullo sfondo del soggiorno.

### N-008 — Giorno 2: Sara ricorda il risotto anche se la sera prima ha ordinato pizza
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Percorso:** giorno 1, scelta «Order a pizza»; giorno 2, pausa pranzo, scelta «Send sweet messages to [nome_compagno]».
- **Evidenze:** [giorno 1, righe 272–285](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno01.rpy#L272-L285): la cena può essere risotto o pizza. [Giorno 2, righe 51–57](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno02.rpy#L51-L57): Sara scrive «Thinking about you. And about the risotto. Mostly about you.»; Josh risponde con un cuore e una ciotola di riso, senza distinguere la scelta del giorno precedente.
- **Correzione proposta:** registrare il piatto scelto al giorno 1 e adattare sia il messaggio sia la risposta; in alternativa, usare un riferimento affettuoso alla serata senza nominare il cibo.
- **Stato:** sistemata. Il giorno 1 registra il piatto scelto. Il giorno 2 i messaggi ricordano il risotto o il film della serata pizza; per i vecchi salvataggi Sara manda un saluto affettuoso senza riferimenti alla cena.

### N-009 — Giorno 2: Simon conosce già il nome di Sara senza una presentazione mostrata
- **Classificazione:** possibile lacuna di raccordo, non contraddizione certa; priorità bassa.
- **Percorso:** prima visita in palestra, tutte le varianti.
- **Evidenze:** [giorno 2, righe 254–294](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno02.rpy#L254-L294): Joanie indica Simon, che saluta da lontano; Sara risponde con un sorriso o un cenno, senza che il suo nome venga pronunciato. [Righe 322–333](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno02.rpy#L322-L333): Simon la chiama Sara e Joanie osserva che si è ricordato il nome dopo un solo saluto.
- **Correzione proposta:** inserire una breve presentazione durante il primo saluto, oppure chiarire che Joanie aveva già parlato a Simon di Sara o che aveva visto l'iscrizione. Quest'ultima possibilità è già compatibile con quanto raccontato da Joanie al giorno 1.
- **Stato:** sistemata. Joanie presenta Sara a Simon durante il primo saluto, prima della scelta tra sorriso e cenno.

### N-010 — Giorno 3: il vino ordinato da Sara non coincide con quello del dialogo
- **Classificazione:** incoerenza condizionale di dialogo; priorità bassa.
- **Percorso:** cena aziendale, scelta «Order something else, just for herself», seguita da «Change the subject, gracefully».
- **Evidenze:** [giorno 3, righe 183–202](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno03.rpy#L183-L202): Daniel ordina il rosso per la tavola, ma Sara può ordinare per sé un risotto e un bicchiere di bianco. [Righe 275–281](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno03.rpy#L275-L281): Sara dice «This wine is wonderful. Who chose it?»; Daniel risponde «I did. Obviously» e descrive il suo rosso. Il dialogo è identico anche quando Sara ha ordinato il bianco da sola. Non è mostrato che abbia assaggiato il rosso.
- **Correzione proposta:** usare la condizione `ep1_d3_ordina_da_sola` già esistente e adattare le battute, oppure farle chiedere del rosso servito agli altri, senza sostenere di averlo bevuto. Conservare la funzione della scena: Daniel riesce comunque a riportare la conversazione sulla propria superiorità e su Josh.
- **Stato:** sistemata. Sara chiede a Daniel cosa gli abbia fatto ordinare di nuovo il rosso. Dal 13/12 beve il rosso anche con il risotto (N-119).

### N-011 — Giorno 4: il ricordo di Jessica risale a due o tre mesi prima
- **Classificazione:** probabile incoerenza cronologica; priorità bassa.
- **Percorso:** tutte le varianti del giorno 4.
- **Evidenze:** [giorno 1, righe 174–176](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno01.rpy#L174-L176): Sara ricorda Jessica durante la sua prima settimana, tre mesi prima, e il pranzo in cui discussero di Anna Karenina. [Giorno 4, righe 55–62](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno04.rpy#L55-L62): ripensa a Jessica che indossava cardigan e discuteva con lei di Anna Karenina per un intero pranzo, collocando il ricordo due mesi prima. Sembra essere lo stesso episodio, salvo che abbiano avuto due discussioni distinte.
- **Correzione proposta:** uniformare il riferimento a tre mesi, oppure usare una formula non temporale («When I first met her»).
- **Stato:** sistemata. Sara colloca il pranzo su Anna Karenina tre mesi prima, nella prima settimana di Jessica in redazione.

### N-012 — Giorno 4: il secondo cocktail dopo aver rifiutato il primo
- **Classificazione:** incoerenza condizionale di dialogo; priorità bassa.
- **Percorso:** aperitivo accettato il giorno 1; rifiutare il cocktail di Barbara e chiedere acqua, poi scegliere «Let herself go».
- **Evidenze:** [giorno 4, righe 194–230](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno04.rpy#L194-L230): la prima scelta distingue il cocktail dall'acqua (`ep1_d4_drink_barbara`), ma la seconda usa sempre «Why not. One more» e «The second glass goes down easier than the first», dando l'impressione che Sara abbia già bevuto un cocktail. Il testo non chiarisce che la prima bevanda era acqua.
- **Correzione proposta:** mantenere la scelta di lasciarsi andare, ma nel ramo dell'acqua scrivere una battuta che espliciti il passaggio al primo cocktail; adeguare la descrizione del bicchiere. Il ramo in cui ha già bevuto il cocktail può restare invariato.
- **Stato:** sistemata. Dopo l'acqua Sara può restare sull'acqua oppure ordinare il suo primo cocktail rosa. A casa ricorda a Josh se lo ha ordinato lei.

### N-013 — Giorno 5: Sara racconta di aver stretto la mano di Josh anche se non l'ha fatto
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Percorso:** giorno 3, scelta «Change the subject, gracefully»; giorno 5, nessuna risposta diretta a Daniel in ufficio, uscita con Joanie.
- **Evidenze:** [giorno 3, righe 254–281](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno03.rpy#L254-L281): Sara può stringere la mano di Josh (`ep1_d3_mano_josh`) oppure cambiare argomento. [Giorno 5, righe 222–242](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno05.rpy#L222-L242): in assenza di risposte dirette a Daniel, Sara dice sempre «I squeezed his hand under the table.»
- **Correzione proposta:** distinguere il ramo `ep1_d3_mano_josh` dal ramo in cui Sara cambia argomento, adattando anche la reazione di Joanie.
- **Stato:** sistemata. Quando Sara non ha risposto direttamente a Daniel, racconta a Joanie il gesto della mano o il diversivo del vino secondo la scelta fatta a cena.

### N-014 — Giorno 5: Sara ripensa a una frase che Joanie potrebbe non aver pronunciato
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Percorso:** nessuna risposta diretta a Daniel nei giorni 3 e 5, uscita con Joanie al giorno 5.
- **Evidenze:** [giorno 5, righe 223–242](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno05.rpy#L223-L242): Joanie dice «Men like that are bored to death ... Then one day someone says no...» soltanto se Sara ha risposto a Daniel in almeno una delle due occasioni. [Righe 277–285](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno05.rpy#L277-L285): Sara ripensa comunque a quella frase al rientro.
- **Correzione proposta:** condizionare il pensiero finale allo stesso ramo; in alternativa far pronunciare a Joanie una versione della frase anche nell'altro percorso.
- **Stato:** sistemata. Al rientro Sara ricorda la frase sugli uomini come Daniel solo se gli ha risposto a cena o in ufficio. Negli altri casi ripensa al commento di Joanie e ai venti minuti trascorsi a parlare di lui.

### N-015 — Giorno 5: il risotto della cena aziendale è dato per scontato
- **Classificazione:** possibile incoerenza condizionale; priorità bassa.
- **Percorso:** giorno 3, scelta del menu degustazione di Daniel anziché ordinare il risotto; giorno 5, uscita con Joanie.
- **Evidenze:** [giorno 3, righe 183–202](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno03.rpy#L183-L202): il risotto è l'ordinazione alternativa di Sara. [Giorno 5, righe 193–204](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno05.rpy#L193-L204): Sara riassume sempre la cena con «It was a dinner. Risotto. Speeches.» Non sappiamo se il menu degustazione contenga effettivamente un risotto.
- **Correzione proposta:** usare un riferimento generico alla cena oppure distinguere tramite `ep1_d3_ordina_da_sola`.
- **Stato:** sistemata. Quando Joanie chiede della cena aziendale, Sara ricorda il risotto se ha ordinato per conto suo e il menu degustazione se ha lasciato scegliere Daniel.

### N-016 — Giorno 5: le scarpe di Sara nel racconto di Howard
- **Classificazione:** possibile lacuna di raccordo; priorità bassa.
- **Percorso:** giorno 4, aperitivo senza scegliere «Let herself go»; giorno 5, fermarsi a parlare con Howard.
- **Evidenze:** [giorno 4, righe 311–321](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno04.rpy#L311-L321): Sara si toglie le scarpe in corridoio esplicitamente solo se `ep1_d4_lasciarsi_andare`. [Giorno 5, righe 63–71](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno05.rpy#L63-L71): Howard allude alle scarpe in mano in ogni percorso dell'aperitivo, e Sara pensa che l'abbia sentita togliersi le scarpe. Il gesto potrebbe essere avvenuto fuori scena anche nella variante sobria; la strana conoscenza di Howard è invece chiaramente intenzionale.
- **Correzione proposta:** mantenere il segnale inquietante su Howard, ma mostrare il gesto in entrambe le varianti oppure differenziare ciò che lui dice secondo la scelta precedente.
- **Stato:** sistemata. Dopo l'aperitivo Sara si toglie le scarpe sul pianerottolo in entrambe le varianti. La risata in corridoio resta legata alla scelta di lasciarsi andare.

### N-017 — Giorno 6: Sara risponde alla battuta sulla maglietta sbagliata
- **Classificazione:** incoerenza condizionale certa; priorità bassa.
- **Percorso:** giorno 2, Sara indossa il top nero di Joanie (`ep1_top_joanie`); giorno 6, sceglie il vestito grigio (`ep1_d6_vestito_sobrio`).
- **Evidenze:** [giorno 2, righe 231–249](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno02.rpy#L231-L249): Sara sceglie tra la maglietta larga (che Joanie chiama «tent») e il top nero; Simon la vede soltanto dopo la scelta. [Giorno 6, righe 179–191](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno06.rpy#L179-L191): con il vestito grigio Simon distingue correttamente il top dalla maglietta, ma Sara risponde in entrambi i casi «The tent is resting. It had a hard week.» Se indossava il top, Simon non ha parlato della maglietta larga e non l'ha vista indossarla.
- **Correzione proposta:** lasciare la risposta sul «tent» soltanto nel ramo della maglietta larga; nel ramo del top nero usare una risposta coerente con il suo abbigliamento precedente, mantenendo il tono scherzoso.
- **Stato:** sistemata. Con il vestito grigio Sara scherza sulla tuta di Simon se in palestra indossava il top nero, sulla tenda se aveva tenuto la maglietta larga.

### N-018 — Giorno 7: il video di Josh che balla non è raccordato a tutte le scelte
- **Classificazione:** possibile lacuna di raccordo; priorità bassa; non contraddizione certa.
- **Percorso:** giorno 6, Sara resta con Simon, soprattutto nella scelta «Laugh a little too much at Simon's jokes».
- **Evidenze:** [giorno 6, righe 203–246](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno06.rpy#L203-L246): Josh balla con Sara nella prima variante; nella terza rimane solo al bordo della pista per tutta la canzone. [Giorno 7, righe 45–49 e 140–144](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno07.rpy#L45-L49): Darius racconta incondizionatamente che Joanie ha pubblicato un video di Josh che balla; la passeggiata riprende la battuta. Potrebbe aver ballato in un altro momento della serata, non mostrato.
- **Correzione proposta:** nessuna modifica necessaria se si intende che Josh abbia ballato anche fuori scena; altrimenti esplicitare il momento del video o adattare la battuta alla scelta precedente.
- **Stato:** sistemata. Joanie filma il passo di ballo di Josh prima che lui tenda la mano a Sara. Il video citato da Darius esiste in tutti e tre i percorsi.

### N-019 — Giorno 7: Josh conosce la battuta di Simon su pagina 51
- **Classificazione:** possibile lacuna di raccordo; priorità bassa; non contraddizione certa.
- **Percorso:** giorno 6, scelta «Stay and talk with Simon».
- **Evidenze:** [giorno 6, righe 218–231 e 248–252](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno06.rpy#L218-L252): Sara manda Josh a ballare con Joanie, poi Simon parla del romanzo e chiede pagina 51 quando saluta. [Giorno 7, righe 72–75](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno07.rpy#L72-L75): Josh riferisce a Darius la battuta. Può averla sentita al momento del saluto, oppure Sara può avergliela riferita fuori scena; nessuna delle due possibilità è esclusa dal testo.
- **Correzione proposta:** lasciare invariato se Josh è vicino al tavolo al momento del saluto; se si vuole rendere esplicita la continuità, indicare che Josh sente la battuta finale.
- **Stato:** sistemata. Se Sara parla del romanzo con Simon, Josh torna al tavolo prima della battuta su pagina 51 che riferisce a Darius il giorno dopo.

### N-020 — Giorno 8: Simon non pronuncia il nome che Sara dice abbia ricordato
- **Classificazione:** lacuna di raccordo nel dialogo; priorità bassa.
- **Percorso:** Sara entra in palestra da sola e il giorno 6 non ha scelto di parlare con Simon (`ep1_d6_parla_simon` assente).
- **Evidenze:** [giorno 8, righe 100–110](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno08.rpy#L100-L110): Simon la saluta con «Hey! My athlete! All on your own tonight?»; Sara pensa «He remembers me. He even remembers my name», ma il suo nome non viene pronunciato in questo scambio. Il ricordo del nome da parte di Simon in sé è plausibile, essendo già avvenuti gli incontri dei giorni 2 e 6.
- **Correzione proposta:** aggiungere «Sara» al saluto di Simon, oppure eliminare il riferimento al nome dal pensiero di Sara.
- **Stato:** sistemata. Quando Sara entra da sola, Simon la saluta per nome. Se al Lantern hanno parlato del romanzo, le ricorda anche pagina 51.

### N-021 — Giorno 10: la conversazione a cena non è la prima lontana da Daniel
- **Classificazione:** possibile incoerenza di raccordo; priorità bassa; non contraddizione di trama.
- **Percorso:** giorno 10, scelta di raccontare a Josh la serata da Howard.
- **Evidenze:** [giorno 10, riga 190](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno10.rpy#L190): «For the first time in days they talk about something that isn't Daniel.» Tuttavia [giorno 8, righe 198–226](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno08.rpy#L198-L226) mostra una conversazione sulla palestra o sulla rinuncia alla palestra; [giorno 9, righe 313–325](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno09.rpy#L313-L325) mostra un dialogo su Howard e sulle chiavi. La frase può essere intesa come iperbole sulla qualità della conversazione, non come riferimento letterale.
- **Correzione proposta:** se si vuole evitare l'imprecisione, usare «For once, Daniel doesn't come into the conversation.»
- **Stato:** sistemata. Quando Sara racconta la visita a Howard, il narratore osserva che durante quella conversazione Daniel non viene nominato.

### N-022 — Giorno 11: Sara decide di andare via, ma Josh la trova ancora da Howard
- **Classificazione:** incoerenza di diramazione; priorità media.
- **Percorso:** Sara accetta il primo caffè da Howard, poi sceglie «I should go, really.» (senza Complesso Crocerossina).
- **Evidenze:** [giorno 11, righe 277–344](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno11.rpy#L277-L344): la variante di rifiuto del secondo caffè descrive l'intenzione di congedarsi e il senso di colpa per andarsene prima. Tuttavia `ep1_d11_visita` rimane vero; [righe 192–205](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno11.rpy#L192-L205): alle 19:30 Josh bussa alla porta di Howard per andare a prendere Sara, che è ancora lì. Non viene mostrato un ripensamento né un rientro a casa.
- **Correzione proposta:** distinguere la visita effettuata dalla permanenza fino al rientro di Josh, con una condizione dedicata; nel ramo di uscita anticipata mostrare Sara che torna nel proprio appartamento e Josh che ringrazia Howard dopo averla ritrovata a casa. In alternativa esplicitare che Sara decide di restare nonostante il rifiuto del secondo caffè, se è questo l'intento dell'autore.
- **Stato:** sistemata. Se rifiuta il secondo caffè, Sara rientra con le proprie chiavi e Josh bussa per ringraziare Howard. Se resta, la trova ancora da lui. Il primo caffè conta comunque come visita.

### N-023 — Giorno 11: Howard cita una comunicazione che Sara non ha fatto
- **Classificazione:** possibile lacuna di raccordo; priorità bassa.
- **Percorso:** tutti i percorsi della restituzione delle chiavi.
- **Evidenze:** [giorno 11, righe 94–111 e 151–169](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno11.rpy#L94-L169): Sara riceve un messaggio di Josh che preannuncia un'ora di ritardo; non comunica questo dettaglio a Howard nel dialogo mostrato. Lui dice comunque «you said he's going to be an hour». La sua conoscenza può essere intenzionale, ma Sara non reagisce alla stranezza e Howard attribuisce esplicitamente a lei la comunicazione.
- **Correzione proposta:** inserire una brevissima battuta di Sara sul ritardo, oppure mantenere l'informazione inspiegata e darle un riscontro narrativo se costituisce un indizio deliberato.
- **Stato:** sistemata. Quando Howard le restituisce le chiavi, Sara gli dice che Josh arriverà con un'ora di ritardo. Howard riprende la sua frase quando la invita a prendere un caffè.

### N-024 — Giorno 12: Sara ricorda una risata con Howard che potrebbe non essere avvenuta
- **Classificazione:** incoerenza condizionale di dialogo; priorità bassa.
- **Percorso:** giorno 11, stretta di mano anziché abbraccio, accettazione della visita; giorno 12, visita della lampadina e scelta «Laugh, and give it back to him.»
- **Evidenze:** [giorno 11, righe 113–149](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno11.rpy#L113-L149): Sara ride alla battuta di Howard solo se lo abbraccia; la stretta di mano prevede un sorriso cortese e una battuta che comprende solo a metà. [Giorno 12, righe 260–283](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno12.rpy#L260-L283): il testo distingue correttamente la scoperta dell'interesse di Howard tramite `ep1_d11_capisce_howard`, ma la risata successiva viene sempre descritta come «Again. Like yesterday», anche dopo la stretta di mano. Il riferimento alla risata del giorno precedente non è garantito in quel ramo.
- **Correzione proposta:** condizionare «Again. Like yesterday» a `ep1_d11_capisce_howard`; negli altri casi descrivere la risata senza richiamare la battuta del giorno precedente. Mantenere invariati gli effetti della scelta.
- **Stato:** sistemata. La risata «Again. Like yesterday» resta solo se il giorno 11 Sara ha riso alla battuta di Howard; negli altri casi ride senza richiamare il giorno prima.

### N-025 — Giorno 1: continuità visiva della camicetta dopo la scelta del bottone
- **Classificazione:** incoerenza grafica legata a una scelta del giocatore; priorità media.
- **Origine:** segnalazione diretta dell’autore, 30 novembre 2026.
- **Percorso:** mattina del giorno 1, scelta «Leave one button open. She feels pretty today.»
- **Evidenze:** [giorno 1, righe 38–65](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno01.rpy#L38-L65): la scelta mostra la CG `d1_01c_un_bottone.webp` e aumenta Confidence, ma non registra un flag per il bottone; le CG successive sono comuni ai due rami. L’autore ha osservato che le immagini successive mostrano Sara con la camicetta chiusa anche quando ha scelto di lasciarla aperta. La verifica visiva diretta di tutte le CG resta da effettuare.
- **Correzione proposta:** registrare la scelta in un flag dedicato e predisporre le varianti delle CG successive in cui la camicetta è visibile, mantenendo il bottone aperto fino a un eventuale gesto esplicito di richiusura o cambio d’abito. Verificare anche la reazione a Barbara (righe 125–148): se Sara richiude effettivamente la camicetta, aggiornare lo stato da quel momento. Non modificare gli effetti della scelta originale.
- **Stato:** sistemata (decisione di Jody, 01/12): la scelta del bottone è stata tolta. Sara abbottona la camicetta fino al collo, coerente con tutte le CG successive; la CG d1_01c_un_bottone non è più usata e scompare il possibile Confidence +1. Tolte le voci dai preset di debug.

### N-026 — Giorno 13: sei settimane di palestra
- **Classificazione:** Contraddizione temporale certa; priorità media.
- **Evidenze:** [giorno 13, righe 184–188](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L184-L188): Simon dice «Six weeks ago you couldn't find this building». Il primo allenamento di Sara è il giorno 2, non sei settimane prima; il giorno 13 è undici giorni dopo.
- **Correzione proposta:** Sostituire con «Less than two weeks ago» o un riferimento al primo allenamento.
- **Stato:** sistemata. Simon dice «Less than two weeks ago you couldn't find this building.»

### N-027 — Giorno 13: Josh al lavoro tutte le sere fino alle otto
- **Classificazione:** Contraddizione temporale se letta letteralmente; priorità media.
- **Evidenze:** [giorno 13, righe 254–286](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L254-L286) e [giorno 13, righe 571–590](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L571-L590): si afferma più volte che Josh ha lavorato ogni sera fino alle otto per sei settimane. Nelle giornate precedenti è a casa prima in varie occasioni (giorno 5, rientro 19:15; giorno 8, già a casa alle 19:40); il giorno 6 esce con Sara e Joanie. La durata complessiva del progetto Harrow non è contestata.
- **Correzione proposta:** Mantenere le sei settimane di lavoro, ma sostituire «every night until eight» con «so many late nights», «most evenings» o formule equivalenti; adeguare anche la difesa di Sara («I ate dinner alone. Every night»).
- **Stato:** sistemata. Restano le sei settimane, ma con «so many late nights» e «most evenings»; la difesa di Sara diventa «until eight, most evenings… Night after night.»

### N-028 — Giorno 13: Magnus e la porta del romanzo
- **Classificazione:** Incoerenza di diramazione; priorità media.
- **Evidenze:** [giorno 13, righe 335–345](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L335-L345): Sara dice che sta ancora cercando di capire cosa ci sia dietro la porta. Se ha scelto di scrivere il giorno 7 ([giorno 7, righe 104–133](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno07.rpy#L104-L133)), la protagonista ha già aperto la porta e trovato una stanza e un uomo. Se ha scritto a pranzo il giorno 11 ([giorno 11, righe 71–81](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno11.rpy#L71-L81)), la stanza e un cassetto sono già descritti, anche senza la scelta del giorno 7.
- **Correzione proposta:** Condizionare la risposta a ep1_d7_scrive o ep1_d11_pranzo_sola: Sara conosce la stanza ma non sa ancora che cosa significhi o che cosa accadrà. Mantenere l'incertezza originale negli altri rami.
- **Stato:** sistemata. Se Sara ha scritto il giorno 7 o a pranzo il giorno 11, dice a Magnus che dietro la porta c'è una stanza e che cerca di capire cosa significhi; altrimenti resta la risposta originale.

### N-029 — Giorno 13: Daniel pensa all'articolo da tutta la settimana
- **Classificazione:** Contraddizione temporale; priorità bassa.
- **Evidenze:** [giorno 13, righe 455–466](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L455-L466) e [giorno 13, righe 974–978](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L974-L978): Daniel dice di aver pensato all'ultima frase dell'articolo per tutta la settimana, anche nel videoclip. Il pezzo è uscito venerdì mattina ([giorno 12, righe 36–64](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno12.rpy#L36-L64)) e Daniel lo ha letto in ufficio venerdì ([giorno 12, righe 382–388](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno12.rpy#L382-L388)), alla vigilia della festa; nessuna lettura anticipata è mostrata.
- **Correzione proposta:** Usare «since yesterday» in entrambe le versioni della terrazza.
- **Stato:** sistemata. Daniel pensa all'ultima frase dell'articolo «since yesterday», nella scena e nel videoclip.

### N-030 — Giorno 13: le mani di Simon «questo pomeriggio»
- **Classificazione:** Contraddizione certa di diramazione; priorità media.
- **Evidenze:** [giorno 13, righe 625–628](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L625-L628): il pensiero «And Simon's hands, this afternoon» è attivato anche da ep1_d8_tace_simon, un flag del lunedì precedente. Può comparire se sabato Sara ha saltato la palestra o non ha chiesto la correzione con le mani.
- **Correzione proposta:** Riservare «this afternoon» a ep1_d13_mani_simon; se è attivo soltanto ep1_d8_tace_simon, richiamare la seduta di lunedì senza inventare contatto fisico (il giorno 8 poteva rifiutarlo).
- **Stato:** sistemata. «Simon's hands, this afternoon» resta solo con ep1_d13_mani_simon; con il solo ep1_d8_tace_simon Sara ripensa alla seduta di lunedì che non ha raccontato, senza contatto fisico.

### N-031 — Giorno 13: il vestito blu della cena aziendale
- **Classificazione:** Possibile incoerenza di formulazione; priorità bassa.
- **Evidenze:** [giorno 13, righe 59–62](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L59-L62): Joanie richiama «that navy thing from the company dinner» anche se il giorno 3 Sara poteva aver scelto il nero o il rosso ([giorno 3, righe 100–129](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno03.rpy#L100-L129)). Può intendere il vestito che era tra le opzioni, ma il riferimento sembra attribuirlo alla cena.
- **Correzione proposta:** Condizionare la battuta alla scelta del giorno 3 oppure dire semplicemente «that navy thing» in ogni ramo.
- **Stato:** sistemata. Joanie cita la cena aziendale solo se il giorno 3 Sara ha scelto il vestito blu; altrimenti dice soltanto «that navy thing».

### N-032 — Giorno 13: orario del salvataggio del numero di Daniel
- **Classificazione:** Incoerenza temporale minore.
- **Evidenze:** [giorno 13, righe 315–318](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L315-L318) e [giorno 13, righe 377–409](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L377-L409): l'incontro con Magnus comincia alle 22:15 e il numero di Daniel viene salvato dopo la conversazione e il ritorno di Daniel. Alle 01:12, il narratore lo descrive come salvato quattro ore prima ([giorno 13, righe 637–672](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L637-L672)); sono trascorse meno di tre ore.
- **Correzione proposta:** Dire «a number saved earlier that night» o «a few hours ago».
- **Stato:** sistemata. Il numero di Daniel risulta salvato «a few hours ago».

### N-033 — Giorno 14: il programma di martedì con Darius
- **Classificazione:** possibile raccordo mancante, non contraddizione; priorità bassa.
- **Evidenze:** [giorno 7, righe 80–85](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno07.rpy#L80-L85): Darius propone una serata con tutti, genericamente «one of these weekends», senza fissare una data. [Giorno 14, righe 137–171](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno14.rpy#L137-L171): Sara parla già di martedì come di una data concordata. Il giorno 16 la cena e i biscotti sono coerenti con la scena del supermercato. L'accordo può essere avvenuto fuori scena.
- **Correzione proposta:** facoltativa: una breve battuta che renda esplicito l'accordo per martedì, senza cambiare la trama.
- **Stato:** sistemata. Al supermercato Darius dice che Josh gli ha confermato la cena di martedì da loro, prima della battuta sui biscotti.

### N-034 — Giorno 15: promessa di invio delle pagine a Magnus
- **Classificazione:** possibile raccordo mancante, non contraddizione certa; priorità bassa.
- **Percorso:** solo se il giorno 13 Sara promette esplicitamente di mandare le prime cinquanta pagine l'indomani (`ep1_d13_magnus_pagine`).
- **Evidenze:** [giorno 13, righe 354–362](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio1/ep1_giorno13.rpy#L354-L362): sabato Sara dice «I'll send you the first fifty pages tomorrow». [Giorno 15, righe 183–190](https://github.com/jodypadulano-svg/The-thin-line/blob/main/game/episodio2/ep2_giorno15.rpy#L183-L190): l'invio avviene lunedì sera, senza menzionare il ritardo. Nelle altre risposte a Magnus non è fissata la scadenza domenicale. L'invio tardivo è plausibile, ma il dialogo non riconosce la promessa mancata.
- **Correzione proposta:** nel solo ramo interessato aggiungere un breve riconoscimento del ritardo al messaggio o al pensiero di Sara, oppure togliere «tomorrow» dalla promessa del giorno 13. Conservare l'invio dopo il confronto del lunedì in entrambi i rami.
- **Stato:** sistemata. Con ep1_d13_magnus_pagine l'email del lunedì dice «a day later than promised. I wanted the ending to be right.»; negli altri rami resta «as promised».

### N-035 — Giorno 17: l'orologio della palestra
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 17, riga 246: Sara ricorda che Simon le ha detto lunedì che l'orologio è avanti di sette minuti. Nella scena della palestra del giorno 15 non compare questa informazione. Può essere avvenuta fuori scena.
- **Correzione proposta:** inserire il dettaglio nel dialogo comune del giorno 15 oppure eliminare il riferimento temporale.
- **Stato:** sistemata. Il lunedì in palestra Simon dice che l'orologio sopra la reception è avanti di sette minuti; il ricordo del giorno 17 è ora vero.

### N-036 — Giorno 18: abbigliamento da Howard
- **Classificazione:** incoerenza condizionale; priorità media.
- **Evidenze:** giorno 18, righe 47–61: scelta fra top nero, vestito grigio e abiti abituali. Righe 619–652: incontro sul pianerottolo prima di entrare in casa. Righe 695, 777, 788–805: le scene della lampadina e della macchia presuppongono una camicetta, anche nei rami con vestito o top.
- **Correzione proposta:** prevedere un cambio esplicito prima della visita, oppure adattare le scene all'abito effettivo. Verificare anche le CG comuni in redazione e al ristorante.
- **Stato:** sistemata. Se indossa il top nero o il vestito grigio, Sara passa da casa e mette camicetta crema e jeans prima di entrare da Howard. Le CG in redazione e al ristorante non sono state ricontrollate.

### N-037 — Giorno 18: Jessica viene citata con la battuta del ramo sbagliato
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Evidenze:** giorno 18, righe 129–133: Jessica dice che Sara sembra voler fare una domanda al fotografo solo senza glamour. Righe 275–276: con Interest Daniel >= 12 Sara riferisce quella battuta anche nel ramo glamour.
- **Correzione proposta:** condizionare il racconto a ep2_d17_glamour, riprendendo la battuta effettivamente pronunciata.
- **Stato:** sistemata. Nel ramo glamour Sara riferisce a Daniel la battuta che Jessica ha detto davvero; anche «I was.» resta solo nel ramo del fotografo.

### N-038 — Giorno 18: conto e uscita nel ramo privato
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** righe 224–245, 298–303, 400–450: il conto è esplicito nel ramo professionale o se Interest Daniel >= 12. Nel ramo privato senza tale soglia si passa all'uscita senza mostrarlo; inoltre il blazer tolto per il ballo non viene esplicitamente recuperato. Entrambi i gesti possono avvenire fuori scena.
- **Correzione proposta:** facoltativa, aggiungere un breve raccordo prima dell'uscita.
- **Stato:** sistemata. Dopo il ballo, senza la scena del bacio sulla guancia, Daniel salda il conto uscendo; con il top nero Sara riprende il blazer dalla sedia.

### N-039 — Giorno 19: Joanie apprende nuovamente della lettura del manoscritto
- **Classificazione:** incoerenza condizionale di dialogo; priorità media.
- **Evidenze:** giorno 16, scena cena, flag ep2_d16_confida_joanie: Sara racconta la lettura e il confronto con Josh. Giorno 19, righe 206–217: Joanie reagisce come se apprendesse la vicenda per la prima volta, senza distinguere il flag.
- **Correzione proposta:** nel ramo della confidenza già avvenuta riprendere la conversazione di martedì, mantenendo la funzione narrativa della scena.
- **Stato:** sistemata. Se martedì Sara si è confidata, Joanie riprende quella conversazione (con o senza litigio) invece di sentire la storia per la prima volta.

### N-040 — Giorno 19: il conto di Daniel nel racconto a Joanie
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 19, righe 493–504: senza ballo Sara introduce un episodio al momento del conto. Nel giorno 18 il ramo privato con ballo rifiutato e senza ep2_d18_ragazzina non mostra un episodio al conto (vedi N-038).
- **Correzione proposta:** adattare l'inizio del racconto al ramo effettivo, oppure lasciare il riferimento come episodio sottinteso.
- **Stato:** sistemata. Senza ballo, Sara attacca dal conto solo dopo il bacio sulla guancia («and I get up, and I—»); negli altri rami dal discorso sul libro.

### N-041 — Giorno 20: Sara segue un consiglio di Magnus non ricevuto
- **Classificazione:** incoerenza condizionale; priorità media.
- **Evidenze:** giorno 20, righe 117–137: solo ep2_d20_magnus_migliora contiene il consiglio di eliminare le frasi in cui la protagonista si giustifica. Righe 309–316: il pomeriggio di scrittura applica sempre quel consiglio.
- **Correzione proposta:** distinguere la revisione pomeridiana secondo il flag della mattina, oppure rendere esplicito che Sara arriva autonomamente alla stessa conclusione.
- **Stato:** sistemata. Se la mattina non ha chiesto a Magnus come migliorare, Sara rilegge il capitolo e capisce da sola che la protagonista si giustifica troppo.

### N-042 — Giorno 20: la domanda di Daniel
- **Classificazione:** incoerenza di formulazione; priorità bassa.
- **Evidenze:** righe 189–196: Sara scrive che Magnus le ha posto una domanda; righe 410–411: Daniel scrive «Still thinking about your question», benché nella chat mostrata non sia stata Sara a formulare la domanda.
- **Correzione proposta:** precisare «Still thinking about his question» o «the question», salvo riferimento intenzionale a una domanda diversa.
- **Stato:** sistemata. A cena il messaggio di Daniel diventa «Still thinking about his question?», riferito alla domanda di Magnus.

### N-043 — Giorno 21: risposta di Jacob al messaggio sbagliato
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Evidenze:** righe 301–305: il messaggio varia secondo ep2_d19_ballo_jacob. Righe 409–411 e 439–441: Jacob e Sara rispondono sempre come se il messaggio riguardasse il ballo.
- **Correzione proposta:** differenziare entrambe le risposte secondo il flag del ballo.
- **Stato:** sistemata. Senza il ballo del giorno 19 Jacob risponde «bored on a sunday. some things never change» e Sara «I'm NOT bored. I'll tell her.»

### N-044 — Giorno 21: Joanie ricorda la conversazione sulle mani di Jacob anche se Sara l'ha rifiutata
- **Classificazione:** contraddizione condizionale; priorità media.
- **Evidenze:** giorno 20, righe 295–306: Sara può rifiutare di parlare di Jacob. Giorno 21, righe 126–129: basta la visita a Joanie per attivare il ricordo della conversazione sulle mani.
- **Correzione proposta:** registrare la scelta effettiva del giorno 20 e distinguere il dialogo.
- **Stato:** sistemata. Nuovo flag ep2_d20_parla_jacob; senza di esso Joanie ricorda che il giorno prima Sara ha cambiato discorso.

### N-045 — Giorno 21: mercoledì di Josh dato per certo
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 20, righe 368–374: Josh dice che ci penserà riguardo a Dungeons and Dragons. Giorno 21, riga 478: Sara considera già mercoledì una serata libera.
- **Correzione proposta:** mostrare la conferma di Josh o formulare il pensiero come ipotesi.
- **Stato:** sistemata. Il pensiero del giorno 21 sul mercoledì diventa un'ipotesi («If [nome_compagno] says yes to the dragons...»); la conferma resta al giorno 22.

### N-046 — Giorno 22: Sara ricorda la valigetta di Nadia senza conoscerla
- **Classificazione:** contraddizione condizionale certa; priorità media.
- **Evidenze:** giorno 22, righe 139–164: soltanto il ramo ep2_d22_dawn_fiducia rivela la valigetta con quaranta colori. Riga 184: il pensiero conclusivo la cita in entrambi i rami.
- **Correzione proposta:** nel ramo dei fatti richiamare invece ciò che Nadia aveva visto, mantenendo la mezza targa in entrambi.
- **Stato:** sistemata. Nel ramo dei fatti il pensiero finale cita ciò che Nadia aveva visto invece della valigetta; la mezza targa resta.

### N-047 — Giorno 22: il cappotto di Josh
- **Classificazione:** incoerenza di continuità testuale; priorità bassa.
- **Evidenze:** riga 213: Sara impiega dieci minuti a togliere il cappotto a Josh. Riga 245: lo abbraccia ancora con il cappotto addosso.
- **Correzione proposta:** uniformare la descrizione del gesto e verificare le CG.
- **Stato:** sistemata. Tolto «coat and all» dall'abbraccio; la CG non mostra il cappotto.

### N-048 — Giorno 23: la cinquantesima pagina di Magnus
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 20, righe 164–173: Magnus separa la pagina cinquanta e la conserva nel cassetto. Giorno 23, righe 188 e 211: il fascicolo è descritto come cinquanta pagine e viene restituito a Sara.
- **Correzione proposta:** chiarire se Magnus ha ristampato la pagina o restituito l'originale; preservare il significato del retroscena.
- **Stato:** sistemata. Magnus restituisce quarantanove pagine: il narratore lo nota per il giocatore, Sara non conta. Didascalia della CG d23_c1 resa generica («the stack of pages»).

### N-049 — Giorno 23: manca il raccordo per il secondo incontro con Magnus
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 20, righe 104–162: Magnus non dà un responso né fissa esplicitamente un nuovo incontro; giorno 23, righe 184–189: Sara è già alla casa editrice per il responso. Un contatto fuori scena è possibile.
- **Correzione proposta:** mostrare o citare brevemente la convocazione per martedì, verificando prima le chat condivise.
- **Stato:** sistemata. Verificato che nessuna chat o giornata fissava l'incontro; il giorno 23 si apre con l'email di Magnus arrivata lunedì sera («Tuesday, at lunch, if you can spare it. M.»).

### N-050 — Giorno 24: copia cartacea del manoscritto
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** righe 102–113: Sara può consegnare a Darius le cinquanta pagine. Riga 197: la CG della serata a casa presuppone che abbia ancora l'ultima pagina stampata.
- **Correzione proposta:** esplicitare una seconda copia o mostrare la lettura dal computer.
- **Stato:** sistemata. Se ha dato il fascicolo a Darius, la sera Sara ristampa l'ultima pagina; la CG d24_f1_legge resta valida.

### N-051 — Giorno 24: scelta del top nero presuppone che sia già stato indossato
- **Classificazione:** contraddizione condizionale; priorità media.
- **Evidenze:** righe 428–433: il top è disponibile se ricevuto il 17, ma il testo e la motivazione statistica presuppongono che Sara lo abbia già indossato con Daniel e con il blazer. Il pranzo del 18 e la scelta del top erano facoltativi.
- **Correzione proposta:** distinguere primo utilizzo e riutilizzo.
- **Stato:** sistemata. La scelta diventa «Joanie's black top.»; la narrazione distingue il primo utilizzo dal riutilizzo dopo il giorno 18. Aggiornati preset di debug e test_giorno24. **03/12/2026:** questa variante è stata successivamente rimossa per decisione dell'autore; Sara indossa sempre il verde scuro.

### N-052 — Giorno 24: la serata è già terminata prima della scelta di prolungarla
- **Classificazione:** incoerenza di sequenza; priorità media.
- **Evidenze:** righe 254–258 e 280–290: la scelta di restare ancora arriva dopo il ritorno della label della serata. Daniel ha già offerto il passaggio a casa (411–420 circa), Darius ha già salutato Sara all'angolo (607–617), Howard l'ha già accompagnata alla porta (679–683).
- **Correzione proposta:** spostare la scelta prima del congedo, come già avviene per Jacob.
- **Stato:** sistemata. Con Daniel, Darius e Howard «One more…» arriva dentro l'uscita, prima del congedo; con Jacob e Simon resta dov'era. Aggiornato l'ordine delle scelte di Darius in test_giorno24.

### N-053 — Giorno 24: Joanie riscopre il ballo con Daniel
- **Classificazione:** incoerenza condizionale; priorità media.
- **Evidenze:** giorno 19 Sara può raccontare il ballo a Joanie. Giorno 24, righe 525–532: Joanie reagisce come se lo scoprisse per la prima volta.
- **Correzione proposta:** distinguere prima confidenza e approfondimento; verificare i flag delle conversazioni precedenti.
- **Stato:** sistemata. Nuovo flag ep2_d19_ballo_accennato: se al Lantern Sara aveva cominciato a raccontare il ballo, il giorno 24 Joanie riprende da lì.

## Secondo passaggio — nuove segnalazioni

### N-054 — Giorno 11: «Monday» riferito alla prima settimana anziché alla precedente
- **Classificazione:** ambiguità cronologica; priorità bassa.
- **Evidenze:** giorno 1, riga 162, Roberta dice «I notice people too». Giorno 11, riga 46 circa, Sara ricorda «Monday too. The first day», ma è giovedì della seconda settimana.
- **Proposta:** «Last Monday. The first day.»
- **Stato:** sistemata. Il ricordo diventa «She said that on the first day, too.», senza il giorno della settimana.

### N-055 — Giorno 19: orario della mattina di Roberta
- **Classificazione:** incoerenza temporale; priorità media.
- **Evidenze:** giorno 19, righe 76–81: intestazione 10:40 a.m., ma Roberta saluta Sara come se fosse arrivata prima delle nove meno un quarto. Giorno 12, riga 41, Sara era già arrivata alle 8:40.
- **Proposta:** adeguare il saluto all'orario effettivo, oppure chiarire che si riferisce alla pausa caffè.
- **Stato:** sistemata. Roberta saluta Sara per la pausa caffè anticipata («You never come up for one before eleven»), coerente con le 10:40.

### N-056 — Giorno 24: Howard può vedere Sara uscire prima che scelga l'abito
- **Classificazione:** incoerenza di sequenza certa; priorità media.
- **Evidenze:** giorno 24, righe 243–255 e 263–265: il controllo Howard può mostrare Sara sul pianerottolo alle 19:40. Solo dopo, nel ramo Daniel, righe 356–358 e 424–440, Sara torna in camera alle 19:35 per scegliere l'abito.
- **Proposta:** chiamare la scelta dell'abito prima del controllo sul pianerottolo.
- **Stato:** sistemata. Nel ramo Daniel la scelta dell'abito (19:35) avveniva prima del controllo di Howard (19:40). Dal 03/12/2026, preparazione con abito verde fisso alle 19:25, specchio alle 19:30 e controllo di Howard alle 19:40.

### N-057 — Giorno 24: Mark esce per birre durante la propria sessione
- **Classificazione:** possibile raccordo mancante; priorità bassa.
- **Evidenze:** giorno 22, riga 273, e giorno 24, riga 1: Mark ospita la sessione di D&D. Giorno 24, righe 713–715: Josh riferisce che Mark è uscito per birre e ha visto Sara in città. Possibile pausa, ma non esplicitata.
- **Proposta:** chiarire che Mark è uscito a comprare le birre durante una pausa.
- **Stato:** sistemata. Josh spiega che a metà serata sono rimasti senza birra e Mark è uscito a comprarla.

**Copertura del secondo passaggio:** ricerca mirata di riferimenti temporali, ricordi e ripetizioni nei 24 script principali; approfondimento di estratti selezionati. Non equivale a una seconda lettura integrale di ogni ramo. Non eseguiti test, verifica visiva o audit completo delle chat e funzioni condivise. Nessuna modifica agli script.

## Copertura e prossimi controlli

- Giorno 1: letto integralmente lo script e confrontate le diramazioni interne; una contraddizione narrativa rilevata (N-007), più una incoerenza visiva segnalata dall’autore (N-025). Nessuna verifica visiva indipendente delle CG o esecuzione del gioco.
- Giorno 2: letto integralmente lo script, confrontati i bivi interni e la continuità con il giorno 1; una contraddizione certa e un possibile raccordo mancante. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 3: letto integralmente lo script, confrontati i bivi interni e la continuità con i giorni 1–2. Un’incoerenza condizionale rilevata; nessuna nuova contraddizione evidente tra giornate. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 4: letto integralmente lo script, confrontati i rami interni e la continuità con i giorni 1–3; due incoerenze minori segnalate. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 5: letto integralmente lo script, confrontati i rami interni e la continuità con i giorni 1–4; due contraddizioni certe e due possibili incoerenze. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 6: letto integralmente lo script, confrontati i rami interni e la continuità con i giorni 1–5; una incoerenza condizionale di dialogo. Il furto delle chiavi e della biancheria è coerente con le premesse già mostrate; la mancata scoperta delle chiavi nelle giornate successive non è ancora verificata. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 7: letto integralmente lo script, confrontati i rami interni e i giorni 1–6. Nessuna contraddizione certa; due possibili raccordi minori. Continuità delle chiavi e del romanzo coerente fin qui. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 8: letto integralmente lo script e confrontato con i giorni precedenti. Un piccolo raccordo di dialogo (N-020); la mancata scoperta delle chiavi è coerente perché Josh è già in casa e Sara non le cerca. Nessuna verifica visiva o esecuzione.
- Giorno 9: letto integralmente lo script, confrontato con i giorni 1–8. Nessuna nuova contraddizione narrativa evidente. Confermata la continuità del furto (giorno 6), del rientro (giorno 8), del turno serale annunciato (giorno 7) e del caffè offerto a Howard (giorno 6, condizione rispettata). Nessuna verifica visiva o esecuzione.
- Giorno 10: letto integralmente lo script e confrontato con i giorni 1–9. Nessuna nuova contraddizione certa; un possibile raccordo (N-021). Il ricordo di Anna Karenina a tre mesi conferma N-011; il racconto della visita a Howard rispetta i flag principali del giorno 9. La descrizione della CG degli oroscopi parla di pomeriggio prima della scena delle 13:10: possibile dettaglio visivo da verificare, non errore narrativo accertato. Nessuna verifica visiva o esecuzione.
- Giorno 11: letto integralmente lo script e confrontato con i giorni 1–10. Una incoerenza di diramazione e un possibile raccordo (N-022, N-023). Continuità di chiavi, oroscopo del Toro, reazioni all’abbraccio e invito precedente coerente. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 12: letto integralmente lo script e confrontato con i giorni 1–11. Una incoerenza condizionale minore (N-024). Verificati i rami dell’articolo, la progressione delle visite di Howard e i principali ricordi delle conversazioni con Simon e Daniel. Nessuna verifica visiva delle CG o esecuzione del gioco.
- Giorno 13: letto integralmente lo script (1009 righe), incluse variante videoclip, montaggio e teaser; confrontato con le giornate precedenti. Sette nuove segnalazioni N-026–N-032, incluse imprecisioni temporali e di diramazione. N-001 già registra il conflitto con il giorno 14 sul contratto Harrow. Nessuna esecuzione del gioco o verifica visiva di CG e filmati.
- Giorno 14: letto integralmente lo script (224 righe) e confrontato con i giorni precedenti; confermata N-001 (data Harrow), senza duplicarla. Un raccordo facoltativo N-033. La scena con Darius può rappresentare una riscrittura del passaggio del romanzo già iniziato nei giorni 7/11; non è una contraddizione certa. Verificato il controllo di sblocco del telefono nelle funzioni pertinenti, non le singole conversazioni dinamiche. Nessuna esecuzione o verifica visiva.
- Giorno 15: letto integralmente lo script (211 righe), confrontato con giorni 13–14 e principali antecedenti. N-034: possibile raccordo sulla scadenza promessa a Magnus. Confermati invio delle pagine in entrambi i rami, conferma automatica del pranzo solo dopo il confronto e richiamo alla promessa di informare Josh; la data di lettura del manoscritto (domenica) è già registrata in N-002 per il conflitto con il giorno 16. Consultati i test del giorno 15 e i riferimenti telefonici a Daniel e Magnus, senza esecuzione o copertura completa delle chat dinamiche; nessuna verifica visiva.
- Giorno 16: letto integralmente lo script (263 righe) e confrontato con i giorni precedenti e il calendario narrativo. Confermata N-002: Sara dice a Joanie che Josh ha letto il manoscritto lunedì sera, mentre il giorno 15 Josh precisa che lo ha letto domenica. Nessuna ulteriore contraddizione certa. La reazione di Hugo è condizionata al litigio, la promessa di informare Josh è richiamata nel ramo pertinente, la consegna dei biscotti e il riferimento alla stanza del romanzo riprendono il giorno 14. Il ritiro della teglia è previsto dal calendario; il suo trasferimento dopo il pranzo domenicale è sottinteso, non classificato come errore. Non eseguiti test o verifica visiva; chat dinamiche non rilette integralmente.
- Giorno 17: letto lo script principale (313 righe), confrontato con giorni 14–16. N-035: possibile raccordo sull’orologio. Continuità del pacco e della cena con Mark confermata. Da verificare le CG comuni dopo la scelta del top da palestra, soprattutto allenamento da sola e uscita. Sottoprogramma ep2_d17_foto_extra e funzioni condivise Howard non analizzati integralmente; nessuna esecuzione o verifica visiva.
- Giorno 18: esaminato lo script e confrontati i principali antecedenti; confermate N-003 e N-004, già registrate. Nuove N-036–N-038. V-001 (invito Magnus) resta aperta. Nessuna esecuzione o verifica visiva di CG e video; non tutte le funzioni condivise e chat sono state rilette.
- Giorno 19: esaminato lo script principale (719 righe), confrontato in particolare con giorni 10 e 16–18. N-039 e N-040. V-001 resta aperta: l'appuntamento con Magnus è dato per acquisito anche senza pranzo con Daniel. Raccordo Jacob coerente con il retroscena del giorno 16; non analizzati integralmente i sottoprogrammi degli occhiolini, la convocazione Barbara e le chat dinamiche. Nessuna esecuzione o verifica visiva.
- Giorno 20: letto lo script principale (488 righe), confrontato con gli antecedenti pertinenti. N-041 e N-042; confermata N-006, V-001 resta aperta. Il riferimento di Magnus alla risposta del giorno 13 è correttamente condizionato. Da verificare disponibilità delle varianti verdi delle CG (d20_abito_se ripiega sull'originale). Nessuna esecuzione, verifica visiva o analisi completa delle chat e scene condivise.
- Giorno 21: letto integralmente lo script principale (531 righe), confrontato con il giorno 20 e i riferimenti ai giorni precedenti. N-043–N-045. Da verificare anche i riferimenti a messaggi fuori scena e la continuità con le chat dinamiche. Nessuna esecuzione o verifica visiva.
- Giorno 22: letto integralmente lo script principale (305 righe); N-046 e N-047. Confermata N-005 sulla colazione e N-045 sulla conferma del mercoledì, che avviene soltanto questa sera. L'incontro con Dawn è condizionato all'accettazione. Non analizzate integralmente le funzioni condivise Barbara e Howard, né le chat dinamiche; nessuna esecuzione o verifica visiva.
- Giorno 23: letto lo script principale (349 righe), confrontato con i giorni 20–22. N-048 e N-049; corretta la distinzione delle informazioni ricevute da Dawn. Da verificare se gli inviti telefonici rispettano la chiusura dei percorsi (a differenza dell'invito a Simon non controllano esplicitamente percorso().chiuso). Nessuna esecuzione o verifica visiva; funzioni condivise e chat non analizzate integralmente.
- Giorno 24: letto lo script principale (737 righe) e il primo incontro modulare di Jacob. N-050–N-053. Revisione narrativa statica principale dei giorni 1–24 completata. Restano aperti i controlli trasversali su chat, funzioni condivise, inchiesta a caselle, CG/video e test di esecuzione. Nessuna correzione applicata al gioco.
- Da approfondire: telefono dinamico, memoria dei personaggi, condizioni di accesso e conseguenze delle scelte, in particolare giorni 19–24.
- Giorni 25 e successivi: esclusi da questa revisione.

## Criteri di registrazione

Ogni nuova voce avrà un identificativo stabile, classificazione (contraddizione certa, possibile incoerenza o suggerimento), percorso coinvolto, evidenze nello script, proposta e stato. Le ambiguità intenzionali non saranno considerate errori. Nessuna correzione viene considerata approvata o applicata senza decisione dell'autore.

## Terzo passaggio: giorni 1–3 (01/12/2026)

### N-058 — Giorno 1: «close her blouse» con la camicetta già chiusa
- **Evidenze:** dopo N-025 Sara abbottona sempre la camicetta fino al collo; la scelta davanti a Barbara diceva «Blush and close her blouse with one hand».
- **Stato:** sistemata. La scelta diventa «Blush and clutch her collar with one hand.»; aggiornato il preset di debug.

### N-059 — Giorno 1: «editor» nella scelta, «copy desk» nella battuta
- **Stato:** sistemata. La scelta diventa «Explain calmly: it was the copy desk's line.»

### N-060 — Giorni 1–2: orario della palestra
- **Evidenze:** Joanie dice «Six o'clock. I'll pick you up.»; il giorno 2 la chiama alle cinque in punto sotto l'ufficio.
- **Stato:** sistemata. Joanie dice «Five o'clock. I'll pick you up from work.»

### N-061 — Giorno 2: Simon «not very tall» (vademecum S1)
- **Evidenze:** il vademecum fissa Simon a 184 cm, più alto di Josh (174). La scheda personaggi/simon.md dice «non particolarmente alto»: contrasta con il vademecum, che prevale.
- **Stato:** sistemata. Sara pensa «He's tall. And those arms...». Segnalato il contrasto nella scheda di Simon.

### N-062 — Giorno 3: Daniel «Mid-thirties» (vademecum D1)
- **Evidenze:** il vademecum fissa Daniel a 43 anni; la scheda personaggi/daniel.md dice «sui 35».
- **Stato:** sistemata. Daniel è «Early forties». Segnalato il contrasto nella scheda di Daniel.

### N-063 — Giorno 3: Emma «forties» (vademecum E1)
- **Stato:** sistemata. Emma ha 33 anni: «early thirties».

### N-064 — Giorno 3: Sara ignora i modi di Hugo
- **Evidenze:** in auto Sara pensa che Josh non le abbia mai parlato del padre, ma conosce Hugo dai pranzi di famiglia (giorno 14, le due famiglie insieme).
- **Stato:** sistemata. In entrambi i rami: «His father. I've sat through those Sunday lunches, and I never put it together.»

### N-065 — Giorni 3 e 13: «He never talks about you» / «He talks about you all the time»
- **Stato:** lasciata così (Jody, 01/12): è una provocazione di Daniel, che non deve essere coerente.

### N-066 — Giorni 2 e 16: Mark presentato a Sara come a una sconosciuta
- **Evidenze:** il giorno 2 Sara sa che Joanie sta con Mark da tre anni; il giorno 16 Joanie li presentava come se non si conoscessero.
- **Stato:** sistemata (indicazione di Jody: Joanie non lo presenta come uno sconosciuto). Il giorno 16 Joanie presenta Mark a Josh, che non l'ha mai incontrato; Mark e Sara si salutano come vecchi conoscenti e la storia del ragno la racconta Mark a Josh.

## Terzo passaggio: giorni 4–6 (01/12/2026)

### N-067 — Giorno 4: la protagonista del romanzo ha un marito
- **Evidenze:** dal giorno 15 la protagonista è fidanzata («Why did you make her engaged?»).
- **Stato:** sistemata. «Her fiancé asleep.»

### N-068 — Giorno 4: il capitolo tre «evitato da un mese»
- **Evidenze:** lunedì sera Sara ci lavorava; con ep1_prologo_scrive pensava di sapere cosa c'è dietro la porta.
- **Stato:** sistemata. «The one that has been stuck for a month»; con ep1_prologo_scrive Sara pensa «On Monday I thought I knew. I was wrong.»

### N-069 — Giorno 4: nessuna risposta se Sara è rimasta ad acqua
- **Stato:** sistemata. Aggiunto il ramo «Water. All night.» / «Better.»

### N-070 — Giorno 4: Barbara ripete la battuta di Daniel
- **Stato:** sistemata. Barbara dice «Water. How virtuous. How annoying.»

### N-071 — Giorno 5: «Go, I'll be quick» detto da chi esce
- **Stato:** sistemata. «I'll be quick. Promise. One glass.»

### N-072 — Giorno 6: Simon sa che il top era di Joanie
- **Stato:** lasciata così (Jody, 01/12): può averlo intuito, Joanie è presente.

## Terzo passaggio: giorni 7–9 (01/12/2026)

### N-073 — Giorno 7: «Joanie, her guy… Like before»
- **Evidenze:** dopo N-066 Josh non ha mai incontrato Mark.
- **Stato:** sistemata. Darius dice «Joanie, even her famous invisible guy».

### N-074 — Giorno 8: «That's what you said last time»
- **Evidenze:** il giorno 2 Simon aveva corretto lo squat di Joanie, non Sara.
- **Stato:** sistemata. Sara: «No rush. Got it.» / Simon: «Everyone says that. I'll keep saying it until you stop rushing.»

### N-075 — Giorno 9: Howard «sixty-three» (vademecum O1)
- **Stato:** sistemata. Howard ha 64 anni: «sixty-four».

### N-076 — Giorno 7: i ricci di Josh
- **Stato:** lasciata così (Jody, 01/12).

**Nota:** la scheda di Josh indica 22–23 anni, il vademecum F1 ne fissa 25 (prevale il vademecum). Da allineare con Jody.

## Terzo passaggio: giorni 10–12 (01/12/2026)

### N-077 — Giorni 10–11: Sara del Toro (vademecum A1)
- **Evidenze:** Sara è nata l'11 novembre, quindi è dello Scorpione; la revisione del 21/11 (Toro) precede il vademecum.
- **Stato:** sistemata. Oroscopo e battuta di Roberta passano a «Scorpio»; il testo della previsione resta.
- **13/12:** allineati anche la scheda di Sara e i riferimenti a Madame Celeste nel registro. Resta invariata la simbologia dei percorsi.

### N-078 — Giorno 11: Howard «sixty-three» (vademecum O1)
- **Stato:** sistemata. «sixty-four» in entrambi i rami.

### N-079 — Giorno 12: la bottiglia del 1990 «ha aspettato trent'anni»
- **Stato:** sistemata. «The bottle has waited since 1990».

### N-080 — Giorno 12: il numero di Simon «on the card»
- **Evidenze:** il giorno 8 il numero è in fondo alla scheda d'allenamento.
- **Stato:** sistemata. «It's on the plan» / «on the plan, in his own handwriting».

### N-081 — Giorno 12: «tomorrow morning at the open gym»
- **Evidenze:** la mattina del giorno 13 Joanie porta Sara a fare shopping; la palestra è il pomeriggio.
- **Stato:** sistemata. «tomorrow afternoon at the open gym, after I'm done with you».

## Terzo passaggio: giorni 13–15 (01/12/2026)

### N-082 — Giorno 15: riunione di redazione di lunedì
- **Evidenze:** il giorno 3 la riunione è «every Wednesday».
- **Stato:** sistemata. Barbara convoca tutti al tavolo «though it isn't Wednesday».

### N-083 — Giorno 13: «I read your piece on Friday» detto sabato
- **Stato:** sistemata. «I read your piece yesterday.»

## Terzo passaggio: giorni 16–18 (01/12/2026)

### N-084 — Giorno 16: «an editor» per Magnus
- **Stato:** sistemata. «to a publisher».

### N-085 — Giorno 16: il giovedì senza riferimento
- **Stato:** sistemata. «I knew I could keep changing it for another month and still find something to change.»

### N-086 — Giorno 16: «walks them to the front door»
- **Stato:** sistemata. «walks Joanie and Mark down to the front door».

### N-087 — Giorno 18: Daniel conosce la terrazza del romanzo
- **Evidenze:** Daniel non ha letto le pagine e Magnus non gliene ha parlato.
- **Stato:** sistemata. Daniel chiede della «woman with the door»; Sara pensa «He remembers the door.»

### N-088 — Giorno 18: Howard molto più basso di Sara (vademecum A1, O1)
- **Evidenze:** entrambi sono alti 165 cm.
- **Stato:** sistemata. «He's no taller than she is. His chin is close to her shoulder…»

## Terzo passaggio: giorni 19–21 (01/12/2026)

### N-089 — Giorno 12: Joanie «since we were at school»
- **Evidenze:** il giorno 19 Joanie dice «since I was nineteen»; il giorno 2 «since college».
- **Stato:** sistemata. «since we were at college».

### N-090 — Giorno 20: Simon stupito di vederla di sabato
- **Stato:** sistemata. Se il giorno 13 Sara è andata alla palestra aperta, Simon dice «Saturday again?».

### N-091 — Giorno 21: Josh esce alle sei, sveglio dalle cinque
- **Evidenze:** il giorno 20 Josh dice «I've got to be up at six».
- **Stato:** sistemata. «left before seven» / «He's been up since six».

### N-092 — Giorno 21: «the editor» per Magnus
- **Stato:** sistemata. «the publisher».

### N-093 — Giorni 17, 21, 22: «Josh» scritto a mano
- **Evidenze:** cinque battute usavano «Josh» al posto di [nome_compagno], il nome scelto dal giocatore.
- **Stato:** sistemata. Tutte e cinque usano [nome_compagno].

## Terzo passaggio: giorni 22–24 (01/12/2026)

### N-094 — Giorno 22: riunione di lunedì
- **Stato:** sistemata. Barbara passa «on the way to her office».

### N-095 — Giorno 22: «Their faces are on the website»
- **Evidenze:** anche il ritratto di Sara è sul sito dai giorni 17–18.
- **Stato:** sistemata. Barbara parla delle firme: «Their bylines have been in this paper for years.»

### N-096 — Giorno 22: Mark invita Josh «every week since September»
- **Evidenze:** Josh conosce Mark dal giorno 16 (N-066); il giorno 20 l'invito è una novità.
- **Stato:** sistemata. «Mark's asked me twice since Tuesday… I kept saying probably not».

### N-097 — Giorno 24: «After an editor and a man who reads it for a living»
- **Stato:** sistemata. «After me, and a man who reads it for a living.»

### N-098 — Giorno 24: «since Wednesday» detto di mercoledì
- **Stato:** sistemata. «since last Wednesday» (correzione del testo introdotto con N-051).

**Copertura del terzo passaggio:** lettura dei dialoghi e della narrazione dei giorni 1–24 (righe tecniche e sequenze video escluse), con confronto con il vademecum. Non eseguiti test.

## Percorso di Jacob (01/12/2026)

### N-099 — Giorno 24: Sara non riconosce il loro jukebox
- **Evidenze:** nella chat A4 e nel finale «The Wink» il jukebox viene dal locale dove si sono conosciuti e suona una sola canzone; il 24 Jacob sceglieva «without looking at the list».
- **Stato:** sistemata. Sara lo riconosce («You kept it.»); «There's nothing to choose. It only ever plays one.»

### N-100 — Giorno 19, finale: lo strip club «shut by now» il venerdì notte
- **Stato:** sistemata. «I closed it early tonight.»

## Serate di mercoledì con Joanie e Darius (01/12/2026)

### N-101 — Giorni 21 e 24: il ballo con Daniel raccontato due volte
- **Evidenze:** domenica Sara «finishes» il racconto del pranzo con Joanie; mercoledì il ballo arrivava come notizia.
- **Stato:** sistemata. Domenica Sara tace il ballo («She leaves out the dance.»); mercoledì: «There's a bit I left out on Sunday… we danced.» Sostituisce le varianti di N-053 (il flag ep2_d19_ballo_accennato resta registrato ma non è più letto).

### N-102 — Giorno 24: «Jacob's back.» come notizia a Joanie
- **Stato:** sistemata. La scelta diventa «Jacob wrote.»; la battuta distingue se Sara gli ha risposto domenica. Aggiornato test_giorno24.

### N-103 — Giorno 24: «you said it last» anche se Magnus è la prima confidenza
- **Stato:** sistemata. Se è la prima: «And you led with it. Good girl.»

### N-104 — Giorno 24: i fratelli di Darius
- **Stato:** sistemata. Se a pranzo Sara gli ha dato le pagine, i fratelli non erano stati nominati: Sara chiede della famiglia.

### N-105 — Giorno 24: di nuovo la porta, la sera
- **Stato:** sistemata. Con le pagine: «where it goes after page fifty»; senza: «You only got the door at lunch.»

### N-106 — Giorno 24: «the bench where nobody ever sits»
- **Stato:** sistemata. Se Sara ha incontrato Dawn: «past the third bench, which Sara doesn't look at».

## Serata di mercoledì con Simon (01/12/2026)

### N-107 — Giorno 24: la serata con Simon finisce senza tempo né saluto
- **Stato:** sistemata. Restano sul muretto dopo gli hamburger; «One more…» arriva dentro la scena (come per Daniel, Darius e Howard) ed è seguito dal saluto di Simon. Ordine delle scelte del test invariato.

### N-108 — Giorno 24: nessun pensiero su Simon e Joanie
- **Stato:** sistemata. Pensiero di Sara sulla camicia: «He's sleeping with my best friend, and he's ironed a shirt for me…»

## Percorso di Daniel (01/12/2026)

### N-109 — Giorni 23–24: Sara sa del jazz club senza che nessuno gliel'abbia detto
- **Stato:** sistemata. Daniel risponde all'invito: «Yes. A jazz club I like. I'll send a car to your corner at eight.»

## Percorso di Howard (01/12/2026)

### N-110 — Età di Howard (vademecum O1)
- **Stato:** sistemata il 13/12. Scheda e registro allineati ai 64 anni già indicati da O1 e dal dialogo del giorno 9.

### N-111 — «Josh» scritto a mano in notifiche, retroscena e anteprime
- **Evidenze:** trovate da tools/controlli_coerenza.py: 14 stringhe visibili al giocatore (motivi dei punteggi ai giorni 18, 21, 22; retroscena di Howard al giorno 12; due anteprime dell'episodio 2 al giorno 13).
- **Stato:** sistemata. Tutte usano [nome_compagno].

## Giorno 1 (13/12/2026)

### N-112 — Cappuccino di Roberta
- **Stato:** sistemata. Il cartello indica le 9:35, mezz'ora dopo le 9:05.

### N-113 — Consiglio di Joanie sul look per la palestra
- **Stato:** sistemata. «Wear something cute.» è ora fuori dal menu, prima del pensiero di Sara in entrambi i rami.

### N-114 — Uscita dalla redazione
- **Stato:** sistemata. Cartello, narrazione e orologio della CG E1 indicano le 17:00.

## Giorno 2 (13/12/2026)

### N-115 — Joanie risponde a un pensiero di Sara
- **Stato:** sistemata. Se prova il top, Sara dice ad alta voce «Oh. Oh, wow. That's... a lot of me.»

### N-116 — Il nervosismo di Josh quando parla di Daniel
- **Stato:** sistemata. Sara riconosce l'espressione di Josh. A sorprenderla è quanto lui sia nervoso questa sera.

## Giorno 3 (13/12/2026)

### N-117 — L'ora di scrittura del lunedì
- **Stato:** sistemata. Se racconta il romanzo a Daniel e ha scritto lunedì, Sara ricorda il tentativo. La scelta della protagonista resta aperta.

### N-118 — Le cene precedenti di Emma
- **Stato:** sistemata. Il martedì Josh invita Sara senza suggerire che i partner siano ammessi per la prima volta.

### N-119 — Il vino nel calice di Sara
- **Stato:** sistemata. Il risotto rimane una scelta personale e il vino è rosso con tutti e tre gli abiti.

### N-120 — Dall'auto alla cucina
- **Stato:** sistemata. Al rientro si interrompe la pioggia sull'auto e cambiano il cartello e l'immagine.

### N-121 — Il commento di Daniel sui tre capitoli
- **Stato:** sistemata. Daniel riconosce il lavoro di Sara e scherza sul compagno che le fa pubblicità.

### N-122 — Il calice di Daniel prima dell'ordine
- **Stato:** sistemata. Daniel sta già bevendo il rosso e ordina altre due bottiglie per il tavolo.

## Giorno 4 (13/12/2026)

### N-123 — L'idea rimasta nel quaderno
- **Stato:** sistemata. Al bar Barbara cita il cinema solo con `ep1_d3_proposta_cinema`. Altrimenti parla del parcheggio.

### N-124 — Consegna e lettura dell'articolo
- **Stato:** sistemata. Consegna alle 9:00, lettura poco dopo le nove, Jessica alla scrivania alle 9:40.

### N-125 — Il vino prima della scelta
- **Stato:** sistemata. All'arrivo si vedono solo le colleghe. Se Sara resta all'acqua e ha scritto del parcheggio, alla fine si chiede se Barbara parli dell'articolo o di lei.

### N-126 — La luce del tramonto alle 22
- **Stato:** sistemata. Per il saluto si usa il primo piano notturno di Barbara, con Jessica fuori campo.

### N-127 — Il cartello del Copper Room
- **Stato:** sistemata. Gli orari seguono arrivo, ingresso di Barbara, pausa sigaretta e saluto alle 19:00, 19:30, 21:00 e 22:00.

### N-128 — La camicetta dopo la serata in maglione
- **Stato:** sistemata. Dopo il romanzo o il divano, Sara ricorda il ciondolo di Jessica. Il gesto alla gola rimane in entrambi i percorsi.

### N-129 — Il saluto di Barbara
- **Stato:** sistemata. Barbara paga, dice «Delicious» a Sara, saluta il gruppo e prende il taxi.

## Giorno 5 (13/12/2026)

### N-130 — La promessa del caffè
- **Stato:** sistemata. La macchina si rompe alle dieci, dopo l'invito della mattina. A pranzo si vede il foglio attaccato alla macchina.

### N-131 — Rientro dal lavoro
- **Stato:** sistemata. Cartello e narrazione indicano entrambi le 19:15.

### N-132 — Il ringraziamento sul divano
- **Stato:** sistemata. Con `ep1_d5_risposta_daniel` Josh ringrazia Sara per averlo difeso. Altrimenti apprezza la sua discrezione e Sara ricorda il colletto.

### N-133 — Il cuscino al rientro dall'enoteca
- **Stato:** sistemata. Come nella CG, Josh ha la testa appoggiata al cuscino.

### N-134 — Il pranzo prima del retroscena
- **Stato:** sistemata. Dopo che Daniel si allontana, Sara e Josh condividono l'insalata alla scrivania prima che lei torni in redazione.

### N-135 — Intestazione del ramo con Joanie
- **Stato:** sistemata. Il commento riporta la scelta del 21/11 e il punto di Corruption per `ep1_d5_daniel_bello`.

## Giorno 6 (13/12/2026)

### N-136 — Le tre rampe di scale
- **Stato:** sistemata. Sara sale le scale da sola. Howard le prende tre borse sul pianerottolo. Lei gli è grata in entrambi i rami e pensa alla schiena di lui se ne hanno parlato venerdì.

### N-137 — I minuti sul tapis roulant
- **Stato:** sistemata. Simon dice dieci e Sara lo corregge con dodici. La colpisce che lui abbia prestato attenzione.

### N-138 — Il sonno di Howard
- **Stato:** sistemata. Sara pensa che Howard fatichi a dormire, senza suggerire che succeda anche a lei.

### N-139 — Il ricordo della palestra
- **Stato:** sistemata. La narrazione e la risposta condizionale di Sara richiamano la maglietta grigia di Simon del giorno 2.

### N-140 — Il saluto al bancone
- **Stato:** sistemata. Simon chiama Joanie per nome prima di salutare entrambe.

### N-141 — La luce sotto la porta verde
- **Stato:** inserita la dissolvenza locale al rientro, comune a tutte le scelte del locale.

### N-142 — Dati di Simon nel prompt C3
- **Stato:** sistemata. Il prompt riporta 30 anni e 184 cm come da S1. L'illustrazione resta invariata.

## Giorno 7 (13/12/2026)

### N-143 — Risveglio della domenica
- **Stato:** sistemata. Josh si alza eccezionalmente alle undici dopo la notte al Lantern. Il sabato resta la sua mattina abituale per dormire fino a tardi.

### N-144 — Il secondo commento di Josh su Simon
- **Stato:** sistemata. Con `ep1_d6_ride_simon` Sara confronta il tono di Josh a letto con la battuta a colazione.

### N-145 — Tre ore di scrittura
- **Stato:** sistemata. Sara inizia alle 14:30, la protagonista apre la porta alle 16:15 e Sara si stiracchia alle 17:30 in entrambe le versioni della scena.

### N-146 — Il tramonto sulla panchina
- **Stato:** sistemata. Il cartello delle 15:30 lascia posto a «The river — sunset».

### N-147 — La lampada in camera
- **Stato:** sistemata. Con «Take the initiative» si vede la lampada spenta accanto agli occhiali prima delle battute che precedono il bacio.

### N-148 — La maglietta bianca
- **Stato:** sistemata. Quando Josh si addormenta, Sara gli posa la testa sul cuscino e rimette la maglietta prima dell'inquadratura finale a letto.

### N-149 — La luce di Howard
- **Stato:** sistemata. In entrambi i rami la soglia illuminata resta sopra il riquadro di testo e il cartello indica il pianerottolo.

### N-150 — Età di Darius
- **Stato:** allineati I1, scheda e prompt ai 27 anni confermati da Jody. Il ricordo di Josh e Darius a sedici anni è coerente e rimane invariato.

## Giorno 8 (13/12/2026)

### N-151 — Diario di Simon
- **Stato:** sistemata. La tappa 3 descrive la scheda e la prima volta da sola anche se Sara non salva il numero.

### N-152 — Cappotto e cambio
- **Stato:** sistemata. Saluto alle 18, poi spogliatoio in entrambi i rami. Primo esercizio alle 18:05.

### N-153 — Lo sguardo di Josh
- **Stato:** sistemata. Se Sara gli racconta di Simon e al locale aveva riso con lui, Josh guarda il piatto durante la cena oppure il portatile sul divano.

### N-154 — La correzione della spalla
- **Stato:** sistemata. Il pensiero a casa distingue istruzioni a voce, correzione semplice e seconda spalla. La variante di base resta compatibile con i salvataggi privi di `ep1_d8_solo_voce`.

### N-155 — Le mani di Simon
- **Stato:** sistemata. L'impressione è di Sara. Joanie non ne aveva parlato.

### N-156 — Il quarto d'ora in più
- **Stato:** sistemata. Alle 18:50 Sara nota che hanno superato la mezz'ora promessa e ringrazia Simon.

### N-157 — Il contatto in rubrica
- **Stato:** sistemata. Sara salva «Simon» nel caso perdesse la scheda. Se preferisce chiedere a Joanie tiene solo il foglio.

### N-158 — Cartelli della redazione e del rientro
- **Stato:** sistemata. Il pezzo è pronto alle 12:30 o alle 15:55. Sara rientra alle 18:50 se salta la palestra, alle 19:40 se si allena.

### N-159 — Gli squilli di Sara
- **Stato:** sistemata. `citofono_sara.ogg` contiene due squilli brevi. Il suono di Darius resta invariato.

## Giorno 9 (13/12/2026)

### N-160 — Diario di Howard
- **Stato:** sistemata. La tappa 3 ricorda l'ospitalità e la solitudine che Sara percepisce, senza rivelarle l'inganno.

### N-161 — Come fa Josh a sapere dove ha aspettato Sara
- **Stato:** sistemata. Alle 18 Sara gli scrive appena entra da Howard. Il messaggio ricompare nello storico (T-045).

### N-162 — Orologio della redazione
- **Stato:** sistemata. Dopo la risposta irritata l'ora avanza alle 15:40. Joanie scrive cinque minuti dopo la risposta di Josh in entrambi i rami (T-046).

### N-163 — Chiamata dal pianerottolo
- **Stato:** sistemata. Un tono di chiamata in uscita precede la risposta di Josh.

### N-164 — Dalla cucina alla poltrona
- **Stato:** sistemata. I due portano le tazze in soggiorno. Sara si toglie il cappotto e lo appoggia sulla sedia liberata da Howard.

### N-165 — Fine della consolazione
- **Stato:** sistemata. Anche dopo un abbraccio interrotto, prima delle fotografie compare il soggiorno senza personaggi.

## Giorno 10 (13/12/2026)

### N-166 — Riunione del mercoledì
- **Stato:** sistemata. Alle 9:30 si assegnano gli articoli. Solo chi aveva accettato il parcheggio ritrova la proposta del cinema rimasta sul quaderno.

### N-167 — La mano di Barbara
- **Stato:** sistemata. All'aperitivo del giorno 4 Barbara aveva toccato la spalla di Sara prima della scelta del drink. Se Sara non era andata, ricorda il commento del giorno 1.

### N-168 — Accettare in silenzio
- **Stato:** sistemata. Sara annuisce e attira a sé la cartella.

### N-169 — Consegna degli oroscopi
- **Stato:** sistemata. Pranzo alle 13:10, oroscopi alle 14:05 e consegna alle 15:56. Per il segno di Sara si veda N-077.

### N-170 — Primo piano del bottone
- **Stato:** sistemata. Al termine del gesto si passa al volto di Barbara, poi a quello di Sara quando la direttrice si allontana.

### N-171 — Colletto a cena
- **Stato:** sistemata. Solo se ha richiuso il colletto al lavoro, Sara lo apre di sua iniziativa al rientro.

### N-172 — Citofono
- **Stato:** sistemata. Sara suona due volte come al giorno 8.

### N-173 — Racconto della visita
- **Stato:** sistemata. Se racconta, Sara riprende l'eventuale offerta di pulire, il pianto, la consolazione scelta, le foto e la risposta al caffè. Il pensiero sulla mano resta privato.

### N-174 — Il muro
- **Stato:** sistemata. Solo se lo ha consolato a parole, Sara ripensa alla frase sul muro. La novità è quanto siano vicini i letti.

## Giorno 11 (13/12/2026)

### N-175 — Le chiavi dietro le cassette
- **Sistemata.** Sara ricorda la penna e la ciotola del sabato ma dubita della data. Resta grata a Howard. Solo il giocatore sa del furto e della copia.

### N-176 — Il romanzo sulla panchina
- **Sistemata.** Se ha scritto domenica riprende dalla stanza. Altrimenti apre la porta oggi, con la maniglia calda solo se l'aveva già descritta. Il cassetto arriva alla quarta pagina.

### N-177 — La lettura a Howard
- **Sistemata.** Sara legge il cassetto se ha scritto a pranzo. Altrimenti, se domenica ha scritto il passaggio privato, si ferma prima.

### N-178 — Il secondo sguardo
- **Sistemata.** Testo, punti, notifiche e immagini seguono il numero di bottoni aperti. Il secondo rifiuto distingue le due scelte precedenti.

### N-179 — Rientro con le pantofole
- **Sistemata.** Josh porta gli stivaletti. Le pantofole e la camicetta possono comparire insieme. Sara nota il bottone preso male o l'asola sbagliata e ha un unico pensiero sul sogno.

### N-180 — Ritorno dal menu
- **Sistemata.** Le due opzioni che aprono un bottone al secondo sguardo chiamano una label esterna. Il rifiuto prosegue direttamente. Restano i vincoli del Complesso.

### N-181 — Cosa sa Josh
- **Sistemata.** Con la visita legge delle cassette e del caffè. Se Sara va via prima riceve anche l'aggiornamento. Senza visita Sara gli dà la notizia a casa. Vedi T-047.

### N-182 — Pausa pranzo
- **Sistemata.** Sara si stupisce della confidenza fatta a Roberta. La piazza ha orari propri e il rumore della redazione si interrompe.

### N-183 — Porta e tazze
- **Sistemata.** Primo piano dopo il saluto, porta chiusa quando Josh bussa e stretta di mano dopo l'apertura. La tazza usata compare nel retroscena solo dopo il rientro.

## Giorno 12 (13/12/2026)

### N-184 — La risposta a Daniel
- **Sistemata.** Joanie ricorda la risposta in ufficio solo dopo la serata in enoteca. Se Sara è rimasta con Josh, gliela racconta al telefono.

### N-185 — La scheda di Simon
- **Sistemata.** È Sara a dire chi ha scritto il numero sulla scheda. Joanie le chiede se l'ha salvato.

### N-186 — La palestra del lunedì
- **Sistemata.** Restano distinti seconda spalla, indicazioni a voce e correzione normale. Se Sara non è entrata, ricorda pagina 51 o il primo incontro.

### N-187 — Il calendario
- **Sistemata.** Dopo due rifiuti, Howard annota le 20:10 dopo il rientro di Josh. Le annotazioni precedenti riportano martedì alle 21:10 e giovedì alle 19:30.

### N-188 — Lo sguardo di Howard
- **Sistemata.** Sara si diverte perché Howard dice quello che pensa e riconosce di averlo visto guardare.

### N-189 — Il colletto
- **Sistemata.** Se accetta il consiglio di Joanie, Sara ricorda prima gli eventuali bottoni del giovedì, poi, in loro assenza, quello del mercoledì.

### N-190 — Le tre copie
- **Sistemata.** Howard ritaglia il pezzo dalla terza copia, quella comprata per sicurezza.

### N-191 — Il secondo sherry
- **Sistemata.** Un solo sherry porta al rientro alle 19:15. Con il secondo o dopo la scaletta si rientra alle 19:45.

### N-192 — Il bonus sulla scala
- **Sistemata.** Lampadina fuori campo durante la salita. Bonus dopo l'accensione e ritorno alla scala con o senza scarpe.

### N-193 — La lettura e il cassetto
- **Sistemata.** Howard ascolta a mani giunte. Solo dopo il rientro di Sara il giocatore vede il ritaglio nel cassetto.

## Giorno 13 (13/12/2026)

### N-194 — Il vestito della cena
- **Sistemata.** Joanie associa il blu alla cena solo se Sara lo aveva indossato e il giorno 5 erano uscite insieme.

### N-195 — La correzione dello squat
- **Sistemata.** Sara ricorda la richiesta di sole indicazioni a voce se lunedì aveva scelto così e oggi chiede a Simon il contatto.

### N-196 — La risata di Josh
- **Sistemata.** Sara riconosce il comportamento che lui le aveva suggerito nel parcheggio. Nessuna promessa di Josh.

### N-197 — Il romanzo alla cena
- **Sistemata.** Sara fa notare a Daniel la contraddizione. Lui richiama la porta o i tre capitoli e il caffè secondo il racconto del giorno 3.

### N-198 — Il sorriso davanti ai clienti
- **Sistemata.** In entrambe le versioni della terrazza Daniel richiama lo sguardo di Josh, che ha visto il sorriso.

### N-199 — Il biglietto in camera
- **Sistemata.** La lampada è accesa. Josh allunga la mano da sotto le coperte verso Sara ancora seduta.

### N-200 — Musica sulla terrazza
- **Sistemata.** La versione a clic conserva la canzone anche quando si salta il videoclip e durante il filmato muto della cerniera.

### N-201 — La scelta sulla cerniera
- **Sistemata.** Prima della risposta si vedono solo primi piani separati dopo il video C. Le due versioni condividono la regia del rifiuto. E2 compare solo se Sara accetta.

Il punto 8 della revisione è escluso per decisione di Jody. Rimane il montaggio originale di Magnus.

## Giorno 14 (13/12/2026)

Revisione secondo la sezione 11 delle regole di lavoro, fatta da una sessione nuova (Claude) che non ha scritto la giornata. Punti 4 (chat «Did you see my article?» di Mamma e Papà) e 5 (lo stelo del bicchiere al brindisi) lasciati così per decisione di Jody.

### N-202 — Dove si pranza
- **Sistemata.** Il pranzo e la cucina sono a casa di Hugo e Samantha (Jody, 13/12): sfondo `casa_barnett` e cartelli «The Barnetts'». Samantha manda a casa il resto dell'arrosto nella teglia, che Hugo passa a riprendere il giorno 16. `d14_06_cucina.webp` rigenerata nella cucina dei Barnett (13/12).

### N-203 — La sera della domenica
- **Sistemata.** La chat con Joanie cade alle 18:40, al crepuscolo, con la CG `d14_07`. La sera passa fuori scena; alle 22 Sara prende il telefono alla scrivania (CG `d15_05_daniel`, già usata per le sessioni dei giorni 15 e 16).

### N-203a — La lettura del messaggio di Daniel
- **Sistemata (14/12).** Le quattro combinazioni tra cerniera e risposta all'invito hanno un pensiero distinto. Con cerniera e «forse», Sara contesta il secondo sì che Daniel le attribuisce.

### N-203b — La battuta sulle fotocopie
- **Sistemata (14/12).** Sara riconosce la battuta di Daniel nelle parole di Hugo. Ricorda come ha reagito sabato e cosa le ha detto Josh in auto. Se sorride di nuovo se ne accorge.

### N-203c — La porta al caffè
- **Sistemata (14/12).** Se Sara ha scritto il 7 o a pranzo l'11, parla dell'uomo alla finestra. Ricorda il cassetto solo se ha scritto l'11. Altrimenti, con la porta ancora chiusa, racconta a Darius come immagina la stanza.

### N-203d — La frase sulla strada del ritorno
- **Sistemata (14/12).** Se la stanza è già scritta Sara trova l'attacco del minuto da sola, altrimenti quello della stanza. La chat facoltativa riprende l'idea del minuto in entrambi i casi (T-057a).

### N-203e — La promessa a Magnus
- **Sistemata (14/12).** Se sabato ha promesso le pagine per domenica, Sara apre una mail e rimanda l'invio a lunedì per rileggere il finale. È la ragione che darà a Magnus il 15.

### N-203f — Il manoscritto lasciato aperto
- **Sistemata (14/12).** Prima di uscire per il latte Sara scrive la terrazza, rilegge tre volte l'ultima frase e lascia il portatile aperto. La lettura di Josh resta fuori scena fino al confronto del 15.

## Giorno 15 (13/12/2026)

Revisione secondo la sezione 11 di Claude, seconda lettura di Codex il 14/12 con le CG e le chat pertinenti (T-058a–e). La terrazza viene scritta il 14 (N-203f). Rimane il dubbio già segnalato sulla messa in scena di Gym squad come dialogo.

### N-204 — Il biglietto di Magnus sulla scrivania
- **Sistemata.** Se il giorno 13 Sara ha tenuto il biglietto per sé, resta nella tasca con la zip; sulla lampada c'è un cartoncino con l'indirizzo copiato, senza nome (compatibile con la CG `d15_04`).

### N-205 — La chat di gruppo prima del gruppo
- **Sistemata.** In palestra Joanie non nomina più una chat di gruppo che crea solo a fine allenamento.

### N-205a — Dalla panca ai cavi
- **Sistemata (14/12).** Dopo le distensioni Joanie propone di provare i cavi. Vedi anche T-058b.

### N-205b — Il paragrafo per Barbara
- **Sistemata (14/12).** Solo la proposta registra `ep2_d15_proposta_barbara`. Martedì Barbara risponde al paragrafo su Ada o il signor Bello secondo il pezzo del 12.

### N-205c — Promessa e richiesta di Magnus
- **Sistemata (14/12).** La promessa del 13 ha precedenza e Sara riconosce il ritardo. Altrimenti «as promised» vale solo se Sara ha davvero inviato la promessa via chat, anche se la risposta tarda. Negli altri casi usa «as requested».

### N-205d — La tazza
- **Sistemata (14/12).** Il tè è già in scena nella CG delle 21:30. Josh ritrova la tazza sul tavolo e Sara si accorge che il tè è freddo.

## Giorno 16 (13/12/2026)

Revisione di Claude e seconda lettura di Codex il 14/12, con le CG e le chat pertinenti (T-058f–g). Il paragrafo per Barbara è stato ripreso in N-205b.

### N-206 — Le pagine per Magnus e il biglietto segreto
- **Sistemata.** Se il giorno 13 Sara ha tenuto il biglietto per sé, a cena dice solo di aver finito le cinquanta pagine: non parla dell'invio né dell'editore davanti a Josh, e Josh e Mark non ne parlano. Il segreto `ep1_editore` resta tale.

### N-206a — Gli oroscopi
- **Sistemata (14/12).** Sara chiede a Jessica se l'ha mandata Barbara, che le aveva assegnato gli oroscopi il 10.

### N-206b — Il ricordo di Jessica
- **Sistemata (14/12).** Se Sara aveva insistito, ricorda «Maybe soon» e può chiederle cosa si prova. Altrimenti ricorda la frase sottolineata nella copia di Anna Karenina.

### N-206c — Il titolo
- **Sistemata (14/12).** La scadenza delle 11:30 e il consiglio di leggere il titolo ad alta voce precedono il ritorno alla scrivania in entrambi i percorsi.

### N-206d — La visita di Hugo
- **Sistemata (14/12).** Alle 17:45 Sara è appena rientrata dal lavoro e ha ancora la borsa in spalla. La teglia è sul tavolo come nella CG.

### N-206e — L'arrivo di Darius
- **Sistemata (14/12).** Dopo l'arrivo di Mark e Joanie si sente il segnale di Darius al citofono del giorno 7. Porta i due pacchetti di biscotti del 14.

### N-206f — La risposta di Mark
- **Sistemata (14/12).** Se Sara ha parlato dell'invio, Mark accenna all'attesa di una risposta senza attribuire un genere a chi leggerà le pagine.

### N-206g — La promessa a Joanie
- **Sistemata (14/12).** Sara intende avvertire Josh prima di andare a pranzo. Resta valido il messaggio dall'autobus giovedì mattina se conferma di andare.

### N-206h — La confidenza su Jacob
- **Sistemata (14/12).** La pagina di Darius registra il retroscena sotto «What you know». Il recupero nei vecchi salvataggi avviene dal journal delle 22 del 16 o dal giorno 17, senza duplicare la nota.
