# Giorno 26 · venerdì · scheda (bozza 02/12/2026)

**Stato: approvata da Jody il 02/12 (anche le [PROPOSTE], con le risposte del Q&A riportate sotto e nel [registro](../decisioni.md)); codice scritto il 02/12 (`ep2_giorno26.rpy`).** Dove una riga qui sotto e il registro differiscono, vale il registro. Le righe **[APPROVATO]** vengono dal [registro delle decisioni](../decisioni.md) (Giorno 26 e Inchiesta, 28/11/2026; Giorno 25, 01/12), dal [calendario 22–35](calendario-giorni22-35-2026-11-25.md) e dalla [scala di Howard](howard-scala-visite.md). Le righe **[PROPOSTA]** sono mie e richiedono un sì esplicito di Jody (Regola 0, regole di lavoro punti 1 e 3).

Titolo proposto: **«Old Pictures»**.

## Fatti in ingresso (Continuity Engine)

- **Data e orari:** venerdì 26. Lavoro 9–17. Ultimo giorno lavorativo prima del weekend (27 uscita a quattro, 28 finale dell'Episodio 2).
- **Dal 24:** `ep2_d24_appuntamento` (Simon, Daniel, Joanie, Darius, Howard, Jacob) o `ep2_d24_romanzo`; `ep2_d24_howard_dice` / `ep2_d24_howard_tace` (Howard l'ha vista uscire, 50%); `ep2_d24_tardi`, `ep2_d24_mark_parla`, scusa Joanie/passeggiata. Le conseguenze di Howard si giocano **oggi**.
- **Dal 25:** `interest_hugo` (+1/+3); Hugo legge **stasera** il discorso scritto con Sara («tomorrow night… in front of people who matter», `ep2_giorno25.rpy`). Daniel visto con un'altra donna (nessun flag: scena senza scelta). Palestra: `palestra_sessioni`, `simon_progressi_fatto`, `simon_coppia_fatto`; `ep2_d25_visto_joanie_simon` / `ep2_d25_ha_guardato_joanie_simon`.
- **Dal 17:** `ep2_d17_ha_guardato_joanie_simon`.
- **Inchiesta:** accettata il 22 o no; casella corrente (indirizzo / mendicante `inchiesta_altra_vittima` / vecchio caso `inchiesta_vecchio_caso`).
- **Howard:** `howard_visite` (gradino della scala), `complesso_crocerossina`, Interest Howard.

## Scaletta

### 1. Mattina · casa (breve)
- **[PROPOSTA]** Raccordo di poche righe, senza scelte: Josh nomina il discorso del padre di stasera («Dad's actually nervous. I didn't know he could be.»). Se `ep2_d24_howard_dice`, Josh è più freddo del solito ma non dice niente: l'esito di Howard si scopre nel pomeriggio (vedi 4).

### 2. Redazione · mattina · la busta
- **[APPROVATO]** Evento fisso per chi ha accettato l'inchiesta il 22, indipendente dalla casella: busta anonima minatoria sulla scrivania, «Quattro righe erano più che sufficienti».
  - **[PROPOSTA]** Testo inglese: *«Four lines were more than enough.»* su un foglio piegato, senza firma, nessun francobollo (qualcuno è entrato in redazione).
- **[APPROVATO]** Sara può parlarne a Barbara, sinceramente preoccupata: nessun articolo vale la sua vita, può rinunciare senza dimostrare niente. Scelta: **abbandonare** il filone o **continuare**.
  - **[PROPOSTA] Ramo «non ne parla»** (da definire per il registro): Sara infila la busta nel cassetto e decide da sola, con la stessa scelta continuare/abbandonare. Barbara non lo sa (flag `ep2_d26_busta_detta_barbara` per eventuali seguiti).
  - **[PROPOSTA]** Flag `inchiesta_abbandonata` se abbandona (chiude le sessioni future). Nessun effetto numerico finché Jody non li decide; ipotesi da valutare: Barbara +1 se Sara si confida.
- **[APPROVATO]** Chi non ha accettato l'inchiesta: lavoro ordinario + `redazione_evento_ordinario`. **[PROPOSTA]** `call barbara_convocazione` come il 25 (20%).

### 3. Redazione · sessione investigativa (se continua)
- **[APPROVATO]** Tre azioni della casella corrente (risolutiva / parziale / infruttuosa, liste separate dal 25).
- **[APPROVATO] Casella 4, secondo incontro con Dawn** (solo con `inchiesta_vecchio_caso`): Dawn aveva sentito dell'altra prostituta, non sapeva il luogo né aveva collegato le morti; davanti al collegamento teme un serial killer; ricorda che la prima vittima aveva smesso con la strada poco prima di morire grazie a un **cliente facoltoso** che pagava molto; le altre ne parlavano con invidia; Dawn non sa chi fosse. Nessun detective, agenda o mandante. Falsa pista Magnus solo implicita, mai detta.
  - **[PROPOSTA] Ricontatto** (da definire per i due rami del 22): ramo con le istruzioni del sabato → Sara usa quel canale in anticipo (un biglietto lasciato dove Dawn le aveva detto, risposta in giornata); ramo senza istruzioni → Sara torna di pomeriggio nella via del primo incontro e la trova. Da verificare sui flag reali del 22 prima di scrivere.
  - **[PROPOSTA] Secondarie nuove per la casella 4:** parziale → **Roberta** (se non già usata) o **il fotografo**, che ricorda «una ragazza che girava in un'auto troppo bella per quella strada», senza marca né targa; infruttuosa → **il bar di fronte al lampione**, il proprietario non parla con i giornalisti.
- **[APPROVATO]** Chi è indietro recupera la propria casella (vecchio caso, mendicante o indirizzo) con i menu del 25.

### 4. Pomeriggio · rientro · Howard
- **[APPROVATO]** **Un solo invito** di Howard, con il **prossimo gradino** della scala in base alle visite accettate (`howard_visite`), non al calendario: nel percorso più avanzato lo **step 5, le tende**; chi è indietro recupera il proprio gradino. **Nessuna seconda visita la sera.** Effetti dalla bozza della scala (step 5: accettare il massaggio Howard +2, Corr +1 / ringraziare e andare Howard +1).
  - **[PROPOSTA]** La torta del calendario (nuovo 5) diventa la scusa d'apertura di qualunque gradino: Howard la porge sul pianerottolo «per ringraziarla», poi l'invito. Nessun effetto proprio. Lo step 5 è previsto «un sabato»: lo adatto a venerdì pomeriggio, salvo diverso parere.
  - **[PROPOSTA]** Rifiutare l'invito: grigio con il Complesso (come il 23); senza Complesso, nessun effetto.
- **[APPROVATO] Conseguenza del 24** (solo se Howard l'ha davvero vista uscire, non dipende dall'invito): Interest Howard ≥ 5 → tace e lo fa capire a Sara, **Howard +2**; altrimenti l'ha raccontato «per caso» a Josh, **Suspicion +3**.
  - **[PROPOSTA]** Ramo tace: sul pianerottolo, prima dell'invito, «Nice dress on Wednesday. I didn't see a thing.» Ramo parla: nessuna scena con Howard su questo; la sera Josh, prima che Sara esca, «Howard says you looked nice on Wednesday.» e una riga di silenzio (il confronto vero resta al 28 se Suspicion ≥ 8).
- **[APPROVATO, superato]** «Aiutare Howard a sistemare la cucina» la sera (mese-1) è escluso dalla regola del 28/11 (niente seconda visita).

### 5. Sera · a casa di Joanie
- **[APPROVATO]** Se il 24 Sara è uscita con **Daniel, Simon o Jacob**: dialogo esteso e specifico, coerente con quello che è successo davvero. Il giocatore può **confermare, mostrarsi incerta o negare** l'interesse. Joanie reagisce secondo il proprio rapporto con ciascuno, senza presumere l'attrazione di Sara. Valori e dialoghi da definire.
  - **[PROPOSTA] Spunti per ramo:** *Jacob* → Joanie è dalla sua parte (lo sa Jacob, non Sara) e spinge con leggerezza; si aggancia alle fotografie. *Daniel* → Joanie eccitata dal «capo di Josh» (G2), vuole i dettagli del jazz club; se Sara nomina la donna elegante del 25, Joanie: «Then make him choose.». *Simon* → Joanie è complice e insieme rivale segreta: incoraggia Sara con un sorriso strano; il giocatore che sa del 17/25 legge il sottotesto, Sara no (o sì, vedi 6).
  - **[PROPOSTA]** Uscita con Joanie, Darius, Howard o romanzo: serata breve senza questo dialogo, solo le fotografie.
- **[APPROVATO] Nuovo invito** (solo con Daniel, Simon o Jacob e uscita «andata bene»): messaggio spontaneo di lui, libera **mercoledì 31**? Joanie: «See? It's fate!»; osserva la reazione di Sara (variabile con l'Interest). Accettare / indecisa / rifiutare. **Un appuntamento alla volta.** Criteri ed effetti da definire prima del codice.
  - **[APPROVATO 02/12] Criteri di «andata bene»:** *Jacob* → lo ha rivalutato (scelta Jacob +2 del 24); *Simon* → ha detto «Deal» (`simon_palestra_frequente`); *Daniel* → ha appoggiato la testa sulla spalla oppure è stata al gioco nello sfottò. Effetti: accettare +2 al contatto, indecisa nessun effetto, rifiutare −1. Un «sì» fissa l'appuntamento del 31 (blocca altri inviti).
- **[APPROVATO] Le vecchie fotografie** del periodo con Jacob (calendario, nuovo 6): acconciatura, abiti e atteggiamento molto diversi, sembra un'altra persona. **La reazione di Sara è una scelta**; dettagli dell'aspetto da concordare.
  - **[PROPOSTA]** Scelta: «I miss her a little.» (Jacob +1) · «I like who I am now.» (Confidence +1). Aspetto: capelli più corti e lisci, trucco marcato, giacca di pelle (ispirata ai ricordi in seppia del 24). Numeri solo se Jody li approva.

### 6. Notte · telefono
- **[APPROVATO]** Dal 26 si apre un **argomento facoltativo** con Joanie su Simon, solo con `ep2_d17_ha_guardato_joanie_simon` **e** `ep2_d25_ha_guardato_joanie_simon`. Nessun effetto numerico approvato.
  - **[PROPOSTA]** Argomento in `argomenti_amica.rpy`, disponibile dal rientro del 26 alla fine dell'episodio. Sara scrive «I saw you. Twice.»; Joanie non nega, risponde divertita e la provoca (G2): «And you stayed. Twice.». Due risposte di Sara: ammettere la curiosità / chiudere lì. Nessun numero finché Jody non decide. Di persona, da Joanie, Sara non ne parla (resta un pensiero).
- **[PROPOSTA] Hugo:** verso le 22:30 messaggio di Hugo, asciutto: «They stood up. Your words.» Rispondere «I'm glad.» → Hugo +1 · non rispondere → niente. Se il 25 ha obbedito («Yes, Hugo.»), una riga in più: «You listen. Good.» (nessun appuntamento) **[APPROVATO 02/12]**.
- **[PROPOSTA]** Finestra libera 22:30–23:00 con `telefono_minuti_sessione`.

## Flag

- **Letti:** `ep2_d24_appuntamento`, `ep2_d24_howard_dice`, `ep2_d24_howard_tace`, `simon_palestra_frequente`, scelte del 24 con Jacob e Daniel, `ep2_d17_ha_guardato_joanie_simon`, `ep2_d25_ha_guardato_joanie_simon`, `interest_hugo` e l'obbedienza del 25, `howard_visite`, `complesso_crocerossina`, stato e casella dell'inchiesta, rami del 22 con Dawn.
- **Scritti [PROPOSTA]:** `ep2_d26_busta_detta_barbara`, `inchiesta_abbandonata`, `inchiesta_dawn_cliente` (casella 4), `ep2_d31_appuntamento` (o il meccanismo già usato per il 24), `ep2_d26_foto_reazione`.

## Risposte di Jody (Q&A 02/12)
1. **Busta:** confidarsi con Barbara +1; ramo cassetto senza effetti.
2. **Invito del 31:** criteri come sopra; +2 / — / −1.
3. **Fotografie:** Jacob +1 / Confidence +1; look rock (capelli più corti e lisci, trucco marcato, giacca di pelle).
4. **Howard:** step 5 di venerdì pomeriggio va bene; la torta apre l'invito.
5. **Sera:** il discorso di Hugo è con Samantha; Josh a casa, Sara da Joanie.
6. **Telefono su Simon:** ammettere la curiosità Joanie +1, Corruption +1; chiudere lì nessun effetto.
7. **Messaggio di Hugo:** rispondere «I'm glad.» Hugo +1, non rispondere niente. Tolta la riga «Sunday. Lunch.»: se il 25 ha obbedito, solo «You listen. Good.».
8. **Dawn:** biglietto (ramo con istruzioni del sabato) / stessa via (ramo senza).

## Note tecniche (dopo l'approvazione)
- File `game/episodio2/ep2_giorno26.rpy`, `call ep2_d26` in `ep2_flusso.rpy`, casella 4 e minaccia in `percorsi/inchiesta_caselle.rpy`, argomento in `percorsi/argomenti_amica.rpy`, preset di debug, test `giorno26`, inquadrature, ledger (`day-26`) e controlli del Continuity Engine prima del commit.
