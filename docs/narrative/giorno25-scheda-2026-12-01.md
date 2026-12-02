# Giorno 25 · giovedì · scheda (bozza 01/12/2026)

**Stato: approvata da Jody il 01/12 (anche le [PROPOSTE]); codice scritto il 01/12.** Le righe **[APPROVATO]** vengono dal [registro delle decisioni](../decisioni.md) (giorno 25 e inchiesta, 28/11/2026). Le righe **[PROPOSTA]** sono mie: servono un sì esplicito di Jody prima di entrare nel gioco (Regola 0, regole di lavoro punto 1 e 3).

Titolo proposto: **«Pair Work»**.

## Fatti in ingresso (Continuity Engine)

- **Data e orari:** giovedì 25. Lavoro 9–17. Josh è a casa la sera. Il mercoledì 24 è appena passato.
- **Possibili esiti del 24:** uscita con Simon, Daniel, Joanie, Darius, Howard o Jacob (`ep2_d24_appuntamento`), oppure romanzo (`ep2_d24_romanzo`). Rientro tardi (`ep2_d24_tardi`), Mark che parla (`ep2_d24_mark_parla`), Howard che lo dice o tace (`ep2_d24_howard_dice` / `_tace`), scusa data a Josh (`ep2_d24_scusa_joanie` / `_passeggiata`). Le conseguenze di Howard si giocano il **26**, non il 25.
- **Simon:** `simon_palestra_frequente` se il 24 Sara ha detto «Deal». Il 17 Sara ha **sempre** scoperto Simon e Joanie (in entrambi i rami); `ep2_d17_ha_guardato_joanie_simon` solo se è rimasta a guardare.
- **Sessioni di palestra finora:** obbligatorie il 2, 15, 17 e 23 (4); facoltative l'8 (`ep1_palestra_da_sola`), il 13 (`ep1_d13_palestra`) e il 20 (`ep2_d20_palestra`). Massimo 7: il 25 può essere l'ottava solo per chi ha fatto tutte le facoltative.
- **Hugo:** variabile `interest_hugo` (giorno 16, +1 / +2 «Yes, Hugo.»). Sara lo conosce dai pranzi di famiglia. **Professione, ufficio e aspetto non sono ancora definiti** nella scheda `padre-josh.md`.
- **Inchiesta:** casella 3 (vecchio caso) aperta solo con `inchiesta_altra_vittima` (mendicante ascoltato il 24). Azioni secondarie ancora nel motore: commissariato, supermercato (con lo scontrino), cronista.

## Scaletta

### 1. Mattina · casa (breve)
- **[PROPOSTA]** Colazione di pochi secondi, senza scelte. Una riga diversa a seconda del 24: se Sara è rientrata tardi, Josh è un po' silenzioso ma le porge il caffè; se è stata a casa a scrivere, le chiede di rileggerle la prima pagina stasera. Serve solo a raccordare il giorno.

### 2. Redazione · mattina
- **[APPROVATO]** `call barbara_convocazione` (20%, una sola estrazione).
- **[APPROVATO]** Inchiesta accettata → `inchiesta_sessione`. Nuova azione risolutiva **casella 3, archivio del vecchio caso** (solo con `inchiesta_altra_vittima`): l'altra donna era una prostituta, trovata nello stesso luogo, caso irrisolto; Sara e il giocatore possono pensare a un serial killer (falsa pista).
  - **[PROPOSTA]** Il ritaglio non dà il nome della donna (solo età ed «era nota alla polizia»), così identità e data restano aperte come chiede il registro. Indico solo «alcuni anni fa», senza anno.
  - **[APPROVATO, regola del 28/11]** Il menu ha sempre **tre azioni**: **una risolutiva** (avanza di una casella), **una parziale** (informazione insufficiente) e **una infruttuosa**. Le ultime due non fanno avanzare.
  - **[PROPOSTA]** Dal 25 il motore pesca la parziale e l'infruttuosa da due liste separate, così non escono mai due parziali insieme (oggi può succedere, se il 23 Sara ha scelto il supermercato). Il 24 resta com'è.
    - *Parziali, in ordine:* commissariato → cronista al telefono → **Roberta** (nuova: lavora al giornale da più tempo, ricorda vagamente «un'altra ragazza, anni fa», ma non dove né quando).
    - *Infruttuose, in ordine:* supermercato (solo con lo scontrino) → **lampione vuoto** (nuova, solo dopo il mendicante: lui non c'è, resta la ciotola di Duchess) → **foto d'archivio** (nuova, sempre disponibile: il fotografo del giornale non ha scatti di quella zona).
  - **[PROPOSTA] Il menu del 25 a seconda della casella:**

    | Casella raggiunta | Risolutiva | Parziale | Infruttuosa |
    |---|---|---|---|
    | Mendicante ascoltato il 24 | Archivio, vecchio caso | prima non fatta della lista | prima non fatta della lista |
    | Indirizzo noto, mendicante no | Lampione e mendicante | prima non fatta | prima non fatta |
    | Indirizzo non ancora trovato | Archivio, indirizzo | prima non fatta | prima non fatta |
- **[APPROVATO]** Senza inchiesta: lavoro ordinario + `redazione_evento_ordinario`.

### 3. Pausa pranzo · Daniel con un'altra donna
- **[APPROVATO 01/12]** Resta nel 25, in forma breve (dal [calendario 22–35](calendario-giorni22-35-2026-11-25.md)).
- **[PROPOSTA]** Dalla vetrina del caffè Sara vede Daniel che tiene la portiera dell'auto a una donna elegante; lui non la vede. Nessuna scelta, nessun numero, una riga di pensiero di Sara diversa con Interest Daniel alto o basso (curiosità, non gelosia imposta). Identità della donna non rivelata.

### 4. Dopo il lavoro · l'ufficio di Hugo
- **[APPROVATO]** Hugo chiede a Sara di aiutarlo a preparare un discorso professionale, riconoscendo il suo talento; la riceve nel suo ufficio. Fa emergere la sua autorevolezza fuori dalla famiglia.
- **[APPROVATO 01/12]** Hugo è **direttore di filiale di una banca**. Il discorso è per il **pensionamento di un collega**, da leggere davanti a clienti importanti.
- **[PROPOSTA] Come arriva l'invito:** Hugo telefona in redazione a metà pomeriggio («Samantha says you write for a living. I need twenty minutes of that. The bank, half past five. Ask for my office.»). Lo sa da Samantha e dal libro con l'editore.
- **[PROPOSTA] Scena:** Hugo le legge la bozza per il collega che va in pensione: rigida, piena di cifre e anni di servizio, senza una parola sull'uomo. Sara la ascolta.
  - Scelta 1 — **«Tell him it's stiff.»** → Confidence +1 · **«Polish it without changing it.»** → nessun effetto. Nel primo ramo Hugo la fissa, poi dice «Fix it, then.»
  - Scelta 2 (ordine perentorio, regola **A6**) — Hugo: «Sit at my desk. Write it. I'll tell you when it's right.» **«Sit and write.»** → Sara esegue e dice **«Yes, Hugo.»**, `interest_hugo` +2 · **«I'll send it to you tonight.»** → nessun effetto, Hugo accetta seccamente.
  - Chiusura: Hugo rilegge la versione di Sara ad alta voce; le dice solo «That'll do.», `interest_hugo` +1 in entrambi i rami. Nessuna Corruption, nessun contatto fisico (Hugo resta sottotraccia).
- **[PROPOSTA]** Niente faccende di Howard oggi: il dopo-lavoro è occupato da Hugo.

### 5. Sera · palestra
- **[PROPOSTA] Andarci è una scelta** uscendo dall'ufficio di Hugo: «Go to the gym.» / «Go home.». Con `simon_palestra_frequente` arriva prima un messaggio di Simon («Thursday. You promised three.»).
- **[APPROVATO] Contatore** `palestra_sessioni`: variabile autonoma, separata da Corruption e Interest. All'inizio del 25 si ricalcola dai flag sopra (2, 8, 13, 15, 17, 20, 23); il 25 aggiunge +1 se Sara si allena.
- **[PROPOSTA] Apertura (calendario, nuovo 4):** Sara vede Simon aiutare con pazienza una persona in difficoltà (un signore anziano alla prima volta sul tapis roulant). Nessuna scelta né numero.
- **[APPROVATO] Progressi:** esercizio impegnativo e complimenti di Simon, indipendenti dall'Interest. **[APPROVATO 01/12]** Soglia: **8 sessioni** (come l'allenamento in coppia).
  - **[PROPOSTA]** L'esercizio: le prime trazioni complete alla sbarra, senza aiuto.
- **[APPROVATO] Primo allenamento in coppia:** sessioni ≥ 8 **e** Interest Simon ≥ 25. Montaggio di CG, video e musica disco/techno, **una sola volta**, al primo allenamento in coppia effettivamente svolto (flag `simon_coppia_fatto`).
  - **[PROPOSTA]** Simon lo propone («Want to train with me? Not for me. With me.») e Sara può accettare o rimandare; se rimanda, l'offerta resta per le sessioni successive. Accettare: Simon +2.
  - **[PROPOSTA]** Montaggio di 5 CG + 2 brevi video (riscaldamento allo specchio, squat sincronizzati, lui che le passa il bilanciere, sprint finale al vogatore fianco a fianco, risata a terra sui tappetini), senza dialoghi; musica nuova `simon_coppia` (traccia da scegliere, licenza da registrare in `licenze-audio.md`).
  - **[APPROVATO]** Variante con le visioni di Sara (tre incontri Simon–Joanie e Corruption > 70): **non raggiungibile il 25** (il terzo incontro non esiste ancora). Non la scrivo ora.
- **[APPROVATO] Simon e Joanie dopo la chiusura:** secondo incontro intimo, distinto da quello del 17. Flag separato. Nessun confronto in serata e nessun nuovo effetto numerico.
  - **[PROPOSTA]** Sara torna indietro per la borraccia dimenticata; la luce dell'ufficio dietro la reception è accesa e li vede attraverso le veneziane. Scelta: restare un momento / andarsene piano. Nessun numero; flag `ep2_d25_visto_joanie_simon` in entrambi i rami (+ `ep2_d25_ha_guardato_joanie_simon` se resta). Un video breve solo nel ramo «resta».
  - **[APPROVATO 01/12]** «Assistito» significa **rimasta a guardare**: l'argomento al telefono del 26 si apre solo con `ep2_d17_ha_guardato_joanie_simon` **e** `ep2_d25_ha_guardato_joanie_simon`.
- Se Sara non va in palestra: nessuna di queste scene; si recuperano nelle sessioni successive (progressi e coppia), non l'incontro con Joanie, che è legato alla sera del 25.

### 6. Casa · cena con Josh
- **[PROPOSTA]** Josh sorpreso che suo padre abbia chiesto aiuto a Sara («He's never asked me to read anything. Not even a birthday card.»). Una scelta: «Tell him it went well.» → Josh +1 · «Tell him what Hugo's like at work.» → nessun effetto, una riga di Josh che conosce bene quel tono. Se Sara ha visto Simon e Joanie, una riga di pensiero: Mark al tavolo del D&D la sera prima.

### 7. Notte · telefono
- **[PROPOSTA]** Finestra libera 22:30–23:00 con `telefono_minuti_sessione` (come il 22).

## Note tecniche
- File `game/episodio2/ep2_giorno25.rpy`, `call ep2_d25` in `ep2_flusso.rpy`, preset in `debug.rpy`, test `giorno25`, scheda inquadrature `docs/prompt-immagini/inquadrature-giorno-25.md`, ledger e controlli del Continuity Engine prima del commit.
- La vecchia «scena 🔒 Simon 15 del giorno 25» citata in `mese-1.md` (sezione 7) la considero superata dal primo allenamento in coppia del 28/11, salvo indicazione contraria.
