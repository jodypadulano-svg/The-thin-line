# Inquadrature del giorno 27 — «Double Exposure»

Decisioni: [registro](../decisioni.md), «Giorno 27» (02/12); [scheda](../narrative/giorno27-scheda-2026-12-02.md). Codice: `game/episodio2/ep2_giorno27.rpy`.
**15 CG nuove, tutte fatte (03/12).** A5 «5 o più» al secondo tentativo: nel primo il viso era nascosto e le orecchie rosse sembravano cornetti, con linee manga; nel prompt serve «no comic symbols, no manga motion lines». Da ritoccare eventualmente: Joanie con qualche lentiggine in D1 e D3 (la scheda dice nessuna); numeri delle piste leggibili in D1 e, appena, in D2. I flash del bilancio riusano CG già esistenti (jazz club, jukebox, palestra, Magnus, Barbara, ciondolo di Jessica, Howard, Joanie, inchiesta, Josh): nessuna immagine nuova per quelli. Ogni giocata vede solo una parte: uno solo dei quattro volti (A5, e solo con almeno due persone valutate), uno solo fra A3 e A4 (specchio), D2 solo se Suspicion > 0 (Mark rassicura Josh).

Cartella base: `C:\Users\Jody\the-thin-line\`. Regole come nella [scheda del giorno 24](inquadrature-giorno-24.md#come-si-lavora-vale-per-qualunque-assistente): una immagine alla volta, riferimenti allegati in ordine, percentuale a ogni immagine, niente «adult» né «mature», 16:9 almeno 1344×768, `.webp` in `game/images/cg/ep2/`. Lezioni del 26: di notte chiedere «light, airy watercolor… NOT a dark digital painting»; Joanie senza lentiggini.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre per primo) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |
| Mark | `mark_acquerello_candidato.webp` | Mark, 24, exactly as in the reference |
| Tess | `tess_acquerello_riferimento.webp` (copia della CG C1, la donna a destra; creato il 03/12) | Tess, mid-thirties, bleached blonde pixie crop, tattooed forearms, silver rings, denim jacket over a faded band T-shirt, big warm grin |

## Luoghi (`riferimenti/luoghi/`)

- Casa: `casa_soggiorno_sera.webp` di giorno per la scrivania (A1, A5, B1); bagno di casa senza riferimento (A2–A4, descritto: piccolo bagno con piastrelle chiare, specchio rotondo sopra il lavandino). Camera: `casa_camera_mattina.webp` di notte (E1).
- Mercatino del sabato: nessun riferimento (C1, descritto).
- Bowling: nessun riferimento (D1, D2, D4, descritto: piste lucide, birilli, luci al neon pastello, piccolo pub in fondo). Bagno del bowling: `ristorante_bagno.webp` solo come stile di specchio e lavandini (D3).

## Abiti

- **Sara, mattina e mercatino:** l'abito del foglio v2 (maglione morbido color crema, jeans grigi, stivaletti), capelli sciolti; al mercatino un cappotto color cammello aperto. **Al bowling:** jeans scuri, top aderente bordeaux, giacca di jeans, capelli sciolti; scarpe da bowling a noleggio. **A letto:** maglietta larga.
- **La Sara riflessa (A2–A3):** stessa Sara, abitino nero semplice e aderente, capelli sciolti e un po' più voluminosi, rossetto scuro, sguardo sicuro. Non volgare: è un'allegoria, una versione di sé.
- **Josh al bowling:** maglia blu scuro, scarpe da bowling. **A letto:** maglietta grigia. **Mark:** camicia a quadri blu (come il 16). **Joanie:** giacca di pelle corta, top colorato, jeans, rossetto acceso.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d27_a1_pensierosa.webp` | Sabato mattina: Sara alla scrivania vicino alla finestra col portatile aperto sul manoscritto, mento sulla mano, sguardo perso oltre lo schermo; tazza di tè fredda | `casa_soggiorno_sera.webp`, Sara |
| ✅ | `d27_a2_specchio.webp` | **Allegoria.** Sara in maglione crema davanti allo specchio del bagno; il riflesso è un'altra Sara in nero, sicura, che le sorride | Sara |
| ✅ | `d27_a3_sorride.webp` | **Corruption +1.** Le due Sare sorridono lo stesso sorriso | A2, Sara |
| ✅ | `d27_a4_luce.webp` | **Brava ragazza.** La mano di Sara sull'interruttore, lo specchio che si spegne, il suo volto calmo e deciso | A2, Sara |
| ✅ | `d27_a5_facce_2.webp` | **2 persone.** Primo piano alla scrivania: sopracciglia alzate, labbra strette come se contasse, leggero rossore | A1, Sara |
| ✅ | `d27_a5_facce_3.webp` | **3 persone.** Occhi sgranati, mano sulla bocca, guance rosa, metà sconvolta e metà da ridere | A1, Sara |
| ✅ | `d27_a5_facce_4.webp` | **4 persone.** Mani sulle guance in fiamme, occhi strizzati, bocca aperta in un «oh no» muto | A1, Sara |
| ✅ | `d27_a5_facce_5.webp` | **5 o più.** Accasciata sulla scrivania, la testa di lato sulle braccia incrociate, occhi strizzati, guance rosse, una risata imbarazzata (secondo tentativo: nel primo, viso nascosto, le orecchie rosse sembravano cornetti e c'erano le linee manga) | A1, Sara |
| ✅ | `d27_b1_hugo_telefono.webp` | Sara alla scrivania al telefono allega un file a una mail, un sorriso appena accennato | A1, Sara |
| ✅ | `d27_c1_tess.webp` | Mercatino del sabato pomeriggio: Sara a una bancarella sceglie fra due bottiglie di vino; Tess dalla bancarella accanto la chiama, felicissima | Sara |
| ✅ | `d27_d1_bowling.webp` | Bowling: Josh e Mark sulla pista con le scarpe a noleggio si danno il cinque; Sara e Joanie al tavolo dietro coi drink, ridono | Josh, Mark, Joanie, Sara |
| ✅ | `d27_d2_mark_josh.webp` | **Solo con Suspicion > 0.** Mark e Josh al ritorno delle palle, la mano di Mark sulla spalla di Josh, parlano sul serio; visti dal tavolo, Sara in primo piano sfocata | D1, Josh, Mark, Sara |
| ✅ | `d27_d3_bagno.webp` | Bagno delle donne del bowling: Joanie si ripassa il rossetto allo specchio, Sara appoggiata al lavandino accanto; entrambe sorridono nel riflesso | `ristorante_bagno.webp`, Joanie, Sara |
| ✅ | `d27_d4_uscita.webp` | I quattro escono dal bowling di notte: Josh col braccio attorno a Sara, Mark porta le scarpe di Joanie, tutti ridono | D1, Josh, Mark, Joanie, Sara |
| ✅ | `d27_e1_notte.webp` | Sara a letto a tarda notte, Josh addormentato col braccio su di lei, il telefono le illumina il viso | `casa_camera_mattina.webp`, Josh, Sara |

## Prompt

Ogni prompt va preceduto dalla frase fissa sopra; dove compare «Sara» si usa la sua frase fissa intera.

### A1 · `d27_a1_pensierosa.webp`
> Saturday morning in the couple's flat, using the living room reference in soft daylight. Medium shot from the side at desk height: Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, sits at a small desk by the window in the soft cream jumper and grey jeans of the character sheet. Her laptop is open with an unreadable page of text, her chin rests on one hand and she stares past the screen, lost in thought, a faint crease between her brows. A cold cup of tea and a notebook by the keyboard. Pale morning light through the window, quiet pastel palette, intimate and still.

### A2 · `d27_a2_specchio.webp`
> Allegorical scene in a small home bathroom with pale tiles and a round mirror above the washbasin, soft morning light. Over-the-shoulder shot: Sara, 27, [frase fissa di Sara], in the cream jumper of the character sheet, faces the mirror with wet fingertips, slightly startled. Her reflection is not quite her: the same Sara, same face and freckles, but wearing a simple fitted black dress, hair loose and fuller, dark lipstick, standing taller, smiling back with a confident, knowing half-smile. Both clearly the same woman. Dreamlike, gentle watercolor glow around the mirror's edge, tender rather than sinister.

### A3 · `d27_a3_sorride.webp`
> Same bathroom and mirror as the attached image. Closer over-the-shoulder shot: Sara, 27, [frase fissa di Sara], in the cream jumper now smiles back at her reflection, and the Sara in the mirror in the fitted black dress smiles the very same smile, as if for a moment they are one person. Warm golden light blooming around the mirror, soft and luminous, a feeling of quiet complicity and delight.

### A4 · `d27_a4_luce.webp`
> Same bathroom as the attached image. Medium close-up: Sara, 27, [frase fissa di Sara], in the cream jumper, her hand on the light switch beside the door as the bathroom light goes out; the mirror behind her fades into soft grey-blue shadow and the reflection is just an ordinary dim mirror. Her face, lit by the cool light from the hallway, is calm and decided, a small resolute breath. Light, airy watercolor, NOT a dark digital painting.

### A5 · volti (stessa base, allegare A1)
Comune a tutti e quattro: *Close-up at the same desk and window as the attached image, same soft morning light: Sara, 27, [frase fissa di Sara], in the cream jumper of the character sheet, laptop beside her. Expressive but natural, light humorous tone.* Poi una delle quattro righe:
- **`d27_a5_facce_2.webp`** > Her eyebrows are raised in mild surprise, lips pressed together as if she is counting on two fingers she holds up, a faint pink blush.
- **`d27_a5_facce_3.webp`** > Her eyes are wide, one hand over her mouth, cheeks pink, caught between shock and a laugh she is trying to hold in.
- **`d27_a5_facce_4.webp`** > Both hands pressed to her burning red cheeks, eyes squeezed shut, mouth open in a silent «oh no», very flustered, hair a little messed.
- **`d27_a5_facce_5.webp`** > She has slumped forward with her forehead on the desk beside the laptop, face hidden in her folded arms, ears bright red, shoulders shaking with a helpless embarrassed laugh; a pen has rolled away.

### B1 · `d27_b1_hugo_telefono.webp`
> Same desk and window as the attached image, late morning light. Medium shot: Sara, 27, [frase fissa di Sara], in the cream jumper of the character sheet, holds her phone to her ear with one hand while the other clicks to attach a file to an email on the laptop (screen unreadable). A faint, private smile, as if someone on the line had just said something brusque and oddly flattering. Calm, ordinary Saturday atmosphere.

### C1 · `d27_c1_tess.webp`
> A lively Saturday street market in the afternoon: striped awnings, crates of fruit, a wine stall, bunting, passers-by softly blurred. Medium wide shot: Sara, 27, [frase fissa di Sara], in the cream jumper of the character sheet, grey jeans and an open camel coat, stands at the wine stall holding two bottles, turning round in surprise. At the next stall, Tess, mid-thirties, bleached blonde pixie crop, tattooed forearms, silver rings, denim jacket over a faded band T-shirt, waves both arms and calls to her with a huge delighted grin. Warm afternoon light, bustling but cosy.

### D1 · `d27_d1_bowling.webp`
> A small, slightly retro bowling alley on Saturday night: glossy wooden lanes, white pins at the far end, soft pastel neon in pink and mint, a little pub counter at the back. Wide shot from behind the seating area: on the lane, Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles, in a navy knit, and Mark, 24, exactly as in the reference, in a blue plaid shirt, both in rented bowling shoes, high-fiving after a strike. At the table behind them, Sara, 27, [frase fissa di Sara], in dark jeans, a fitted burgundy top and a denim jacket, and Joanie, 27, exactly as in the reference, no freckles, in a short leather jacket and a bright top, laugh over their drinks. Festive, warm, friendly.

### D2 · `d27_d2_mark_josh.webp`
> Same bowling alley as the attached image. Shot from the table: in the soft-focus foreground, Sara, 27, [frase fissa di Sara], in the burgundy top and denim jacket, watches over her glass. In sharp focus by the ball return, Mark, 24, exactly as in the reference, in his blue plaid shirt, rests a hand on the shoulder of Josh, 25, exactly as in the character sheet, in the navy knit, and talks to him seriously and kindly; Josh listens, head slightly bowed, starting to relax. Pastel neon reflections on the lanes, warm and gentle.

### D3 · `d27_d3_bagno.webp`
> The ladies' room of the bowling alley, a mirror over a row of washbasins as in the attached bathroom reference, a little pastel neon spilling in from the door. Shot through the mirror: Joanie, 27, exactly as in the reference, no freckles, in her short leather jacket, reapplies bright lipstick, eyes sliding sideways with a mischievous look; Sara, 27, [frase fissa di Sara], in the burgundy top and denim jacket, leans back against the basin next to her, arms folded, both grinning at each other in the reflection. Playful, conspiratorial, warm.

### D4 · `d27_d4_uscita.webp`
> Outside the bowling alley at night, its pastel neon sign glowing above the door (no readable letters), wet pavement reflecting the lights. Wide shot: Josh, 25, exactly as in the character sheet, in the navy knit, has his arm round Sara, 27, [frase fissa di Sara], in the denim jacket; Mark, 24, exactly as in the reference, in the blue plaid shirt, carries a pair of women's shoes; Joanie, 27, exactly as in the reference, no freckles, walks barefoot beside him, pointing and arguing happily. All four laughing. Light, airy watercolor night, NOT a dark digital painting.

### E1 · `d27_e1_notte.webp`
> The couple's bedroom late at night, using the bedroom reference in deep blue night light. Medium shot over the bed: Josh, 25, exactly as in the character sheet, glasses on the bedside table, in a grey T-shirt, is asleep with one arm thrown across Sara; Sara, 27, [frase fissa di Sara], in an oversized T-shirt, lies awake on her back, her face softly lit by the glow of the phone she holds above her. Peaceful, a little wistful. Light, airy watercolor, NOT a dark digital painting.
