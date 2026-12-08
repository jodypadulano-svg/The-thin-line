# Faccende di Howard — CG in tenuta classica

Decisioni: [pianificazione 22–24](../narrative/giorni22-24-pianificazione-2026-11-26.md), «Produzione grafica»: CG almeno fino alla sesta faccenda, in tenuta classica. Codice: `game/percorsi/howard_faccende.rpy` (lista `HOWARD_FACCENDE`). Il gioco cerca `game/images/cg/ep2/howard_faccenda_NN_classica.webp`; se manca, mostra la casa di Howard generica.

**Faccende 01–07:** disponibili in divisa classica e sexy. Per la 07, il bagno riprende la scena della lampadina del giorno 18. Sara pulisce il bordo della vasca con tenda floreale. Le due varianti approvate il 07/12 usano la stessa inquadratura e la stessa scala del personaggio.

## Come si lavora

Come per i giorni: un'immagine alla volta, **riferimenti scritti dentro il blocco del prompt e allegati alla risposta**; controllo; ✅ qui sotto. Mai «adult» né «mature face» nei prompt. Formato 16:9, `.webp`.

## Frase da mettere prima di ogni prompt

> Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. No readable text, watermarks, logos or UI.

## Fissi

| Chi / cosa | Riferimento | Frase fissa |
|---|---|---|
| Sara | `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy dark chestnut-brown hair to the shoulders, mostly brown with only subtle copper highlights, definitely not red, not auburn, not curly, freckles, brown eyes, slim, bust exactly as large as in the reference |
| Howard | `riferimenti/attori/howard_acquerello_candidato.webp` | Howard, 64, exactly as in the reference, heavy-set, round glasses, beige cardigan over a checked shirt, brown corduroy trousers, a cup of tea, watching contentedly from his chair |
| Divisa classica | `game/images/cg/ep2/howard_faccenda_01_classica.webp` | knee-length black maid dress with a white Peter Pan collar and white cuffs, white apron, white frilled cap, black tights, black shoes, exactly as in the 01 reference |
| Casa di Howard | `riferimenti/luoghi/casa_howard.webp` | cluttered old-fashioned flat, floral wallpaper, stacks of newspapers, warm lamplight, after work (late afternoon / early evening) |

Tono: quotidiano e un po' buffo, Sara concentrata e serena nel lavoro, Howard che si gode la vista dalla poltrona. Niente pose esplicite: la tenuta classica è coperta.

## CG

| Fatto | File in `game/images/cg/ep2/` | Faccenda (testo del gioco) | Cosa mostra |
|---|---|---|---|
| ✅ | `howard_faccenda_01_classica.webp` | Pavimento della cucina | già fatta |
| ✅ | `howard_faccenda_02_classica.webp` | «The oven needs a good scrub.» | Sara accovacciata davanti al forno aperto, guanti di gomma gialli, strofina la griglia unta; Howard col tè sulla sedia dietro di lei |
| ✅ | `howard_faccenda_03_classica.webp` | «Give the rug a good beating out on the balcony.» | Sul piccolo balcone di Howard, Sara ha steso il tappeto sulla ringhiera e lo batte con un battipanni di vimini, nuvolette di polvere; Howard la guarda dalla portafinestra aperta |
| ✅ | `howard_faccenda_04_classica.webp` | «Scrub the grease off the cupboards.» | Sara in punta di piedi su uno sgabello, braccia alzate, strofina la cima appiccicosa dei pensili; Howard seduto al tavolo di cucina, guarda in su |
| ✅ | `howard_faccenda_05_classica.webp` | «Wash the windows, inside and out where you can reach.» | Sara alla finestra del soggiorno con spruzzino e panno, poi in ginocchio ad asciugare il davanzale; Howard nella poltrona col giornale abbassato |
| ✅ | `howard_faccenda_06_classica.webp` | «Move those boxes into the pantry.» | Sara porta uno scatolone pieno stretto al petto attraverso la cucina verso la dispensa aperta, altri scatoloni impilati; Howard indica col dito dove metterli |

## Tenuta «sexy» (Corruption 100–199, fasce raddoppiate da Jody il 27/11)

Si fanno con un inpaint del solo abito sulle CG classiche. **Divisa sexy (Jody, 27/11: deve staccarsi davvero dalla classica):** minivestito nero aderente con gonna corta e svasata molto sopra metà coscia, scollo quadrato basso che mostra la scollatura, maniche corte a sbuffo, piccolo colletto bianco, grembiulino bianco minuscolo con le balze solo in vita, cuffietta bianca, calze nere velate autoreggenti col bordo di pizzo, scarpe nere col tacco. Posa, luce, Howard e stanza invariati. Tono uguale alle classiche: quotidiano, un po' buffo, niente pose esplicite.

| Fatto | File in `game/images/cg/ep2/` | Base |
|---|---|---|
| ✅ | `howard_faccenda_regalo_sexy.webp` | nuova: Howard porge la divisa piegata, Sara la tiene davanti a sé e la guarda, sorpresa e divertita (riferimento: `howard_faccenda_regalo_classica.png`) |
| ✅ | `howard_faccenda_01_sexy.webp` | `howard_faccenda_01_classica.webp` |
| ✅ | `howard_faccenda_02_sexy.webp` | `howard_faccenda_02_classica.webp` |
| ✅ | `howard_faccenda_03_sexy.webp` | `howard_faccenda_03_classica.webp` |
| ✅ | `howard_faccenda_04_sexy.webp` | `howard_faccenda_04_classica.webp` |
| ✅ | `howard_faccenda_05_sexy.webp` | `howard_faccenda_05_classica.webp` |
| ✅ | `howard_faccenda_06_sexy.webp` | `howard_faccenda_06_classica.webp` |

## Aiuto normale, fuori dal Complesso (Jody, 27/11)

| Fatto | File in `game/images/cg/ep2/` | Cosa mostra |
|---|---|---|
| ✅ | `howard_aiuto_normale.webp` | Sara coi suoi vestiti al bancone della cucina di Howard mette via la spesa; Howard le porge le scatolette una alla volta, le buste sul pavimento. Nessuna divisa, tono tenero e quotidiano |

## Faccenda 08 · aspirare sotto il divano (08/12/2026)

Riferimenti, in ordine: `game/images/cg/ep2/howard_faccenda_01_classica.webp` (divisa e Howard), `game/images/cg/ep3/howard_album_01_divano.webp` (divano e stanza), `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`, `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`. La sexy si ricava poi dalla classica cambiando solo l'abito.

| Fatto | File in `game/images/cg/ep2/` | Faccenda (testo del gioco) |
|---|---|---|
| ✅ | `howard_faccenda_08_classica.webp` | «Vacuum under the sofa properly.» |
| ✅ | `howard_faccenda_08_sexy.webp` | «Vacuum under the sofa properly.» |

> Howard's cluttered old-fashioned living room after work, with the floral wallpaper, bookshelf, pale cream curtains and the worn two-seat sofa of the second image, warm lamplight. Wide side view. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, wearing exactly the maid uniform of the first image (knee-length black dress with a white Peter Pan collar and white cuffs, white apron, white frilled cap, black tights, black shoes), kneels on the rug close to the floor, one hand resting on the floorboards, the other pushing the long nozzle of an old canister vacuum cleaner all the way under the sofa, concentrated and serene, with a small smile. Howard, 64, exactly as in the first image: heavy-set, round glasses, beige cardigan over a checked shirt, brown corduroy trousers, sits in his armchair to one side with a cup of tea, watching contentedly. Everyday, slightly comic tone. Exactly two people.

**Sexy (dalla classica, con `howard_faccenda_02_sexy.webp` per l'abito):**

> Edit the first image. Change only the young woman's uniform into the one worn in the second image: a tight black mini maid dress with a short flared skirt well above mid thigh, a low square neckline showing cleavage, short puffed sleeves, a small white collar, a tiny frilled white apron at the waist only, the white frilled cap, sheer black hold-up stockings with a lace top, black high-heeled shoes. Same large bust size. Keep everything else exactly as it is: her face, hair, pose, hands, the vacuum cleaner and hose, the old man, the sofa, the room, the light and the watercolor style. Everyday, slightly comic tone, nothing explicit.
