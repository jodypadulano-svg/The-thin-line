# Inquadrature del giorno 32 — «Plus One»

Scheda: [giorno32-scheda-2026-12-10.md](../narrative/giorno32-scheda-2026-12-10.md), sezione «Immagini». Codice: `game/episodio3/ep3_giorno32.rpy`, `game/percorsi/howard_pigiama.rpy`, `game/percorsi/inchiesta_caselle.rpy` (`inchiesta_ricevimento_foto`, `inchiesta_appartamento`).
**24 CG nuove (20 della scheda + 4 rifacimenti degli abiti di Howard, decisione di Jody 10/12). Fatte: 0/24.** Le genera Jody con Mage o Imagen (08/12), non in locale: Claude passa prompt e riferimenti, una CG alla volta; le approvate vanno in `game/images/cg/ep3/`. Ogni giocata ne vede solo una parte (rami: A1 solo con le bugie su Darius; C1–C3 solo con l'inchiesta; E1 solo dopo il bacio a Daniel; F1–F2 solo con Daniel al telefono; G1 solo il pranzo con Jessica; G2 solo con Jacob; H1–H3 solo allo step 7 di Howard; I1 di persona, I2 al telefono; L1 solo con l'inchiesta).

**Aggiunte l'11/12 (Jody: «non elemosiniamo»): 7 CG per i tratti di testo senza immagine**, codici N1–N6 e H4. Il codice le chiama già con `cg()`: finché non sono generate si vede la didascalia segnaposto. Ordine: N1, N3, N2, N4, N5, N6, H4. Abiti: come il resto del 32 (camicetta crema e jeans scuri; cappotto marrone con cintura la sera; Josh in felpa grigia).
**Riusate così come sono:** `ep2/d25_a1_colazione.webp` (colazione senza bugie), `ep3/d29_i3_telefono.webp`, `ep2/d18_12_lampadina.webp` e `ep2/d18_13_ragu.webp` (blusa crema giusta, pantaloni marroni invece dei jeans: accettati). **Rifatte con camicetta crema e jeans (10/12), solo per il 32:** porta, tazze, tende, album di Howard (T1–T4 qui sotto); gli originali restano per i giorni in cui sono stati scritti.

Ordine di lavoro (Claude, 10/12): prima le immagini che vedono tutti: **B1, B2, D1, D2, M1**; poi i rami: A1, H1–H3, C1–C3, I1–I2, L1, F1–F2, E1, G1–G2.

**Riserva (Jody, 10/12):** la prima H2 generata mostra Sara che *indossa* il pigiama di seta, con Howard che la guarda. Non va bene per il 32 (lì lo tiene solo davanti), ma Jody la tiene per le scene in cui lo indossa: `riferimenti/scene/giorno32/howard_pigiama_indossato_riserva.webp` (fuori da `game/`, non entra nella dist). La seta è molto trasparente: da rivedere prima di usarla.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Howard | `howard_acquerello_candidato.webp` | Howard, 64, exactly as in the reference: short, heavy, round face, thinning grey hair, round wire glasses, beige cardigan over a checked shirt, brown corduroy trousers |
| Barbara | `barbara_acquerello_candidato.webp` | Barbara, 63, exactly as in the reference: voluminous red hair, red lipstick, curvy, tall, leopard-print jacket |
| Daniel | `daniel_acquerello_candidato.webp` | Daniel, 43, exactly as in the reference, assured, elegant |
| Magnus | `magnus_acquerello_candidato_v2.jpg` | Magnus, 71, exactly as in the reference: swept-back silver hair, round tortoiseshell glasses, short grey goatee, navy velvet blazer over a black roll-neck |
| Jessica | `jessica_acquerello_candidato_v2.webp` | Jessica, 21, exactly as in the reference |
| Jacob | `jacob_acquerello_riferimento.webp` | Jacob, 31, exactly as in the reference: very tall and broad, shaved head, goatee without a moustache, heavy ring on his hand |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |

**Senza foglio, nati dentro la CG:** *Richard Greene* (B2 è il suo riferimento da qui in avanti): cinquantasei anni, capelli argentati pettinati all'indietro, abito impeccabile antracite, camicia bianca, sorriso largo e facile; al **polso sinistro** un sottile cerchietto scuro che si intravede appena sotto il polsino, nessuno lo nota. *Rachel* (C2, sullo sfondo): giovane donna sui vent'anni, capelli scuri raccolti, vestito che sembra preso in prestito (una taglia sbagliata), mani intrecciate davanti; non ha un riferimento e non deve averne un volto riconoscibile oltre a questo. *Impiegato degli annunci* (C3): cinquant'anni, occhiali, bracciali elastici sulle maniche, una sola CG.

## Luoghi (`riferimenti/luoghi/`)

`redazione.webp`, `ufficio_barbara.webp`, `caffe_di_fronte.webp`, `casa_joanie.webp`, `casa_camera_mattina.webp`, `casa_howard.webp`. CG già pronte usate come riferimento di luogo: `ep3/d30_e1_altro_archivio.webp` (archivio fotografico), `ep1/d5_09_daniel_finestra.webp` (ufficio vetrato di Daniel), `ep2/d28_m1_magnus_parete.webp` (studio di Magnus: lampada verde da banchiere, libreria, finestra ad arco), `ep2/d28_d2_josh_tazze.webp` (casa, studio e soggiorno di Sara), `ep3/d31_d1_telefonata.webp` (scrivania di Sara in redazione). **Senza riferimento, descritti nel prompt:** lo sportello degli annunci al piano terra, la sala dell'Hotel Gaston nella foto, la cucina di Howard (usare `ep2/d18_13_ragu.webp`).

## Abiti

- **Sara al lavoro (D1, F2, G1, C1, C3), pomeriggio con Howard (H2) e sera da Joanie (I1, I2):** **camicetta crema e jeans scuri** (approvato 10/12), come il 28 (`ep2/d28_d2_josh_tazze.webp`) e come il 30. Nessun cardigan.
- **Sara di notte (L1, M1, e il telefono a letto `d29_i3_telefono`):** top verde salvia.
- **Sara a colazione (A1):** vestaglia beige sul pigiama lilla a righe, come `ep2/d25_a1_colazione.webp`.
- **Josh:** felpa grigia a colazione (A1); di notte (M1) maglietta scura e pantaloni della tuta, appena uscito dalla doccia.
- **Barbara (B1):** giacca leopardata, rossetto rosso, sul gradino con la fotografia stretta al petto.
- **Daniel (F1):** abito scuro senza cravatta, come il 24 e il 31.
- **Howard (H2, H3):** cardigan beige sulla camicia a quadri, pantaloni di velluto marroni.

### Controllo delle CG riusate (10/12)

| CG riusata | Sara indossa | Con camicetta crema e jeans? |
|---|---|---|
| `ep2/d25_a1_colazione.webp` | vestaglia beige su pigiama lilla | sì (colazione, nessun abito di lavoro) |
| `ep3/d29_i3_telefono.webp` | top verde salvia a letto | sì |
| `ep2/d18_12_lampadina.webp` (lampadina) | blusa crema, **pantaloni marrone scuro** | quasi: camicetta crema giusta, pantaloni non jeans |
| `ep2/d18_13_ragu.webp` (ragù) | blusa crema, **pantaloni marrone scuro** con cintura | quasi: come la lampadina |
| `ep1/d11_08_tazze_nuove.webp` (tazze) | **blusa ruggine, gonna grigia, collant** | **no** |
| `ep2/d26_c2_tende.webp` (tende) | **blusa lilla, gonna blu, collant** | **no** |
| `ep3/howard_album_01_divano.webp` (album) | **abito a maglia lilla con cintura** | **no** |
| `ep1/d9_04_howard_porta.webp` (porta di Howard) | **maglione verde, cappotto beige, gonna grigia** | **no** |

**Decisione di Jody (10/12):** le 4 CG che non corrispondono (tazze, tende, album, porta) si rifanno cambiando solo i vestiti (T1–T4). Lampadina e ragù restano. Quando arrivano, il codice del 32 le usa al posto degli originali (le label `ep2_d18_howard_tazze`, `ep2_d26_howard_tende`, `ep3_howard_album` e `ep3_d32_howard` vanno cambiate per giorno ≥ 32).

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d32_b1_annuncio.webp` | Redazione, mattina: Barbara sull'ultimo gradino della scala con una grande fotografia stretta al petto, tutta la redazione girata verso di lei, vista da dietro | `redazione.webp`, Barbara |
| ✅ | `d32_b2_greene_foto.webp` | La fotografia stessa: Richard Greene, argento, abito impeccabile, taglia il nastro ridendo di qualcosa fuori campo; il cerchietto al polso sinistro appena sotto il polsino | — |
| ✅ | `d32_d1_sara_telefono.webp` | Tarda mattina in redazione: Sara alla scrivania alza il telefono all'orecchio, sorpresa da chi chiama | `redazione.webp`, `ep3/d31_d1_telefonata.webp`, Sara |
| ✅ | `d32_d2_magnus_telefono.webp` | Magnus in piedi alla finestra alta del suo studio col telefono all'orecchio, il fiume e la città dietro il vetro, leggermente divertito | `ep2/d28_m1_magnus_parete.webp`, Magnus |
| ✅ | `d32_m1_cravatta.webp` | Camera di notte: Josh davanti all'armadio aperto con una cravatta in mano, di spalle a metà; Sara lo guarda dal letto | `casa_camera_mattina.webp`, `ep3/d29_i3_telefono.webp`, Josh, Sara |
| ✅ | `d32_a1_colazione_seria.webp` | Colazione, entrambi seri: Josh al piano con la mano ancora attorno alla tazza che ha messo davanti a Sara, Sara in vestaglia che non la prende | `ep2/d25_a1_colazione.webp`, Josh, Sara |
| ✅ | `howard_pigiama_01_pacco.webp` | Il tavolo di Howard nella luce della lampada: il pacco aperto con il pigiama di seta avorio nella carta velina, la carta da pacchi marrone piegata in un quadrato | `casa_howard.webp` |
| ✅ | `howard_pigiama_02_misura.webp` | Sara appoggia alle spalle la giacca del pigiama avorio, ride; Howard dietro di lei guarda come le sta | H1, `casa_howard.webp`, Howard, Sara |
| ✅ | `howard_pigiama_03_scontrino.webp` | Retroscena: Howard nella sua cucina chiude un cassetto su uno scontrino piegato piccolissimo, sorride tra sé | `ep2/d18_13_ragu.webp`, Howard |
| ✅ | `d32_c1_archivio_foto.webp` | Sara nell'archivio fotografico con le dodici foto sotto la lampada e il ritratto di una giovane donna accanto | `ep3/d30_e1_altro_archivio.webp`, Sara |
| ✅ | `d32_c2_nona_foto.webp` | La nona foto: cena a lume di candela in un salone d'albergo, uomini in smoking, uno in piedi con il bicchiere, il volto girato; al bordo vicino alla porta di servizio una giovane donna in un vestito preso in prestito | C1 |
| ✅ | `d32_c3_annunci.webp` | Lo sportello degli annunci al piano terra: l'impiegato volta verso Sara un registro di vecchie inserzioni; lei col taccuino aperto | `redazione.webp`, Sara |
| ✅ | `d32_i1_joanie_divano.webp` | Casa di Joanie, sera: Joanie e Sara sul divano una di fronte all'altra, Joanie in calzini spaiati che si sporge, tutta attenzione; Sara con le mani attorno a un bicchiere | `casa_joanie.webp`, Joanie, Sara |
| ✅ | `d32_i2_telefono_letto.webp` | Sara seduta sul letto di sera col telefono all'orecchio, la porta della camera chiusa, una riga di luce di cucina sotto la porta | `casa_camera_mattina.webp`, `ep3/d29_i3_telefono.webp`, Sara |
| ✅ | `d32_l1_bacheca.webp` | Lo studio di notte, porta chiusa: il lato interno nascosto della porta con pochi foglietti appuntati, Sara davanti con uno spillo tra le labbra | `ep2/d28_d2_josh_tazze.webp`, Sara |
| ✅ | `d32_f1_daniel_telefono.webp` | Daniel in ufficio al telefono in piedi alla finestra in abito scuro, legge da un solo foglio tenuto a distanza di braccio | `ep1/d5_09_daniel_finestra.webp`, Daniel |
| ✅ | `d32_f2_sara_ascolta.webp` | Primo piano di Sara in camicetta crema col telefono all'orecchio, ascolta; sfondo neutro sfocato | D1, Sara |
| ✅ | `d32_e1_joanie_caffe.webp` | Il caffè di fronte alla redazione a pranzo: Joanie sporta oltre il tavolino alla finestra verso Sara, occhi accesi, panino dimenticato; Sara guarda la tazza con un sorriso che cerca di nascondere | `caffe_di_fronte.webp`, Joanie, Sara |
| ✅ | `d32_g1_jessica.webp` | Pranzo al caffè: Jessica al tavolo alla finestra mostra a Sara un tovagliolo di carta col percorso del nove, due piatti tra loro | `caffe_di_fronte.webp`, Jessica, Sara |
| ✅ | `d32_g2_fototessere.webp` | Una striscia consumata di quattro fototessere: Sara e Jacob più giovani schiacciati nella cabina, Sara col suo cappello; appare anche nella chat del telefono in un riquadro 364x208; Jacob qui ha i capelli corti, non rasati (come nei ricordi del 24) | `ep2/jacob1_r1_auto.webp`, Sara |
| ✅ | `d32_howard_porta.webp` | Come l'originale, ma Sara in camicetta crema e jeans: Howard sulla porta socchiusa che guarda fuori speranzoso nel cardigan; Sara inginocchiata sul pianerottolo che cerca nella borsa | `ep1/d9_04_howard_porta.webp`, Howard, Sara |
| ✅ | `d32_howard_tazze.webp` | Come l'originale, Sara in camicetta crema e jeans: Howard versa il caffè in due tazze nuove bianche, Sara sul suo divano | `ep1/d11_08_tazze_nuove.webp`, Howard, Sara |
| ✅ | `d32_howard_tende.webp` | Come l'originale, Sara in camicetta crema e jeans: Sara in piedi sulla sedia appende le tende nuove, Howard sotto che le regge il tessuto | `ep2/d26_c2_tende.webp`, Howard, Sara |
| ✅ | `d32_howard_album.webp` | Come l'originale, Sara in camicetta crema e jeans: Howard e Sara sul divano con l'album di foto aperto sulle ginocchia | `ep3/howard_album_01_divano.webp`, Howard, Sara |
| ✅ | `d32_n1_fascicolo.webp` | Redazione, mattina: Sara alla scrivania col fascicolo dei ritagli spesso come una pagnotta e undici profili sparsi, la penna alle labbra, perplessa | `redazione.webp`, `ep3/d32_d1_sara_telefono.webp`, Sara |
| ✅ | `d32_n3_bacio_testa.webp` | Colazione, fine del confronto: Josh si china da dietro a baciarle la testa, già mezzo girato verso la porta; Sara in vestaglia fissa la tazza intatta | `ep3/d32_a1_colazione_seria.webp`, Josh, Sara |
| ✅ | `d32_n2_racconto_bacio.webp` | Caffè di fronte: Sara racconta a mani strette sulla tazza, Joanie sdraiata sul tavolino con la manica nei sottaceti | `caffe_di_fronte.webp`, `ep3/d32_e1_joanie_caffe.webp`, Joanie, Sara |
| ✅ | `d32_n4_porta_joanie.webp` | Soggiorno, sera: Sara in cappotto alla porta si volta con un sorriso di scuse, Josh sulla soglia della cucina con lo strofinaccio | `casa_soggiorno_sera.webp`, `ep3/d33_j1_portone.webp`, Josh, Sara |
| ✅ | `d32_n5_ritorno.webp` | Strada alle nove, asfalto bagnato: Sara torna a piedi a mani in tasca, si volta una volta indietro | `ep3/d33_j1_portone.webp`, Sara |
| ✅ | `d32_n6_faccia.webp` | Camera: Sara seduta sul letto col telefono capovolto si aggiusta la faccia con le mani; la striscia di luce della cucina sotto la porta | `ep3/d32_i2_telefono_letto.webp`, Sara |
| ✅ | `howard_pigiama_04_offerta.webp` | Casa di Howard: lui col pigiama di seta piegato sulle braccia, Sara a un passo che esita | `casa_howard.webp`, `ep3/howard_pigiama_02_misura.webp`, Howard, Sara |

## Prompt

### B1 · `d32_b1_annuncio.webp`
> The open-plan newsroom from the first image, morning light through the tall windows, wide shot taken from behind the staff. At the far end of the floor Barbara stands on the bottom step of a short staircase, holding a large photograph pressed flat against her chest with both hands, chin raised, an announcing, theatrical calm. About eight colleagues stand and sit at their desks turned towards her, seen from behind or in three-quarter back view, faces not in focus; nobody looks at the camera. The photograph shows only its blank back. Exactly nine people.

### B2 · `d32_b2_greene_foto.webp`
> The photograph itself, filling the whole frame like a newspaper print with a thin cream border. Richard Greene, 56, swept-back silver hair, an impeccable charcoal suit, white shirt, warm easy laugh, in the middle of cutting a wide red ribbon with a large ceremonial pair of scissors in his right hand, looking laughing at something outside the frame to the right. His left hand holds the ribbon taut; at his left wrist, on the viewer's right, a thin dark hoop bracelet is just barely visible below the white shirt cuff, small and unremarked. Blurred crowd and a building entrance softly behind him, daytime. Exactly one person in focus. No text.

### D1 · `d32_d1_sara_telefono.webp`
> The newsroom desk, framing and morning light of the second image, medium shot. Sara in a cream blouse and dark jeans (no cardigan), lifts the beige desk phone to her ear with one hand, a pen in the other; her eyebrows rise and her lips part a little, surprised by the caller. Open notebook, mug and papers on the desk, the rows of desks soft behind her. Only one person in the foreground.

### D2 · `d32_d2_magnus_telefono.webp`
> The study from the first image: dark wood shelves, a green banker's lamp lit, the tall arched window. Magnus stands at the window in profile, the phone to his ear, one hand behind his back, a faint amused smile; through the glass, the river and the city under a pale late-morning sky. Exactly one person.

### M1 · `d32_m1_cravatta.webp`
> The bedroom from the first image at night, warm bedside lamp. Josh in a dark t-shirt and grey tracksuit trousers, stands at the open wardrobe holding a tie in one hand, his back half turned, his other hand on the wardrobe door, as if he had just stopped mid-search. Sara sits propped up in bed in her sage green top, under the duvet, watching him with soft attention. Exactly two people.

### A1 · `d32_a1_colazione_seria.webp`
> The kitchen and morning light of the first image, same framing. Sara sits on the stool in her beige dressing gown over the lilac striped pyjamas, hands in her lap, eyes lowered, and does not take the white mug that has been put down in front of her. Josh, in his grey hoodie, stands at the counter with his hand still round that mug, not letting go, looking at her gravely. No smiles; the steam rises untouched. Exactly two people.

### H1 · `howard_pigiama_01_pacco.webp`
> Howard's living-room table in lamplight, close view from slightly above, the flat from the first image. An opened cardboard parcel; folded back tissue paper reveals ivory silk pyjamas with a narrow collar, gleaming softly. Beside it the brown wrapping paper is folded into a neat square. A teacup and a pair of reading glasses at the edge. No people.

### H2 · `howard_pigiama_02_misura.webp`
> Howard's living room in lamplight as in the second image. Sara in a cream blouse and dark jeans, stands holding the ivory silk pyjama top from the first image (same silk, narrow collar) against herself by the shoulders, laughing, delighted. Behind her, a step to the side, Howard watches with a tender, intent look at exactly where the silk ends on her body, hands clasped in front of his cardigan. Exactly two people.

### H3 · `howard_pigiama_03_scontrino.webp`
> Retroscena. Howard's small kitchen from the first image, night, one warm lamp. Howard stands alone at a worn wooden drawer, sliding it closed over a tiny folded paper receipt, smiling to himself with a quiet, secretive satisfaction. Cardigan over the checked shirt. The stove and the jars on the shelves soft behind him. Exactly one person.

### C1 · `d32_c1_archivio_foto.webp`
> The archive room from the first image, a quiet lamp-lit table. Sara in a cream blouse and dark jeans, sits leaning over the table under a green desk lamp, twelve glossy black-and-white prints of a formal dinner spread out before her in rows, her finger resting on one. Beside them lies an older portrait of a young woman, small and creased. Sara has the sharp, absorbed expression of someone who has found the thread. All photos blurred, no readable text. Exactly one person.

### C2 · `d32_c2_nona_foto.webp`
> The ninth photograph, filling the frame like a press print with a thin white border, slightly warm: a candlelit dinner in a hotel ballroom, long tables, candles, men in dinner jackets. In the middle a man stands in profile turned away, his face fully hidden by the angle of his head, raising a glass in a toast; the other guests' faces small and soft. At the very edge of the frame, by a service door, a young woman of about twenty, dark hair pinned up, in a dress a size too large that looks borrowed, hands clasped in front of her, looking at the room. No readable text. About fifteen people, none identifiable except by silhouette.

### C3 · `d32_c3_annunci.webp`
> A classifieds counter on the ground floor of a small city newspaper, morning daylight from the street door, brass-grilled window, shelves of ledgers. Sara in a cream blouse and dark jeans leans on the counter with her notebook open and pen ready, intent. Opposite her, a clerk of about fifty with glasses and elasticated sleeve garters turns a huge ledger of old small ads towards her, one finger on a line. Text unreadable. Exactly two people.

### I1 · `d32_i1_joanie_divano.webp`
> The flat from the first image, evening, lamps lit. Sara and Joanie sit on the burgundy sofa facing each other, knees almost touching. Sara, in a cream blouse and dark jeans, holds a glass of wine in both hands and looks down at it, mid-confession, unsure. Joanie, in an oversized jumper and odd socks (one red, one striped), leans in with wide, all-attentive eyes. Exactly two people.

### I2 · `d32_i2_telefono_letto.webp`
> The bedroom from the first image in the evening, bedside lamp on. Sara sits on the edge of the bed with the phone to her ear, one hand on the duvet, a private, slightly guarded expression; she wears a cream blouse and dark jeans. The bedroom door is shut; along its bottom edge a line of warm kitchen light. Exactly one person.

### L1 · `d32_l1_bacheca.webp`
> The study from the first image at night, one desk lamp lit, the bookshelf and desk softly visible at the edge. Sara stands close to the study door (the white door at the left of the first image), now shut, seen from the side, in her sage green top, a pin between her lips and a small paper in her hand, about to pin it up. The hidden inner face of the door is covered with a few scraps of paper and photographs, unreadable, pinned at eye level, linked by a few thin threads. Exactly one person.

### F1 · `d32_f1_daniel_telefono.webp`
> The glass corner office from the first image, afternoon light. Daniel stands by the window with the phone to his ear, one hand holding a single sheet of paper at arm's length as if reading from it, dark suit, no tie, an unreadable, faintly critical expression. The city softly beyond the glass. Exactly one person.

### F2 · `d32_f2_sara_ascolta.webp`
> Close-up of Sara, framed from the shoulders up. She wears a cream blouse, holds the phone to her ear and listens, her eyes slightly lowered and her lips a little parted. A neutral blurred background in warm beige, no recognisable place. Exactly one person.

### E1 · `d32_e1_joanie_caffe.webp`
> The café from the first image at lunchtime, the window table. Joanie leans far across the small table towards her friend, eyes shining, her half-eaten sandwich forgotten on the plate. Opposite her sits Sara, wearing a cream blouse and dark jeans, looking down at her cup with a small smile she is trying to hide. Window light, passers-by blurred outside. Exactly two people.

### G1 · `d32_g1_jessica.webp`
> The café from the first image at lunchtime, the same window table. Jessica holds out a paper napkin on which a bus route has been drawn in biro, with a small star at the end, and points at it. Sara in a cream blouse and dark jeans, leans in to look, amused. Two plates between them. Napkin drawing simple and unreadable. Exactly two people.

### G2 · `d32_g2_fototessere.webp`
> A worn photo-booth strip of four pictures lying flat on a dark table, slightly curled at the corners, filling most of the frame and laid out horizontally (the four pictures side by side), with the faces large and simple so that they read at small size. In each picture Sara and a very tall, broad young man, her boyfriend of those years, are squashed together in the narrow booth, pulling faces. Both are drawn four years younger than today: the young man has SHORT DARK CROPPED HAIR (not shaved, not bald), a goatee without a moustache, and a heavy ring on his hand, exactly as the young man in the first image. Sara is wearing his hat, pushed back, her eyes closed in one picture. Warm sepia tones. Centre the strip with generous margins; no text.

### N1 · `d32_n1_fascicolo.webp`
> The open-plan newsroom from the first image, morning light, medium shot slightly from behind Sara's shoulder at her desk, framing and light of the second image. Sara, in a cream blouse and dark jeans (no cardigan), sits reading a very thick cardboard clippings file the size of a loaf of bread; eleven printed profiles are fanned across the desk, each topped with a tiny identical black-and-white photograph of a boy on a staircase (too small to read). She holds a pen against her lower lip, eyes narrowed, a small puzzled frown. On the screen a blank page with a single cursor. Only one person in the foreground. No readable text.

### N3 · `d32_n3_bacio_testa.webp`
> The kitchen of the first image, morning, seen from the side and slightly above. Josh, in his grey sweatshirt with a bag strap on one shoulder, bends from behind to kiss the top of Sara's head, quick and tender, his eyes closed, his body already half turned towards the door. Sara, in her beige dressing gown over lilac striped pyjamas, sits at the table staring straight ahead at an untouched mug, still, lips pressed together, not returning the gesture. Quiet and a little sad, no melodrama. Exactly two people.

### N2 · `d32_n2_racconto_bacio.webp`
> The café opposite the newsroom from the first image, lunchtime, close shot across the small window table. Sara, in a cream blouse and jeans, has both hands round her cup and tells her story quietly with lowered eyes and a smile she cannot hide. Joanie has leaned so far across the table that her sleeve is resting in a small dish of pickles; she is flushed pink right down her neck, her eyes wide and shining, listening openly, the sandwich forgotten. Warm, funny and tender. Exactly two people.

### N4 · `d32_n4_porta_joanie.webp`
> The living room of the first image in evening lamplight, wide shot towards the front door. Sara, in her dark brown belted long coat over the cream blouse and dark jeans, her bag on her shoulder, stands with one hand on the door handle and looks back with a small apologetic smile. Josh, in his grey sweatshirt, stands in the kitchen doorway with a tea towel over his shoulder and a wooden spoon in one hand, about to say something, a faint rueful smile. Exactly two people.

### N5 · `d32_n5_ritorno.webp`
> A quiet city street at nine in the evening, wet pavement reflecting the lamps and a few warm windows, seen from slightly behind and to one side. Sara, in the dark brown belted long coat from the second image, walks home with her hands in her pockets, shoulders loosened, head a little lowered, a faint private smile, her bag against her hip; she glances back over her shoulder once, as if she had left something behind. No other people.

### N6 · `d32_n6_faccia.webp`
> The bedroom of the first image in the evening, close shot. Sara sits on the edge of the bed in her cream blouse and jeans, her phone lying face down on the covers; with both hands she smooths her cheeks and mouth into a neutral expression, eyes closed, as if arranging her face before someone comes in. A thin line of warm kitchen light under the closed door behind her. Exactly one person.

### H4 · `howard_pigiama_04_offerta.webp`
> Howard's front room from the first image in warm lamplight, medium shot. Howard stands with the ivory silk pyjamas, folded, laid over both arms like something precious, one sleeve neatly folded across; his round wire glasses glint, his eyes are lowered to his slippers, hopeful and a little ashamed. Sara, in a cream blouse and dark jeans, stands a step back beside the table with her arms loosely crossed and her lips pressed, hesitating. The silk is fully folded and opaque. Exactly two people.
