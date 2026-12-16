# Giorno 38 · «Somewhere Else Tonight» · battute delle parti comuni (16/12/2026)

**Stato: APPROVATA da Jody il 16/12/2026.** La struttura è già decisa nella [scheda del 38](giorno38-scheda-2026-12-15.md); qui ci sono **le battute che mancavano**, tutte approvate. Nessun codice, CG, video o commit. Le sei serate hanno le loro schede, approvate il 16/12. La colazione, l'articolo con Barbara e il pranzo con Jessica sono nella scheda del giorno, approvati insieme a queste.

**Regola 0:** nessuna deroga al vademecum. Nessun nome «Rachel», nessun indizio sull'auto, nessun collegamento fra il cerchio nero e Greene.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `si` Simon, `ho` Howard, `dawn` Dawn, `je` Jessica, `ro` Roberta.

## 1. Gli inviti della mattina

*(con due o più messaggi)*
- n "Her phone goes in the lift. Then it goes again. By the third floor it's stopped being a coincidence."
- sp "It's Wednesday. They've all worked out that it's Wednesday."

*(con un solo messaggio)*
- n "Her phone goes in the lift. She knows who it is before she looks. It's Wednesday."

| | Sì | No |
|---|---|---|
| **Daniel** | "Eight. Wear something you can laugh in. DR" | "Then they'll have to make do with me. Poor things. DR" |
| **Darius** | "Good. Bring nothing. I'll know." | "Fair. I'll save you a chair and put my coat on it. People will think it's dead." |
| **Joanie** | "YES. I've got two films and no intention of watching either" | "Rude. I'm painting my own toes then. Badly. You'll be sorry" |
| **Simon** | "Half seven for eight. Come hungry." | "No worries. It freezes. Rest day's a training day too." |
| **Jacob** | "good. mind the third step" | "ok. it's waited four years. it can do a thursday" |

- *(«I'll think about it.», alle 17:00, se la sera è ancora libera)* n "Five o'clock. The message is still there, with its small blue dot. It's been very patient."
- *(nessun sì alle 17:00)* sp "Nobody, then. An evening with nobody in it. I used to dream about those."

## 2. L'inchiesta

### 2.1 Utile · Dawn e il cerchio nero · `inchiesta_dawn_cerchio`
*Dal 38, dopo `inchiesta_dawn_cliente`. Voce: «Ask Dawn about the men.»*

- *(luogo: il fiume, 9:40 di mattina; Dawn non ha ancora dormito)*
- *(CG: Dawn sulla terza panchina nella luce grigia del mattino, il trucco di ieri, un bicchiere di carta fra le mani; Sara accanto, il taccuino chiuso in grembo)*
- *(con `inchiesta_prestito_nadia`)* dawn "Twice in a week. People will think we're friends."
- *(altrimenti)* dawn "It's morning. I don't do mornings. I'm still on last night."
- s "You told me about the client. I never asked you about the others. The ones who take the money."
- n "Dawn looks at the river for a bit."
- dawn "They're nobody. That's the thing. This one's got a car wash. That one's got a kid at my sister's school. You'd stand behind them in a queue."
- s "Do they know each other?"
- dawn "No. Different streets. They'd cross the road. I used to think they didn't."
- s "Used to?"
- dawn "Give us your pen."
- n "She doesn't take the notebook. She pulls her sleeve up and draws on her own arm: a circle, no bigger than a shirt button. Then she fills it in, very neatly, the way Nadia must have shown her."
- dawn "That. Just that. One had it behind his ear. I thought it was a mole. Then there's another one, other side of town, and he's got it on his ankle. Same size. Same black."
- s "How many?"
- dawn "Four that I've seen. And I don't look at them more than I have to."
- sp "A gang? A prison thing? It's so small. If you wanted to frighten people, you'd make it bigger."
- s "Did you ever ask what it was?"
- dawn "Once. He was drunk, he was being nice. I said, what's that, then, did your pen leak?"
- dawn "He stopped being nice."
- n "She licks her thumb and rubs at the circle. It smudges. It doesn't come off."
- dawn "Great. Now I've got one."
- n "Neither of them laughs. She pulls her sleeve down over it, and goes home to bed."
- sp "It isn't for frightening people. It's so they can find each other."
- `nota`: *«A small black circle. Four men who don't know each other. Dawn says they'd cross the road.»*

**Controllo:** Dawn cita orecchio e caviglia, **mai il polso**. Così Sara non ha motivo di pensare a Greene, e il giocatore attento sì.

### 2.2 Infruttuosa · chi porta i fiori · `inchiesta_fiori_lampione`
*Richiede `inchiesta_lampione_visto`. Voce: «Find out who brings the flowers.»*

- *(CG: il lampione, i fiori freschi; una donna in tuta da lavoro che stringe il nodo dello spago coi denti)*
- n "There's a café doorway with a good view of the lamppost. Sara stands in it for an hour and ten minutes with a coffee going cold."
- sp "Somebody comes back. Somebody can't keep away. Guilty people bring flowers. I've read that."
- n "At twenty to eleven a woman in cleaning overalls crosses the road, takes a pair of scissors out of her pocket, and cuts the old string."
- s "Excuse me. Did you know her?"
- "Cleaner" "Nadia? She did my nails for my daughter's wedding. Wouldn't take a penny."
- s "So it's you. Every week."
- "Cleaner" "Me? No, love. I'm only this week."
- n "She takes a piece of paper out of her overalls. It's the back of a bus timetable. Eleven names in eleven different handwritings, and a tick by every one."
- "Cleaner" "There's a rota. The chemist does holidays."
- sp "Eleven people. I was looking for one who couldn't sleep."
- n "Sara holds the flowers while she ties the knot. She crosses it out in the notebook. Then she writes down all eleven names, because somebody ought to."

### 2.3 Infruttuosa · la serratura · `inchiesta_serratura_nadia`
*Richiede `inchiesta_appartamento` (è l'agente immobiliare a parlarne). Voce: «Ring the locksmith about Nadia's door.»*

- *(CG: Sara al telefono alla scrivania; sul taccuino il disegno di una chiave)*
- n "The letting agent rings back on his own. He's been clearing out the file, and he's found a bill he never sent on. A new lock, for Nadia's door. It's dated five days before she died."
- sp "Five days. You don't change a lock unless you know who's got the key."
- n "The locksmith answers from inside somebody's cupboard."
- "Locksmith" "Nadia, Nadia. The nails! Yeah. I remember her. Half a key."
- s "Half a key?"
- "Locksmith" "Snapped off in the door. She'd tried to get it out herself with tweezers and nail glue. She'd glued the {i}tweezers{/i} in. I've still got it here. I show it to the apprentices."
- s "She didn't seem frightened?"
- "Locksmith" "She was crying with laughing, love. We both were. She made me a tea."
- n "Sara thanks him. She draws a line through {i}who had the key?{/i}"
- sp "Five days before. She was standing on a landing, laughing, with tweezers stuck in her door. I'm glad I know that. It isn't any use at all, and I'm so glad."

## 3. Il terrazzino · 10:45

- n "Half the newsroom's already got its coat within reach."
- je "Wednesdays. It's like a fire drill with lipstick."
- ro "I had a Wednesday once. He played the trombone."
- je "And?"
- ro "And he {i}played the trombone{/i}, Jess."
- je "What about you, Sara? What's [nome_compagno] do with his?"
- s "Elves."
- *(con un appuntamento fissato)* ro "And what do you do with yours?"
- *(con un appuntamento fissato)* n "She says it lightly, tapping the ash off. It's only a question. Sara watches the ash all the way down."
- *(con un appuntamento fissato)* s "I write."
- *(senza)* ro "God. I'd sell a kidney for a quiet Wednesday."
- *(poi l'offerta ordinaria della sigaretta, come il 36; nessun nuovo step)*

## 4. Il libro di Magnus · 17:10

- *(CG: un pacchetto di carta grigia sulla scrivania di Sara, la ceralacca con una piccola chiave)*
- n "The parcel's been on her desk since she got back from the printer. Nobody saw who left it. It's wrapped in grey paper, and there's a blob of dark red wax on the fold, with a little key pressed into it."
- *(se ha visto la spilla al 35)* sp "That key. He showed it to me on Sunday, in a leather case. «I only wanted you to know they exist.» Then he put it back in his pocket."
- n "It's an old book, the size of a hymnal. The leather's gone soft at the corners. There's no name on the spine; somebody's thumb has worn it off."
- *(con `magnus_libro_regalo`)* sp "«I will have a copy sent to you. Read it slowly. Not on the train.» I thought it was the sort of thing people say."
- n "There's a ribbon in it, a few pages from the end. And on a card, in small, upright handwriting: {i}Tell me what she should have done.{/i}"
- sp "He doesn't want to know if I liked it. He wants me to mark it."
- menu, sp "It smells of somebody else's house."
  - **Read it tonight.** *(solo se la sera è libera e Sara resta a casa)* → §6
  - **Save it for another day.** Nessun effetto, "rimandato"
    - n "It goes in her bag, next to her keys. It's heavier than it looks."
  - **Hide it in the bottom drawer.** Nessun effetto, "nascosto"
    - n "She puts it under the old telephone directories. She couldn't say who she's hiding it from. Nobody on this floor would ask."
    - sp "I'd have to explain the card. I'm not sure I could."

## 5. Palestra, pianerottolo, Josh

### 5.1 Livello 5 con Simon · la sbarra
- *(CG: Simon accanto alla sbarra con un grosso elastico verde sulla spalla; Sara che guarda in su)*
- si "Level five."
- n "He's standing under the bar. He isn't holding any weights. That's what worries her."
- s "No."
- si "You haven't heard what it is."
- s "It's {i}that{/i}. It's the one in films."
- si "First night, I sat you at the lat machine and you pulled the bar down to you. Remember? This is the same one. The bar's just stopped being polite."
- n "She jumps, and gets hold of it, and hangs there. It turns out she weighs exactly as much as she weighs."
- menu, sp "The bar isn't coming down. It's going to have to be me."
  - **«Give me the elastic.»** Simon +1
    - n "He loops the green band over the bar and under her foot. It pushes, like somebody giving her a leg-up over a wall."
    - n "Her elbows bend. The ceiling comes a bit nearer. Then her chin's over the bar, and she can see the top of the lockers. There's a lost trainer up there."
    - s "There's a {i}shoe{/i} up here!"
    - si "That's been there since March. You're the first person who's seen it."
  - **«You. Hold me up.»** Simon +2
    - n "He stands behind her and puts his hands on her hips. They go most of the way round."
    - si "I'm not going to lift you. I'm going to take off what you don't need. Ready? Pull."
    - n "She pulls. Everything in her back wakes up at once. About halfway she feels his hands get lighter, and lighter, and she keeps going up."
    - n "Her chin's over the bar. She looks down. He's holding his hands an inch away from her, open, to show her."
    - s "When did you let go?"
    - si "Ages ago."
    - sp "I did that. The last bit. That was only me."
- *(l'appuntamento di stasera è con Simon)* si "Tonight. My place. Don't eat."

### 5.2 Quinta variante generica · braccia e spalle
- n "Arms and shoulders. She picks up the dumbbells she used to think were for other people. She does three sets in front of the mirror, facing it, and she only looks at the clock once."
- n "When she lifts her bag afterwards her arm shakes. She lets it. She's stopped minding that people can see it working."

### 5.3 Howard sul pianerottolo, se Sara ha già un appuntamento · 18:45
*(quando è libera valgono le battute approvate della sua scheda)*
- n "Howard's door is open by about the width of a face. The whole landing smells of something that's been in the oven for hours."
- ho "Sara. You're in a hurry."
- s "A bit. Is everything all right?"
- ho "Oh, yes. No, I was only checking that the landing was still there."
- n "He's wearing an oven glove. He puts that hand behind his back."
- *(col Complesso)* sp "He's cooked. He's cooked for two, and he isn't going to say so. I could have borne it better if he'd said so."
- *(senza)* s "Goodnight, Howard."
- ho "Have a lovely evening. Mind the step. There isn't one. I just like saying it."

### 5.4 Josh esce · 19:00
- c "Dice. Sheet. Crisps."
- s "Not biscuits?"
- c "It's a mountain. You need salt."
- *(Darius)* c "Text me if he does a voice. I want to know {i}which{/i} voice."
- *(Joanie)* c "Say hi to Jo. If she gives you a fringe, ring me, and I'll come and get you."
- *(appuntamento segreto, o romanzo)* c "Write something good. Kill somebody."
- *(appuntamento segreto)* s "I'll see who turns up."
- *(appuntamento segreto)* n "He laughs, and kisses her, and goes. She listens to his feet all the way down. He jumps the last two stairs. He always jumps the last two."
- *(appuntamento segreto)* sp "That was a good line. I didn't even have to think about it. That's new."
- *(romanzo)* n "The door clicks. Third Wednesday. The flat breathes out."
- *(Howard: battute approvate della sua scheda)*

### 5.5 La copertura di Joanie
- *(Sara)* "Cover for me tonight?"
- *(già coperta prima)* "You live here now. I've told the neighbours. Go. GO. I want all of it tomorrow"
- *(prima volta)* "Done. You're on my sofa and you're crying at a film. Go"

## 6. Chi resta a casa · il romanzo

### 6.1 La pagina · Confidence +1
- *(CG: riuso `d31_f1`, la scrivania di notte)*
- n "The flat's so quiet that she can hear the fridge thinking. She opens the file, and for once the woman behind the door gets on with it. Somebody comes into the room with her."

**Il dettaglio rubato** *(dalla persona con l'Interest più alto, Josh escluso)*
- *(Daniel)* n "He doesn't interrupt her. He puts his glass down and waits for the end of her sentence, as if he'd paid for it."
- *(Simon)* n "He stands just close enough. His hands are open. He isn't going to help. He wants her to know that he's there."
- *(Jacob)* n "He takes up most of the doorway. He doesn't ask if he can come in. He asks if she's still cross."
- *(Joanie)* n "She's eaten something off the other woman's plate before she's even sat down. It's the nicest thing anyone's done all day."
- *(Darius)* n "He's got a pencil behind his ear. He reads what she's written, and he says nothing, and he underlines the one word she was going to cut."
- *(Howard)* n "He's counted the steps between their doors. He tells her the number as if it were a present."
- *(Magnus)* n "He rests one finger on the paper and leaves it there, until she's the one who picks it up."
- n "It's good. It's the best page she's written in weeks. She scrolls up to read it again from the top."
- n "She's given him a name. She hasn't made one up. She's typed the real one, eleven times, without noticing."
- *(Joanie: «her» e «the real one»)*
- menu, sp "Eleven times. My fingers knew before I did."
  - **Leave it.** "tenuto"
    - n "She saves it. She doesn't change a letter. It's only a file. It's only on her computer."
  - **Change the name.** "cambiato"
    - n "Find. Replace. It takes a second. The new man's called Thomas. He does everything exactly the same, and she doesn't believe a word of it."
  - **Delete the page.** "cancellato"
    - n "It's gone before she can get fond of it. The cursor blinks at the top of a white screen, like somebody clearing their throat."
    - sp "It doesn't matter. I know it by heart."

### 6.2 Il libro di Magnus *(se ha scelto di leggerlo stasera)*
- *(CG: Sara sul divano sotto la lampada, il libro antico aperto, il nastro)*
- n "It isn't long. A woman stands on a station platform with a ticket in her glove. There's a husband at home who's never been unkind. There's a man on the train who hasn't promised anything."
- n "The ribbon's at the page where the whistle goes. She puts the ticket back in her glove, and goes home, and makes the supper. Everybody's very pleased with her. There are nine more pages, and nothing happens in any of them."
- sp "{i}Tell me what she should have done.{/i}"
- n "Sara takes a pencil. She sits with it over the card for a long time."
- sp "She should have got on. No. She should have stayed, and {i}said{/i} something."
- sp "She should have told somebody she'd bought a ticket."
- n "She writes that down. She looks at it, and turns the card over, so that it isn't looking at her."

### 6.3 Josh rientra · 23:35
- c "We got to the mountain. It was the wrong mountain."
- s "Oh, no."
- c "It was {i}brilliant{/i}. Did you write?"
- *(pagina cancellata)* s "I wrote a page, and I took it out again."
- *(pagina cancellata)* c "Was it any good?"
- *(pagina cancellata)* s "Yes."
- *(pagina cancellata)* n "He thinks about that. Then he puts the kettle on, which is what he does with things he doesn't understand."
- *(pagina tenuta o cambiata)* c "Can I read it? I'm asking, this time. I'm asking really well."
- *(pagina tenuta o cambiata)* menu, sp "He's standing there with crisps on his jumper. He's asking really well."
  - **«Go on, then.»**
    - *(nome cambiato)* n "He reads it standing up, with his coat on. His lips move."
    - *(nome cambiato)* c "I like this Thomas. He's a bit much. But I get it."
    - *(nome cambiato)* s "What do you get?"
    - *(nome cambiato)* c "Why she'd want to be in a room with him."
    - *(nome cambiato)* sp "He's never once been stupid. I forget that. It's easier when I forget it."
    - *(nome tenuto: Daniel, Simon o Jacob)* n "He reads it standing up, with his coat on. His lips move. Then they stop."
    - *(nome tenuto: Daniel)* c "You've called him Daniel."
    - *(nome tenuto: Simon)* c "You've called him Simon."
    - *(nome tenuto: Jacob)* c "You've called him Jacob."
    - *(nome tenuto: Daniel, Simon o Jacob)* s "It's only so that I can see him. I'll change it."
    - *(nome tenuto: Daniel, Simon o Jacob)* c "Right. No, that makes sense."
    - *(nome tenuto: Daniel, Simon o Jacob)* n "He gives it back. He's holding it by the corner." · **Suspicion +2**
    - *(nome tenuto: Joanie, Darius, Howard o Magnus)* c "Ha! That's {i}exactly{/i} what they're like. Do they know they're in it?"
    - *(nome tenuto: Joanie, Darius, Howard o Magnus)* s "Not yet. Don't tell."
  - **«When it's finished.»** Nessun effetto
    - c "Okay. When it's finished."
    - n "He means it. He really won't look. He walks round the desk the long way, to prove it."

## Punteggi nuovi

Solo uno: **Suspicion +2** se Sara lascia nel romanzo il vero nome di Daniel, Simon o Jacob **e** lo fa leggere a Josh. Tutto il resto è già deciso (Confidence +1 per la sessione d'inchiesta e per il romanzo; Simon +1 o +2 alla sbarra).

## Per il codice

- Cerchio nero: nuova voce in fondo a `inchiesta_risolutiva()`, dal 38, **dopo** il fotografo. Nei giorni senza altra risolutiva disponibile è raggiungibile anche da chi non ha chiamato il segretario.
- Fiori e serratura: in coda a `infruttuose`, dal 38.
- Le tre scene d'inchiesta si possono consumare anche in altri giorni: nessun riferimento al mercoledì.
- Dettaglio rubato: ordine di parità da fissare (proposta: l'ordine della rubrica). Se nessuno supera 0, si usa Magnus, incontrato da tutti.
- La sbarra vale solo con `simon_allenamento_livello` = 4; altrimenti il livello mancante, come sempre.

## Decisioni di Jody (16/12/2026)

1. **Il vero nome nel romanzo** (Daniel, Simon o Jacob) lasciato e fatto leggere a Josh: Suspicion +2.
2. **Quando è Sara a invitare: nessun punto.**
3. **Battute approvate**, comprese colazione, articolo con Barbara e pranzo con Jessica.
