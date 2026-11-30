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
