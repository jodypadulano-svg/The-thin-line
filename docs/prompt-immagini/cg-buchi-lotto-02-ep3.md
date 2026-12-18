# CG per i buchi · lotto 2 · episodio 3 in ordine cronologico (18/12/2026)

Richiesta di Jody (18/12): dare una CG a ogni scena dell'episodio 3 che scorre su sfondo scuro, in ordine cronologico dal giorno 29. Elenco in [buchi-cg.md](../buchi-cg.md), generato da `tools/continuity/buchi_cg.py`.

**Prima una correzione dello strumento.** Il primo conteggio (1.177 battute) era gonfiato: lo script leggeva i rami dei menu in sequenza, non vedeva le CG con il nome calcolato (il gala del 35, `d35_img(...)`) né quelle lasciate a schermo da chi chiama una label. Corretto il 18/12: ora segue rami, `jump`/`return`, chiamate e scene NSFW. Nell'episodio 3 i buchi veri erano poche decine di battute, sparse in 22 punti. Tutti chiusi nel codice: 7 riusando CG già fatte (nessuna generazione), 15 con **CG nuove** (in 16 punti), elencate qui sotto. Finché manca il file il gioco mostra la didascalia `[CG]`.

**Chiusi riusando CG esistenti (nessuna immagine da fare):**
- **32**, pranzo con Jessica e messaggio di Jacob: si torna alla CG del caffè `d32_g1_jessica` dopo il telefono, invece del nero.
- **37**, pranzo con Hugo: la CG del grazie `d37_c5_grazie` sale di qualche battuta, sul ricordo del discorso.
- **37**, tre faccende di Howard: fra una faccenda e l'altra resta la CG della faccenda appena fatta, con la divisa giusta (classica, sexy o nuda).
- **38**, Darius: durante la scelta della lettura e nel ramo «Chips» resta `d38_a2_facce`; il libraio sulla porta riusa `d38_a1_libreria`.
- **38**, palestra: durante la scelta delle trazioni resta `d38_e1_sbarra`.
- **Barbara**, il tè senza missione (dal 33): apre con `d33_b1_bussa`.

**Frase prima di ogni prompt** (come in [inquadrature-giorno-37.md](inquadrature-giorno-37.md)):

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

**Frasi fisse dei personaggi:** Sara «Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images»; Josh «Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles»; Daniel «Daniel, 43, exactly as in the reference, assured, elegant»; gli altri «exactly as in the reference». Vietate le parole che invecchiano («adult», «mature»).

**Abito fisso di Daniel, 38 (n. 7–9):** close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers.

## Ordine di lavoro

| N. | Fatto | File | Giorno · scena | Allega, in quest'ordine |
|---|---|---|---|---|
| 1 | ✅ | `d33_n6_tardi.webp` | 33 · Sara rientra dopo Josh (Jacob #3) | `ep3/d33_n5_josh_canta.webp` (camera, camicia), Josh, Sara |
| 2 | ✅ | `d33_j0_auto.webp` | 33/38 · Jacob #3, in auto davanti al vecchio portone | `ep3/d33_j1_portone.webp`, Jacob, Sara |
| 3 | ✅ | `d36_f4_respiro.webp` | 36 · spinning, NSFW: il fiato sul vetro | `ep3/d36_f3_sara_oblo.webp`, Sara |
| 4 | ✅ | `d36_f5_cintura.webp` | 36 · spinning, NSFW: la mano alla cintura | `ep3/d36_f3_sara_oblo.webp`, Sara |
| 5 | ✅ | `d36_f6_vetro.webp` | 36 · spinning, NSFW: la fronte sul vetro | `ep3/d36_f3_sara_oblo.webp`, Sara |
| 6 | ✅ | `d36_f7_dopo.webp` | 36 · spinning, NSFW: dopo | `ep3/d36_f3_sara_oblo.webp`, Sara |
| 7 | ✅ | `d38_d0_angolo.webp` | 38 · Daniel scende dall'auto all'angolo | `ep3/d38_d5_fotografia.webp` (auto), `riferimenti/abiti/daniel_top_pizzo_verde.webp`, Daniel, Sara |
| 8 | ✅ | `d38_d2b_pesce.webp` | 38 · il gioco delle bugie, il pesce di Victor | `ep3/d38_d1_tavola.webp` (stanza, Eleanor, Victor), Daniel, Sara |
| 9 | ✅ | `d38_d5c_bivio.webp` | 38 · «Come home with me» al semaforo | `ep3/d38_d5b_migliore.webp` (abitacolo), Daniel, Sara |
| 10 | 🟡 | `d38_d16_abbraccio.webp` | 38 · dopo la 6b, a letto, le mani di Josh | `ep3/d33_n5_josh_canta.webp` (camera), Josh, Sara |
| 11 | ✅ | `d38_a0_pera.webp` | 38 · Darius davanti alla libreria con la pera | `ep3/d38_a2_facce.webp` (abiti), Darius, Sara |
| 12 | ✅ | `d38_j3a_domanda.webp` | 38 · Joanie: «Who does that to you?» | `ep3/d38_j2_smalto.webp`, Joanie, Sara |
| 13 | ✅ | `d38_j3d_golosa.webp` | 38 · Joanie: «Can I be greedy?» (senza occhiolini) | `ep3/d38_j3b_occhiolino.webp`, Joanie, Sara |
| 14 | ✅ | `d38_k4b_attesa.webp` | 38 · Jacob aspetta nella stanza vuota, la musica sale | `ep3/d38_k3_scatola.webp`, Jacob, Sara |
| 15 | ✅ | `d38_s6b_cappotto.webp` | 38 · Simon: «I'll walk you to the bus» | `ep3/d38_s1_porta.webp` (casa, abiti), Simon, Sara |

| 16 | ✅ | `d38_j3e_poltrona.webp` | 38 · Joanie ascolta il finale della storia (scena intima a parole, 18/12) | `ep3/d38_j3c_racconta.webp`, Joanie, Sara |

(La 15 compare in due punti del codice: dopo la caduta senza bacio e dopo il «no».)

## Prompt

### 1 · `d33_n6_tardi.webp`
> The bedroom of the first image late at night under the bedside lamp. Josh, still in his light blue ironed shirt, sits on the edge of the bed and turns towards the door. Sara stands in the doorway in her buttoned dark coat, her bag still on her shoulder, caught halfway through a breath, a small guilty smile. Warm lamplight, quiet. Exactly two people.

### 2 · `d33_j0_auto.webp`
> Night, inside a parked car on the quiet residential street of the first image, engine off, seen from the back seat between the two front seats. Through the windscreen, under a street lamp, the freshly painted front door of an old apartment building and a stranger's bicycle beside it. Jacob at the wheel looks down at his hands, not at her. Sara in the passenger seat, in her coat, stares at the door with her lips parted, recognising it. Exactly two people.

### 3 · `d36_f4_respiro.webp`
> Close-up in the dark gym corridor of the first image. Sara's face in profile right up against the round porthole window, her hair still damp from the shower, blue light from inside on her cheek and lashes. Her breath has fogged a soft circle on the glass. A small, private, excited smile. White blouse collar just visible. Beyond the glass only a blue blur. Exactly one person.

### 4 · `d36_f5_cintura.webp`
> The dark gym corridor of the first image, medium shot. Sara stands with her back against the doorframe beside the porthole, head turned towards the glowing window, biting her lower lip and smiling. One hand rests flat on the waistband of her grey trousers, the other against the wooden frame. White blouse, damp hair, her coat slipped to the floor by her gym bag. Blue light across her face and body. Sensual, secret, fully clothed, nothing explicit. Exactly one person.

### 5 · `d36_f6_vetro.webp`
> Medium close shot from the side at the riveted porthole of the first image, framed from the head to the hips. Sara rests her forehead against the cold glass, eyes half closed, lips parted, cheeks flushed, a dazed smile, damp copper-brown hair falling forward. The glass is fogged by her breath, blue light glowing through it onto her face. Her white blouse is open at the collar as in the second image. Her grey trousers are unbuttoned and one hand is slipped inside them, completely hidden by the fabric, which pulls tight round her wrist. Her other hand is pressed flat against the wooden doorframe, knuckles white. Intimate and sensual: it is clear what she is doing, but nothing is shown, no nudity. Exactly one person.

**Cambiata il 18/12 (Jody):** si vede che si masturba, ma la mano è dentro i pantaloni e coperta dalla stoffa; prima era solo un primo piano del viso.

### 6 · `d36_f7_dopo.webp`
> The dark gym corridor of the first image. Sara leans back against the doorframe with her knees soft, head tipped back against the wood, eyes closed, a slow, dazed, happy smile. White blouse slightly untucked, grey trousers, damp hair. Beside her the porthole is fogged over and glows blue. Calm after the storm, fully clothed, nothing explicit. Exactly one person.

### 7 · `d38_d0_angolo.webp`
> The corner of a quiet street at dusk, the first street lamps coming on. Daniel stands beside his long dark car, holding the passenger door open, upright, not leaning on it, in a charcoal jacket and open-collared white shirt. Sara walks towards him, her coat open over the close-fitting dark-green lace top of the second image tucked into high-waisted black trousers, a small amused smile. Exactly two people.

### 8 · `d38_d2b_pesce.webp`
> The warm, crowded candlelit dining room of the first image, six places, a wine stain on the cloth. Victor is on his feet holding his hands impossibly far apart to show the size of a fish. Eleanor rolls her eyes with her glass raised. Daniel leans back, amused. Sara, in the dark-green lace top, laughs with her elbows on the table. Two more guests laughing at the edges, soft. Sara is the sharpest figure.

### 9 · `d38_d5c_bivio.webp`
> Night, inside the dark car of the first image, stopped at the bottom of a hill under a green traffic light; in the headlights the road splits two ways. Daniel, one hand on the wheel, turned towards Sara, calm, asking. Sara in the passenger seat, in the dark-green lace top, looks straight ahead through the windscreen with her lips pressed together, deciding. Green light on both faces. Exactly two people.

### 10 · `d38_d16_abbraccio.webp`
> The bedroom of the first image in the dark, a line of street light across the duvet. Josh, half asleep, lies behind Sara with his arms round her waist. Sara lies on her side in her sage green top, eyes open, and holds both his hands where they are against her stomach. Thoughtful, quiet, not sad. Exactly two people.

### 11 · `d38_a0_pera.webp`
> Outside a second-hand bookshop at dusk, its window lit, four books standing in it. Darius leans under the faded awning eating a pear, completely at ease. Sara arrives dressed exactly as in the first image, bag on her shoulder, hands in her pockets, eyebrows raised at the pear. Exactly two people.

### 12 · `d38_j3a_domanda.webp`
> Joanie's living-room carpet of the first image, lit by the flicker of a black-and-white film and take-away cartons around them. Joanie, cross-legged, holds the nail-varnish brush stopped above Sara's foot in her lap and looks up at her, serious and soft for once. Sara in fox pyjamas, caught, her mouth just open, about to answer. Exactly two people.

### 13 · `d38_j3d_golosa.webp`
> The same carpet and film light as the first image. Joanie sits with the closed red bottle beside her, blushing, picking at her one sock and looking up at Sara from under her fringe, shy for the first time in her life. Sara in fox pyjamas leans back on her hands, surprised and amused. No wink. Exactly two people.

### 14 · `d38_k4b_attesa.webp`
> The bare room above the bar of the first image at night: a lamp standing on the floor, the open cardboard box, one window over the station tracks. Jacob stands alone in the middle of the empty boards with his hands at his sides, not holding them out, waiting. Sara kneels by the box and looks up at him. Their shadows long on the wall. Exactly two people.

### 15 · `d38_s6b_cappotto.webp`
> The narrow hallway of Simon's flat from the first image. Simon, in his white T-shirt, holds Sara's coat open for her like a doorman, grinning. Sara turns her back to slip her arms into it, cheeks still pink from laughing, hair a little messy from the fall. Exactly two people.

### 16 · `d38_j3e_poltrona.webp`
> The same carpet, take-away cartons and black-and-white film light as the first image. Joanie sits very still with both hands flat on the carpet, flushed to the tips of her ears, lips parted, listening as if she had forgotten to breathe. Sara in fox pyjamas leans back on her elbows with her feet in Joanie's lap, laughing softly as she talks, looking straight into Joanie's eyes. Nobody touches anyone else with their hands. Warm, secret, fully clothed. Exactly two people.

## Controlli

- **3–6 (NSFW, spinning):** Sara sempre vestita (camicetta bianca, pantaloni grigi), nessuna nudità né dettaglio esplicito; la mano dentro i pantaloni solo nella 5, sempre coperta dalla stoffa (Jody, 18/12); capelli **bagnati** (le CG del 36 li avevano asciutti: qui li vogliamo umidi); Sara sorride o è persa nel piacere, mai in colpa (§7); Joanie e Simon non si vedono, al massimo una macchia blu.
- **7–9:** il top verde foderato e opaco, come nelle CG già fatte del 38.
- **10:** Sara col top verde salvia della notte, non col pizzo verde; Josh senza occhiali (dorme quasi).
- **1:** Josh nella camicia azzurra stirata (dopo l'incontro con Joanie), non in canottiera.
- **16:** solo parole: le mani di Joanie ferme sul tappeto, nessuna tocca sé stessa o l'altra; entrambe in pigiama, nessuna nudità; Sara ride.
- **12–13:** Sara in pigiama con le volpi, seduta sul tappeto (in `j2_smalto` era sul divano: va bene uno o l'altro, ma uguale nelle due).

## Esiti

- **1 `d33_n6_tardi`** (18/12): accettata. Camicia di Josh grigio-lilla più che azzurra; Sara sorride serena più che colpevole; camera diversa dalla `d33_n5` (letto, coperta a fiori blu, specchio). Cappotto abbottonato e borsa a tracolla come chiesto.
- **2 `d33_j0_auto`** (18/12): accettata. Stesso portone verde, bicicletta, lampione e giacca di pelle di `d33_j1_portone`. Sara a labbra chiuse più che socchiuse.
- **3 `d36_f4_respiro`** (18/12): accettata. Stesso oblò rivettato, lampada e porta di `d36_f3`; capelli bagnati. Il fiato è un soffio visibile più che un cerchio di condensa; una goccia sotto l'occhio può sembrare una lacrima, ma Sara sorride.
- **4 `d36_f5_cintura`** (18/12): accettata. Stesso corridoio, cappotto beige e borsa a terra, mano sopra i pantaloni all'altezza del bacino. Sara sorride ma non si morde il labbro, guarda in basso più che verso l'oblò; camicetta con due bottoni aperti e scollatura, la mano libera sulla porta e non sullo stipite.
- **5 `d36_f6_vetro`** (18/12): **provvisoria**. Posa giusta (patta aperta, mano dentro coperta, occhi chiusi, sorriso, fiato sul vetro); ma stile e luce staccano dalle altre tre (sfondo chiaro, tratto più schizzato, niente corridoio buio), formato 1344×768, la mano libera sulla cornice dell'oblò e non sullo stipite. Da rigenerare se Jody vuole.
- **5 `d36_f6_vetro`, seconda versione** (18/12): accettata, sostituisce la provvisoria. Corridoio buio, lampada e luce blu come le altre; il riflesso di Sara nell'oblò; mano dentro i pantaloni coperta. Ancora 1344×768.
- **6 `d36_f7_dopo`** (18/12): accettata. Testa indietro, occhi chiusi, sorriso, pantaloni ancora aperti, mano sulla pancia; appoggiata alla porta più che allo stipite; oblò poco appannato. 1344×768.
- **7 `d38_d0_angolo`** (18/12): accettata. Daniel in completo scuro a tre pezzi con camicia aperta, come in `d38_d1_tavola` (più fedele del «charcoal jacket» del prompt); Sara con cappotto marrone aperto, top verde, pantaloni scuri e borsa come in `d1`; crepuscolo e lampioni.
- **8 `d38_d2b_pesce`** (18/12): accettata. Victor a braccia spalancate, Eleanor alza gli occhi col calice, Sara ride di gusto, Daniel divertito; stessa stanza di `d1`. Quattro persone invece di sei.
- **9 `d38_d5c_bivio`** (18/12): accettata. Semaforo verde, strada che si divide (colline a sinistra, città dritto), luce verde sui volti. Sara guarda Daniel invece del parabrezza: si guardano entrambi, serio, funziona.
- **10 `d38_d16_abbraccio`** (18/12): **provvisoria**. Scena giusta (Josh senza occhiali addormentato, Sara col top verde salvia, occhi aperti, gli tiene le mani sulla pancia, stessa camera di `d33_n6`), ma Josh ha spalle e braccia muscolose: contrasta col vademecum F3 («non è molto prestante»).
- **11 `d38_a0_pera`** (18/12): accettata. Abiti identici a `d38_a2_facce` (cappotto cammello, maglione crema, borsa a tracolla; giacca di jeans, felpa verde, catenina), quattro libri in vetrina, pera, luce del crepuscolo.
- **12 `d38_j3a_domanda`** (18/12): accettata. Stessa stanza e stessa posa di `d38_j2_smalto` (Sara sul divano, piede in mano a Joanie): il prompt del lotto diceva «piede in grembo», corretto all'invio per continuità. Joanie seria col pennello fermo, Sara colta a labbra aperte.
- **13 `d38_j3d_golosa`** (18/12): accettata. Joanie col calzino solo (continuità con `d38_j1_porta`), timida, senza occhiolino; Sara sul divano divertita, con le unghie dei piedi già smaltate (continuità con `j2`).
- **16 `d38_j3e_poltrona`** (18/12): accettata. Stesse pose di `j3c_racconta`, Joanie ha lasciato i piedi e tiene le mani piatte sul tappeto, rossa fino alle orecchie, labbra aperte; Sara ride. L'espressione di Joanie tende più allo stupore che al desiderio: regge per «as if she'd forgotten to breathe».
- **14 `d38_k4b_attesa`** (18/12): accettata. Stanza, pioggia, semafori e lampada di `k3_scatola`; Jacob in piedi al centro con le mani lungo i fianchi (anello visibile), Sara inginocchiata senza cappello (il cappello è sul cappotto a terra), ombre lunghe sul muro. La scatola resta aperta: va bene per entrambi i rami.
- **15 `d38_s6b_cappotto`** (18/12): accettata. Ingresso di Simon coerente con `s1_porta` (pareti verdi, bici, insegna della ciclofficina), abiti di `s6_caduta`, Simon le tiene il cappotto come un portiere, Sara ride voltandosi. Il lotto è completo; resta provvisoria solo la 10 (`d38_d16_abbraccio`).
