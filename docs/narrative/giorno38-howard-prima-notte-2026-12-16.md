# Giorno 38 · Howard · «Twenty Steps» · scheda della serata (16/12/2026)

**Stato: APPROVATA da Jody il 16/12/2026, battute comprese.**

**Origine: La struttura viene dalle decisioni già prese; le tre scelte aperte e i punteggi sono decisi da Jody il 16/12; le battute sono approvate il 16/12.** Nessun codice, CG, video o commit. Fa parte della [scheda del 38](giorno38-scheda-2026-12-15.md) (modulo F). Fonti: [decisioni.md](../decisioni.md) («Howard · Prima notte», «Step 8, il pigiama», 10/12; «Giorno 38 · Preventivo», 13/12; «Giorno 38 · Q&A», 16/12).

**Regola 0:** nessuna deroga al vademecum. Punti sorvegliati:
- **Visione §3 e §7:** Howard non tocca Sara e lo decide lui; nessuna scena intima. Sara sceglie ogni passo (camera, pigiama, sdraiarsi) e senza Complesso può fermarsi ogni volta. Col Complesso i rifiuti sono grigi, come da regola già approvata.
- **Il sonno è solo stanchezza:** in camera Howard non le offre niente da bere, e il testo dice perché lei è stanca. Nessuno deve poter pensare a un sonnifero.
- **A4:** il seno compare solo nel pensiero di Howard mentre lei dorme (chiesto da Jody, 16/12), senza descrizioni esplicite e senza contatto. **O1:** Howard 64 anni, 165 cm come Sara.
- **Scheda di Howard, G:** Sara non scopre niente; solo il giocatore vede i retroscena.

**Decisioni di Jody sulla serata:** in fondo.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `ho` Howard, `rs` retroscena.

## Chi vede cosa

| Stato di Sara | Serata |
|---|---|
| gradino della scala mancante (`howard_visite` ≤ 7) | il gradino, scene già scritte; questa scheda non serve |
| scala completa, pigiama accettato e rimasto da Howard | cena, camera, **possibile prima notte** |
| scala completa, pigiama rifiutato, Interest Howard e Corruption sopra 50 | come sopra, con la battuta di recupero |
| scala completa, pigiama a casa di Sara, o rifiutato sotto quelle soglie | **serata tranquilla**: cena e saluto |

## Punteggi (approvati da Jody, 16/12)

| Momento | Scelta | Effetto |
|---|---|---|
| Serata tranquilla, o no alla camera | — | Howard +1 |
| La radio in camera | accettare | Howard +2, Corruption +1 |
| Il pigiama | indossarlo | Howard +2, Corruption +1 |
| Il pigiama | no | nessun punto, conta per i tre rifiuti in camera |
| Sdraiarsi | accettare | Howard +1, prima notte |
| La notte e la mattina | — | nessun punto, **Suspicion +0** |

## 1. Pianerottolo · 18:45

- n "Howard's door opens while she's still looking for her keys. He's wearing an oven glove. Just the one."
- ho "I've made far too much of my mother's dish. It's only twenty steps."
- s "Which dish?"
- ho "The lasagna. Four hours. It serves six, and I've counted, and I'm not six."
- *(col Complesso)* sp "I was going to write tonight. I had the sentence and everything."
- menu, sp "Four hours. He's been cooking since before I finished lunch."
  - **«I'll get changed and come over.»**
    - ho "Come as you are. It's only me."
  - **«Not tonight, Howard.»** *(grigio col Complesso)*: Sara torna al romanzo
    - ho "No. No, of course. I'll freeze it. It freezes."

## 2. Josh esce · 19:00 *(Josh sa della cena: Jody, 16/12)*

- c "You writing?"
- s "Howard's made his mother's lasagna. For six."
- c "Poor old boy. Go on, go and be five people."
- n "He kisses her on the forehead and takes his elves down the stairs."
- sp "He didn't even ask what time I'd be back. Why would he? It's Howard."

## 3. La cena · 19:30, la cucina di Howard

Niente candele né cravatta: quella era la cena del 31. Qui è un'abitudine, ed è questo il passo avanti.

- n "No candles this time. No tie. Two plates on the kitchen table, two forks, and the radio talking to itself on the shelf."
- *(con `howard_appuntamento_2`)* sp "Last time he laid the table as if I might mark it. Tonight he's just put my plate where I sit."
- *(con `howard_appuntamento_2`)* sp "I've got a place where I sit."
- *(con `ep3_d37_tre_faccende`)* ho "You'll be sore. After yesterday. I shouldn't have asked you for the third one."
- *(con `ep3_d37_tre_faccende`)* s "I didn't mind the third one."
- *(con `ep3_d37_tre_faccende`)* ho "No. I noticed that."
- n "The lasagna is the size of a suitcase. It's also, annoyingly, the best thing she's eaten all week."
- ho "She used to say you can tell if a person's happy by the corners. Happy people fight over the corners."
- n "He has cut her a corner. He's cut himself a piece from the middle."
- s "Where's yours?"
- ho "I've got mine."
- n "She yawns in the middle of the word «delicious» and has to say it again."
- ho "When did you last have an early night?"
- s "I don't know. March?"
- *(con allenamento alle 17:45)* sp "Work, then the gym, then this. My legs have already gone home."
- *(senza)* sp "I've been tired since Sunday. I've just been too busy to notice."

### Serata tranquilla · finisce qui
- n "They wash up. He tells her about the foreman, and she's home by half past nine with a square of lasagna in foil for [nome_compagno]."
- *(con il pigiama a casa di Sara)* ho "Those pyjamas. If you're not wearing them, you could always bring them here. Silk likes company."
- *(con il pigiama a casa di Sara)* s "Goodnight, Howard."
- *(con il pigiama rifiutato)* ho "Mind the step. All twenty of them."

## 4. La radio · 21:00

- n "At nine the voice on the shelf changes. Howard puts down the tea towel as if somebody had come in."
- ho "That's the Wednesday play. I never miss the Wednesday play."
- s "On the radio? I didn't know they still did them."
- ho "Mother and I used to listen in her room. The good set's in there. This one's only for the weather."
- *(con `howard_2_camera`)* ho "You know the way. The lamp's better in there too."
- *(senza)* ho "It's only down the hall. There's nowhere to sit but the bed, I'm afraid. I never had anybody to buy a second chair for."
- menu, sp "It's a radio play. It's an old man and a radio play."
  - **«Just the first act.»** Howard +2, Corruption +1
    - s "Just the first act."
    - ho "The first act's the best one."
  - **«I should get home, Howard.»** *(grigio col Complesso)*: si passa al saluto, Howard +1
    - ho "Then I'll tell you how it ends. I'm good at endings."

## 5. La camera

- *(CG: la camera di Howard, la lampada, la radio sul comò, i due seduti sul bordo del letto)*
- n "The room is tidier than the rest of the flat. The bed is made with corners you could cut yourself on."
- n "The radio is the size of a small oven. It has a green light in it that breathes when people talk."
- n "{i}A lighthouse. A storm. A woman has come in out of the rain, and the keeper says there won't be a boat until the morning.{/i}"
- s "He's lying about the boat."
- ho "Do you think so?"
- s "He looked out of the window before he answered."
- ho "It's the radio, Sara. You can't see him look."
- s "I heard him."
- n "Howard turns the sound down a very little. He isn't smiling. He's thinking about that."

### Il pigiama
- n "She undoes the button at her waist when she thinks he isn't looking, and sits like someone with a ruler down her back."
- *(pigiama accettato)* ho "You can't be comfortable in that. You've got your own things here, you know. Second drawer."
- *(pigiama rifiutato, recupero)* ho "Your pyjamas are still here. They never went anywhere. If you've changed your mind, I'd never say a word about it."
- ho "Only so you can sit properly. I'll stay here. I'll tell you what you miss."
- menu, sp "They're silk. I've been in these trousers since seven this morning."
  - **«...Second drawer?»** Howard +2, Corruption +1, pigiama indossato
  - **«I'm all right as I am.»** *(grigio col Complesso; conta per i tre rifiuti in camera)*
    - ho "Of course you are."
    - n "She stays to the end of the first act, and he sees her to the door, and the drawer stays shut."

### Il bagno
- *(CG: Sara allo specchio del bagno col pigiama avorio, i capelli sciolti)*
- n "She changes in his bathroom, with the door locked, and folds her clothes on the edge of the bath."
- n "The silk is cold for one second, and then it isn't."
- sp "I look like somebody who lives here."
- sp "I look like somebody who's slept."

### Anche lui
- *(CG: Howard seduto sul letto in pigiama a righe abbottonato fino al collo, Sara sulla porta che ride)*
- n "When she comes back, Howard is in pyjamas too. Striped ones. Flannel. Buttoned all the way up to his chin."
- s "Howard!"
- ho "I didn't want you to feel you were the only one."
- n "She laughs so much she has to hold the door frame. He looks down at his own stripes, and then, carefully, he laughs as well."
- sp "It should be strange. It's like a school trip."
- ho "They fit you."
- s "They do."
- ho "Yes. I thought they would." *(richiama lo scontrino: il giocatore sa che non fu un errore)*

### Sdraiarsi
- n "They talk over the second act. About her book. About whether you can write a man you don't like."
- ho "You can. You only have to know what he wants."
- s "And if he won't say?"
- ho "Then he's waiting for her to ask."
- n "She rubs the back of her neck. The bed has no back to it, only a wall, and the wall is cold."
- ho "You could put your feet up. On top of the covers. That's all I mean. I've got my side and there's all of that one."
- menu, sp "Just till the end of the play. I'd like to know about the boat."
  - **«Wake me if I miss the boat.»** Howard +1, prima notte
    - s "Wake me if I miss the boat."
    - ho "I'll listen for both of us."
  - **«If I lie down, I'll be gone.»** *(grigio col Complesso; non conta per i tre rifiuti: il pigiama lo ha indossato)*
    - n "She listens to the end sitting up, changes back, and leaves the silk folded on his pillow without thinking about where she's put it."

## 6. Si addormenta · 22:10

- *(CG: dall'alto, il letto, Sara distesa sopra la coperta sul suo lato, Howard seduto dritto sull'altro, un palmo di spazio in mezzo)*
- n "She lies on her side with one hand under her cheek. There's a whole pillow between them."
- s "He's going to say it. About the boat."
- ho "Give him time."
- s "...There was always a..."
- n "She doesn't finish. It's been a very long week, and it's finally found her lying down."
- *(da qui il punto di vista non è più di Sara)*
- rs "Howard waits for the rest of the sentence. Then he understands that there isn't any."
- rs "He turns the radio down. He does it one notch at a time, so the silence won't wake her."
- *(il pensiero di Howard, chiesto da Jody il 16/12: desiderio, poi la decisione di aspettare; nessun contatto)*
- rs "The silk rises and falls. He looks at her breasts, and for once he doesn't have to look away before she notices."
- rs "He thinks about his hand there. How warm the silk would be by now. He thinks about it for a long time."
- rs "No. It's too soon."
- rs "When he does, she'll be awake. She'll know whose hand it is. He'll smile at her, and she'll smile back."
- rs "So he leaves his hand on his own knee, and only practises the smile."

### **Video V-H · circa 45 secondi, senza parole**
1. La luce verde della radio che si abbassa. Sara dorme, il respiro lento.
2. Howard, seduto sull'altro lato, si volta a guardarla. Non si muove.
3. La sua mano, ferma sul proprio ginocchio. Il palmo di spazio fra loro.
4. **La mano resta dov'è.** Lui sorride.
5. Sul comodino il telefono di Sara si illumina: «[nome_compagno]», vibra sul legno.
6. Howard lo guarda suonare fino alla fine. Poi lo gira, schermo in giù.
7. Torna a guardarla. Lo stesso sorriso. Nero.

- rs "11:52. Through the wall he can hear [nome_compagno] walking up and down with his shoes on. Then with his shoes off."
- rs "Howard gets up and sits in the chair by the window. He was lying about the chair."
- n "{b}End of Day 38.{/b}"

## 7. La mattina dopo · giovedì 39, 6:45 *(la chiama il 39)*

- *(CG: Sara si sveglia nel letto di Howard, la luce grigia, una coperta che ieri sera non c'era)*
- ho "Sara. Sara, my dear. It's morning."
- n "The ceiling has a crack in it shaped like a river. It isn't her ceiling."
- s "...What time is it?"
- ho "Quarter to seven. You'll be late for work."
- n "She sits up too fast. Silk. A blanket she doesn't remember. Howard in the doorway, dressed, with his hair combed."
- s "Oh God. Howard. I fell asleep. I fell asleep in your {i}bed{/i}."
- ho "You fell asleep on top of it. Like a cat. There's no law."
- s "Why didn't you wake me?"
- ho "I went before you did, I think. I woke up with the set still warm and a crick in my neck."
- *(CG: il telefono a faccia in giù sul comodino)*
- n "Her phone is on the bedside table, face down. She never leaves it face down."
- n "{i}[nome_compagno], 11:44 p.m.: Home! The mountain was a trap. Still at Howard's? x{/i}"
- n "{i}Missed call, 11:52 p.m. Missed call, 12:05 a.m.{/i}"
- n "{i}[nome_compagno], 12:07 a.m.: You've fallen asleep on his sofa haven't you. Night. Save me a corner x{/i}"
- sp "He rang twice. I didn't hear it once."
- ho "Was that him? I'd have answered if I'd heard it. I'd have told him you were safe."
- n "He looks so sorry about it that she ends up patting his arm."
- s "It's fine. He's not cross. He wants a corner."
- s "How did it end? The play."
- ho "She stayed."
- n "Sara smiles at that, and goes to find her clothes."
- rs "The boat came at dawn. It had been tied up there the whole night. She was gone before the keeper woke."
- rs "He didn't care for that ending."

**A casa, 7:00**
- c "There she is. Did he snore?"
- s "I don't know. I was asleep before him. I think."
- c "I nearly knocked. Then I thought, he'll be in his vest, and I'll never be able to unsee it."
- c "He must've been made up. Somebody in the flat for once."
- n "[nome_compagno] opens the foil and eats the corner standing up, cold, with his eyes closed."
- sp "I didn't mention the pyjamas. He didn't ask."
- sp "They're back in the second drawer. I folded them myself."

*(Nessuna bugia di Sara: tace il pigiama, non nega niente. [nome_compagno] non sospetta nulla, Suspicion +0.)*

## Immagini e filmati

| | Cosa | |
|---|---|---|
| H1 | Pianerottolo: Howard con un solo guanto da forno | nuova |
| H2 | La cucina: due piatti, la lasagna enorme | nuova |
| H3 | La camera: lampada, radio con la luce verde, i due seduti sul bordo | nuova; riferimento `d31_o4c_camera` |
| H4 | Sara allo specchio col pigiama avorio | nuova; riferimento `howard_pigiama_02_misura` |
| H5 | Howard in flanella a righe, Sara che ride sulla porta | nuova; per il pigiama indossato, riferimento `riferimenti/scene/giorno32/howard_pigiama_indossato_riserva.webp` (ricontrollare la trasparenza della seta) |
| H6 | Dall'alto: lei addormentata, lui seduto, lo spazio in mezzo | nuova |
| V-H | La notte, ~45 s | filmato |
| H7 | Il risveglio, la coperta | nuova |
| H8 | Il telefono a faccia in giù | nuova |
| H9 | Josh che mangia l'angolo freddo | nuova |

## Per il codice (quando Jody darà il via)

- Modulo a parte, in `game/percorsi/`, senza data dove possibile. Flag: `sara_pigiama_indossato` (nuovo, vero quando lo indossa, anche se poi torna a casa), `ep3_d38_notte_howard`, `ep3_d38_howard_serata`; contatore nuovo dei rifiuti in camera (solo i no al pigiama; un sì lo azzera).
- Con il pigiama rifiutato e poi indossato: `howard_pigiama` = "howard" e `sara_pigiama` vera.
- La prima notte salta rientro, telefono e controllo delle 23:30. Se Sara torna a casa: alle 21:30 circa dopo la cena; entro le 22:45 dopo la camera. Mai oltre le 23:30.
- Il pigiama resta **da Howard**. La mattina Sara torna a casa con i vestiti del giorno prima.
- Se Sara ha il libro di Magnus con sé, resta in borsa: nessuna lettura quella sera.

## Decisioni di Jody (16/12/2026)

1. **Josh sa che Sara va a cena da Howard:** glielo dice lei mentre lui esce. Eccezione, solo per questa uscita, alla regola dei mercoledì («a Josh non lo dice»): **niente Corruption +1 né segreto nel Diario** per l'uscita.
2. **Howard la sveglia perché è Sara a far tardi al lavoro.** Corregge la decisione del 10/12 («deve andare al lavoro»): Howard è in pensione.
3. **Punteggi** della tabella: fino a Howard +5 e Corruption +2 nella serata completa, Suspicion +0.

4. **Battute approvate**, compresi il pensiero di Howard mentre lei dorme (chiesto da Jody) e il silenzio di Sara sul pigiama la mattina dopo.
