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
| Paul | `paul_acquerello_riferimento.webp` (scheda di Jody) | Paul, 33, exactly as in the reference |
| Howard | riferimento ufficiale | Howard, exactly as in the reference |
| Joanie | `joanie_acquerello_riferimento.webp` | Joanie, 27, exactly as in the reference, no freckles |

Luoghi già visti: camera da letto `ep3/d38_d16_abbraccio.webp` e `ep3/d33_n6_tardi.webp`; telefono a letto `ep3/d31_h1_telefono.webp`.

## Passo 0 · scheda attore di Paul Kerrigan ✅

**Fatto da Jody (18/12):** la scheda di Paul è la figura intera che Jody ha già generato e messo nei riferimenti: `riferimenti/attori/paul.jpg`. Copia con il nome concordato: `riferimenti/attori/paul_acquerello_riferimento.webp` (stesso disegno, 1152×1728). Nessun prompt da dare.

Cosa si vede nel riferimento: capelli castano ramato mossi, raccolti in uno chignon morbido; barba piena color rame, curata; occhi verdi; lentiggini leggere; abbronzatura; spalle larghe, fisico atletico e asciutto; camicia bianca di lino aperta sul petto, maniche arrotolate; pantaloni scuri. Mancano nel riferimento la giacca blu e l'orologio d'acciaio: nelle scene vanno aggiunti nel prompt.

**Scostamento dalla scheda scritta (da decidere, Jody):** la scheda del 18/12 (§0) e le didascalie `cg(...)` del codice dicono «capelli scuri corti» e «un filo di barba curata»; il riferimento ha capelli ramati raccolti e barba piena. Finché Jody non decide, nei prompt Paul si indica solo «exactly as in the reference» e si allega sempre la scheda; non si descrivono i capelli.

## Prompt delle CG

### 1/20 · `d39_m0_biglietto.webp` · risveglio da Joanie, il biglietto di Josh
Scena (codice): Sara passa da casa per un maglione pulito alle 7:50; Josh è già uscito; il biglietto in stampatello contro il bollitore. Il testo cambia col ramo («THURSDAY. DON'T MAKE PLANS. x» con Paul, «MILK. x» senza), quindi sul biglietto si vedono solo righe illeggibili. Abiti: quelli di ieri, come all'arrivo da Joanie nel 38 (`d38_j1_porta`): maglione di maglia color crema, jeans grigio-marrone, borsa marrone a tracolla.

**Allega, in quest'ordine:** 1 luogo `game/images/cg/ep1/casa_cucina_base.webp` (cucina vuota di casa, di mattina); 2 abiti `game/images/cg/ep3/d38_j1_porta.webp` (solo i vestiti di Sara, ignora Joanie); 3 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 4 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. The kitchen of the first location reference, early on a Thursday morning, pale grey-gold light from the window, completely empty except for Sara. A small folded note is propped against the kettle on the counter, covered in lines of tiny square capital letters in black ink, too small and blurred to read. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, a little rumpled after a night away from home, wearing the same clothes as the second reference: cream knit sweater, grey-brown jeans, brown shoulder bag still on her shoulder. She stands at the counter in three-quarter view, one hand reaching out to take the note, with a tired, fond half smile. Quiet, slightly sleepy mood. Exactly one person.
```

**Da controllare quando arriva:** cucina uguale alla base (frigo, mensole, finestra a destra); nessun altro nella stanza; biglietto contro il bollitore e illeggibile; Sara con maglione crema, jeans e borsa (non pigiama, non vestaglia); capelli ondulati ramati, non ricci; sorriso lieve; una sola persona.

### 2/20 · `d39_m1_josh.webp` · colazione, Josh col pane imburrato
Scena (codice): giovedì 7:30, Josh è alzato prima di lei (succede forse quattro volte da quando vivono insieme) e porge due fette di pane tostato imburrate fino ai bordi; Sara in vestaglia al tavolo, divertita. Vale per tutti i percorsi che dormono a casa (anche chi ha fatto la 6b: i pensieri su Daniel stanno nel testo, l'immagine resta quella di una mattina tenera e normale).

**Allega, in quest'ordine:** 1 luogo e abiti `game/images/cg/ep3/d38_a1_colazione.webp` (stessa cucina, camicia di Josh, vestaglia di Sara: serve solo come luogo e vestiti, la composizione va cambiata); 2 Josh `riferimenti/attori/Josh_ufficiale/Josh_character_sheet_ufficiale.webp`; 3 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 4 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. The kitchen of the first location reference, Thursday morning, soft grey-gold light from the window. Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles, not athletic, thin arms, narrow shoulders, wearing the pale button-down shirt and dark trousers of the first reference, sleeves rolled, stands at the counter proudly holding out a plate with two slices of toast buttered right to the edges, a little shy and very pleased with himself. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, sits at the kitchen table in her cream fluffy dressing gown from the first reference, both hands round a mug, chin lifted, one eyebrow raised, amused and fond. Warm, domestic, tender morning. Exactly two people.
```

**Da controllare quando arriva:** cucina uguale alla base; Josh magro, spalle strette, braccia sottili, occhiali neri, capelli spettinati, lentiggini (F3: non muscoloso); il piatto con due fette; Sara in vestaglia crema al tavolo, sorridente; composizione diversa da `d38_a1_colazione`; due persone.

### 3/20 · `d39_m2_cucina.webp` · Josh abbraccia Sara da dietro, la mano sulle costole (solo 6b)
Scena (codice): chi ha fatto la tappa 6b (`ep3_d38_daniel_tocco`). Al bancone Josh la bacia sulla testa; il braccio le gira intorno, sotto il suo; la mano piatta sulle costole, «un pollice sotto dove erano quelle di Daniel» (il testo lo dice, l'immagine no). Sara con la tazza, occhi aperti, un piccolo sorriso privato (regola §7: sorride). Nessuna espressione di disagio.

**Allega, in quest'ordine:** 1 luogo e abiti `game/images/cg/ep3/d39_m1_josh.webp` (stessa cucina, camicia di Josh, vestaglia di Sara: cambia la composizione); 2 Josh `riferimenti/attori/Josh_ufficiale/Josh_character_sheet_ufficiale.webp`; 3 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 4 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. The kitchen of the first location reference, Thursday morning, soft grey-gold light from the window, close framing at the kitchen counter by the stove, seen from the front in three-quarter view. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, stands at the counter in her cream fluffy dressing gown from the first reference, closed and tied at the waist, holding a mug in both hands, eyes open, looking at nothing in particular with a small private smile. Behind her stands Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles, not athletic, thin arms, narrow shoulders, in the grey button-down shirt of the first reference; he is slightly taller than her. His right arm wraps round her waist from behind and under her arm, his hand resting flat on her side against her ribs, low on her ribcage at waist level and well below her chest; his eyes are closed and he is kissing the top of her head. Tender, habitual, quiet morning intimacy. Exactly two people.
```

**Da controllare quando arriva:** la mano di Josh sulle costole, in basso e di lato, mai sul petto; vestaglia chiusa; Sara con la tazza, occhi aperti, sorriso privato (non imbarazzo, non tristezza); Josh magro con occhiali, occhi chiusi sulla testa di lei; cucina uguale; due persone; nessuna descrizione nuova del seno (A4).

**Riga per rifarla (sostituisce le ultime frasi del prompt, da «His right arm wraps…»):**

```
His right arm wraps round her from behind and under her arm, his hand resting flat on the side of her ribcage, high on her ribs, a clear hand's width above the belt of her dressing gown and nowhere near her stomach or her chest; his forearm crosses her at the level of her lower ribs. Sara is not looking at Josh: her eyes are open and turned away towards the window, with a small private smile, as if at a thought she keeps to herself. Josh's eyes are closed and he is kissing the top of her head. Tender, habitual, quiet morning intimacy. Exactly two people.
```

### 4/20 · `d39_d1_armadio.webp` · Sara davanti all'armadio con il top scollato (solo 6b)
Scena (codice): le 8:00, camera. Sara estrae il top a portafoglio con la scollatura profonda, «quello che tiene per i giorni in cui si sente bene», lo tiene sollevato un secondo più del solito; sorriso trattenuto. Pensiero: lo sta scegliendo per Daniel. Lei non ne ha mai avuto vergogna: nessuna esitazione né imbarazzo nel volto. L'immagine mostra il capo e la sua espressione, mai una descrizione nuova del seno (A4). È ancora in vestaglia (come in cucina alle 7:30).

**Colore del top, confermato da Jody il 18/12 (scelta di Claude, approvata):** senape/ocra caldo. Il canone non lo fissa e il top ricompare nelle CG 5 (autobus), 6 (spillatrice) e 8 (chat). È **senape/ocra caldo**: non verde (il pizzo di Daniel), non blu (l'abito della villa), non vino (l'abito della sera del 39). Lo allegherò come riferimento d'abito alle CG successive.

**Allega, in quest'ordine:** 1 luogo `game/images/cg/ep3/d38_d16_abbraccio.webp` (la camera: armadio aperto a sinistra con ripiani e cesto, specchio appoggiato, finestra, letto con piumino a fiori blu; ignora le due persone, qui è mattina); 2 abiti `game/images/cg/ep3/d39_m1_josh.webp` (solo la vestaglia crema di Sara; ignora Josh); 3 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 4 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. The bedroom of the first location reference in soft morning daylight, the open wardrobe on the left with its shelves and basket, the leaning mirror, the window with pale curtains, the bed with the blue floral duvet. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, still in her cream fluffy dressing gown from the second reference, closed and tied, stands in front of the open wardrobe holding up on a hanger, at arm's length in front of her, a warm mustard-ochre wrap top with a deep V neckline. She looks at the top with a smile she is trying to hold back, lips pressed together, a dimple, eyes bright, a private and pleased expression, not shy and not worried. Quiet, warm, secretive morning mood. Exactly one person.
```

**Da controllare quando arriva:** camera uguale al riferimento (armadio a sinistra, specchio, finestra, piumino blu); Sara in vestaglia chiusa; il top color senape con scollatura a V a portafoglio, ben visibile sulla stampella; sorriso trattenuto, luminoso (non imbarazzo, non tristezza); una sola persona; seno senza nuove descrizioni.

### 5/20 · `d39_d2_autobus.webp` · Sara sull'autobus, scollata, l'uomo in cappotto (solo 6b)
Scena (codice): 8:40, autobus. Un uomo in un buon cappotto guarda la sua scollatura, poi il finestrino, poi di nuovo la scollatura; «Men have always looked. She's never minded much»; lei guarda fuori e si morde l'interno della guancia per non sorridere. A4: l'immagine mostra lo sguardo dell'uomo come una occhiata laterale al suo viso e al suo busto, non un'inquadratura sul seno; Sara resta la figura più nitida. L'uomo è una comparsa, senza nome: l'ho voluto diverso da Daniel (niente capelli all'indietro né barba), Howard, Hugo e Simon.

**Abiti:** il top senape della CG 4 (confermato da Jody), sotto un cappotto lungo di lana marrone scuro aperto, borsa di cuoio marrone a tracolla, come nelle CG 33 e 38 dell'episodio 3 (il cappotto cammello dell'episodio 2 non va usato). Pantaloni da lavoro grigi.

**Allega, in quest'ordine:** 1 luogo `game/images/cg/ep2/d18_autobus_avvisa_josh_lavoro.webp` (interno dell'autobus: pali gialli, sedili blu, grande finestrino sulla strada bagnata; ignora Sara e il suo cappotto cammello); 2 abiti `game/images/cg/ep3/d39_d1_armadio.webp` (solo il top senape; ignora la vestaglia); 3 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 4 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. The inside of a city bus on a December morning, as in the first location reference: yellow poles, blue patterned seats, a large window onto a wet street with bare trees and soft grey-gold light. Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, stands in the aisle holding the yellow pole with one hand, in three-quarter view, looking out of the window. She wears the warm mustard-ochre wrap top with a deep V neckline from the second reference, under a long dark brown wool coat worn open, grey work trousers, a brown leather shoulder bag. She is biting the inside of her cheek to keep from smiling: lips pressed together, one cheek slightly drawn in, eyes bright and amused, a private happy look. Nearby a man in his forties sits by the aisle in a good camel-coloured overcoat, clean-shaven, light-brown hair, round pleasant face, unremarkable, glancing up at her with a quick sidelong look and then away; he is a minor background figure, slightly softer in focus than Sara. The rest of the bus is empty. Sara is the clearest figure. Exactly two people.
```

**Da controllare quando arriva:** autobus come il riferimento (pali gialli, sedili blu, finestrino sulla strada bagnata); Sara in piedi con il top senape sotto il cappotto marrone scuro aperto (non cammello), borsa marrone; sorriso trattenuto, luminoso, con la guancia morsa; l'uomo in cappotto cammello che guarda di lato (non un'occhiata insistente al seno), diverso da Daniel; due sole persone; nessuna nuova descrizione del seno (A4).

## Esiti

### 1/20 · `d39_m0_biglietto.webp` ✅ (18/12)
Salvata in `game/images/cg/ep3/d39_m0_biglietto.webp` (1672×941). Controllo: cucina identica alla base (frigo con magneti, mensole, finestra a destra); nessun altro nella stanza; biglietto a tenda contro la moka, con pseudo-scrittura illeggibile (anche il post-it sul frigo è illeggibile); Sara con maglione crema, jeans grigio-marrone e borsa marrone a tracolla, capelli ramati ondulati, lentiggini, sorriso lieve a occhi bassi sul biglietto; una sola persona; nessuna scritta, logo o interfaccia. Seno come nei riferimenti, vestito, senza nuove descrizioni (A4). Nota minore, accettata: sul piano c'è la moka della cucina base, non un bollitore come nel testo del codice (il biglietto è «against the kettle»); non contraddice nulla di visibile.

### 2/20 · `d39_m1_josh.webp` ✅ (18/12)
Salvata in `game/images/cg/ep3/d39_m1_josh.webp` (1672×941). Controllo: cucina uguale alla base; Josh magro, spalle strette, braccia sottili, occhiali neri rettangolari, capelli mossi e spettinati, lentiggini, camicia grigio-malva a maniche arrotolate (F3 rispettato: niente muscoli); piatto con due fette imburrate fino ai bordi; Sara in vestaglia crema al tavolo con la tazza, capelli ramati ondulati, lentiggini, sorriso affettuoso con occhi alzati verso Josh; taglia del seno e vestaglia identiche a `d38_a1_colazione` (nessuna descrizione nuova, A4); composizione diversa dal riferimento; due persone; nessun testo leggibile. Nota minore, accettata: a sinistra c'è il sacco dei dadi con le patatine, ripreso dal riferimento del 38; è plausibile dopo il D&D di mercoledì sera.

### 3/20 · `d39_m2_cucina.webp` ✅ (18/12, rifatta)
Prima versione 🟡 (mano sulla pancia, Sara che guardava Josh), sostituita il 18/12 con quella generata con la riga di correzione. Salvata in `game/images/cg/ep3/d39_m2_cucina.webp` (1672×941). Controllo: la mano di Josh è sul fianco di Sara, all'altezza delle costole e sopra la cintura della vestaglia (non sul ventre, non sul petto); Sara guarda verso la finestra con un sorriso privato, tazza in mano, occhi aperti (§7: sorride); Josh magro, occhiali, capelli mossi, lentiggini, occhi chiusi, la bacia sulla testa (F3 ok); vestaglia chiusa, seno coperto e senza nuove descrizioni (A4); cucina riconoscibile (frigo con magneti, mensole, moka, fornello, cappa, finestra a destra) anche se l'inquadratura è più ravvicinata della base; due persone; nessun testo leggibile.

### 4/20 · `d39_d1_armadio.webp` ✅ (18/12)
Salvata in `game/images/cg/ep3/d39_d1_armadio.webp` (1672×941). Controllo: camera uguale al riferimento (armadio aperto a sinistra con ripiani, camicie e cesto, specchio appoggiato, finestra, piumino a fiori blu), in luce di mattina; Sara in vestaglia crema chiusa e annodata, capelli ramati ondulati, lentiggini; tiene sollevata una stampella con il top a portafoglio senape/ocra (maniche lunghe, scollo a V, nodo laterale); sorriso trattenuto, soddisfatto (né imbarazzo né preoccupazione); una sola persona; nessun testo leggibile; seno coperto, senza nuove descrizioni (A4). **Riferimento d'abito per le CG 5, 6 e 8:** top senape a maniche lunghe, scollo a V a portafoglio, nodo al fianco.
