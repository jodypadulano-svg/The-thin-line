# CG per i buchi · lotto 1 · giorno 38, tappa 6b di Daniel (18/12/2026)

Richiesta di Jody (18/12): dare una CG alle scene che scorrono su sfondo scuro. Elenco completo dei buchi in [buchi-cg.md](../buchi-cg.md) (script `tools/continuity/buchi_cg.py`). Questo lotto copre la scena intima `game/nsfw/d38_daniel_tocco.rpy` (29 battute senza immagini). Le cinque `cg()` sono già nel codice: finché manca il file il gioco mostra la didascalia `[CG]`.

**Canone (Jody, 18/12):** è Daniel a prenderle il seno, **solo da sopra il top**, mai a nudo; il top è **foderato**, non traspare nulla, nessun contorno visibile. Sara **sorride o ride** (regole di lavoro §7), non si vergogna, si arrende. Daniel guarda il suo viso, non il seno.

**Riferimenti da allegare:** Sara (`Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` + `sara_acquerello_riferimento_v2_capelli_mossi.webp`), Daniel (`daniel_acquerello_candidato.webp`), il top (`riferimenti/abiti/daniel_top_pizzo_verde.webp`, solo per il tessuto), e come luogo e pose **l'ultimo fotogramma del video V-D2** (`d38_v_daniel_tocco_3_fine.webp` e `_5_fine.webp`): la scena è **in piedi** nel salone (lampadario ad anello, vetrata, giradischi), come nel video. Si ritrovano sul divano solo alla fine (`d38_d9_dopo`, già fatta).

**Frase prima di ogni prompt:** come in [inquadrature-giorno-37.md](inquadrature-giorno-37.md). Frasi fisse: Sara «Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images»; Daniel «Daniel, 43, exactly as in the reference, assured, elegant».

**Abito fisso:** close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers.

| N. | Fatto | File | Battuta su cui compare |
|---|---|---|---|
| 1 | ✅ | `d38_d11_mani.webp` | «The kiss ends, and his hands don't.» |
| 2 | ✅ | `d38_d12_pollici.webp` | «His thumbs move. Once, slowly, across the lace, and back.» |
| 3 | ✅ | `d38_d13_presa.webp` | «His hands close, firmer now, lifting…» |
| 4 | ✅ | `d38_d14_daniel.webp` | «God, Sara.» |
| 5 | ✅ | `d38_d15_risata.webp` | «She laughs again, properly this time…» |

Dopo la 5 il codice riprende con `d38_d9_dopo.webp` (già fatta).

**Fotogrammi finali del video (fatti il 18/12, nessuna generazione):** dopo ciascuno dei cinque spezzoni di V-D2 il gioco tiene a schermo l'ultimo fotogramma (`d38_v_daniel_tocco_1_fine` … `_5_fine`, estratti con ffmpeg), così i pensieri fra un video e l'altro non scorrono più sul nero.

## 1 · `d38_d11_mani.webp`
> Standing face to face in the great room of Daniel's villa at night: a glowing ring chandelier, a glass wall with the valley lights, a record player on the sideboard, a low sofa in the background, just after a kiss. Medium close two-shot. Daniel's hands are closed over Sara's breasts through her green lace top, firm and unhurried, both hands. [abito fisso]; Daniel in a charcoal jacket and open-collared white shirt. Sara's face tilted up towards his, lips parted, eyes on his face, a dazed, happy smile. Daniel looks at her face, not down. Intimate, warm, consensual, sensual but clothed: nothing shows through the lined lace.

## 2 · `d38_d12_pollici.webp`
> Close two-shot, standing, in the great room of Daniel's villa at night: a glowing ring chandelier, a glass wall with the valley lights, a record player on the sideboard, a low sofa in the background. Daniel's thumbs resting on the green lace over Sara's breasts, mid-movement; the lace is fully lined and opaque. Sara laughing breathlessly against his mouth, their faces almost touching, her eyes bright and amused. [abito fisso]. Warm chandelier light, dark blue night behind the glass.

## 3 · `d38_d13_presa.webp`
> Standing in the great room of Daniel's villa at night: a glowing ring chandelier, a glass wall with the valley lights, a record player on the sideboard, a low sofa in the background. Sara arching into Daniel's hands as they lift and hold her breasts over the green lace, her head tipped back, her arms hanging open and loose at her sides, surrendered, smiling with half-closed eyes. [abito fisso]. Daniel close in front of her, still looking at her face. The record turning on the sideboard behind them.

## 4 · `d38_d14_daniel.webp`
> Over-the-shoulder shot from behind Sara: close on Daniel's face under the chandelier light, for once undone, jaw tight, eyes on Sara's face with something like wonder. Sara's smiling profile soft in the foreground, copper-brown hair. His hands still on her over the green lace, at the lower edge of the frame. Glass wall and valley lights behind him.

## 5 · `d38_d15_risata.webp`
> Standing in the great room of Daniel's villa at night: a glowing ring chandelier, a glass wall with the valley lights, a record player on the sideboard, a low sofa in the background. Sara with her head thrown back, eyes shut, laughing openly and happily. Daniel kissing the corner of her mouth, his hands resting over her breasts on the green lace. [abito fisso]. A feeling of warmth and abandon. Clothed, nothing shows through the lined lace.

**Controlli:** top verde foderato e opaco (nessun contorno); nessun bottone aperto; mani di Daniel sempre sopra il tessuto; Sara sorride o ride in tutte e cinque; stessa stanza, abiti e luce del video V-D2; Daniel guarda il viso.

## Esiti

- **1 `d38_d11_mani`** (18/12): **provvisoria**. Salone, luce, vestiti e top foderato coerenti con V-D2; mano di Daniel sopra il pizzo. Ma Sara non sorride (§7 lo chiede anche nelle immagini), Daniel usa una mano sola, bordi a carta strappata in basso e a destra, 1344×768.
- **1 `d38_d11_mani`, seconda versione** (18/12): accettata, sostituisce la provvisoria. Daniel accanto e un po' dietro di lei come nel terzo spezzone di V-D2, entrambe le mani sopra il pizzo, Sara sorride e lo guarda; salone identico al video. Fa da riferimento di posa per le CG 2–5.
- **2 `d38_d12_pollici`** (18/12): accettata. Stessa posa e salone della 1, Sara ride a bocca aperta col viso contro il suo; le mani sopra il pizzo (il movimento dei pollici si intuisce appena). Bordi un po' sfumati negli angoli bassi, 1344×768.
- **3 `d38_d13_presa`** (18/12): accettata. Braccia di Sara aperte e abbandonate, sorride guardandolo; presa sopra il pizzo; giradischi visibile. Testa non appoggiata alla spalla e poco inarcata, occhi aperti.
- **4 `d38_d14_daniel`** (18/12): accettata. Primo piano a due più stretto: Daniel intenso, serio, gli occhi sul viso di lei; Sara sorride, nitida (non sfocata in primo piano come chiedeva il prompt); mano sopra il pizzo.
- **5 `d38_d15_risata`** (18/12): accettata. Sara ride a occhi chiusi con la testa indietro e le braccia aperte, Daniel la bacia vicino all'angolo della bocca, mani sopra il pizzo; composizione gemella della 3, ottima come sequenza (eventuale video V-D3 con le CG 1–5 come fotogrammi chiave).
