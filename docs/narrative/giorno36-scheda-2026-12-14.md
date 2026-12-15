# Giorno 36 · lunedì · «After the Party» · scheda (14/12/2026)

**Stato: struttura approvata da Jody nel Q&A del 14/12, battute approvate il 14/12; codice scritto il 14/12** (`game/episodio3/ep3_giorno36.rpy`, `inchiesta_segretario` e `inchiesta_viaggio` in `percorsi/inchiesta_caselle.rpy`, `palestra_bilancia`, `palestra_stacco` e il cardio in `percorsi/palestra_sessioni.rpy`, chat di Josh del 36, `debug_d36`, test `giorno36` passato su sei rami, ledger `day-36`, brief NSFW `d36_spinning`). **142 battute** nel file del giorno (147 contando le domande dei menu), sopra la soglia di 120. CG fatte il 14–15/12 (23/23), video dello spinning in gioco (15/12, esplicito, scelta di Jody). Video del fumo di Jessica in gioco (15/12, 14 s, tenuto com'è). Manca solo il testo NSFW; la revisione di coerenza di fine giornata (§11) è fatta (14/12, sessione nuova): sei correzioni narrative e due del telefono approvate e applicate, dubbi aperti in `revisione-narrativa.md`.

**Regola 0:** nessuna deroga al vademecum proposta. Punti sorvegliati: **G2** (Joanie si accende a pranzo e nell'episodio con Simon), **D3** (Daniel non si fa vivo: aspetta, è lui a decidere quando), **F1/F2** (Josh 27 anni; incassa senza sospettare), **A4** (nessuna descrizione nuova), visione §4 e §8 (il bacio come scoperta; la tristezza di Josh senza sentenza), regole di lavoro §7 (la parte esplicita dell'episodio speciale è solo un segnaposto con brief per LM Studio).

**Abito [PROPOSTA]:** camicetta chiara e pantaloni grigi del 33, per riusare le CG del terrazzino (`d2_19`, `d2_22`, `d19_04`) e il fotogramma del fumo di Roberta in caso di recupero; tuta per la palestra.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `ch` Joanie, `je` Jessica, `ro` Roberta, `si` Simon, `rs` retroscena.

**Howard (Jody, 14/12):** c'è la faccenda dopo il lavoro, con il modulo `howard_faccende_dopo_lavoro` come negli altri giorni (vedi §5bis); il 37 avanzerà alla successiva.
**Daniel (Jody, 14/12):** nessun messaggio il 36, in nessuno stato (D3).

## Punteggi della giornata

| Momento | Scelta | Effetto |
|---|---|---|
| Inchiesta | una sessione (qualunque azione) | Confidence +1 (regola già in vigore) |
| Terrazzino | uscire con loro | contatore pause +1 |
| Fumo in faccia, recupero step 1 (Roberta) | automatico | `bimbo` = 1 |
| Fumo in faccia, step 2 (Jessica) | automatico | `bimbo` = 2 |
| Palestra | qualunque sessione | `palestra_sessioni` +1 |
| Bilancia | pesarsi / ignorarla | — |
| Livello 3 (panca) | manubri noti / pesanti con Simon | Simon +1 / +2 |
| Livello 4 | correggersi allo specchio / farsi sistemare da Simon | Simon +1 / +2 |
| Generico 4ª variante | cardio | — |
| Simon–Joanie | restare / andarsene | — |
| Simon–Joanie, scelta speciale | (17 **e** 25 guardati, Corruption > 70, dopo «restare») | Simon +2, Joanie +2, Corruption +5 |
| Simon–Joanie, scelta speciale | rinunciare | — |
| Howard, faccenda | secondo il modulo | come negli altri giorni |
| Sera | Josh / romanzo | — / Confidence +1 |

## 1. Colazione · 7:30

**Dopo il 3° sfottò (`d35_sfotto() == 3`):**
- n "[nome_compagno] is up before her. The coffee's made. Her cup is out with the handle turned the way she likes it, and he's reading the back of the cereal box as if it were news."
- s "Morning."
- c "Morning. Good party."
- n "He said that in the taxi. He says it again now, in exactly the same voice, and goes back to reading about fibre."
- sp "He hasn't asked me anything. I think I'd rather he did."

**Altrimenti:**
- n "[nome_compagno] is ironing a shirt on the kitchen table, on a towel, because the ironing board went missing in the summer and nobody's been brave enough to look for it."
- c "Do you think he meant it? Greene? God bless me?"
- s "He said it to the waiter as well."
- c "Then I'm in very good company."

## 2. Redazione · 9:00

### Con l'inchiesta: la sessione (una sola azione)
Due voci nuove nel menu di `inchiesta_sessione`; le altre restano come sono. Pista utile e infruttuosa seguono le regole del modulo (la risolutiva disponibile è sempre la prima mancante: chi non ha il registro degli ospiti trova quello).

**Pista utile · `inchiesta_segretario`** (dal 36, dopo `inchiesta_registro_ospiti`; flag `inchiesta_segretario_magnus`). Voce: **«Ring the rowing club. It's Monday.»**
- n "The rowing club answers on the ninth ring. The voice is exactly as old as the widow promised."
- "Club secretary" "The guest book. Yes. We don't lend it out."
- s "I don't need to borrow it. I only need you to read me one dinner."
- "Club secretary" "Which year?"
- n "She tells him. There's a long pause with pages in it. She can hear him licking his thumb."
- "Club secretary" "Spring dinner, Hotel Gaston. Who are you after?"
- s "A young woman. Dark hair. Somebody would have brought her."
- "Club secretary" "They were all brought by somebody, Miss Collins. That was rather the point of them."
- n "He reads her a column of signatures. Most of them are a member's name and then, in the same hand, {i}and guest{/i}."
- "Club secretary" "Larssen. And guest. Larssen again, the year before. Mr Larssen never missed one. Always signed somebody in. Never wrote down who."
- n "Sara's pen stops where it is."
- sp "Magnus. I was standing in his hall last night with a glass of his champagne."
- s "Magnus Larssen?"
- "Club secretary" "Is there another one? He's a life member. He paid for the roof."
- n "She thanks him. She puts the phone down very gently, as though it might go off."
- *(con `ep3_d35_spilla_domanda`)* sp "«I give one to friends who stay.» And here he is, signing in a guest nobody's allowed to name."
- sp "He went to every dinner. That's all it says. Lots of men went to every dinner."
- sp "It's just that he's the first name on any list that I've actually met."

Indizio vero, lettura aperta: nessun nome della ragazza, nessuna accusa. «and guest» senza nome approvato da Jody il 14/12.

**Infruttuosa · `inchiesta_viaggio`** (dal 36, a qualunque casella; flag `inchiesta_viaggio_nadia`). Voce: **«Ring the coach companies about Nadia.»**
- n "A woman moving out might have been moving away. Sara rings round the coach companies with Nadia's name, and on the third call a girl in a booking office finds it."
- "Booking clerk" "Here. A return. The Friday after. Paid cash, the week before."
- sp "The Friday after. She was getting out. Somebody had frightened her, and she was getting out."
- "Booking clerk" "There's a note on it. «Sister meeting her off the coach. Bringing a cake, so a seat with a table, please.»"
- n "Sara reads it back to herself twice. A cake. A table."
- sp "She wasn't running away. She was going to see her sister, and she was worried about a cake."
- n "She draws the line through it more slowly than the others."

### Senza inchiesta: il colore del ricevimento
- n "Barbara wants four hundred words on the reception by eleven. «Colour,» she said. «Not facts. Everybody's got the facts.»"
- sp "Colour. Two hundred people, a band without a singer, and a man who knew the waiters' names."
- n "Sara starts with the waiter. Then she crosses out every adjective she's proud of, and it gets better."
- *(con `ep3_d35_brindisi_merito`)* sp "I don't put myself in it. It's the only true sentence nobody would believe."

## 3. Il terrazzino · 10:45

- n "Monday comes in grey. At a quarter to eleven Roberta passes Sara's desk without stopping and lifts two fingers to her lips, like a question."
- menu, sp "I've got the whole week to be good."
  - **Go out with them.** contatore pause +1, `ep3_d36_pausa`
  - **Stay at your desk.**
    - n "Sara shakes her head at the screen. Roberta shrugs, the way you shrug at weather, and goes."
    - *(la scena finisce qui; niente fumo in faccia)*

**Fuori (CG `d2_19` in riuso):**
- je "He said good morning. The driver. He's never once said good morning."
- ro "He says it to everybody, Jess."
- je "He said it {i}to{/i} me. There's a difference. You can hear where it lands."
- ro "And you? The big party. Did [nome_compagno] behave?"
- *(senza 3° sfottò)* s "He met one of the richest men in the country and asked him about his pension."
- *(senza 3° sfottò)* ro "That's a keeper."
- *(senza 3° sfottò)* je "That's a {i}husband{/i}."
- *(con 3° sfottò)* s "He was lovely. I wasn't, very."
- *(con 3° sfottò)* ro "Oh?"
- *(con 3° sfottò)* s "It doesn't matter. He made breakfast."
- *(con 3° sfottò)* n "Roberta looks at her for a second longer than the answer needs, and lets it go."
- *(con `ep3_d35_bacio_daniel`)* sp "And I kissed somebody behind a hedge. That's not going out on this terrace."

**Non fumatrice — l'offerta (rifiuto meno convinto, battute approvate l'11/12):**
- n "Jessica holds out the packet without even looking. It's a habit now, like holding a door."
- menu, sp "She'll ask again on Wednesday. And on Thursday."
  - **«No, thanks. I don't smoke.»**
    - je "One day you'll say that and I won't believe you."
  - **«No, thanks… Not today.»**
    - je "Not today."
    - ro "She said {i}today{/i}, Jess."
    - je "I heard her."
  - *(area invisibile del giorno 2, come il 33)* `sara_fuma`, Corruption portata **almeno** a 100

**Già fumatrice:**
- n "Jessica tilts the packet. Sara takes one without looking either."
- ro "Monday. Thank God for it."

### Il fumo in faccia · un solo step al giorno
Soglia letta **all'arrivo**, prima dell'eventuale sigaretta segreta (come il 33). Avanza solo se la scena avviene.

**Recupero dello step 1 (Roberta)** — `bimbo == 0` e Corruption > 50: si richiama la scena del 33 (stesso video e stesse battute), con una sola differenza per chi non è stagista: **nessuna finestra per firmare** (decisione dell'11/12). La battuta di Roberta resta un consiglio:
- ro "You should go up and see Barbara one day. Not today. One day. She likes a girl who knocks." **[PROPOSTA]**

**Step 2 (Jessica)** — `bimbo == 1` da un giorno precedente e **Corruption > 55** (strettamente, letta all'arrivo; Jody, 14/12). `bimbo` = 2, `ep3_d36_fumo`. **Video dedicato; il 36 non si chiude senza.**
- n "Jessica is laughing at something Roberta said about the driver. She takes a drag in the middle of it and turns round to tell Sara the end."
- *(video)*
- n "The laugh and the smoke come out together, straight into Sara's face. It's warmer than Roberta's was, and it smells faintly of strawberry lip balm."
- *(non fumatrice)* je "Oh! Sorry, sorry. It was the laugh. Did it go in your eyes?"
- *(non fumatrice)* s "...No. Mostly my mouth."
- *(non fumatrice)* n "Sara laughs too, a second late, as if the joke had to come the long way round."
- *(già fumatrice)* je "Ha. Got you."
- *(già fumatrice)* n "Sara blows hers straight back. Jessica squeals and ducks, and for a moment it's just three girls on a fire escape."
- ro "Jess. Manners."
- n "She says it smiling. It doesn't sound much like a telling-off."
- sp "I was going to say something. About [nome_compagno], or the driver. It was a good thing to say."
- n "It doesn't come back. She finds she doesn't mind waiting for it."

**Chiusura (per tutte):**
- n "Roberta puts the end out on the railing and holds the door. Sara goes back to her desk with the grey still in her hair."

## 4. Barbara · prima di pranzo
- **Stagista:** come il 33 — `barbara_convocazione`, poi `barbara_gattina`, poi `barbara_fine_turno`.
- **Non stagista:** nulla (la finestra del 33 non si ripete).

## 5. Pranzo · 13:00 — un solo caso

**Condizione Joanie:** `ep3_d35_ballo == "daniel"` **oppure** `ep3_d35_bacio_daniel` (fatti del 35, non Interest). Altrimenti Jessica.

### A. Jessica, il ricevimento
- je "Right. Tell me everything. Start with the dress and go slowly."
- *(nero)* s "Black. Long. Slits up to here."
- *(nero)* je "Up to {i}where{/i}?"
- *(nero)* n "Sara shows her, on her own hip, under the table. Jessica puts her sandwich down for it."
- *(azzurro)* s "Blue. Long sleeves. Very sensible."
- *(azzurro)* je "Sara. One night in a villa, and you went as a librarian."
- *(azzurro)* s "A very expensive librarian."
- je "And Richard Greene? Is he as nice as he looks in the pictures?"
- s "Nicer. He knew the waiters' names. All of them."
- je "My dad says nobody gets that rich by being nice."
- s "Maybe he got rich first, and then he was nice."
- je "Anyone… you know. Interesting?"
- s "Magnus Larssen brought a girl. [nome_compagno] says girlfriend. I say assistant."
- je "What did she do all night?"
- s "Whatever he told her to."
- je "Girlfriend."
- *(con `ep3_d35_brindisi_merito`)* s "Daniel Blake thanked me. In his toast. In front of everyone."
- *(con `ep3_d35_brindisi_merito`)* je "{i}Thanked{/i} you? What for?"
- *(con `ep3_d35_brindisi_merito`)* s "An anecdote. It's a long story."
- *(con `ep3_d35_brindisi_merito`)* n "It isn't. She just likes having it to herself."

### B. Joanie, la confidenza — al caffè di fronte alla redazione
- ch "You haven't texted me since Saturday. That means something happened. Sit."

**B1 · solo il ballo (nessun bacio al 35):**
- s "Nothing happened. I danced."
- ch "With?"
- s "...Daniel."
- ch "Nothing happened, she says."
- s "It was one dance. His hand was on my back. That's where hands go."
- ch "Where on your back?"
- n "Sara reaches behind her to show her. It comes out lower than she meant to show."
- ch "Mm-hm."
- s "He didn't say a word. He just knew where we were going before I did. I've only ever danced with people who say sorry."
- n "Joanie's chin is on her hand. She isn't eating, and she's forgotten to pretend she is."

**B2 · primo bacio (stato B, bacio al 35):**
- s "I kissed Daniel."
- ch "You {i}what{/i}?"
- s "Behind a hedge. In Magnus Larssen's garden. With two hundred people on the other side of it."
- ch "Who saw?"
- s "Nobody. A hedge, Jo."
- ch "No, slower. Who moved first? Where were his hands? Did you shut your eyes?"
- n "So Sara tells her, quietly, with both hands round her cup. Joanie comes further and further across the table, and the colour comes up her neck."
- s "I thought I'd feel terrible this morning. I made [nome_compagno] toast. I felt fine. That's the bit I can't get over."

**B3 · secondo bacio (stato C):**
- *(con `ep3_d32_joanie_bacio`, risposta «Yes.»)* ch "You said yes. On Thursday. You said yes, and then you went and did it."
- *(con `ep3_d32_joanie_bacio`, risposta «I don't know.»)* ch "«I don't know,» she said. On Thursday. Look at you."
- *(senza `ep3_d32_joanie_bacio`: Joanie non sapeva del primo)* s "I kissed Daniel. It's the second time." / ch "The {i}second{/i}—" / s "Let me finish."
- s "In the garden. Behind a hedge. I didn't even pretend to decide this time."
- *(bacio lungo, abito nero)* s "Somebody called him for the toast. If they hadn't, I don't know where his hand would've ended up."
- *(bacio lungo, abito nero)* s "I know where I wanted it."
- *(bacio lungo, abito nero)* n "Joanie doesn't laugh. She lets out a breath she's been holding since the word {i}hand{/i}."

**Per B1–B3, se c'è stato almeno uno sfottò (`d35_sfotto() >= 1`):**
- s "And I made fun of [nome_compagno]. For Daniel. He asked me to, and I did."
- ch "...And [nome_compagno]?"
- s "He laughed. He always laughs."
- *(3° sfottò)* s "Then he stopped."
- ch "And you liked it."
- n "It isn't a question. Sara doesn't answer it, and Joanie doesn't ask it again."

**Chiusura di B:**
- *(con `ep3_d32_joanie_bacio`)* ch "My sofa's still there. Any night."
- *(senza)* ch "If you ever need to have been at mine, you were at mine. Since seven. We cried at a film."
- ch "I've got to run. Gym tonight."
- sp "She looks the way I feel. Why does she look the way I feel?"

Nessun punteggio e nessuna scelta (Jody, 14/12).

**Chat automatica con Josh (13:05), uguale per tutti:**
- Sara: "Monday has opinions."
- Josh: "Tell Monday I'm doing risotto."

## 5bis. Howard · 17:15, dopo il lavoro
`call howard_faccende_dopo_lavoro(True, True, False)` al rientro, fascia sera, prima della palestra: il modulo decide da solo (Interest > 50 o Complesso; con il Complesso la prossima faccenda della rotazione, senza l'aiuto normale). Nessuna battuta nuova.

## 6. Palestra · 18:00, obbligatoria

### La bilancia (evento quotidiano dal 36)
Nuova label `palestra_bilancia`, prima della sessione, nessun effetto. **Nessun numero del peso**, solo «Metabolic age: 24» sullo scontrino (Jody, 14/12).

**Prima volta:**
- n "There's a new scale by the changing rooms. It's white and enormous and it has a screen, and somebody has stuck a note on it in Simon's handwriting: {i}Be nice to it. It cost more than me.{/i}"
- menu, sp "It wants my shoes off and all my secrets."
  - **Weigh yourself.**
    - n "It thinks for a long time. Then it prints a ticket, like a bus."
    - n "Sara doesn't read the weight. She reads the bottom line, where it says {i}Metabolic age: 24{/i}."
    - sp "Twenty-four. I'll take that. I'll take that and run."
  - **Walk past it.**
    - n "Sara walks past. It lights up as she goes by anyway, hopefully, like a dog."

**Dalle volte successive (a rotazione):**
- pesarsi: n "The scale prints its ticket. Sara folds it in half without reading it. It's become a sort of ritual."
- pesarsi: n "{i}Metabolic age: 24{/i}, again. It's the most consistent man in her life." **[PROPOSTA, da valutare]**
- ignorarla: n "The scale lights up as she goes past. She doesn't look. It doesn't hold it against her."

### Poi il modulo (una sola sessione)
Primo allenamento in coppia, oppure il prossimo livello non svolto, oppure generico.

**Livello 3 · panca coi manubri** — invariato (`palestra_panca`), per chi ha fatto il 2 ma non il 3.

**Livello 4 · stacco rumeno coi manubri** (approvato da Jody il 14/12) — per chi ha fatto il 3 (al 33). `simon_allenamento_livello = 4`.
- si "Level four. Romanian deadlift. Legs nearly straight, and you fold. Like you're shutting a car door with your bum."
- s "That's the least professional thing you've ever said."
- si "Nell got it first time."
- n "She tries it in the mirror. Her back curls up like a question mark."
- menu, sp "It's the hips. I can see it's the hips. I just can't feel where they're meant to go."
  - **Fix it in the mirror.** Simon +1
    - n "She watches herself and goes again, and again, until the question mark straightens into something like an answer."
    - si "That one. Do ten of that one."
  - **«Show me. Put them where they go.»** Simon +2
    - n "He stands beside her and puts one hand flat on the small of her back and the other on the front of her hip, the way he'd do it for anybody. Then he moves her hips back an inch."
    - n "Everything lines up. She feels it all down the backs of her legs, like a string being tuned."
    - si "That. Remember that."
    - s "I'll remember that."
    - n "He takes his hands away a second after he needs to. Maybe she imagined the second."

**Generico · 4ª variante: cardio e resistenza** (rotazione da `% 3` a `% 4`)
- n "Cardio today. Ten minutes on the treadmill, ten on the rowing machine, ten on the cross-trainer, which she has never once called by its real name."
- n "Then stretching, until her heartbeat stops being something she can hear."

### Il terzo episodio Simon–Joanie · 19:15 (studio di spinning, con video: Jody, 14/12)
Per tutte. Sostituisce la vecchia variante delle fantasie nel montaggio del primo allenamento in coppia (che resta unico e invariato). Flag `ep3_d36_visto_joanie_simon`; restando, `ep3_d36_ha_guardato_joanie_simon`.

- n "The last class has gone home. Sara's hair is still wet from the shower when she takes the long way out, past the spinning studio, because they're mopping the front corridor."
- n "The studio lights are off. The little blue lights on the bikes are still on, and there's music, low, the kind nobody teaches a class to."
- n "Through the round window in the door: Joanie, sitting on the handlebars of the instructor's bike, and Simon standing in front of her."
- *(ha guardato sia il 17 sia il 25)* sp "The stretching room. The office. And now here. I know what happens next. I know where I'm standing."
- *(altrimenti)* sp "Joanie. Of course it's Joanie."
- *(pranzo con Joanie oggi)* sp "«Gym tonight.» She said it with her mouth full and her eyes shining. I thought it was for me."
- *(senza pranzo con Joanie)* n "Mark's face comes to her, the way it did the first time. It doesn't stay as long."
- menu, sp "There's a fire door ten steps away. Nobody would ever know which way I went."
  - **Stay a moment.** `ep3_d36_ha_guardato_joanie_simon`; **video dedicato** (V3)
    - n "Joanie leans back on her hands. Simon kisses the side of her throat, slowly, as if he were counting, and she laughs at the ceiling."
    - *(se c'è la scelta speciale, il menu qui sotto; altrimenti:)*
    - n "Sara stays until Joanie's laugh turns into something else. Then she goes, before the song ends, while the music still covers her steps."
  - **Go.**
    - n "Sara goes round the front after all, across the wet floor. The cleaner tuts at her. She apologises more than the floor needs."

**Scelta speciale** — solo dopo «Stay a moment», con `ep2_d17_ha_guardato_joanie_simon` **e** `ep2_d25_ha_guardato_joanie_simon` **e** Corruption > 70 (strettamente).
- menu, sp "My heart's going like I've done the whole class."
  - **Stay. All the way.** Simon +2, Joanie +2, Corruption +5, `ep3_d36_joanie_simon_speciale`
    - n "Neither of them looks at the door. In there, there's only the two of them and the blue lights. Out here, there's only Sara."
    - *[NSFW: segnaposto per LM Studio — vedi brief sotto]*
    - n "When Sara opens her eyes again, the song has changed. She goes, quietly, and on the bus she can't stop smiling at the window."
  - **Go now.** nessun effetto
    - n "Sara takes a step back from the glass, then another. In the car park the cold air feels like an answer to something."

**Brief per LM Studio (da scrivere in `docs/nsfw/brief/` dopo l'approvazione):** chi = Sara, da sola, dietro la porta dello studio di spinning; Joanie e Simon dentro, **ignari di lei: nessuno la vede** (Jody, 14/12). I punti di Simon e Joanie sono una decisione di sistema, non un effetto visibile in scena. Dove = corridoio buio, luce blu delle bici, musica bassa. Tono = scoperta, complicità a distanza, Sara sorride e se lo gode; nessun disagio durante. Limiti = nessun contatto fra Sara e loro, nessuna parola scambiata; la scena di Joanie e Simon resta sullo sfondo. Dopo = nessuno sa niente; resta un segreto di Sara, come al 17 e al 25.

## 7. Sera · 20:00 — la cena di Josh

- n "[nome_compagno] has made risotto. Real risotto, the kind you have to stand over. He's been standing over it, by the look of the kitchen."
- *(se è restata a guardare)* c "It was ready twenty minutes ago. It's fine. It's just {i}more{/i} risotto now."
- *(3° sfottò)* n "There's a candle on the table. On a Monday. He doesn't say anything about yesterday, and he's been cooking for an hour not to."
- menu, sp "He's lit a candle. I've got a chapter open."
  - **Stay with him.**
    - n "They eat on the sofa with the plates on their knees. He tells her about a man at work who writes every email in capitals, and she laughs in the right places, and in a few of the wrong ones, and he doesn't mind."
    - *(3° sfottò)* c "I was a bit of an idiot yesterday. Wasn't I?"
    - *(3° sfottò)* s "You weren't."
    - *(3° sfottò)* n "He looks so relieved that she has to look at her plate."
  - **Write.** `ep3_d36_romanzo`, Confidence +1
    - n "She takes her plate to the desk. [nome_compagno] says of course, and means it, which makes it both better and worse."
    - n "She writes a party. She hadn't meant to. A big house, a band without a singer, a woman in a dress she'd never have chosen for herself."
    - *(con `ep3_d35_bacio_daniel`)* n "Then she writes a hedge. She looks at the hedge for a long time. She doesn't put anybody behind it yet."
    - *(altrimenti)* n "The woman spends the whole party waiting for something to happen to her. On the last page, Sara sends her out into the garden on her own."
    - sp "Something ought to happen to her. She ought to make it happen."

## 8. Notte
- n "[nome_compagno] falls asleep with the light on, one hand still on her side of the bed."
- **Telefono:** 22:30–23:30. «End of Day 36.»

## Immagini (bozza)

| | CG | |
|---|---|---|
| riuso | `d2_19`, `d2_22`, `d19_04`, scena segreta del 2, video e CG del fumo del 33 (recupero), `d32_e1` come luogo, panca del 33, telefono | |
| A1 | Josh che legge la scatola dei cereali, la tazza di Sara pronta | colazione, 3° sfottò |
| A2 | Josh che stira sul tavolo di cucina, su un asciugamano | colazione |
| B1 | Sara al telefono col blocco: la colonna di «and guest» | segretario |
| B2 | Sara al telefono, il biglietto della corriera sul monitor (o la nota della torta) | infruttuosa |
| B3 | Sara alla scrivania che cancella aggettivi | senza inchiesta |
| V2 | **Video: Jessica ride e le soffia il fumo in faccia** e il primo fotogramma | blocca la chiusura |
| C1 | Jessica e Sara a pranzo, Sara che mostra lo spacco sul fianco | Jessica, nero |
| C2 | Jessica e Sara a pranzo, tono neutro | Jessica, azzurro |
| D1–D2 | Joanie al caffè che si sporge; Sara che racconta | Joanie |
| E1 | La bilancia con il biglietto di Simon | palestra |
| E2 | Lo scontrino «Metabolic age: 24» in mano a Sara | |
| E3–E4 | Stacco rumeno: allo specchio / le mani di Simon su schiena e fianco | livello 4 |
| E5 | Sara sul vogatore | generico cardio |
| F1 | Lo studio di spinning dall'oblò: luci blu, Joanie sul manubrio, Simon davanti | Simon–Joanie |
| V3 | **Video** dell'episodio nello studio di spinning e primo fotogramma | restando |
| F3 | Sara dietro l'oblò, di spalle, la luce blu sul viso | scelta speciale |
| H0 | Faccenda di Howard: CG del modulo (nessuna nuova) | riuso |
| G1 | Il risotto, la candela, Josh in grembiule | sera |
| G2 | Sara alla scrivania, il piatto accanto al portatile | romanzo |
| H1 | Josh addormentato con la luce accesa | notte |

## Alla scrittura del codice
- `ep3_inizio` chiama `ep3_d36`; `nuovo_giorno(36, …)`, lunedì; `debug_d36`; test `giorno36` (rami: inchiesta/senza, step 1 recupero / step 2 / nessuno, Jessica/Joanie B1–B3, livelli 3 e 4 e generico, episodio con e senza scelta speciale, sera Josh/romanzo); ledger `day-36`.
- Fumo: `bimbo = max(bimbo, 2)` solo nello step 2; nel recupero dello step 1 niente finestra di Barbara.
- Palestra: rotazione dei generici a `% 4` (non cambia le varianti già viste); `palestra_bilancia` da chiamare anche nei giorni successivi; `simon_allenamento_livello = 4`.
- Inchiesta: aggiungere `inchiesta_segretario` a `inchiesta_risolutiva()` (dal 36, dopo `inchiesta_registro_ospiti`) e `inchiesta_viaggio` a `inchiesta_secondarie_disponibili()` (dal 36).
- Josh in tutte le stringhe visibili come `[nome_compagno]` (anche il «Josh?» di Joanie).
- Conteggio delle battute (soglia 120) a codice scritto.

## Risposte di Jody (Q&A del 14/12/2026)
1. Step 2 del fumo: **Corruption > 55**.
2. Livello 4: **stacco rumeno**, così com'è.
3. Terzo episodio: **nessuno vede Sara**; studio di spinning **con video**.
4. Pranzo con Joanie: **senza punti**.
5. Romanzo la sera: **Confidence +1**.
6. Bilancia: **solo «Metabolic age: 24»**.
7. Approvati colazione, «and guest», pezzo senza inchiesta. **Daniel tace; Howard c'è, con la faccenda dopo il lavoro.**
8. Titolo: **«After the Party»**.
