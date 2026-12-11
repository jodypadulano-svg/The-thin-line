# Inquadrature del giorno 33 — «Blowing Smoke»

Scheda: [giorno33-scheda-2026-12-11.md](../narrative/giorno33-scheda-2026-12-11.md), sezione «Immagini». Codice: `game/episodio3/ep3_giorno33.rpy`, `game/percorsi/inchiesta_caselle.rpy` (`inchiesta_registro`), `game/percorsi/palestra_sessioni.rpy` (`palestra_nuova_iscritta`, `palestra_panca`), `game/percorsi/barbara_convocazioni.rpy` (`barbara_gattina_te`), `game/percorsi/jacob_incontri.rpy` (`jacob_incontro_3`).
**13 CG nuove, più il primo fotogramma V1 e il video del fumo.** Le genera Jody con Mage o Imagen, una alla volta; le approvate vanno in `game/images/cg/ep3/`, il video in `game/images/video/ep3/`.

**Aggiunte l'11/12 (Jody: «non elemosiniamo»): 5 CG per i tratti di testo senza immagine**, codici N1–N5. Il codice le chiama già con `cg()`: finché non sono generate si vede la didascalia segnaposto. Ordine: N1, N2, N3, N4, N5.

**Il giorno 33 non si chiude senza il video V1** (Jody, 11/12). Ordine di lavoro: V1 e il video; poi quelle che vedono tutti (C1, D1); poi i rami: F1, E1, B1, A1, D2, D3, J1–J3, J4, B2.

**Riusate così come sono:** `ep1/d2_19`, `ep1/d2_22`, `ep1/d2_23`, `ep1/d2_24`, `ep2/d19_04` (terrazzino), `ep3/d31_f1_romanzo`, `ep3/d29_i3_telefono`.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Roberta | `roberta_acquerello_riferimento.webp` | Roberta, an adult woman exactly as in the reference: blonde hair in a low ponytail, thin metal glasses, pink cardigan over a white blouse, small gold heart pendant |
| Barbara | `barbara_acquerello_candidato.webp` | Barbara, 63, exactly as in the reference: voluminous red hair, red lipstick, curvy, tall, leopard-print jacket |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |
| Simon | `simon_acquerello_candidato.webp` | Simon, 30, exactly as in the reference, athletic, very tall |
| Jacob | `jacob_acquerello_riferimento.webp` | Jacob, 31, exactly as in the reference: very tall and broad, shaved head, goatee without a moustache, heavy ring on his hand |

**Senza foglio:** *Nell* (D1): una donna sui quarant'anni, capelli castani corti con qualche filo grigio, maglietta nuova con le pieghe della confezione, spaventata dalla macchina. *Il cliente* (J4): una comparsa, di spalle.

## Abiti

- **Sara fino alle 17 (V1, B1, A1, C1):** camicetta chiara e pantaloni grigi, come `ep2/d19_04_terrazzino.webp`.
- **Sara in palestra (D1–D3):** come `ep3/d31_g4_goblet_mostra.webp`.
- **Sara con Jacob (J1–J4):** cappotto scuro sopra camicetta chiara e jeans scuri.
- **Sara a casa la sera (E1):** camicetta chiara e pantaloni grigi. **Di notte (F1):** top verde salvia.
- **Josh (E1):** camicia azzurra stirata con cura. **(F1):** maglietta scura.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d33_v1_fumo.webp` | Terrazzino, primo piano a due: Roberta soffia un nastro sottile di fumo verso il viso di Sara, che ha gli occhi socchiusi. Primo fotogramma del video | `ep2/d19_04_terrazzino.webp`, `ep1/d2_21_fumo_roberta.webp`, Roberta, Sara |
| ✅ | `d33_c1_limonate.webp` | Tavolino all'aperto, tardo pomeriggio: Joanie racconta sopra due limonate, Sara ride | `caffe_di_fronte.webp`, Joanie, Sara |
| ✅ | `d33_d1_nell.webp` | Palestra: Nell alla macchina dei cavi, Sara le mostra il gesto, Simon a un passo | `palestra_sala.webp`, `ep3/d31_g4_goblet_mostra.webp`, Simon, Sara |
| ✅ | `d33_f1_messaggio.webp` | Camera di notte: Josh dorme sereno, Sara seduta accanto guarda il telefono e aggrotta la fronte | `ep3/d29_i3_telefono.webp`, Josh, Sara |
| ✅ | `d33_e1_josh_esce.webp` | Josh sul pianerottolo con la camicia stirata, incerto; Sara appoggiata allo stipite | `pianerottolo.webp`, Josh, Sara |
| ✅ | `d33_b1_bussa.webp` | Ufficio di Barbara: lei si toglie gli occhiali, Sara in piedi davanti alla scrivania | `ufficio_barbara.webp`, Barbara, Sara |
| ✅ | `d33_a1_registro.webp` | Redazione: Sara al telefono, la foto del Gaston sotto la lente e l'elenco dei nomi | `ep3/d32_d1_sara_telefono.webp`, `ep3/d32_c2_nona_foto.webp`, Sara |
| ✅ | `d33_d2_panca.webp` | Panca piana: Sara sdraiata con due manubri leggeri, Simon in piedi, due più pesanti a terra | `palestra_sala.webp`, `ep3/d31_g4_goblet_mostra.webp`, Simon, Sara |
| ✅ | `d33_d3_assistenza.webp` | Dall'alto: i manubri a metà salita, le mani aperte di Simon sotto i polsi di Sara senza toccarla | `ep3/d31_g4_goblet_mostra.webp`, Simon, Sara |
| ✅ | `d33_j1_portone.webp` | Strada di notte: Sara di spalle davanti al vecchio portone ridipinto, Jacob vicino all'auto | Jacob, Sara |
| ✅ | `d33_j2_scuse.webp` | Davanti al portone: Jacob serio, mani in tasca; Sara a braccia conserte | `d33_j1_portone.webp`, Jacob, Sara |
| ✅ | `d33_j3_muretto.webp` | I due seduti sul muretto di fronte, guardano la finestra accesa | `d33_j1_portone.webp`, Jacob, Sara |
| ✅ | `d33_j4_chiuso.webp` | Fuori dal locale di Jacob: un cliente perplesso davanti al cartello, Jacob tiene socchiusa la porta per Sara | `ep2/jacob1_08_uscita.webp`, Jacob, Sara |
| ✅ | `d33_b2_te.webp` | Ufficio di Barbara: la camicetta sullo schienale, due tazze e i biscotti; Sara di spalle, Barbara col giornale | `ufficio_barbara.webp`, Barbara, Sara |
| ✅ | `d33_n1_colazione.webp` | Colazione: Josh al tavolo con la fetta di pane tostato a metà, mastica preoccupato; Sara in vestaglia lo guarda con affetto | `ep3/d32_a1_colazione_seria.webp`, `casa_cucina.webp`, Josh, Sara |
| ✅ | `d33_n2_greene_telefono.webp` | Redazione: Sara col telefono all'orecchio e la penna ferma sul blocco, ascolta con una piccola ruga e si accorge di qualcosa | `ep3/d32_d1_sara_telefono.webp`, Sara |
| ✅ | `d33_n3_joanie_howard.webp` | Tavolino all'aperto: Joanie col mento sulla mano la scruta, limonata dimenticata; Sara guarda la strada con un'aria colpevole e pensierosa | `ep3/d33_c1_limonate.webp`, Joanie, Sara |
| ✅ | `d33_n4_porta_chiusa.webp` | Ingresso: Sara sola con la schiena contro la porta appena chiusa, guarda il soggiorno silenzioso con le lampade accese | `casa_soggiorno_sera.webp`, Sara |
| ✅ | `d33_n5_josh_canta.webp` | Camera di notte: Josh in canottiera appende la camicia azzurra canticchiando; Sara a letto col libro sul petto alza un sopracciglio | `casa_camera_mattina.webp`, `ep3/d33_f1_messaggio.webp`, Josh, Sara |

## Prompt

### V1 · `d33_v1_fumo.webp`
> The back terrace of the first image in morning light, close two-shot at shoulder height. On the left Roberta, in profile, leans in with her lips puckered, a slim cigarette held low in one hand; a single thin ribbon of pale smoke has just left her mouth and drifts straight towards the other woman's face. On the right Sara, in three-quarter view, in a white blouse and grey trousers, has her eyes half closed and her lips just parted, not stepping back, curious and a little dreamy. She holds nothing. Calm, intimate, slightly comic. Exactly two people.

### C1 · `d33_c1_limonate.webp`
> A pavement café table in warm late-afternoon light, the café front of the first image behind. Joanie leans across two glasses of lemonade, one hand raised mid-story, eyes wide. Sara, in a white blouse and grey trousers, a gym bag at her feet, laughs with her shoulders. Exactly two people in the foreground.

### D1 · `d33_d1_nell.webp`
> The gym from the first image in the evening. Nell, a nervous woman of about forty with short brown hair and a few grey strands, in a brand-new T-shirt with the fold lines still in it, holds the handle of a cable machine at arm's length as if it might bite. Beside her Sara, in the training clothes of the second image, mimes opening a pair of curtains with both arms, warm and funny. One step behind, Simon watches with his arms folded, trying not to laugh. Exactly three people.

### F1 · `d33_f1_messaggio.webp`
> The bedroom and bed of the first image at night, warm bedside lamp. Josh, in a dark T-shirt, without his glasses, sleeps on his back with a small untroubled smile. Beside him Sara sits up in her sage green top, the phone lighting her face from below, frowning at it, one thumb hovering. Exactly two people.

### E1 · `d33_e1_josh_esce.webp`
> The landing from the first image, evening, the wooden flat door open with warm light inside. Josh stands outside it in a carefully ironed light blue shirt buttoned to the top, hands stiff at his sides, uneasy, like a boy sent to see the headmaster. Sara, in a white blouse and grey trousers, leans on the door frame, smiling at him fondly. Exactly two people.

### B1 · `d33_b1_bussa.webp`
> The office from the first image, late morning. Barbara, seated behind the desk, is taking off her reading glasses with one hand and looking up with slow interest. Sara stands on the near side of the desk, seen in three-quarter view from behind, in a white blouse and grey trousers, hands clasped behind her back. The desk is clear between them. Exactly two people.

### A1 · `d33_a1_registro.webp`
> The newsroom desk and morning light of the first image, medium shot. Sara in a white blouse holds the beige desk phone to her ear and leans over a glossy black-and-white photograph of a formal dinner, a magnifying glass lying on it, like the photograph in the second image. Beside it a handwritten list, illegible, with a pencil across it. Her expression sharpens: she has understood something. Only one person.

### D2 · `d33_d2_panca.webp`
> The gym from the first image in the evening, side view. Sara, in the training clothes of the second image, lies on a flat bench, feet flat on the floor, a light dumbbell in each hand pressed up towards the ceiling. Simon stands beside the bench with his hands on his hips, pleased. Two heavier dumbbells wait on the floor. Exactly two people.

### D3 · `d33_d3_assistenza.webp`
> Seen from above a flat bench in the gym. Sara, in the training clothes of the first image, lies on her back pushing two heavy dumbbells, stopped halfway up, her face screwed up with effort and about to laugh. Simon stands behind her head, leaning over, his open hands under her wrists with a clear gap, not touching; seen upside down to her. Exactly two people.

### J1 · `d33_j1_portone.webp`
> A quiet residential street at night, wide shot. The freshly painted dark green front door of an old apartment building under one street lamp, a stranger's bicycle leaning beside it. Sara, in a dark coat, stands in front of it, seen from behind, very still. Several steps back Jacob, in a leather jacket, waits beside a parked car. One lit window upstairs is dark for now. Exactly two people.

### J2 · `d33_j2_scuse.webp`
> By the green front door and street lamp of the first image, close medium shot. Jacob, hands deep in his jacket pockets, head a little lowered, serious, not smiling, not charming. Sara, in a dark coat, faces him with her arms folded, listening hard. A clear space between them. Exactly two people.

### J3 · `d33_j3_muretto.webp`
> The same street at night, seen from the other side: a low stone wall opposite the old building. Sara, in a dark coat, and Jacob sit side by side on it, an inch of space between their shoulders, both looking up at one lit kitchen window. Quiet, unresolved. Exactly two people.

### J4 · `d33_j4_chiuso.webp`
> Night outside the club from the first image, its sign switched off. A puzzled middle-aged customer, seen from behind, bends to read a small illegible notice on the door. Jacob holds the door ajar with one arm, and Sara, in a dark coat, slips in past him with a guilty smile. Through the gap, chairs upside down on the tables. Exactly three people.

### B2 · `d33_b2_te.webp`
> The office from the first image, calm daylight, the blinds down. In the foreground, sharp, the back of a chair with a white blouse neatly folded over it. Beyond the chair back Sara is seen from behind, only her hair and bare shoulders visible above it, reaching for a biscuit. Across the desk, with two teacups and a plate of biscuits, Barbara, fully dressed, turns a newspaper page towards her, absorbed in the headline. Domestic, quietly absurd, nothing explicit. Exactly two people.

### N1 · `d33_n1_colazione.webp`
> The kitchen of the first image, morning, medium shot across the table. Josh, in his grey sweatshirt, sits with a half-eaten slice of toast, chewing and looking worried, a faint crease between his eyebrows. Sara, in her beige dressing gown over lilac striped pyjamas, holds a mug in both hands and watches him with a fond smile. Soft morning light. Exactly two people.

### N2 · `d33_n2_greene_telefono.webp`
> The newsroom desk, framing and morning light of the first image, medium shot. Sara, in a pale blouse, holds the beige desk phone against her ear; the pen in her other hand is held still above an empty notebook. She is listening with a small frown, as if she has just noticed something the voice did not say. The rows of desks soft behind her. Only one person in the foreground.

### N3 · `d33_n3_joanie_howard.webp`
> The pavement café table of the first image in warm late-afternoon light, close shot. Joanie rests her chin on her hand, leaning in and studying Sara with narrowed curious eyes, her lemonade forgotten. Sara, in a pale blouse and grey trousers, looks away towards the street with a small guilty, wondering look, one hand on the strap of her gym bag. Exactly two people.

### N4 · `d33_n4_porta_chiusa.webp`
> The hall just inside the front door of the flat, in the evening lamplight of the first image. Sara stands alone with her back against the closed wooden door and her arms loosely folded, in a pale blouse and grey trousers, looking into the quiet living room where two lamps are lit and two mugs wait on the table. Still, a little forlorn, a hint of a smile. Exactly one person.

### N5 · `d33_n5_josh_canta.webp`
> The bedroom late at night under the bedside lamp, from the first image. Josh, in a plain white undershirt, hangs a light blue ironed shirt on the wardrobe door, humming, relaxed and a little pleased with himself. Sara sits up in bed in her sage green top, an open book on her chest, watching him with one eyebrow raised. Warm lamplight, quiet. Exactly two people.

## Video V1 · `images/video/ep3/d33_fumo_roberta.webm`

Approvato da Jody l'11/12 (versione: tiro profondo e fumo pieno in faccia, Sara davvero stranita; non più sognante). Primo fotogramma: `d33_v1_fumo.webp`. Durata consigliata 15 s, come il filmato del giorno 2; la musica di scena continua sotto (il codice non la ferma), quindi l'audio del video è solo ambiente.

> Animate the supplied watercolor and pencil illustration, keeping its texture, faces and clothes unchanged. Slow, tender, a little comic; one continuous shot, very slight push-in. The thin ribbon of smoke at the start thins out and vanishes. Roberta then raises the cigarette to her lips and takes a long, deep drag: her cheeks hollow, the ember glows bright orange, her eyes stay closed. She holds it for a moment, chest rising. Then she leans in towards Sara, purses her lips and blows a slow, thick, full plume of pale smoke straight into Sara's face. The smoke billows over Sara's nose, lips and eyelashes and into her hair. Sara is truly bewildered and confused: her half-lowered eyelids flutter, she blinks several times, her brows knit and tilt upwards, her nose wrinkles slightly, her lips stay parted as if she wanted to ask a question and forgot it. She tilts her head a little to one side, squints, then looks at Roberta sideways with a puzzled, slightly dazed frown, shoulders drawn up for a moment, then dropping. She does not cough, does not step back, and holds nothing. At the end Roberta draws back, tilts her head and smiles, sweetly, a little too wide; Sara keeps her puzzled, blinking expression, as if she had lost the thread of a sentence. The ivy leaves move in a light breeze. Exactly two people. No text, no cuts, no music, only faint city ambience and breath.
