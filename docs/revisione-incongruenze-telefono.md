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
