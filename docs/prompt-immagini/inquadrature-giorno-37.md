# Inquadrature del giorno 37 — «Table for Two»

Scheda: [giorno37-scheda-2026-12-15.md](../narrative/giorno37-scheda-2026-12-15.md). Codice: `game/episodio3/ep3_giorno37.rpy`, `game/percorsi/inchiesta_caselle.rpy` (`inchiesta_fotografo_gaston`, `inchiesta_prestito`), `game/percorsi/howard_abito.rpy` (`dal_guardaroba`), `game/percorsi/howard_faccende.rpy` (`howard_tre_faccende`).
**29 immagini (di cui 6 per le faccende 9–11) e 1 video.** Le ultime tre (C5, C6, H8) sono state aggiunte il 15/12 per coprire due tratti di dialogo senza CG; non sono ancora collegate nel codice. Le genera Jody con Mage o Imagen, una alla volta. Le approvate vanno in `game/images/cg/ep3/`, le faccende in `game/images/cg/ep2/` come le altre e il video in `game/images/video/ep3/` (senza audio: il battito lo mette il gioco).

**Ordine di lavoro:** prima C3 e il video V1, che reggono il ramo speciale di Hugo. Poi le immagini che vedono tutti (A1, C1, C2, C4, G1). Poi i rami: Howard (H0, H3, H5, H6, H7 e le faccende), Darius (E1–E5) e l'inchiesta (B1–B4).

**Riusate così come sono:** `ep3/d32_howard_porta.webp` (pianerottolo), `ep3/d34_h2_howard_nero.webp` (prova dell'abito: è «in daylight» ma qui si vede di sera, e Jody ha deciso di accettarlo), le CG di Howard dell'ep. 1 e dell'ep. 2 (porta, casa, regalo, rientro, faccende 1–8).

**Mancano da prima, non da generare ora:** le faccende con le tenute seminuda e nuda non hanno CG in nessun giorno. Il gioco mostra la casa di Howard.

**Regola 0:** nessuna deroga. **A4:** in C1–C4 e nel video Sara resta la figura più nitida. **B2:** foto in bianco e nero di sette anni fa; Magnus riconoscibile, la ragazza no (è di spalle o di tre quarti). Sono le uniche CG con scritte leggibili: l'etichetta della scatola in B1, la parola «paid» in B3 e «Wednesday?» in H6. Vietati nei prompt le parole che invecchiano («adult», «mature»).

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

In B1, B3 e H6 togli «No readable text» e scrivi la parola tra virgolette nel prompt.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Hugo | `hugo_acquerello_candidato_v2.webp` | Hugo, exactly as in the reference, dark tailored suit, calm and amused |
| Howard | `howard_ritratto.webp` + `howard_acquerello_candidato.webp` | Howard, exactly as in the reference, old cardigan |
| Darius | `darius_acquerello_candidato.webp` | Darius, exactly as in the reference, casual clothes |
| Dawn | `dawn_acquerello_riferimento.webp` | Solo voce: non compare (B3 mostra Sara al telefono) |
| Magnus | `magnus_ritratto.webp` + `magnus_acquerello_candidato_v2.jpg` | Magnus seven years younger, about 64, silver hair, exactly as in the reference |
| Fotografo | nessuno | A weary newspaper photographer in his fifties, cardigan over a creased shirt, reading glasses pushed up on his head |

## Abiti

- **Sara di giorno (B1–B4, C1–C4, H0, H3):** camicetta crema e jeans, come `ep3/d32_c1_archivio_foto.webp`. Di sera, se resta così da Howard, non si cambia.
- **Mattina (A1):** vestaglia, come `ep3/d33_n1_colazione.webp`. **Sera con Darius (E1–E5):** maglione morbido. **Notte (G1):** top verde salvia, come `ep3/d36_h1_notte.webp`.
- **Faccende (9–11, H5):** divisa da cameriera, `classica` o `sexy`, identica alle CG `ep2/howard_faccenda_08_*.webp`.
- **Josh:** A1 camicia e cravatta; E1 e E2 canovaccio sulla spalla; E4 grembiule; G1 maglietta.
- **Hugo:** abito scuro; in C4 il cappotto scuro.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d37_c3_caffe.webp` | Due caffè sulla tovaglia: Hugo gira il cucchiaino e la guarda, Sara dritta con le mani in grembo. Primo fotogramma del video | `ep3/d37_c1_hugo_tavolo.webp` (se già fatta) o `ristorante.webp`, Hugo, Sara |
| ✅ | `d37_v1_hugo_sguardi.webm` | **Video:** occhi di lui, occhi di lei, labbra di lui, labbra di lei. Quattro primi piani tagliati netti, nessuno parla | primo fotogramma C3 |
| ✅ | `d37_a1_toast.webp` | Colazione: Josh in camicia e cravatta mangia un toast in piedi; Sara al tavolo in vestaglia con la tazza | `ep3/d33_n1_colazione.webp`, `casa_cucina.webp`, Josh, Sara |
| ✅ | `d37_c1_hugo_tavolo.webp` | Ristorante antiquato a pranzo, tovaglie bianche: Hugo in piedi al tavolo d'angolo, Sara arriva sfilandosi il cappotto | `ristorante.webp`, Hugo, Sara |
| ✅ | `d37_c2_menu.webp` | Hugo tende la mano verso il menu di Sara; lei a metà lettura | `ep3/d37_c1_hugo_tavolo.webp`, Hugo, Sara |
| ✅ | `d37_c4_saluto.webp` | Marciapiede davanti alla banca: Hugo in cappotto le stringe la mano come a un cliente, un attimo di troppo | `ep3/d37_c1_hugo_tavolo.webp`, Hugo, Sara |
| ✅ | `d37_c5_grazie.webp` | Pranzo, Hugo ringrazia per il discorso: alza appena il calice, quasi un brindisi; Sara sorpresa, la forchetta ferma | `ep3/d37_c2_menu.webp`, Hugo, Sara |
| ✅ | `d37_c6_cinque_anni.webp` | Hugo appoggiato allo schienale la guarda dritta: «dove ti vedi fra cinque anni»; Sara risponde a testa alta, il mento appena sollevato | `ep3/d37_c2_menu.webp`, Hugo, Sara |
| ✅ | `d37_g1_notte.webp` | Camera al buio: Josh dorme supino con le mani giunte sul petto, Sara sveglia col telefono acceso | `ep3/d36_h1_notte.webp`, Josh, Sara |
| ✅ | `d37_b1_provini.webp` | Ufficio foto: il fotografo regge una scatola da scarpe con l'etichetta, provini sul tavolo luminoso, Sara con la lente | `redazione.webp`, `ep3/d32_c1_archivio_foto.webp`, Sara |
| ✅ | `d37_b2_fotogramma.webp` | Foto in bianco e nero ingrandita: corridoio di servizio, Magnus sui 64 tiene per il polso una ragazza in abito prestato | Magnus |
| ✅ | `d37_b3_dawn.webp` | Sara alla scrivania col telefono all'orecchio, il blocco aperto su una parola sottolineata: «paid» | `ep3/d36_b1_segretario.webp`, Sara |
| ✅ | `d37_b4_didascalie.webp` | Scrivania: trenta foto lucide di Greene a ventaglio attorno alla tastiera, una didascalia a metà sullo schermo | `ep3/d36_b3_aggettivi.webp`, Sara |
| ✅ | `d37_h0_bagno.webp` | Il bagnetto di Howard: lampadina nuda, l'abito lungo appeso alla porta, Sara allo specchio si sistema i capelli | `casa_howard.webp`, Sara |
| ✅ | `d37_h3_uscita.webp` | Porta di Howard: lui tiene la porta con un piccolo inchino, Sara esce in camicetta e jeans con l'abito piegato sul braccio | `pianerottolo.webp`, `ep3/d32_howard_porta.webp`, Howard, Sara |
| ✅ | `d37_h5_tre_uscita.webp` | Stessa porta e stesso inchino; Sara esce ancora in divisa e ride di sé | `ep3/d37_h3_uscita.webp`, `ep2/howard_faccenda_08_classica.webp`, Howard, Sara |
| ✅ | `d37_h6_calendario.webp` | Calendario di carta vicino al frigo: tre righe sotto la data di oggi e, più piccolo, «Wednesday?»; la mano di Howard con la matita | `casa_howard.webp`, Howard |
| ✅ | `d37_h7_te.webp` | Cucinino di Howard la sera: due tazze nuove, Howard racconta gesticolando, Sara col mento sul palmo | `casa_howard.webp`, Howard, Sara |
| ✅ | `d37_h8_abito_richiesta.webp` | Pianerottolo, Howard non lascia la porta e racconta con le mani il programma sui balli di una volta, le donne in lungo che scendono le scale; Sara in camicetta e jeans lo ascolta | `ep3/d37_h3_uscita.webp`, `ep3/d32_howard_porta.webp`, Howard, Sara |
| ✅ | `howard_faccenda_09_classica.webp` | Asciugamani lavati a mano: Sara strizza un asciugamano pesante sopra il lavandino | `ep2/howard_faccenda_07_classica.webp`, Sara |
| ✅ | `howard_faccenda_09_sexy.webp` | Come sopra, divisa corta | `ep2/howard_faccenda_07_sexy.webp`, Sara |
| ✅ | `howard_faccenda_10_classica.webp` | Letto rifatto: Sara solleva l'angolo del materasso e infila il lenzuolo pulito | `ep2/howard_faccenda_08_classica.webp`, `casa_howard.webp`, Sara |
| ✅ | `howard_faccenda_10_sexy.webp` | Come sopra, divisa corta | `ep2/howard_faccenda_08_sexy.webp`, `casa_howard.webp`, Sara |
| ✅ | `howard_faccenda_11_classica.webp` | Frigo: i cassetti nel lavello, Sara chinata dentro il frigo a strofinare i ripiani | `ep2/howard_faccenda_02_classica.webp`, Sara |
| ✅ | `howard_faccenda_11_sexy.webp` | Come sopra, divisa corta | `ep2/howard_faccenda_02_sexy.webp`, Sara |
| ✅ | `d37_e1_cena.webp` | Tavola per tre: pasta cremosa con una sola foglia di basilico, vino dall'etichetta vistosa; Darius in calzini, Josh serve fiero, Sara in maglione ride | `casa_cucina.webp`, Darius, Josh, Sara |
| ✅ | `d37_e2_finestra.webp` | Finestra della cucina di notte: Sara e Darius guardano la finestra accesa di fronte (una coppia che lava i piatti); Josh sulla porta col canovaccio | `ep3/d37_e1_cena.webp`, Darius, Josh, Sara |
| ✅ | `d37_e3_invito.webp` | Ingresso: Darius alla porta con una scarpa infilata e l'altra in mano, si volta verso Josh e Sara; Josh appoggiato al muro sorride | `casa_soggiorno_sera.webp`, Darius, Josh, Sara |
| ✅ | `d37_e4_trapano.webp` | Porta di casa di notte: Darius sullo zerbino porge un trapano in un sacchetto; Josh col grembiule lo prende, Sara dietro saluta | `casa_soggiorno_sera.webp`, Darius, Josh, Sara |
| ✅ | `d37_e5_divano.webp` | Divano: Josh col piatto sulle ginocchia racconta gesticolando, Sara accanto ascolta e sorride; il trapano sul tavolo in fondo | `casa_soggiorno_sera.webp`, Josh, Sara |

## Prompt

### C3 · `d37_c3_caffe.webp`
> The quiet old-fashioned restaurant of the first image, end of lunch, heavy white tablecloth. Two small coffee cups. Hugo, in a dark tailored suit, slowly stirs his coffee and keeps his eyes on the woman across the table, a faint amused stillness. Sara, in a cream blouse, sits very straight with her hands in her lap, looking down at her cup, lips pressed together, cheeks faintly warm. Sara is the sharpest and brightest figure. Still and charged. Exactly two people.

### V1 · `d37_v1_hugo_sguardi.webm`
> Starting from the supplied frame, four quick extreme close-ups, each held about one second, cut hard with no camera movement between them: Hugo's eyes, steady and amused; Sara's eyes, brown, looking up and then away; Hugo's lips, closed, the corner barely lifting; Sara's lips, slightly parted, one breath. Soft watercolor texture throughout, warm restaurant light. No speech, no text.

### A1 · `d37_a1_toast.webp`
> The kitchen of the second image in grey morning light. Josh, in a white shirt and a loosened tie, eats a slice of toast standing up by the counter, already half turned to leave. Sara, in the dressing gown of the first image, sits at the table with a mug in both hands, watching him with a small fond smile. Exactly two people.

### C1 · `d37_c1_hugo_tavolo.webp`
> A quiet, old-fashioned restaurant at lunchtime, the room of the first image: heavy white tablecloths, dark wood, few diners blurred in the background. Hugo, in a dark tailored suit, stands beside a corner table with one hand resting on the back of a chair. Sara arrives in a cream blouse and jeans, slipping her coat from her shoulders, chin up. Sara is the sharpest and brightest figure. Exactly two people in focus.

### C2 · `d37_c2_menu.webp`
> The same corner table and light as the first image. Hugo, seated, holds out his open hand across the tablecloth for the menu, his own already gone. Sara, in a cream blouse, holds her open menu, caught halfway through reading it, eyebrows slightly raised. Exactly two people in focus.

### C4 · `d37_c4_saluto.webp`
> A city pavement at early afternoon outside a bank's tall stone doors. Hugo, in a dark overcoat over his suit, shakes Sara's hand formally as if she were a client, holding it a moment too long. Sara, in a cream blouse and jeans with her coat on, looks up at him, unreadable. Sara is the sharpest figure. Exactly two people in focus.

### C5 · `d37_c5_grazie.webp`
> The same corner table and light as the first image. Hugo, seated, lifts his wine glass a few centimetres off the white tablecloth, almost a toast, his face calm and amused. Sara, in a cream blouse, is surprised, her fork stopped halfway to her plate, a half-smile starting. Sara is the sharpest and brightest figure. Exactly two people in focus.

### C6 · `d37_c6_cinque_anni.webp`
> The same corner table and light as the first image. Hugo leans back in his chair, arms loosely folded, looking straight at Sara across the tablecloth with a faint, assessing smile. Sara, in a cream blouse, answers with her chin lifted and one hand resting beside her plate, steady and a little defiant. Sara is the sharpest and brightest figure. Exactly two people in focus.

### G1 · `d37_g1_notte.webp`
> The dark bedroom of the first image at night. Josh, in a T-shirt, without his glasses, sleeps on his back with his hands folded on his chest, peaceful. Beside him Sara lies awake in a sage green top, on her side, her phone glowing softly on her face, eyes open and thoughtful. Exactly two people.

### B1 · `d37_b1_provini.webp`
> A cramped newspaper photo desk off the newsroom of the first image, a glowing light box on the table. A weary photographer in his fifties, cardigan over a creased shirt, reading glasses pushed up on his head, holds an old shoebox labelled in biro «GASTON / ROWING / SPRING». Strips of black-and-white contact sheets lie spread on the light box. Sara, in a cream blouse and jeans, bends over them with a photographer's loupe to her eye. Exactly two people. The only readable text is the label on the box.

### B2 · `d37_b2_fotogramma.webp`
> A single black-and-white photograph, enlarged and grainy, filling the frame like a print on a light box. Seven years ago, a narrow hotel service corridor with trolleys and a swing door. A tall man of about sixty-four with silver hair in a dinner jacket, recognizable as the man in the reference, holds a young dark-haired woman by the wrist, not roughly. She is seen from behind and in three-quarter, up on her toes, in a borrowed-looking evening dress slightly too long for her, talking close to him. Her face is not visible. Exactly two people.

### B3 · `d37_b3_dawn.webp`
> The newsroom desk of the first image. Sara, in a cream blouse, presses a phone to her ear and listens hard, eyes down. Her notebook lies open in front of her on a single handwritten word, underlined twice: «paid». Her pen rests across the page. Exactly one person. The only readable text is that word.

### B4 · `d37_b4_didascalie.webp`
> The newsroom desk of the first image in midday light. Sara, in a cream blouse, sits at her keyboard with thirty glossy photographs of the same smiling grey-haired man fanned out around it, a caption half-typed on the screen (illegible), one eyebrow raised in weary amusement. Exactly one person.

### H0 · `d37_h0_bagno.webp`
> A tiny, old-fashioned bathroom in the flat of the first image: chipped tiles, a bare bulb lit overhead. A long black gown hangs on a wooden hanger hooked over the back of the door. Sara, in a cream blouse and jeans, is reflected in the small mirror above the basin, smoothing her hair with both hands, a little nervous. Exactly one person.

### H3 · `d37_h3_uscita.webp`
> The landing and front door of the first and second images in the evening. Howard, in his cardigan, holds his door wide with a small old-fashioned bow, as if it were a car door. Sara steps out in a cream blouse and jeans, the long black gown folded over her arm on its hanger, smiling despite herself. Exactly two people.

### H5 · `d37_h5_tre_uscita.webp`
> The same door, landing, light and bow as the first image. Sara steps out still wearing the maid uniform of the second image, a little dishevelled after an evening of work, laughing at herself with one hand over her mouth. Howard bows, delighted. Exactly two people.

### H6 · `d37_h6_calendario.webp`
> A small cluttered kitchen in the evening, the flat of the first image. Close on a paper wall calendar pinned beside an old fridge. Under today's date three short pencil lines, and underneath, in smaller handwriting, «Wednesday?». An old man's hand in a cardigan sleeve still holds the pencil against the paper. Only the hand is visible. The only readable text is «Wednesday?».

### H7 · `d37_h7_te.webp`
> Howard's small kitchen table in the evening, the flat of the first image, under a warm lamp. Two matching new cups of tea. Howard, in his cardigan, talks with his hands, lit up by his own story. Sara, in a cream blouse, listens with her chin on her palm and a soft smile. Exactly two people.

### H8 · `d37_h8_abito_richiesta.webp`
> The landing and front door of the first and second images in the evening. Howard, in his cardigan, keeps one hand on his half-open door and tells his story with the other, tracing a long gown sweeping down a staircase in the air, eyes bright with memory. Sara, in a cream blouse and jeans, listens with her head tilted, gentle and a little moved. Exactly two people.

### Faccenda 9 · `howard_faccenda_09_classica.webp` e `_sexy`
> The bathroom of the first image in the evening, the same framing, light and maid uniform as the first image. Sara stands at the basin and wrings out a heavy wet towel with both hands, water running back into the basin, a pile of washed towels beside her. Concentrated, a strand of hair across her face. Exactly one person.

### Faccenda 10 · `howard_faccenda_10_classica.webp` e `_sexy`
> Howard's small bedroom in the evening, the same maid uniform as the first image. Sara lifts the corner of the mattress with one arm and tucks a clean white sheet underneath with the other, the old sheets in a heap on the floor. Exactly one person.

### Faccenda 11 · `howard_faccenda_11_classica.webp` e `_sexy`
> Howard's small kitchen in the evening, the same maid uniform as the first image. The fridge stands open and empty; its plastic drawers are stacked in the sink. Sara bends into the fridge, scrubbing the shelves with a cloth. Exactly one person.

Per le versioni `_sexy` usa lo stesso prompt e allega l'omologa `_sexy` del giorno prima. Cambia solo la divisa, identica a quella del riferimento.

### E1 · `d37_e1_cena.webp`
> The kitchen of the first image in the evening, the table laid for three. A pan of creamy pasta with a single basil leaf on top, a bottle of wine with a showy label. Darius, in his socks and casual clothes, pulls out a chair. Josh, a tea towel over his shoulder, proudly serves. Sara, in a soft jumper, laughs. Warm and loose. Exactly three people.

### E2 · `d37_e2_finestra.webp`
> The kitchen window of the first image at night. Sara, in the soft jumper, and Darius stand side by side, leaning towards the glass and looking across the street at a lit window in the building opposite, where a couple are washing up. In the doorway behind them, Josh, with a tea towel over his shoulder, watches them. Exactly three people in focus.

### E3 · `d37_e3_invito.webp`
> The flat's narrow hallway late in the evening, warm lamp light. Darius stands by the front door with one trainer on and the other in his hand, turned back towards the others, mid-sentence. Josh leans on the wall, smiling. Sara, in a soft jumper, stands beside Josh, listening. Exactly three people.

### E4 · `d37_e4_trapano.webp`
> The flat's front door at night, the hallway of the first image. Darius, in a jacket, on the doormat, holds out a power drill in a carrier bag. Josh, in an apron, takes it with both hands. Behind him Sara, in a soft jumper, waves. Exactly three people.

### E5 · `d37_e5_divano.webp`
> The living room of the first image in the evening. Josh, on the sofa with a plate on his knees, gestures enthusiastically while he talks. Sara sits beside him with her own plate, in a soft jumper, smiling and listening. In the background, on the kitchen table, a power drill in a carrier bag. Exactly two people.

## Controllo

- **C3** accettata con difetti (Jody, 15/12/2026): Sara ha gli occhi chiusi invece di guardare la tazza, è un po' staccata dal tavolo e non spicca più di Hugo come figura più nitida. Hugo in tweed marrone come nel riferimento.
- **A1** accettata con difetti (Jody, 15/12/2026): la vestaglia di Sara è aperta con scollatura profonda e pigiama slacciato (in d33 era chiuso); Josh ha una borsa a tracolla non prevista e capelli più ricci del character sheet.
- **H0** accettata con difetti (Jody, 15/12/2026): una piccola firma/filigrana illeggibile in basso a destra, sullo sgabello (circa x 1570–1640, y 910), non ritoccata; seno di Sara molto grande nel riflesso.
- **H6** accettata con difetti (Jody, 15/12/2026): piccola firma/filigrana chiara in basso a destra, sulla manica del cardigan (circa x 1580–1650, y 915), non ritoccata; solo due righe a matita invece di tre.
- **H7** accettata con difetti (Jody, 15/12/2026): piccola firma/filigrana chiara in basso a destra (circa x 1570–1640, y 915), non ritoccata.
- **Faccenda 9 sexy** accettata con differenze dalla 07 sexy (Jody, 15/12/2026): scollo molto più profondo, bretelle del reggicalze visibili, gonna sollevata dietro.
- **Faccenda 10 sexy** accettata con differenze dalla 08 sexy (Jody, 15/12/2026): scollo molto profondo, una bretella del reggicalze visibile. Generata come classica per errore e riusata come sexy; la classica va rifatta.
- **V1** accettato con differenze (Jody, 15/12/2026): dura 14,4 s invece di circa 4 s (ogni scatto 3–4 s); volto di Hugo con rughe e sorriso un po' caricaturali. Audio tolto, convertito in webm.
