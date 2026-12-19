# Giorno 39 · bivio della chat con Daniel (13:00) · bozza del 19/12/2026

**Stato: struttura approvata da Jody nel Q&A del 19/12; dialoghi in bozza, da approvare prima di scrivere il codice.** Solo con `ep3_d38_daniel_tocco` (tappa 6b). Nessuna deroga al vademecum (D3: Daniel in controllo; A4: nessuna descrizione nuova del seno; regole di lavoro §7: Sara è consenziente, sorride, si gode la cosa).

## Decisioni (Jody, 19/12)
1. **Bivio libero** alle 13:00 per chi ha la 6b: «Send it.» / «Delete it.». Se cancella, resta la scena di oggi, parola per parola.
2. **Se la manda:** `ep3_d39_frase_daniel_mandata`, **Corruption +1** e **Interest Daniel +1**. Daniel **richiama subito**.
3. **Seconda scelta alla chiamata:** rispondere (in bagno) o lasciar suonare.
   - **Rispondere:** telefonata complice e sexy, Sara si eccita; **Corruption +1 in più** (+2 in totale). Flag `ep3_d39_daniel_chiamata_risposta`.
   - **Lasciar suonare:** arriva subito un messaggio asciutto di Daniel; resta +1/+1.
4. **Nessuna eco più tardi:** la scelta si esaurisce nella scena delle 13:00.
5. **Immagine:** usa la CG già fatta `d39_d3_chat` (la frase non inviata, il pollice sul tasto) nel momento del bivio. La telefonata in bagno non ha una CG nuova, salvo diversa decisione di Jody.

## Testo (bozza)

### Fino al bivio (come oggi)
- n "At lunch she opens the chat with Daniel. His last message is still at the bottom, from the corner of her street."
- n "{i}Eleanor wants your number. I said she'd have to ask you. DR{/i}"
- n "She types {i}I can still feel your hands.{/i}"
- n "Her thumb hovers over the arrow."
- **menu:** «Send it.» / «Delete it.»

### «Delete it.» (invariato)
- n "She reads it. She deletes it one letter at a time, slowly, like taking off a ring."
- sp "Not because it isn't true. Because he'd like reading it too much, and I'd like him liking it, and then where would I be."
- n "He doesn't write either. She checks twice more before two o'clock, and is annoyed with herself both times."
- sp "{i}Next time, Sara, I don't want you looking at the clock.{/i} I keep hearing it. He's already decided what next time is. I keep not saying no."

### «Send it.»
- n "She sends it before she can improve it."
- n "Two ticks. Before she has put the phone down on the desk, it's ringing. {i}Daniel.{/i}"
- sp "He's ringing. At lunch. In a newsroom with glass walls."
- **menu:** «Take it to the ladies'.» / «Let it ring.»

#### «Take it to the ladies'.» (Corruption +1 in più)
- n "She's inside with the tap running and the door locked before the fourth ring. She answers on the fifth, so as not to seem eager."
- s "Hello."
- d "Say it again."
- s "Daniel, I'm at work."
- d "I know where you are. Say it."
- s "...I can still feel your hands."
- d "Where?"
- n "She doesn't answer. She doesn't need to. The mirror over the basin answers for her: pink to the collar, and smiling like a fool."
- d "I thought so. Is the door locked?"
- s "Yes."
- d "Good. Lean against it."
- n "She leans against it. The tiles are cold through the thin mustard top. It doesn't help."
- d "I've been thinking about it since the corner of your street. About how you went quiet, and then you didn't."
- s "You said that you didn't want me looking at the clock."
- d "And have you?"
- s "...Twice."
- d "Only twice? Then I wasn't clear enough."
- n "His voice is low, unhurried, entirely sure of itself. It does something to the back of her knees that has nothing to do with the cold."
- d "Tell me what you'd do, if I were there now. Not what I'd do. What you'd do."
- s "I'd... I'd tell you to be careful. There's a cleaner on this floor."
- d "You'd tell me to be careful."
- s "And then I'd stop telling you anything."
- n "He laughs, quietly, the way a man laughs when he's been given exactly what he wanted and isn't going to say so."
- d "Go and eat something, Sara. And keep your free hand where it is."
- s "It's on the sink."
- d "Then leave it on the sink. For now."
- n "He hangs up first. She stays where she is, against the door, until the tap runs cold over her wrists."
- sp "I'm twenty-seven, I'm in a toilet, and I'm hot all over. And nobody in this building has the faintest idea."
- n "She looks at herself in the mirror. She's still smiling. She doesn't try to stop."
- *(flag `ep3_d39_daniel_chiamata_risposta`; Corruption +1)*

#### «Let it ring.»
- n "It rings six times. She watches the name on the screen go dark."
- n "A second later: {i}As you like. I heard it ring out. It sounded like someone sitting on her hands. DR{/i}"
- sp "Sitting on my hands. He isn't wrong. He's never wrong. That's the worst of it."
- n "She puts the phone face down on the desk and picks up a letter about the bins. She reads the first line four times."

### Chiusura comune (dopo uno dei tre rami, prima di `via_cg`)
- «Delete it.»: invariata («She checks twice more…»).
- «Send it.»: nessuna riga in più, la scena finisce qui.

## Effetti riassunti
| Percorso | Corruption | Interest Daniel | Flag |
|---|---|---|---|
| Delete it | 0 | 0 | nessuno |
| Send it + Let it ring | +1 | +1 | `ep3_d39_frase_daniel_mandata` |
| Send it + Take it to the ladies' | +2 | +1 | `ep3_d39_frase_daniel_mandata`, `ep3_d39_daniel_chiamata_risposta` |

## Da fare dopo l'approvazione
Codice in `game/episodio3/ep3_giorno39.rpy` (`ep3_d39_chat_daniel`); ramo di test nuovo in `game/test/test_giorno39.rpy` (i tre percorsi); ledger e `decisioni.md`; controlli Continuity Engine; `tools/test.sh giorno39` su Jodypad. Se la chat di Daniel nella sera del 39 deve riconoscere il messaggio, serve una decisione nuova (oggi: nessuna eco).
