# Giorno 30 · martedì · scheda (bozza 08/12/2026)

**Stato: Q&A completato con Jody l'08/12 (risposte in fondo); tutte le righe sono approvate. Codice scritto l'08/12 in `game/episodio3/ep3_giorno30.rpy` (dialoghi in bozza da rileggere); 24/24 CG fatte l'08/12, più le 3 di «The vow» il 09/12 (27/27).** Le righe **[APPROVATO]** vengono dal [calendario 22–35](calendario-giorni22-35-2026-11-25.md) (sezioni del 03/12), dalla [scala di Howard](howard-scala-visite.md) e dal [registro](../decisioni.md). Le righe **[APPROVATO 08/12]** sono mie e aspettano il Q&A. Dove una riga e il registro differiscono, vale il registro.

**Regola 0:** nessuna riga di questa scheda deroga al vademecum. Punti da tenere d'occhio: **F2** (Josh davanti a Howard può protestare: F2 riguarda solo Daniel), **B2** (se Sara fuma, Barbara lo nota; nessuna nuova scena), **A2** (la compassione di Sara è la leva di Howard, coerente con l'empatia canonica), regole di lavoro §7 (nessuna parte intima in questa giornata). Nessun ordine perentorio di Hugo (A6 non si applica: Hugo non compare).

Titolo **[APPROVATO 08/12]**: **«Common Ground»** (gli spazi comuni del pianerottolo; il terreno che Sara sceglie di condividere, con Josh o con Howard).

## Fatti in ingresso (Continuity Engine)

- **Data:** martedì 30, secondo giorno dell'Episodio 3. Giorno feriale, lavoro 9–17. Mercoledì 31 è la seconda serata D&D di Josh.
- **Dal 29 (`ep3_giorno29.rpy`):** `ep3_articolo_taglio` («convenzionale» / «personale», solo senza inchiesta attiva), `sara_pseudonimo`, eventuale pista `inchiesta_helga` (flag `inchiesta_hotel_gaston`) o `inchiesta_taxi`, eventuale palestra e faccenda di Howard, romanzo la sera. Il 29 **non ha telefono**.
- **Scatoloni:** il 28 due scatoloni chiusi accanto alla porta verde di Howard, nel posto del passeggino del terzo piano; Josh: «Again?» (`ep2_giorno28.rpy`). Il teaser li mostra a tutti. Il «lì da giorni» del 30 è quindi già preparato.
- **Howard:** `howard_visite` arriva al massimo a 5 entro il 26 (9, 11, 12, 18, 26). Prossimo gradino = `howard_visite + 1`: 2 tazze, 3 lampadina, 4 ragù, 5 tende, **6 album (nuovo, approvato 03/12)**. Dal 7 in poi nulla di approvato. Nota: oggi `ep2_d26_rientro` ripete le tende per `howard_visite ≥ 5`; il 30 deve chiamare l'album al suo posto.
- **Crocerossina:** `complesso_crocerossina` (giorno 9) o `howard_crocerossina_riattivata` (aiuto normale). Regola: una sola occasione di attivazione per episodio; quella dell'Episodio 3 è il 30.
- **Barbara:** `sara_stagista` dal 17 (firma) o mai. La convocazione ordinaria (20%, una al giorno) vale per chi è stagista. Il teaser promette il contratto a chi non lo è.
- **Inchiesta:** `inchiesta_risolutiva()` oggi si ferma a Helga; serve la casella successiva (albergo). L'archivio dell'altro quotidiano è una nuova infruttuosa.
- **Telefono:** `ex_t5` «Guess who I ran into» scade dopo il 30: il 30 è l'ultima sera utile. `ep2_d31_appuntamento` può essere già fissato dal 26 (Daniel, Simon o Jacob).
- **Articolo:** consegna il 31, con il commento di Barbara al taglio del 29 (registro, 07/12).

## Scaletta

### 1. Mattina · redazione
- **[APPROVATO] Con l'inchiesta attiva:** `inchiesta_sessione` con le tre piste. Nuova risolutiva **«Show the old photo at the Hotel Gaston.»**: la receptionist non la riconosce; un dipendente di lunga data ricorda che la donna incontrava sempre qualcuno che alloggiava lì, senza mai risultare registrata. Ricorda **un particolare distintivo** dell'uomo. Non nomina Magnus né il magnate. Nuova infruttuosa **«Check the other paper's archive.»**: solo il comunicato della polizia su Nadia.
- **[APPROVATO 08/12] Il particolare dell'albergo:** il cliente non scendeva mai al bar; faceva salire in camera una bottiglia sempre uguale (un'annata precisa, ordinata per nome) e lasciava mance in contanti piegate in quattro. Indica ricchezza e abitudini, senza volto né nome. Flag `inchiesta_albergo_dettaglio`.
- **[APPROVATO 08/12] Senza inchiesta:** Sara lavora alla pagina delle librerie dell'usato. Taglio pratico: telefona a due librai e annota cosa mettono in vetrina. Taglio personale: in una libreria vicino alla redazione trova la dedica vera chiesta da Barbara (testo breve da scrivere). Una CG, nessuna scelta, nessun effetto. Prepara la consegna del 31.
- **[APPROVATO]** Per chi è stagista: `barbara_convocazione` prima di pranzo, come il 29.

### 2. Fine turno · ufficio di Barbara (solo chi non è stagista)
- **[APPROVATO]** Barbara chiede a Sara di fermarsi per riordinare alcuni documenti personali e le affida piccole mansioni. Alla fine le offre il contratto da stagista speciale e ne spiega la natura. Accettare o rifiutare. Occasione ordinaria, meno scenografica del 17. Adattare il dialogo alle scelte precedenti, senza presumere il servizio fotografico o il colloquio se non sono avvenuti.
- **[APPROVATO 08/12] Le mansioni:** tre piccole cose in ordine crescente di intimità, senza scelte: archiviare vecchie lettere di collaboratrici (Sara riconosce la firma di Jessica in una), rifare il nodo al foulard di Barbara, versarle un bicchiere d'acqua e restare in piedi mentre beve. Barbara osserva come le fa.
- **[APPROVATO 08/12] Il contratto:** stessa natura del 17 (adesione libera, separata dal lavoro ordinario, missioni a convocazione, divisa bordeaux). Firma semplice, senza canzone a tempo né video. Accettare: `sara_stagista = True`, Corruption +10 e Barbara +10 come il 17, `ep3_d30_contratto_firmato`. Rifiutare: Barbara ripone il foglio nel cassetto, «The drawer doesn't lock», nessun effetto, `ep3_d30_contratto_rifiutato`.
- Chi è già stagista non vede questa scena e chiude con `barbara_fine_turno` come il 29.

### 3. Dopo il lavoro · pianerottolo
- **[APPROVATO]** Josh contesta gli scatoloni di Howard negli spazi comuni. Tre bivi a catena: 1) Howard chiede se Sara crede che darebbe fastidio di proposito; Sara dà ragione a Josh, resta neutrale o difende Howard («They're only boxes.»), e Howard le risponde «At least you understand me, dear». 2) Josh ricorda che sono lì da giorni; Howard non vuole creare problemi fra loro; Sara ridimensiona o difende ancora (la solitudine di Howard, essere comprensivi). 3) Howard, mortificato, porterà dentro gli scatoloni; Sara rientra con Josh o consola Howard: «Josh, go on. I'll catch you up.» (in codice `[nome_compagno]`).
- **[APPROVATO]** Tre difese libere attivano `complesso_crocerossina` se non è attivo. Catena interrotta: nessuna attivazione. Con il complesso già attivo le scelte contrarie a Howard sono grigie (`rifiuto_howard=True`).
- **[APPROVATO] Chiusura visiva del ramo Howard:** Josh immobile sul pianerottolo; Howard sulla soglia tiene Sara per la vita e la accompagna dentro con un piccolo sorriso soddisfatto. **CG obbligatoria:** primo piano della mano di Howard sul fianco di Sara, sopra l'abito, mentre varca la soglia.
- **[APPROVATO 08/12] Perché Josh è con lei:** escono insieme dall'ascensore rientrando tutti e due dal lavoro (Josh ha la macchina, la passa a prendere). Niente palestra il 30: la giornata finisce sul pianerottolo.
- **[APPROVATO 08/12] Lo scatolone:** uno è aperto e mostra soltanto vecchie riviste e una lampada da comodino. Nessun indizio sulla telecamera.
- **[APPROVATO 08/12] Complesso già attivo:** anche «neutrale» al primo bivio è grigia (`rifiuto_howard=True`), come le scelte a favore di Josh.
- **[APPROVATO 08/12] Percorso di Howard chiuso:** la lite si gioca lo stesso; il terzo bivio offre solo il rientro con Josh, nessuna attivazione del complesso.
- **[APPROVATO 08/12] Effetti:** difendere Howard Howard +1 per bivio; dare ragione a Josh Josh +1; neutrale nessuno. Entrare da Howard Josh −2.

### 4. Dentro casa di Howard (solo il ramo Howard)
- **[APPROVATO]** Complesso appena attivato: richiamare il primo step del percorso. Complesso già attivo: richiamare il prossimo step effettivo (es. l'album), senza fissarlo alla data e senza ripetere o saltare tappe.
- **[APPROVATO] Step 6 · album:** Howard mostra le foto di quando era giovane e parla della solitudine. Sul divano le prende la mano: da quando c'è lei la casa sembra meno vuota. Sara risponde con affetto senza incoraggiarlo, oppure gli stringe la mano: «You know you can count on me, right?». Nessuna soglia o ricompensa approvata.
- **[APPROVATO 08/12] Lettura del «primo step» (Jody):** se il complesso si è **appena attivato** sul pianerottolo, dentro casa parte la **prima faccenda in divisa** del modulo delle faccende (cambio in bagno, tenuta secondo le regole del modulo; nell'Episodio 3 vale la regola delle tenute del modulo). Se il complesso era **già attivo**, si gioca il prossimo gradino della scala (`howard_visite + 1`): visite 1–4 → tazze, lampadina, ragù o tende, già scritti; visite 5 → album. Visite ≥ 6 non possibili entro il 30.
- **[APPROVATO 08/12] Senza complesso** (Sara entra dopo tre difese che lo attivano, quindi questo caso coincide col primo): nessun altro ramo d'ingresso.
- **[APPROVATO 08/12]** Album: risposta affettuosa Howard +1; stringergli la mano Howard +2, Corruption +1, flag `ep3_d30_album_mano`. Durata ~20 minuti, poi Sara rientra.

### 5. Sera · casa
- **[APPROVATO]** Cena con Josh: tranquilla se Sara lo ha difeso, più tesa e silenziosa se è entrata da Howard. Niente grande litigio.
- **[APPROVATO 08/12] Le tre versioni:** difeso → Josh ride della lampada nello scatolone e ringrazia, Josh +1. Neutrale/ridimensionato → conversazione normale sulla serata D&D di domani. Entrata da Howard → Josh ha già mangiato metà della cena; una sola frase («Was it nice in there?»), Sara risponde con una scusa. Con la Crocerossina, il pensiero del «sogno strano».
- **[APPROVATO] Telefono dopo cena:** sessione a minuti. Se `ep2_d31_appuntamento` è vuoto, Sara può fissarne uno per mercoledì 31; altrimenti il telefono resta ordinario e non si propongono altri appuntamenti. `ex_t5` disponibile per l'ultima sera.
- **[APPROVATO 08/12] Inviti per il 31:** si riusano finestra e soglie del 23 (Joanie 12, Darius 12, Daniel 24, Howard 14) più Jacob e Simon con le condizioni del 26 (uscita del 24 andata bene) o, se non sono uscite il 24, Jacob con `jacob_1` disponibile e Simon con Interest ≥ 16. Un sì fissa `ep2_d31_appuntamento`.

### 6. «The vow» (solo se Sara non entra da Howard)
- **[APPROVATO 09/12]** Dopo la cena e prima del telefono: [nome_compagno] vuole riscrivere il voto della forgia di Brother Hollin Ashbeard, letto da Daniel in riunione il 22, e chiede aiuto a Sara. Riscriverlo insieme: Josh +1, `ep3_d30_voto_insieme`. Farglielo leggere con la sua voce: Josh +2, `ep3_d30_voto_letto`. Rimandare: nessun effetto. Tre CG `d30_v1`–`v3`. Niente intimità, nessuna biografia nuova di Josh.

## Q&A di Jody (08/12/2026)

1. **Titolo:** «Common Ground» va bene?
   → «Common Ground».
2. **Primo step della Crocerossina:** per «primo step del percorso» intendi il prossimo gradino della scala delle visite (la mia proposta), oppure la prima faccenda in divisa?
   → Prima faccenda in divisa se il complesso si è appena attivato; prossimo gradino della scala se era già attivo.
3. **Neutralità col complesso già attivo:** al primo bivio «neutrale» è disponibile o anche lei grigia? La regola generale ingrigisce solo i rifiuti alle richieste di Howard.
   → Grigia anche lei: non schierarsi è già un no alla richiesta di Howard.
4. **Percorso di Howard chiuso:** se `percorso("howard").chiuso`, la lite si gioca lo stesso, ma senza la scelta di entrare? Proposta: sì, il terzo bivio diventa solo «rientrare».
   → La lite si gioca; il terzo bivio offre solo il rientro con Josh.
5. **Contratto di Barbara:** stessi effetti del 17 (Corruption +10, Barbara +10)? Si può rifiutare senza perdite definitive?
   → Come il 17 (Corruption +10, Barbara +10); il rifiuto non ha effetti né perdite definitive.
6. **Particolare dell'albergo:** bottiglia sempre uguale e mance piegate, bastone col pomo d'argento o autista fuori?
   → Bottiglia sempre uguale e mance piegate in quattro.
7. **Inviti del 31:** vanno bene le soglie del 23 più Jacob e Simon? Daniel serve sempre Interest ≥ giorno corrente (regola d'iniziativa romantica) se è lui a invitare?
   → Soglie del 23 più Jacob (`jacob_1` disponibile) e Simon (Interest ≥ 16).
8. **Palestra:** confermi che il 30 non c'è palestra?
   → Niente palestra il 30.

Approvate anche le proposte minori: mansioni di Barbara, scatolone aperto, effetti della lite e dell'album, tre versioni della cena, mattina sull'articolo.
