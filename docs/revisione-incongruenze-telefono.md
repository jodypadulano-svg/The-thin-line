# Revisione delle incongruenze del telefono

Registro separato dalla revisione narrativa dei giorni 1–24. Prima ricognizione del 30 novembre 2026. Nessuna modifica al gioco. Tutte le segnalazioni sono da verificare rispetto alla raggiungibilità effettiva, alle condizioni del motore e agli eventuali raccordi fuori scena.

| ID | Personaggio | File e riferimento | Problema potenziale | Proposta |
|---|---|---|---|---|
| T-001 | Magnus | game/percorsi/chat_editore.rpy:337, editore_a3 | Sara dice di riuscire a scrivere solo nei weekend, ma scrive anche in settimana. | Riformulare come difficoltà a trovare tempo regolare. |
| T-002 | Magnus | game/percorsi/chat_editore.rpy:14,36, editore_intro_pagine | La conferma di ricezione delle pagine può risultare tardiva dopo gli incontri in cui sono già discusse. | Limitare temporalmente o prevedere un'apertura alternativa. |
| T-003 | Joanie | game/percorsi/chat_amica.rpy:510–536, amica_a7 | Proposta di brunch senza verifica degli impegni del weekend. | Verificare calendario e distinguere proposta da appuntamento confermato. |
| T-004 | Darius | game/percorsi/chat_amico.rpy:264–279, amico_a3 | Invito a casa il sabato senza verifica degli appuntamenti. | Integrare calendario o rendere l'invito generico. |
| T-005 | Howard | game/percorsi/chat_howard.rpy:278, howard_a2 | Invito alle quattro per il rubinetto e presunta assenza di Josh fino alle sette senza verifica degli orari. | Controllare disponibilità e prevedere raccordo per il favore. |
| T-006 | Simon | game/percorsi/chat_simon.rpy:461, simon_a3 | Promessa di provare la playlist domani anche senza allenamento previsto. | Usare «next time» o verificare calendario. |
| T-007 | Daniel | game/percorsi/chat_daniel.rpy:132, daniel_a1 | «You haven't read a line» può contraddire eventuali condivisioni precedenti del romanzo. | Verificare flag di lettura e prevedere variante. |

## Copertura e limiti

Prima ricognizione degli otto archivi dinamici (Joanie, Darius, Barbara, Daniel, Magnus, Jacob, Howard, Simon), con esame delle registrazioni degli argomenti e di estratti dei dialoghi. Non ancora lettura integrale di tutte le alternative, né audit del motore centrale, dei messaggi inseriti nelle giornate o test di esecuzione. Nessuna assenza di segnalazioni per un personaggio implica che sia esente da errori.

Priorità del prossimo controllo: calendario, scadenze degli argomenti, prerequisiti narrativi, ripetizioni, conversazioni sospese e riprese, conseguenze degli appuntamenti promessi.

## Secondo controllo: dialoghi e motore

| ID | Riferimento | Problema | Proposta |
|---|---|---|---|
| T-008 | telefono.rpy:165–181 | Le chat generiche avviate da Sara non verificano il gradino: una Casual A può precedere il livello A. Da confrontare con la specifica dei registri, potrebbe essere intenzionale. | Verificare la distinzione fra registro e prerequisito narrativo. |
| T-009 | telefono.rpy:216–222; telefono_temporizzato.rpy: scelta_tipo | Il limite dichiarato di una chat per tipo al giorno è implementato con una sola chiave per contatto, bloccando anche gli altri tipi. | Allineare codice e specifica. |
| T-010 | telefono.rpy:150–163; chat_editore.rpy:24–25 | Magnus ha chat Flirt ricambiate ma nessuna non ricambiata registrata nei suoi archivi A/B: se non esistono altrove, la prima chat non ricambiata richiesta dal motore non può avvenire. | Verificare registro globale e aggiungere variante. |
| T-011 | chat_daniel.rpy:951 | Daniel afferma di aver letto la prima pagina anche senza un prerequisito esplicito di lettura per daniel_b1. Collegato a T-007 ma nel verso opposto. | Condizionare la frase o la disponibilità. |
| T-012 | chat_simon.rpy:1251–1272 | Sara descrive il romanzo come eventuale progetto futuro quando ne ha già scritto cinquanta pagine; la risposta «Only for my writing» alla domanda se sia stata lasciata per un hobby è inoltre ambigua, visto che Josh è ancora il compagno. | Riscrivere distinguendo relazione presente e passato. |
| T-013 | chat_amica.rpy:455–481 | Scelta del top rosso per domani non collegata esplicitamente al guardaroba del giorno successivo. | Verificare effetto e calendario, oppure rendere generico. |
| T-014 | chat_amico.rpy:442 | Sara attribuisce a Josh una notte di videogiochi fino alle tre e una colazione successiva senza prerequisito temporale. | Verificare compatibilità con le scene della mattina o rendere il ricordo non datato. |
| T-015 | chat_howard.rpy:809 | Invito a prendere il caffè domenica senza controllo del calendario o raccordo esplicito. | Verificare conseguenze dell'invito. |
| T-016 | telefono_temporizzato.rpy:157–170, 225–235 | La generazione delle entrate è chiamata da ogni sessione temporizzata, ma il flag giorno_entrata viene consumato alla prima sessione: se questa è diurna, può impedire gli ingressi serali e generare altri ingressi fuori sera. | Verificare tutti i chiamanti e limitare alla fascia serale. |
| T-017 | telefono_temporizzato.rpy:76–80; telefono.rpy:250–256 | Una chat già verificata può proseguire dopo che il prerequisito narrativo è cessato, se non ha una scadenza esplicita. | Aggiungere scadenze specifiche per eventi e introduzioni obsolete. |

T-009 è una discrepanza verificata fra commento e implementazione; le altre richiedono conferma di raggiungibilità o della specifica. Controllati estratti di tutte le sezioni A/B e le funzioni centrali di disponibilità, ripresa e ingresso. Non ancora lettura integrale di ogni battuta, verifica di tutti i chiamanti o esecuzione dei test. Non dichiarare audit integrale concluso.

## Stato delle correzioni

| ID | Stato |
|---|---|
| T-001 | sistemata (01/12). Sara chiede consiglio perché non trova un tempo regolare per scrivere, non più «only on weekends». |
| T-002 | sistemata (01/12). Dal giorno 17 tre battute dell'introduzione «le cinquanta pagine» non chiedono più conferma della ricezione; la chat non scade, perché rompe il ghiaccio con Magnus. |
| T-003 | sistemata (01/12). Il brunch di Joanie diventa un invito senza data («one of these Sundays»); tolto il pranzo inesistente con i genitori di Sara. |
| T-004 | sistemata (01/12). L'invito a cena a Darius diventa «Some night soon.», senza un sabato mai messo in calendario. |
| T-005 | sistemata (01/12). La visita di Howard per il rubinetto resta senza data né orario («one evening before seven» / «whenever suits you both»). |
| T-006 | sistemata (01/12). La playlist di Simon si prova «next time», non «tomorrow». |
| T-007 | sistemata (01/12). Sara dice a Daniel «You haven't read a line of my book.»: lui ha letto solo l'articolo. |
| T-011 | sistemata (01/12). Daniel capisce gli uomini dei racconti di Sara «from the way you talk about them», non dalla prima pagina che non ha mai letto. |
| T-008 | verificata (01/12): intenzionale. La specifica del 25/11 (§12.1) vuole Casual senza gradino; l'introduzione, sempre prima, porta ai conoscenti. Nessuna modifica. |
| T-009 | sistemata (01/12, scelta A di Jody). Resta una chat nuova al giorno per contatto; corretti commento del codice e specifica §12.1. |
| T-010 | verificata (01/12): non è un problema. La Flirt non ricambiata di Magnus è editore_n1 in argomenti_editore.rpy; il motore la propone per prima. |
| T-012 | sistemata (01/12). La scelta diventa «Not dumped. But [nome_compagno] says I live in my laptop.»; Simon ricorda pagina cinquantuno se ne avevano parlato al Lantern; Sara parla del romanzo come di un lavoro in corso. |
| T-013 | sistemata (01/12). Il consiglio sul top rosso o bianco è «for work», senza «tomorrow». |
| T-014 | sistemata (01/12). Le notti di videogiochi di Josh con Darius diventano un'abitudine al presente, senza data. |
| T-015 | sistemata (01/12). Il caffè con Howard diventa «one of these days» / «Just say when.»; il flag howard_caffe_domenica resta per usi futuri. |
| T-016 | verificata (01/12): non raggiungibile oggi. Le nove sessioni a orario (giorni 14–22) sono tutte serali, una al giorno; aggiunto un commento d'avviso nel codice. |
| T-017 | sistemata (01/12). Aggiunta la scadenza a cinque chat ad argomento con una finestra di giorni (amica_t1, amico_t1, editore_t2, howard_t8, howard_t9): se lasciate a metà si chiudono quando la finestra finisce. |
| T-018 | sistemata (01/12). Simon non fa più escursioni il sabato mattina: «Saturday mornings I'm at the open gym», coerente con l'invito del giorno 8; la domenica resta «sacred». |
| T-019 | sistemata (01/12). Chat Jacob C1: il jukebox «still plays the one song»; alla domanda «What does it want?» Jacob risponde «just that one». |
| T-020 | sistemata (01/12). Chat Jacob A7: «Still writing. A novel, actually. A publisher's reading it.» |
| T-021 | sistemata (01/12). Chat Jacob B3: la bugia «one night» resta; Sara la smaschera in un pensiero (con o senza il tradimento detto al Lantern). |
| T-022 | sistemata (01/12). Chat Jacob D1: la mano sulla nuca diventa un ricordo («I keep remembering…» / «four years and I still know where it went»). |
| T-023 | decisa (Jody, 01/12, opzione a). Chat Jacob D2: Jacob può rivelare da sé le altre donne; aggiornata la scheda di Jacob. |
| T-024 | sistemata (Jody, 01/12, opzione b). L'introduzione di Barbara non dipende più da ep2_pezzo_extra_inviato_barbara (mai impostato) e si apre quando Sara ha il suo numero (giorno 18): Sara cita «things that can't wait until morning». Poi (stesso giorno) sistemate allo stesso modo anche A1 (scadenza generica, «the morning or the night before»), A3 (la riunione del mercoledì), A4 (le foto del giorno 17, solo senza il trucco glamour: niente più foto da rifare, «Next time, darker lipstick») e B3 (un'intervista generica, «Next time: the black dress»). |
| T-025 | sistemata (01/12). Chat Barbara T1: «It took me since the cheese festival» invece di «six weeks». |
| T-026 | sistemata (01/12). Chat Barbara D1: «I'm still in my office. Everyone's gone home…», coerente con le sessioni serali. |
| T-027 | sistemata (01/12). Introduzione Daniel: le pagine sono «about fifty», non centoventi. |
| T-028 | sistemata (01/12). Chat Daniel A5: «never in the office on Monday mornings» (il giorno 22 Daniel è alla riunione del lunedì). |
| T-029 | sistemata (01/12). Chat Daniel A8: legata alla sera del giorno 22 (il flag precedente non veniva mai impostato) e riscritta sul nano invece del telecomando caduto. |
| T-030 | sistemata (01/12). Chat Daniel C2: Sara chiede «Where do you go when you don't want to be found?» invece di citare un posto mai nominato. |
| T-031 | sistemata (01/12). Chat Daniel D2: «I'm at a dinner», coerente con le sessioni serali. |
| T-032 | sistemata (01/12). Chat Howard A2: «I could come round one evening» (residuo di T-005). |
| T-033 | sistemata (01/12). Chat Howard A3: tolto l'orario 17:00–20:30, mai compreso nelle sessioni serali; Sara parla delle lasagne al passato («smelled amazing earlier»). |
| T-034 | sistemata (01/12). Chat Howard B5: legata alla sera del giorno 16 se Joanie ha ordinato il pacco (il flag precedente non veniva mai impostato); Sara chiede di tenere d'occhio il corriere «tomorrow». |
| T-035 | sistemata (01/12). Chat Howard B2: «More than once. Never properly. Margaret…», compatibile con Lorna dei giorni 11–12. |
| T-036 | sistemata (01/12, trovata da tools/controlli_coerenza.py). Introduzione di Darius: non dipende più da un flag mai impostato; il compleanno di Josh è «in February» (vademecum F1). |
| T-037 | sistemata (01/12, idem). Chat Darius A4: legata alla sera del giorno 17, dopo la cena del giorno 16. |
| T-038 | sistemata (01/12, idem). Chat Joanie A2: resa generica («I need a new dress», «one of these days after work»). |
| T-039 | sistemata (01/12, idem). Chat Simon A1: il giorno dopo ogni allenamento reale (14, 16, 18, 21 se c'è stata la palestra del 20, 24). |
| T-040 | sistemata (13/12). Chat di Josh, giorno 2. Le piante si vedono nel soggiorno. Josh chiede cosa tocchi a lui e Sara gli lascia l'annaffiatoio. Corrette anche le due risposte già salvate al caricamento. |
| T-041 | sistemata (13/12). Chat di Josh, giorno 3. Sara gli affida il compito di riappendere la tenda. Anche lo storico già salvato riceve la nuova battuta al caricamento. |
| T-042 | sistemata (13/12). Giorno 4, chat interattiva di Josh. La barra e i nuovi messaggi segnano le 13:00. L'ora precedente torna alla chiusura della chat. |
| T-043 | sistemata (13/12). Giorno 5, foto e «NO.» alle 8:25 a quattro secondi di distanza. Seguono l'invito di Josh e il sì di Sara. Al caricamento viene aggiornato anche il vecchio scambio di tre messaggi. |
| T-044 | sistemata (13/12). Giorno 6, Sara scrive alle 9:15 prima della spesa. Josh si sveglia e risponde alle 10:31. Alle 10:32 Sara gli dice che il pane è in cucina. Al caricamento si aggiornano anche i due messaggi di Sara nel vecchio storico. |
| T-045 | sistemata (13/12). Giorno 9, Josh risponde con cuore e foto alle 15:20 oppure si scusa alle 15:40. Alle 18 Sara gli comunica che lo aspetta da Howard. Al caricamento si correggono gli scambi riconosciuti, senza inventare la scelta nei vecchi salvataggi. |
| T-046 | sistemata (13/12). Giorno 9, la foto di Joanie arriva alle 15:25 o alle 15:45. Il telefono usa l'ora della scena solo durante la chat. I vecchi messaggi senza ora vengono completati quando la scelta del giocatore è disponibile. |
| T-047 | sistemata (13/12). Giorno 11, ritardo alle 18:20. Solo con la visita, caffè alle 18:50 con il testo scelto dal ramo. Solo con uscita anticipata, aggiornamento alle 18:51. Lo storico recupera le scelte anche al caricamento del vecchio messaggio delle 18:15. |
| T-048 | sistemata (13/12). Se Sara salva il numero al giorno 11, notifica, rubrica e chat riportano «Howard (next door)». Il diario mantiene il nome del personaggio. |
| T-049 | sistemata (13/12). Giorno 12, Josh riceve la foto per primo alle 8:46 e risponde in tre messaggi, oppure alle 8:48 e risponde alle 8:51. Avviso del ritardo alle 18:30. Il vecchio messaggio delle 18:25 viene aggiornato al caricamento. |
| T-050 | sistemata (13/12). Giorno 12, Joanie riceve la foto alle 8:46 e risponde con il vocale sulla cornice, oppure alle 8:47 e risponde con undici punti esclamativi e un vocale. Trascrizione o descrizione in chat. Recupero anche nei vecchi salvataggi con scelta nota. |
| T-051 | sistemata (13/12). Giorno 13, sul telefono di Sara la chiamata verso Daniel è in uscita. |
| T-052 | sistemata (13/12). Shopping alle 11:15–11:17. Al caricamento si corregge il vecchio scambio delle 15 solo se le tre righe corrispondono. |
| T-053 | sistemata (13/12). Le notifiche di Joanie alla villa sono anche nello storico delle 20:15 e 23:20. |
| T-054 | sistemata (13/12). «REPORT. NOW.» e le risposte hanno l'ora 01:12 e si leggono sotto la domenica, pur restando nel giorno narrativo 13. Le risposte salvate rimangono invariate. |
| T-055 | sistemata (13/12). Il messaggio di Daniel dell'1:12 segue le quattro combinazioni tra cerniera e pranzo. Il recupero dei vecchi salvataggi richiede entrambe le scelte e non anticipa la scena. |
| T-056 | sistemata (13/12). Giorno 14, l'avviso di sblocco del telefono arriva in cucina dopo pranzo: «Sara's phone feels different now.» invece di «tonight». |
| T-057 | sistemata (13/12). Giorno 14, la chat del maglione con Joanie ha l'ora 18:42, prima della sessione delle 22. Al caricamento i vecchi messaggi senza ora la ricevono. |
| T-057a | sistemata (14/12). Giorni 14 e 15, entrambe le aperture di `amico_t1` riprendono il minuto da sola discusso al caffè, anche se la stanza era già scritta. Invariati scadenza, riprese e storico. |
| T-058 | sistemata (13/12). Giorno 15, dopo il litigio Sara conferma il pranzo a Daniel alle 22:40 e lui risponde alle 22:49. Al caricamento i vecchi messaggi senza ora la ricevono. |
| T-058a | sistemata (14/12). In `simon_intro` l'invito a scrivere e la spalla richiedono la lezione dell'8. Altrimenti il numero arriva da Gym squad e Sara parla della panca. |
| T-058b | sistemata (14/12). In `simon_t1` Simon ammette di essersi distratto senza citare una settima ripetizione inesistente. |
| T-058c | sistemata (14/12). In `daniel_intro` Sara può citare la prima copia firmata o rispondere secondo ciò che sa della lettura di Josh. Se la risposta precedente non è partita, la scelta si riapre dopo la scoperta. |
| T-058d | sistemata (14/12). La conferma a Daniel interrompe il silenzio. Un'entrata ignorata del 15 scade normalmente senza riattivarlo. La conferma non consuma il premio di una chat libera. |
| T-058e | sistemata (14/12). Con il «forse» del 13 la chat `amica_t1` scade alla conferma o dal 18. Il controllo vale anche per le riprese (T-017). |
| T-058f | sistemata (14/12). Dopo la cena del 16 in `amico_t2` Darius domanda dell'invio solo se Sara ne ha parlato a tavola. Col biglietto segreto domanda come si è sentita a finire le cinquanta pagine. |
| T-058g | sistemata (14/12). In `amico_t2` il cappotto richiede il messaggio di Sara nello storico di `amico_t1`, anche se la chat è rimasta incompleta. Altrimenti Darius ricorda la pagina del minuto da sola. In `amico_c1` Sara richiama la stanza. |

