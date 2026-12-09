# Inquadrature del giorno 30 — «Common Ground»

Decisioni: [registro](../decisioni.md), «Giorno 30» (08/12); [scheda](../narrative/giorno30-scheda-2026-12-08.md). Codice: `game/episodio3/ep3_giorno30.rpy`, `game/percorsi/inchiesta_caselle.rpy`.
**27 CG. Fatte: 27/27.** **Le genera Jody con Mage o Imagen (08/12), non in locale:** Claude passa prompt e riferimenti, una CG alla volta; le approvate vanno in `game/images/cg/ep3/`.

Ordine di lavoro: C1–C6 (pianerottolo, con l'obbligatoria C6), H1–H2 (album), B1–B5, A1–A2, D1–D3, E1–E2, F1a–F1c, G1, V1–V3 («The vow», 09/12).

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Howard | `howard_acquerello_candidato.webp` | Howard, 64, exactly as in the reference: short, heavy, round face, thinning grey hair, round wire glasses, beige cardigan over a checked shirt, brown trousers |
| Barbara | `barbara_acquerello_candidato.webp` | Barbara, 63, exactly as in the reference: voluminous red hair, red lipstick, curvy, tall, leopard-print jacket |

## Luoghi (`riferimenti/luoghi/`)

`pianerottolo.webp` (porta verde di Howard), `casa_howard.webp`, `ufficio_barbara.webp`, `redazione.webp`, `casa_cucina.webp`, `casa_camera_mattina.webp`. Libreria, atrio dell'Hotel Gaston e archivio dell'altro quotidiano: senza riferimento, descritti nel prompt.

## Abiti

- **Sara, tutto il giorno fuori casa** (A1–B5, H1–H2 e F1c): abito da lavoro in maglia azzurro polvere, aderente, girocollo, maniche lunghe, al ginocchio, cintura sottile di cuoio chiaro; borsa a tracolla marrone sul pianerottolo.
- **Inchiesta (D1–E2), Jody 08/12:** le piste possono giocarsi in qualsiasi giorno, quindi niente abito del giorno: **cappotto marrone** chiuso con cintura (quello di `ep3/d29_d1_incontro_helga.webp`).
- **Sara a casa:** maglione crema e jeans (F1a, F1b); maglietta larga (G1).
- **Josh:** camicia grigia e pantaloni scuri dal lavoro; a casa maglietta grigia. **Howard:** cardigan beige. **Barbara:** giacca leopardata e foulard di seta bordeaux al collo (in tutte le B).

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d30_c1_scatoloni.webp` | Quattro scatoloni accanto alla porta verde, uno aperto con riviste e lampada; Josh si ferma, Sara un passo dietro | `pianerottolo.webp`, Josh, Sara |
| ✅ | `d30_c2_howard_porta.webp` | Howard sulla soglia, mani aperte, guarda Sara oltre Josh | C1, Howard, Sara |
| ✅ | `d30_c3_josh_insiste.webp` | Josh si volta verso Sara, mano sullo scatolone aperto; Howard dietro a testa bassa | C2, Josh, Howard |
| ✅ | `d30_c4_mortificato.webp` | Howard mortificato, mano sullo scatolone; Josh con le chiavi; Sara in mezzo | C2, Howard, Sara |
| ✅ | `d30_c5_soglia.webp` | Da dietro Josh immobile: sulla soglia Howard tiene Sara per la vita e la porta dentro, piccolo sorriso soddisfatto | C2, Howard, Sara |
| ✅ | `d30_c6_mano_fianco.webp` | **Obbligatoria.** Primo piano della mano di Howard sul fianco di Sara, sopra l'abito, mentre varcano la soglia | C5, Howard |
| ✅ | `howard_album_01_divano.webp` | Howard e Sara sul divano, album aperto sulle ginocchia di entrambi, tende nuove | `ep2/d26_c2_tende.webp`, Howard, Sara |
| ✅ | `howard_album_02_mano.webp` | Primo piano: la mano di Howard su quella di Sara sopra l'album | H1, Howard |
| ✅ | `d30_b1_resta.webp` | Pomeriggio tardo: Barbara alla scrivania fra cartelle e scatole di carte, fa cenno a Sara sulla porta | `ufficio_barbara.webp`, Barbara, Sara |
| ✅ | `d30_b2_lettere.webp` | Sara in ginocchio davanti a un mobile basso, una lettera alzata alla luce | B1, Sara |
| ✅ | `d30_b3_foulard.webp` | Barbara seduta dritta, Sara in piedi dietro le rifà il nodo al foulard | B1, Barbara, Sara |
| ✅ | `d30_b4_contratto.webp` | Barbara fa scivolare un foglio con la penna verso Sara in piedi | B1, Barbara, Sara |
| ✅ | `d30_b5_firmato.webp` | Primo piano: la mano di Barbara ritira il foglio firmato, quella di Sara accanto alla penna | B4 |
| ✅ | `d30_a1_dedica.webp` | Libreria dell'usato: Sara fra due scaffali con un libro aperto sul risguardo, dedica sfocata | Sara |
| ✅ | `d30_a1_telefonate.webp` | Redazione: Sara al telefono, due righe sfocate in cima al taccuino | `ep3/d29_e1_telefonata_taxi.webp`, Sara |
| ✅ | `d30_d1_reception.webp` | Atrio d'albergo: Sara fa scivolare una vecchia foto verso una giovane receptionist | `ep3/d29_d1_incontro_helga.webp`, Sara |
| ✅ | `d30_d2_portiere.webp` | Il portiere anziano tiene la foto vicino alla lampada e ricorda | D1 |
| ✅ | `d30_d3_appunti.webp` | Dettaglio: il taccuino sul bancone, la penna sottolinea, la foto sotto la pagina | D1 |
| ✅ | `d30_e1_altro_archivio.webp` | Archivio stretto: Sara col volume rilegato aperto, archivista annoiato dietro | D1, Sara |
| ✅ | `d30_e2_comunicato.webp` | Primo piano: il dito di Sara in fondo a una breve colonna, testo sfocato | E1 |
| ✅ | `d30_f1_cena_serena.webp` | Cena: Josh ride con la forchetta alzata, due piatti di pasta | `ep2/d28_g1_cena.webp`, Josh, Sara |
| ✅ | `d30_f1_cena_normale.webp` | Cena: Josh parla con le mani, la scheda del personaggio piegata accanto al piatto | F1a, Josh, Sara |
| ✅ | `d30_f1_cena_tesa.webp` | Un piatto a metà e uno coperto; Josh di spalle al lavello, Sara entra | F1a, Josh, Sara |
| ✅ | `d30_g1_telefono.webp` | Sara sul bordo del letto, telefono in mano, il lato di Josh vuoto | `casa_camera_mattina.webp`, Sara |
| ✅ | `d30_v1_foglio.webp` | Sul divano: Josh con la scheda spiegazzata fra le mani, Sara accanto coi piedi raccolti | `ep2/d22_c1_josh_divano.webp`, Josh, Sara |
| ✅ | `d30_v2_matita.webp` | Le due teste sul foglio, Sara scrive con una matita corta, Josh indica una riga | V1, Josh, Sara |
| ✅ | `d30_v3_legge.webp` | Josh in piedi in salotto legge con la mano sul petto, Sara lo guarda dal divano | V1, Josh, Sara |

## Prompt

### C1 · `d30_c1_scatoloni.webp`
> The building's landing from the first image, early evening, warm ceiling lamp. Both apartment doors are shut. Exactly FOUR small cardboard moving boxes, each only knee-high, are against the wall beside the green door: two stacks of two. The top box of one stack has its flaps wide open and a bedside table lamp with a fabric lampshade stands up out of it, its electric cord wound round its neck, next to a bundle of old magazines. Josh in a grey work shirt and dark trousers has stopped in front of the boxes, looking at them; Sara stands one step behind him, wearing a fitted dusty-blue knit dress with a high round crew neckline fully closed at the throat, long sleeves, knee length, a thin tan belt, no coat, a brown bag on her shoulder, wavy but not curly hair. Only these two people.

### C2 · `d30_c2_howard_porta.webp`
> Same landing, same four cardboard boxes and same clothes as the first image; the camera moves closer, medium shot. The green door is now open onto a dim warm flat, and Howard stands in the doorway, both hands spread in a helpless gesture, eyes fixed past the young man's shoulder on the young woman. In the near foreground at one edge, Josh is seen from behind in his grey shirt. Facing the doorway in three-quarter view, Sara in her dusty-blue knit dress with the brown shoulder bag meets Howard's eyes with a hesitant, kind expression. Exactly three people.

### C3 · `d30_c3_josh_insiste.webp`
> Same landing, same boxes, same clothes and same open green door as the first image, but a new angle: medium close shot from the young woman's point of view. In the foreground Josh has turned round to face the viewer, one hand still resting on the open cardboard box with the bedside lamp and magazines, eyebrows raised, puzzled and insistent, mouth slightly open as he speaks. Behind him, smaller, Howard stands in the doorway with his head lowered, looking down at his slippers, hands clasped. Exactly two people; the young woman is not in the picture.

### C4 · `d30_c4_mortificato.webp`
> Same landing, same four boxes, same clothes and same open green door as the first image, medium wide shot. On the right, Howard has stepped out to the boxes and stopped halfway while bending to lift the open box with the lamp: one hand on the box, the other pressed to the small of his back, face mortified and pained, eyes lowered. On the left, Josh in his grey shirt stands holding his car keys, uncomfortable. Between the two men, Sara in her dusty-blue knit dress with the brown shoulder bag turns towards Howard, leaning slightly to him with real concern. Exactly three people.

### C5 · `d30_c5_soglia.webp`
> Same landing, same boxes, same clothes and same open green door as the first image, new angle: the camera is behind Josh, who stands motionless in the near left foreground with his back to us, car keys hanging from his hand. In the middle of the frame, in the open green doorway, Howard has his arm round Sara's waist, his hand clearly visible on her side, and leads her over the threshold into the lamplit flat; he turns his head back over his shoulder towards the young man with a small satisfied smile. Sara in her dusty-blue knit dress with the brown shoulder bag is seen from behind in three-quarter view, looking at Howard with a gentle, caring smile, relaxed, not noticing his look. The old man and the young woman are exactly the same height. Exactly three people.

### C6 · `d30_c6_mano_fianco.webp`
> Close-up detail of the same moment as the first image, seen from behind, framed from the lower ribs to mid thigh: only the young woman's waist and hip and the old man's arm. His broad, aged hand in a stained beige cardigan sleeve rests on the curve of her hip, just below the thin tan leather belt, over her fitted dusty-blue ribbed knit dress, fingers spread and settled. The strap and brown leather bag hang at the far side. Around them the green door frame and warm lamplight from inside the flat. The hand is large in the frame and sharply drawn, five natural fingers. No faces, no heads.

### H1 · `howard_album_01_divano.webp`
> The same living room as the first image, with the same wallpaper, bookshelf, floor lamp and the new pale cream curtains, now hung and drawn back; no ladder, no stool. Evening, warm lamplight, medium shot from the front. Howard and Sara sit side by side on a worn old two-seat sofa in front of the window, a heavy old photo album open across both their laps, small faded photographs unreadable. Howard points to one picture with a wistful smile; Sara in her fitted dusty-blue knit dress with the thin tan belt, no bag, leans in to look, interested and gentle. Exactly two people.

### H2 · `howard_album_02_mano.webp`
> Close view of the same album, sofa and lamplight as the first image, seen from above over their laps: the old man's broad aged hand rests over the young woman's slim hand on an open page of the photo album, covering it gently, faded sepia photographs under their fingers, all unreadable. His beige cardigan cuff on one side, her dusty-blue ribbed knit sleeve on the other. The two hands are large in the frame, natural anatomy, five fingers each. No faces.

### B1 · `d30_b1_resta.webp`
> The office from the first image in low late-afternoon light, wide shot: the same burgundy velvet armchair, dark wooden desk, roses, framed photographs and glass wall onto the newsroom. The desk is covered with open folders and there are cardboard boxes of old papers beside it. Barbara sits at the desk, a burgundy silk scarf knotted at her neck, looking up and beckoning with one hand. At the open door, Sara, in a fitted dusty-blue ribbed knit dress with a high round crew neckline closed at the throat, long sleeves, knee length, thin tan belt, bare legs, pauses on the threshold, one hand on the door frame, curious. Exactly two people.

### B2 · `d30_b2_lettere.webp`
> The same office as the first image, late-afternoon light, a closer view of one corner: the low dark wooden cabinet along the wall, its door open, the cardboard archive boxes beside it, roses and framed photographs above. Sara, in the same fitted dusty-blue ribbed knit dress with a closed round neckline, long sleeves and thin tan belt, kneels on the burgundy carpet filing old handwritten letters into card folders. She holds one pale letter up to the window light, lips parted, her expression changing as she recognises the handwriting. The writing is unreadable. Only one person in the picture.

### B3 · `d30_b3_foulard.webp`
> The same office as the first image, late-afternoon light, close medium shot. Barbara sits very straight in her burgundy velvet armchair, chin raised, perfectly still, her eyes watching the reflection of the young woman in a darkening window pane beside her, with a small appraising smile. Behind the chair stands Sara in the same fitted dusty-blue ribbed knit dress with a closed round neckline, long sleeves and thin tan belt, leaning in a little, retying the loosened burgundy silk scarf at the older woman's neck with careful fingers, concentrated. Exactly two people, plus the faint reflection.

### B4 · `d30_b4_contratto.webp`
> The same office as the first image, late-afternoon light, medium shot from the side of the desk. Barbara, with the burgundy silk scarf neatly knotted, sits at her desk and with two red-nailed fingers slides a single typed sheet, a black fountain pen laid across it, across the polished wood towards the young woman, looking up at her with a calm, expectant smile. A half-empty glass of water stands by her elbow. Opposite her, on the other side of the desk, Sara in the same fitted dusty-blue ribbed knit dress with a closed round neckline, long sleeves and thin tan belt stands looking down at the paper, hands together, hesitant and curious. The text is unreadable. Exactly two people.

### B5 · `d30_b5_firmato.webp`
> Close view of the same polished desk, sheet and black fountain pen as the first image, a moment later, seen from slightly above. The sheet now carries a flowing blue ink signature near the bottom, unreadable. An older woman's hand with red nails and a heavy gold bracelet, leopard-print cuff, draws the signed sheet back across the dark wood towards herself with two fingers. On the other side, a young woman's slim hand with natural unpainted nails, in a dusty-blue ribbed knit sleeve, still rests beside the pen, which now lies on the bare wood. Warm late-afternoon reflections. Two hands only, no faces.

### A1 · `d30_a1_dedica.webp`
> A narrow second-hand bookshop in soft daylight: tall crowded wooden shelves on both sides, piles of books on the floorboards, a box of old hardbacks by the glass door in the background. Medium shot. Sara, in a fitted dusty-blue ribbed knit dress with a high round crew neckline closed at the throat, long sleeves, knee length, thin tan belt, bare legs, a brown leather shoulder bag, stands between the shelves holding an old hardback open at the flyleaf, a few lines of blue handwriting out of focus, reading with a soft, thoughtful smile. Only one person.

### A2 · `d30_a1_telefonate.webp`
> Same newsroom, desk, telephone, mug and framing as the first image, but in fresh morning daylight. Change the clothes: Sara no longer wears the cream sweater; she wears a fitted dusty-blue ribbed knit dress with a high round crew neckline closed at the throat, long sleeves and a thin tan belt. She holds the beige telephone receiver to her ear and writes in an open notebook with two short underlined lines at the top of the page, unreadable; attentive, with an amused little smile. No receipts on the desk. Only one person in the foreground.

### D1 · `d30_d1_reception.webp`
> Take only the coat from the first image, not its park or the other woman. Daylight in a grand old hotel lobby: marble floor, columns, brass lamps, a wall of wooden key pigeonholes behind a long marble reception desk. Medium shot across the desk. On one side Sara, wearing the long brown belted trench coat worn by the young woman on the left of the first image, buttoned up to the chest so that no dress shows, with the brown leather shoulder bag, slides a small old black-and-white photograph of a woman across the marble. On the other side a young woman receptionist, short black hair in a neat bob, dark uniform jacket, leans to look at it with a polite, apologetic expression. Further back behind the desk an older porter with neat grey hair and a grey moustache, white shirt and striped waistcoat, has stopped sorting letters and glances over. Exactly three people.

### D2 · `d30_d2_portiere.webp`
> Same hotel lobby and same elderly porter as the first image: grey swept-back hair, large grey moustache, white shirt, dark red tie, striped waistcoat with a watch chain. Close three-quarter view of him at the end of the marble desk, holding the same small old black-and-white photograph near the brass lamp with the cream glass shade, looking past it with distant eyes as he remembers, a faint thoughtful expression. The key pigeonholes soft behind him. Only the porter.

### D3 · `d30_d3_appunti.webp`
> Close detail of the same marble reception counter as the first image, seen from above. A young woman's slim hand with natural nails, in a brown trench coat sleeve with a buttoned cuff strap, underlines a short line of handwriting in a small open notebook with a fountain pen; her other hand holds the page. The same old black-and-white photograph with a scalloped edge lies half hidden under the notebook. The base of the brass lamp at one corner. All writing out of focus and unreadable. No faces.

### E1 · `d30_e1_altro_archivio.webp`
> Take only the coat from the first image, not its hotel lobby or the other people. A cramped newspaper archive in an old building, metal shelves of bound volumes, a high small window. Sara, wearing the long brown belted trench coat worn by the young woman on the left of the first image, buttoned up to the chest so that no dress shows, with the brown leather shoulder bag, sits at a reading table with a large bound volume of old newspapers open; behind her a bored middle-aged archivist leans on the counter with his chin in his hand. Exactly two people.

### E2 · `d30_e2_comunicato.webp`
> Close-up of the same bound newspaper volume and reading table as the first image, seen from above. A young woman's slim index finger with a natural nail rests at the very end of one short printed column of only a few lines, under a small headline, on the yellowed page; the larger columns around it fall out of focus. Brown trench coat sleeve with a buttoned cuff strap. All text blurred and unreadable. No faces.

### F1a · `d30_f1_cena_serena.webp`
> Same kitchen, table and evening light as the first image, medium shot. Josh in a plain grey T-shirt, his black glasses on, laughs openly with his fork raised in the air, in the middle of a joke. Across the corner of the table Sara in a soft cream jumper with a round neckline and blue jeans laughs into her pasta, eyes crinkled, one hand near her mouth. Two plates of pasta between them, two glasses of water, a small candle. Relaxed and affectionate. Exactly two people.

### F1b · `d30_f1_cena_normale.webp`
> Same kitchen, table, clothes, seats and evening light as the first image, same framing. Now Josh in his grey T-shirt talks animatedly with both hands raised, no fork in his hands; beside his plate lie a folded sheet of paper covered in unreadable notes and a few small coloured many-sided dice. Sara in her cream jumper listens with her chin resting on her hand, smiling, amused and calm. The plates of pasta are half eaten. Exactly two people.

### F1c · `d30_f1_cena_tesa.webp`
> The same couple's kitchen as the first image, same fridge, stove, wooden table and window, but a quiet, subdued evening: no candle, no laughter, cooler dimmer light, wider shot. On the table one plate of pasta half eaten and, opposite, one plate covered with an upturned plate to keep it warm. Josh in his grey T-shirt stands at the sink with his back to the room, slowly drying a fork with a tea towel, shoulders a little low. Sara has just come in and stops by the doorway, wearing a fitted dusty-blue ribbed knit dress with a high round crew neckline closed at the throat, long sleeves, thin tan belt, bare legs, the brown shoulder bag still on her shoulder, looking at his back with a hesitant expression. Exactly two people.

### G1 · `d30_g1_telefono.webp`
> The couple's bedroom from the first image, same bed, wardrobe, mirror, window and bedside tables, now at night in warm lamplight: light, airy watercolor, NOT a dark digital painting. Sara in a loose pale oversized T-shirt, bare legs, sits on the edge of the bed holding her phone in both hands, the screen glow soft on her face (screen not visible), thoughtful, a little undecided. The other side of the bed is empty, its pillow smooth and untouched. Only one person.

### V1 · `d30_v1_foglio.webp`
> Use the first image only for the room: the same living room with its teal sofa, bookshelves with small string lights, floor lamp and window; ignore the people and clothes in it. Warm evening, medium shot closer on the sofa. Josh in a plain grey T-shirt, black glasses on, sits holding one creased sheet of paper carefully by its corners, looking sideways at the young woman, shy and hopeful. Sara in her soft cream jumper with a round neckline and blue jeans sits beside him with her feet tucked under her, turned towards him, curious, a small kind smile. The writing on the sheet is blurred and unreadable. Exactly two people.

### V2 · `d30_v2_matita.webp`
> Same sofa, lamp, clothes and evening as the first image, closer shot. The young man is slim and slight as in his character sheet, thin arms, no visible muscles, narrow shoulders. The two of them lean their heads together over the creased sheet, laid on a hardback book on the young woman's knees. Sara is writing on it with a short pencil, several lines already crossed out, concentrated and amused, lips about to smile. Josh points at one line with his index finger, mid-objection, eyebrows raised, black glasses slipping a little. Writing blurred and unreadable. Exactly two people.

### V3 · `d30_v3_legge.webp`
> Same living room, sofa, lamp, clothes and evening as the first image, wider shot. The young man is slim and slight as in his character sheet, thin arms, no visible muscles, narrow shoulders. Josh stands in the middle of the room in his grey T-shirt and socks, reading solemnly from the creased sheet held in one hand, the other hand flat on his chest, chin raised, completely serious. Sara sits on the sofa with her feet tucked under her, looking up at him, a soft attentive smile, not laughing. Writing blurred and unreadable. Exactly two people.
