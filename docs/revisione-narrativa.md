# The Thin Line — Registro delle possibili correzioni narrative

[Revisione incrementale dei giorni 17–35 · segnalazioni aperte dal 14 dicembre](revisione-incrementale-17-35.md)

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

## Giorno 17 (13/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: la finestra «dark» alle 14 nel ramo glamour; il luogo delle foto extra (Barbara dice «downstairs», il cartello è la redazione); il pensiero «in the afternoon» sul top ricevuto dopo il lavoro.

### N-207 — La sessione delle 22 davanti alla palestra
- **Sistemata.** Dopo «starts home» la sessione si svolge a casa (cartello delle 22, CG `d15_05_daniel` come ai giorni 14–16). La CG `d17_palestra_telefono_libero` non è più usata.

### N-208 — La frase della firma
- **Sistemata.** Scelta e battuta della versione a clic dicono «I don't know... I may have to think about it.», come la versione a tempo.

## Giorno 18 (13/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: la sesta stampa «diversa» sulla scrivania di Barbara anche quando il 17 non ci sono state foto extra; «alone on the sofa» nel ramo del ballo quando Josh rientra verso le nove.

### N-209 — Il top nero piegato
- **Sistemata.** Con il pranzo confermato, il 17 Sara piega il top lungo la piega del pacco: il 18 lo ritrova piegato sul cassettone, anche se annulla il pranzo.

### N-210 — Howard e il telefono
- **Sistemata.** A cena il telefono di Howard resta a faccia in giù accanto al pane: «For once, Howard lets it wait». Prima diceva che non sembrava averne uno a cui tenesse, contro le sue chat sempre pronte.

## Giorno 19 (13/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: Jacob «twenty-six» (oggi ha 31 anni, la rottura è di quattro anni fa); «It's the same boutique» senza legame con il giorno 13; nel ramo del biglietto segreto Sara parla di Magnus a Samantha; «You didn't tell me what he asked» quando il 16 Sara aveva accennato alla scena.

### N-211 — Joanie sa già del pranzo
- **Sistemata.** Se il 16 Sara si è confidata con Joanie dopo la lite (e il pranzo era confermato), a The Lantern Joanie non si stupisce: è lei a chiedere del pranzo.

### N-212 — Il ritratto rimandato
- **Sistemata.** Se il 18 Sara non resta la mezz'ora, il 19 alle 9:05 Barbara la aspetta col ritratto, come promesso («Tomorrow morning, first thing»). Niente numero: quello resta legato alla mezz'ora in più.

### N-213 — Middlemarch
- **Sistemata.** Sara e Jessica non l'avevano ancora discusso insieme: Sara dice che aspettava che Jessica le dicesse che non aveva capito, invece di ricordare una discussione mai avvenuta.

## Giorno 20 (13/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: «Coffee man» detto da Joanie anche quando a The Lantern la storia degli undici caffè non è uscita; il reggiseno nella borsa di Joanie (ramo degli occhiolini) mai ripreso il 20.

### N-214 — Josh e Magnus nel ramo del biglietto segreto
- **Sistemata.** Col biglietto di Magnus tenuto segreto il 13, Josh non sapeva né delle pagine né dell'appuntamento. La mattina del 20 Sara glielo dice nell'ingresso («I wanted there to be something real before I told you»); il segreto `ep1_editore` si chiude.

### N-215 — La CG della sedia a metà cena
- **Sistemata.** «Listen to him, smiling» non riusa più `d20_e1_sedia` (Josh in piedi che scosta la sedia): resta lo sfondo del locale. Se serve, una CG nuova da proporre.

### N-216 — La sessione dopo la camera
- **Sistemata.** Col ramo romantico la camera comincia alle 23: la sessione del telefono va dalle 23:50 a mezzanotte e venti. Negli altri rami resta 23:00–23:30.

## Giorno 21 (13/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: con il pranzo annullato Joanie cancella dalla lista la voce su Daniel «as if she'd smelt it» anche nei rami in cui non sapeva del pranzo.

### N-217 — Joanie e i messaggi del 20
- **Sistemata.** Se il 18 c'è stato il pranzo e il 20 Sara non è andata da Joanie, Joanie non ha saputo niente di Magnus: con Darius Sara dice «That's what Joanie will say», e Joanie chiede lei com'è andata. Nel ramo con la chat dei gradini Joanie cita il messaggio com'era («He didn't say yes», con il punto), non in maiuscolo.

### N-218 — La foto delle undici
- **Sistemata.** Tolta la foto della mano di Josh mandata a Joanie «at eleven last night», che non era nello storico e cadeva mentre Sara era in camera nel ramo romantico: la mano la racconta Sara.

## Giorno 22 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: Josh ha già preparato il personaggio per il mercoledì di Mark anche se dice di sì solo stasera (il 20 aveva detto «probably not»).

### N-219 — Il report di Josh
- **Sistemata.** Il 21 sera Josh torna alle 20:20, cena e si addormenta sul divano: il report non può essere «last night, after the convention». Ora l'ha finito stamattina sull'autobus e l'ha mandato dal telefono; Daniel lo legge alla riunione delle quattro.

## Giorno 23 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: «Read the last page aloud» ripetuto dopo la lettura del 20 (e ripreso il 24); «You said eight on Saturday and did nine» quando il 20 Sara non dice un numero; Josh che chiede «How was the book?» senza sapere del pranzo con Magnus; nessuna sessione libera del telefono il 23.

### N-220 — La risposta a Magnus nel ramo della scrittura
- **Sistemata.** Se il 20 Sara è rimasta a scrivere, la sua eroina ha già scelto sulla pagina cinquantuno: Sara dice di averla fatta scegliere e di essersene pentita («I'd chosen for her»), e Magnus risponde «That's a better answer than the page». Negli altri rami restano i due nomi in cima al foglio.

## Giorno 24 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: con l'appuntamento da Joanie l'uscita dà comunque Corruption +1 e un segreto nel Diario, e al rientro (se Howard ha parlato) Sara sceglie fra scuse inventate anche se da Joanie c'è stata davvero (Darius ne è stato esentato il 09/12, Joanie no). Da valutare anche il 31: Darius ha davanti «her fifty pages», ma la cinquanta è nel cassetto di Magnus.

### N-221 — Le pagine nella borsa
- **Sistemata.** La pagina cinquanta è rimasta a Magnus (N-048) e Sara non l'ha contata: niente più «fifty pages… his fingerprints on the last one». Sara pensa «Magnus's pages are in my bag. They've been in his hands, and they look it»; la scelta è «Give him the pages.» (aggiornati anche debug e test).

### N-222 — Il ballo accennato al Lantern
- **Sistemata.** Il 19 a The Lantern, nel ramo del ballo, Sara diceva «He asked me to dance, Jo», e il 24 Joanie si stupiva di non averlo saputo (N-101). Ora al Lantern Sara accenna solo alla saletta («There was this little room, Jo. Just the two of us. And in the middle of lunch he—»).

## Giorno 25 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: la telefonata di Hugo al fisso della redazione usa il suono `telefono_vibra`; nel ramo del discorso da casa la serata (banca 18:30, palestra, Simon e Joanie dopo la chiusura, cena, invio alle 21:48) regge solo se la palestra chiude presto.

### N-223 — La prima pagina di Josh
- **Sistemata.** Il 24 sera, nel ramo del romanzo, Josh ha già sentito Sara leggere la prima pagina: la mattina del 25 chiede la seconda («I've been thinking about the first all the way to the kettle»).

## Giorno 26 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: sul pianerottolo sono le 17:40, ma le scene riusate del giorno 18 (tazze, lampadina) dicono «6:30 p.m.»; il messaggio di Hugo (numero non salvato, per scelta) e il «I'm glad.» di Sara restano dialogo e non entrano nello storico.

### N-224 — Howard e l'abito del 24
- **Sistemata.** Con Simon, il 24 Sara aveva maglia crema e gonna (Jody, 10/12): Howard ora dice «Nice skirt on Wednesday.». Negli altri rami resta «Nice dress on Wednesday.».

## Giorno 27 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: nel bagno del bowling Joanie dice «I'll get it out of you on Wednesday», ma il 31 non ha scene con Joanie.

### N-225 — Hugo e il file del discorso
- **Sistemata.** Se il 25 Sara ha mandato il discorso da casa (`ep2_d25_hugo_discorso_inviato`), Hugo non dice più «I haven't got the file»: l'ha stampato, ci ha scritto sopra e ha cancellato la mail. Negli altri rami resta com'era.

### N-226 — L'angolo con Darius
- **Sistemata.** Il ricordo non parla più di un abbraccio «a beat longer»: con l'abbraccio (nuovo flag `ep2_d24_abbraccia_darius`, segnato il 24) sono le due pacche «like a brother», senza il saluto militare e la risata. Nei salvataggi fatti dopo il 24 il flag manca e il ricordo è quello del saluto.

### N-227 — Il ciondolo di Jessica
- **Sistemata.** Il pensiero sulla redazione usava la CG del giorno 19 con il cuore di Roberta: ora usa `d4_03_jessica_vestito`, e Sara ricorda che il cuore è uguale a quello di Roberta.

## Giorno 28 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: il «Again?» di Josh davanti agli scatoloni di Howard, senza scatoloni nei giorni prima; il «typing like the house is on fire» anche nel ramo «brava ragazza», dove Sara scrive due pagine prudenti.

### N-228 — Gli orecchini due notti di fila
- **Sistemata.** La notte del 27 Josh si addormenta mentre Sara si toglie gli orecchini; la notte del 28 ora si addormenta raccontandole la battuta migliore del film del primo appuntamento.

## Giorno 29 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Nessun dubbio aperto.

### N-229 — Il titolo del romanzo
- **Sistemata.** La sera Sara apriva «The Quiet Room», che è il tascabile di Darius (giorni 24, 28, 31). Ora apre «the manuscript»: il romanzo di Sara resta senza titolo.

### N-230 — Il bacio del romanzo
- **Sistemata.** «I made her stop before it» contraddiceva il finale riscritto il 15, che c'è in tutti i rami: la protagonista bacia lo sconosciuto. Ora Sara pensa di averlo scritto e poi di essersene scusata per mezza pagina.

### N-231 — Il fidanzato, non il marito
- **Sistemata.** Nel romanzo l'uomo della protagonista è il fidanzato (giorno 15): «the husband» diventa «the fiancé».

## Giorno 30 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: a cena, se è entrata da Howard, Sara dice «I just helped him for a bit» con gli scatoloni, ma nel ramo dell'album restano sul pianerottolo e nella faccenda in divisa non li tocca (può essere una mezza bugia).

### N-232 — L'ora del ragù e delle tende riusati
- **Sistemata.** Le scene del 26 aprivano con «5:50 p.m.» anche quando le richiamano i giorni 30, 32 e 34, dopo il pianerottolo delle 18: fuori dal 26 l'intestazione dice «Evening». Resta da verificare, nei giorni 32 e 34, il «At half past six» del ragù.

## Giorno 31 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Gli appuntamenti richiamati (`appuntamento2_*`, incontri con Jacob) non sono stati riletti in questa revisione.

### N-233 — Il fidanzato nella lettura di Darius
- **Sistemata.** Darius diceva «the husband against the other man»: ora «the fiancé», come nel romanzo dal giorno 15 (N-231).

### N-234 — Il 31 non presume il 24
- **Sistemata.** Le battute con «again» e le scuse ripetute ora dipendono da quello che è successo davvero il 24: Josh («Again I got back», `ep2_d24_tardi`), Mark («Again», `ep2_d24_mark_parla`), Howard sul pianerottolo («Another lovely Wednesday», «Out again?», se l'ha vista il 24) e nel racconto di Josh (`ep2_d24_howard_dice`), le piastrelle «spread to the kitchen» (`ep2_d24_scusa_joanie`) e «Two Wednesdays» (`ep2_d24_scusa_passeggiata`). Negli altri casi le battute sono senza ripetizione.

## Giorno 32 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Nessuna correzione narrativa. Restano aperti, come dubbi segnalati a Jody: con la sola bugia del 24 Josh dice «last Wednesday», che il giovedì 32 si capisce come il 31; sul pianerottolo sono le 17:45, ma le scene riusate del 18 (tazze, lampadina) dicono «6:30 p.m.» (come al 26). Non riletto: `howard_pigiama_regalo`.

## Giorno 33 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: il 29 i ceci sono «the one thing he's sure of», il 33 c'è «the thing from October» andata male; e il gioco non ha mai detto in che mese siamo (l'unico riferimento è il compleanno di Sara, 11 novembre). Non riletti: gli incontri con Jacob richiamati, `palestra_nuova_iscritta`.

### N-235 — Il segreto del venerdì
- **Sistemata.** Il segreto dell'uscita con Jacob diceva «Friday the 33rd», cioè il numero del giorno di gioco: ora «Friday: out with Jacob…». Al caricamento i salvataggi vecchi ricevono il testo nuovo.

## Giorno 34 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: al reading Sara avrebbe prestato a Josh il primo Imogen Vale «when they were children»; che si conoscessero da bambini non è mai stato stabilito. Non riletti: `howard_abito_prova`, `howard_pigiama_regalo`.

### N-236 — Le visite da Howard riusate all'una
- **Sistemata.** Sul pianerottolo del 34 è l'una, ma le scene riusate avevano ore serali: tazze e lampadina «6:30 p.m.», ragù e tende «Evening» (introdotto con N-232), l'album «Evening», e nel ragù «At half past six». Ora l'ora resta solo nel giorno d'origine (18 per tazze e lampadina, 26 per ragù e tende); altrove l'intestazione non ha ora, l'album non ce l'ha mai, e nel ragù fuori dal 26 c'è «An hour later». Questo chiude anche il dubbio delle «6:30 p.m.» al 26 e al 32.

### N-237 — Josh che fischietta
- **Sistemata.** «It's the second morning running» presumeva che Josh avesse fischiettato il 33 mattina, dove era preoccupato o parlava dei ceci. Ora, se la sera prima è uscito con Joanie, «He was humming it last night, too.»; altrimenti la riga si ferma al fischio.

## Giorno 35 (14/12/2026)

Revisione secondo la sezione 11, fatta da una sessione nuova (Claude). Il dubbio del 34 su Sara e Josh «when they were children» è chiuso: amici d'infanzia è canone (flashback, Jody 12/12). Restano aperti, come dubbi segnalati a Jody: «He's let me do his tie twice» con una sola cravatta in scena; Josh le pesta il piede «twice» nel ballo e «four times» nello sfottò; «Lily has one» senza che la spilla di Lily si sia mai vista.

### N-238 — L'orologio dei Barnett
- **Sistemata.** L'orologio avanti di quattro minuti è quello dei genitori di Sara (28, con la storia di Andrew). Ai Barnett ora c'è un orologio alto che Hugo carica da sé ogni domenica e che nessun altro può toccare; dopo pranzo «goes on ticking, loud enough to count by».

### N-239 — Gli orecchini, terza volta
- **Sistemata.** «Asleep before she's got her earrings out» ripeteva la notte del 27 (già tolta al 28, N-228). Ora Josh «gets as far as the pillow, still in his shirt, and is gone».

## Faccende di Howard (14/12/2026)

Revisione del modulo `game/percorsi/howard_faccende.rpy` e dei suoi punti di chiamata (giorni 17, 22, 23, 24, 29, 30), fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: il 30 Sara, entrata per gli scatoloni, chiede di nuovo «Is there anything I can do to help?» e Howard, che non si raddrizzava, le fa fare la prima faccenda mentre gli scatoloni restano fuori; l'aiuto normale apre ogni volta con Howard «just back from the shops».

### N-240 — L'ingresso doppio del giorno 30
- **Sistemata.** Il 30 Howard ha già guidato Sara oltre la soglia; la prima faccenda diceva poi «Howard steps back from the door to let her in». Ora il giorno 30 passa `alla_porta="dentro"` e la faccenda apre con «Inside, Howard takes his hand from her hip at last and looks round the flat as if it had let him down.».

## Allenamenti in palestra (14/12/2026)

Revisione di `game/percorsi/palestra_sessioni.rpy` e dei giorni 25, 29, 31, 33 contro `docs/game-design/palestra-modulo-ricorrente.md`, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: al 25 la sessione si conta prima della soglia delle 8, al 29/31/33 dopo (il percorso minimo resta a 7 all'inizio del 33); la scena dei progressi esiste solo al 25; dal 29 il sì all'invito non ha una battuta di Sara; «You've been listening to me and Nell» al 33 con Simon presente.

### N-241 — «I don't make it twice a year»
- **Sistemata.** Al rifiuto del 25 Simon diceva «I don't make it twice a year» e poi rinnovava l'invito al 29, 31 e 33. Ora: «Offer stands. I'll ask again.».

## Missioni di Barbara (14/12/2026)

Revisione di `game/percorsi/barbara_convocazioni.rpy` e `barbara_missioni.rpy` e dei giorni 19, 22–26, 29–33, fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: il messaggio «My office, please.» non resta nella chat di Barbara; nessun testo riporta Sara dalla divisa bordeaux ai suoi vestiti; la missione 17 rifiutata ripete «I got you a dress like mine» con la CG del regalo.

### N-242 — Gli abiti di Barbara fuori dalla redazione
- **Sistemata.** Con le missioni 17 e 19 Sara portava l'abito «in the newsroom until the end of the shift», ma nei giorni 22, 23, 24, 25, 31 e 32 usciva prima della fine del turno (fiume, casa editrice, caffè) e le CG la mostravano vestita normale. Ora in quei giorni le due missioni non si estraggono (`BARBARA_GIORNI_FUORI`), né dalla convocazione né dalla Gattina.

### N-243 — Il bacio della missione 5 dopo la 18
- **Sistemata.** La 18 (30/20) può precedere la 5 (40/30). Con la 18 già fatta Barbara chiede «May I kiss you again, Sara? Slowly, this time.» e Sara risponde «I was wondering when you'd ask again.».

## Secondi appuntamenti del mercoledì (14/12/2026)

Revisione di `game/percorsi/secondi_appuntamenti.rpy` contro la routine del 31 e i primi appuntamenti del 24, fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: il rubinetto della doccia che Josh avrebbe allagato «On Saturday» (il 27) non compare al 27 né al 28.

### N-244 — Da Howard «long past midnight»
- **Sistemata.** Nel ramo della camera Sara vedeva «long past midnight», poi «One more…» diceva «It's nearly eleven» e la notte ripartiva alle 23:40. Ora l'orologio segna «nearly half past eleven», il ramo della camera salta «One more…» e segna il rientro tardivo: Josh la trova fuori.

### N-245 — Daniel sotto casa alle 11 con «One more…»
- **Sistemata.** Con «One more…» l'etichetta diventa «Outside Sara's building — Nearly midnight», coerente con Josh già a casa alle 23:40.

### N-246 — Il ramo di Darius che non scattava mai
- **Sistemata.** La battuta sulla «woman in pearls» richiedeva il primo appuntamento con Daniel, impossibile nel secondo con Darius. Tolta la condizione; resta la riga che si vedeva sempre.

## Diario del menu di pausa (14/12/2026)

Revisione di `game/core/diario.rpy`, di `TAPPE` in `game/core/stato.rpy` e di tutte le chiamate a `nota_sara`, `retroscena`, `segreto` e `tappa`, fatta da una sessione nuova (Claude). Jody ha chiesto di sistemare anche i tre dubbi.

### N-247 — Tappe vuote e diario fermo al giorno 20
- **Sistemata.** `TAPPE` aveva testi solo per Simon, Daniel, Howard e Magnus (Magnus fino alla tappa 1): Magnus dal 20, Barbara, Jacob, Joanie e Darius mostravano una riga vuota. Ora ci sono i testi per tutti, più le tappe nuove: Simon 4 (primo allenamento in coppia), Daniel 3 (primo bacio, 31 o 35), Magnus 3 (la spilla del 35), Barbara 2 (il contratto da stagista, 17/30/33).
- Note nuove in prima persona in «What Sara knows»: Simon (allenamento in coppia), Daniel (bacio del 31, bacio del 35, brindisi del 35), Magnus (la spilla), Jacob (incontri 1, 2, 3), Barbara (il bacio delle missioni 5 o 18).

### N-248 — La voce di Sara nel diario
- **Sistemata.** «What Sara knows» è come la scriverebbe lei, ma le note dei giorni 2, 8 e 9 erano in terza persona («She admits it without a problem», «Or so she says», «she'd rather not be touched», «She feels enormously tender»). Riscritte in prima persona; un callback after_load aggiorna i salvataggi.

### N-249 — Jacob, «after four years»
- **Sistemata.** La nota del 19 diceva «Jacob, after four years», ambigua tra la durata della storia (quattro anni, A5) e il tempo da quando si sono lasciati (quattro anni, battute del 19 e del 33). Ora: «Jacob. Four years since I last saw him.».

### Dubbio sul pranzo con Daniel
- Chiuso per errore come «il pranzo non avviene mai»: avviene al 18 se confermato il 15. Vedi N-256.

## Chat del cellulare · Simon (14/12/2026)

Revisione di `game/percorsi/chat_simon.rpy` e `tools/telefono/simon.txt` (introduzione, A1–A8, B1–B5, T1–T5, C1–C3, D1–D2), fatta da una sessione nuova (Claude). Resta aperto, come dubbio segnalato a Jody: in T5 Simon la aspetta «Mondays and Wednesdays», mentre le visite cadono anche di martedì, giovedì e venerdì.

### N-250 — Simon a ventidue anni
- **Sistemata.** In T2 Simon diceva «I was twenty-two and twice this size», contro il 24 («I was the skinny one… Arms like a coat hanger»). Ora: «I was twenty-two and still a coat hanger.».

### N-251 — Gli hamburger proposti dopo l'uscita
- **Sistemata.** C3 (camicia «Never found the occasion», il posto degli hamburger col muretto) non aveva condizioni e poteva uscire dopo l'uscita con Simon del 24 o del 31. Ora richiede `ep2_d24_appuntamento != 'simon'` e `fatto('ep3_d31_primo') != 'simon'`; il posto è «by the river», come il muretto del 24.

### N-252 — «Four weeks ago»
- **Sistemata.** B3 può uscire dal 14, quando quattro settimane prima Sara non andava ancora in palestra. Ora: «When you started you couldn't hold a plank for twenty seconds.».

## Chat del cellulare · Howard (14/12/2026)

Revisione di `game/percorsi/chat_howard.rpy` e `tools/telefono/howard.txt` (introduzione, A1–A8, B1–B5, T1–T13, C1–C3, D1–D2), fatta da una sessione nuova (Claude). Restano aperti, come dubbi segnalati a Jody: i peli grigi sul pianerottolo due anni dopo la morte del gatto (reggono col gatto dei Kowalski); «Last Train Home» (A4) e *September Rain* (24), due film con la stessa idea della stazione.

### N-253 — Nove passi o venti
- **Sistemata.** In D2 «It's nine steps to your door», contro i venti passi del 24, del 31, del 34 e del pigiama. Ora «twenty steps» e «Twenty isn't many».

### N-254 — Due Duchess
- **Sistemata.** Il gatto di Howard (A5) e la cagnolina di Len nell'inchiesta si chiamavano entrambi Duchess. Il gatto ora è Pearl.

### N-255 — «Late on Thursdays»
- **Sistemata.** In T2 Howard diceva che Josh fa tardi il giovedì, che nel gioco non ha nessun riscontro. Ora: «He works late, doesn't he? Your [nome_compagno].», coerente con B1 («I hear him leave early and come back late»).

## Chat del cellulare · Daniel (14/12/2026)

Revisione di `game/percorsi/chat_daniel.rpy` e `tools/telefono/daniel.txt` (introduzione, A1–A8, B1–B5, T1–T5, C1–C2, D1–D2, N1–N3), fatta da una sessione nuova (Claude). `daniel.txt` allineato al file generato (T-030, T-031). Resta aperto, come dubbio segnalato a Jody: in A5 Daniel «never in the office on Monday mornings», mentre lunedì 22 è in riunione con Josh (regge se la riunione è di pomeriggio).

### N-256 — Il segreto del pranzo con Daniel
- **Sistemata.** Il segreto del 13 («Daniel invited her to lunch, «one day». She said maybe, and didn't tell…») restava uguale anche dopo il pranzo del 18. Ora, se il pranzo avviene, diventa «Lunch with Daniel on Thursday the 18th, about the book. [nome_compagno] doesn't know.».

## Chat del cellulare · Magnus (14/12/2026)

Revisione di `game/percorsi/chat_editore.rpy` e `tools/telefono/editore.txt` (due introduzioni, A1–A8, B1–B5, T1–T3, C1–C2, D1–D2, N1–N2), fatta da una sessione nuova (Claude). `editore.txt` allineato al file generato (scadenza di T2). Restano aperti, come dubbi segnalati a Jody: il mezzo giudizio di `intro_pagine` («in one sitting», «Too careful», «Write more of her») prima del responso del 23; in T1 Magnus «non ha più scritto una riga» da quando è morto un uomo, mentre nel gioco non risulta scrittore.

### N-257 — T2 «The pages I sent» dopo la casa editrice
- **Sistemata.** T2 («While you wait», «You have been admirably silent») era aperto dal 15 al 22, anche dopo la visita del 20 e dopo che Magnus aveva scritto di aver letto le pagine. Ora vale solo prima del 20 e se `intro_pagine` non è ancora stata fatta; scade dal 20.

## Chat del cellulare · Barbara (14/12/2026)

Revisione di `game/percorsi/chat_capa.rpy` e `tools/telefono/capa.txt` (introduzione, A1–A8, B1–B5, T1–T5, C1–C3, D1–D2, N1–N2), fatta da una sessione nuova (Claude). `capa.txt` allineato al file generato (T-025, T-026). Restano aperti, come dubbi segnalati a Jody: in A3 Sara chiede del «dress code» della riunione del mercoledì dopo tre riunioni; T1 «up since nine» regge perché Barbara risponde solo in orario di lavoro.

### N-258 — Il bacio della firma che può non esserci
- **Sistemata.** Le chat intime di Barbara si aprivano con `sara_stagista`, anche se Sara firmava il 30 o il 33 senza nessun bacio; N2 diceva «I kissed you as one blots a page». Il segno `bacio_capa` non veniva mai impostato. Ora si segna al bacio del 17 (anche `ep2_d17_bacio_firma`) e ai baci delle missioni 5 e 18; le intime di Barbara richiedono `bacio_capa`. In N2, senza il bacio della firma: «It was a beginning, Sara. I kissed you as one blots a first page.» (bozza; «blots» resta perché Sara risponde «It didn't feel like blotting»). I salvataggi vecchi si aggiornano al caricamento.

### N-259 — La sesta foto che Sara non ha visto
- **Sistemata.** In T5 Barbara citava «the sixth photograph», che Sara vede solo se il 18 resta con lei. Ora, senza quella sera, dice solo «I've kept it in the good drawer.».

## Chat del cellulare · Jacob (14/12/2026)

Revisione di `game/percorsi/chat_ex.rpy` e `tools/telefono/ex.txt` (introduzione, A1–A8, B1–B5, T1–T5, C1–C2, D1–D2), fatta da una sessione nuova (Claude). `ex.txt` allineato al file generato (T-019, T-022, «tonight»/«on friday»). Restano aperti, come dubbi segnalati a Jody: in A1 gli amici passano al club «every friday», mentre al 19 Jacob si prende il venerdì libero; la mappa della costa (in A2 Sara non la guarda, al 19 Jacob la tiene capovolta); al primo incontro Sara dice di nuovo «You kept it.» anche se ha già visto il jukebox nel finale del 19.

### N-260 — A4 dopo aver visto il club
- **Sistemata.** A4 («You never said», «come see it») si apriva anche dopo il finale del 19 o il primo incontro, quando Sara il club e il jukebox li ha già visti. Il finale del 19 segna `ep2_d19_club_visto`; A4 richiede che manchino quel segno e `jacob_incontro_1`.

### N-261 — L'apertura di A2
- **Sistemata.** Quando scriveva per primo Jacob ricordava l'ostello sotto la pioggia, ma la prima parte parla del viaggio verso la costa. Ora: «remember the coast. seven hours for a two hour drive».

### N-262 — La domanda sul jukebox in C1
- **Sistemata.** Dopo T-019 il jukebox «still plays the one song», ma Sara chiedeva ancora «What does it want?». Ora «Still the one song?».

## Chat del cellulare · Joanie (14/12/2026)

Revisione di `game/percorsi/chat_amica.rpy` e `tools/telefono/amica.txt` (introduzione, A1–A8, B1–B5, T1–T10, C1–C3, D1–D2), fatta da una sessione nuova (Claude). Sorgente già allineato. Resta aperto, come dubbio segnalato a Jody: A2 («everything I own is beige», «FINALLY») non ha limiti di giorno e può arrivare dopo lo shopping del 13 e del 14.

### N-263 — Riferimenti geografici
- **Sistemata.** Contro la decisione del 16/11 (ambientazione universale): in T4 di Joanie «best washed plates in england» → «in the building»; in `secondi_appuntamenti` «We did Year Nine French together» → «We did French together at school»; al 33 «the shiniest banister in Europe» → «in the world». Le lingue («holiday Spanish», canzoni francesi) restano.

## Chat del cellulare · Darius (14/12/2026)

Revisione di `game/percorsi/chat_amico.rpy` e `tools/telefono/amico.txt` (introduzione, A1–A8, B1–B5, T1–T3, C1–C3, D1–D2), fatta da una sessione nuova (Claude). `amico.txt` allineato al file generato (scadenza di T1). Restano aperti, come dubbi segnalati a Jody, alla luce del canone «Sara e Josh amici d'infanzia, Josh 27 anni»: A5 («What was [nome_compagno] like at sixteen?»), B4 («before I came along»), A1 e A3 («never told me» su Big Phil e la band); in B5 «twenty bucks» per l'ambientazione universale.

### N-264 — Il ballo di fine anno
- **Sistemata.** In A2 Darius prendeva in giro Josh per il ballo «for fifteen years»; con Josh di 27 anni il ballo è di una decina d'anni fa. Ora «for ten years».

### N-265 — Venti o quindici anni
- **Sistemata.** In T3 «Twenty years I've been losing biscuits», contro «Fifteen years. He's my brother» (B1) e «since school» (diario). Ora «Fifteen years».

## Revisione di fine giornata · giorno 36 (14/12/2026)

Rilettura §11 di `ep3_giorno36.rpy`, `inchiesta_segretario` e `inchiesta_viaggio`, `palestra_bilancia`, `palestra_stacco` e il cardio, la voce 36 di `JOSH_JOURNAL`, la scheda del 14/12 e il ledger `day-36`. L'ha fatta una sessione nuova (Claude), diversa da quella che ha scritto la giornata. Le sei correzioni sono state approvate da Jody e applicate il 14/12; i dubbi restano aperti. CG, i due video e il testo NSFW mancano per scelta e non sono contati come errori. Non sono stati eseguiti né `check.py` né i test Ren'Py. Gli identificativi `N-D36-*` evitano di sovrapporsi alla revisione dei giorni 17–35 ancora in corso.

### N-D36-1 — Gli abiti di Barbara al caffè con Joanie
- **Sistemata (14/12, approvata da Jody).** `game/percorsi/barbara_convocazioni.rpy:47`: `BARBARA_GIORNI_FUORI` comprende il 32 per il pranzo al caffè con Joanie, ma non il 36. **Ramo:** Sara è stagista, la convocazione o la Gattina estrae la missione 17 o 19 (abito di Barbara «in the newsroom until the end of the shift») e il pranzo è con Joanie (`ep3_d35_ballo == "daniel"` o `ep3_d35_bacio_daniel`). In questo caso Sara esce dalla redazione con l'abito della missione, mentre la CG del caffè (`ep3_giorno36.rpy:258`) la mostra «in a pale blouse» (stesso problema di N-242).
- **Proposta:** aggiungere 36 a `BARBARA_GIORNI_FUORI`. Più preciso, ma più lungo da scrivere: escludere le due missioni solo quando `d36_pranzo_joanie()` è vero.
- **Applicata:** 36 aggiunto a `BARBARA_GIORNI_FUORI`.

### N-D36-2 — Il viaggio di Nadia senza il trasloco
- **Sistemata (14/12, approvata da Jody).** `game/percorsi/inchiesta_caselle.rpy:75-77` e `:669`: `inchiesta_viaggio` si apre «a qualunque casella», ma la prima battuta («A woman moving out might have been moving away.») presuppone il trasloco di Nadia, che Sara scopre solo con `inchiesta_appartamento` (infruttuosa del 32, flag `inchiesta_appartamento`). **Ramo:** inchiesta attiva, il cambio di appartamento non è ancora stato fatto. Le due piste possono essere offerte insieme il 36, e Sara può scegliere prima il viaggio.
- **Proposta:** aggiungere `and fatto("inchiesta_appartamento")` alla condizione del 36, così le battute approvate restano invariate. In alternativa serve una prima battuta diversa per chi non conosce il trasloco, da approvare.
- **Applicata:** il viaggio richiede `inchiesta_appartamento`.

### N-D36-3 — «It's Monday» negli altri giorni
- **Sistemata (14/12, approvata da Jody).** `game/percorsi/inchiesta_caselle.rpy:34-35` offre il segretario «dal 36 in poi» in ogni giorno, ma la vedova del 33 dice «He's only in on Mondays» (`:620`) e la voce del menu è «Ring the rowing club. It's Monday.» (`:151`). **Ramo:** inchiesta attiva, quando il 36 Sara sceglie una pista secondaria oppure fa il registro in ritardo (il 36 o dopo). Il segretario arriva allora di martedì o più tardi: la voce del menu è falsa e lui non dovrebbe essere al circolo. Lo stesso vale per «last night», che `:647-650` gestisce già, ma solo per la battuta di Sara.
- **Proposta:** in `inchiesta_risolutiva()` restituire `inchiesta_segretario` solo di lunedì (`(giorno - 1) % 7 == 0`). Negli altri giorni la casella resta senza pista risolutiva e si offrono le secondarie. In alternativa si toglie «It's Monday.» e si cambia la battuta della vedova, ma questo tocca il 33.
- **Applicata:** il segretario si offre solo di lunedì; gli altri giorni nessuna risolutiva.

### N-D36-4 — «I've only ever danced with people who say sorry»
- **Sistemata (14/12, approvata da Jody).** `game/episodio3/ep3_giorno36.rpy:269`, pranzo con Joanie, ramo B1 (il ballo con Daniel al 35 senza bacio). Sara ha già ballato con Daniel se c'è stato il videoclip del 13 (`ep1_d13_videoclip`) o il ballo nella saletta del 18 (`ep2_d18_ballo`). In quei rami la frase è falsa.
- **Proposta:** mostrare l'ultima frase solo se mancano sia `ep1_d13_videoclip` sia `ep2_d18_ballo`. Negli altri casi la battuta si ferma a «…before I did.». Nessun testo nuovo.
- **Applicata:** con `ep1_d13_videoclip` o `ep2_d18_ballo` la battuta si ferma a «…before I did.».

### N-D36-5 — «With her mouth full»
- **Sistemata (14/12, approvata da Jody).** `game/episodio3/ep3_giorno36.rpy:372`. Nel ramo spinning, dopo il pranzo con Joanie, Sara ricorda «She said it with her mouth full». Ma al caffè Joanie ha davanti solo due caffè (CG `d36_d1`, `:258`), e nel ramo B1 la scena dice «She isn't eating, and she's forgotten to pretend she is» (`:272`).
- **Proposta:** «She said it over her coffee, with her eyes shining. I thought it was for me.» Va approvata da Jody perché cambia una battuta già approvata.
- **Applicata:** «She said it over her coffee, with her eyes shining.»; sentinella in `canone_vietato.txt`.

### N-D36-6 — Camicetta crema e jeans nelle piste del 32
- **Sistemata (14/12, approvata da Jody).** Il problema c'era già il 33. `game/percorsi/inchiesta_caselle.rpy:567` (`inchiesta_ricevimento_foto`) e `:589` (`inchiesta_appartamento`) descrivono Sara «in a cream blouse and jeans», l'abito del 32. Il 36 indossa camicetta chiara e pantaloni grigi (scheda, abito [PROPOSTA]; CG `d36_b3`, `d36_d1`, `d36_v2`). **Ramo:** inchiesta in ritardo (foto non ancora vista), oppure il cambio di appartamento scelto il 36 come secondaria. Le CG sono già nel gioco.
- **Proposta:** dal 33 in poi usare `via_cg()` al posto di quelle due CG, oppure produrre una variante con i pantaloni grigi. Jody può anche decidere che la differenza è tollerabile: in quel caso basta annotarlo qui.
- **Applicata:** il 33 e il 36 le due piste usano le varianti `d32_c1_archivio_foto_grigio` e `d32_c3_annunci_grigio` (camicetta chiara e pantaloni grigi), segnaposto finché non si generano.

### Dubbi del giorno 36 da chiarire con Jody
- **«He said it to the waiter as well.»** (`ep3_giorno36.rpy:78`): al 35 Greene non dice «God bless» a nessun cameriere. Al buffet parla con Tomasz e a Sara dice solo «That's between me and God» (`ep3_giorno35.rpy:722-731`). Si può tenere come fatto fuori scena oppure cambiare la battuta.
- **«…asked him about his pension.»** (`:132`): al 35 non compare. È Greene a chiedere a Josh che lavoro fa. Fuori scena è plausibile.
- **«The last class has gone home»** alle 19:15 di lunedì (`:364`): per una palestra è presto. Accettabile se lo studio di spinning chiude prima del resto.
- **Il 33 promette lunedì:** al rifiuto del 33 Sara pensa «It'll still be one flight on Monday», ma il 36 la finestra di Barbara non si riapre (decisione dell'11/12). Si può tenere com'è (lei non sale) o ritoccare la battuta del 33.
- **Howard e palestra:** la scheda mette la faccenda alle 17:15 e la palestra alle 18:00. Il cartello del modulo dice solo «After work». Cambiarsi, fare la faccenda e rientrare in 45 minuti è stretto, ma non contraddice nulla di scritto.
- **Rifiniture:** nel ramo «già fumatrice» «Sara takes one without looking either» (`:138`) ha un «either» senza riferimento, perché la riga sul pacchetto offerto senza guardare compare solo nell'altro ramo. «Three girls on a fire escape» (`:201`) chiama scala antincendio il terrazzino.
- **Prompt delle CG:** `d36_b1`, `d36_b2`, `d36_c1`, `d36_c2`, `d36_f3`, `d36_g1` e `d36_g2` non dicono cosa indossa Sara. Nei prompt vanno specificati camicetta chiara e pantaloni grigi, e dopo la doccia gli abiti del giorno con i capelli bagnati.
- **Fuori dal 36:** al ballo del 35, nello stato A, Daniel dice «You dance the way you write, I expect» come se non avessero mai ballato, anche con `ep1_d13_videoclip` o `ep2_d18_ballo`. Va girato alla revisione del 35.

### Controllato senza errori
Orari (7:30, 9:00, 10:45, 13:00 e la chat delle 13:05, sera, 18:00, 19:15, 20:00, telefono 22:30–23:30) e giorni della settimana nei cartelli. Joanie e il primo bacio (`ep3_d32_joanie_bacio`, `ep3_d32_joanie_ancora`, stati B e C, bacio lungo con l'abito nero). Jessica e il brindisi, solo con `ep3_d35_brindisi_merito`. La vedova e il segretario. «Last night» solo il 36. La spilla con `ep3_d35_spilla_domanda`. Gli sfottò in colazione, terrazzino, pranzo e cena. Il fumo in faccia: soglia letta all'arrivo, uno step al giorno, step 2 solo con `bimbo == 1` da prima, nessuna finestra per firmare. Il contatore delle pause. I livelli di Simon (3 e 4) e il cardio. I richiami del 17 e del 25 nello spinning (stretching room, ufficio, Mark). La chat di Josh delle 13:05, uguale per tutti. Le CG riusate del terrazzino.
