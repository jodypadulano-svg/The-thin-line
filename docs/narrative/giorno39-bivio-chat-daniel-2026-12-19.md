# Giorno 39 · bivio della chat con Daniel (13:00) · bozza v2 del 19/12/2026

**Stato: struttura e dialoghi v2 approvati da Jody il 19/12; codice scritto in `game/episodio3/ep3_giorno39.rpy` (`ep3_d39_chat_daniel`, `ep3_d39_chiamata_daniel`) e nel test `giorno39` (rami `chat_ring`, `chat_bassa`, `chat_alta`); test Ren'Py eseguiti su Jodypad il 19/12 al commit `003672c`: `lint` pulito e `giorno39` PASSED (12 passati, 0 falliti: gli 8 rami precedenti più `chat_ring`, `chat_bassa`, `chat_alta`, `chat_alta_tace`). Non verificati: il tremore dello schermo e il gemito, la resa delle CG nel gioco e i due video del ballo (i test non li riproducono); `tools/test.sh --completo` non eseguito.** Solo con `ep3_d38_daniel_tocco` (tappa 6b). Nessuna deroga al vademecum: D3 (Daniel in controllo), A4 (nessuna nuova descrizione del seno: nella telefonata non si descrive), regole di lavoro §7 (Sara consenziente, sorride, si gode la cosa; il fatto si nomina). Il registro (`decisioni.md`, «le svolte devono essere scelte e costruite gradualmente») è rispettato perché ogni passo è una scelta del giocatore; per questo Sara qui è **presa e non lo nasconde, ma non dice «ti amo»**: se Jody vuole spingere anche quello, va deciso a parte.

## Decisioni (Jody, 19/12)
1. **Bivio libero** alle 13:00: «Send it.» / «Delete it.». Se cancella, resta la scena di oggi, parola per parola.
2. **Se la manda:** `ep3_d39_frase_daniel_mandata`, **Corruption +1** e **Interest Daniel +1**. Daniel **richiama subito**.
3. **Seconda scelta:** rispondere (in bagno) o lasciar suonare. Rispondere: **Corruption +1 in più** (+2 in totale). Lasciar suonare: messaggio asciutto di Daniel, restano +1/+1.
4. **Nessuna eco più tardi.**
5. **Nuovo (Jody, 19/12):** la telefonata ha **più bivi**; i percorsi vanno **sempre più verso una Sara succube, eccitata e che non nasconde più il proprio interesse per Daniel**; **più esplicita**, **più lunga**.
6. **Immagine:** `d39_d3_chat` al momento del bivio; nessuna CG nuova per il bagno, salvo diversa decisione.

## Come funzionano i bivi nella telefonata
Quattro menu (A, B, C, D). **Nessuna opzione la fa uscire dalla chiamata**: cambia **quanto si lascia andare, e quanto lo dice ad alta voce**. Ogni menu ha un'opzione «trattenuta» (0), una «cedevole» (1) e una «totale» (2). La somma dà il **grado** (da 0 a 8), che decide il commento finale di Sara e viene salvato nel flag `ep3_d39_daniel_chiamata_grado`. **Nessun valore in più** oltre al +1 Corruption di chi risponde (se Jody vuole che il grado alto pesi, lo dice).

## Testo (bozza v2)

### Fino al bivio (come oggi)
- n "At lunch she opens the chat with Daniel. His last message is still at the bottom, from the corner of her street."
- n "{i}Eleanor wants your number. I said she'd have to ask you. DR{/i}"
- n "She types {i}I can still feel your hands.{/i}"
- n "Her thumb hovers over the arrow."
- **menu:** «Send it.» / «Delete it.»

### «Delete it.» (invariato)
- n "She reads it. She deletes it one letter at a time, slowly, like taking off a ring."
- sp "Not because it isn't true. Because he'd like reading it too much, and I'd like him liking it, and then where would I be."
- n "He doesn't write either. She checks twice more before two o'clock, and is annoyed with herself both times."
- sp "{i}Next time, Sara, I don't want you looking at the clock.{/i} I keep hearing it. He's already decided what next time is. I keep not saying no."

### «Send it.»
- n "She sends it before she can improve it."
- n "Two ticks. Before she has put the phone down on the desk, it's ringing. {i}Daniel.{/i}"
- sp "He's ringing. At lunch. In a newsroom with glass walls."
- **menu:** «Take it to the ladies'.» / «Let it ring.»

#### «Let it ring.»
- n "It rings six times. She watches the name on the screen go dark."
- n "A second later: {i}As you like. I heard it ring out. It sounded like someone sitting on her hands. DR{/i}"
- sp "Sitting on my hands. He isn't wrong. He's never wrong. That's the worst of it."
- n "She puts the phone face down on the desk and picks up a letter about the bins. She reads the first line four times."

#### «Take it to the ladies'.» (Corruption +1 in più)
- n "She's inside with the tap running and the door locked before the fourth ring. She answers on the fifth, so as not to seem eager."
- s "Hello."
- d "Say it again."

**Menu A · «Say it again»**
- (0) «Daniel, I'm at work.» → d "I know where you are. Say it." / s "...I can still feel your hands." *(grado +0)*
- (1) «I can still feel your hands.» → d "Good. Again." / s "I can still feel your hands. All day. It's been all day." *(+1)*
- (2) «I've thought about nothing else since last night.» → d "Nothing?" / s "Nothing. I put the wrong sugar in Barbara's tea. I don't care." *(+2)*

- d "Where?"

**Menu B · «Where?»**
- (0) «You know where.» → d "I'd like to hear you say it." / s "...Where you held me. Against the mirror." *(+0)*
- (1) «Everywhere you touched me.» → d "Everywhere." / s "Everywhere. I keep stopping in corridors." *(+1)*
- (2) «Everywhere. And I want it back.» → d "Do you." / s "God, yes. I'm not even pretending, am I." *(+2)*

- n "The mirror over the basin answers for her: pink to the collar, and smiling like a fool. She stops trying to arrange her face."
- d "Is the door locked?"
- s "Yes."
- d "Lean against it."
- n "She leans. The tiles are cold through the thin mustard top. It doesn't help."
- d "I've been thinking about it since the corner of your street. About how you went quiet, and then you didn't."
- s "You said you didn't want me looking at the clock."
- d "And have you?"
- s "...Twice."
- d "Only twice? Then I wasn't clear enough."
- n "His voice is low, unhurried, entirely sure of itself. It does something to the back of her knees that has nothing to do with the cold."
- d "Now. Your free hand."

**Menu C · «Your free hand»**
- (0) «Daniel, someone could walk in.» → d "Then you'd better be quiet." / n "It isn't a refusal, and they both know it. Her hand is already moving." *(+0)*
- (1) «Tell me where.» → d "Lower. Slower than you want to. Slower." / n "She does as she's told, and it's the doing as she's told that undoes her." *(+1)*
- (2) «It's already there.» → d "Is it." / s "Since you rang. I didn't even think about it." / d "Then you don't need me to tell you anything." / s "I do. I need you to." *(+2)*

- n "She's breathing through her nose, the way you do when someone might hear. The phone is wedged between her shoulder and her ear; her other hand is flat on the cold sink. The tap goes on running, as if it were somebody's idea."
- d "Listen to me. You're not going to hurry. You're going to take exactly as long as I tell you. And you're going to look at yourself while you do it."
- n "She looks. Her mouth is open. Her eyes are bright and a little frightened and not frightened at all."
- sp "I'm in the ladies' of a newspaper and I'm doing as he says. I'd laugh, if I had the breath."
- d "Tell me how it feels."
- s "...Like I'm going to come apart."
- d "Not yet."
- n "A long, slow minute. His voice never changes, which is the worst of it, and the best. She bites the inside of her wrist and a small sound gets out anyway."
- d "There. That's what I wanted. That sound."
- d "Now. When you're ready. Not before I say."

**Menu D · «When you're ready»**
- (0) «Daniel.» *(+0)* → just his name, shaky.
- (1) «Please.» *(+1)* → d "Please what?" / s "Please let me." / d "Go on."
- (2) «I'm yours. Whatever you want.» *(+2)* → d "I know." / n "He says it so gently that it tips her over."

- n "She comes with her teeth in her wrist and her forehead against the cold tiles, shaking from the knees up, and for those few seconds there's nothing in the world but his voice and the tap."
- n "When it's over she's laughing, silently, a hand over her mouth, tears at the corners of her eyes."
- d "Good girl."
- n "He doesn't say anything else for a moment. She can hear him smiling."
- d "Go and eat something, Sara. And wash your face. You look like a woman who's had a very good lunch."
- n "He hangs up first."

**Finale secondo il grado** (flag `ep3_d39_daniel_chiamata_grado`, valori 0-8)
- **Grado 0-2 (trattenuta):**
  - sp "I should have said no. I didn't want to. I keep waiting to feel sorry, and it's very quiet in there."
- **Grado 3-5 (cedevole):**
  - sp "I did everything he said. Every single thing. And when he said it, I wanted to. That's the part I can't file."
- **Grado 6-8 (totale):**
  - sp "I told him I was his, in the ladies', with the tap running. And I'm standing here looking at my own face in the mirror, and I'm not even sorry. I'm not hiding it from him any more. I'm not hiding it from me."
- (tutti) n "She washes her face. She looks at the clock. It's ten past one. She'll look at it again at two, and again at three, and she won't be annoyed with herself once."
- *(flag `ep3_d39_daniel_chiamata_risposta`, `ep3_d39_daniel_chiamata_grado`; Corruption +1)*

## Aggiunta del 19/12 · ramo «Josh» (solo grado 8)
**DEROGA A D3, REGOLA 0: approvata da Jody il 19/12, valida solo in questa scena** (D3: Daniel «non prova soggezione» e «si sente sempre in completo controllo»; qui, per la prima volta, perde un momento il filo perché si eccita troppo; nel resto della scena e del gioco D3 resta valida: lui si riprende subito, «Don't get used to it.»). Altre decisioni di Jody: compare **solo con grado 8**; le battute di Sara su Josh sono **solo sul carattere** (F2: sa solo dire sì, chiede il permesso, ubbidirebbe a Daniel), mai sul corpo; effetti **Corruption +1 e flag** `ep3_d39_daniel_josh_parlato`, nessun punto a Interest Daniel.

Dopo il finale della telefonata, con grado 8, compare un bivio: «Does it make you hard when I talk badly about [nome_compagno]?» / «Let it end there.». Se Sara chiede: Daniel conferma («Yes. It does. It makes me hard.»), lei lo dice apposta («He apologises before he kisses me», «He'd hold my coat while you took me home»), Daniel perde il filo («Wait. Give me a... moment.»), Sara è soddisfatta e sorride («Enormously.»), lui si riprende. Totale per chi ci arriva: Corruption +3 (mandare +1, rispondere +1, ramo +1).

## Aggiunta del 19/12 · il selfie in cambio (dopo la telefonata)
**Richiesta di Jody (19/12):** dopo la conversazione, se Sara è venuta (tutti i rami della telefonata in bagno), Daniel in cambio le chiede un selfie. Sara gli manda uno in cui si vede molto bene il seno (non nudo) e lei fa una faccia «porca». **Decisioni del Q&A:** lo scatta **dalla scrivania**; **Corruption +1, Interest Daniel +1** e **segreto** verso [nome_compagno] (Suspicion +2, flag `ep3_d39_daniel_selfie`, segreto `ep3_d39_selfie_daniel`). Nessuna scelta: Sara lo manda sempre. Testo nel codice (`ep3_d39_selfie_daniel`): Daniel chiede «A photograph. From your desk. Your face exactly as it is now. Don't fix it.»; Sara tira giù il top senape, si fotografa con le labbra socchiuse e gli occhi mezzi chiusi, manda; risposta dopo quaranta secondi: «I'll be keeping that. Don't wash it off. DR».

## Aggiunta del 19/12 · CG che mostrano chiaramente cosa fa
**Richiesta di Jody (19/12):** nelle CG si deve vedere in modo inequivocabile che Sara si sta masturbando, nel ramo in cui accade. Aggiunte: CG 30 (specchio, mentre si tocca, mano dentro i pantaloni sbottonati) e CG 31 (il selfie). Limite: **nudo parziale ammesso da Jody**; io scrivo i prompt con pantaloni sbottonati o abbassati sui fianchi e la mano dentro, il top addosso o tirato giù, ma **senza descrivere i genitali** (e i generatori di immagini potrebbero rifiutare comunque).

## Aggiunta del 19/12 · La chat nel cellulare
**Richiesta di Jody (19/12):** nel telefono vanno tutte le cose della chat con Daniel prima e dopo la telefonata, compreso il selfie. Registrate in `chat_log["daniel"]` con `ep3_d38_chat` (ora accetta un terzo elemento, l'immagine), giorno 39: «I can still feel your hands.» di Sara (13:00, se la manda); con «Let it ring.» il messaggio di Daniel «As you like. I heard it ring out…» (13:02); dopo la telefonata il selfie di Sara con l'immagine `d39_d10_selfie` (13:12) e la risposta «I'll be keeping that. Don't wash it off. DR» (13:13). Nessuna riga per la chiamata (il telefono non ha un tipo di riga per le chiamate). Con «Delete it.» la chat non cambia. Test: asserzioni su `chat_log["daniel"]` in `game/test/test_giorno39.rpy`.

## Effetti riassunti
| Percorso | Corruption | Interest Daniel | Flag |
|---|---|---|---|
| Delete it | 0 | 0 | nessuno |
| Send it + Let it ring | +1 | +1 | `ep3_d39_frase_daniel_mandata` |
| Send it + Take it to the ladies' (grado 8, ramo Josh, con selfie) | +4 | +2 | + `ep3_d39_daniel_josh_parlato`, `ep3_d39_daniel_selfie`; Suspicion +2 |
| Send it + Take it to the ladies' (con selfie) | +3 | +2 | + `ep3_d39_daniel_selfie`; Suspicion +2 |
| (vecchia riga, senza selfie) | +2 | +1 | `ep3_d39_frase_daniel_mandata`, `ep3_d39_daniel_chiamata_risposta`, `ep3_d39_daniel_chiamata_grado` (0-8) |

## Da fare dopo l'approvazione
Codice in `game/episodio3/ep3_giorno39.rpy` (`ep3_d39_chat_daniel`); test nuovo in `game/test/test_giorno39.rpy` con i tre percorsi più due gradi della telefonata; ledger e `decisioni.md`; controlli Continuity Engine; `tools/test.sh giorno39` su Jodypad. Se la chat di Daniel nella sera del 39 deve riconoscere il messaggio o il grado: decisione nuova (oggi nessuna eco).
