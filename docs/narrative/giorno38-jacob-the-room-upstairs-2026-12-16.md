# Giorno 38 · Jacob · «The Room Upstairs» · scheda della serata (16/12/2026)

**Stato: APPROVATA da Jody il 16/12/2026, battute e punteggi compresi.** La struttura viene dal Preventivo del 13/12 e dal Q&A del 16/12 ([decisioni.md](../decisioni.md)). Nessun codice, CG, video o commit. Fa parte della [scheda del 38](giorno38-scheda-2026-12-15.md) (modulo E). È il **quarto** incontro: lo vede solo chi ha vissuto il terzo («Eleven Minutes»); gli altri recuperano il prossimo mancante, già scritto.

**Regola 0:** nessuna deroga al vademecum. Punti sorvegliati:
- **A5:** Sara lo ha lasciato perché la tradiva. Niente lo riscrive: il quaderno chiuso è **una** cosa in cui non ha mentito, non un'assoluzione.
- **Scheda di Jacob:** è paziente per strategia e **continua a vedere altre donne di nascosto**. Sara non lo scopre stasera; il giocatore lo intuisce dal retroscena.
- **A4:** nessuna descrizione nuova del seno.
- **Visione §8:** il confronto con Josh è una domanda di Sara, non una condanna.
- **Romanzo:** Sara lo ha cominciato quando stava già con Josh. Il quaderno è **più vecchio**: appunti e frasi sentite, non il romanzo.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `jacob` Jacob, `rs` retroscena.

## Punteggi

| Scelta | Effetto |
|---|---|
| Leggergli la prima pagina | Jacob +2 |
| Metterlo in borsa senza aprirlo davanti a lui | Jacob +1, Confidence +1 |
| Lasciarlo nella scatola | nessun effetto |
| Ballare | Jacob +1 |
| Ricambiare il bacio | Jacob +3, Corruption +2 |
| Ritrarsi | nessun effetto, lui non insiste |
| Scrivergli per prima dal taxi | Jacob +1 |
| Mettere via il telefono | Confidence +1 |

Massimo Jacob **+7**. L'uscita è **segreta**: Corruption +1 e un segreto, come ogni mercoledì. **Dopo il bacio Sara rientra tardi:** Suspicion +2.

## 1. Le scale · 20:20

- *(CG: il locale chiuso, le sedie sui tavoli, il jukebox acceso; Jacob su una scala stretta dietro il bancone, una mano sul corrimano)*
- n "The chairs are up on the tables again. The jukebox is on, down in its corner, not playing anything. He walks her past the bar, and past the door to the pool table, to another door. She'd taken it for a cupboard."
- s "There's an upstairs."
- jacob "There's always been an upstairs. You never asked."
- s "I've been here twice."
- jacob "And you never asked twice."
- n "The stairs are narrow. He has to turn his shoulders a little to get up them."

## 2. La stanza

- *(CG: una stanza spoglia, una finestra sui binari della stazione, una sedia sola, una lampada per terra, una scatola chiusa col nastro)*
- n "It's just a room. There's a window that looks over the station, and a lamp on the floor, and one chair. There isn't anything on the walls. It's the only place she's ever seen him in that isn't trying."
- jacob "I lived up here the first winter. Before there was any money."
- s "Where did you sleep?"
- jacob "Badly."
- *(retroscena)* rs "There was a hairbrush on the windowsill this morning. It isn't his, and it isn't Sara's. It's in the glove compartment of his car."
- n "There's a cardboard box in the middle of the floor, with tape on it that's gone brown. On the side, in marker, he's written one letter. {i}S.{/i}"
- s "What's that?"
- jacob "You packed in eleven minutes. You missed some things."
- *(con `jacob_3_creduto`)* jacob "You said you believed me, at that door. I thought I ought to bring some evidence."
- *(con `jacob_3_meta`)* jacob "You told me I'd only said half of it. This is something I {i}didn't{/i} do. I thought it might count."

## 3. La scatola

- n "She kneels down. The tape gives up without a fight."
- n "A hairdryer. One flip-flop. A mug with a chip in it. A big straw hat, squashed flat. She puts the hat on, because it's there, and he looks out of the window for a moment."
- n "And underneath everything there's a notebook."
- *(CG: il quaderno fra le mani di Sara, la copertina blu consumata, un elastico; l'etichetta non leggibile nell'immagine, il testo lo dice la riga)*
- n "Blue, with a bent corner. There's an elastic band round it. On the label, in her own handwriting, underlined three times: {i}PRIVATE. JACOB, THIS MEANS YOU.{/i}"
- n "The laugh gets out before she can stop it. It's the loud one."
- s "Oh, my God. I'd forgotten I was so {i}bossy{/i}."
- jacob "I never read it."
- n "She stops laughing."
- s "Jacob."
- jacob "I never read it."
- s "You've had it for four years."
- jacob "I read the cover. The cover was very clear."
- n "She looks at the elastic. She puts one finger under it, to take it off, and it doesn't stretch. It just breaks, in three places at once, and drops into her lap in bits, like something that's been dead for years."
- n "It's left a pale line in the blue, all the way round. Nobody's moved it. Not once."
- *(silenzio; si sente un treno)*
- sp "He isn't lying."
- sp "«You know who never once looked in your notebook?» I thought she was just being Joanie."
- s "Why not?"
- jacob "I wanted to. Some nights I really wanted to."
- s "So why {i}didn't{/i} you?"
- n "He thinks about it. He doesn't seem to have the answer ready, and he's a man who always has the answer ready."
- jacob "I'd lied to you about everything else. I thought I'd leave you one."
- sp "[nome_compagno] is the kindest man I know, and he sat down and read mine."
- sp "Jacob lied to me for years. And he didn't."
- sp "I don't know where to put that. There isn't a drawer for it."
- menu, sp "Four years, and it still smells of sun cream."
  - **Read him the first page.** Jacob +2, `sara_quaderno`
    - n "She sits down on the floor in the squashed hat, and opens it. There's sand in the middle. It runs out over her knees."
    - s "«Things people said on the beach today. One. 'I'm not shouting, Derek, I'm {i}telling{/i} you.'»"
    - jacob "I remember Derek."
    - s "«Two. 'You can't get sunburnt on a Tuesday.' That was Jacob. He's lying here like a lobster.»"
    - n "He puts his hand over his eyes. His shoulders are shaking."
    - s "«Three. One day I'm going to write about a woman who doesn't say sorry.»"
    - n "Neither of them says anything. She reads it again, to herself this time."
    - sp "I've been looking for that sentence for weeks. I'd already written it. I was twenty-two, and I had sand in my ears."
  - **Put it in your bag.** Jacob +1, Confidence +1, `sara_quaderno`
    - n "She doesn't open it. She puts it in her bag, and does up the zip, and keeps her hand on the zip."
    - s "I'll let you know if it's any good."
    - jacob "I'd like that."
    - s "I didn't say I'd tell you what's {i}in{/i} it."
    - n "He holds up both hands. But he's smiling. She's just put the label back on."
  - **Leave it in the box.** Nessun effetto
    - n "She puts it back, under the hat, and folds the cardboard over."
    - s "She can stay here. I'm not sure I'm ready for her."
    - jacob "I'll get her a new elastic."

## 4. Il ballo

- n "He goes out to the top of the stairs. She hears him go down, and then a coin, and then nothing, and then him coming up again two at a time."
- n "The music gets there just after he does. It comes up through the floorboards. It only knows the one song."
- jacob "It's better from up here. You can't hear the crack."
- n "He doesn't hold his hand out. He just stands in the middle of an empty room, and waits to see."
- menu, sp "It's a terrible song. It's always been a terrible song."
  - **Dance with him.** Jacob +1
    - n "She crosses the floor. It takes four steps. She counts them."
    - jacob "You can have my shoes."
    - s "I don't need your shoes."
    - s "And I'm leading."
    - jacob "You always led. I just used to stand where you were going."
    - *(CG: Sara e Jacob che ballano nella stanza vuota, le ombre lunghe della lampada a terra, un treno illuminato nella finestra)*
    - n "She takes him round the lamp, and round the chair, and round the box. He's very big, and he goes wherever she puts him. Their shadows go right up the wall and bend over onto the ceiling."
    - n "A train comes in. All its windows slide across his face, one by one."
  - **«I've got a bus to catch.»** Nessun effetto
    - jacob "There's a better one at ten."
    - s "There's a good one at half past nine."
    - n "He sees her down to the street. The song's still going, behind them, for nobody."
    - → §6, rientro in tempo

### Sotto soglia *(Interest Jacob sotto 50 o Corruption sotto 25)*
- n "The song finishes. They hear the arm lift, down there, and click back into its cradle. She's still got hold of his hand. She gives it back to him, like a coat."
- s "Goodnight, Jacob."
- jacob "Goodnight, boss."
- → §6

### In soglia *(Interest Jacob ≥ 50 e Corruption ≥ 25)* → §5

## 5. Il bacio · Jacob +3, Corruption +2

- n "The song finishes. They hear the arm lift, down there, and click back into its cradle. Neither of them has let go."
- *(con `jacob_1_rivalutato`)* sp "Tallest thing in any room. And I always found my way back. I was the one who called him that."
- jacob "I'm going to do something you'll be cross about."
- s "Then don't."
- jacob "You're still leading."
- n "It's true. Her hand's on the back of his neck. She doesn't know how long it's been there."
- n "He bends down. It's a long way. He goes slowly enough for anybody to say anything."
- menu, sp "I know what comes next. I know exactly what it tastes like. That's what's so frightening."
  - **Kiss him back.**
    - *(**video V-J1, circa 45 s**, senza sonoro: la stanza spoglia, la lampada a terra, le due ombre enormi sul soffitto che si avvicinano prima di loro; lui che si china, lei sulle punte; il bacio, profondo e conosciuto; la mano di lei che si chiude sulla sua giacca, il sorriso di Sara contro la bocca di lui; un treno che illumina tutto, e nella luce gli occhi di lei che si aprono; nessuno si spoglia)*
    - n "It isn't like a first kiss. It's like going into a house you used to live in, in the dark, and not bumping into anything."
    - n "Her body doesn't ask her. It goes straight to where everything is. She's up on her toes, and she's smiling, she can feel that she's smiling, and she's twenty-two, and it's August."
    - n "Then the train comes in, and the whole room lights up, and she opens her eyes, and she's twenty-seven."
    - *(**lei si stacca sempre**)*
    - s "No. No, no. Wait."
    - n "He lets go at once. He takes a step back, and then another one, so that she's got the whole middle of the room to herself."
    - jacob "All right."
    - s "I've got somebody at home."
    - jacob "I know you have."
    - s "I've never... I don't {i}do{/i} this. You did this."
    - n "It's out before she's looked at it. He takes it without moving."
    - *(con `bacio_daniel`)* n "And then she hears what she's just said. She thinks of another mouth, and she has to look at the floor."
    - *(con `bacio_daniel`)* sp "I do, though. I do do this."
    - jacob "I did. You're better at stopping than I ever was."
    - jacob "I'll get you a taxi. I'm not going to ring you, Sara. If there's a next time, you'll have to say so."
    - sp "It's the nicest thing he could have said. It's also the cleverest. I can see both, and it doesn't help."
  - **Turn your face away.** Nessun effetto
    - n "It lands on her cheek, near the ear. He leaves it there for a second, as if that had been the plan."
    - jacob "There. You can tell people I was a gentleman."
    - s "Nobody would believe me."
    - → §6

## 6. Il ritorno

**Senza bacio · a casa alle 22:50:** rientro comune, in tempo. Una riga:
- *(con il quaderno in borsa)* sp "There's sand in my bag. I'll have to think of something to say about the sand."
- *(quaderno lasciato lì)* sp "She's still up there, in the box. Bossy. Underlined three times. I hope he does get her an elastic."

**Dopo il bacio: il taxi e la finestra**
- *(CG: l'interno del taxi di notte; oltre il vetro, sul marciapiede, Josh che cammina verso casa con la borsa dei dadi, di buonumore, senza vederla)*
- n "They're nearly at the corner when she sees him. He's walking home on the other side of the road with the dice bag over his shoulder, and his lips are moving. He's doing the voices."
- n "He looks at the taxi, the way you look at a taxi. He can't see in. He gives the driver a little nod, because he always does."
- "Driver" "This one here, is it?"
- s "No. Sorry. Could you... go round the block? Just once."
- n "They go round the block. When they come back, the light's on upstairs. She watches [nome_compagno]'s shadow take its coat off, and hang it up, and miss the hook, and pick it up again."
- "Driver" "Take your time, love. It's your money."
- n "Her phone's in her hand. Jacob hasn't written. He said he wouldn't. The little box is empty, and the cursor's blinking in it, and the meter's going round."
- menu, sp "If there's a next time, I'd have to say so. He's up there looking for the other slipper."
  - **Write to Jacob.** Jacob +1, `ep3_d38_jacob_scrive_lei`
    - *(Sara)* "I was leading."
    - n "She presses send. Then she pays, and counts out the coins very carefully, so that her hands have got something to do."
    - jacob *(messaggio)* "you were"
    - sp "Two words. He hasn't even used a capital letter. I'm standing in the street, and I'm smiling at a lamppost."
  - **Put the phone away.** Confidence +1
    - n "She turns it over on her knee. She waits until the shadow's found its slipper. Then she pays, and gets out."
    - sp "I could have. I know I could have. I'd like to know which of those two things is the one I'm proud of."

**A casa · 23:45** *(tardi: Suspicion +2, con le scuse già scritte per il 31)*
- *(CG: Sara sulla porta, la mano sulla borsa; Josh in pantofole che le sorride)*
- c "There you are! I only just got in."
- sp "I know. I watched you."
- *(scusa a scelta, come il 31)*
- *(con il quaderno in borsa)* n "Later, when he's asleep, she gets the notebook out of her bag and looks for somewhere to put it. Not the desk. He'd never look. That isn't it. She puts it behind the winter jumpers, and stands there with her hand flat on the wool."
- *(con il quaderno in borsa)* sp "PRIVATE. I haven't got a label for this one. I don't know whose name I'd put."
- *(senza quaderno)* sp "He lets me lead. He stops when I say. He said he wouldn't ring. Four years ago I'd have given anything for that man."
- n "{b}End of Day 38.{/b}"

## Immagini e filmati

| | Cosa | |
|---|---|---|
| K1 | Il locale chiuso, la scala dietro il bancone | nuova; riferimento del locale già in gioco |
| K2 | La stanza spoglia, la finestra sui binari, la scatola | nuova |
| K3 | Sara in ginocchio col cappello di paglia schiacciato | nuova |
| K4 | Il quaderno, l'elastico spezzato | nuova, dettaglio |
| K5 | Il ballo, le ombre sul soffitto | nuova |
| V-J1 | Il primo bacio, ~45 s | filmato |
| K6 | Dal taxi: Josh sul marciapiede | nuova |
| K7 | La finestra accesa, l'ombra di Josh | nuova |
| K8 | A casa, la mano sulla borsa | nuova |

## Per il codice (quando Jody darà il via)

- Nuovo label `jacob_incontro_4` in `percorsi/jacob_incontri.rpy`, **modulare** come gli altri: nessun riferimento al mercoledì o al D&D dentro l'incontro. Taxi, finestra e rientro li gestisce il giorno.
- Flag: `jacob_incontro_4`, `sara_quaderno` (permanente: il quaderno è in casa), `jacob_4_letto`, `bacio_jacob` (permanente), `ep3_d38_jacob_scrive_lei`.
- Soglie del bacio lette **dopo** il quaderno e il ballo. Chi non balla non arriva al bacio.
- Dopo il bacio Jacob **non prende iniziative** finché Sara non scrive: da coordinare con le sue chat. Chi mette via il telefono può scrivergli nei giorni dopo.
- Il richiamo a Joanie del 19 vale per tutti: «You know who never once looked in your notebook?» lo dice sempre.
- Mark e Howard che parlano di averla vista: regole comuni del 31.

## Decisioni di Jody (16/12/2026)

1. **Il quaderno torna a casa** con chi lo prende, nascosto dietro i maglioni: Josh potrà trovarlo o no nei giorni dopo.
2. **Josh visto dal taxi** resta: dopo il bacio Sara arriva dopo di lui, Suspicion +2.
3. **La spazzola** resta, solo nel retroscena.
4. **Battute e punteggi approvati.**
