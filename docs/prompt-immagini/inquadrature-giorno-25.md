# Inquadrature del giorno 25 — «Pair Work»

Decisioni: [registro](../decisioni.md), «Giorno 25» (28/11 e 01/12); [scheda](../narrative/giorno25-scheda-2026-12-01.md). Codice: `game/episodio2/ep2_giorno25.rpy` e, per l'inchiesta, `game/percorsi/inchiesta_caselle.rpy`.
**33 CG (31 + 2 varianti con la scollatura) + 3 video: 33 CG fatte (01/12), 3 video fatti (02/12).** Ogni giocata ne vede solo una parte: l'inchiesta ha sei alternative (B1-B6, ognuna in una pista diversa), la palestra è facoltativa, progressi e coppia dipendono dalle sessioni e dall'Interest di Simon, la scena alle veneziane solo se Sara resta. I video li fa Jody.

Cartella base: `C:\Users\Jody\the-thin-line\`. Riferimenti in `riferimenti\attori\` e `riferimenti\luoghi\`. Regole di lavoro come nella [scheda del giorno 24](inquadrature-giorno-24.md#come-si-lavora-vale-per-qualunque-assistente): una immagine alla volta, riferimenti allegati in ordine, percentuale a ogni immagine, niente «adult» né «mature face», 16:9 almeno 1344×768, `.webp` in `game/images/cg/ep2/`.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Personaggi

| Chi | Riferimento (`riferimenti/attori/`) | Frase fissa |
|---|---|---|
| Sara | **`Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`** (dal 01/12, sempre per primo; sostituisce il foglio del 29/11) + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | **`Josh_ufficiale/Josh_character_sheet_ufficiale.webp`** (dal 01/12, sostituisce `josh_acquerello_candidato.webp`) | Josh, 25, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles |
| Hugo | `hugo_acquerello_candidato_v2.webp` (volto da confrontare con `game/images/cg/ep2/d14_02_tavola.webp`) | Hugo, 56, exactly as in the reference, stern, authoritative bearing |
| Simon | `simon_acquerello_candidato.webp` | Simon, 30, exactly as in the reference, athletic |
| Daniel | `daniel_acquerello_candidato.webp` | Daniel, 43, exactly as in the reference, assured, elegant |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |
| Roberta | `roberta_acquerello_riferimento.webp` | Roberta, 27, exactly as in the reference |
| Len e Duchess | `game/images/cg/ep2/inchiesta_mendicante_01.webp` (solo per la ciotola e il muretto) | — |
| Mr Ellis, fotografo, donna col cappotto | nessuno | descritti nel prompt; la donna di Daniel di spalle o di tre quarti, volto non definito |

## Luoghi (`riferimenti/luoghi/`)

- Casa: `casa_cucina.webp` (A1, J1), `casa_camera_mattina.webp` di notte con la lampada (K1). Redazione: `redazione.webp`. Caffè di fronte: `caffe_di_fronte.webp` (C1).
- **Banca, ufficio del direttore (nuovo):** legno scuro, finestra alta, certificati incorniciati, poltrona di pelle, scrittoio col sottomano; dopo l'orario, luce calda della lampada da tavolo. Nessun riferimento: la prima CG (E1) diventa il riferimento delle altre. Scalinata esterna della banca (F1) descritta nel prompt.
- Palestra: `palestra_sala.webp`, `palestra_tappetini.webp`; ufficio dietro la reception con le veneziane descritto nel prompt (I1, I2).
- Archivio e lampione: le CG del giorno 23 (`d23_b2_archivio.webp`) e del 24 (`d24_c1_lampione.webp`) come riferimento.

## Abiti

- **Sara, mattina a casa:** vestaglia sopra il pigiama. **Al lavoro e da Hugo:** camicetta bianca, cardigan color avena, jeans scuri, stivaletti marroni; se il 22 ha scelto la scollatura, primo bottone aperto. **In palestra:** top da allenamento e leggings come nelle CG del 23. **A cena e a letto:** maglione morbido, leggings.
- **Hugo:** camicia, cravatta, maniche della camicia, niente giacca. **Simon:** maglietta da istruttore. **Joanie:** come in palestra (I2). **Daniel:** abito scuro; la donna in cappotto color cammello.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine |
|---|---|---|---|
| ✅ | `d25_a1_colazione.webp` | Josh al bancone della cucina la mattina porge una tazza di caffè a Sara, ancora in vestaglia, il manico girato verso di lei | `casa_cucina.webp`, Josh, Sara |
| ✅ | `d25_a2_redazione.webp` | Sara alla scrivania giovedì mattina, camicetta abbottonata, maniche tirate su, la matita dietro l'orecchio, le bozze già sparse | `redazione.webp`, Sara |
| ✅ | `d25_a2_redazione_scollatura.webp` | **Variante (scollatura scelta il 22).** Come A2, camicetta aperta di qualche bottone | A2 |
| ✅ | `d25_a3_lavoro.webp` | **Lavoro ordinario.** Primo piano della matita di Sara che corregge lo stesso nome di via sbagliato in tre punti della bozza | `redazione.webp` |
| ✅ | `d25_b1_vecchio_caso.webp` | **Vecchio caso (avanza).** Sara al tavolo dell'archivio sotto la lampada, annate rilegate aperte, la matita che scorre l'indice per strada | `d23_b2_archivio.webp`, Sara |
| ✅ | `d25_b2_ritaglio.webp` | Primo piano di un ritaglio ingiallito in un carattere antico, un paragrafo cerchiato a matita, nessun nome leggibile | B1 |
| ✅ | `d25_b3_ipotesi.webp` | Sara appoggiata allo schienale, il ritaglio e il taccuino affiancati, la luce della lampada sul volto mentre pensa | B1, Sara |
| ✅ | `d25_b4_roberta.webp` | **Roberta (parziale).** Roberta alla scrivania con la tazza, cerca di ricordare; Sara seduta sull'angolo della scrivania col taccuino | `redazione.webp`, Roberta, Sara |
| ✅ | `d25_b5_lampione_vuoto.webp` | **Lampione vuoto (infruttuosa).** Lo stesso lampione coi fiori secchi, il muretto vuoto, una ciotola sbeccata con un po' d'acqua ai piedi del muretto | `d24_c1_lampione.webp`, `inchiesta_mendicante_01.webp` |
| ✅ | `d25_b6_foto.webp` | **Foto d'archivio (infruttuosa).** Banco dei fotografi ingombro di provini e un visore luminoso; un fotografo stanco scuote la testa davanti a un cassetto di negativi | `redazione.webp`, Sara |
| ✅ | `d25_c1_daniel_donna.webp` | Dalla vetrina del caffè: dall'altra parte della strada Daniel tiene aperta la portiera posteriore di un'auto scura a una donna elegante in cappotto color cammello, la mano leggera sulla sua schiena; in primo piano il panino di Sara e il suo riflesso nel vetro | `caffe_di_fronte.webp`, `auto_notte.webp` (solo per l'auto), Daniel, Sara |
| ✅ | `d25_d1_telefonata.webp` | Sara alla scrivania col telefono fisso della redazione all'orecchio, sorpresa, la matita ferma sulle bozze | `redazione.webp`, Sara |
| ✅ | `d25_e1_ufficio.webp` | Campo largo: ufficio del direttore di banca dopo l'orario; Hugo in piedi dietro la scrivania in camicia e cravatta con alcuni fogli dattiloscritti, Sara appena entrata con la borsa | Hugo, Sara |
| ✅ | `d25_e2_sara_legge.webp` | Primo piano di Sara sulla poltroncina dei visitatori, il discorso sulle ginocchia, sceglie le parole; Hugo sfocato dietro la scrivania | E1, Sara |
| ✅ | `d25_e3_ordine.webp` | Hugo scosta la propria poltrona di pelle e la indica; fogli e stilografica sul sottomano; Sara lo guarda dal basso | E1, Hugo, Sara |
| ✅ | `d25_e4_sara_scrive.webp` | **Solo se obbedisce.** Sara seduta dritta sulla poltrona di Hugo, la sua stilografica in mano; Hugo in piedi dietro di lei guarda la pagina | E1, E3, Hugo, Sara |
| ✅ | `d25_e4_sara_scrive_scollatura.webp` | **Variante (scollatura scelta il 22).** Come E4, camicetta aperta | E4 |
| ✅ | `d25_e5_verdetto.webp` | Hugo legge ad alta voce il nuovo inizio accanto alla finestra, il foglio a braccio teso; Sara gli guarda il volto in attesa del verdetto | E1, Hugo, Sara |
| ✅ | `d25_f1_scalini.webp` | Sara sui gradini della banca la sera, la borsa della palestra in spalla, guarda la strada verso la fermata | Sara |
| ✅ | `d25_g1_signore.webp` | Simon accovacciato accanto a un tapis roulant mostra con pazienza il pulsante rosso a un signore anziano in scarpe nuovissime aggrappato ai corrimano; Sara sui tappetini sullo sfondo | `palestra_sala.webp`, Simon, Sara |
| ✅ | `d25_g2_serie.webp` | **Senza progressi.** Sara fa le serie al cavo, concentrata; Simon la guarda dall'altra parte della sala | `palestra_sala.webp`, Simon, Sara |
| ✅ | `d25_g3_sbarra.webp` | **Progressi.** Sara appesa alla sbarra delle trazioni, braccia tese, sta per tirare; Simon un passo indietro con le mani apposta dietro la schiena | `palestra_sala.webp`, Simon, Sara |
| ✅ | `d25_g4_complimenti.webp` | Sara scende dalla sbarra ridendo incredula, si guarda le mani; Simon le sorride, fiero di lei | G3, Simon, Sara |
| ✅ | `d25_h1_proposta.webp` | **Coppia.** Simon lancia a Sara un secondo paio di guanti attraverso la sala; lei li prende al petto, sorpresa | `palestra_sala.webp`, Simon, Sara |
| ✅ | `d25_h2_specchio.webp` | Montaggio: riscaldamento fianco a fianco davanti al lungo specchio, lo stesso allungamento, ridono | `palestra_sala.webp`, Simon, Sara |
| ✅ | `d25_h3_bilanciere.webp` | Montaggio: Simon carica un bilanciere e lo passa a Sara al rack, da compagno e non da istruttore | H2, Simon, Sara |
| ✅ | `d25_h4_sincronia.webp` | Montaggio: squat sincronizzati a due rack vicini, volti tesi, movimento a specchio | H2, Simon, Sara |
| ✅ | `d25_h5_vogatore.webp` | Montaggio: sprint finale su due vogatori affiancati, Sara mezza vogata avanti, Simon la incita | H2, Simon, Sara |
| ✅ | `d25_h6_tappetini.webp` | Montaggio: Sara e Simon sdraiati sulla schiena sui tappetini, senza fiato, ridono guardando il soffitto | `palestra_tappetini.webp`, Simon, Sara |
| ✅ | `d25_i1_chiusura.webp` | La palestra buia dopo la chiusura vista dall'ingresso: accesa solo la luce dietro le veneziane dell'ufficio della reception; la borraccia di Sara sulla panca accanto ai tappetini | `palestra_sala.webp` |
| ✅ | `d25_i2_veneziane.webp` | **Solo se resta.** Fra le lamelle delle veneziane: Joanie seduta sul bordo della scrivania, Simon vicino davanti a lei, le mani di lei nei suoi capelli, la lampada da tavolo; in primo piano le dita di Sara sul bancone | I1, Joanie, Simon |
| ✅ | `d25_j1_cena.webp` | Josh al tavolo della cucina con due piatti di pasta alza lo sguardo, sorpreso, mentre Sara si siede | `casa_cucina.webp`, Josh, Sara |
| ✅ | `d25_k1_notte.webp` | Sara a letto con la lampada accesa, il telefono in mano, le braccia piacevolmente indolenzite sopra le coperte | `casa_camera_mattina.webp` (di notte), Sara |

## Video (li fa Jody)

| Fatto | File in `game/images/video/ep2/` | Cosa mostra |
|---|---|---|
| ✅ | `d25_coppia_squat.webm` | Montaggio: squat in coppia ai rack, a tempo con la musica, da H3/H4 (14,4 s, 7 inquadrature, senza audio) |
| ✅ | `d25_coppia_vogatore.webm` | Montaggio: sprint al vogatore fianco a fianco, da H5 (14,4 s, 7 inquadrature, senza audio) |
| ✅ | `d25_ufficio_joanie_simon.webm` | Solo se Sara resta: Joanie e Simon nell'ufficio, visti fra le veneziane, da I2 (14,4 s, con audio) |

## Musica nuova

- `simon_coppia` (`game/audio/musica/simon_coppia.ogg`): disco/techno, ritmata ed energica, per il montaggio dell'allenamento in coppia (decisione del 28/11). Prompt da aggiungere in [prompt-audio.md](../prompt-audio.md) e licenza in [licenze-audio.md](../licenze-audio.md).
