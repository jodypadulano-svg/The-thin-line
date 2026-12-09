# Giorno 31 · mercoledì · scheda (09/12/2026)

**Stato: Q&A completato con Jody il 09/12 (risposte in fondo); tutte le righe sono approvate. Codice scritto il 09/12 in `game/episodio3/ep3_giorno31.rpy` (chiamato da `ep3_inizio` dopo il 30), secondi appuntamenti in `game/percorsi/secondi_appuntamenti.rpy` e `jacob_incontro_2`, piste in `inchiesta_caselle.rpy`, goblet squat e terzo generico in `palestra_sessioni.rpy`, `jump debug_d31`, test `giorno31` (eseguito il 09/12: 7/7 verdi), ledger `day-31`. Dialoghi in bozza; prompt delle 51 CG in `docs/prompt-immagini/inquadrature-giorno-31.md` (da generare), canzone «Disturbing Perfection» e video degli sguardi descritti in `docs/prompt-audio.md` (da produrre).** Le righe **[APPROVATO]** vengono dal [registro](../decisioni.md) («Giorno 31 · Secondi appuntamenti», 03/12), dall'[integrazione 29–31](giorni29-31-integrazione-2026-12-04.md) (04/12), dal [calendario 22–35](calendario-giorni22-35-2026-11-25.md) e dal [modulo palestra](../game-design/palestra-modulo-ricorrente.md). Le righe **[APPROVATO 09/12]** sono state proposte da Claude e approvate nel Q&A. Dove una riga e il registro differiscono, vale il registro.

**Regola 0:** nessuna riga di questa scheda deroga al vademecum. Punti da tenere d'occhio: **D2/D3** (Daniel padrone della serata anche quando si rompe il tacco; nessuna soggezione), **F2** (Josh non compare con Daniel), **A5** (Jacob la tradiva: il ballo non riapre il passato da solo), **B2** (se Sara fuma, Barbara lo nota alla consegna; nessuna nuova scena), regole di lavoro §7 (nessuna parte intima; il bacio con Daniel non è una scena esplicita). Hugo non compare (A6 non si applica).

Titolo **[APPROVATO 09/12]**: **«Called Shot»** (il colpo dichiarato: il biliardo con Jacob, e Daniel che ha preparato la canzone).

## Fatti in ingresso (Continuity Engine)

- **Data:** mercoledì 31, terzo giorno dell'Episodio 3. Lavoro 9–17. Sera: seconda serata D&D di Josh (la prima era il 24, `ep2_d24_josh_esce`).
- **Appuntamento:** `ep2_d31_appuntamento` fissato il 26 (Jacob, Simon o Daniel dopo un'uscita del 24 andata bene) **oppure** il 30 al telefono (Joanie, Darius, Daniel, Howard, Simon, Jacob con `jacob_incontri == 0`). Quindi il 31 può essere un **secondo** appuntamento **o un primo** (chi il 24 è uscito con un altro, o non è uscito). Il 24 ha registrato `ep2_d24_appuntamento` (una sola persona) e, per Jacob, `jacob_incontri`.
- **Primi appuntamenti esistenti (24):** Simon hamburger sul muretto; Daniel jazz club (abito verde, fisso dal 03/12); Joanie a casa sua; Darius caffè e biscotti, via lunga sul fiume; Howard film *September Rain* sul divano; Jacob `jacob_incontro_1` (The Lantern, jukebox). Routine del 24: specchio, copertura di Joanie, Howard vede (50%), Mark (25%), «One more…», rientro con Suspicion.
- **Inchiesta:** il 30 la risolutiva all'Hotel Gaston ha dato `inchiesta_albergo_dettaglio` (bottiglia sempre uguale, ordinata per nome; mance piegate in quattro). **Attenzione:** la pista del 31 approvata il 04/12 parte dall'**autista** del cliente, ma l'08/12 Jody ha scelto la bottiglia e le mance al posto dell'autista (Q&A del 30, domanda 6). Vedi domanda 3.
- **Articolo:** `ep3_articolo_taglio` («convenzionale» / «personale») dal 29; il 30 la pagina delle librerie (dedica vera nel taglio personale). Consegna il 31, solo senza inchiesta.
- **Darius:** `ep2_d24_darius_pagine` se il 24 ha avuto le cinquanta pagine di *The Quiet Room*; il 24 ha detto «Next Wednesday». Se il 24 non le ha avute, conversazione ordinaria.
- **Palestra:** il 29 eventuale sessione (`palestra_tapis_occupati`, invito in coppia, lat machine = livello 1, o generico a due varianti). Il 30 niente palestra. Al 29 al massimo la seconda proposta della coppia: il 31 può essere la terza, con l'avviso.
- **Barbara:** `sara_stagista` (dal 17 o dal contratto del 30). Convocazione ordinaria per le stagiste.
- **Howard:** `howard_visite` ≤ 6 dopo il 30; `complesso_crocerossina`. Josh fuori casa la sera.
- **Telefono:** `ex_t5` è scaduto il 30. Nessun invito nuovo il 31 (l'appuntamento è oggi).

## Scaletta

### 1. Mattina · redazione
- **[APPROVATO] Con l'inchiesta attiva:** `inchiesta_sessione` con le piste non consumate. Nuova risolutiva dal livello dell'albergo: Sara risale da un dettaglio del cliente a una **fermata ricorrente** in un luogo apparentemente scollegato dall'albergo. Nessuna identità (né il poliziotto né il mandante). Nuova infruttuosa: la segnalazione anonima dell'uomo che ha litigato con Nadia; un testimone conferma, ma era una questione personale con un ex cliente.
- **[APPROVATO 09/12] Il ponte della risolutiva** (sostituisce l'autista del 04/12, incompatibile con la scelta dell'08/12): la bottiglia. L'annata ordinata per nome non era nella carta dell'albergo: la portava ogni volta la stessa enoteca. Sara telefona all'enoteca fingendo di voler regalare quella bottiglia; il commesso dice che la consegnano anche, una volta al mese, a un indirizzo di un circolo di canottaggio sul fiume. Flag `inchiesta_enoteca_fermata`.
- **[APPROVATO 09/12] La segnalazione anonima:** un biglietto nella casella di Sara (luogo e ora: il chiosco dei fiori di fronte alla stazione, un martedì). La fioraia conferma il litigio: lui gridava di un debito. Una CG, nessun avanzamento.
- **[APPROVATO] Senza inchiesta:** Sara consegna l'articolo a Barbara; commento coerente col taglio del 29, possibilità di difenderlo o accettare modifiche. Nessun effetto numerico approvato.
- **[APPROVATO 09/12] La consegna:** taglio convenzionale → Barbara: pulito, si legge, «Nobody will remember it.»; Sara può proporre di riscrivere l'attacco (flag `ep3_d31_attacco_riscritto`) o lasciarlo così. Taglio personale → Barbara taglia la dedica trovata il 30 («Too much you.»); Sara la difende (flag `ep3_d31_dedica_difesa`, Barbara la lascia con un sorriso) o accetta il taglio. Solo flag, nessun punteggio.
- **[APPROVATO]** Per le stagiste: `barbara_convocazione` prima di pranzo, come il 29 e il 30.

### 2. Pausa pranzo · Darius
- **[APPROVATO]** Pranzo con Darius. Con `ep2_d24_darius_pagine`: le ha lette e propone un'interpretazione inattesa della protagonista: non fedeltà contro desiderio, ma attrazione verso una **diversa identità**. Senza pagine: conversazione ordinaria. Nessun romanticismo automatico, nessun punteggio approvato.
- **[APPROVATO 09/12] Dove e come:** stesso caffè di fronte alla redazione, stesso tavolo alla finestra. Le pagine tornano con la matita nei margini (Darius: «You'll hate the pencil.» il 24). La sua frase chiave: «She's not choosing between two men. She's choosing between two women. And one of them is her.» Senza pagine: il gioco del 24 («what they're not saying») con un'altra coppia, e Darius chiede del libro senza insistere.
- **[APPROVATO 09/12] Scelta:** con le pagine, Sara può dirgli che ha ragione (Darius +1, flag `ep3_d31_darius_ha_ragione`) o che si sbaglia («She loves him.», nessun effetto, flag `ep3_d31_darius_sbaglia`). Senza pagine: nessuna scelta.

### 3. Dopo il lavoro · palestra
- **[APPROVATO] Evento quotidiano:** Sara trova una borraccia abbandonata vicino a un attrezzo e la porta alla reception. Breve, indipendente da Simon, senza effetti.
- **[APPROVATO] Modulo:** primo allenamento in coppia (8 sessioni e Simon ≥ 25, avviso prima del terzo rifiuto), oppure livello successivo con Simon, oppure generico in rotazione. Una sessione per visita.
- **[APPROVATO 09/12] Accesso:** come il 29, menu «Go to the gym / Go home» a fine turno. Con un appuntamento la sera Sara ci va lo stesso se vuole (la palestra chiude il turno alle 18:30, l'uscita è alle 20).
- **[APPROVATO 09/12] Terzo generico** (il primo dei tre da progettare): gambe, cyclette, leg press, leg curl, stretching (la proposta del 04/12). Entra nella rotazione come terza variante.
- **[APPROVATO 09/12] Livello 2 con Simon** (chi ha già fatto la lat machine): goblet squat, Simon le insegna a tenere il manubrio al petto e a scendere fra le ginocchia; Simon +1, oppure +2 se Sara gli chiede di contare le ripetizioni ad alta voce. Goblet squat approvato da Jody il 09/12.

### 4. Sera · casa, Josh esce
- **[APPROVATO 09/12]** Josh parte per la seconda serata D&D (zaino, i dadi, Mark che ha un nuovo gatto o un nuovo dado). Riuso della struttura del 24: `ep2_d24_josh_esce` riscritto senza data fissa, poi l'uscita o il romanzo.
- **[APPROVATO 09/12] Senza appuntamento:** il romanzo da sola, come il 24 («Four pages. I like all of them.»), poi Josh rientra. Breve.

### 5. Sera · l'appuntamento (solo con `ep2_d31_appuntamento`)
- **[APPROVATO] Regola modulare:** richiamare il primo incontro non ancora vissuto con quella persona, o il successivo; non presumere che il primo sia avvenuto il 24. Il giorno ospitante gestisce segreto, rientro e congedo.
- **[APPROVATO 09/12] Primo appuntamento il 31:** se il 24 Sara non è uscita con quella persona, si gioca la sua uscita del 24 (stesse label e CG), con le righe legate alla data rese neutre (per Darius «Twice in one day» resta vero, perché a pranzo c'è anche il 31). Routine del 24 identica: specchio, copertura di Joanie, Howard vede (50%), Mark (25%), «One more…», rientro e Suspicion. Segreto `ep3_d31_uscita`.
- **[APPROVATO] Secondi appuntamenti:**
  - **Jacob · biliardo.** Scommessa sempre proposta, accettabile o no. Vince Jacob: un lento. Vince Sara: Jacob beve un analcolico con l'ombrellino rosa. Primo colpo fisso, con molta fortuna la palla si ferma vicinissima alla buca. Secondo colpo facilissimo, uguale per tutti: pausa, poi imbucare o sbagliare apposta. Con la scommessa, sbagliare = scegliere il ballo; Jacob se ne accorge e non lo dice. Senza scommessa, nessuna penitenza. Nessun bacio. Al ritorno, breve riflessione sul presente.
  - **Simon · mercatino serale all'aperto**, passeggiata, bancarelle, un suo interesse estraneo allo sport. La cena a casa sua resta per il terzo.
  - **Darius · mostra d'arte pop**, informale; aneddoti, Sara si rilassa. Contrasto col «pranzo elegante» precedente.
  - **Joanie · piccolo concerto in un locale intimo**, stessa atmosfera raccolta, complicità. Nessuna tappa nuova.
  - **Howard · cena a casa sua**, preparata con cura; per lui conta più che per lei. Coordinare con la scala delle visite.
  - **Daniel · secondo appuntamento riservato** (non pubblico). Tre momenti, massimo **8 Interest**: aneddoto domestico su Josh (difenderlo 0 / neutrale +1 / rincarare +3, piccola Corruption); tacco rotto, Daniel porta l'auto (0 / +1 / confronto favorevole con Josh +3; Daniel non nomina Josh); il brano poco noto dell'album amato da Sara, preparato da Daniel a sua insaputa (fino a +2). Sotto casa, **bacio solo se Interest Daniel > 50 e Corruption > 50**, sempre su iniziativa di Sara; altrimenti saluto.
- **[APPROVATO 09/12] Dettagli da fissare** (domande 7–10):
  - **Jacob:** nel retro del locale di Jacob, dove si svolge anche il primo incontro (tavolo da biliardo sotto un telo). *Correzione al codice del 09/12:* il The Lantern il mercoledì è chiuso (`jacob_incontro_1`), quindi il biliardo non può essere lì. Accettare la scommessa Jacob +1; sbagliare apposta Jacob +2 e Corruption +1; imbucare Jacob +1 (ride, beve l'ombrellino fino in fondo). Rifiutare la scommessa: nessun effetto.
  - **Simon:** l'interesse è la **cucina** (Jody 09/12). Al mercatino conosce ogni spezia delle bancarelle e ne compra per una ricetta: prepara la cena a casa sua del terzo appuntamento. Scelta: lasciare che scelga lui le spezie per lei Simon +2, guardarlo trattare col venditore Simon +1.
  - **Darius:** la mostra è di manifesti pubblicitari degli anni Sessanta; Darius inventa una storia per ogni faccia stampata, il gioco del 24 applicato ai quadri. Scelta: giocare anche lei Darius +2, guardarlo giocare Darius +1. Il contrasto è con il jazz club elegante di Daniel, non con un «pranzo elegante» di Darius (il suo primo appuntamento è il caffè con i biscotti): nessun riferimento a un pranzo elegante.
  - **Joanie:** una cantante sola con la chitarra in un locale da trenta posti; Joanie conosce la cantante. Durante una canzone Joanie le appoggia la testa sulla spalla: lasciarla Joanie +2, spostarsi con un sorriso Joanie +1. Nessun bacio.
  - **Howard:** la cena **non** conta come visita della scala (non incrementa `howard_visite`), è un appuntamento a parte. Tovaglia buona, candele, un arrosto che gli è riuscito a metà. Brindisi «To company.»: brindare Howard +1, «To good neighbours.» Howard +1 ma lui ci resta male (pensiero). Col complesso attivo, nessuna scelta grigia: non c'è una richiesta.
  - **Daniel:** salottino privato di un ristorante dove lo conoscono per nome. Aneddoto: Josh che ha riparato il rubinetto della doccia e ha allagato il bagno, con un tutorial in pausa sul telefono bagnato. Corruption +1 nel ramo «rincarare». **La canzone (Jody 09/12):** l'album amato da Sara è *Life in Watercolor* di **Patty Ivory**; il brano poco noto è **«Disturbing Perfection»**. Daniel l'ha saputo da [nome_compagno] alla riunione del 22 (una domanda quasi casuale, Josh risponde subito, coerente con F2); Sara non lo sa e non viene rivelato. Il brano verrà creato davvero e si sentirà in un **video dedicato con un gioco di sguardi** fra Sara e Daniel. Abito: un vestito nuovo con i tacchi (blu notte), non il verde del jazz club.
- **[APPROVATO 09/12] Congedo per tutti:** dopo il secondo appuntamento, «One more…» come il 24 (Joanie esclusa), poi rientro con le regole del 24: tardi → Suspicion +2; Mark o Howard che parlano → +2 / +3 e la scusa «I was at Joanie's».

### 6. Notte
- **[APPROVATO 09/12]** Josh rientra (il D&D, una riga sul personaggio). Telefono 23:30–00:00 come il 27, senza inviti. Chi è uscita: un messaggio della persona dell'appuntamento (una riga per ciascuno, nessuna scelta).

## Conteggio battute (stima)
Mattina 20–25 per ramo, Darius 18–22, palestra 12–18, Josh esce 8, romanzo 12, ciascun secondo appuntamento 30–45, notte 12. Con tutti i rami la soglia di 120 è superata ampiamente; il percorso più corto (senza inchiesta, senza palestra, senza appuntamento) è sui 75: lo segnalerò a chiusura.

## Q&A di Jody (09/12/2026)

1. **Titolo:** → «Called Shot».
2. **Primo appuntamento il 31** (invitato il 30 senza uscita del 24): → si rigioca la sua uscita del 24, stesse CG e routine, righe datate rese neutre. Il secondo appuntamento resta per un mercoledì successivo.
3. **Inchiesta:** → ponte dall'enoteca (bottiglia → consegna mensile al circolo di canottaggio sul fiume). L'autista del 04/12 decade.
4. **Articolo:** → consegna con difendere/accettare, solo flag. L'uscita sul giornale si decide coi giorni 32–35.
5. **Darius a pranzo:** → lettura «two women, and one of them is her»; «ha ragione» Darius +1, «si sbaglia» nessun effetto.
6. **Palestra:** → gambe come terza variante generica; goblet squat come livello 2 (Simon +1, +2 se Sara gli chiede di contare).
7. **Punti dei secondi appuntamenti:** → tutti come proposti; la cena di Howard resta fuori dalla scala delle visite.
8. **Daniel e la canzone:** → lo sa da [nome_compagno], riunione del 22. Album *Life in Watercolor* di Patty Ivory, brano «Disturbing Perfection»; la canzone sarà prodotta davvero e accompagnerà un video con un gioco di sguardi.
9. **Mostra di Darius:** → contrasto con il jazz club di Daniel.
10. **Simon:** → la cucina (spezie al mercatino, prepara la cena del terzo appuntamento).

Approvate anche tutte le proposte minori (palestra col menu del 29, Josh esce come il 24, romanzo senza appuntamento, salottino e rubinetto di Daniel con Corruption +1 e abito blu notte, biliardo nel retro del The Lantern, cantante di Joanie, biglietto anonimo e fioraia, «One more…» e rientro come il 24, telefono 23:30–00:00 con un messaggio della persona dell'appuntamento).
