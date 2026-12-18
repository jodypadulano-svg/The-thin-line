# Inquadrature del giorno 38 — «Somewhere Else Tonight»

Scheda: [giorno38-scheda-2026-12-15.md](../narrative/giorno38-scheda-2026-12-15.md) e le sei schede-serata in `docs/narrative/giorno38-*.md`. Codice: `game/episodio3/ep3_giorno38.rpy`, `game/percorsi/terzi_appuntamenti.rpy`, `howard_prima_notte.rpy`, `jacob_incontri.rpy`, `palestra_sessioni.rpy`, `inchiesta_caselle.rpy`.
**65 immagini nuove e 5 video** (V-D1, V-D2, V-J1, V-S1, V-H, da fare dopo le CG; **V-H, V-S1, V-J1, V-D1 e V-D2 fatti il 17-18/12**, vedi sotto). Le CG che il codice riusa (`ep1/d2_19`, `ep1/d2_22`, `ep2/d24_*`, `ep3/d31_*`) non si rigenerano. Le genera Jody con Mage o Imagen, **una alla volta**, nell'ordine del numero: Claude dà prompt, riferimenti da allegare e numero. Le approvate vanno in `game/images/cg/ep3/` con il nome indicato.

Frase da mettere prima di ogni prompt, personaggi, abiti: come in [inquadrature-giorno-37.md](inquadrature-giorno-37.md) (stessa tabella dei riferimenti). I volti nuovi (Eleanor, Victor, il libraio, l'anziana, il fotografo ecc.) non hanno riferimento: si generano nella prima immagine in cui compaiono e da lì si riusano.

## Ordine di lavoro (numero progressivo)

**Le CG di Daniel (D1–D10, numeri 55–65) sono in fondo** (Jody, 16/12/2026): l'abito della serata è deciso: **top di pizzo verde bosco, collo alto, maniche corte, foderato, su pantaloni neri a vita alta** (Jody, 17/12/2026, sostituisce il bianco latte; vedi `decisioni.md` e `riferimenti/abiti/daniel_top_pizzo_verde.webp`).

| N. | Fatto | File | Cosa mostra |
|---|---|---|---|
| 1 | ✅ | `d38_a1_colazione.webp` | Colazione: Josh in camicia versa il caffè, la borsa dei dadi per terra con i crisps in equilibrio; Sara in vestaglia guarda i crisps |
| 2 | ✅ | `d38_a2_ascensore.webp` | Sara sola nell'ascensore del giornale, il telefono che si illumina |
| 3 | ✅ | `d38_b2_dawn.webp` | Dawn sulla terza panchina, Sara accanto col taccuino chiuso |
| 4 | ✅ | `d38_b3_cerchio.webp` | Avambraccio di Dawn con il cerchietto nero a biro |
| 5 | ✅ | `d38_b4_fiori.webp` | La donna in tuta che lega i fiori al lampione |
| 6 | ✅ | `d38_b5_serratura.webp` | Sara al telefono, sul taccuino il disegno di una chiave |
| 7 | ✅ | `d38_b1_profilo.webp` | Barbara alla scrivania di Sara con la riga sulle didascalie |
| 8 | ✅ | `d38_c1_quiche.webp` | Jessica e la quiche nella cucina della redazione |
| 9 | ✅ | `d38_e1_sbarra.webp` | Palestra: Simon, la sbarra, l'elastico verde |
| 10 | ✅ | `d38_e2_elastico.webp` | Sara in cima alla trazione, il piede nell'elastico |
| 11 | ✅ | `d38_e3_sostegno.webp` | Sara di schiena sulla sbarra, le mani di Simon a un dito dai fianchi |
| 12 | ✅ | `d38_e4_spalle.webp` | Palestra generica: alzate laterali davanti allo specchio |
| 13 | ✅ | `d38_m1_pacchetto.webp` | Il pacchetto di carta grigia con la ceralacca e la chiave |
| 14 | ✅ | `d38_m2_libro.webp` | Il libro antico aperto sulla carta grigia |
| 15 | ✅ | `d38_m3_lettura.webp` | Sara sul divano col libro e la matita (sera, a casa) |
| 16 | ✅ | `d38_h1_guanto.webp` | Pianerottolo: Howard con un solo guanto da forno |
| 17 | ✅ | `d38_h2_lasagna.webp` | Howard: la cucina, la lasagna enorme |
| 18 | ✅ | `d38_h3_radio.webp` | Howard: la camera, la radio con la luce verde |
| 19 | ✅ | `d38_h4_bagno.webp` | Howard: Sara allo specchio col pigiama avorio |
| 20 | ✅ | `d38_h5_flanella.webp` | Howard in flanella a righe, Sara che ride sulla porta |
| 21 | ✅ | `d38_h6_addormentata.webp` | Dall'alto: Sara addormentata, Howard seduto, il cuscino in mezzo |
| 22 | ✅ | `d38_a1_libreria.webp` | Darius: il retro della libreria, il microfono |
| 23 | ✅ | `d38_a2_facce.webp` | Darius: il gioco delle facce in fondo alla sala |
| 24 | ✅ | `d38_a3_microfono.webp` | Darius: Sara al microfono |
| 25 | ✅ | `d38_a4_darius_legge.webp` | Darius: Darius al microfono |
| 26 | ✅ | `d38_a5_anziana.webp` | Darius: l'anziana col bastone |
| 27 | ✅ | `d38_a6_portone.webp` | Darius: il portone, la pioggia, le patatine |
| 28 | ✅ | `d38_a7_racconto.webp` | Darius: a casa, Sara racconta a Josh |
| 29 | ✅ | `d38_j1_porta.webp` | Joanie: la porta, l'asporto, una calza sola |
| 30 | ✅ | `d38_j2_smalto.webp` | Joanie: lo smalto sul tappeto, il film acceso |
| 31 | ✅ | `d38_j3_scala.webp` | Joanie: lo schermo, la donna sulla scala |
| 32 | ✅ | `d38_j3b_occhiolino.webp` | Joanie: l'occhiolino dal tappeto |
| 33 | ✅ | `d38_j3c_racconta.webp` | Joanie: Sara che racconta, i piedi in grembo |
| 34 | ✅ | `d38_j4_ascolta.webp` | Joanie: rossa fino alle orecchie, lo smalto sul polso |
| 35 | ✅ | `d38_j5_foto_josh.webp` | Joanie: la foto di Josh e Mark al D&D |
| 36 | ✅ | `d38_j6_letto.webp` | Joanie: il letto, la lampada col foulard |
| 37 | ✅ | `d38_j7_addormentata.webp` | Joanie: addormentata, vista da Sara |
| 38 | ✅ | `d38_s1_porta.webp` | Simon: la porta, il grembiule, il cucchiaio |
| 39 | ✅ | `d38_s2_cucina.webp` | Simon: la cucina, la sbarra con gli strofinacci |
| 40 | ✅ | `d38_s3_assaggio.webp` | Simon: l'assaggio a occhi chiusi |
| 41 | ✅ | `d38_s4_fotografia.webp` | Simon: la fotografia del ragazzino magro sul frigo |
| 42 | ✅ | `d38_s5_braccio.webp` | Simon: il braccio di ferro |
| 43 | ✅ | `d38_s6_caduta.webp` | Simon: la caduta sul tappeto |
| 44 | ✅ | `d38_s7_divano.webp` | Simon: seduti contro il divano, spalla a spalla |
| 45 | ✅ | `d38_s8_corsa.webp` | Simon: la corsa nella notte |
| 46 | ✅ | `d38_s9_casa.webp` | Simon: a casa, le guance rosse, Josh sulla porta |
| 47 | ✅ | `d38_k1_scala.webp` | Jacob: il locale chiuso, la scala dietro il bancone |
| 48 | ✅ | `d38_k2_stanza.webp` | Jacob: la stanza spoglia, la finestra sui binari |
| 49 | ✅ | `d38_k3_scatola.webp` | Jacob: Sara col cappello di paglia schiacciato |
| 50 | ✅ | `d38_k4_quaderno.webp` | Jacob: il quaderno, l'elastico |
| 51 | ✅ | `d38_k5_ballo.webp` | Jacob: il ballo, le ombre sul soffitto |
| 52 | ✅ | `d38_k6_taxi.webp` | Jacob: dal taxi, Josh sul marciapiede |
| 53 | ✅ | `d38_k7_finestra.webp` | Jacob: la finestra accesa, l'ombra di Josh |
| 54 | ✅ | `d38_k8_rientro.webp` | Jacob: a casa, la mano sulla borsa |
| 55 | ✅ | `d38_d1_tavola.webp` | Daniel: la tavola di Eleanor e Victor, l'arrivo |
| 56 | ✅ | `d38_d2_let_her_finish.webp` | Daniel: tutti fermi, Sara al centro |
| 57 | ✅ | `d38_d3_gioco.webp` | Daniel: lo sguardo fra Daniel e Sara, Eleanor in mezzo |
| 58 | ✅ | `d38_d4_messaggio.webp` | Daniel: il telefono sotto la tovaglia |
| 59 | ✅ | `d38_d5_fotografia.webp` | Daniel: la foto sullo schermo del suo telefono |
| 60 | ✅ | `d38_d5b_migliore.webp` | Daniel: i due in auto, guancia a guancia |
| 61 | ✅ | `d38_d6_villa.webp` | Daniel: la villa quasi al buio, una lampada |
| 62 | ✅ | `d38_d7_divano.webp` | Daniel: il bacio sul divano |
| 63 | ✅ | `d38_d8_cappotto.webp` | Daniel: il cappotto all'ingresso |
| 64 | ✅ | `d38_d9_dopo.webp` | Daniel: Sara con la fronte sulla spalla di lui |
| 65 | ✅ | `d38_d10_specchio.webp` | Daniel: lo specchio del bagno, la cerniera aperta |

I prompt di ogni numero si scrivono al momento di generarlo (partendo dalla descrizione del codice) e si registrano qui sotto, con i controlli.

## Prompt

## Controllo

Tutte archiviate il 16/12/2026 su indicazione di Jody, con le differenze dal brief annotate da Claude (non ancora confermate una per una da Jody).

- **1 `a1_colazione`**: capelli di Josh più ricci del character sheet; Sara guarda Josh invece dei crisps.
- **2 `a2_ascensore`**: camicetta molto aperta, seno molto grande; dietro il cancello aperto si vede la redazione (non richiesta).
- **3 `b2_dawn`**: Dawn piange (lacrima), il testo la vuole solo stanca; cappotto di Sara aperto; il taccuino è un libro rilegato in pelle; chiosco di gelati sullo sfondo.
- **4 `b3_cerchio`**: braccio gonfio, gomito fuso con l'avambraccio; cerchio sul gomito e non sull'interno dell'avambraccio; sembra un adesivo lucido più che biro. Accettata con difetti.
- **5 `b4_fiori`**: cappotto di Sara aperto; Sara piccola e lontana, non la figura più nitida (scelta compositiva).
- **6 `b5_serratura`**: camicetta molto aperta, seno molto grande.
- **7 `b1_profilo`**: Barbara in leopardato (canone) invece del «dark suit» del codice, da allineare nella descrizione; una sola diagonale sul foglio.
- **8 `c1_quiche`**: Jessica sorride ma non a labbra strette; Sara ha già una fetta nel piatto.
- **9 `e1_sbarra`**: luce di tramonto dalle vetrate invece di luce artificiale serale. Simon è alto (184 cm da vademecum): il prompt lo diceva «short» per errore, l'immagine è giusta.
- **10 `e2_elastico`**: nessuna nota; la scarpa sugli armadietti c'è.
- **11 `e3_sostegno`** accettata con differenze (Jody, 16/12/2026): la mano di Simon è all'altezza dei glutei e sembra sfiorarli, l'altra è alzata a mezz'aria; Simon guarda Sara in viso. Invece di rigenerare, il testo è stato adattato: la CG ora compare nel momento in cui le mani sono «an inch away» (`palestra_sessioni.rpy`) e la descrizione dice «hovering an inch below her hips».
- **12 `e4_spalle`**: Sara di schiena davanti allo specchio, lato B molto in evidenza; manubri in primo piano molto grandi.
- **13 `m1_pacchetto`**: sigillo rotondo ordinato con la chiave in rilievo (non una goccia irregolare); piccola firma/filigrana in basso a sinistra; stile più realistico.
- **14 `m2_libro`**: pagine fitte di corsivo (il brief voleva scritto solo il biglietto); nastro rosso vivo, non sbiadito; scollatura profonda; firma/filigrana in basso a sinistra.
- **15 `m3_lettura`**: la matita tocca già il biglietto; Sara pensierosa ma non triste; cucina a vista sullo sfondo.
- **16 `h1_guanto`**: Sara in maglione beige e jeans invece di camicetta crema e pantaloni; Howard con camicia a quadri e pantofole.
- **17 `h2_lasagna`**: nessuna differenza.
- **18 `h3_radio`**: Howard guarda Sara invece della radio; radio da mensola, non «grande come un forno»; distanza fra i due un po' meno di un cuscino.
- **19 `h4_bagno`**: seta lucida e aderente sul petto (opaca, ma da ricontrollare come chiede la scheda); sulla porta l'abito nero del 37, non richiesto; sorriso più felice che stanco; firma/filigrana in basso a destra.
- **20 `h5_flanella`**: seta di Sara molto lucida e aderente.
- **21 `h6_addormentata`**: Howard sotto la coperta, quasi sdraiato, e guarda in camera; letto matrimoniale invece di singolo; Sara sorride nel sonno.
- **22 `a1_libreria`**: la libraia guarda la sala e non la porta; sala grande con pubblico in file.
- **23 `a2_facce`**: taglio molto stretto; nessun'altra differenza.
- **24 `a3_microfono`**: Sara accanto al microfono più che dietro.
- **25 `a4_darius_legge`**: Sara nella parte bassa a destra, non nell'ultima fila.
- **26 `a5_anziana`**: nessuna differenza.
- **27 `a6_portone`**: cappotto steso come un telo sopra le teste.
- **28 `a7_racconto`**: Sara declama con una mano al mento più che tenere un microfono.
- **29 `j1_porta`**: nessuna differenza.
- **30 `j2_smalto`**: Sara seduta sul divano e non sul tappeto come dice il codice.
- **31 `j3_scala`**: nessuna differenza.
- **32 `j3b_occhiolino`**: nessuna differenza.
- **33 `j3c_racconta`**: Sara guarda Joanie di tre quarti.
- **34 `j4_ascolta`**: la goccia più grande scende verso il petto, non solo sul polso.
- **35 `j5_foto_josh`**: unghie delle mani di Sara dipinte di rosso (lo smalto era per i piedi).
- **36 `j6_letto`**: Sara guarda Joanie invece del soffitto; le due sono quasi a contatto, non «una spanna»; il lato intatto del letto non si vede; capelli di Sara più rossi.
- **37 `j7_addormentata`**: luce del lampione azzurra diffusa, non una striscia su metà viso; la lentiggine all'angolo della bocca non è netta; sfondo più ricco del previsto.
- **38 `s1_porta`** (rigenerata dopo che la prima versione sembrava casa di Sara per colpa della referenza `pianerottolo`): maglietta di Simon troppo corta, lascia scoperti addominali e bacino; Sara sorride furba, non trattiene una risata; seno molto più grande del brief; cappotto beige.
- **39 `s2_cucina`** (rigenerata dopo che `casa_cucina`, cucina di Sara, era stata copiata): seno molto più grande del brief; capelli più rossi.
- **40 `s3_assaggio`**: nessuna differenza di rilievo; capelli più rossi.
- **41 `s4_fotografia`**: il ragazzino è magro ma grazioso, meno goffo del testo; sopracciglia meno spesse di quelle di Simon.
- **42 `s5_braccio`**: Sara ha gli occhi chiusi e i denti stretti, non la lingua tra i denti.
- **43 `s6_caduta`**: nessuna differenza di rilievo.
- **44 `s7_divano`**: i due sono scalzi (non nel brief).
- **45 `s8_corsa`**: cappotto beige chiaro, non il marrone della 38; maglione molto aderente.
- **46 `s9_casa`**: Josh è piccolo e lontano nello stipite, non in primo piano; inquadratura più larga.
- **47 `k1_scala`**: Jacob sorride sornione, non timido e speranzoso; Sara è in mezzo alla sala, non ai piedi della scala.
- **48 `k2_stanza`**: nessuna differenza di rilievo (la prima versione era la scheda di Sara, scartata).
- **49 `k3_scatola`**: Jacob con le braccia conserte e il sorriso sornione, non commosso; il quaderno blu si vede già nella scatola.
- **50 `k4_quaderno`**: quaderno blu-grigio scuro; elastico marrone sottile.
- **51 `k5_ballo`**: Jacob conduce, Sara viene tenuta; tacchi non previsti; le due ombre si sfiorano ma non sono una sola.
- **52 `k6_taxi`**: il riflesso di Sara occupa un quarto dell'immagine; piccolo segno sul vetro in basso a sinistra che somiglia a una firma, da controllare.
- **53 `k7_finestra`**: Josh è una sagoma nella finestra aperta, non un'ombra sulla tenda; palazzo più elegante del previsto.
- **54 `k8_rientro`**: nessuna differenza di rilievo; seno molto grande sotto il cappotto.
- **55 `d1_tavola`** (Daniel, top verde di pizzo): Sara piccola sul bordo destro, non la figura più nitida; seno molto grande, tessuto teso; Daniel con capelli grigi, più maturo.
- **56 `d2_let_her_finish`**: Sara serena, non decisa; nessuna differenza altrimenti.
- **57 `d3_gioco`**: Sara ha le braccia incrociate sul tavolo.
- **58 `d4_messaggio`**: la manica di pizzo arriva al polso (il top ha le maniche corte); il dito tocca già lo schermo.
- **59 `d5_fotografia`**: Daniel ha un braccio attorno alle spalle di Sara nella foto; il pizzo è molto aderente e un po' trasparente.
- **60 `d5b_migliore`**: cinture allacciate; luce rossa meno intensa del brief.
- **61 `d6_villa`**: Sara molto piccola nel salone; più luci accese del previsto.
- **62 `d7_divano`**: Sara è seduta di lato sulle gambe di Daniel, non accanto a lui.
- **63 `d8_cappotto`**: inquadratura di tre quarti, non di profilo; seno molto grande.
- **64 `d9_dopo`**: Daniel bacia i capelli di Sara; camino acceso sullo sfondo; mano di Sara sulla coscia di lui.
- **65 `d10_specchio`**: il pizzo è trasparente sul retro e sulle maniche, con una zona chiara a «V» sul petto nel riflesso: la fodera opaca non è rispettata (da rigenerare se si vuole); capelli di spalle più castani che nel riflesso.

## Video
- **V-H `d38_v_howard_notte.webm`** (Howard guarda Sara dormire) ✅ 17/12/2026: 43 s, 1280×720, 24 fps, senza audio, montato con `ffmpeg` da 4 spezzoni generati da Jody (clip 1; clip 2+3; clip 4+5; clip 6), ognuno partito dall'ultimo fotogramma del precedente. Il file è in `game/images/video/ep3/`, chiamato da `howard_prima_notte.rpy:256`. **Differenze dalla scheda:** la luce passa dall'ambra al blu freddo; la mano di Howard si allunga verso Sara e si ferma a pochi centimetri, senza toccarla (deroga approvata da Jody, vedi `decisioni.md`); il telefono si vede solo come bagliore azzurro sul bordo destro e Howard lo gira allungando l'altro braccio, quindi il nome «[nome_compagno]» va mostrato dal gioco come testo; il finale è un fade a nero di circa 1 s. 
- **V-S1 `d38_v_simon_bacio.webm`** (bacio di Simon) ✅ 17/12/2026: 43 s, 1280×720, 24 fps, senza audio, ~9 MB, montato da 3 spezzoni (clip 1+2; 3+4; 5+6), ognuno partito dall'ultimo fotogramma del precedente. Sara sdraiata sul tappeto ride, poi si fa seria; Simon si appoggia sul gomito, mano dietro la testa, naso contro naso, poi il bacio; Sara gli afferra la maglietta con i pugni e ride sulla sua bocca prima che il bacio si approfondisca. Tutti vestiti, niente sotto la vita. Chiamato da `terzi_appuntamenti.rpy:1137`.

- **V-J1 `d38_v_jacob_bacio.webm`** (bacio di Jacob) ✅ 17/12/2026: 43 s, 1280×720, 24 fps, senza audio, ~7 MB, montato da 3 spezzoni (clip 1+2; 3+4; 5+6) a partire dalla CG 51 `k5_ballo`. Il ballo rallenta e si ferma, Sara gli mette la mano sulla nuca, lui si china, bacio, le due ombre si fondono; a metà dell'ultimo spezzone passa un treno che illumina la stanza. Tutti vestiti. Chiamato da `jacob_incontri.rpy:475`. **Differenze dalla scheda:** il treno è moderno (bianco e rosso), non d'epoca; dopo il treno Sara tiene gli occhi aperti ma lo sguardo è più sereno che sorpreso, quindi lo spaesamento («she's twenty-seven») lo porta il testo; sul muro, nell'ultima parte, c'è un'area chiara a forma di figura dentro l'ombra dei due (artefatto di generazione, poco visibile).

- **V-D1 `d38_v_daniel_primo_bacio.webm`** (primo bacio di Daniel) ✅ 17/12/2026: 43 s, 1280×720, 24 fps, senza audio, montato da 3 spezzoni (clip 1+2; 3+4; 5+6) a partire da un fotogramma di partenza generato apposta (Daniel appoggiato al divano, Sara al centro del salone, top di pizzo verde). Sara attraversa il salone, Daniel resta fermo con le mani in tasca; lei gliele sfila e gliele tiene, naso contro naso, poi lo bacia per prima; lui risponde, le mani sulla schiena sopra il tessuto. Tutti vestiti. Chiamato da `terzi_appuntamenti.rpy:245`. **Differenze dalla scheda:** i tre spezzoni sono a 960×544 e portati a 1280×720, quindi meno nitidi degli altri video; la camera avanza lentamente invece di restare ferma; Daniel si stacca dal divano prima del bacio.

- **V-D2 `d38_v_daniel_tocco_1.webm` … `_4.webm`** (tappa 6b, il tocco) ✅ 18/12/2026: rifatto da capo, quattro spezzoni da 14,4 s (57,5 s in tutto), 1280×720, 24 fps, senza audio, circa 5,5 MB in totale, partiti ognuno dall'ultimo fotogramma del precedente. Con musica (`daniel_seduzione`, messa dal gioco), Sara davanti e Daniel dietro che dondolano; lui sale con le mani dalla vita alle costole e poi sul seno sopra il top di pizzo; Sara all'inizio ha le mani sul ventre, poi le lascia cadere lungo i fianchi e si abbandona: è una resa, non un accompagnamento. Tutti vestiti, il top resta opaco. Chiamati da `appuntamento3_daniel_tocco` in `terzi_appuntamenti.rpy`, con un bivio dopo ciascuno spezzone. **Differenze dalla scheda:** non c'è il polso né la mano di lei sopra la sua (superati, vedi `decisioni.md`); i file sono a 960×544 portati a 1280×720, meno nitidi degli altri; nelle ultime clip le braccia di Sara risultano molto lunghe e sottili e le mani molli (da guardare); le mani di Daniel nella 3+4 e nella 5+6 salgono poco.

**Quinto spezzone `d38_v_daniel_tocco_5.webm`** (18/12): 24,6 s, 1280×720, senza audio, il palpaggio (versione senza lo schiaffo scelta da Jody, tagliato l'inizio ripetuto di 3 s) e poi il bacio che chiude, con Sara che si gira tra le braccia di lui; mano di Daniel sulla mascella, bacio profondo. Chiamato dopo il quarto bivio, senza bivio proprio. **Da guardare:** i capelli di Sara nel bacio sono più rossi che nel resto.

Tutti i cinque video del giorno 38 sono fatti.
