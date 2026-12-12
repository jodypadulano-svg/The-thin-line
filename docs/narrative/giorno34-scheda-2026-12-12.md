# Giorno 34 · sabato · «Dress Rehearsal» · scheda (12/12/2026)

**Stato: scaletta e regole approvate da Jody nel Q&A del 12/12 ([decisioni.md](../decisioni.md), voce «Giorno 34 · Q&A sulla giornata»). Battute approvate da Jody il 12/12, comprese le voci **[PROPOSTA]**.** Nessun codice.

**Regola 0:** nessuna deroga al vademecum. Punti sorvegliati: A4 (il seno di Sara e gli sguardi), G2 (Joanie si accende), F2 (Josh davanti a Daniel), visione §6 (il corpo come scelta, non come obbligo). Nessuna parte intima (regole di lavoro §7).

**Abiti:**
- giorno: **[PROPOSTA]** maglione morbido e jeans del sabato 27, con il cappotto marrone col cinturino del 32;
- gala: azzurro sobrio o nero audace (`riferimenti/scene/giorno34/`);
- sera: **[PROPOSTA]** l'abito blu notte del 31 senza i tacchi alti, se Sara ce l'ha (`ep3_d31_abito_blu`); altrimenti il maglione con una gonna.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `ch` Joanie, `ho` Howard, `dr` Darius, `rs` retroscena.

**Punteggi della giornata**
| Momento | Scelta | Effetto |
|---|---|---|
| Boutique | abito nero | Corruption +1 |
| Boutique | abito azzurro | — |
| Howard, step 8 | entrare, abito azzurro | Howard +2 |
| Howard, step 8 | entrare, abito nero (video) | Howard +3, Corruption +1 |
| Howard, step 8 sotto soglia | «I'm tired, Howard.» | — |
| Howard, altri gradini | entrare | Howard +2 (come al 32) |
| Darius | aprirsi | Darius +2 |
| Darius | restare sul vago | — |
| Sera | a casa, tenerezza | Josh +2 |
| Sera | passeggiata | Josh +1 |

## 1. Mattina · 9:00

- n "Saturday. [nome_compagno] is in the kitchen whistling something he doesn't know the end of. It's the second morning running."

### Corruption > 50: chiama Sara
- n "Sara has the phone in her hand before she's decided to call. She decides on the second ring."
- s "I need a dress. For tomorrow. And I need somebody who'll tell me the truth about it."
- ch "Finally."
- s "Finally what?"
- ch "Finally you've asked me for something I'm actually good at. Ten thirty. Wear shoes you can take off quickly."

### Corruption ≤ 50: chiama Joanie
- ch "I've got nothing to wear and I've decided it's your problem."
- s "I've got a party tomorrow. Magnus's. I was going to wear the green one again."
- ch "Again? Sara. Then it's both our problems. Ten thirty, by the arcade."

## 2. La boutique · 10:30

- n "The shop has no prices in the window, which Joanie says is the first good sign."
- n "The assistant looks at Sara, then looks again a little lower, and then goes and fetches two dresses without being asked."

### Il messaggio della sera prima (solo con `paul_abilitato`)
- s "Last night. «I did it.» Did what?"
- ch "I said don't ask."
- s "You put a kiss at the end. You never put a kiss."
- ch "I'm a changed woman. Hold this."
- n "She hands Sara a bag, a scarf and a coffee, and disappears into a changing room to try on something she has no intention of buying."
- sp "She's never changed the subject that fast. Not even when she's lying."

### Il camerino
- n "Two dresses on two hooks. One is the colour of a winter sky. The other one is black and mostly isn't there."
- *(CG: Sara nell'azzurro davanti allo specchio)*
- n "The blue one fits as if somebody had measured her and been polite about it."
- ch "It's lovely. You look like the nicest person in the room."
- s "Is that bad?"
- ch "It's not bad. It's a choice."
- *(CG: Sara nel nero, di tre quarti, la schiena nuda nello specchio)*
- n "The black one doesn't have a neckline to worry about. It has everything else."
- n "There's a slit up each side to the hip. When she turns, the mirror catches her bare back and she makes a sound she didn't plan."
- ch "Oh. Oh, they're going to have to sit down."
- s "Who?"
- ch "Anyone."
- n "Joanie's cheeks are pink. She's standing very still, the way she does when something's important."

**Se Joanie sa del bacio (`ep3_d32_joanie_bacio`):**
- n "Joanie lifts her phone. The shutter clicks before Sara can stop her."
- ch "For someone who isn't [nome_compagno]?"
- menu, sp "She's grinning like it's her birthday."
  - **Laugh.** *(nessun effetto)*
    - s "Delete it. Then send it to me."
    - ch "I'll do one of those things."
  - **Shut her up.** *(nessun effetto)*
    - s "Joanie. Don't."
    - ch "Fine. Fine! It's deleted. It's mostly deleted."

**La scelta:**
- sp "Everyone's going to look. They always look. For once I'd like to decide what they see."
- menu
  - **The blue one.** *(nessun effetto; `abito_gala = "azzurro"`)*
    - s "The blue one. I want to be able to eat a canapé."
    - ch "Coward. A beautiful coward."
    - n "Sara pays more than she has ever paid for anything she can't sit in a café in. She doesn't regret it once on the way to the till."
  - **The black one.** Corruption +1, `abito_gala = "nero"`
    - s "The black one."
    - n "Joanie doesn't say anything at all. That's how Sara knows it's the right one."
    - n "At the till she doesn't look at the number. She looks at the bag."
    - sp "I've never bought anything just to be looked at. I think I just did."

### Joanie compra per sé (solo con Corruption ≤ 50) [PROPOSTA]
- n "Joanie buys nothing. She came out to buy nothing, and she says it's the best kind of shopping."

## 3. Il pianerottolo · 13:00

- n "Twenty steps, two bags with string handles, and Howard's door is open before she reaches the top."

### Pigiama non ancora fatto (`howard_visite` < 7)
Come al 32: battuta della porta per il prossimo gradino mancante (tazze, lampadina, ragù, tende, album, pigiama), «Go in.» Howard +2 e gradino, «Not today, Howard.» (`rifiuto_howard`, mai con la Crocerossina).
- ho "You've been shopping. String handles. That's a proper shop."

### Step 8 · l'abito (`howard_visite` ≥ 7)
- ho "You've been shopping. String handles. That's a proper shop."
- s "Joanie dragged me. It's for tomorrow. There's a party."
- ho "Show me."
- s "Howard, it's a dress. It's in a bag."
- ho "Then take it out of the bag. Go on. Come in and show me how it looks on you."
- ho "My mother had one good dress. I used to do the zip up for her, for weddings. Nobody's dressed up in that flat since." **[PROPOSTA]**

**Con la Crocerossina o con Interest Howard > 45:**
- n "Sara doesn't even think about it. It's Howard. Of course she'll show him."

**Altrimenti:**
- menu, sp "[nome_compagno] hasn't even seen it yet."
  - **Go in.**
  - **«I'm tired, Howard.»** *(nessun effetto; il gradino resta da fare)*
    - s "I'm tired, Howard. You'll see it another time."
    - ho "Another time. I'll hold you to it. I hold people to things."

**Dentro:**
- n "She changes in his bathroom, under the bulb she put in for him. It still works. He mentions it every time."

**Abito azzurro:** Howard +2, `ep3_d34_howard_abito`
- *(CG: Sara nell'azzurro in mezzo al soggiorno di Howard; lui in poltrona con le mani sulle ginocchia)*
- ho "Like the films on a Sunday afternoon. The ones where the girl comes down the stairs."
- s "There aren't any stairs, Howard."
- ho "There are in my head."
- n "He makes her turn round once. Then he asks for a second turn, slowly, so he can see the sleeves."
- sp "[nome_compagno] hasn't even seen it yet. Howard has. That's a funny thing to think."

**Abito nero:** Howard +3, Corruption +1, `ep3_d34_howard_abito`
- *(video: Sara attraversa il soggiorno di Howard nell'abito nero, gli spacchi che si aprono a ogni passo; Howard in poltrona non le stacca gli occhi dal seno; senza dialoghi)*
- n "She walks the length of his front room and back. It's eight steps. It feels like more."
- n "Howard doesn't say anything for a long time. His eyes don't go to the slits. They go somewhere higher and stay there."
- ho "Well. Well, now."
- sp "He's looking at me the way the assistant did. Only he doesn't look away."
- n "She ought to mind. She notices that she's waiting to mind, and that it isn't coming."
- *(con la Crocerossina)* ho "Once more. For an old man." · n "She does it once more."

**Uscita:**
- n "She changes back, folds the dress into its tissue the way the shop did, and lets herself out. Howard holds the door as if it were a car."
- *(retroscena)* rs "Howard sits in the chair for a long time after she's gone. Then he goes into the bathroom and stands under the bulb."

## 4. Casa · 13:30

- c "What did you get?"
- s "You'll see it tomorrow."
- c "Is it nice?"
- s "It's a dress, love. It's for tomorrow."
- n "He smiles as if she's said something lovely. He's got a secret too. He's terrible at secrets. He keeps checking his pocket."

## 5. Pomeriggio · 16:00 · Darius

- n "Darius brings beer and a bag of the expensive crisps, and kicks his trainers off in the hall as if he lived here at weekends."
- dr "Is it tonight? The thing?"
- c "Shh. What thing? There's no thing."
- n "[nome_compagno]'s phone rings on the coffee table. The screen says DANIEL."
- c "On a Saturday."
- n "He picks it up as if it might be hot. He's already standing up straight."
- c "Daniel. Yes. No, it's no trouble. Give me one second."
- n "He takes it into the bedroom and closes the door. The voice that comes through it isn't one Sara hears at home."
- dr "Half an hour. He'll come out apologising to the furniture."
- sp "Darius knows him better than anyone. It's a strange thing to be reminded of."

**Con le pagine (`ep2_d24_darius_pagine`):**
- dr "So. Two women, and one of them is her. Have you written her yet?"
- *(con `ep3_d31_darius_ha_ragione`)* s "You were right. That's the annoying part."
- *(con `ep3_d31_darius_sbaglia`)* s "You were wrong. I keep writing to prove it."
- dr "And?"

**Senza le pagine:**
- dr "[nome_compagno] says there's a door. He says it like it's a door in a house. Is it?"
- s "It's a door in a woman."
- dr "That's better than his version."

- menu, sp "Nobody asks about the book. Not like this. Not as if it's real."
  - **Open up.** Darius +2, `ep3_d34_darius_aperta`
    - s "I've started giving her things I want. I don't decide to. I just read it back and they're there."
    - dr "That's not a problem. That's the book working."
    - s "It feels like a problem."
    - dr "Only if you've got something to hide from yourself. Have you?"
    - n "Sara laughs, and doesn't answer, and he lets her not answer. That's the nicest thing he's done all day."
  - **Keep it vague.** *(nessun effetto)*
    - s "It's about a woman and a door. That's honestly all I know."
    - dr "Liar. Fine. Keep it. I'll read it when it's a book."
- n "The bedroom door opens."
- c "Sorry. Sorry. He needed a number. He needed it now."
- n "Darius looks at Sara for one second longer than he needs to. Then he hands [nome_compagno] a beer."

## 6. Sera · 19:00 · il reading

- c "Put something nice on. Not tomorrow's. Something for tonight."
- n "He's holding two tickets as though they're both his first."
- *(CG: la libreria piena, sedie pieghevoli, l'autrice al leggio)*
- n "{i}Imogen Vale reads from The Winter Lodger. Halloway & Daughters, 7:30.{/i} **[PROPOSTA: autrice, libro e libreria inventati]**"
- s "You hate readings. You said they're church for people who own scarves."
- c "I do hate them. You don't."
- n "Imogen Vale is smaller than her photograph and reads the second chapter as if it were a letter she'd been meaning to send. Sara knows half of it by heart."
- n "She lent [nome_compagno] the first Imogen Vale when they were children. He never gave it back. He's still got it. He's brought it."
- *(CG: Josh in coda alla firma, la vecchia copia sciupata in mano)*
- c "Could you sign it to Sara? It's hers. I've had it a long time."
- n "Imogen Vale looks at the cover, then at [nome_compagno], then at Sara, and writes for longer than she's written for anyone else."
- n "{i}For Sara, whose turn it is next.{/i}"
- sp "He doesn't know I've stopped telling him about the book. He just knew I'd want this."
- *(cena semplice in trattoria: carbonara)*
- n "Afterwards there's carbonara at the place with the paper tablecloths. [nome_compagno] draws the bookshop on his with a biro. It's a terrible drawing. She keeps it."
- menu, sp "It's still early. It feels like a long time since I had him to myself."
  - **Go home.** Josh +2
    - s "Take me home."
    - *(CG: il letto, la lampada, Sara e Josh abbracciati, il libro firmato sul comodino)*
    - n "They don't do anything but lie there. He talks about the reading as if he'd liked it, which he didn't, and she lets him."
    - n "She falls asleep first, with her head on his shoulder. It's an old habit. She'd forgotten it was one."
  - **Walk for a bit.** Josh +1
    - s "Let's walk. I'm not ready for it to end."
    - n "They walk the long way, by the river, arguing about the ending of a book neither of them has finished. She wins. He lets her."

## 7. Notte

**Telefono:** 22:45–23:30 dopo la passeggiata; 23:15–23:45 dopo «Go home» **[PROPOSTA]**. «End of Day 34.»

**Chat automatica con Josh:** nessuna; Josh è con lei tutto il giorno, come nelle domeniche vuote **[PROPOSTA]**.

## Immagini

| | CG | Note |
|---|---|---|
| riuso | `d27_a1_pensierosa` (mattina), `d32_howard_porta`, gradini di Howard 1–7, telefono | |
| A1 | Sara al telefono in cucina, Josh che fischietta dietro | mattina |
| B1 | Boutique: Joanie e Sara davanti ai due abiti appesi, la commessa | |
| B2 | Sara nell'abito azzurro allo specchio del camerino, Joanie dietro | riferimento azzurro |
| B3 | Sara nell'abito nero di tre quarti, la schiena nuda nello specchio, Joanie col telefono | riferimento nero |
| H1 | Il soggiorno di Howard: Sara nell'azzurro, Howard in poltrona | step 8 |
| V1 | **Video:** Sara sfila nell'abito nero, Howard non le stacca gli occhi dal seno | step 8, ~8–10 s |
| D1 | Il soggiorno: Darius sul divano con la birra, Josh in piedi col telefono | |
| D2 | Sara e Darius soli, lui a gambe incrociate sul tappeto | |
| E1 | La libreria: il reading | |
| E2 | Josh alla firma con la vecchia copia | |
| E3 | Sara e Josh a letto abbracciati, il libro sul comodino | «Go home» |
| E4 | Sara e Josh sul lungofiume di sera | passeggiata |

| B4 | Alla cassa: la commessa avvolge l'abito, Sara guarda la busta, Joanie al banco | aggiunta 12/12 |
| H0 | Il bagno di Howard, la lampadina, l'abito appeso alla porta | aggiunta 12/12 |
| H3 | Howard tiene la porta a Sara che esce | aggiunta 12/12 |
| H4 | Retroscena: Howard solo in poltrona | aggiunta 12/12 |
| C1 | Ingresso: Josh si tocca la tasca, Sara con la busta dietro la schiena | aggiunta 12/12 |
| D3 | Josh esce dalla camera, Darius gli porge la birra | aggiunta 12/12 |
| E0 | I due biglietti, Sara si infila le ballerine | aggiunta 12/12 |
| E5 | Trattoria: Josh disegna la libreria sulla tovaglia | aggiunta 12/12 |

Totale: **19 CG nuove e un video** (11 + 8 aggiunte il 12/12 per i tratti di testo senza immagine). Personaggi nuovi senza foglio, nati nella CG: la commessa, Imogen Vale.

## Alla scrittura del codice
- Nuova variabile `abito_gala` (`"azzurro"` / `"nero"`), letta il 35 e dallo step 8 recuperato dopo il 34.
- Howard: riusare il blocco del 32 (`ep3_d32_howard`) per i gradini 1–7; lo step 8 va in un modulo senza data (per esempio `percorsi/howard_abito.rpy`), con l'introduzione del 34 e quella alternativa per i giorni successivi («Howard le chiede di mostrargli un abito elegante», decisione del 09/12). Soglia: `valore_interest("howard") > 45` oppure `complesso_crocerossina`.
- Telefonata di Daniel a Josh: solo retroscena di I14, nessun effetto.
- `ep3_inizio` chiama `ep3_d34`; `debug_d34`; test `giorno34`; ledger `day-34`.
- Conteggio delle 120 battute sul file Ren'Py, quando esisterà.
