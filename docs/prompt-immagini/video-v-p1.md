# Video V-P1 · il ballo su «Disturbing Perfection» (piano del 18/12/2026)

Progressivo: [cg-d39-progressivo.md](cg-d39-progressivo.md). CG e prompt: [cg-d39.md](cg-d39.md). Scheda: [giorno39](../narrative/giorno39-scheda-2026-12-18.md) §6.5. Il video è **obbligatorio** (decisione 14/12, Q&A 18/12) e parte solo se il giocatore sceglie «Dance with Paul» (Paul +5, Corruption +1).

## Cosa dice il codice
`ep3_giorno39.rpy` (label `ep3_d39_canzone`): `filmato("images/video/ep3/d39_v_paul_ballo.webm", stop_music=False)`; subito dopo il gioco mostra la CG `d39_v_paul_ballo_fine.webp` (l'ultimo fotogramma nitido) e prosegue con la narrazione («He doesn't hold her too close. That's almost worse…»). **La musica la mette il gioco** («Disturbing Perfection», non si ferma): il video è **senza audio**.

## Specifiche (come i video del 38)
1280×720, 24 fps, senza audio, circa 43 s, webm. Si compone di **6 spezzoni da circa 7 s**, ognuno generato partendo dall'**ultimo fotogramma del precedente**; il primo parte da un **fotogramma di partenza** fatto apposta (punto 0 qui sotto). Io li monto con `ffmpeg` e ne estraggo l'ultimo fotogramma nitido (prima della dissolvenza) come CG 18, `game/images/cg/ep3/d39_v_paul_ballo_fine.webp`: **la CG 18 non si genera, si estrae**.

## Regole della scena (vademecum e regole di lavoro)
- **§7:** Sara sorride o ride (rigida all'inizio, poi ride per il passo sbagliato, poi si lascia guidare). Niente costrizione né disagio.
- **Nessun contatto sopra la vita:** la mano di Paul sta al fianco/vita sopra il vestito, «exactly where a hand goes in a dance, and not an inch higher»; l'altra mano tiene quella di lei. Tutti vestiti.
- **A4:** nessuna descrizione nuova del seno. **F3:** Josh magro e non muscoloso. Paul come nella scheda. Abito di Sara **al ginocchio** (da seduta l'orlo sale, in piedi no).
- **Josh resta visibile in fondo all'inquadratura per tutto il video**, seduto al tavolo con il mento sulla mano, che sorride e guarda. Paul alza gli occhi verso Josh **una sola volta, per un istante, sopra la spalla di Sara** (spezzone 6).
- **Tre persone in tutto** nell'inquadratura, nessun altro cliente.

## 0 · Fotogramma di partenza (immagine, non entra nel gioco)
Salvare come `game/images/cg/ep3/d39_v_paul_ballo_inizio.webp` (serve solo come primo fotogramma del video).

**Allega, in quest'ordine:** 1 luogo e tavolino `game/images/cg/ep3/d39_p6_soli.webp` (Blue Hour, panca di mattoni, tavolino con candela; ignora i personaggi); 2 Paul `game/images/cg/ep3/d39_p2_paul.webp`; 3 Josh `riferimenti/attori/Josh_ufficiale/Josh_character_sheet_ufficiale.webp`; 4 Sara `riferimenti/attori/Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg`; 5 Sara `riferimenti/attori/sara_acquerello_riferimento_v2_capelli_mossi.webp`.

```
Soft watercolor and visible graphite pencil on textured paper, matching the supplied character and location references. Immersive illustrated visual novel scene, wide 16:9 landscape composition, natural anatomy and hands, quiet lower edge for dialogue. Full-bleed image, no torn paper edges. No readable text, watermarks, logos or UI. A small clear space of polished wooden floor between the candlelit round tables of the Blue Hour wine bar of the first reference, brick wall and softly blurred candles behind, warm amber light. On the left and centre, standing face to face on the clear floor: Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as in the reference images, in a long-sleeved knee-length deep wine-red dress with a high round neckline and small gold earrings, her shoulders slightly raised and stiff, her hand held in Paul's, an uncertain half smile, her eyes glancing back towards the table. Paul, 33, exactly as in the second reference: wavy copper-brown hair tied up in a loose bun, full trimmed copper-red beard, green eyes, light freckles, court tan, broad shoulders, in a white cotton shirt with the sleeves rolled to the elbows and the top two buttons open, a thin steel watch on his left wrist, holding her hand gently in his raised right hand, his other hand open at his side, calm, a small half smile, eyes on her. In the background on the right, small and a little out of focus, their round table with a candle in a bottle, a bottle of red wine and glasses, and Josh, 27, exactly as in the character sheet: slim, gentle face, messy tousled wavy brown hair, black rectangular glasses, light freckles, not athletic, thin arms, narrow shoulders, in a sage-green button-down shirt, sitting on the bench with his chin resting on his hand, smiling, watching them. No other guests. Warm, a little nervous, expectant mood. Exactly three people.
```

**Da controllare:** Sara in piedi, abito al ginocchio, spalle rigide, sorriso incerto; Paul con la mano di lei nella sua, l'altra aperta lungo il fianco; **Josh visibile in fondo, magro (F3), mento sulla mano, sorride**; luogo come nel Blue Hour; tre persone, nessun testo.

## Spezzoni (prompt per il generatore di video, uno alla volta)
Per ogni spezzone: allegare come **primo fotogramma** l'immagine indicata (lo 0 per il primo; l'ultimo fotogramma dello spezzone precedente per gli altri) e incollare il prompt. Se serve, mi mandi lo spezzone e io ti estraggo l'ultimo fotogramma da usare come partenza.

**Blocco comune** (già incluso in coda a ogni prompt): *Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.*

**1 · Sara rigida, Paul la guida (≈7 s)**
```
Starting from the supplied first frame. Paul gently draws Sara a step closer by the hand and rests his other hand lightly at her waist over the dress, exactly where a hand goes in a slow dance. Sara is stiff: shoulders raised, her free hand hovering uncertainly over his arm before settling on it, her eyes on his collar, a nervous half smile. They begin to sway very slowly to a slow song. In the background Josh watches from the table with his chin on his hand, smiling, and lifts two fingers from his cheek in a small encouraging wave. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

**2 · Il conto dei passi (≈7 s)**
```
Starting from the supplied first frame. They sway in a slow dance, Paul leading with small easy steps and saying something quiet that makes the corner of his mouth lift. Sara is still too stiff, counting the steps under her breath, her lips moving, her shoulders still a little high, her eyes down at their feet, then up at him, then away. Paul does not hold her too close, he keeps exactly the distance the song would. In the background Josh sits with his chin on his hand, relaxed and smiling. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

**3 · Il passo sbagliato, Sara ride (≈7 s)**
```
Starting from the supplied first frame. Sara steps the wrong way and her shoe lands on Paul's foot; they stop for a beat, her mouth drops open in surprise, then she bursts out laughing, one hand flying to her mouth, her head tipping back, her whole body loosening, her shoulders dropping. Paul laughs with her, shaking his head, his hand still at her waist over the dress. The laughter is real and warm. In the background Josh laughs too, his chin sliding off his hand. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

**4 · Si lascia guidare (≈7 s)**
```
Starting from the supplied first frame. The laughter fades into a smile. Sara lets go of the tension and lets Paul lead: her hand settles on his shoulder, her steps follow his, easy and smooth. They turn slowly together in the candlelight, close but not pressed together, Paul's hand at her waist over the dress and not higher, her eyes meeting his and staying there, a soft, flushed, amazed smile. The camera drifts very slowly round them. In the background Josh watches with his chin on his hand, smiling. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

**5 · Mezzo giro sotto il braccio (≈7 s)**
```
Starting from the supplied first frame. Paul raises his arm and, still holding her hand, turns Sara a half-turn under it. Sara spins lightly with a little gasp and a delighted laugh, her wavy hair swinging, the hem of her knee-length wine-red dress flaring gently, then she comes back into his hold, catching his hand, breathless and smiling. Paul's other hand returns to her waist over the dress. In the background Josh watches, chin on hand, a warm smile. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

**6 · Lo sguardo verso Josh, fermo finale (≈7 s)**
```
Starting from the supplied first frame. Sara and Paul dance slowly in a close, easy hold, her cheek almost at his shoulder, her eyes half closed, a soft smile, completely absorbed in the song. Over her shoulder, for one brief instant, Paul lifts his eyes and looks across the room at Josh, who is sitting at the table with his chin on his hand, smiling and watching; Josh does not move. Paul's gaze comes back down to Sara. In the last second the movement slows and settles into a steady, sharp, well-composed frame with Sara and Paul in the foreground and Josh clear in the background on the right. No fade to black at the end. Keep the soft watercolor and graphite pencil look of the first frame. Same faces, hair, clothes and room throughout. Slow, natural movement, the camera static or drifting very slowly. No cuts, no text, no subtitles, no sound. Only three people in the whole shot, Josh always visible in the background on the right.
```

## Da controllare in ogni spezzone
Sara sorride/ride (mai costretta); le mani di Paul **non salgono sopra la vita** e l'abito resta opaco e al ginocchio; Josh magro (F3), visibile in fondo e con il mento sulla mano; chignon e barba di Paul stabili, orologio al polso sinistro; nessuna deriva dei volti, dei capelli (ramati mossi) o dei vestiti; **mani e braccia** (difetto visto nel V-D2); nessun testo, nessuna persona in più; l'ultimo spezzone finisce su un fotogramma nitido, senza dissolvenza.

## Dopo i sei spezzoni (lo faccio io)
1. Montaggio con `ffmpeg` in `game/images/video/ep3/d39_v_paul_ballo.webm` (1280×720, 24 fps, senza audio, circa 43 s).
2. Estrazione dell'ultimo fotogramma nitido in `game/images/cg/ep3/d39_v_paul_ballo_fine.webp` (CG 18).
3. Controlli: `ffprobe` su durata e formato; test Ren'Py non eseguibili qui (manca l'SDK), li segnalo. Nessuna modifica narrativa, quindi ledger e canone invariati.
4. Aggiornamento di questo file e del progressivo del 39 con l'esito del V-P1 e della CG 18, poi commit e push.

## Esiti

### 0 · fotogramma di partenza `d39_v_paul_ballo_inizio.webp` ✅ (18/12)
Salvato in `game/images/cg/ep3/d39_v_paul_ballo_inizio.webp` (1672×941); non è chiamato dal codice, serve solo come primo fotogramma dello spezzone 1. Controllo: Blue Hour (finestroni blu, scaffali di bottiglie con candele, mattoni con edera, tavolini, pavimento di legno lucido); Sara in piedi sul pavimento libero, abito vino al ginocchio con maniche lunghe e scollo rotondo alto, spalle appena alzate, sorriso incerto e arrossato, mano nella mano di Paul; Paul con chignon, barba piena, camicia bianca arrotolata aperta sul petto, orologio d'acciaio al polso sinistro, mano destra alzata a tenere la sua, l'altra aperta lungo il fianco, mezzo sorriso, occhi su di lei; Josh in fondo a destra, seduto sulla panca al tavolino con candela, bottiglia, due calici e pane, magro, occhiali, camicia verde salvia, mento sulla mano, sorride (F3 ok); tre persone, nessun altro cliente; nessun testo; il seno vestito, nessuna descrizione nuova (A4). Note minori, accettate: Sara guarda Paul e non il tavolo; Paul è molto più alto e massiccio di Josh (come da canone «spalle larghe», 183 cm); sul tavolo ci sono due calici invece di tre.
