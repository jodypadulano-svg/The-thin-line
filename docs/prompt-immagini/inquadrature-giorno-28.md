# Inquadrature del giorno 28 — «Sunday Best»

Decisioni: [registro](../decisioni.md), «Giorno 28» (03/12); [scheda](../narrative/giorno28-scheda-2026-12-03.md). Codice: `game/episodio2/ep2_giorno28.rpy`.
**35 CG nuove (5 aggiunte il 04/12: E2a–E2d nella scena con Josh, F2b il culmine), 2 riferimenti di luogo nuovi, 1 video. Fatte: 0/30 CG, 2/2 riferimenti (L2 il 03/12: stessa lampada a cupola della sala, tavolino con due sedie a sinistra; L1 il 03/12: tavola apparecchiata per sei, la cucina si intravede dalla porta con mobili di legno chiaro e piastrelle bianche).** Ogni giocata vede solo una parte: un solo abito della mattina (A1), C2 solo con Corruption ≥ 40, uno fra D1 «gentile» e «audace», D2–D3 solo con il biglietto (D3 solo se Sara lo racconta), uno fra E4 «rassicura» e «delusa», G3 solo senza «non come prima». Il montaggio della masturbazione riusa i **volti già esistenti** (Jody 03/12, elenco in fondo): nessuna CG nuova per quelli. Il montaggio finale (M1–M7) è per tutti.

Cartella base: `C:\Users\Jody\the-thin-line\`. Regole come nella [scheda del giorno 24](inquadrature-giorno-24.md#come-si-lavora-vale-per-qualunque-assistente): una immagine alla volta, riferimenti allegati in ordine, percentuale a ogni immagine, niente «adult» né «mature», 16:9 almeno 1344×768, `.webp` in `game/images/cg/ep2/`. Lezioni del 26–27: di notte «light, airy watercolor… NOT a dark digital painting»; Joanie senza lentiggini; «no comic symbols, no manga motion lines».

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre per primo) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Sally | `sally_acquerello_riferimento.webp` (solo questo: sostituisce il candidato e le CG del 14, Jody 03/12) | Sally, 49, Sara's mother, exactly as in the reference: dark hair streaked with grey in a low chignon, brown eyes, red lipstick, pearl necklace, reading glasses on a chain, very large breasts (Sara takes after her), curvy, composed, neat, a little severe, matronly elegance |
| Andrew | `andrew_acquerello_candidato_v2.webp` + CG `ep2/d14_02_tavola.webp` | Andrew, 50, Sara's father, exactly as in the reference: shy, slightly awkward, kind eyes |
| Magnus | `magnus_acquerello_candidato_v2.jpg` | Magnus, 71, exactly as in the reference |
| Jacob | `jacob_acquerello_riferimento.webp` | Jacob, 31, exactly as in the reference, very tall |
| Darius | `darius_acquerello_candidato.webp` | Darius, 25, exactly as in the reference |
| Daniel | `daniel_acquerello_candidato.webp` | Daniel, 43, exactly as in the reference |
| Roberta | `roberta_acquerello_riferimento.webp` | Roberta, 27, exactly as in the reference |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |
| Simon | `simon_acquerello_candidato.webp` | Simon, 30, exactly as in the reference, athletic, very tall |

## Luoghi (`riferimenti/luoghi/`)

- **Nuovi, da fare per primi:** `casa_genitori_sala.webp` (L1) e `casa_genitori_cucina.webp` (L2), la casa di Sally e Andrew. Poi si allegano a B1–C2.
- Camera di Sara e Josh: `casa_camera_mattina.webp` (A1, E1–F3 di pomeriggio e sera, H1 di notte). Soggiorno: `casa_soggiorno_sera.webp` (D1–D3 di pomeriggio, G2–G3). Cucina: `casa_cucina.webp` (G1). Pianerottolo: `pianerottolo.webp` (A2; la porta verde di Howard).
- Montaggio: studio di Magnus senza riferimento (descritto); `auto_notte.webp` (M3); casa di Darius senza riferimento; `villa_daniel_salone.webp` (M5); camera di Roberta senza riferimento; `palestra_sala.webp` (M7).

## Abiti

- **Sara, mattina e pranzo** (stesso abito per A1, B1–C2, E1–E4): fascia bassa o «brava ragazza» → abito blu scuro col collo alto e cardigan; fascia intermedia → **l'abito della domenica del 14** (allegare `ep2/d14_04_vestito.webp`); fascia alta → **abito nero aderente in maglia, scollo quadrato, sopra il ginocchio** (richiama la Sara in nero dello specchio del 27; il vinaccia a portafoglio è già l'abito del 14). **Nel codice A1, A2, B1, B2, C1 ed E1 hanno tre varianti; C2 (solo fascia alta, abito nero) ed E3–E4 sono una sola immagine per tutte le fasce:** generarle con l'abito del 14 (intermedio); le varianti per fascia restano un'aggiunta da decidere (vedi domanda in fondo). **Pomeriggio e sera:** maglione crema e jeans del foglio v2. **A letto:** maglietta larga.
- **Josh:** camicia azzurra e maglione blu per il pranzo; in casa maglietta grigia. **Sally:** camicetta e gonna sobrie, filo di perle. **Andrew:** gilet di lana sopra la camicia.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `casa_genitori_sala.webp` (L1, in `riferimenti/luoghi/`) | Sala da pranzo piccola e ordinata, tende di pizzo, orologio a muro, tavola per quattro | — |
| ✅ | `casa_genitori_cucina.webp` (L2, in `riferimenti/luoghi/`) | Cucina vecchiotta e pulitissima, lavello sotto la finestra | L1 |
| ✅ | `d28_a1_abito_sobrio.webp` | Sara allo specchio della camera, abito blu col collo alto, cardigan sul braccio, si mette un orecchino | `casa_camera_mattina.webp`, Sara |
| ✅ | `d28_a1_abito_14.webp` | Stessa posa, l'abito del 14, si liscia la scollatura con mezzo sorriso | A1 sobrio, `ep2/d14_04_vestito.webp`, Sara |
| ✅ | `d28_a1_abito_deciso.webp` | Stessa posa, abito nero aderente in maglia, scollo quadrato, sguardo sicuro | A1 sobrio, Sara |
| ✅ | `d28_a2_scatoloni_sobrio.webp`, `_14.webp`, `_deciso.webp` (una per abito, come A1) | Pianerottolo: due scatoloni chiusi col nastro accanto alla porta verde di Howard; Josh li scavalca con le chiavi in mano, Sara dietro | `pianerottolo.webp`, Josh, Sara |
| ✅ | `d28_b1_tavola_sobrio.webp`, `_14.webp`, `_deciso.webp` (una per abito, come A1) | Pranzo: Sally serve a capotavola, Andrew di fronte, Sara e Josh vicini | L1, Sally, Andrew, Josh, Sara |
| ✅ | `d28_b2_giornalino_sobrio.webp`, `_14.webp`, `_deciso.webp` (una per abito, come A1) | Andrew racconta con le mani alzate, ridendo timido; Sara si copre il viso, Josh piegato dal ridere, Sally lo corregge | B1, Andrew, Sally, Josh, Sara |
| ✅ | `d28_c1_lavello_sobrio.webp`, `_14.webp`, `_deciso.webp` (una per abito, come A1) | Sara e Sally al lavello, maniche arrotolate, Sara con lo strofinaccio | L2, Sally, Sara |
| ✅ | `d28_c2_sally_guarda.webp` | **Solo fascia alta.** Sally si gira a guardare Sara davvero, un piatto bagnato dimenticato in mano; non disapprova, quasi curiosa | C1, Sally, Sara |
| ✅ | `d28_d1_scrive_gentile.webp` | **Brava ragazza.** Sara alla scrivania, pagina ordinata, espressione un po' dubbiosa | `casa_soggiorno_sera.webp`, Sara |
| ✅ | `d28_d1_scrive_audace.webp` | **Altrimenti.** Sara scrive veloce, protesa verso lo schermo, sorpresa delle proprie parole, matita fra i denti | `casa_soggiorno_sera.webp`, Sara |
| ✅ | `d28_d2_josh_tazze.webp` | **Solo col biglietto.** Josh sulla porta dello studio con due tazze di tè; Sara alla scrivania, la mano sul taccuino chiuso | D1 audace, Josh, Sara |
| ✅ | `d28_d3_josh_paura.webp` | **Biglietto detto.** Josh seduto sul bordo della scrivania tiene la mano di Sara fra le sue, spaventato per lei | D2, Josh, Sara |
| ✅ | `d28_e1_inizio.webp` (**una sola per tutte le fasce, Jody 04/12**; le tre varianti `_sobrio`, `_14`, `_deciso` non si usano più) | Tardo pomeriggio, luce arancione: Sara in intimo sopra Josh (maglietta grigia, boxer), ridono baciandosi, gli occhiali di lui sul comodino; l'abito è già a terra | `casa_camera_mattina.webp`, Josh, Sara |
| ✅ | `d28_e2a_spogliarsi.webp` | **Jody 04/12.** Sara in intimo seduta sul letto ride con la mano all'orecchio; Josh senza occhiali le libera l'orecchino | `d28_e1_inizio.webp`, Josh, Sara |
| ✅ | `d28_e2b_preliminari.webp` | **18+.** Sara nuda sdraiata, sorride al soffitto, la mano nei capelli di Josh che la bacia fra le cosce (volto di lui nascosto) | E2a, Josh, Sara |
| ✅ | `d28_e2c_vieni_qui.webp` | Josh (nudo come nella E2b; Jody 04/12: nudo in tutte le E2 dalla E2b) accanto a lei sui cuscini, rosso, senza occhiali, sorride fiero; Sara ride nel bacio, la mano che scende sul suo ventre (nulla di esplicito su di lui, F3) | E2b, Josh, Sara |
| ✅ | `d28_e2d_soffitto.webp` | **Tenuta senza lenzuolo e con una seconda finestra (Jody 04/12, eccezione F3).** Sdraiati fianco a fianco, staccati, guardano il soffitto; luce che passa dall'arancione al pallido | E2c, Josh, Sara |
| ✅ | `d28_e3_bordo_letto.webp` | Josh seduto sul bordo del letto di spalle, testa bassa, mano sugli occhi; Sara dietro fra le lenzuola | E1, Josh, Sara |
| ✅ | `d28_e4_rassicura.webp` | Sara in ginocchio dietro Josh, le braccia sulle sue spalle, guancia contro la sua, sorride; la mano di lui sul suo polso | E3, Josh, Sara |
| ✅ | `d28_e4_delusa.webp` | Sara seduta contro la testiera col lenzuolo al petto, guarda il soffitto; Josh si rimette la camicia ai piedi del letto | E3, Josh, Sara |
| ✅ | `d28_f1_sola.webp` | Sara sola sul letto nella luce blu della sera, lenzuola sfatte, occhi socchiusi, sorriso privato | E1, Sara |
| ✅ | `d28_f2_sara_sola.webp` | **18+, montaggio.** Sara sola si dà piacere sotto il lenzuolo, testa all'indietro sul cuscino, occhi chiusi, sorride; sensuale, illustrato (§7: sorride, nessun disagio) | F1, Sara |
| ✅ | `d28_f2b_culmine.webp` | **18+, Jody 04/12.** Il culmine dopo il montaggio: schiena inarcata, testa all'indietro, occhi chiusi, bocca aperta in un grido che diventa risata; parte insieme al suono `gemito_sara` | F2, Sara |
| ✅ | `d28_f3_dopo.webp` | Dopo: Sara sdraiata sui cuscini, accaldata, ride piano col braccio sugli occhi | F1, Sara |
| ✅ | `d28_g1_cena.webp` | Cucina di sera: Sara e Josh a tavola, pasta semplice, radio bassa, chiacchierano tranquilli | `casa_cucina.webp`, Josh, Sara |
| ✅ | `d28_g2_film.webp` | Divano al buio sotto una coperta, la luce della TV sui volti; Josh guarda di lato Sara per vedere se riconosce il film | `casa_soggiorno_sera.webp`, Josh, Sara |
| ✅ | `d28_g3_abbraccio.webp` | **Senza «non come prima».** Sara rannicchiata contro Josh, il mento di lui sulla sua testa, ciotola di popcorn spostata, sorridono | G2, Josh, Sara |
| ✅ | `d28_h1_dorme.webp` | Notte: Sara si addormenta su un fianco, Josh già addormentato, tende un po' aperte. **Stessa camera e stesso letto che vedrà il monitor** | `casa_camera_mattina.webp`, Josh, Sara |
| ✅ | `d28_m1_magnus_parete.webp` | **Montaggio.** Magnus solo nello studio buio, immobile davanti a una parete coperta di foto in bianco e nero, tutte sfocate; sguardo quasi predatorio (Jody 03/12) | Magnus |
| ✅ | `d28_m2_foto_cerchiata.webp` | **Montaggio.** Primo piano: fra le foto sfocate in bianco e nero, l'unica a fuoco e a colori è quella di Sara, cerchiata col pennarello rosso (Jody 03/12) | M1, Sara |
| ✅ | `d28_m3_jacob_guida.webp` | **Montaggio.** Jacob guida da solo di notte, luci della città sul parabrezza. Nient'altro (niente telefono, niente anello) | `auto_notte.webp`, Jacob |
| ✅ | `d28_m4_darius_legge.webp` | **Montaggio.** Darius in poltrona sotto una lampada legge un tascabile (*The Quiet Room*, titolo illeggibile), tazza accanto. Niente manoscritto | Darius, `ep2/d24_b1_darius_libro.webp` |
| ✅ | `d28_m5_daniel_piano.webp` | **Montaggio.** Daniel solo nella villa di notte suona il pianoforte a coda con virtuosismo e abbandono, occhi chiusi, maniche arrotolate | `villa_daniel_salone.webp`, Daniel |
| ✅ | `d28_m6_roberta_collare.webp` | **Montaggio.** Roberta di notte in camera si sfila serena un collare di pelle e lo posa sul comodino, la mano verso la lampada. Serena, non vittima | Roberta |
| ✅ | `d28_m7_joanie_simon.webp` | **Montaggio.** Joanie e Simon insieme nella palestra vuota dopo la chiusura, un momento intimo sotto una sola luce | `palestra_sala.webp`, Joanie, Simon |

**Video** `images/video/ep2/d28_monitor_live.webm` (Jody 03/12): stanza buia, l'unica luce è un monitor che mostra in diretta la camera di Sara dall'angolo alto (grana da videosorveglianza); Sara dorme, respira, si gira nel sonno. **Nessuno davanti al monitor**: niente mani, volti o oggetti che indichino chi guarda. Base: un fotogramma generato da H1 ripreso dall'alto, poi animato. Dura pochi secondi; la canzone `chiusura_ep2` continua sopra.

## Prompt

Ogni prompt va preceduto dalla frase fissa sopra; dove compare «Sara», «Josh» ecc. si usa la frase fissa intera del personaggio.

### L1 · `casa_genitori_sala.webp`
> Location reference, no people. The small dining room of a modest, carefully kept suburban house: a table for four with a white tablecloth and a gravy boat, lace curtains at a single window, a wall clock, a glass-fronted cabinet with good china, a door half open on a kitchen. Soft Sunday midday light, pastel palette, everything neat and slightly old-fashioned.

### L2 · `casa_genitori_cucina.webp`
> Location reference, no people, same house as the attached dining room: the kitchen glimpsed through its open door, with the same light honey-wood cabinets, small white wall tiles, glass jars on the shelves, a trailing plant and a bowl of oranges. A small old-fashioned kitchen, spotless: a ceramic sink under a window with lace café curtains and a potted geranium, a draining rack, tea towels folded on a rail, an old radio on the shelf. Afternoon light, pastel palette.

### A1 · `d28_a1_abito_sobrio.webp`
> Late Sunday morning in the couple's bedroom from the reference. Medium shot: Sara stands at the mirror in a navy dress with a high collar and long sleeves, a cardigan over her arm, fastening a small earring, calm and slightly prim. Soft daylight, quiet pastel palette.

### A1 · `d28_a1_abito_14.webp`
> Same framing as the attached image. Sara in the Sunday dress of the attached day-14 image, smoothing the neckline with one hand, a small half-smile at her reflection.

### A1 · `d28_a1_abito_deciso.webp`
> Same framing as the attached image. Sara in a fitted black knit dress with a square neckline, above the knee, bolder than her usual Sunday clothes, hair loose, looking at herself with quiet confidence, not posing. Not the wine-red dress.

### A2 · `d28_a2_scatoloni_sobrio.webp` · `_14` · `_deciso`
> The building's landing from the reference, late morning. Two closed cardboard boxes sealed with brown tape are stacked against the wall beside a green apartment door. Josh, car keys in hand, steps round them with exaggerated care, mouth open in a sigh; Sara behind him in her Sunday dress and coat, amused. Nobody else; the green door is shut.

### B1 · `d28_b1_tavola_sobrio.webp` · `_14` · `_deciso`
> Sunday lunch in the dining room of the attached reference. Wide shot of the table for four: Sally at the head serving roast with precise movements, Andrew opposite her with his elbows just lifted off the table, Sara and Josh side by side. The wall clock and lace curtains visible. Warm midday light, gentle and ordinary.

### B2 · `d28_b2_giornalino_sobrio.webp` · `_14` · `_deciso`
> Same table as the attached image, later in the meal. Andrew holds up both hands as he tells a story, laughing shyly; Sara hides her face in her hands, blushing, laughing; Josh leans back helpless with laughter, fork down; Sally raises one finger to correct a detail, the hint of a smile.

### C1 · `d28_c1_lavello_sobrio.webp` · `_14` · `_deciso`
> The kitchen of the attached reference after lunch. Sara and Sally side by side at the sink, sleeves rolled up, Sally washing, Sara holding a tea towel; steam from the hot water, voices of the dining room out of frame. Intimate medium shot, soft afternoon light.

### C2 · `d28_c2_sally_guarda.webp`
> Same kitchen as the attached image. Sally has turned to look at Sara properly, a wet plate forgotten in her hands; her face is not disapproving, almost curious, as if seeing her daughter for the first time. Sara meets her eyes, holding the tea towel. Close two-shot.

### D1 · `d28_d1_scrive_gentile.webp`
> Sunday afternoon at Sara's desk by the window in the living room reference. Sara in the cream jumper of the character sheet types on her laptop; the page on screen is unreadable but neat; her expression is slightly doubtful, lips pressed together. Calm pale light.

### D1 · `d28_d1_scrive_audace.webp`
> Same desk. Sara in the cream jumper leans towards the screen, typing fast, a pencil between her teeth, eyebrows raised in surprise at her own words, a glint of delight. Warm afternoon light.

### D2 · `d28_d2_josh_tazze.webp`
> Same room as the attached image. Josh leans in the doorway holding two mugs of tea, gentle and hesitant; Sara at the desk turns towards him, one hand resting on a closed notebook. Soft late-afternoon light.

### D3 · `d28_d3_josh_paura.webp`
> Same room. Josh sits on the edge of the desk, the mugs forgotten beside the laptop, holding Sara's hand in both of his, frightened for her; Sara looks up at him, serious. Close two-shot.

### E1 · `d28_e1_inizio_sobrio.webp` · `_14` · `_deciso`
> The couple's bedroom from the reference in low orange late-afternoon light. Sara and Josh on the bed kissing and laughing, her Sunday dress half unzipped at the back, his glasses folded on the bedside table. Tender, playful, intimate, nothing explicit.

### E2a · `d28_e2a_spogliarsi.webp`
> The couple's bedroom from the reference in low orange late-afternoon light, a moment after the attached image. Sara sits up on the rumpled bed in a simple cream bra and knickers, laughing, one hand at her ear; Josh in his grey T-shirt and boxers, without his glasses, kneels beside her carefully freeing her earring from her hair, both laughing. Tender, playful, intimate.

### E2b · `d28_e2b_preliminari.webp`
> Same bedroom and orange light as the attached image. Sara lies back naked on the tangled sheets, head on the pillow, smiling up at the ceiling with real pleasure, lips parted, one hand buried in Josh's messy hair; Josh, naked, lies between her thighs kissing her. Seen from the side at bed height; sensual and joyful, tasteful illustrated nudity.

### E2c · `d28_e2c_vieni_qui.webp`
> Same bedroom, the orange light softer. Josh lies beside Sara on the pillows, flushed, blinking without his glasses, grinning proudly; Sara, naked, half turned towards him, laughs into a kiss, Josh is naked like her; her hand slides down over his stomach and covers his groin. Warm, tender, playful; nothing explicit of him.

### E2d · `d28_e2d_soffitto.webp`
> Same bedroom, the light turning from orange to a paler, cooler tone. Sara and Josh lie side by side on their backs on the rumpled bed, a little apart, not touching, both looking up at the ceiling; the sheet across Sara's chest and over Josh's hips; Josh is naked under it. A quiet, suspended moment, no drama. Wide shot from the foot of the bed.

### E3 · `d28_e3_bordo_letto.webp`
> Same bedroom, the light starting to fade. Josh in his T-shirt sits on the edge of the bed with his back to Sara, head down, one hand over his eyes; Sara behind him among tangled sheets, sheet held to her chest, looking at his back. Quiet, nothing explicit.

### E4 · `d28_e4_rassicura.webp`
> Same scene. Sara kneels behind Josh on the bed with her arms round his shoulders and her cheek against his, smiling softly; his hand rests on her wrist and he leans back into her.

### E4 · `d28_e4_delusa.webp`
> Same bedroom. Sara sits against the headboard with the sheet pulled up to her chest, looking at the ceiling, lips pressed; Josh at the foot of the bed pulls his shirt on, not looking at her.

### F1 · `d28_f1_sola.webp`
> Same bedroom in blue evening light, Sara alone on the bed, sheets tangled, lying back on the pillows, eyes half closed, a slow private smile. A strip of warm kitchen light under the closed door.

### F2 · `d28_f2_sara_sola.webp`
> Same bedroom and light as the attached image. Sara alone, lying back on the pillows with her head tilted back, eyes closed, lips parted in a smile, one hand slipping beneath the sheet between her thighs, touching herself; sensual and joyful, tasteful illustrated nudity. Close medium shot.

### F2b · `d28_f2b_culmine.webp`
> Same bedroom and blue evening light as the attached image. Sara alone at the peak of pleasure: back arched off the tangled sheets, head thrown back into the pillow, eyes shut, mouth open in a cry that turns into a laugh, one hand gripping the sheet, skin flushed; joyful, ecstatic and sensual, tasteful illustrated nudity. Close medium shot.

### F3 · `d28_f3_dopo.webp`
> Same bedroom. Sara lies back on the pillows afterwards, flushed and glowing, laughing softly to herself with one arm over her eyes, the sheet drawn up.

### G1 · `d28_g1_cena.webp`
> Sunday evening in the couple's kitchen from the reference. Sara and Josh at the small table with two plates of simple pasta and glasses of wine, an old radio on low, talking easily, relaxed. Warm lamplight.

### G2 · `d28_g2_film.webp`
> The living room from the reference at night, lights off. Sara and Josh on the sofa under a blanket, the bluish glow of the TV on their faces (screen not visible); Josh glances sideways at Sara with hope, Sara sitting up in sudden recognition, a bowl of popcorn between them.

### G3 · `d28_g3_abbraccio.webp`
> Same sofa. Sara curled up against Josh, his chin resting on her head, the popcorn bowl moved to the far side, both watching the screen and smiling, sleepy and warm.

### H1 · `d28_h1_dorme.webp`
> The couple's bedroom from the reference at night, light, airy watercolor, NOT a dark digital painting. Sara in a loose T-shirt falls asleep on her side facing the camera, Josh already asleep behind her, curtains slightly open letting in a little street light. Peaceful.

### M1 · `d28_m1_magnus_parete.webp`
> A dim private study at night, dark wood, one green-shaded lamp. Magnus stands very still in front of a plaster wall covered with dozens of pinned black-and-white photographs, every one of them out of focus, faces and places unreadable blurs; seen in three-quarter profile, hands behind his back, eyes fixed on one point of the wall with an almost predatory calm, a thin patient smile. Leave generous margins left and right (the image will pan slowly).

### M2 · `d28_m2_foto_cerchiata.webp`
> Close-up of the same wall: among many pinned black-and-white photographs, all out of focus, one photograph is sharp and in colour: Sara, smiling, circled in red marker. Lamplight from the side.

### M3 · `d28_m3_jacob_guida.webp`
> Jacob driving alone at night in the car from the reference, seen from the passenger side, city lights sliding across his face and the windscreen, hands on the wheel, expression unreadable. Nothing else: no phone, no ring. Generous side margins for a slow pan.

### M4 · `d28_m4_darius_legge.webp`
> Darius at home at night in a worn armchair under a reading lamp, reading a paperback (title unreadable), a mug on the side table, absorbed and calm. A small lived-in flat. No manuscript, no papers.

### M5 · `d28_m5_daniel_piano.webp`
> The great room of Daniel's villa from the reference at night. Daniel alone at a grand piano, sleeves rolled up, eyes closed, playing with virtuosity and abandon, hands blurred over the keys, candlelight. Generous side margins for a slow pan.

### M6 · `d28_m6_roberta_collare.webp`
> A cosy bedroom at night. Roberta in a silk nightshirt sits on the edge of her bed, serenely unbuckling a soft leather collar from her neck and laying it on the bedside table, her other hand reaching for the lamp switch, a calm, contented expression. Not sad, not a victim.

### M7 · `d28_m7_joanie_simon.webp`
> The gym from the reference after closing, a single light over the mats. Joanie and Simon close together against the wall bars, foreheads touching, his hands at her waist, an intimate, secret moment. Light, airy watercolor at night.

## Volti riusati nel montaggio di Sara da sola (Jody 03/12)

Dal codice (`D28_VOLTI`): Josh `ep2/d23_g2_josh`, Simon `ep1/d2_14_simon_sorride`, Jacob `ep2/d19_23_jacob`, Darius `ep2/d14_09_caffe_darius`, Daniel `ep1/d13_10c_daniel_pp`, Joanie `ep1/d2_15_joanie_sussurra`, Magnus `ep1/d13_08_magnus`, Howard `ep2/howard_aiuto_normale`, Barbara `ep1/d1_04c_barbara_ride`, Hugo `ep2/d26_g1_hugo`, Roberta `ep1/d1_05b_roberta_sguardo`, Jessica `ep1/d1_06c_jessica_sognante`, Mark `ep2/d16_03_arrivo_mark`, Samantha e Andrew `ep2/d14_02_tavola`, Sally `ep2/d14_06_cucina`, Tess `ep2/d27_c1_tess`, Emma `ep1/d3_18_emma`, Dawn `ep2/d22_b2_dawn_arriva`. Oggi si mostrano intere; il ritaglio sul volto si aggiunge nel codice quando Jody avrà scelto le aree.

## Volti dedicati del montaggio (Jody 06/12)

Sette volti riusati non funzionano (il personaggio è piccolo, in gruppo o assente): si rifanno come CG dedicate `game/images/cg/ep2/d28_volto_<chiave>.webp`. Il codice (`ep2_d28_volto`) usa la dedicata appena esiste, altrimenti quella di `D28_VOLTI`. Ritratto del solo personaggio, vestito, a mezzo busto, che guarda verso chi guarda con un'espressione calda e intima, come Sara lo immagina; luce calda soffusa; nessun altro.

| Fatto | File | Chi |
|---|---|---|
| ✅ | `d28_volto_darius.webp` | Darius (generato in locale, ComfyUI FLUX 3 Klein, 06/12) |
| ✅ | `d28_volto_joanie.webp` | Joanie (locale, 06/12) |
| ✅ | `d28_volto_magnus.webp` | Magnus (locale, 06/12) |
| ✅ | `d28_volto_howard.webp` | Howard (locale, 06/12) |
| ✅ | `d28_volto_hugo.webp` | Hugo (locale, 06/12) |
| ✅ | `d28_volto_samantha.webp` | Samantha (locale, 06/12) |
| ✅ | `d28_volto_andrew.webp` | Andrew (locale, 06/12) |

## Da decidere con Jody
- E3–E4 con l'abito della fascia (tre varianti ciascuna) o un solo abito per tutti (oggi l'intermedio)?
- Volti: va bene mostrare le CG intere, o preferisci che li ritagli sul volto (con zoom come gli «sguardi»)?
