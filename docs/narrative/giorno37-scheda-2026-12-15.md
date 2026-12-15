# Giorno 37 · martedì · «Table for Two» **[PROPOSTA di titolo]** · scheda (15/12/2026)

**Stato: struttura dalla pianificazione dell'11/12 ([decisioni.md](../decisioni.md), «Giorni 36–37 · Pianificazione approvata», sezione «Martedì 37»), dall'integrazione del 14/12 sul pranzo con Hugo e dal Q&A di Jody del 15/12 (voce «Giorno 37 · Q&A sulla giornata»). Battute approvate da Jody il 15/12, comprese le voci [PROPOSTA] e la nota sul segretario solo il lunedì.** Nessun codice, CG, video o test prima del via di Jody.

**Regola 0:** nessuna deroga al vademecum proposta. Punti sorvegliati: **A6** (al pranzo, obbedendo, Sara esegue e dice esattamente «Yes, Hugo.»), **A3** (le ambizioni di Sara sono la scrittura), **A4** (nessuna descrizione nuova del seno; il video di Hugo inquadra occhi e labbra), **F1/F2** (Josh 27 anni; Darius non è un rivale ai suoi occhi), **visione §3 e §7** (il Complesso non toglie a Sara il piacere né il pensiero; il gioco del gatto col topo di Hugo resta un fenomeno narrativo, non consenso a nuovi contatti), **visione §8** (Josh escluso a cena senza sentenza). Nessuna parte intima.

**Deroga a una decisione precedente (non al vademecum), approvata da Jody il 15/12:** il tetto «faccenda massima n. 9» dell'11/12 non vale il 37 per chi fa le tre faccende di fila: la rotazione va avanti fino a dove arriva (al massimo la n. 11).

**Abiti [PROPOSTA]:** giorno, camicetta crema e jeans (gli abiti delle CG del 32 rifatte, così si riusano pianerottolo, banco foto e scrivania); divisa di Howard secondo il modulo; sera, maglione morbido e jeans del 34.

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `hugo` Hugo, `ho` Howard, `dr` Darius, `rs` retroscena.

## Punteggi della giornata

| Momento | Scelta | Effetto |
|---|---|---|
| Inchiesta | una sessione (qualunque azione) | Confidence +1 (regola già in vigore) |
| Pranzo, Hugo ordina per lei | «Yes, Hugo.» | Interest Hugo +2 (nascosto), `ep3_d37_hugo_ordina` |
| Pranzo, Hugo ordina per lei | ordinare da sé | Confidence +1 |
| Pranzo, ramo speciale | tre pensieri finali | nessun punto, solo flag |
| Howard, gradino mancante (2–8) | come al 32/34 | come al 32/34 (step 8: azzurro Howard +2; nero, video, Howard +3 e Corruption +1) |
| Howard, dopo lo step 8, col Complesso | tre faccende di fila | Howard +1 per faccenda (+3) |
| Howard, dopo lo step 8, senza Complesso | aiuto normale e visita tranquilla | Howard +1 |
| Howard, faccenda ordinaria (chi non ha fatto lo step 8) | secondo il modulo | come negli altri giorni |
| Cena con Darius (Interest Darius > 20) | coinvolgere [nome_compagno] | Josh +2, Darius +1 |
| Cena con Darius | concentrarsi su Darius | Darius +2, Josh −1 |
| Invito per mercoledì (secondo appuntamento con Darius vissuto) | accettare / pensarci | — |

Nessuna Suspicion in tutta la giornata. **Niente terrazzino il 37** (Jody, 15/12): nessuna pausa, nessuno step del fumo, contatore pause e `bimbo` invariati.

## 1. Colazione · 7:30

- n "Tuesday. [nome_compagno] eats his toast standing up, because standing up makes it a weekday."
- c "Are you in all day?"
- s "Lunch out. Then home. Why?"
- c "No reason. I might cook something with a sauce."
- *(con Interest Darius > 20)* sp "He's got the face he has when he's already invited somebody."

## 2. Redazione · 9:00

### Con l'inchiesta: la sessione (una sola azione)
Due voci nuove nel menu di `inchiesta_sessione`, alle stesse regole del 36: una sola sessione, la risolutiva è sempre la prima mancante, le secondarie già offerte restano finché non si consumano.

**Confermato da Jody il 15/12 (N-D36-3, revisione su main):** il segretario risponde solo il lunedì. Chi il 36 non l'ha chiamato (ha scelto un'altra azione, oppure non aveva ancora il registro) il 37 non ha nessuna pista utile, solo le secondarie, e il fotografo arriva dopo il segretario del lunedì 43. Resta così, coerente con la catena senza salti.

**Pista utile · `inchiesta_fotografo_gaston`** (dal 37, dopo `inchiesta_segretario_magnus`; flag `inchiesta_fotografo_magnus`). Voce: **«Find out who shot the Gaston dinner.»** Il fotografo è quello del banco foto della redazione (Jody, 15/12): lo stesso delle piste del 25 (`inchiesta_foto_archivio`) e del 26 (`inchiesta_fotografo_auto`).
- n "The back of the printed photograph has a stamp on it, faded to violet. The paper's own stamp, and under it two initials in biro."
- sp "Our paper. Our photographer. Seven years ago he was standing in that ballroom, and I never thought to ask."
- *(con `inchiesta_foto_archivio` o `inchiesta_fotografo_auto`)* n "The photo desk is where it always is. So is he, at the light box, as if he'd never left it."
- *(con `inchiesta_foto_archivio` o `inchiesta_fotografo_auto`)* "Photographer" "You again. You've got the face of somebody who wants a drawer opening."
- *(senza)* n "The photo desk is a light box, a kettle and a man who looks as if he's been developing the same afternoon since the nineties."
- *(senza)* "Photographer" "If it's a picture byline you want, they've misspelt me since the day I started."
- s "The rowing club dinner. Hotel Gaston, seven years ago. You took it."
- n "He looks at the violet stamp for a long time. Then he laughs, once, through his nose."
- "Photographer" "Dinner jackets and a band. They printed one. They always print one."
- s "There were eleven more in the folder."
- "Photographer" "There were forty more in my bag. The paper keeps what it pays for. I keep the rest. Nobody's ever asked."
- n "He goes into the cupboard behind him and comes out with a shoebox. On the lid, in the same biro: {i}GASTON / ROWING / SPRING{/i}."
- *(CG: il provino a contatto sul piano luminoso, il lentino)*
- n "Contact sheets. Rows of little rooms, each one the size of a stamp. He hands her the loupe without being asked."
- n "Toasts. Hands. A waiter's back. And then, three frames from the end of a roll, a corridor by the service door."
- *(CG: lo scatto inedito ingrandito)*
- n "The girl in the borrowed dress. She's talking, close, up on her toes, to a man with silver hair. He has hold of her wrist. Not hard. The way you'd hold something you'd paid for."
- n "Seven years younger, he's still unmistakable. Sara stood in his hall on Sunday night."
- sp "Magnus."
- *(con `ep3_d35_spilla_domanda`)* sp "«I give one to friends who stay.» And here's one of his friends, in a corridor, with his hand round her wrist."
- "Photographer" "Somebody you know?"
- s "Somebody everyone knows."
- "Photographer" "Then you didn't get it from me."
- n "He lets her take the frame away in an envelope. She carries it back to her desk flat on both hands, like something that might spill."
- sp "He signed her in. He never wrote down who she was. And here he is, holding on to her."
- sp "It doesn't prove anything. It's just that everything keeps pointing the same way, and I keep letting it."

Indizio autentico (Magnus c'era e la conosceva), lettura accusatoria sbagliata, come da canone ([fascicolo The Circle](inchiesta-big-picture-2026-12-09.md)). **Il nome di Rachel non è mai stato detto in gioco:** Sara continua a chiamarla «the girl», «her». Nessun indizio sull'auto, nessun collegamento del fotografo con la pista del 26.

**Infruttuosa · `inchiesta_prestito`** (dal 37, a qualunque casella, solo dopo `inchiesta_dawn_cliente`; flag `inchiesta_prestito_nadia`). Voce: **«Ask Dawn about Nadia and money.»** Fonte: Dawn (Jody, 15/12); l'amica che restituisce il prestito è una collega di Nadia, senza nome.
- n "Sara writes {i}for the third bench{/i} on an envelope again. This time Dawn rings her instead, from a phone box, which is somehow worse."
- s "In the last few weeks. Did Nadia have money? More than usual?"
- dawn "...How do you know that?"
- s "I don't. I'm asking."
- dawn "An envelope. Fat one. She showed me in the loo at the café, like a kid with a frog. She wouldn't say where from."
- sp "Two weeks before. A fat envelope, and nobody's allowed to know where from."
- n "Sara has the word {i}paid{/i} written down before she's thought it."
- dawn "I asked around, after. You want to know what it was?"
- dawn "Lou. From the salon. Nadia lent her the deposit for a flat last year, and Lou paid her back, all at once, in cash, crying."
- dawn "That's all it was. A girl paying back a friend."
- n "Sara crosses it out. She keeps the frog."

### Senza inchiesta: le didascalie dello speciale **[PROPOSTA]**
- n "Barbara wants captions for the Greene special. Thirty photographs, thirty lines, nothing that sounds like a press release."
- sp "Richard Greene cutting a ribbon. Richard Greene shaking a hand. Richard Greene, for once, not in the middle."
- n "Sara writes the last one three times. In the end she just says who's standing next to him, and what they were laughing at."
- *(con `ep3_d35_brindisi_merito`)* sp "If I'd written the toast, it would have been better than this. Daniel would say so. That's not why I'd like to hear him say it."

## 3. Barbara · prima di pranzo
Come il 36: **stagista** `barbara_convocazione`, `barbara_gattina`, poi `barbara_fine_turno` a fine giornata; **non stagista** nulla.

## 4. Pranzo con Hugo · 13:00, vicino alla banca

Per tutti. Hugo invita Sara per ringraziarla del discorso del 25. Nessuna avance, nessuna rivelazione del percorso segreto (né del suo nome, né del decimo finale).

- n "The restaurant is round the corner from the bank and has the sort of tablecloths you're afraid of. Hugo's already there. He stands up when she comes in, and doesn't sit down again until she has."
- hugo "Sara."
- *(CG: Hugo al tavolo, in piedi, Sara che si sfila il cappotto)*

### La richiesta: ordina lui (Jody, 15/12)
- n "The waiter brings two menus. Hugo hands his back without opening it, and holds out his hand for hers."
- hugo "Give me that. You'll have the sole, and a glass of the white. I know what's good here."
- menu, sp "He hasn't asked me what I like."
  - **«Yes, Hugo.»** Interest Hugo +2 (nascosto), `ep3_d37_hugo_ordina`
    - n "Sara closes the menu and gives it to him."
    - s "Yes, Hugo."
    - n "He orders for both of them, in a voice the waiter clearly knows. She finds she doesn't mind not knowing what's coming."
  - **Order for yourself.** Confidence +1
    - s "I'll have the risotto, please. And water."
    - n "Hugo looks at her across the tablecloth for a moment. Then he smiles, as if she'd passed something, or failed it, and he hasn't decided which."
    - hugo "The risotto. Well. Somebody has to."

### Il discorso del 25
- *(con `ep2_d25_hugo_obbedito`)* hugo "You wrote it at my desk. With my pen. Three people asked me afterwards who'd written it for me."
- *(con `ep2_d25_hugo_obbedito`)* s "What did you tell them?"
- *(con `ep2_d25_hugo_obbedito`)* hugo "That I had."
- *(con `ep2_d25_hugo_scrive_a_casa`)* hugo "Nine forty-eight. Twelve minutes to spare. I gave them the second after the humming, the way you said."
- *(con `ep2_d25_hugo_scrive_a_casa`)* s "Did they laugh?"
- *(con `ep2_d25_hugo_scrive_a_casa`)* hugo "They laughed. The chairman laughed. He doesn't."
- hugo "So. Thank you. I don't say it often, so you'll have to take my word that I mean it."

### Le ambizioni
- hugo "Where do you see yourself in five years?"
- s "Is this a job interview?"
- hugo "Everything is. Answer the question."
- s "Writing. Not captions. Books. One book first. With my name on it, and nobody else's."
- hugo "Good. Then stop asking permission."
- s "I don't ask permission."
- hugo "You just asked me if this was a job interview."
- n "He means it as a joke. It lands somewhere else."
- hugo "Men who get on decide what they want and then behave as if they've already got it. Women are allowed to do that too, these days. I'm told."
- *(con `ep3_d35_hugo_greene` = "ragione")* hugo "You agreed with me on Sunday. About Greene. Don't think I didn't notice who at that table had the sense to."
- *(con `ep3_d35_hugo_greene` = "sua")* hugo "You argued with me on Sunday. About Greene. Wrongly. But you argued, and nobody else at that table bothered."
- *(con `ep3_d35_hugo_ordini` ≥ 2)* hugo "And on Sunday night. Did he behave? My son."
- *(con `ep3_d35_hugo_ordini` ≥ 2)* s "He was fine. He was lovely."
- *(con `ep3_d35_hugo_ordini` ≥ 2)* hugo "Lovely. Yes. That's always been his problem."

### Esiti intermedi del 35 (senza `ep3_d35_hugo_disponibile`; Jody, 15/12: ramo ordinario e un solo pensiero)
- *(con `ep3_d35_hugo_aperto`)* sp "His thumb, on Sunday. «Open.» He's buttering his bread as if it never happened. Maybe it didn't, for him."
- *(con `ep3_d35_hugo_carezza` senza `ep3_d35_hugo_aperto`)* sp "He touched my face on Sunday. He's looking at the wine list as if he's never touched anything."

### Ramo speciale · con `ep3_d35_hugo_disponibile` (Jody, 15/12)
Hugo si comporta con normalità; nessuno nomina domenica. Sara è troppo sulle sue, Hugo gioca al gatto col topo.
- n "He talks about the bank. About the chairman's new car. He talks exactly the way he talked before Sunday, and that's the thing she can't stop hearing."
- sp "He's not going to say anything. He's waiting to see if I will."
- n "The waiter takes the plates. For a second there's nothing on the table between them."
- *(**video V1**: gli occhi di lui; gli occhi di lei; le labbra di lui; le labbra di lei; il battito del cuore, solo sonoro, sopra tutto)*
- n "Then the waiter is back with the coffee, and Hugo is asking whether she takes sugar, and the room is just a room."
- hugo "Sugar?"
- s "No. Thank you."
- hugo "No. I didn't think so."
- sp "Was that about the coffee?"
- n "He stirs his own for a long time, although he doesn't take sugar either."

**Chiusura del ramo speciale, tre pensieri (Jody, 15/12: solo pensieri, nessun punto; Hugo impassibile qualunque cosa lei scelga):**
- menu, sp "He's paying. He's already looking at the door."
  - **«It happened once. That's all it was.»** `ep3_d37_hugo_pensiero` = "isolato"
    - sp "Once. A strange afternoon at a family lunch. People have strange afternoons."
  - **«Something's changed. I don't know what yet.»** `ep3_d37_hugo_pensiero` = "cambiato"
    - sp "Something's moved. I can feel where it used to be."
  - **«I need to keep my distance.»** `ep3_d37_hugo_pensiero` = "distanza"
    - sp "He's [nome_compagno]'s father. I need to remember that, even if he doesn't."

### Saluto (per tutti)
- n "On the pavement he shakes her hand, like a client. He holds it a moment longer than a client."
- hugo "Back to work, Sara. Decide what you want."
- n "He walks back to the bank without looking round. She watches him go all the way to the door."

## 5. Howard · 18:00, al rientro

**Chi:** percorso di Howard incontrato e non chiuso. Gradino letto da `howard_visite`. **Cancello del modulo:** il 37 la faccenda e la visita convivono (pianificazione 11/12): chiamare `howard_faccende_dopo_lavoro` con `altro_incontro_howard=False` e `alla_porta="visita"` (variante nuova del 15/12: Sara è già in casa, niente bussata; la variante `"dentro"` di N-240 ha un testo legato al giorno 30 e non si riusa).

- n "Twenty steps. Howard's door is open before she reaches the top. He must listen for the street door now."
- *(CG `d32_howard_porta` in riuso)*

### A. Gradino mancante (`howard_visite` ≤ 7)
Stesso schema del 34: scusa di Howard per il prossimo gradino non fatto, menu «Go in.» / «Not today, Howard.» (grigio col Complesso), scene già scritte (tazze, lampadina, ragù, tende, album, pigiama). Effetti invariati.

**Step 8 per chi non l'ha fatto il 34** (`howard_visite` == 7, comprese le partite che il 34 hanno detto «I'm tired, Howard.»). Nuova introduzione, già prevista dalla decisione del 09/12 e dal commento di `howard_abito.rpy`; poi `howard_abito_prova` con l'abito effettivo (`abito_gala`). Con Complesso o Interest Howard > 45 Sara entra senza scelta; altrimenti la scelta del 34.
- ho "There was a programme on last night. All the old dances. The women in long gowns, coming down the stairs."
- ho "My mother had one good dress. I used to do the zip up for her, for weddings."
- *(se il 34 ha rifiutato)* ho "And you never showed me yours. The party's been and gone, and I never saw it."
- *(altrimenti)* ho "You went to a party on Sunday. A proper one. You must have worn something."
- s "Howard, it's in my wardrobe. Next door."
- ho "Then it's only next door."
- n "Sara goes home for it. The dress is still in its tissue. [nome_compagno] isn't back yet; the flat is quiet, and the dress feels heavier than it did on Sunday."
- *(poi `howard_abito_prova`; effetti del 34)*

**Dopo il gradino, la faccenda ordinaria:** se il modulo lo consente (Interest > 50 o Complesso), Sara chiede se può fare qualcosa prima di andare e parte la faccenda della rotazione (`alla_porta="visita"`). Se ha rifiutato l'invito, niente faccenda.

### B. Step 8 già fatto (`howard_visite` ≥ 8): la visita sono tre faccende (Jody, 15/12)
Le pose restano bloccate fino al pernottamento (dal 38). La visita sostituisce la faccenda ordinaria: tre in tutto, non quattro.

**B1 · Con il Complesso della Crocerossina: tre faccende di fila.** Howard +1 per ciascuna (+3), nessuna Corruption automatica. La rotazione avanza di tre, **senza il tetto della n. 9** (Jody, 15/12). Il cambio in bagno, la serratura e il regalo della divisa solo alla prima, come vuole il modulo.
- *(prima faccenda: il modulo così com'è, poi:)* Howard +1
- n "Sara puts the brush back under the sink and starts untying her apron."
- ho "While you're dressed for it."
- n "He says it to the window, not to her. As if he were asking the weather."
- ho "Could you do one more thing? Since you're here."
- sp "I was going to say I've got people coming. The words are there. They just don't come out."
- s "Of course."
- *(seconda faccenda: la successiva della rotazione, testi di `HOWARD_FACCENDE`, CG della tenuta)* Howard +1
- n "When she straightens up, he's already standing, as if he'd been waiting for the exact moment."
- ho "There's one more. Then I'll let you go. I promise."
- *(terza faccenda)* Howard +1
- sp "Three. I've done three, and I didn't decide to do any of them. I just kept saying yes."
- sp "And the strange part is that I liked the last one best."
- ho "You're a kind girl, Sara. I don't know what I did to deserve you on my landing."
- n "He holds the door for her as if it were a car. She's still in the apron when she remembers to take it off."
- *(retroscena **[PROPOSTA]**)* rs "Howard writes three things on the calendar in his kitchen. Under them, in smaller writing, he puts {i}Wednesday?{/i}"

**B2 · Senza il Complesso: un aiuto normale, poi visita tranquilla.** Howard +1. L'invito si può rifiutare («Not today, Howard.»). L'aiuto normale si gioca anche con Interest ≤ 50, come parte della visita; con Interest e Corruption > 50 resta la scena già approvata «Howard...» / «Yes?» che può riattivare il Complesso (in quel caso le faccende partono dalla visita successiva, non oggi).
- *(dopo `howard_aiuto_normale`)* n "He makes tea in the new cups. They drink it at the kitchen table, and he tells her about a woman on the second floor who's started feeding the pigeons again."
- ho "You'll come in again? Not to help. Just to come in."
- s "I'll come in again."

## 6. Sera · 20:00

**Chat automatica [PROPOSTA]**, 17:30, solo con Interest Darius > 20:
- Josh: "Darius is coming for dinner. I said yes before I asked you. Sorry x"
- Sara: "Make the sauce."

### A. Darius a cena (Interest Darius strettamente > 20)
- n "[nome_compagno] has made a sauce. It's mostly cream, but there's a basil leaf on top, and he's proud of the basil leaf."
- n "Darius arrives at eight with a bottle of wine he's clearly chosen for the label, and kicks his shoes off in the hall like he did on Saturday."
- *(CG: la tavola della cucina, tre piatti, la bottiglia)*
- dr "I've been told there's a basil leaf."
- c "There's one basil leaf. It's for the table."
- n "Dinner is easy. It always is with Darius; he's the friend who makes [nome_compagno] funnier."
- n "Afterwards [nome_compagno] gathers the plates and Darius tops up Sara's glass without asking, which [nome_compagno] would never think to do."
- *(con `ep2_d24_darius_pagine`)* dr "How's the pencil holding up? Have you rubbed any of me out yet?"
- *(con `ep2_d24_darius_pagine`)* s "Two words. The rest I kept."
- *(con `ep3_d31_darius_ha_ragione`)* dr "Two women, and one of them's her. Is she still winning?"
- *(con `ep3_d31_darius_sbaglia`)* dr "Does she still love him? Your woman behind the door. You were very sure."
- *(con `ep3_d34_darius_aperta`)* dr "Have you given her anything else you want? Since Saturday?"
- *(con `ep3_d34_darius_aperta`)* n "[nome_compagno] looks up from the sink. Sara laughs it off before he can ask what that means."
- *(senza nessuno dei precedenti)* dr "[nome_compagno] says you're writing a book with a door in it. He says it like it's a DIY project."
- dr "Play the game? The couple at the window across the street. What aren't they saying?"
- n "Across the street, two people are washing up in a lit window. One washes; the other dries and talks."
- s "He's apologising for something. She's already forgiven him. She just hasn't told him yet."
- dr "Annoying. I was going to say that."
- n "[nome_compagno] comes back with a tea towel over his shoulder and stands in the doorway, waiting for the joke to be explained to him."
- menu, sp "[nome_compagno] is standing in the doorway like a guest in his own kitchen."
  - **Bring [nome_compagno] in.** Josh +2, Darius +1, `ep3_d37_darius_cena` = "josh"
    - s "Your turn. The man drying. What isn't he saying?"
    - c "...That she's using the wrong sponge?"
    - n "Darius laughs so hard he has to put his glass down. [nome_compagno] goes pink, and pleased, and sits down between them."
    - n "They play it for an hour, all three of them. [nome_compagno] is terrible at it and keeps winning anyway."
  - **Stay with Darius.** Darius +2, Josh −1, `ep3_d37_darius_cena` = "darius"
    - n "Sara points out another window. Darius leans closer to see it. Neither of them looks at the doorway."
    - n "They go on for an hour. People, and why they do what they do."
    - n "At some point [nome_compagno] says he'll do the pans, and goes and does the pans, and nobody stops him."
    - sp "He's not jealous. He just looks like someone who's been left out of a film."
- *(Suspicion invariata in entrambi i rami)*

**L'invito per mercoledì — solo con `darius_appuntamento_2`** (Jody, 15/12: a voce, davanti a [nome_compagno], nessun punto):
- n "At the door, with one shoe on, Darius stops."
- dr "Mate. Wednesday. You've got your goblins."
- c "Elves. It's a whole elf campaign."
- dr "Can I borrow her? There's a thing at a bookshop. Nothing fancy. Bring nothing."
- c "Ask her, not me. She's not a lawnmower."
- n "But he's smiling. He likes that Darius asked him."
- menu, sp "A thing at a bookshop. He's got the face of someone who's already done something."
  - **«Yes. Wednesday.»** `ep3_d37_darius_invito` = "accettato"
    - s "Yes. Wednesday."
    - dr "Good. Wear something you can be looked at in. It's a small bookshop."
  - **«I'll think about it.»** `ep3_d37_darius_invito` = "aperto"
    - s "I'll think about it."
    - dr "Think fast. It's tomorrow."

Cosa succede la mattina del 38 con gli altri inviti: si decide con la scheda del 38 (Jody, 15/12).

### B. Darius di passaggio (Interest Darius ≤ 20; Jody, 15/12)
- n "At half past eight the buzzer goes. It's Darius, with [nome_compagno]'s drill in a carrier bag."
- dr "Your drill. I put up one shelf. It's still up. I'm as surprised as you are."
- c "Come in. There's sauce."
- dr "Can't. I've got a thing. Hi, Sara."
- s "Hi."
- n "He's gone before the lift arrives. [nome_compagno] puts the drill on the table between the plates, like a guest."

**Poi, serata a due (nessuna scelta, nessun punto):**
- n "They eat on the sofa. [nome_compagno] tells her about the elves, in more detail than anybody has ever wanted about elves."
- *(con il ramo speciale di Hugo)* sp "His father told me to stop asking permission. His son's telling me about elves. I love him. I can't stop hearing the other voice."
- *(altrimenti)* n "She lets him. It's a nice thing, being told about something by someone who loves it."

## 7. Notte
- n "[nome_compagno] is asleep by eleven, on his back, like a man who's finished a long job."
- *(con le tre faccende)* sp "My arms ache. Three jobs. I'd do a fourth. That's the part I don't say out loud."
- *(con `ep3_d37_darius_invito` = "accettato")* sp "Wednesday. A bookshop. Bring nothing."
- **Telefono:** 22:30–23:30, come il 36. «End of Day 37.» Nessuna finestra telefonica nuova approvata.

## Immagini (bozza)

| | CG | |
|---|---|---|
| riuso | `d32_howard_porta`, scene dei gradini 2–7, `howard_abito` (h1, h2, video del nero), CG del modulo faccende 1–8, `howard_aiuto_normale`, `d32_c1` (stampa del Gaston), telefono | |
| A1 | Josh che mangia il toast in piedi, Sara in vestaglia | colazione |
| B1 | Il banco foto: il fotografo con la scatola da scarpe «GASTON / ROWING / SPRING», Sara col lentino sul provino | fotografo |
| B2 | Il fotogramma inedito: la ragazza dal vestito prestato, sulle punte, e Magnus coi capelli d'argento che le tiene il polso, corridoio della porta di servizio, bianco e nero | fotografo, indizio |
| B3 | Sara al telefono con Dawn (cabina sentita dal ricevitore), il blocco con la parola «paid» | prestito |
| B4 | Sara che scrive didascalie, le foto di Greene sparse sulla scrivania | senza inchiesta |
| C1 | Hugo in piedi al tavolo del ristorante con le tovaglie bianche, Sara che si toglie il cappotto | pranzo |
| C2 | Hugo che si fa dare il menu di Sara | ordina lui |
| C3 | Le tazze di caffè, Hugo che mescola | ramo speciale, chiusura |
| V1 | **Video** del ramo speciale: occhi di lui, occhi di lei, labbra di lui, labbra di lei, battito (sonoro) | ramo speciale |
| C4 | Il marciapiede davanti alla banca, la stretta di mano | saluto |
| H0 | Il bagno di Howard con l'abito dal guardaroba (non la busta del negozio), Sara in camicetta crema e jeans | step 8 al 37 (la `d34_h0` mostra la busta del negozio) |
| H3 | Uscita da Howard con l'abito sul braccio, senza busta del negozio | step 8 al 37 (la `d34_h3` mostra la busta) |
| F9–F11 | **Faccende n. 9, 10 e 11**, classica e sexy (lavare gli asciugamani a mano; rifare il letto; pulire il frigo) | tre faccende; la n. 9 era già prevista |
| E1 | La cucina, tre piatti, la bottiglia, la foglia di basilico | Darius a cena |
| E2 | Sara e Darius alla finestra che guardano la coppia di fronte, Josh sulla porta col canovaccio | scelta |
| E3 | Darius alla porta con una scarpa sola | invito |
| E4 | Darius sulla porta col trapano nella busta | sotto soglia |
| G1 | Josh addormentato sulla schiena | notte |

Nota: le tenute **seminuda** e **nuda** del modulo faccende (Corruption ≥ 200 nell'Episodio 3) non hanno CG per nessuna faccenda: il modulo ripiega sullo sfondo della casa. È una mancanza già esistente, non nuova del 37.

## Alla scrittura del codice
- `ep3_d36` chiama `ep3_d37`; `nuovo_giorno(37, …)`, martedì; `debug_d37`; test `giorno37` (rami: inchiesta/senza, fotografo noto/nuovo, prestito; Hugo obbedire/ordinare, `ep2_d25_hugo_obbedito`/`scrive_a_casa`, intermedi carezza e «Open.», ramo speciale con i tre pensieri; Howard gradino 2–7, step 8 al 37 azzurro/nero, tre faccende col Complesso con partenza da 8 e da 9, senza Complesso con e senza «Howard...»; Darius sopra e sotto soglia, Josh/Darius, invito accettato/aperto, senza secondo appuntamento); ledger `day-37`.
- **Inchiesta:** `inchiesta_fotografo_gaston` in `inchiesta_risolutiva()` dopo `inchiesta_segretario_magnus`; `inchiesta_prestito` in `inchiesta_secondarie_disponibili()` dal 37 con `inchiesta_dawn_cliente`. Mai il nome «Rachel» in una stringa visibile.
- **Howard:** introduzione alternativa dello step 8 in `howard_abito_prova` (oggi intestazione «Saturday, 1 p.m.» e CG `d34_h0`/`d34_h3` con la busta del negozio: parametrizzare); tre faccende di fila con un solo cambio, `howard_ultima_faccenda_giorno` impostato una volta, `howard_prossima_faccenda` che avanza di tre; Howard +1 per faccenda solo il 37 (il modulo oggi non dà punti); aiuto normale senza la soglia Interest > 50 solo dentro la visita del 37.
- **Hugo:** `interest_hugo += 2` (nascosto, come il 25); «Yes, Hugo.» esatto (A6); video V1 col battito come al 35.
- **Darius:** Interest Darius = `valore_interest("amico") > 20`; invito solo con `darius_appuntamento_2`.
- Josh in tutte le stringhe visibili come `[nome_compagno]`.
- Conteggio delle battute (soglia 120) a codice scritto; revisione di coerenza di fine giornata (§11).

## Risposte di Jody (Q&A del 15/12/2026)
1. **Howard, dopo lo step 8 fatto il 34:** Sara fa una faccenda, poi Howard le chiede di fare altro: **tre faccende di fila**. Sono la visita del giorno (tre in tutto). **Niente tetto della n. 9** il 37. Senza Complesso: **un aiuto normale**, poi visita tranquilla. **Howard +1 a faccenda.**
2. **Fotografo:** quello del banco foto della redazione; scatti nelle sue scatole, **Magnus riconoscibile** che tiene il polso della ragazza.
3. **Infruttuosa del prestito:** fonte **Dawn**.
4. **Hugo:** la richiesta è **ordinare per lei**. Ramo speciale: **video** (occhi di lui, occhi di lei, labbra di lui, labbra di lei, battito), poi normalità; nessuno dice niente; Sara è sulle sue, Hugo gioca al gatto col topo. Alla fine **tre pensieri, nessun punto**. Esiti intermedi: **ramo ordinario più un pensiero**.
5. **Darius:** invito per il 38 **a voce, davanti a [nome_compagno]**, **senza punti**; cosa succede agli altri inviti **si decide al 38**. Sotto soglia: **Darius di passaggio**.
6. **Orari:** Howard 18:00, Darius 20:00.
7. **Terrazzino:** il 37 **salta**.

## Stato del codice (15/12/2026)

Scritto il 15/12 dopo il via di Jody: `game/episodio3/ep3_giorno37.rpy`; modifiche a `inchiesta_caselle.rpy`, `howard_faccende.rpy` (`alla_porta="visita"`, `howard_faccenda_seguente`, `howard_tre_faccende`), `howard_abito.rpy` (`dal_guardaroba`), `barbara_convocazioni.rpy` (37 in `BARBARA_GIORNI_FUORI`), `telefono_casa.rpy` (journal di Josh), `ep3_giorno29.rpy` (aggancio), `debug.rpy` (`debug_d37`); test `game/test/test_giorno37.rpy`; ledger `day-37`. Circa 131 battute. Prompt delle immagini: [inquadrature-giorno-37.md](../prompt-immagini/inquadrature-giorno-37.md).
**Controlli:** Continuity Engine 0 errori, unittest OK. **Lint da eseguire in locale** (nessun SDK nel cloud). Test `giorno37` scritto e non eseguito. Revisione §11 di fine giornata non svolta.
