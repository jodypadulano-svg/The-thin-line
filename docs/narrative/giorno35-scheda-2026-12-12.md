# Giorno 35 · domenica · «Friends Who Stay» · scheda (12/12/2026)

**Stato: battute approvate da Jody il 12/12; codice scritto il 12/12 (`game/episodio3/ep3_giorno35.rpy`); il 13/12 immagini e video finiti e provati in gioco da Jody, aggiunto il momento del pollice di Hugo (video A-D, scelta in ambra «Suck.», flag `ep3_d35_hugo_disponibile`).** Scaletta e regole dai Q&A del 12/12 ([decisioni.md](../decisioni.md): «Giorno 35 · Q&A sulla serata», «Giorno 35 · Q&A sul pranzo dai genitori di Josh», «Giorno 35 · Q&A sui punti aperti») e dai nodi dell'11/12.

**Regola 0:** nessuna deroga al vademecum. Punti sorvegliati: **A4** (Lily ha un seno molto grande, ma Sara resta la più notevole: Josh lo dice), **A6** (ogni obbedienza a Hugo = esegue + «Yes, Hugo.»), **D2/D3** (Daniel sempre in controllo, anche nel bacio è il più lucido), **F1** (Josh 27 anni, amico d'infanzia), **F2** (Josh ride e incassa ogni sfottò), visione §4 (il bacio come scoperta, non caduta), §8 (Josh e la sua sofferenza senza sentenza). Nessuna parte intima.

**Abiti:**
- pranzo: il maglione morbido e i jeans del sabato (riferimento di `d34_a1_telefono`);
- ricevimento: `abito_gala` (azzurro sobrio o nero audace, regola del side boob e del nipple contour per il nero); Josh in completo scuro con la cravatta del 32;
- Lily: abito bianco aderente.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `hugo`, `samantha`, `da` Daniel, `ed` Magnus, `li` Lily (nuova), `rg` Richard Greene (nuovo), `rs` retroscena.

**Stati di Daniel (fatti, non Interest):**
- **A:** nessuna uscita serale con Daniel (`ep2_d24_appuntamento != "daniel"` e `ep2_d31_appuntamento != "daniel"`);
- **B:** almeno un'uscita serale, nessun bacio;
- **C:** `bacio_daniel` (il bacio del 31).

**Punteggi della giornata**
| Momento | Scelta | Effetto |
|---|---|---|
| Pranzo, Greene | dare ragione a Hugo | Hugo +2 nascosto |
| Pranzo, Greene | dire la sua | Confidence +1 |
| Hugo, 1° ordine | sedersi accanto a lui, «Yes, Hugo.» | Hugo +2 nascosto |
| Hugo, 2° ordine | tenere d'occhio Josh, «Yes, Hugo.» | Hugo +1 nascosto |
| Hugo, 3° ordine | ascoltare Daniel, «Yes, Hugo.» | Hugo +1 nascosto |
| Hugo, ogni rifiuto | Hugo chiude freddo | — |
| Carezza (Hugo ≥ 12), ×3 | restare ferma | Hugo +2 nascosto, Corruption +1 (ogni volta) |
| Carezza | scostarsi | — |
| Momento con Daniel, B nero | flirtare: primo bacio | Daniel +3, Corruption +2 |
| Momento con Daniel, C nero | flirtare: bacio lungo | Daniel +4, Corruption +3 |
| Momento con Daniel, C azzurro | flirtare: bacio | Daniel +3, Corruption +2 |
| Momento con Daniel | non flirtare | — |
| Alleanza | accettare / rifiutare | — |
| Brindisi (solo `ep3_d32_daniel_brindisi`) | automatico | Daniel +3 |
| 1° sfottò | sfotterlo | Daniel +1, Corruption +1 |
| 2° sfottò | sfotterlo | Daniel +2, Corruption +2 |
| 3° sfottò | sfotterlo | Daniel +3, Corruption +3 |
| Ogni sfottò | fermarsi | — (l'alleanza finisce lì) |
| Ballo | Josh | Josh +2 |
| Ballo | Daniel | Daniel +2, Corruption +1 |
| Ballo | Magnus | Magnus +2 |
| Magnus, la spilla | chiedere chi sono quelle donne | Magnus +1, Corruption +1 |
| Magnus, la spilla | cambiare discorso | — |

**Flag nuove:** `ep3_d35_hugo_ordini` (0–3), `ep3_d35_hugo_carezza` (0–3), `ep3_d35_flirt_daniel`, `ep3_d35_bacio_daniel` (+ `bacio_daniel` se è il primo), `ep3_d35_alleanza`, `ep3_d35_sfotto` (0–3), `ep3_d35_brindisi_merito`, `ep3_d35_ballo` (`"josh"`/`"daniel"`/`"magnus"`), `ep3_d35_ballo_daniel`, `ep3_d35_spilla_domanda`. Il pranzo del 36 con Joanie legge `ep3_d35_ballo_daniel` **oppure** `ep3_d35_bacio_daniel`.

---

## 1. Mattina · 10:00 · casa

*(CG A1: la camera; l'abito del gala appeso all'anta dell'armadio, avvolto nella carta velina; Josh in maglietta che allunga una mano verso la velina)*
- n "Sunday. The dress hangs on the wardrobe door in its tissue paper, like something that hasn't decided yet whether to be worn."
- c "Can I look?"
- s "After lunch."
- c "Mum's going to ask what you're wearing tonight. What do I say?"
- s "Say «a dress»."
- c "She'll know I don't know."
- s "Then she'll know you're telling the truth."
- n "He goes off to iron his good shirt. He irons it for twenty minutes. It was fine before he started."

## 2. Pranzo · 12:30 · casa di Hugo e Samantha

*(CG P1: la sala da pranzo dei Barnett, orologio a pendolo; Hugo a capotavola, Samantha alla sua destra, Sara e Josh di fronte; agnello al forno)*
- n "The Barnetts' dining room has a clock that's always four minutes fast. Hugo says it keeps the house honest."
- samantha "Just the four of us today. I've done the lamb the way you like it, Sara. [nome_compagno] says you never get it at home."
- c "I do it! I do it sometimes."
- samantha "He burns it sometimes."
- hugo "And tonight. This party of yours."
- c "Richard Greene's. Magnus invited Sara. And me. Both of us."
- n "Hugo cuts his lamb into very even pieces before he answers."
- hugo "Greene banks with us. Has done for twenty years. I've had lunch with him four times."
- sp "Four times. He's counted. And he hasn't been asked tonight."
- hugo "Now there's a man nobody handed anything to. One room, five people. Built it with his hands."
- hugo "That's the whole secret, and nobody wants to hear it. A man who's born with nothing and stays with nothing hasn't tried hard enough."
- samantha "Hugo. Some people try all their lives and the rain still comes in."
- hugo "Then they should have built a roof."
- samantha "With what, darling? Their hands?"
- n "She says it warmly, the way you'd straighten someone's collar. [nome_compagno] opens his mouth. Then he puts a potato in it."
- sp "He agrees with her. He's always agreed with her. He's never once said so at this table."
- hugo "Sara. You're the journalist. Tell my wife."

**Senza inchiesta (Sara ha letto il fascicolo il 32):**
- sp "Eleven profiles. Eleven times the same staircase."

**Con l'inchiesta:**
- sp "The whole paper's been talking about him all week. Everybody tells it the same way."

- menu, sp "Everyone's looking at me. Even the lamb."
  - **Agree with Hugo.** Hugo +2 nascosto, `ep3_d35_hugo_greene = "ragione"`
    - s "He did start with one room. Everyone who's written about him says so."
    - hugo "There. From the press."
    - n "Hugo lifts his glass an inch towards her. It's a very small thing. It goes through her like something warm."
    - samantha "Well. I'm outvoted. More lamb, anyone?"
    - n "[nome_compagno] looks at his plate as if there were something written on it."
  - **Say what you think.** Confidence +1, `ep3_d35_hugo_greene = "sua"`
    - s "I think he worked very hard. I think a lot of people work very hard, and nobody writes eight pages about them."
    - samantha "Thank you, Sara."
    - hugo "Hm. They teach you that at the newspaper."
    - n "He says it pleasantly. He doesn't look at her again until the pudding."

### Soli con Hugo
- samantha "[nome_compagno], come and help me with the dishes. Your father doesn't wash, he supervises."
- c "Coming."
- n "The kitchen door swings shut behind them. The water starts. The clock goes on being four minutes ahead of everyone."
- *(CG P2: Hugo a capotavola col bicchiere; Sara sola al suo posto, mezza tavola vuota fra loro)*
- hugo "Not there. Come and sit by me."
- menu, sp "It's only a chair."
  - **Do as he says.** Hugo +2 nascosto
    - s "Yes, Hugo."
    - n "She moves. Samantha's chair is still warm."
    - *(CG P3: Sara seduta accanto a Hugo, le ginocchia vicine sotto la tavola)*
  - **Stay where you are.** → chiusura fredda
    - hugo "Suit yourself."
    - n "He picks up the Sunday paper and opens it between them. The conversation is over, and it was never a conversation."

**2° ordine:**
- hugo "Tonight, you'll keep an eye on my son."
- s "On [nome_compagno]?"
- hugo "He gets nervous in good rooms. He talks when he's nervous, and he drinks so he'll stop talking. It's a big evening. I won't have that clot of a boy of mine knock over anything that matters."
- sp "He means the glasses. He doesn't only mean the glasses."
- menu
  - **Do as he says.** Hugo +1 nascosto
    - s "Yes, Hugo."
  - **«He's not a clot.»** → chiusura fredda
    - s "He's not a clot. He'll be fine."
    - hugo "Then you won't need to watch him, will you."
    - n "He reaches for the paper. Sara has never been dismissed so politely in her life."

**3° ordine:**
- hugo "And Daniel Blake will be there."
- s "He's giving the toast."
- hugo "If he talks to you, you listen. Properly. Men like Blake don't talk to be polite. If he takes the trouble, there's something in it."
- menu
  - **Do as he says.** Hugo +1 nascosto
    - s "Yes, Hugo."
  - **«I'll talk to whoever I like.»** → chiusura fredda
    - s "I'll talk to whoever I like, Hugo."
    - hugo "Of course you will."
    - n "He says it the way you'd agree with a child about the weather, and turns back to his wine."

### La carezza (solo con tre «Yes, Hugo.» e `interest_hugo` ≥ 12)
- n "Hugo looks at her for a long moment. Then he lifts his hand, slowly enough that she could move away, and lays it against her cheek."
- *(CG P4: la mano di Hugo sulla guancia di Sara; lei immobile, gli occhi bassi)* *(effetto sonoro: battito del cuore, che cresce a ogni scelta)*
- hugo "Good girl. You understand things. You're the best thing that boy has ever brought into this house."
- n "She can hear her own heart. She's sure he can hear it too."
- menu 1, sp "Move. Or don't."
  - **Stay still.** Hugo +2 nascosto, Corruption +1
    - n "His thumb moves once along her cheekbone, the way you'd test a piece of good cloth."
  - **Pull away.** → uscita dalla carezza
- menu 2, sp "He isn't holding me. I could just turn my head."
  - **Stay still.** Hugo +2 nascosto, Corruption +1
    - n "The thumb comes down, slowly, to the corner of her mouth, and stops there."
  - **Pull away.**
- menu 3, sp "The water's still running in the kitchen. Still running."
  - **Stay still.** Hugo +2 nascosto, Corruption +1
    - *(CG P5: primissimo piano, il pollice di Hugo sul labbro inferiore di Sara)*
    - n "His thumb rests on her lower lip. It doesn't press. It just rests there, as if it had asked a question and was prepared to wait for the answer."
  - **Pull away.**
- **Scostarsi (a qualunque passo):**
  - s "Hugo."
  - n "She turns her face away. His hand stays in the air a moment, then goes back to the tablecloth, as if it had only been reaching for the salt."

### Chiusura
- *(CG P6: Samantha sulla porta della cucina con un vassoio di tazzine; Sara e Hugo seduti vicini, composti)*
- samantha "Who wants coffee? [nome_compagno]'s broken one of the good cups. Don't tell him I told you."
- **Dopo la carezza (almeno una volta ferma):** n "Samantha hasn't seen anything. There wasn't anything to see. Sara's heart doesn't believe a word of it."
- **Altrimenti:** n "Sara takes a cup she doesn't want, so that her hands have something to do."

## 3. Casa · 16:30 · l'abito

*(CG C1: la camera; Sara nell'abito del gala davanti allo specchio, Josh sulla porta con la cravatta slacciata — due varianti, azzurro e nero)*

**Azzurro:**
- c "Oh."
- s "Oh good, or oh bad?"
- c "Oh, I'm going to have to be very nice to everybody all night, so they don't think you came with the wrong man."
- sp "He looks at me the way he did at the school disco, when I had a dress on for the first time and he didn't know where to put his hands."

**Nero:**
- c "Oh."
- n "He sits down on the edge of the bed. He doesn't seem to know he's done it."
- c "Is that... Are you allowed to wear that? To a thing?"
- s "Joanie says people will have to sit down."
- c "I've sat down."
- sp "He looks at the slits, and then higher, and then at the carpet, as if the carpet had said something rude."

**Per tutte:**
- n "She does his tie for him. She always does his tie for him."
- *(con il 2° ordine di Hugo eseguito)* sp "Keep an eye on him. Yes, Hugo. I've got my eye on him. He's let me do his tie twice."
- *(dopo la carezza)* n "In the mirror she touches her lower lip with her thumb, and takes it away again quickly, as if it were hot."

## 4. La villa di Magnus · 17:40 · l'arrivo

*(CG R1: il viale della villa al tramonto, finestre accese, il taxi che riparte; Sara e Josh sulla soglia)*
- n "Magnus's house is at the end of a drive long enough to change your mind on. The party started without them. It sounds like money being polite."
- c "How many people do you think are in there?"
- s "All of them."
- *(CG R2: il salone pieno; Magnus si stacca da un gruppo e viene verso di loro)*
- n "Magnus is in the middle of somebody else's sentence. He leaves it there and comes to them."
- ed "Sara. You came."

**Azzurro:**
- ed "Blue. Very few women know that a winter sky is something you can wear. You've made the whole room look overdressed."

**Nero:**
- ed "Ah. I told you to wear something you couldn't possibly write in. I didn't expect you to take it so personally."
- n "His eyes don't move from her face. It's the most expensive kind of compliment: he lets everyone else do the looking."

- ed "[nome_compagno]. Good of you to bring her."
- c "She brought me, really."
- ed "Then she has excellent manners."

*(CG R3: Daniel li raggiunge col calice; Josh si raddrizza)*
- n "Daniel arrives the way weather arrives: you don't see him cross the room, and then he's there."

**A:**
- da "Barnett. You've done very well for yourself tonight. Don't let it go to your head, I'll need it on Monday."
- c "Ha. Yes. Monday."
- sp "[nome_compagno] laughs before Daniel's even finished. He always does."
- *(azzurro)* da "Sara. Very elegant. You'll make the rest of us look like we're trying."
- *(nero)* n "Daniel's eyes go down and come back up without hurrying. He doesn't pretend they didn't." · da "Barnett, you didn't tell me she'd be coming armed."
- c "I didn't know! I've only just seen it."

**B (ultima uscita: il ristorante del 31, `daniel_appuntamento_2`):**
- da "Barnett. Sara." · da "Sensible shoes tonight?"
- c "Are they new?"
- s "They're very sensible."
- sp "He remembers the cobbles. He wants me to know he remembers."

**B (solo il jazz club):**
- da "Barnett. Sara. No saxophones tonight, I checked. I didn't want you comparing."
- c "Comparing what?"
- s "Nothing. A work thing."
- sp "It isn't a work thing. He knows it isn't."

- *(B, azzurro)* da "Blue. I wouldn't have guessed blue. I'd have been wrong."
- *(B, nero)* n "This time he doesn't look away at all. He lets her watch him look."

**C:**
- da "Barnett. Sara. Magnus has been telling everyone about you. I've had to pretend I'd heard of you."
- n "Magnus takes [nome_compagno] by the elbow to introduce him to a man who owns three newspapers and reads none of them. For four seconds, Sara and Daniel are alone in a room of two hundred people."
- da "I hoped I'd see you tonight."
- n "That's all. By the time [nome_compagno] turns round, Daniel is talking about interest rates."
- *(C, nero)* sp "He hasn't looked below my chin once. That's how I know he's thinking about nothing else."
- *(C, azzurro)* sp "Four seconds. I've been counting them since."

- n "Magnus watches all of this with the face of a man reading a menu in a language he speaks perfectly."

## 5. Richard Greene

*(CG R4: Magnus presenta Sara e Josh a Richard Greene, capelli d'argento, sorriso facile, accanto al camino)*
- ed "Come. Richard is pretending not to be the reason we're all here. Let's ruin it for him."
- n "Richard Greene is shorter than his photograph and laughs more. He shakes [nome_compagno]'s hand first, which nobody ever does."
- ed "Richard, Sara Collins. She writes for Barbara Dupont's paper, and one day she'll write a book I'll be very cross to have read in someone else's catalogue."
- rg "A journalist and a novelist. That's two separate ways of not believing a word I say."
- s "Our paper's doing eight pages on you this week."
- rg "I know. Barbara rang to tell me, which is how I know they'll be kind."
- *(CG R5: Greene alza il calice verso Sara; il piccolo cerchio nero tatuato all'interno del polso sinistro si vede, senza enfasi)*
- rg "I hope you won't only write nice things. It would be terribly boring."
- s "I'd have to find something that isn't nice first."
- rg "Look hard. Everyone's got something. Mine's mostly golf."
- rg "And what do you do, [nome_compagno]?"
- c "I work for Daniel. Daniel Blake. Contracts."
- rg "Then you're the one who actually reads them. God bless you."
- n "[nome_compagno] goes pink to the ears."
- sp "Nobody ever says that to him. He'll be telling his mother for a week."

## 6. Lily e il flashback

*(CG R6: Magnus con Lily accanto, la mano di lui posata in basso sul fianco di lei; Lily sorride, un calice in mano)*
- ed "Lily. A glass for Richard, would you. The one he likes, not the one he asks for."
- li "Of course."
- n "She's young, and very slim, and her dress is doing a great deal of work across the front. Several men have noticed. Lily has noticed them noticing, and doesn't seem to mind at all."
- n "She's back in under a minute with the right glass. Magnus doesn't thank her. She doesn't seem to expect it. If anything, she looks pleased."

*(CG R7: Sara e Josh soli accanto al tavolo delle tartine, lui con una tartina a mezz'aria, entrambi che guardano di sbieco Magnus e Lily)*
- c "She's too pretty for him."
- s "Who is?"
- c "Magnus's girlfriend."
- s "Girlfriend? She's his assistant. He sends her for drinks."
- c "Assistants don't get a hand there."
- s "Some assistants do."
- c "Assistant, eh?"
- s "A very familiar assistant."
- n "Magnus says something. Lily goes and fetches Richard's coat, and then his wife, and then takes the coat back."
- s "Girlfriend, eh?"
- c "A very obedient girlfriend."
- n "[nome_compagno] looks at Lily, then at Sara, then very quickly at his canapé."
- c "For the record. She's very... I mean, she's got a lot of... But you're... Nobody's... I'd just like that noted."
- s "Noted."
- c "I'm saying you win. By miles. I'm saying it badly."
- n "She laughs, the proper laugh, the one that comes out of her nose first. He laughs at her laughing. And for a second the room isn't there."

### Flashback
*(transizione: i colori si scaldano e si sbiadiscono, come una foto vecchia; musica tenera, da scegliere fra le tracce esistenti)*
- *(CG F1: due bambini seduti su un muretto, lui con un cerotto sul ginocchio e il libro di lei sotto il braccio)*
- n "She's known him since he was a boy with a plaster on one knee and her book under his arm. He was just always there. Like the corner shop. Like weather."
- *(CG F2: l'appartamento di Sara di allora, scatoloni mezzi aperti; Josh sulla porta con una pentola, una lampadina e un DVD)*
- n "After Jacob, Sara stopped answering the phone. [nome_compagno] stopped ringing and just came round instead."
- c "I've brought soup, a light bulb and the worst film ever made. You only have to accept one."
- s "Which one's the joke?"
- c "The soup. I made it."
- n "He never asked what had happened. She told him anyway, a little at a time, over about a month. He listened to all of it as if it were the first time, even the bits that were the third."
- c "Read me something. Not the sad one. The one about the woman who steals the lighthouse."
- s "It isn't finished."
- c "Then read me the bit that is."
- sp "He never tried anything. Not once. I remember thinking it was a strange kind of kindness. I remember it was the only kind I trusted."
- *(CG F3: notte di pioggia, Josh fradicio fino alle ginocchia sulla soglia di Sara, il DVD protetto sotto la giacca)*
- n "Then came the night it rained sideways. She sent him two words, {i}bad day{/i}, and nothing else."
- n "Forty minutes later he was at her door, soaked to the knees. He'd crossed the whole city. The buses had stopped."
- c "You said bad day."
- s "I didn't say come."
- c "You didn't have to. I've got the film. Move up."
- *(CG F4: il divano al buio, la luce della TV, la pioggia sul vetro; Sara addormentata sulla spalla di Josh, sotto una coperta sola)*
- n "They watched it under one blanket. He didn't put his arm round her. He just let her lean."
- n "Somewhere in the second half she fell asleep on his shoulder. She woke at three with the credits rolling and his jumper still damp under her cheek. He hadn't moved. He didn't want to wake her."
- sp "Oh. Oh no. It's him. It's been him the whole time."
- n "Nothing happened that night. That was the night."
- *(ritorno al salone, CG R7)*
- n "The party comes back: the noise, the glasses, [nome_compagno] still laughing with a canapé in his hand."
- sp "Funny, what a laugh can bring back with it."

## 7. Il momento con Daniel (solo B e C)

*(CG D1: il giardino della villa di sera, un angolo nascosto dietro una siepe alta, sotto un pergolato; in lontananza la villa illuminata e la terrazza; due varianti, azzurro e nero)*
- n "[nome_compagno] is carried off by Richard Greene, who wants to know what a contract actually says. Sara slips out through the French windows for a minute of air that doesn't smell of perfume."
- n "The garden goes down in steps. At the bottom there's a hedge taller than a man, and behind the hedge a pergola nobody has lit. From there the house is just windows, and the party is just a noise."
- da "Hiding?"
- s "Breathing."
- da "In this house it's the same thing."
- *(con il 3° ordine di Hugo eseguito)* sp "If he talks to you, you listen. Yes, Hugo."

**B, azzurro (nessuna scelta):**
- da "Blue suits you. It's a colour for women who don't need to be looked at."
- s "Is that a compliment?"
- da "It's an observation. The compliment is that I looked anyway."
- n "He's standing close enough that she can smell his cologne over the wet grass. Neither of them steps back. Neither of them steps forward."
- n "Up on the terrace, somebody calls his name."
- da "Duty."
- n "He goes back up the steps without hurrying. She stays behind the hedge a little longer."
- sp "Nothing happened. I'd like to know why my hands are shaking, then."

**B, nero:**
- da "I've been trying not to look at you for half an hour. I've been very bad at it."
- menu, sp "Nobody can see us here. Nobody at all."
  - **Flirt.** → primo bacio
  - **Don't.** *(nessun effetto)* → come B azzurro, da «Up on the terrace, somebody calls his name» in poi, con questa battuta prima:
    - s "Then you should practise. You've got a toast to give."
    - da "Eleven seconds. I could do it in my sleep."

**C, nero:**
- da "I keep thinking about that kiss. In meetings. On the phone. It's very bad for business."
- da "And then you walk in wearing that."
- n "His eyes go where everyone's eyes have gone all evening, and stay there, and don't apologise."
- da "Every man in that room has looked at your breasts tonight. I'm the only one who isn't pretending he hasn't."
- menu, sp "He says it as if it were a fact about the weather. My whole skin heard it."
  - **Flirt.** → bacio lungo
  - **Not here.** *(nessun effetto)*
    - s "Not here, Daniel."
    - da "Not here. All right. I can wait. I'm good at it."

**C, azzurro:**
- da "I keep thinking about that kiss. In meetings. On the phone. It's very bad for business."
- da "And you came in blue. As if you'd decided to be good tonight."
- menu, sp "Have I? Decided?"
  - **Flirt.** → bacio
  - **Not here.** *(nessun effetto; come C nero)*

### Il bacio (flirtando)
- s "You could stop trying." *(B nero)* · s "Then stop thinking about it." *(C)*
- n "The house goes quiet behind the hedge, or she stops hearing it. She can't tell which."
- *(video: B nero → `d35_bacio_daniel_primo`, ~45 s; C nero → `d35_bacio_daniel_lungo`, ~45 s; C azzurro → `d35_bacio_daniel`, ~20 s, meno intenso. Canzone di Daniel non diegetica, `daniel_ricevimento`, testo originale, che cresce senza interrompersi; primi piani su sguardi e respiri, poi l'inquadratura si allarga: la siepe, il pergolato, la villa illuminata lontana)*
- **B nero:** Daniel +3, Corruption +2, `bacio_daniel`, `ep3_d35_bacio_daniel`
- **C nero:** Daniel +4, Corruption +3, `ep3_d35_bacio_daniel`
- **C azzurro:** Daniel +3, Corruption +2, `ep3_d35_bacio_daniel`
- n "She forgets the house. She forgets the two hundred people in it. She forgets her own name for a while, and doesn't miss it."
- *(la canzone si interrompe di colpo)*
- "Voice" "Daniel? Blake! They're ready for you!"
- n "A voice from the terrace, cheerful and far away. Nobody's coming down. Nobody can see past the hedge."
- n "They come apart anyway. Daniel is straightening his cuffs before she's found her breath."
- da "My toast."
- s "Stay."
- da "Four minutes, Sara. Then they'll come looking."
- n "He touches the corner of her mouth with one finger, as if to tidy it, and goes back up the steps at his usual pace."
- *(B nero)* sp "I did that. I'd do it again. I'd have done it again just now, if nobody had called."
- *(C)* sp "Twice now. This time I didn't even pretend to decide."

### L'alleanza (solo dopo il bacio)
- da "Do something for me tonight."
- s "That depends what it is."
- da "Be on my side. Just for tonight. Barnett's going to be very pleased with himself after the toast. Help me take the shine off it."
- s "You want me to make fun of him."
- da "I want you to make fun of him for me. You'll know how. You know him better than anyone."
- menu, sp "It's a game. He's asking me to play it with him."
  - **«Just for tonight.»** `ep3_d35_alleanza`
    - s "Just for tonight."
    - da "That's all I ever ask."
  - **«No. Not him.»**
    - s "No. Not him. Not tonight."
    - da "Fair. I'll manage on my own. I usually do."

## 8. Il brindisi · 19:00

*(CG R8: Daniel in piedi su due gradini del salone, il calice alzato; la folla rivolta verso di lui; Greene che ride; Sara e Josh in seconda fila)*
- n "Somebody taps a glass with a knife, and two hundred people turn the same way."
- da "Thirty years ago, Richard Greene had an idea and an empty pocket."
- n "He lets it sit there. Somebody laughs, uncertain whether they're meant to."
- da "I could tell you what he's built. You're standing in rather a lot of it. Instead, I'll tell you one thing I've seen him do."
- da "He knows the name of every waiter in this room. Every one. And he asks after their mothers."
- da "To Richard. Who remembers."
- n "The applause starts at the back, where the waiters are, and rolls forward."

**Lo sguardo di Daniel:**
- **A:** n "His eyes pass over the room and touch Sara's for exactly as long as they touch everyone else's."
- **B:** n "When his eyes reach Sara they smile, for a moment, before his mouth does."
- **C:** n "His eyes find her at once, as if he'd known where she'd be standing, and stay a beat too long."

**Con `ep3_d32_daniel_brindisi`:** Daniel +3, `ep3_d35_brindisi_merito`
- da "One more thing. That wasn't my idea. My first draft was a plaque. Sara Collins told me so, on the phone, and gave me those eleven seconds. Sara. Thank you."
- n "Two hundred people turn round to look at her. Not at the dress. At her."
- n "[nome_compagno] claps a beat too late, and then very hard."
- c "You helped him? With the toast?"
- s "On the phone. Only a little."
- c "That's brilliant. That's... You never said."
- sp "I didn't write it. He wanted my eleven seconds, and he said so in front of everyone. In front of all of them."

### 1° sfottò (solo con l'alleanza)
- c "Great toast. Great toast. I told him on Friday, keep it short, nobody listens after a minute—"
- da "Did you, Barnett?"
- n "Daniel isn't looking at [nome_compagno]. He's looking at Sara, and waiting."
- menu, sp "Something small. He wants something small."
  - **Tease him.** Daniel +1, Corruption +1, `ep3_d35_sfotto = 1`
    - s "He did. He said it in the lift. To the lift."
    - n "Daniel laughs, a real laugh, short. [nome_compagno] laughs too, a beat later, louder."
    - c "I did say it to the lift. It's a very good listener."
  - **Leave it.** *(nessun effetto; l'alleanza finisce qui)*
    - n "Sara takes a sip of champagne and says nothing. Daniel's eyes rest on her a second longer, then move on."

## 9. Greene al buffet

*(CG R9: il buffet; Greene parla con un giovane cameriere, una mano sul suo braccio; Sara accanto col piattino)*
- rg "Thank you, Tomasz. How's your mother's hip?"
- "Waiter" "Much better, Mr Greene. She's walking to church."
- rg "Tell her she's to walk back as well. Church is the easy half."
- n "The waiter goes off grinning. Greene turns and finds Sara at his elbow with a plate of things too small to eat."
- **Con `ep3_d35_brindisi_merito`:** rg "So it was you. Thirty years, and the nicest thing anyone's ever said about me was about waiters."
- **Altrimenti:** rg "Your Mr Blake had a good line tonight. Somebody must have told him. He's not usually that kind."
- s "Did you really know all their names?"
- rg "I've been a waiter, Miss Collins. You never forget who knew yours."
- s "Can I put that in the paper?"
- rg "You can put anything you like in the paper. Except my golf handicap. That's between me and God."

## 10. Il ballo · 20:30

*(CG R10: il salone sgombrato, un piccolo complesso d'archi e pianoforte; le prime coppie sulla pista)*
- n "They push the tables back. The pianist cracks his knuckles, which seems to be a signal."
- n "Three men are suddenly very close to Sara at once."
- menu, sp "One dance. Who gets it?"
  - **[nome_compagno].** Josh +2, `ep3_d35_ballo = "josh"`
    - *(CG R11a: Sara e Josh che ballano, lui goffo e felice)*
    - c "I've been practising. In the kitchen."
    - s "With who?"
    - c "The mop. The mop led."
    - n "He treads on her foot twice and apologises to her shoe. She puts her head on his shoulder anyway. It's an old habit."
    - *(2° ordine eseguito)* sp "Keep an eye on him. I've got both eyes on him. He's had three glasses and he's still the best man in the room at saying sorry."
  - **Daniel.** Daniel +2, Corruption +1, `ep3_d35_ballo = "daniel"`, `ep3_d35_ballo_daniel`
    - *(CG R11b: Sara e Daniel che ballano, la mano di lui sulla schiena di lei — nuda nel nero, sul crêpe nell'azzurro)*
    - **A:** da "You dance the way you write, I expect. Carefully, until you forget to." · n "He leads as if the floor belonged to him. Sara discovers she doesn't mind being led."
    - **B:** da "You've stopped counting the steps." · s "Was I counting?" · da "Out loud. Twice." · n "She laughs into his shoulder, and his hand moves an inch lower on her back, and stops."
    - **C:** n "They don't say anything. They don't need to. His hand on her back is saying it, and her hand on his shoulder is answering." · sp "Everyone can see us. All anyone can see is a dance."
    - *(nero)* n "His palm is flat on her bare back. It's warm. She's very aware of exactly where it is."
    - *(azzurro)* n "His hand rests on the crêpe at the small of her back. Through the fabric, it feels like no fabric at all."
    - n "From the edge of the floor [nome_compagno] gives her a thumbs up. He means it kindly."
  - **Magnus.** Magnus +2, `ep3_d35_ballo = "magnus"`
    - *(CG R11c: Sara e Magnus che ballano un valzer lento all'antica; Lily ai margini della pista che li guarda col calice, sorridendo)*
    - ed "I'm seventy-one. I learned to do this when it still meant something."
    - s "What did it mean?"
    - ed "That you'd let someone decide where you were going for three minutes. Most people can't bear it."
    - ed "You dance as if you were being watched. You are. It suits you."
    - n "Over his shoulder Sara sees Lily at the edge of the floor, watching them. She isn't jealous. She looks like someone watching a friend open a present."

### 2° sfottò (solo dopo il 1°)
*(CG R12: bordo pista; Josh rosso e sudato che si allenta la cravatta, Daniel accanto con le mani in tasca, Sara fra loro)*
- c "That was... I think I'm getting the hang of it."
- da "Barnett dances the way he reads contracts. Every clause. Out loud."
- menu, sp "He's passing it to me."
  - **Tease him.** Daniel +2, Corruption +2, `ep3_d35_sfotto = 2`
    - **Ha ballato con Josh:** s "He trod on me four times. That's a personal best. Usually it's seven, and he apologises to each foot separately."
    - **Altrimenti:** s "He practises in the kitchen. With the mop. The mop leads, and frankly the mop's better at it."
    - n "Daniel laughs. [nome_compagno] laughs, and wipes his forehead, and laughs some more."
    - c "The mop is very good. I've always said so."
  - **Leave it.** *(nessun effetto; l'alleanza finisce qui)*
    - s "He's getting the hang of it."
    - n "Daniel looks at her for a moment with an expression she can't read. Then he goes to find a drink."

## 11. Il capannello · 21:30

*(CG R13: un capannello di ospiti in smoking attorno a Daniel e Josh, risate; Sara al centro, un calice in mano)*
- "Guest" "Blake! Is this your man? The one who reads things?"
- da "This is Barnett. He reads things so I don't have to."
- "Guest" "Every firm needs one."

**Senza il 2° sfottò (A, B e C senza alleanza o fermata):**
- da "Barnett once read a forty-page contract on a Friday night and found the comma that saved us a million. He's been talking about that comma ever since."
- c "It was a semicolon."
- n "Everybody laughs. [nome_compagno] laughs loudest of all."
- sp "He doesn't mind. Or he's decided not to mind. I've never been able to tell which."

**Con il 2° sfottò:**
- da "Sara knows us both. Sara, settle it. What's the difference between him and me?"
- n "The circle goes quiet in the pleasant way circles go quiet, waiting for a joke."
- menu, sp "Everyone's waiting. Daniel's waiting. [nome_compagno]'s already smiling."
  - **Say it.** Daniel +3, Corruption +3, `ep3_d35_sfotto = 3`
    - s "[nome_compagno] reads the contract. Daniel's the reason there's a contract to read."
    - n "The circle roars. Someone claps Daniel on the back as if he'd said it himself."
    - n "[nome_compagno] laughs with everyone else. Then the laugh goes out of his face, the way a light goes off in a room you aren't in."
    - c "That's... Yeah. That's fair. That's fair."
    - sp "It was a joke. Everyone laughed. He laughed."
  - **Don't.** *(nessun effetto)*
    - s "The difference? [nome_compagno] laughs at your jokes. I don't."
    - n "They laugh anyway. Daniel raises his glass to her, half a toast, half a bow. The game's over, and he knows it."

## 12. Magnus prende Sara da parte · 22:15

*(CG R14: un corridoio della villa con quadri e una porta chiusa; Magnus che apre una piccola custodia di pelle davanti a Sara)*
- ed "Walk with me. I'd like to show you something, and I'd rather not show the room."
- n "They go down a corridor hung with paintings nobody is looking at. They pass a closed door. Magnus doesn't look at it. Sara doesn't either; there's no reason to."
- n "He takes a small leather case out of his pocket and opens it."
- *(CG R15: primissimo piano: nella custodia una spilla d'oro col sigillo di Magnus, una piccola chiave)*
- n "A gold pin, no bigger than a fingernail. A little key, with a bow like a crown."
- ed "My seal. I have them made one at a time. I give one to friends who stay."
- s "Lily has one."
- ed "Lily stayed."
- n "He closes the case and puts it back in his pocket. He hasn't offered it. He hasn't not offered it."
- ed "Not tonight. I only wanted you to know they exist."

- menu, sp "Friends who stay. Who are they?"
  - **Ask who these women are.** Magnus +1, Corruption +1, `ep3_d35_spilla_domanda`
    - s "Who are they? Your friends who stay."
    - ed "A cellist. Two writers, one of them good. A woman who restores ceilings and has never once looked down. Lily."
    - ed "They come to dinner, and they don't leave early, and nobody asks them to explain themselves. You'd like them. They'd like you more."
    - sp "He said it as if there were already a chair with my name on it."
  - **Change the subject.** *(nessun effetto)*
    - s "Your house is beautiful."
    - ed "It's a house. The people make it beautiful. When they stay."

## 13. Rientro · 23:00

*(CG R17: il taxi di notte, le luci della città sui finestrini; Sara e Josh sul sedile posteriore)*

**Senza il 3° sfottò:**
- n "[nome_compagno] is happy, and a little drunk, and holding her hand on the seat between them as if it were a ticket he'd been told not to lose."
- c "Assistant."
- s "Girlfriend."
- c "Very obedient."
- s "Very familiar."
- c "Greene said God bless me. Richard Greene. God bless me."
- n "Halfway home he falls asleep on her shoulder. It's the other way round, for once."
- *(2° ordine eseguito)* sp "I kept an eye on him. He knocked over one glass all night, and it was empty."

**Con il 3° sfottò:**
- n "[nome_compagno] looks out of the window the whole way home. He's still holding her hand. He just isn't saying anything with it."
- c "Good party."
- s "Good party."
- n "That's all, for eleven streets."

### A letto
*(CG R18: la camera al buio; Josh addormentato con gli occhiali ancora sul naso, Sara sveglia con gli occhi aperti, il vestito del gala sulla sedia)*
- n "[nome_compagno] is asleep before she's got her earrings out. She takes his glasses off for him, folds them, and lies down in the dark with her eyes open."

Pensieri, nell'ordine, solo per i fatti avvenuti:
- *(per tutti)* sp "Rain. A damp jumper. Three in the morning. I'd forgotten how sure I was."
- *(carezza di Hugo)* sp "Hugo's thumb. I keep putting my own there, to see if it feels the same. It doesn't."
- *(merito del brindisi)* sp "Two hundred people turned round to look at me. Not at the dress. At me."
- *(primo bacio, B)* sp "I kissed him. Two hundred people on the other side of a hedge, and I didn't think about one of them."
- *(bacio, C)* sp "Twice. And the second time was mine as much as his."
- *(ballo con Daniel senza bacio)* sp "His hand on my back. I could still find the exact place in the dark."
- *(ballo con Magnus)* sp "Three minutes of letting someone else decide. It was the most restful thing I've done all year."
- *(3° sfottò)* sp "I made a room full of people laugh at him. He laughed too. Then he stopped."
- *(spilla)* sp "Friends who stay."
- n "Somewhere outside it's started to rain. Not sideways. Just rain."

## 14. Notte

Nessuna sessione di telefono e nessuna chat automatica: la giornata si chiude coi pensieri a letto. «End of Day 35.»

## Immagini

| | CG | Note |
|---|---|---|
| A1 | La camera: l'abito nella velina sull'armadio, Josh che allunga la mano | mattina |
| P1 | Casa Barnett, la tavola: Hugo, Samantha, Sara, Josh, l'orologio a pendolo | luogo nuovo |
| P2 | Hugo a capotavola, Sara sola al suo posto | soli |
| P3 | Sara seduta accanto a Hugo | 1° ordine |
| P4 | La mano di Hugo sulla guancia di Sara | carezza |
| P5 | Primissimo piano: il pollice sul labbro | carezza, 3ª |
| P6 | Samantha sulla porta col vassoio | chiusura |
| C1 | Sara nell'abito, Josh sulla porta con la cravatta (azzurro / nero) | 2 varianti |
| R1 | Il viale della villa al tramonto | luogo nuovo |
| R2 | Il salone, Magnus che viene incontro (azzurro / nero) | 2 varianti |
| R3 | Daniel li raggiunge (azzurro / nero) | 2 varianti |
| R4 | Magnus presenta Greene accanto al camino | personaggio nuovo |
| R5 | Greene col calice, il cerchio nero sul polso sinistro | senza enfasi |
| R6 | Magnus con Lily, la mano sul fianco | personaggio nuovo |
| R7 | Sara e Josh al tavolo delle tartine | gag |
| F1 | Due bambini sul muretto | flashback |
| F2 | Josh sulla porta con pentola, lampadina e DVD | flashback |
| F3 | Josh fradicio sulla soglia, notte di pioggia | flashback |
| F4 | Sara addormentata sulla spalla di Josh, luce della TV | flashback |
| D1 | Il giardino: l'angolo dietro la siepe, il pergolato, la villa lontana (azzurro / nero) | luogo nuovo, 2 varianti |
| V1 | **Video:** primo bacio, B nero (~45 s) | |
| V2 | **Video:** bacio lungo, C nero (~45 s) | |
| V3 | **Video:** bacio, C azzurro (~20 s) | |
| R8 | Il brindisi | |
| R9 | Greene al buffet col cameriere | |
| R10 | Il salone sgombrato, il complesso | |
| R11a | Ballo con Josh (azzurro / nero) | 2 varianti |
| R11b | Ballo con Daniel, la mano sulla schiena (azzurro / nero) | 2 varianti |
| R11c | Ballo con Magnus, Lily che guarda (azzurro / nero) | 2 varianti |
| R12 | Bordo pista: Josh sudato, Daniel, Sara | 2° sfottò |
| R13 | Il capannello | |
| R14 | Il corridoio, la custodia aperta | |
| R15 | Primissimo piano: la spilla con la chiave | |
| R17 | Il taxi di notte | |
| R18 | La camera al buio, Josh con gli occhiali | |

Totale: **34 CG** (di cui 8 con doppia variante d'abito, quindi **42 immagini**) e **3 video**. Personaggi nuovi senza foglio: Lily (abito bianco aderente), Richard Greene (c'è la foto del 32, `d32_b2_greene_foto`), il cameriere Tomasz. Luoghi nuovi: casa Barnett, villa di Magnus (viale, salone, giardino, corridoio). Audio: battito del cuore; canzone di Daniel non diegetica per i video del bacio (`daniel_ricevimento`, testo originale).

## Alla scrittura del codice
- Personaggi nuovi `li` (Lily) e `rg` (Richard Greene); sfondi `casa_barnett`, `villa_magnus`.
- Stato di Daniel letto una volta all'inizio del ricevimento; il bacio del 35 nello stato B imposta anche `bacio_daniel`, che leggono i giorni successivi.
- Interest di Hugo nascosto: `interest_hugo += n`, senza annuncio (come ai giorni 16 e 25).
- Gli sfottò sono una catena: il 2° solo dopo il 1°, il 3° solo dopo il 2°; fermarsi chiude l'alleanza.
- `ep3_inizio` chiama `ep3_d35`; `debug_d35` con i tre stati di Daniel e i due abiti; test `giorno35` almeno su A/B/C × azzurro/nero, alleanza completa, carezza completa; ledger `day-35`.
- Conteggio delle 120 battute sul file Ren'Py, quando esisterà.
