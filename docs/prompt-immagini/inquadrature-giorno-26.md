# Inquadrature del giorno 26 — «Old Pictures»

Decisioni: [registro](../decisioni.md), «Giorno 26» (28/11 e 02/12); [scheda](../narrative/giorno26-scheda-2026-12-02.md). Codice: `game/episodio2/ep2_giorno26.rpy` e, per l'inchiesta, `game/percorsi/inchiesta_caselle.rpy`.
**25 CG nuove, tutte fatte (02/12).** G1 al secondo tentativo (il primo era pittura digitale scura): di notte chiedere «light, airy watercolor… NOT a dark digital painting». F2 al secondo tentativo: il primo era fotorealistico (scartato); nel prompt serve «a watercolor painting of an old snapshot, NOT a photograph». Da ritoccare eventualmente: in E3, E4 ed F1 Mage ha dato a Joanie qualche lentiggine (la scheda dice nessuna). Il ragù breve riusa `d18_13_ragu.webp`; tazze e lampadina riusano le CG del 18. Ogni giocata ne vede solo una parte: busta e Dawn solo con l'inchiesta, Howard secondo il gradino, uno solo dei tre racconti da Joanie (E2-E4).

Cartella base: `C:\Users\Jody\the-thin-line\`. Regole come nella [scheda del giorno 24](inquadrature-giorno-24.md#come-si-lavora-vale-per-qualunque-assistente): una immagine alla volta, riferimenti allegati in ordine, percentuale a ogni immagine, niente «adult» né «mature», 16:9 almeno 1344×768, `.webp` in `game/images/cg/ep2/`.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi (`riferimenti/attori/`)

| Chi | Riferimento | Frase fissa |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (sempre per primo) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Barbara | `barbara_acquerello_candidato.webp` | Barbara, 63, exactly as in the reference, large and flamboyant |
| Howard | `howard_acquerello_candidato.webp` | Howard, 64, exactly as in the reference, short, cardigan |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |
| Jacob | `jacob_acquerello_riferimento.webp` | Jacob, a few years younger, exactly as in the reference (solo F2, volto tagliato a metà) |
| Dawn | `dawn_acquerello_riferimento.webp` + `dawn_figura_intera.webp` | Dawn, exactly as in the reference, hooded rain jacket, sunglasses, pale pink nails |
| Fotografo | `game/images/cg/ep2/d25_b6_foto.webp` | lo stesso fotografo stanco del 25 |
| Proprietario del caffè | nessuno | descritto nel prompt |

## Luoghi (`riferimenti/luoghi/`)

- Casa: `casa_cucina.webp` (A1), `casa_soggiorno_sera.webp` (D1), `casa_camera_mattina.webp` di notte (G1). Redazione: `redazione.webp`; ufficio di Barbara: `ufficio_barbara.webp` (B4).
- Pianerottolo: `pianerottolo.webp` (C1). Casa di Howard: `casa_howard.webp` (C2-C4). Casa di Joanie: `casa_joanie.webp` (E1-F3). Fiume: `fiume.webp` e `d22_b1_panchina.webp` (H2-H3). Lampione: `d24_c1_lampione.webp` (H5).

## Abiti

- **Sara, mattina:** vestaglia. **Al lavoro e da Howard:** camicetta lilla-azzurro chiaro come uscita in B1 (riferimento: `d26_b1_redazione.webp`), gonna midi blu notte, collant, stivaletti marroni. **Da Joanie:** jeans, maglione morbido color crema, capelli sciolti. **A letto:** maglietta larga.
- **Josh:** camicia e cravatta mal annodata (A1); felpa la sera (D1). **Howard:** cardigan, pantofole. **Barbara:** caftano vistoso e gioielli. **Joanie:** a piedi nudi, top morbido e pantaloni della tuta. **Dawn:** come il 22.
- **Sara nella foto vecchia (F2):** look rock: capelli più corti e lisci, trucco scuro marcato sugli occhi, giacca di pelle nera (Jody, 02/12).

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d26_a1_colazione.webp` | Josh al bancone della cucina la mattina si annoda male la cravatta; una tazza di caffè accanto alla mano di Sara, in vestaglia | `casa_cucina.webp`, Josh, Sara |
| ✅ | `d26_b1_redazione.webp` | Sara arriva alla scrivania venerdì mattina, ancora col cappotto; le bozze del weekend impilate accanto al telefono | `redazione.webp`, Sara |
| ✅ | `d26_b2_busta.webp` | **Inchiesta.** Una busta bianca senza francobollo né nome posata dritta sulla tastiera; la mano di Sara ferma sopra | B1 |
| ✅ | `d26_b3_minaccia.webp` | Primo piano del foglio piegato in tre con una sola riga dattiloscritta al centro (illeggibile), tra le dita di Sara | B2 |
| ✅ | `d26_b4_barbara.webp` | **La mostra a Barbara.** Barbara dietro la grande scrivania tiene il foglio a braccio teso, senza la solita teatralità, guarda Sara preoccupata | `ufficio_barbara.webp`, Barbara, Sara |
| ✅ | `d26_b5_cassetto.webp` | **Cassetto.** Sara fa scivolare la busta nel cassetto e lo chiude piano, guardandosi intorno | B1, Sara |
| ✅ | `d26_b6_lavoro.webp` | **Senza inchiesta.** Sara legge le pagine degli eventi del weekend con un righello sotto ogni riga, la matita tra i denti | `redazione.webp`, Sara |
| ✅ | `d26_c1_torta.webp` | Howard sulla porta del pianerottolo in cardigan con una torta al limone fatta in casa su un piatto, a due mani; Sara sale le scale | `pianerottolo.webp`, Howard, Sara |
| ✅ | `d26_c2_tende.webp` | **Gradino 5.** Sara su una sedia nel soggiorno di Howard appende tende chiare nuove; una pianta sul davanzale; Howard sotto le porge la stoffa | `casa_howard.webp`, Howard, Sara |
| ✅ | `d26_c3_grembiule.webp` | Howard porge a Sara un grembiule piegato con fiorellini blu ricamati sull'orlo, timido e contento; dietro, le tende nuove | C2, Howard, Sara |
| ✅ | `d26_c4_massaggio.webp` | **Solo se accetta.** Sara nella poltrona di Howard, occhi chiusi e un piccolo sorriso; Howard dietro le massaggia le spalle; le tende nuove nella luce della sera | C2, Howard, Sara |
| ✅ | `d26_d1_esce.webp` | Josh sul divano col menù della pizza e il telecomando saluta Sara che si infila il cappotto alla porta | `casa_soggiorno_sera.webp`, Josh, Sara |
| ✅ | `d26_e1_joanie.webp` | Casa di Joanie la sera: Joanie a piedi nudi sul tappeto con due calici di vino batte la mano sul cuscino accanto; Sara si toglie il cappotto | `casa_joanie.webp`, Joanie, Sara |
| ✅ | `d26_e2_racconto.webp` | **Daniel.** Joanie sul tappeto protesa verso Sara, occhi enormi, il calice dimenticato; Sara ride e si copre il viso | E1, Joanie, Sara |
| ✅ | `d26_e3_simon.webp` | **Simon.** Joanie con le ginocchia al petto ascolta Sara con un sorrisetto storto, il calice alle labbra | E1, Joanie, Sara |
| ✅ | `d26_e4_jacob.webp` | **Jacob.** Joanie abbraccia un cuscino, deliziata, mentre Sara racconta del bar vuoto e del jukebox | E1, Joanie, Sara |
| ✅ | `d26_f1_album.webp` | Joanie tira fuori da sotto il divano un vecchio album di fotografie e lo lascia cadere aperto sul tappeto, sorridendo | E1, Joanie, Sara |
| ✅ | `d26_f2_foto_rock.webp` | Una vecchia fotografia nell'album: Sara più giovane, capelli più corti e lisci, trucco scuro, giacca di pelle nera, ride con una birra a un concerto affollato; il braccio di Jacob sulle sue spalle, il suo volto tagliato a metà dal bordo | Sara (due riferimenti), Jacob |
| ✅ | `d26_f3_reazione.webp` | Sara sul tappeto di Joanie con l'album aperto sulle ginocchia guarda la foto con un'espressione complicata; Joanie la osserva da sopra il calice | E1, Joanie, Sara |
| ✅ | `d26_g1_hugo.webp` | Sara a letto al buio, il volto illuminato dal telefono con un breve messaggio da un numero non salvato | `casa_camera_mattina.webp` (di notte), Sara |
| ✅ | `d26_h1_biglietto.webp` | **Dawn, ramo fiducia.** Sara infila una piccola busta sigillata nella buca delle lettere della porta laterale del giornale | `redazione.webp` (solo per l'esterno), Sara |
| ✅ | `d26_h2_dawn_panchina.webp` | **Dawn.** Il sentiero lungo il fiume a mezzogiorno: Dawn col cappuccio e gli occhiali da sole all'estremità della terza panchina, Sara all'altra col cappotto abbottonato | `fiume.webp`, `d22_b1_panchina.webp`, Dawn, Sara |
| ✅ | `d26_h3_dawn_paura.webp` | Dawn con gli occhiali sollevati, spaventata, stringe il bicchiere di carta a due mani; Sara girata verso di lei sulla panchina | H2, Dawn, Sara |
| ✅ | `d26_h4_fotografo.webp` | **Fotografo (parziale).** Il fotografo stanco al visore luminoso si gratta il mento cercando di ricordare; Sara gli mostra il vecchio ritaglio | `d25_b6_foto.webp`, Sara |
| ✅ | `d26_h5_bar.webp` | **Caffè (infruttuosa).** Un piccolo caffè trasandato di fronte al lampione coi fiori secchi; il proprietario dietro il bancone volta le spalle a Sara che mostra il tesserino | `d24_c1_lampione.webp`, Sara |
