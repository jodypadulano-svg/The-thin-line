# Inquadrature del giorno 31 — «Called Shot»

Decisioni: [registro](../decisioni.md), «Giorno 31 · Scheda approvata» (09/12); [scheda](../narrative/giorno31-scheda-2026-12-09.md). Codice: `game/episodio3/ep3_giorno31.rpy`, `game/percorsi/secondi_appuntamenti.rpy`, `game/percorsi/jacob_incontri.rpy` (`jacob_incontro_2`), `game/percorsi/inchiesta_caselle.rpy` (enoteca, biglietto), `game/percorsi/palestra_sessioni.rpy` (gambe, goblet squat).
**54 CG. Fatte: 54/54** (le 2 nuove sono per la continuità degli abiti, AB1–AB2). **Le genera Jody con Mage o Imagen (08/12), non in locale:** Claude passa prompt e riferimenti, una CG alla volta; le approvate vanno in `game/images/cg/ep3/`. Ogni giocata ne vede solo una parte (rami alternativi: A2 dedica/attacco, P1–P2 con pagine / P3–P4 senza, un solo secondo appuntamento, G3 o G4–G5).
**Non da rifare:** le CG riusate dal giorno 24 (`images/cg/ep2/d24_*`, `jacob1_08_uscita`) per il primo appuntamento, la routine di rientro e Josh che esce. In più i **video** `images/video/ep3/d31_lento_jacob.webm` (il lento con Jacob, 15 s, 480p: sostituisce la CG J6, Jody 10/12), `images/video/ep3/d31_bacio_daniel.webm` (il bacio a Daniel, 40 s, 480p: sostituisce le CG D7 e D8, Jody 09/12) e `images/video/ep3/d31_daniel_sguardi.webm` (descritto in [prompt-audio.md](../prompt-audio.md)).

Ordine di lavoro: M1–M3, Q1–Q4, P1–P4, G1–G5, F1, H1, D0–D6 (Daniel; D5 è il momento-chiave, il bacio è un video), J1–J8, S1–S4, R1–R3, C1–C4, O1–O5.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Howard | `howard_acquerello_candidato.webp` | Howard, 64, exactly as in the reference: short, heavy, round face, thinning grey hair, round wire glasses, beige cardigan over a checked shirt, brown trousers |
| Barbara | `barbara_acquerello_candidato.webp` | Barbara, 63, exactly as in the reference: voluminous red hair, red lipstick, curvy, tall, leopard-print jacket |
| Daniel | `daniel_acquerello_candidato.webp` | Daniel, 43, exactly as in the reference, assured, elegant |
| Darius | `darius_acquerello_candidato.webp` | Darius, 25, exactly as in the reference: Black, medium-length frizzy hair, streetwear |
| Simon | `simon_acquerello_candidato.webp` | Simon, 30, exactly as in the reference, athletic, very tall |
| Jacob | `jacob_acquerello_riferimento.webp` | Jacob, 31, exactly as in the reference: very tall and broad, shaved head, goatee without a moustache, heavy ring on his hand |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |

## Luoghi (`riferimenti/luoghi/`)

`ufficio_barbara.webp`, `redazione.webp`, `caffe_di_fronte.webp`, `palestra_sala.webp`, `casa_cucina.webp`, `casa_camera_mattina.webp`, `fiume.webp` (mercatino, solo per il tono), `locale.webp` / `locale_divanetto.webp` (concerto di Joanie, solo per il tono), `ristorante.webp` (salottino di Daniel, solo per il tono), `auto_notte.webp`, `casa_howard.webp`, `pianerottolo.webp`. Del giorno 24: `ep2/jacob1_02_bancone.webp` e `jacob1_04_jukebox.webp` (il The Lantern). **Senza riferimento, descritti nel prompt:** il retro del The Lantern con il biliardo (il locale il mercoledì è chiuso), la galleria dei manifesti, il mercatino serale, il chiosco dei fiori davanti alla stazione, il reception della palestra, la strada sotto casa di Sara.

## Abiti (PROPOSTA di Claude: da confermare con Jody prima della prima CG)

- **Sara al lavoro, mattina e pranzo (M, Q1–Q3, P):** come il 22 e il 24: camicetta bianca abbottonata fino in cima, cardigan color avena abbottonato, jeans scuri, stivaletti marroni. **Inchiesta fuori redazione (Q4):** il **cappotto marrone** con cintura (Jody 08/12), come in `ep3/d29_d1_incontro_helga.webp`.
- **Palestra (G):** gli abiti da allenamento di `ep3/d29_g1_palestra.webp`. **Cucina, romanzo (F1) e notte (H1):** cardigan beige aperto sulla camicetta crema e jeans scuri (F1, rifatta il 10/12); maglietta larga chiara (H1), come il 30.
- **Daniel (D0–D6), fisso:** il **vestito nuovo blu notte** (decisione 09/12), non il verde del jazz club: aderente, scollo tondo profondo ma sobrio, maniche a tre quarti, al ginocchio; scarpe nere con tacco alto, nuove; cappotto corto nero per la strada; orecchini buoni. Dal tacco rotto (D3 in poi): la scarpa sinistra col tacco spezzato in mano. **Daniel:** abito scuro senza cravatta, come il 24.
- **Jacob (J):** cappotto ruggine del 24 sopra un maglione bordeaux e jeans neri. **Jacob:** camicia scura con le maniche arrotolate, l'anello (come il 24).
- **Simon (S):** Sara: giacca di jeans, maglietta bianca, gonna lunga color senape, stivaletti. **Simon:** la camicia blu stirata, maniche arrotolate, jeans.
- **Darius (R):** Sara: maglia a righe blu e bianche morbida, jeans a vita alta, sneaker bianche. **Darius:** streetwear come nel riferimento.
- **Joanie (C):** Sara: top nero aderente, gonna corta color prugna, stivaletti, giacca corta. **Joanie:** maglione largo scuro, come il 24, ma uscita serale (giacca di pelle).
- **Howard (O):** Sara: abito a maglia color prugna, scollo tondo chiuso, tre quarti, sotto il ginocchio, piccoli orecchini d'oro. **Howard:** cardigan beige con **la cravatta** sotto, camicia a quadri.

## Personaggi nuovi senza riferimento: come trattarli (PROPOSTA)

| Personaggio | Dove | Proposta |
|---|---|---|
| **Maud** (cantante, amica di scuola di Joanie) | C1–C3 (al palco, sfocata in C2 e C3) | Nessun foglio: la creiamo **dentro C1** (sola sul palco, vista bene) e poi C1 è il suo riferimento per C2–C3. Aspetto: venticinque-trent'anni, caschetto nero con frangia, abito vintage a fiori, chitarra acustica vecchia e graffiata, sgabello. Accanto a Joanie e Sara resta di sfondo, mai protagonista. |
| **Commesso dell'enoteca** | Solo voce al telefono | **Nessuna CG**, nessun riferimento. Q1 mostra solo Sara al telefono. |
| **Fioraia** | Q4 (una sola CG) | Nessun foglio: descritta nel prompt (sessant'anni, grembiule verde, mani grosse, capelli grigi raccolti). Q4 è l'unica immagine in cui compare. |
| **Receptionist della palestra** | G2 (una sola CG) | Nessun foglio: descritta nel prompt (poco più che ventenne, coda di cavallo, polo scura della palestra). Se tornerà nelle prossime sessioni, G2 diventa il suo riferimento. |
| **Venditore del mercatino** | S2 | Descritto nel prompt (anziano, baffi, berretto di lana, braccia conserte); non ricorre. |

Tutti gli altri (Barbara, Darius, Daniel, Howard, Jacob, Joanie, Simon, Josh) hanno già il loro riferimento.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d31_a1_consegna.webp` | Mattina: Barbara alla scrivania legge un impaginato stampato con la penna rossa in mano, Sara in piedi davanti ad aspettare | `ufficio_barbara.webp`, Barbara, Sara |
| ✅ | `d31_a2_dedica.webp` | Dettaglio: la penna rossa di Barbara cancella un breve paragrafo in corsivo in fondo alla pagina; la mano piatta di Sara sulla scrivania | M1, Barbara |
| ✅ | `d31_a2_attacco.webp` | Barbara si appoggia allo schienale e tiene la pagina a distanza di braccio; Sara in piedi col taccuino stretto al petto | M1, Barbara, Sara |
| ✅ | `d31_d1_telefonata.webp` | Redazione: Sara al telefono con gli appunti dell'albergo aperti, accanto una lista di vini stampata | `ep3/d30_a1_telefonate.webp`, Sara |
| ✅ | `d31_d2_indirizzo.webp` | Dettaglio: la penna di Sara scrive una breve riga d'indirizzo sotto gli appunti, il filo del telefono attraversa la pagina | Q1 |
| ✅ | `d31_e1_biglietto.webp` | Un biglietto piegato e battuto a macchina nella casella di Sara, tre righe sfocate; la mano di Sara lo estrae | `redazione.webp`, Sara |
| ✅ | `d31_e2_fioraia.webp` | Chiosco dei fiori di fronte a una stazione: la fioraia incarta tulipani, Sara davanti ai secchi con il taccuino | `ep3/d29_d1_incontro_helga.webp`, Sara |
| ✅ | `d31_b1_pagine.webp` | Pranzo: Darius al tavolo alla finestra del caffè fa scivolare verso Sara una pila di pagine piene di matita; Sara si siede con un panino | `caffe_di_fronte.webp`, `ep2/d24_b1_darius_libro.webp`, Darius, Sara |
| ✅ | `d31_b2_lettura.webp` | Darius, serio, coi gomiti sulle pagine, batte un paragrafo con la matita; Sara ascolta, il panino dimenticato | P1, Darius |
| ✅ | `d31_b1_gioco.webp` | Senza pagine: Darius e Sara fingono di leggere il menù e intanto osservano una coppia anziana al tavolo accanto | `caffe_di_fronte.webp`, Darius, Sara |
| ✅ | `d31_b2_libro.webp` | Darius si appoggia indietro con le mani dietro la testa e chiede qualcosa; Sara sorride al panino | P3, Darius |
| ✅ | `d31_g1_borraccia.webp` | Palestra, sera: una borraccia abbandonata a terra accanto a un vogatore, Sara in tenuta da allenamento si china a raccoglierla | `palestra_sala.webp`, `ep3/d29_g1_palestra.webp`, Sara |
| ✅ | `d31_g2_reception.webp` | Reception: Sara porge la borraccia ammaccata e piena di adesivi alla giovane receptionist, che la mette in una cassetta degli oggetti smarriti stracolma | G1, Sara |
| ✅ | `d31_g3_sola_gambe.webp` | Sara alla leg press spinge la pedana con entrambi i piedi; cyclette e leg curl dietro | G1, Sara |
| ✅ | `d31_g4_goblet_mostra.webp` | Simon tiene un manubrio dritto contro il petto per dimostrare, Sara di fronte a piedi larghi che copia la posizione | `palestra_sala.webp`, `ep3/d29_g3_lat_regolazione.webp`, Simon, Sara |
| ✅ | `d31_g5_goblet_giu.webp` | Di profilo: Sara scende nel goblet squat col manubrio al petto, schiena dritta; Simon accovacciato a un passo, guarda le sue ginocchia | G4, Simon, Sara |
| ✅ | `d31_f1_romanzo.webp` | Sara al tavolo di cucina nella luce della lampada, portatile aperto, matita dietro l'orecchio, una pagina stampata piena di cancellature accanto | `ep3/d29_h1_romanzo.webp`, Sara |
| ✅ | `d31_n0_abito.webp` | Sara davanti allo specchio in camera col vestito blu notte, tiene per i cinturini un paio di scarpe nuove col tacco alto | `casa_camera_mattina.webp`, `ep2/d24_n0_armadio.webp`, Sara |
| ✅ | `d31_n1_salottino.webp` | Salottino privato di un ristorante elegante: legno scuro, un tavolo rotondo per due, una sola lampada; un cameriere chiude la porta dietro Daniel e Sara | `ristorante.webp`, Daniel, Sara |
| ✅ | `d31_n2_aneddoto.webp` | Sara racconta con entrambe le mani, imita il getto di un rubinetto; Daniel appoggiato allo schienale col bicchiere, divertito | D1, Daniel, Sara |
| ✅ | `d31_n3_tacco.webp` | Strada notturna acciottolata: Sara ferma con un tacco spezzato in mano, ride incredula; Daniel si volta verso di lei | `ep2/d24_n9_uscita.webp`, Daniel, Sara |
| ✅ | `d31_n4_auto.webp` | Sara seduta su un muretto basso con una scarpa tolta; l'auto scura di Daniel si ferma davanti a lei, lui scende ad aprire la portiera | D3, `auto_notte.webp`, Daniel, Sara |
| ✅ | `d31_n5_canzone.webp` | Nell'auto di notte: Sara si volta sorpresa verso il cruscotto mentre parte una canzone; Daniel guida con una mano, le luci della città scorrono | D4, `auto_notte.webp`, Daniel, Sara |
| ✅ | `d31_n6_sotto_casa.webp` | L'auto ferma davanti al portone di Sara; lei è mezza fuori dalla portiera con la scarpa rotta in mano, Daniel al volante la guarda | D5, Daniel, Sara |
| ✅ | `d31_h1_telefono.webp` | Notte: Sara a letto al buio col telefono acceso fra le mani, Josh addormentato di schiena | `casa_camera_mattina.webp`, `ep3/d30_g1_telefono.webp`, Josh, Sara |
| ✅ | `d31_j1_biliardo.webp` | Retro del locale chiuso di Jacob: tavolo da biliardo sotto una lampada bassa, un telo piegato su una sedia; Jacob impomata la stecca, Sara sulla porta col cappotto sul braccio | `ep2/jacob1_02_bancone.webp`, Jacob, Sara |
| ✅ | `d31_j2_scommessa.webp` | Jacob appoggiato alla stecca dall'altra parte del tavolo, sorriso lento, tiene fra due dita un ombrellino da cocktail; Sara ride con le mani sui fianchi | J1, Jacob, Sara |
| ✅ | `d31_j3_bordo.webp` | Angolo basso lungo il panno verde: una palla si ferma sull'orlo di una buca d'angolo, Sara dietro ancora china sulla stecca, Jacob sullo sfondo con le mani sul viso | J1, Jacob, Sara |
| ✅ | `d31_j4_colpo.webp` | Sara china sul tavolo per un colpo facile, la palla a un palmo dalla buca, lo sguardo alzato su Jacob; lui immobile, la osserva | J1, Jacob, Sara |
| ✅ | `d31_j5_ombrellino.webp` | Jacob al bancone beve serio un cocktail analcolico rosa acceso con l'ombrellino, mignolo alzato; Sara su uno sgabello ride nella mano | `ep2/jacob1_02_bancone.webp`, Jacob, Sara |
| ✅ | `d31_j7_bordo_tavolo.webp` | Sara e Jacob seduti fianco a fianco sul bordo del tavolo da biliardo, le stecche attraverso le ginocchia, parlano piano sotto la lampada | J1, Jacob, Sara |
| ✅ | `d31_j8_ritorno.webp` | Sara torna a casa da sola sotto i lampioni, mani nelle tasche del cappotto, un piccolo sorriso privato | `ep2/jacob1_08_uscita.webp`, Sara |
| ✅ | `d31_s1_mercatino.webp` | Mercatino serale sul fiume: file di lampadine sulle bancarelle, Simon in camicia blu aspetta davanti a un furgone di hamburger con due sacchetti, Sara arriva tra la folla | `fiume.webp`, `ep2/d24_s2_muretto.webp`, Simon, Sara |
| ✅ | `d31_s2_spezie.webp` | Simon chino su una bancarella di spezie sotto le luci tiene un cono di carta di spezia rossa sotto il naso di Sara; il vecchio venditore guarda a braccia conserte | S1, Simon, Sara |
| ✅ | `d31_s3_bustina.webp` | Dettaglio: le mani di Simon piegano una bustina di carta con la spezia e la mettono nel palmo di Sara, lampadine sfocate dietro | S2, Simon |
| ✅ | `d31_s4_passeggiata.webp` | Simon e Sara camminano piano in fondo al mercato, lungo il fiume, le bancarelle che chiudono dietro di loro; ridono entrambi | S1, Simon, Sara |
| ✅ | `d31_r1_mostra.webp` | Galleria luminosa piena di manifesti pubblicitari anni Sessanta a colori piatti: Darius davanti a quello di una casalinga sorridente col tostapane, Sara accanto con un bicchiere di vino di carta | `ep2/d24_b1_darius_libro.webp`, Darius, Sara |
| ✅ | `d31_r2_storie.webp` | Darius indica con il bicchiere di plastica un manifesto (uomo col cappello che accende la sigaretta a una donna) e si china a sussurrare a Sara, che trattiene una risata | R1, Darius, Sara |
| ✅ | `d31_r3_panchina.webp` | Darius e Sara seduti su una panchina in mezzo alla galleria, i bicchieri a terra tra i piedi; lui racconta con tutte e due le mani | R1, Darius, Sara |
| ✅ | `d31_a1_concerto.webp` | Piccolo locale a lume di candela da trenta sedie: una cantante con la chitarra acustica su uno sgabello sul palco basso; Joanie e Sara strette su un divanetto vicino al palco con due bicchieri di vino | `locale_divanetto.webp`, Joanie, Sara |
| ✅ | `d31_a2_sussurri.webp` | Joanie si china vicino a Sara sul divanetto, le sussurra all'orecchio e ride; la cantante sfocata dietro di loro | C1, Joanie, Sara |
| ✅ | `d31_a3_spalla.webp` | Primo piano: la testa di Joanie sulla spalla di Sara mentre la cantante suona un pezzo lento, luce di candela sui visi, Sara la guarda dall'alto | C1, Joanie, Sara |
| ✅ | `d31_a4_saluto.webp` | Fuori dal locale di notte: Joanie abbraccia Sara sul marciapiede per salutarla, la finestra illuminata dalle candele dietro di loro | C1, Joanie, Sara |
| ✅ | `d31_o1_tavola.webp` | Il tavolino di Howard apparecchiato con tovaglia bianca di pizzo, due candele alte e i piatti buoni; Howard con la cravatta sotto il cardigan scosta una sedia per Sara | `casa_howard.webp`, Howard, Sara |
| ✅ | `d31_o2_arrosto.webp` | Howard affetta l'arrosto con grande concentrazione, un'estremità bruciata; Sara tende il piatto e sorride con gentilezza | O1, Howard, Sara |
| ✅ | `d31_o3_brindisi.webp` | Howard alza un calice di vino rosso oltre le candele verso Sara, il viso pieno di speranza; Sara alza il suo | O1, Howard, Sara |
| ✅ | `d31_o4_candele.webp` | A fine serata: le candele consumate a metà, Howard racconta con le mani mentre Sara ride col mento sul palmo | O1, Howard, Sara |
| ✅ | `d31_o4d_dolce.webp` | **Sfondo della scelta «Is there anything else I can do for you?» (solo con Interest Howard > 50 e Corruption > 50):** primo piano di Sara dolce, carina e docile al lavello, lo strofinaccio fra le mani, la testa un po' inclinata, sguardo morbido verso Howard | O4b, Howard, Sara |
| ✅ | `d31_o4b_piatti.webp` | Sara in abito prugna con le maniche tirate su lava i piatti buoni nel lavello di Howard, lui accanto li asciuga con lo strofinaccio | O1, Howard, Sara |
| ✅ | `d31_o4c_camera.webp` | **Solo con Interest Howard > 50, Corruption > 50 e Complesso già attivo:** nella camera di Howard, luce di lampada, i due siedono fianco a fianco sul bordo del letto e parlano piano, Sara rilassata e sorridente | O1, Howard, Sara |
| ✅ | `d31_o4e_tardi.webp` | **Solo nel ramo della camera:** Sara, seduta sul bordo del letto, vede l'orologio sul comodino e capisce che è tardissimo, una mano sulla bocca, occhi spalancati; Howard accanto, dolcemente sorpreso | O4c, Howard, Sara |
| ✅ | `d31_o5_porta.webp` | Howard accompagna Sara sul pianerottolo dalla porta, la luce delle candele alle spalle, la cravatta allentata | `pianerottolo.webp`, O1, Howard, Sara |
| ✅ | `d31_orecchino.webp` | Primo piano di Sara che si mette un orecchino, nessun vestito visibile: vale per ogni appuntamento | `ep2/d24_g1_specchio.webp`, Sara |
| ✅ | `d31_howard_spia.webp` | Howard, da solo, sbircia dalla porta verde socchiusa (Sara fuori campo): vale per ogni appuntamento | `ep2/d24_g2_howard_vede.webp`, Howard |

## Prompt

### M1 · `d31_a1_consegna.webp`
> The office from the first image, bright morning light, medium shot: the same burgundy velvet armchair, dark wooden desk, roses, framed photographs and glass wall onto the newsroom. Barbara sits at her desk with a burgundy silk scarf at her neck, reading a printed full-page layout held in one hand, a red pen in the other, eyebrows slightly raised. Standing in front of the desk, hands folded and waiting, Sara in a crisp white blouse buttoned to the collar under a buttoned oat-coloured cardigan, dark jeans, brown ankle boots, wavy but not curly hair. Exactly two people.

### M2 · `d31_a2_dedica.webp`
> Close detail of the same desk and printed page as the first image, seen from above. Barbara's hand with red nails and a heavy gold bracelet, leopard-print cuff, draws a firm red line through a short italic paragraph at the very end of the printed page, a light unreadable block of text. Beside it, a young woman's slim hand with natural nails, in an oat cardigan sleeve, lies flat on the dark wood, fingers slightly tense. Morning light, all text blurred and unreadable. Two hands only, no faces.

### M3 · `d31_a2_attacco.webp`
> The same office, desk and morning light as the first image, medium shot. Barbara leans back in her burgundy velvet armchair and holds the printed page at arm's length in one hand, red pen resting in the other, her head tilted and an appraising, unreadable expression. Sara in the same white blouse, oat cardigan, dark jeans and brown ankle boots stands at the desk with a notebook pressed against her chest, waiting, holding her breath. The text is unreadable. Exactly two people.

### Q1 · `d31_d1_telefonata.webp`
> Same newsroom, desk, telephone, mug and framing as the first image, fresh morning daylight. Change the clothes: Sara no longer wears the dusty-blue dress; she wears a crisp white blouse buttoned to the collar under a buttoned oat-coloured cardigan. She holds the beige receiver to her ear and with her free hand rests a pen on an open notebook full of short unreadable notes; beside it lies a wine list printed from the internet, text unreadable. She has the bright, slightly mischievous expression of someone pretending to be a customer. Only one person in the foreground.

### Q2 · `d31_d2_indirizzo.webp`
> Close detail of the same newsroom desk and notebook as the first image, seen from above. A young woman's slim hand with natural nails, in an oat cardigan sleeve, writes a short address line with a ballpoint pen under the earlier hotel notes; the curly cord of the beige telephone lies across the page. All writing out of focus and unreadable. No faces.

### Q3 · `d31_e1_biglietto.webp`
> The newsroom from the first image, close medium shot of the wall of staff pigeonholes. A small folded note, typed, three short lines out of focus, sticks out of one of the pigeonholes; Sara, in a white blouse and oat cardigan, takes it out with two fingers, eyes already on it, curious and wary. Morning daylight, desks soft in the background. Only one person.

### Q4 · `d31_e2_fioraia.webp`
> Take only the coat from the first image, not its hotel lobby or other people. Daylight at a flower stall opposite a railway station, the old station front and a few passers-by soft in the background. An older florist, around sixty, grey hair pinned up, green apron, large practical hands, wraps a bunch of yellow tulips in paper behind a row of full buckets of flowers. In front of the buckets Sara, wearing the long brown belted trench coat worn by the young woman in the first image, buttoned up to the chest so that no dress shows, with the brown leather shoulder bag, holds an open notebook and listens, serious and attentive. Exactly two people in focus.

### P1 · `d31_b1_pagine.webp`
> The café from the first image, lunchtime, the same table by the window. Darius, in his streetwear as in the second image, slides a stack of printed pages crowded with pencil notes in the margins across the table towards the young woman, with a small proud smile. Sara, in a white blouse under a buttoned oat-coloured cardigan, sits down opposite with a sandwich in her hand, looking at the pages with curiosity. Window light, passers-by blurred outside. The pages are unreadable. Exactly two people.

### P2 · `d31_b2_lettura.webp`
> Same café table, window, clothes and lunchtime light as the first image, closer shot. Darius leans across the table on his elbows over the pages, for once completely serious, and taps one paragraph with the tip of a pencil. Sara listens, a sandwich forgotten in her hand, lips slightly parted, struck by what he is saying. The pages are covered in pencil and unreadable. Exactly two people.

### P3 · `d31_b1_gioco.webp`
> The café from the first image, lunchtime, the same table by the window. Darius in his streetwear and Sara in a white blouse under a buttoned oat-coloured cardigan sit opposite each other, both holding menus up in front of their faces and peeking over the top at an older couple at the next table, who are talking and do not notice them; the two of them have conspiratorial little smiles. A sandwich plate in front of Sara. Window light. Exactly four people: the two young ones in the foreground, the older couple soft behind.

### P4 · `d31_b2_libro.webp`
> Same café table, window, clothes and light as the first image, medium shot. Darius leans back in his chair with both hands behind his head, relaxed, asking something casual with a curious look. Sara smiles down at her sandwich, a little shy, a lock of wavy hair at her cheek. Exactly two people.

### G1 · `d31_g1_borraccia.webp`
> The gym floor from the first image in the early evening, warm light. A lone dented water bottle covered in stickers has been left on the rubber floor beside a rowing machine. Sara, wearing the same training clothes as in the second image, bends to pick it up, one hand on the rower, curious. Only one person in the foreground; the rest of the gym is empty or softly blurred.

### G2 · `d31_g2_reception.webp`
> Same gym, light and training clothes as the first image, new setting: the gym reception desk by the entrance, medium shot across the counter. Sara holds out the dented sticker-covered water bottle with a friendly smile to a young receptionist, around twenty-two, hair in a ponytail, dark polo shirt with the gym logo (not readable), who is putting it into a cardboard lost-property box already overflowing with odd water bottles, gloves and towels, her expression resigned and amused. Exactly two people.

### G3 · `d31_g3_sola_gambe.webp`
> Same gym, light and training clothes as the first image, medium shot. Sara sits at the leg press, pushing the loaded platform away with both feet, knees bent, shoulders back, concentrating with a small focused smile. Behind her, soft and empty, the stationary bikes and a leg curl machine. Only one person.

### G4 · `d31_g4_goblet_mostra.webp`
> The gym from the first image in the evening, same equipment and light. Medium two-shot. Simon, in a fitted grey T-shirt and shorts, holds a single dumbbell upright against his chest with both hands to demonstrate, feet planted a little wider than his hips, calm and encouraging. Facing him, Sara in the training clothes from the second image stands with feet apart, copying his stance with an unsure little frown, hands clutching an imaginary weight. Exactly two people.

### G5 · `d31_g5_goblet_giu.webp`
> Same gym, clothes and light as the first image, side angle. Sara is low in a goblet squat, a dumbbell held against her chest, her back straight and her knees tracking outward, face concentrated and a little amused at herself. Simon crouches a step away, watching her knees, one hand lightly raised as if ready to correct, smiling. Exactly two people.

### F1 · `d31_f1_romanzo.webp`
> The couple's kitchen from the first image in warm lamplight, evening, medium shot. Sara, in an open chunky oat-beige cardigan over a cream button-up blouse and dark jeans, sits alone at the wooden table with the laptop open in front of her and a pencil tucked behind her ear, one hand lifting a printed page covered in her own crossings-out as she reads it with a concentrated half-smile. A mug and a few more pages beside the laptop. Only one person.

### D0 · `d31_n0_abito.webp`
> The couple's bedroom from the first image in the evening, warm lamplight: light, airy watercolor, NOT a dark digital painting. Sara stands in front of the wardrobe mirror in a fitted midnight-blue dress with a deep but modest round neckline, three-quarter sleeves, knee length, good small earrings; she holds a pair of new black high-heeled shoes by their straps in one hand, examining them with a half-doubtful, half-delighted look. Her reflection is visible in the mirror. Only one person.

### D1 · `d31_n1_salottino.webp`
> Use the first image only for the tone: a small private dining room in an elegant restaurant, dark wood panelling, one round table laid for two with a white cloth, a single warm lamp, a closed door. Wide shot from inside the room. A waiter in a dark jacket has just closed the door and is leaving behind the two guests. Daniel, in a dark suit without a tie, holds the back of a chair for Sara, who has just come in wearing a fitted midnight-blue dress with a deep rounded neckline, three-quarter sleeves, knee length, a short black coat over her arm, high black heels, wavy but not curly hair, a look of delighted surprise. Exactly three people.

### D2 · `d31_n2_aneddoto.webp`
> Same private dining room, round table, lamp and clothes as the first image, medium shot. Sara in her midnight-blue dress sits at the table telling a story with both hands in the air, miming a gushing tap with her fingers, laughing, eyes bright. Across the table Daniel in his dark suit leans back in his chair with a glass in his hand, amused, relaxed, in complete control, watching her more than listening. Two plates and two glasses on the white cloth. Exactly two people.

### D3 · `d31_n3_tacco.webp`
> The night street from the first image reworked as a quiet cobbled street outside a restaurant, a few street lamps, closed shopfronts, nobody else about. Sara, in her midnight-blue dress and short black coat, has stopped on the cobbles on one leg and holds a black high-heeled shoe with its heel snapped off in one hand, laughing in disbelief with her head tipped back. A few steps ahead, Daniel in his dark suit turns back towards her, one eyebrow raised, amused, not rushed. Exactly two people.

### D4 · `d31_n4_auto.webp`
> Same cobbled night street, lamps and clothes as the first image, wide shot. Sara sits on a low stone wall outside a closed bookshop, the left shoe off and lying beside her with its heel broken, her bare foot tucked up, the short black coat round her shoulders. Right in front of her, Daniel's dark sleek car has just pulled up at the kerb with its headlights glowing on the cobbles, and Daniel is getting out to open the passenger door, calm and unhurried. Use the second image only for the look of the car. Exactly two people.

### D5 · `d31_n5_canzone.webp`
> Inside Daniel's dark car at night, based on the second image, medium shot from the back seat, city lights streaking past outside the windows. Sara in the passenger seat, in her midnight-blue dress and short black coat, one bare foot tucked under her and the broken shoe in her lap, turns towards the dashboard in surprise and wonder as a song begins, lips parted. Daniel at the wheel in his dark suit drives with one hand, his eyes on the road, a small private smile. Soft warm dashboard glow. Exactly two people.

### D6 · `d31_n6_sotto_casa.webp`
> Same car, night and clothes as the first image, now stopped on a quiet residential street right outside the front door of an ordinary apartment building, a warm street lamp and the lit hallway behind the glass door. The passenger door is open and Sara is half out of the car, one foot on the pavement, the broken high-heeled shoe in her hand, looking back over her shoulder at the driver with a soft, hesitant smile. Daniel, still at the wheel in his dark suit, looks at her calmly, one hand on the steering wheel. Exactly two people.

### H1 · `d31_h1_telefono.webp`
> The couple's bedroom from the first image at night, same bed, wardrobe and bedside tables: light, airy watercolor in a faint warm glow, NOT a dark digital painting. Sara in a loose pale oversized T-shirt lies in bed on her side with the phone in both hands, the screen glow soft on her face (screen not visible), a small private smile. Next to her Josh, a slight sleeping figure with tousled hair, lies asleep with his back to her under the covers. Exactly two people.

### J1 · `d31_j1_biliardo.webp`
> Use the first image only for the club's style: the same warm wooden bar, bottles and neon, but this is the back room of the closed club. A full-size pool table with green cloth under a single low lamp; a dust sheet folded on a wooden chair; a cue rack on the wall. Medium-wide shot. Jacob, in a dark shirt with rolled sleeves, chalks the tip of a cue with the heavy ring on his hand, looking up with a slow grin. In the doorway Sara, in a burgundy sweater and black jeans, her rust-coloured coat over her arm, a hand on the door frame, amused. Exactly two people.

### J2 · `d31_j2_scommessa.webp`
> Same back room, pool table, low lamp and clothes as the first image, medium shot from the end of the table. Jacob leans on his cue across the green cloth with a slow, confident grin and holds up a small pink paper cocktail umbrella between two fingers like a trophy. Sara, on the other side of the table, hands on her hips, laughs and shakes her head, wavy hair swinging, accepting the dare with her eyes. Exactly two people.

### J3 · `d31_j3_bordo.webp`
> Same back room, pool table and low lamp as the first image, a low dramatic angle along the green cloth. In the foreground a pool ball has come to a stop exactly on the lip of a corner pocket, not yet falling in. Sara, behind the ball, is still bent over her cue in the burgundy sweater and black jeans, looking at it, stunned. In the soft background Jacob stands with both hands over his face. Exactly two people.

### J4 · `d31_j4_colpo.webp`
> Same back room, pool table and low lamp as the first image, medium shot from the side. Sara is bent over the green cloth lining up an easy shot, her cue steady, the ball only a hand's width from the pocket, her eyes lifted from the ball across the table to Jacob. Jacob stands very still on the far side, his cue upright in his hand, watching her without a smile, waiting. A quiet, charged moment. Exactly two people.

### J5 · `d31_j5_ombrellino.webp`
> The bar from the first image, now with only a couple of lamps lit. Jacob, in his dark shirt with rolled sleeves, sits at the bar and solemnly drinks a bright pink alcohol-free cocktail with a pink paper umbrella in it, little finger raised, utterly serious. Beside him on a stool, Sara in her burgundy sweater laughs into her hand, shoulders shaking. Exactly two people.

### J7 · `d31_j7_bordo_tavolo.webp`
> Same back room, low lamp and clothes as the first image, medium shot. Sara and Jacob sit side by side on the edge of the pool table, their cues laid across their knees, a comfortable half-metre between them, talking quietly, faces turned to each other in the lamplight; Jacob's expression is open and a little rueful, Sara's is thoughtful and kind. Exactly two people.

### J8 · `d31_j8_ritorno.webp`
> Take only the coat from the first image. A quiet street at night under warm street lamps, shuttered shopfronts, no one else about. Sara walks home alone, in the rust-coloured coat, hands in the coat pockets, her wavy hair moving a little in the night air, looking ahead with a small private smile. Medium wide shot from the front. Only one person.

### S1 · `d31_s1_mercatino.webp`
> Use the first image only for the river and the atmosphere: an open-air evening market along the riverbank, strings of warm light bulbs over wooden stalls, steam from a burger van, a crowd of people, dusk sky. Wide shot. In the middle-ground Simon, in the ironed blue shirt with rolled sleeves and jeans as in the second image, stands by the burger van holding two paper bags, a nervous hopeful smile. Sara arrives through the crowd towards him, wearing a denim jacket, white T-shirt, a long mustard skirt and ankle boots, waving with one hand. A crowd of soft unnamed extras around them.

### S2 · `d31_s2_spezie.webp`
> Same market, string lights, clothes and dusk as the first image, medium shot at a spice stall: open sacks and little jars of red, yellow and brown spices on a wooden table, hand-lettered signs unreadable. Simon bends over the table and holds a small paper cone of red spice under Sara's nose, eager and proud, as if he's showing her something precious. Sara leans in to smell it, eyes closing, delighted. Behind the table an elderly stallholder with a moustache and wool cap watches them with folded arms and a half-smile. Exactly three people in focus.

### S3 · `d31_s3_bustina.webp`
> Close view at the same spice stall as the first image, string lights blurred in the background. A large athletic man's hands neatly fold a small paper packet of spice and press it into a woman's open palm; the packet carries a single word in blocky handwriting, unreadable. Her slim hand with natural nails, a denim jacket cuff. Natural anatomy, five fingers each. No faces.

### S4 · `d31_s4_passeggiata.webp`
> Same market and riverbank as the first image, a bit later: the stalls are packing up in the background, crates being stacked, the string lights beginning to go out. Simon and Sara walk slowly side by side along the water's edge at the end of the market, both laughing at the same joke, Sara in her denim jacket and mustard skirt with a small paper bag in her hand, Simon in his blue shirt with a bag over his shoulder. Warm lamp light, blue dusk. Exactly two people in focus.

### R1 · `d31_r1_mostra.webp`
> A small bright gallery full of framed 1960s advertising posters in bold flat colours; none readable, no logos or text. Wide shot. In front of a poster of a smiling housewife holding a toaster, Darius, in his streetwear as in the first image, stands with his hands in his pockets, a playful grin. Beside him Sara, in a soft blue-and-white striped top, high-waisted jeans and white sneakers, holds a paper cup of wine, looking up at the poster with an amused smile. Exactly two people in focus, a few soft visitors in the background.

### R2 · `d31_r2_storie.webp`
> Same gallery, posters and clothes as the first image, medium shot. Darius points with his plastic cup at a poster of a man in a hat lighting a woman's cigarette, and leans towards Sara to whisper a story into her ear, wide-eyed and theatrical. Sara bites her lip, trying not to laugh, her shoulders shaking, cup raised to hide her smile. The posters' text is unreadable. Exactly two people.

### R3 · `d31_r3_panchina.webp`
> Same gallery, posters and clothes as the first image, medium wide shot. Darius and Sara sit side by side on a wooden bench in the middle of the gallery, the plastic cups on the floor between their feet. Darius tells a story with both hands in the air, completely absorbed; Sara watches him laughing out loud, relaxed, her shoes slightly off her heels. A few visitors moving blurred in the background, one man in a scarf watching them. Exactly two people in focus.

### C1 · `d31_a1_concerto.webp`
> Use the first image only for the tone of a small, cosy bar. A tiny candlelit music bar with about thirty mismatched chairs and a low stage. On the stage Maud, a singer in her late twenties with a black bob and fringe, a vintage floral dress, sits on a stool with an old scratched acoustic guitar, singing with her eyes half closed. In the front, squeezed together on a small velvet sofa with two glasses of red wine, Joanie, in her dark loose jumper and a leather jacket, and Sara, in a fitted black top, a short plum skirt, ankle boots and a short jacket, both turned towards the singer, smiling. Warm candlelight, wide shot. Exactly three people in focus.

### C2 · `d31_a2_sussurri.webp`
> Same bar, candles, sofa and clothes as the first image, closer shot. Joanie leans very close to Sara on the little sofa and whispers into her ear, laughing, one hand cupped beside her mouth. Sara laughs back, wide-eyed, covering her mouth with her hand. Behind them, soft and blurred, the singer on her stool with the guitar. Warm candlelight. Exactly two people in focus.

### C3 · `d31_a3_spalla.webp`
> Same bar, candles, sofa and clothes as the first image, intimate close shot. Joanie's head rests on Sara's shoulder, her eyes closed, a small calm smile, while the singer plays a slow song softly out of focus in the background. Sara looks down at her with a tender, thoughtful expression, her arm relaxed along the sofa back. Candlelight warm on both faces. Exactly two people in focus. Not a kiss, only closeness.

### C4 · `d31_a4_saluto.webp`
> Take the clothes and Joanie from the first image. The pavement outside the little bar at night, its window glowing with candlelight behind them, a few cobbles and a lamp post. Joanie hugs Sara goodbye with both arms round her neck, cheek against hers, eyes closed, warm and affectionate. Sara hugs her back with a gentle smile. Exactly two people.

### O1 · `d31_o1_tavola.webp`
> Howard's small flat from the first image, evening, warm lamplight. The dining table is laid with a white lace tablecloth, two tall lit candles, and the good plates and glasses. Howard, in his beige cardigan over a checked shirt with a tie, pulls out a chair for Sara with a shy, proud, slightly anxious expression. Sara, in a fitted plum knit dress with a closed round neckline, three-quarter sleeves, below the knee, small gold earrings, wavy but not curly hair, steps in with a kind, touched smile. Exactly two people.

### O2 · `d31_o2_arrosto.webp`
> Same flat, table, candles and clothes as the first image, medium shot. Howard stands carving a roast at the table with enormous concentration, the knife in one hand, a carving fork in the other, one end of the roast clearly burnt black. Sara, seated, holds out her plate with a warm encouraging smile, careful not to look at the burnt end. Candlelight. Exactly two people.

### O3 · `d31_o3_brindisi.webp`
> Same flat, table, candles and clothes as the first image, medium shot across the table. Howard raises a glass of red wine across the candles towards Sara, his whole face hopeful, a little moist-eyed. Sara, opposite, lifts her own glass with a gentle smile. The flames blur softly between them. Exactly two people.

### O4 · `d31_o4_candele.webp`
> Same flat, table and clothes as the first image, later that night: the candles burnt down halfway, empty plates pushed aside, wine glasses nearly empty. Howard tells a story with expansive hands, cheeks a little flushed, eyes lively. Sara laughs warmly with her chin resting on her palm, relaxed, listening to him. Exactly two people.

### O4d · `d31_o4d_dolce.webp`
> Same kitchen, plum dress and warm lamplight as the first image, an intimate close view from Howard's point of view. Sara stands at the sink with a tea towel held in both hands in front of her, her head tilted a little to one side, her sleeves pushed up, looking up with soft, big, shy brown eyes and a very sweet, gentle, docile smile, cheeks faintly flushed, a loose wavy lock of hair on her cheek. She is endearing, tender and eager to please. Only Sara in frame (Howard is only implied by the point of view). Only one person.

### O4b · `d31_o4b_piatti.webp`
> Same flat, clothes and warm lamplight as the first image, the small kitchen at the end of the evening, medium shot. Sara, in her plum dress with the sleeves pushed up to the elbows, washes the good gold-rimmed plates at the sink; beside her Howard, in his cardigan with the tie loosened, dries each plate with a tea towel and holds it up to the light before putting it away. A calm, companionable silence; both with a small soft smile. Exactly two people.

### O4c · `d31_o4c_camera.webp`
> Howard's bedroom by lamplight, modest and tidy: a crocheted bedspread, a bedside lamp, a wardrobe, a framed photo. Howard, in his cardigan and loosened tie, and Sara, in her plum dress, sit side by side on the edge of the bed with their shoes still on, a respectful space between them, talking quietly, faces turned to each other; Howard looks moved and a little shy, Sara relaxed, warm and smiling, as if it were the most ordinary thing in the world. Nothing intimate: only closeness and talk. Exactly two people.

### O4e · `d31_o4e_tardi.webp`
> Same bedroom, bedspread, lamp and clothes as the first image, medium close shot. Sara, sitting on the edge of the bed, has just noticed the small old bedside clock: one hand rises to cover her mouth, her eyes wide with sudden alarm and embarrassment, a guilty laugh trembling in her face, her other hand holding the edge of the bedspread. Beside her Howard, in his cardigan with the loosened tie, looks at her with gentle, surprised warmth, one hand lifted a little as if to reassure her. The clock face is turned so that the time cannot be read. Exactly two people.

### O5 · `d31_o5_porta.webp`
> The landing from the first image, night, warm ceiling lamp. The door of Howard's flat stands open with a candle-lit warm glow behind it. Howard, in his cardigan with the tie now loosened, stands at his door seeing Sara out, a soft sad-happy smile. Sara in her plum knit dress, her coat over one arm and the brown shoulder bag, turns on the landing to say goodnight, kind and a little tired. The old man and the young woman are exactly the same height. Exactly two people.

## Abiti coerenti (checklist del giorno 32, 10/12/2026)

La sera del 31 riusa CG del 24 con l'abito verde. Invece di una variante per abito (sarebbero 20), immagini in cui il vestito non si vede (idea di Jody, 10/12). Due CG nuove (AB1, AB2) e due ritagli di CG esistenti: `ep3/d31_tardi_josh.webp` (da `ep2/d24_h2_tardi`, solo Josh) e `ep3/d31_jacob_porta.webp` (da `ep2/jacob1_08_uscita`, solo Jacob).

### AB1 · `d31_orecchino.webp`
> Use the first image only for the bedroom, the warm evening lamplight and the watercolor style. Tight close-up of the young woman's face in three-quarter profile, seen in the bedroom mirror: the freckled woman with wavy chestnut-brown hair from the character sheet. Her head is tilted, her hair tucked back behind one ear, and the slender fingers of both hands are fastening a small gold earring. Her eyes are lowered, with a small, private, excited smile. The frame cuts at the base of her neck: no shoulders, no neckline, no clothing visible. The bedroom lamp glows softly out of focus behind her. Only one person.

### AB2 · `d31_howard_spia.webp`
> The landing from the first image, same green door, warm ceiling light, evening. Medium close shot of the half-open green door: Howard stands just inside it, one hand on the edge of the door, peering out. His eyes look down towards someone's shoes just outside the frame, with a polite little smile that lasts a bit too long. Nobody else is visible: the person he is watching is out of frame. Exactly one person.
