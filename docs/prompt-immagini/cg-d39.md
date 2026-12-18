# CG del giorno 39 «Track Nine» · prompt, riferimenti ed esiti (18/12/2026)

Progressivo: [cg-d39-progressivo.md](cg-d39-progressivo.md). Scheda: [giorno39-scheda-2026-12-18.md](../narrative/giorno39-scheda-2026-12-18.md). Regole: [regole di lavoro](../regole-di-lavoro.md) §4 e §5, §7 (scene intime: Sara sorride o ride), [vademecum](../vademecum-regole-fondamentali.md) (A4: seno mai descritto in modo nuovo; F3: Josh non prestante). **Regola 0:** nessuna deroga proposta in questo lotto.

Flusso: una CG per volta, in ordine cronologico. Per ognuna Claude dà il prompt pronto e manda in chat i riferimenti nell'ordine dichiarato; Jody genera e rimanda l'immagine; Claude la controlla (prompt, riferimenti, continuità, vademecum), la salva in `game/images/cg/ep3/<nome>.webp`, la segna ✅ o 🟡 e fa commit e push.

## Struttura fissa dei prompt

**Apertura:** Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI.

**Chiusura:** Exactly N people.

**Frasi fisse**

| Chi | Riferimento (`riferimenti/attori/`) | Frase |
|---|---|---|
| Sara | `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` + `sara_acquerello_riferimento_v2_capelli_mossi.webp` | Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images |
| Josh | `Josh_ufficiale/Josh_character_sheet_ufficiale.webp` | Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles, not athletic, thin arms, narrow shoulders |
| Paul | `paul_acquerello_riferimento.webp` (da generare, passo 0) | Paul, 33, exactly as in the reference |
| Howard | riferimento ufficiale | Howard, exactly as in the reference |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |

Luoghi già visti: camera da letto `ep3/d38_d16_abbraccio.webp` e `ep3/d33_n6_tardi.webp`; telefono a letto `ep3/d31_h1_telefono.webp`.

## Passo 0 · scheda attore di Paul Kerrigan

Canone (scheda 18/12, §0): 33 anni, 183 cm, ex tennista; capelli scuri corti, un filo di barba curata, abbronzatura da campo, spalle larghe, camicia bianca con le maniche arrotolate, giacca blu, orologio d'acciaio sottile. Per Sara è l'uomo più bello visto finora, «appena sotto Simon» per prestanza (Simon 184 cm, molto muscoloso: Paul è atletico e asciutto, non massiccio). Proposti da Claude, non canonici **(P)**: occhi castano scuro, niente lentiggini, giacca blu navy, pantaloni grigio antracite, scarpe di cuoio marrone, orologio al polso sinistro. Da tenere distinto da Daniel (capelli all'indietro con striature grigie, abito scuro) e da Simon (rasato, molto muscoloso).

Formato 2:3 come gli altri candidati (832×1216), sfondo carta chiaro, figura intera, volto ben visibile. Si porta con sé la giacca sulla spalla perché la sera compare con la giacca sulla spalliera e poi sulla spalla in strada (p3, p7).

```
Soft watercolor and visible graphite pencil on textured paper, hand-painted character reference sheet in the same style as the supplied character references. Single full-body portrait of Paul, 33, standing in a relaxed confident three-quarter pose, facing the viewer with a half smile and a self-assured, slightly cocky gaze, plain warm off-white paper background with a few soft watercolor washes, tall 183 cm. Former professional tennis player: athletic lean-muscular build, broad shoulders, strong neck, trim waist, defined forearms, powerful but not bulky, clearly fit but less massive than a bodybuilder. Very handsome face, square jaw, straight nose, dark brown eyes, no freckles. Short dark brown, almost black hair, neat and slightly textured on top, short at the sides, no grey, not slicked back. A short, carefully groomed dark beard. Warm outdoor court tan on face, neck, forearms and hands, faint sun lines at the corners of the eyes. He wears a crisp white cotton shirt, open at the collar, sleeves rolled to the elbows, tucked into slim dark charcoal trousers, brown leather shoes; a navy-blue tailored jacket hooked on two fingers of his right hand over his right shoulder; a thin steel wristwatch on his left wrist, clearly visible. Natural anatomy and hands. No readable text, watermarks, logos or UI. Exactly one person.
```

**Allega (facoltativo, solo per lo stile):** `riferimenti/attori/darius_acquerello_candidato.webp`, scelto perché è il candidato col volto più lontano da quello di Paul: serve solo a ripetere tratto e colori dell'acquerello. Se il volto esce contaminato, rigenera senza allegati.

**Da controllare quando arriva:** capelli scuri corti senza grigio e non all'indietro; barba corta curata; abbronzatura; spalle larghe ma non da culturista (sotto Simon); camicia bianca con maniche arrotolate; giacca blu; orologio sottile sul polso sinistro visibile; niente lentiggini; non somiglia a Daniel, Simon o Josh; una sola persona. Poi si salva in `riferimenti/attori/paul_acquerello_riferimento.webp`.

**Nota:** `riferimenti/attori/paul.jpg` (uomo con capelli ramati raccolti e barba rossa) non corrisponde al canone e non è usato da nessun file: non è il riferimento di Paul.

## Prompt delle CG

*(Si aggiungono uno alla volta, nell'ordine del progressivo.)*

## Esiti

*(Nessuna CG ancora consegnata.)*
