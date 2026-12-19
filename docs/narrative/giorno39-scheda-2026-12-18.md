# Giorno 39 · giovedì · «Track Nine» · scheda (18/12/2026)

**Codice scritto il 18/12** (`game/episodio3/ep3_giorno39.rpy`, 202 battute; test scritto, non eseguito). CG nuove oltre l'elenco minimo, per non lasciare testo sul nero: `d39_m0_biglietto` (biglietto di Josh), `d39_d2b_spillatrice`, `d39_r0_posta`, `d39_p0_preparazione`, `d39_v_paul_ballo_fine` (ultimo fotogramma di V-P1).

**Stato: Q&A di Jody completato il 18/12 (nove domande). Battute, titolo, abiti, nome del locale, telefonate, posta dei lettori ed elenco CG approvati da Jody in blocco il 18/12, scritti da Claude, a una condizione: se Sara si è fatta toccare il seno da Daniel (tappa 6b), quel fatto è centrale nella giornata e non va addolcito (§1 bis). Se la scrittura lo addolcisce, Jody preferisce scrivere a mano quelle righe.**

**Regola 0:** nessuna deroga al vademecum proposta. Punti sorvegliati:
- **A2** (Sara ama gli animali: è una delle affinità che Paul recita), **A3** (la scrittura è il cuore della seconda affinità), **A4** (Paul guarda Sara, ma nessuna descrizione nuova del seno; lo sguardo resta di tono. Nel filo della 6b si nomina senza giri di parole che le mani di Daniel erano sul suo seno, da sopra il top, e che lei lo ha lasciato fare, senza descrivere come è fatto il seno).
- **F1/F3 e visione §8** (Josh 27 anni, mingherlino, occhiali; si sminuisce davanti a Paul su segnale, senza sentenza della voce narrante e senza nuova biografia: niente lavoro, niente famiglia, solo il D&D e l'infanzia con Sara, già canonici).
- **F2** (non coinvolto: Daniel non compare il 39).
- **Visione §3, §4, §11** (il colpo di fulmine è autentico dal punto di vista di Sara, involontario, e **non** equivale a scegliere un tradimento; i pensieri distinguono emozione e volontà; nessun pensiero di Sara rivela il patto).
- **Regole di lavoro §7** (nessuna parte intima: il 39 non ha baci né contatti oltre il ballo e il saluto).

**Deroghe a decisioni precedenti:** nessuna. **Una precisazione da confermare:** la decisione del 14/12 dice che Josh «inscena un incontro apparentemente casuale», quella del 15/12 che «Sara e Paul escono insieme di persona». Le leggo insieme: è un'uscita di coppia Sara–Josh in cui Paul compare «per caso»; Sara e Paul passano del tempo da soli solo quando Josh si allontana. **Confermato da Jody il 18/12.**

**Abiti:** giorno, maglioncino grigio largo e pantaloni da lavoro (non gli abiti del 37–38); **dopo la tappa 6b** (`ep3_d38_daniel_tocco`) Sara mette il **top a portafoglio scollato** che tiene per i giorni in cui si sente bene: non si vergogna del suo seno (Jody, 18/12); lo sceglie pensando a Daniel; da Howard la divisa del modulo; sera, **abito color vino a maniche lunghe, al ginocchio**, nuovo. Non blu: il blu notte è l'abito della villa di Daniel nel brief del 38. Chi si sveglia da Howard o da Joanie passa da casa a cambiarsi (scena della lasagna già scritta, oppure la riga del biglietto per Joanie, §1).

Nel codice ogni «Josh» detto da Paul o da altri diventa `[nome_compagno]` (controllo del Continuity Engine).

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `p` **Paul** (nuovo `Character`), `ho` Howard, `ch` Joanie, `rs` retroscena.

---

## 0. Dove siamo

**Giovedì 39** ((39−1) % 7 = 3 → giovedì). Niente D&D (è il mercoledì). Niente palestra (è il venerdì 40).

### Paul (Q&A del 18/12)
- **33 anni, ex atleta e imprenditore** (Jody, 18/12).
- **Approvato (Jody, 18/12):** ex tennista professionista: sei anni nel circuito, mai fra i primi; un infortunio alla spalla a 27 anni. Oggi possiede una piccola catena di circoli di tennis e padel in città. Ex atleta individuale, non allenatore: non pesta il terreno di Simon (la palestra, il personal training), e il tennis gli dà un mondo di soci, tornei di beneficenza e cene che spiega il benessere e la posizione sociale.
- **Approvato (18/12):** cognome **Kerrigan** (nessuna collisione nel repository). Altezza 183 cm (sotto Simon, 184, come prestanza: «appena sotto Simon»). Niente data di nascita, per non toccare lo zodiaco dei dodici.
- **Aspetto per la scheda attore (approvato 18/12; aggiornato 18/12 sulla figura generata da Jody, `riferimenti/attori/paul_acquerello_riferimento.webp`, che sostituisce «capelli scuri corti, un filo di barba curata»):** capelli castano ramato mossi, raccolti in uno chignon morbido, barba piena color rame tenuta curata, occhi verdi, lentiggini leggere, abbronzatura da campo, spalle larghe, camicia bianca con le maniche arrotolate, giacca blu sulla spalliera, un orologio d'acciaio sottile (serve al codice).

### Ereditato dal 38 (flag letti)
| Flag / valore | Da dove | Cosa cambia il 39 |
|---|---|---|
| `paul_abilitato` | 33 | **unico** interruttore della sera: con il flag l'uscita con Paul (§6), senza il romanzo e la presentazione del 45 (§7). Nessuna soglia di Interest, Corruption o Suspicion |
| `ep3_d38_notte_howard` | 38 | al posto della colazione `howard_prima_notte_risveglio` (già scritto, 6:45, Suspicion +0) |
| `ep3_d38_notte_joanie` | 38 | al posto della colazione `joanie_risveglio` (già scritto, 7:10) |
| `ep3_d38_daniel_tocco` (tappa 6b) | 38 | il 38 è finito allo specchio. **Tema centrale del 39** (Jody, 18/12): il filo del §1 bis attraversa armadio, autobus, redazione, telefono, Howard, il wine bar o il romanzo, e il letto |
| `ep3_d31_canzone_alza` / `ep3_d31_canzone_ascolta` | 31, auto di Daniel | chi ha vissuto la canzone con Daniel riconosce che è la seconda volta (§6.4) |
| `inchiesta_dawn_cerchio`, `inchiesta_fiori_lampione`, `inchiesta_serratura_nadia` | 38 | stato del bacino (§2) |
| `howard_prossima_faccenda` | 37 | la rotazione riprende dalla n. 12 (il 38 non dà faccende) |

### Consegnato al 40–45
| Verso | Cosa passa dal 39 |
|---|---|
| **40, chat con Paul** | il numero scambiato al wine bar (`ep3_d39_paul_numero`); il soprammobile identico resta per il 40, **non** anticipato qui |
| **41, Darius** | le incongruenze notate da Sara (`ep3_d39_paul_dubbi`, da 0 a 3): al 41 cambiano **solo i pensieri di Sara** mentre legge la chat di Darius, nessun punto né effetto sulla scelta (Jody, 18/12) |
| **41, invito al 45** | Paul candidato solo con `ep3_d39_paul_numero`; Interest Paul per la soglia ancora da fissare |
| **42, terme e montaggio** | Interest Paul e la serata del 39 decidono il ramo Paul secondo la scelta su Darius del 41 |
| **45, presentazione** | chi non ha Paul ne ha notizia online (§7); chi ha Paul la sente da Josh al wine bar (§6.6) |

---

## Punteggi della giornata

Nuovo percorso **`paul`**, Interest **visibile dal 39** come gli altri (Jody, 18/12). Riparto approvato il 18/12, con ballo +5 e romanzo +4 per arrivare al massimo di 25.

| Momento | Scelta | Effetto |
|---|---|---|
| Inchiesta | una sessione (qualunque azione) | Confidence +1 (regola in vigore) |
| Howard, faccenda ordinaria | secondo il modulo | come negli altri giorni |
| Wine bar, Paul si volta | automatico | Paul +3 |
| Presentazioni | automatico | Paul +2 |
| Il cane del rifugio (A2) | automatico | Paul +2 |
| «Get us a bottle of the red.» | ridere / alzare un sopracciglio | Paul +2 / Paul +1 |
| Incongruenza 1, 2, 3 | farla notare / lasciar correre | `ep3_d39_paul_dubbi` +1 / niente; **nessun punto** |
| Da soli 1, la scrittura (A3) | raccontargli del romanzo / restare sul vago | Paul +4 / Paul +1 |
| Carbonara | automatico | Paul +2 |
| La canzone, ballo (video V-P1) | ballare / restare al tavolo | Paul +5 e Corruption +1 / Paul +1 |
| Da soli 2, la presentazione e i numeri | automatico | Paul +2, `ep3_d39_paul_numero` |
| Saluto in strada | automatico | Paul +3 |
| **Totale** | | **minimo 17 (tutto automatico), massimo 25** |

Nessuna Suspicion e nessun punto a Josh in tutta la giornata. **Unica Corruption: +1 se Sara sceglie di ballare con Paul** (Jody, 18/12). È una scelta, non l'attrazione automatica esclusa dalla decisione del 14/12.

---

## 1. Mattina · 7:30

### Risvegli fuori casa
- `ep3_d38_notte_howard` → `howard_prima_notte_risveglio` (già scritto: finisce in cucina con Josh e la lasagna fredda).
- `ep3_d38_notte_joanie` → `joanie_risveglio` (già scritto), poi il passaggio da casa:
  - n "She stops at home for a clean jumper. [nome_compagno] has already gone. There's a note propped against the kettle in his small square capitals."
  - *(con `paul_abilitato`)* n "{i}THURSDAY. DON'T MAKE PLANS. x{/i}"
  - *(senza)* n "{i}MILK. x{/i}"

### Colazione con Josh (chi ha dormito a casa)
- n "Thursday. [nome_compagno] is up before her, which has happened perhaps four times since they've lived together."
- *(con `ep3_d38_daniel_tocco`, il filo della tappa 6b: vedi anche §1 bis)*
  - sp "{i}You want my breasts? Take them.{/i} I thought it, in those words. And then he did. It's the first thing in my head, before the kettle."
  - n "Last night, on a low sofa with one lamp on, Daniel's hands came up her sides while the record played, and closed over her breasts, over the green lace. She didn't move them away."
  - sp "Four times I could have said it felt wrong. Four times I let him. Nobody tricked me. I just stopped holding on."
  - n "[nome_compagno] comes up behind her at the counter and kisses the top of her head. His arm goes round her, under hers, the way it has every morning for years."
  - n "His hand rests flat against her ribs. An inch below where Daniel's were."
  - sp "His hands know them. He's held them a thousand times, half asleep, the way you hold something that's always been yours."
  - sp "Last night another man held them as if they were becoming his. The first man who wasn't my boyfriend. Ever."
  - sp "I keep looking for the guilt, the way you pat your pockets for your keys. It isn't there. There's only that feeling. His."
- *(con `paul_abilitato`)*
  - c "Don't make plans tonight."
  - s "Why? What have you done?"
  - c "Nothing. I'm taking you out. Drinks. There's a place with a band."
  - s "A band. You."
  - c "I can be a man who goes to places with bands."
  - sp "He's buttered my toast. Both slices. Right to the edges."
- *(senza `paul_abilitato`)*
  - c "I'm late. Are you in tonight?"
  - s "With the book. If it lets me."
  - c "It always lets you in the end."

### Il messaggio di Josh per chi si è svegliato fuori casa (con `paul_abilitato`)
Breve sessione del telefono alle 12:30, nessuna scelta.
- c "Drinks tonight. Just us. There's a place with a band. My treat. Don't argue"
- s "Who are you and what have you done with him?"
- c "Half eight. Wear the red one"

## 1 bis. Il filo della tappa 6b (solo con `ep3_d38_daniel_tocco`)

Jody, 18/12: **se Sara si è fatta toccare il seno da Daniel, è il tema centrale del 39 e non va addolcito.** Il fatto si nomina per quello che è («his hands on my breasts», «I let him»): **è Daniel che le prende, da sopra il top di pizzo, mai a nudo; Sara non lo guida, si arrende e non lo ferma** (Jody, 18/12, in linea con V-D2 rifatto), nei pensieri di Sara, a ogni passaggio della giornata. **Premessa corretta da Jody (18/12):** Sara è fidanzata, il seno lo tocca anche Josh e lei a volte va in giro scollata: **non si vergogna del suo seno**. La novità è un'altra: **è la prima volta che la tocca un uomo che non è il suo compagno**. Daniel è speciale per lei; sa che è un seduttore, ma vuole vivere il flusso senza chiedersi se è giusto o sbagliato, e il modo in cui la tocca glielo conferma. **Solo piacere, nessuna colpa, nessun senso di errore:** sente che quei seni a poco a poco diventano di Daniel. Questa sensazione precisa è il filo del 39. **A4:** si nomina il gesto e cosa ha sentito Sara; nessuna descrizione nuova di come è fatto il seno. Nessun punto aggiuntivo: la 6b ha già dato Corruption +5 e Confidence +2.

### L'armadio · 8:00
- n "She takes out the wrap top with the deep neckline, the one she keeps for days when she feels good. She's never been shy of it. Today she holds it up a second longer than usual."
- sp "I'm dressing them for him. He isn't even going to see me today, and I'm dressing them for Daniel."
- sp "Last night, under his hands, it felt as if they were stopping being mine. A little more with every second. This morning the feeling's still there. I don't want it to go."

### L'autobus · 8:40
- n "On the bus a man in a good coat looks at her neckline, then at the window, then at her neckline again. Men have always looked. She's never minded much."
- sp "Look all you like. They aren't yours. This morning they aren't even all mine."
- sp "Daniel Blake had them in his hands last night, and I let him, and nobody on this bus will ever know."
- n "She looks out of the window, and has to bite the inside of her cheek not to smile."

### In redazione · 9:00 (prima della sessione o della posta)
- n "Somebody from Sport stops by her desk to borrow a stapler and talks to her neckline for the whole of the sentence."
- n "She lets him. She smiles at him, quite kindly, the way you'd smile at a man admiring a car that's already been sold."
- sp "Spoken for. And not by the person everybody would think."
- n "He forgets the stapler."

### Il telefono · 13:00
> **Modificato il 19/12 (Jody):** la scena ha ora un bivio «Send it. / Delete it.» e, se la manda, la telefonata di Daniel con quattro bivi interni. Testo e effetti: [giorno39-bivio-chat-daniel-2026-12-19.md](giorno39-bivio-chat-daniel-2026-12-19.md). Le righe qui sotto sono il ramo «Delete it.», invariato.
- n "At lunch she opens the chat with Daniel. His last message is still at the bottom, from the corner of her street."
- *(la riga della notte del 38)* "Eleanor wants your number. I said she'd have to ask you. DR"
- n "She types {i}I can still feel your hands.{/i}"
- n "She reads it. She deletes it one letter at a time, slowly, like taking off a ring."
- sp "Not because it isn't true. Because he'd like reading it too much, and I'd like him liking it, and then where would I be."
- n "He doesn't write either. She checks twice more before two o'clock, and is annoyed with herself both times."
- sp "{i}Next time, Sara, I don't want you looking at the clock.{/i} I keep hearing it. He's already decided what next time is. I keep not saying no."

### Con Howard · faccenda (se c'è)
- *(una riga, al momento del lavoro chinata)* sp "Howard looks the way he always looks when I bend over. Let him look. He's looking at something that belongs to somebody else now, a little."

## 2. Redazione · 9:00

### Con l'inchiesta: la sessione (una sola azione)
- **Risolutiva:** resta la regola in vigore (la prima mancante). **Approvato (Jody, 18/12):** il 39 **non** ha una nuova risolutiva: la cronologia del 18/12 rimanda ai giorni 43–56 il consolidamento di Dawn e del cerchio nero, e il segretario ricomincia solo il lunedì 43. Chi ha fatto tutto trova solo secondarie.
- **Bacino delle secondarie (TODO del 17/12, da implementare in questo lotto):**
  1. sempre **due** secondarie non consumate offerte insieme alla risolutiva, a qualunque casella, anche per chi non ha mai scelto l'archivio;
  2. quando le secondarie narrative non bastano, **riserva delle 144 telefonate** (12 destinatari × 12 domande), selezione procedurale senza ripetizione, ID stabile consumato una volta, dopo circa **dieci** sessioni consecutive senza progressi;
  3. un'introduzione comune (Sara al telefono, una sola CG del volto) e la risposta scritta della coppia; **nessun** indizio nuovo, nessuna conferma;
  4. filtro di canone: escludere le coppie in conflitto con piste già scritte (esempi da verificare: L01-Q02 se Sara ha già la versione ufficiale del commissariato; L03 se Sara ha già fatto l'albergo/Gaston). **Le 144 risposte vanno verificate una per una prima di attivarle**: lo faccio nel lotto e ti porto l'elenco delle coppie escluse;
  5. verifica retroattiva dal 23 al 42 col simulatore, compreso il giocatore che sceglie sempre una secondaria e non prende mai il primo indizio.
- **Introduzione comune della telefonata:**
  - n "Sara takes the phone to the far end of the desk, where the cord just reaches, and dials a number she found in the directory."
  - sp "One more door. Most of them don't open. You knock anyway."
  - *(domanda di Sara, poi la risposta della matrice)*
  - n "She thanks them. She means it about half."
  - sp "Nothing. Nothing is something. It's one fewer place she isn't."

### Senza inchiesta: la posta dei lettori
- n "Barbara has given her the letters page. Forty envelopes, three of them about the bins."
- sp "Somebody's cat has learnt to ring the doorbell. That's going in. I don't care what Barbara says."
- n "She puts it at the top. Barbara, reading the proofs, doesn't move it."

## 3. Lavoro · prima di pranzo
**Approvato (Jody, 18/12):** per la **stagista** i moduli come al 38 (`barbara_convocazione`, `barbara_gattina`, `barbara_fine_turno`). **Niente terrazzino** il 39, come il 37: nessuna pausa, nessuno step del fumo, contatore e `bimbo` invariati.

## 4. Pomeriggio · Howard, 17:30
Faccende secondo `howard_faccende_dopo_lavoro`, rotazione dalla n. 12, requisiti e tenute del modulo; distinte da visite e serate (decisione 14/12).
- **Approvato (Jody, 18/12):** a chi ha dormito da lui il 38 Howard **non** chiede faccende il 39 (la notte vale come visita della settimana), con una sola riga sul pianerottolo:
  - ho "Not today. Today you rest. Go on."
  - n "He shuts the door before she can argue. Through it, she can hear him whistling."
- Con `paul_abilitato` la faccenda resta possibile: Sara rientra alle 19:00 circa, l'uscita è alle 20:30.

## 5. Sera, preparazione (con `paul_abilitato`) · 19:30
- n "The wine-red dress has been at the back of the wardrobe since a wedding she didn't enjoy. It deserves a better evening."
- n "[nome_compagno] puts on a clean shirt and then, after some thought, a different clean shirt."
- s "Since when do you change your shirt twice?"
- c "Since tonight. Come on. We'll be late."
- sp "Late for what? It's a bar."

## 6. Sera · il wine bar «Blue Hour» · 20:30
Wine bar piccolo, mattoni, candele nelle bottiglie, un trio sul palco (pianoforte, contrabbasso, una cantante). **Non** è il locale del jazz di Daniel (18), né il pub del biliardo di Jacob, né la libreria di Darius.

### Il codice (Q&A del 18/12; verità riservata, mai spiegata)
- **Orologio girato sul polso, quadrante verso l'interno** = «lasciaci soli». Josh trova un pretesto entro poche battute. **Due volte** (§6.3 e §6.5).
- **Due colpetti col dito sul bordo del bicchiere** = «sminuisciti». Josh fa una battuta contro se stesso. **Tre volte** (§6.2, §6.4, §6.6).
- Regia: il gesto e la reazione di Josh stanno in **due battute consecutive di narrazione o dialogo**, senza commento. Sara non li collega mai; i suoi pensieri non lo fanno.

### 6.1 L'incontro «casuale»
- *(CG: il locale dall'ingresso, il trio sul palco, Paul di spalle al bancone)*
- n "The band is three people and a piano that has seen things. The singer has her eyes shut. Nobody is talking very loudly."
- s "This is nice. This is actually nice. Who told you about this place?"
- c "Nobody. I just— oh. No way."
- n "A man at the bar turns round."
- *(CG: Paul si volta dal bancone, mezzo sorriso, il bicchiere in mano)*
- n "It's not that he's handsome, although he is. It's that he turns round as if he'd known exactly when to."
- sp "Oh."
- sp "Oh, that's— no. That's just a face. Faces happen."
- c "Paul! Fancy seeing you here."
- p "Josh. Look at you, out after nine." *(il nome è `[nome_compagno]` nel codice)*
- n "He shakes [nome_compagno]'s hand and pats his shoulder, the way you'd pat a car you used to own."
- p "And you're Sara."
- s "I'm Sara."
- p "He said you were pretty. He undersold it. He undersells everything."
- sp "Say something normal. Say literally anything normal."
- s "And you're— Paul. Hi."
- n "His hand is warm and dry and he holds hers exactly one second too long, which she notices, which annoys her, which she also notices."
- *(con `ep3_d38_daniel_tocco`)* sp "It's a handshake. Last night a man's hands were on my breasts, and my arms went slack, and I didn't stop him. And this is a handshake, and my face is hot."
- *(con `ep3_d38_daniel_tocco`)* sp "Maybe that's what last night did. It took the lid off something, and now everything gets in."
- automatico: Paul +3, poi Paul +2.

### 6.2 Al tavolo · l'amicizia (incongruenze 1–2)
- c "Join us. Go on. We've got a table."
- p "If Sara doesn't mind."
- s "Sara doesn't mind."
- *(CG: il tavolino, Josh e Sara da un lato, Paul dall'altro con la giacca sulla spalliera)*
- s "So how do you two know each other?"
- p "Tennis." / c "Five-a-side." *(nello stesso momento)*
- n "They look at each other. Paul laughs first."
- p "Both. He was useless at both. I kept him around for morale."
- **Incongruenza 1** — menu, sp "[nome_compagno] has never held a racket in his life. I'd know. I was there for all of it."
  - **«Since when do you play tennis?»** → `ep3_d39_paul_dubbi` +1
    - s "Since when do you play tennis?"
    - c "I didn't play. I kept score. For a season."
    - p "Badly."
    - c "Badly."
  - **Let it go.** → nessun effetto
    - sp "Boys. They meet in places. They never remember which."
- n "Paul taps the rim of his glass twice with one finger, thinking."
- c "Honestly, he's being kind. I was the one they picked last. Even after the kid with the cast."
- n "Paul laughs, and so does Sara, before she's decided whether she ought to."
- **Incongruenza 2** — s "It's funny. I've known him since we were kids, and I've never once heard your name."
  - p "He keeps me in a drawer. I'm his bad influence."
  - menu, sp "Since we were kids. Every friend he's ever had, I've met their mother."
    - **«Which drawer? I've been through all of them.»** → `ep3_d39_paul_dubbi` +1
      - s "Which drawer? I've been through all of them."
      - c "The top one. Under the socks. Where I keep my secrets."
      - n "He says it so easily that it's obviously a joke."
    - **Let it go.** → nessun effetto
      - sp "Everyone has a friend from somewhere else. Even [nome_compagno]."

### 6.2 bis Il cane del rifugio (A2) · automatico, Paul +2
- p "Sorry. I have to show you this, it's a condition." *(il telefono: la foto di un cane)*
- *(CG: il telefono di Paul sul tavolo, la foto di un vecchio cane spelacchiato su un divano chiaro)*
- p "Biscuit. Eleven years old, one ear, from the shelter on the ring road. Nobody wanted him. He's ruined my sofa. Best thing I ever did."
- s "The shelter on the ring road? I used to walk dogs there on Sundays."
- p "No. Really?"
- sp "Really. And now I'm thinking about a one-eared dog on a ruined sofa, and smiling at a man I met ten minutes ago."

### 6.3 La birra · il primo allontanamento
- p "Josh. Be a hero. Get us a bottle of the red. The Rioja, not the other one."
- n "[nome_compagno] is on his feet before the sentence ends."
- c "The Rioja. Got it."
- menu, sp "He just sent him to the bar like a waiter. And he went like one."
  - **Laugh.** Paul +2
    - n "It's so shameless that it's funny. She laughs into her hand."
    - p "He loves it. Look at him. Happiest man in the room."
  - **Raise an eyebrow.** Paul +1
    - s "Do you always talk to him like that?"
    - p "Only when he deserves it. Which is always."
    - sp "I should mind more than I do."
- n "Paul turns the watch on his wrist, face in, the way some men do when they're thinking about time."
- n "At the bar, [nome_compagno] takes out his phone, looks at it, and holds up one finger to her. {i}Sorry. Mark.{/i} He goes out on to the street with it to his ear."

### 6.4 Soli, la prima volta · la scrittura (A3)
- p "So. He says you write."
- s "He says that to everyone. I work at a newspaper. I write about bins."
- p "That's not what he said. He said you've got a novel in a drawer and you don't let anyone read it."
- sp "He tells people that? He's never said it to me like it mattered."
- menu, sp "He's looking at me as if it's the most interesting thing anyone's told him this year."
  - **Tell him about the novel.** Paul +4
    - s "It's not in a drawer. It's in about four drawers. It's about a woman who— it's hard to say what it's about without it sounding stupid."
    - p "Try. I'll tell you if it sounds stupid."
    - n "She tries. He doesn't tell her it sounds stupid. He asks what the woman does next, and Sara realises she's never been asked that by anybody who wasn't being polite."
  - **Keep it vague.** Paul +1
    - s "It's a thing I do. It's not a thing I talk about."
    - p "Fair. The good ones never do. I'll ask again when I've earned it."
    - sp "When he's earned it. As if there were going to be a when."
- **Carbonara** (automatico, Paul +2): il menu dei taglieri, Paul ordina per il tavolo; poi:
  - p "They do a carbonara here on Thursdays. Proper. No cream. I'd fight a man over cream."
  - s "So would I. I have. I nearly ended a friendship."
  - p "Then you're my kind of person."
  - sp "Twice. That's twice in ten minutes he's said something I'd have said."
- n "[nome_compagno] comes back with the bottle and three glasses held in one hand, like a man who's watched a lot of waiters and practised none of it."

### 6.5 La canzone e il ballo · video V-P1 (Q&A del 18/12)
**Incastro approvato da Jody il 18/12**: la canzone è **«Disturbing Perfection» di Patty Ivory**, traccia nove di *Life in Watercolor*, la canzone preferita di Sara (canone del 31: «Nobody likes this one… [nome_compagno] says it sounds like a dentist's waiting room»). Nel codice del 31 Daniel l'aveva saputa **da Josh** il 22: Paul la conosce allo stesso modo. Il giocatore attento può vedere che Josh è la fonte di entrambi; Sara no.
- n "Between songs Paul goes up to the piano and says something to the pianist, who nods, and laughs, and looks over at their table."
- n "A piano. Then the singer's voice, low and close, as if she'd pulled up a chair."
- sp "No."
- sp "Track nine. Nobody gets to track nine."
- *(con `ep3_d38_daniel_tocco`, al posto della riga successiva)* sp "Track nine. Last night it was playing on Daniel's record while his hands were on me. It finished while he was still holding them."
- *(con la 6b)* sp "I can feel it. Right there, under this dress. As if the song knew where to find them."
- *(con `ep3_d31_canzone_alza` o `ep3_d31_canzone_ascolta`, senza la 6b)* sp "Twice in a month. Two men in one month, and both of them know track nine."
- p "Sorry. I always ask for this one. Nobody ever knows it."
- s "I know it."
- n "Paul taps the rim of his glass twice."
- c "Don't look at me. It sounds like a dentist's waiting room. I can't dance anyway. I dance like a folding chair."
- p "Then somebody should. May I?" *(si alza, le porge la mano)*
- *(con `ep3_d38_daniel_tocco`)* sp "He asks. Daniel waited."
- menu, sp "[nome_compagno] is smiling. He's actually waving me on."
  - **Dance with Paul.** Paul +5, Corruption +1 → **video V-P1**
    - *(VIDEO V-P1: il ballo lento fra i tavolini; Sara prima rigida, poi ride per un passo sbagliato e si lascia guidare; mezzo giro sotto il braccio di Paul; in fondo all'inquadratura Josh al tavolo, il mento sulla mano, che guarda; Paul alza gli occhi verso Josh per un istante sopra la spalla di Sara)*
    - *(**Variante con Corruption >= 40**, deroga approvata da Jody il 18/12: video lungo `d39_v_paul_ballo_alto`, dopo il mezzo giro Sara si lascia andare e balla più sensuale davanti a Josh, Paul si trattiene; flag `ep3_d39_paul_ballo_audace`)*
    - *(con `ep3_d39_paul_ballo_audace`, dopo le due righe seguenti)* n "Somewhere in the second verse she stopped counting. Her hips found the beat before her head did, and she let them. Her hands went up into her hair, and she looked straight across the room at the man she came with, and he grinned."
    - *(idem)* sp "I wasn't dancing with Paul. I was dancing in front of him, in front of [nome_compagno]. There's a difference, and I just spent three minutes standing on it."
    - *(idem)* n "Paul never took more than he was given. His hands stayed where they landed, his eyes stayed on her, and it was the most deliberate restraint she has ever been on the receiving end of."
    - *(idem)* sp "He was waiting for me to cross the line by myself. Nobody has ever been that polite about it. I'd have preferred a hand an inch lower. I'm not sure I'd have stopped it."
    - n "He doesn't hold her too close. That's almost worse. He holds her exactly as close as the song does."
    - sp "I'm dancing with a stranger to my song, and my boyfriend is sitting over there looking pleased about it."
    - *(senza la 6b)* sp "It's a dance. People dance. My heart is going like it's been caught at something, and I haven't done anything."
    - *(con `ep3_d38_daniel_tocco`)* n "Paul's hand settles at her waist and stays there, exactly where a hand goes in a dance, and not an inch higher."
    - *(con la 6b)* sp "Twenty-four hours ago a man's hands went a lot higher than that, and I let them. Nobody in this room knows. Not Paul. Not [nome_compagno], smiling at us from the table."
    - *(con la 6b)* sp "He's dancing with a woman who's half somebody else's tonight, and he doesn't know it. Neither does [nome_compagno]. Only Daniel does."
  - **Stay at the table.** Paul +1
    - s "I'm all right here. I want to listen to it."
    - n "Paul sits back down without any fuss. All through the song she can feel him not looking at her."
    - sp "I wanted to say yes. That's the bit I didn't expect."
    - *(con `ep3_d38_daniel_tocco`)* sp "One man's hands are enough to think about this week. I can still feel exactly where they were."

### 6.6 Soli, la seconda volta · la presentazione e i numeri (incongruenza 3)
- n "Paul turns the watch on his wrist again."
- c "I'm going to settle up before the queue gets silly. Stay. Talk. Be nice to him, he's fragile."
- p "Devastated. Always."
- *(CG: Sara e Paul soli al tavolino, le candele, Josh lontano al bancone di spalle)*
- **Aggancio del 45** (Josh torna, decisione 14/12): Josh lo dice a entrambi.
  - c "Oh, Sara, did you see? Rebecca Grandeur is doing a reading on Wednesday. At Halden's."
  - s "What? This Wednesday? How did I miss that?"
  - c "You've had a lot on. I can't, I've got D&D."
  - p "Dungeons and what?"
  - **Incongruenza 3** — menu, sp "Every Wednesday for as long as I've known him. And his old friend has never heard of it."
    - **«Every Wednesday. You didn't know?»** → `ep3_d39_paul_dubbi` +1
      - s "Every Wednesday. For years. You didn't know?"
      - p "I knew he disappeared on Wednesdays. I thought it was a woman. I was proud of him."
      - c "It's a dragon, mostly."
    - **Let it go.** → nessun effetto
  - n "Paul taps the rim of his glass twice."
  - c "You two should go. Honestly. I'd only fall asleep. I fell asleep at the last one, didn't I?"
  - s "You did. During the questions."
  - p "I've read everything Rebecca Grandeur has written. I'd go with you. If you wanted."
  - s "I'll think about it."
  - sp "That's not a yes. I didn't say yes."
  - p "Then you'd better have my number. So you can think about it properly."
  - n "He holds out his hand for her phone. [nome_compagno] watches him type, and nods, as if it were the most normal thing in the world."
  - `ep3_d39_paul_numero`, automatico Paul +2. **Nessun appuntamento preso** (la scelta dell'accompagnatore è il 41).

### 6.7 Il saluto in strada · automatico, Paul +3
- *(CG: la strada bagnata davanti al locale, Paul che si volta una volta mentre si allontana, la giacca su una spalla)*
- p "Josh. Sara. Thank you for letting me gatecrash."
- n "He kisses her cheek, one side only. It's the kind of thing that means nothing in some countries."
- n "He walks off up the street. Halfway to the corner he turns round, once, as if he'd known exactly when to."
- sp "Don't look back. Don't— he looked back."

## 6 bis. A casa, a letto · 23:20 (con `paul_abilitato`)
- c "Well? He's all right, isn't he? Paul."
- s "He's all right."
- c "Just all right?"
- s "He sent you to the bar like a waiter."
- c "He does that. I don't mind. It's just Paul."
- sp "It's just Paul."
- *(con `ep3_d38_daniel_tocco`)* n "In the dark [nome_compagno] fits himself against her back. His hand finds her stomach, and in his sleep it drifts up, and stops at her ribs."
- *(con la 6b)* sp "There. Just there, and no further. Last night I didn't stop anybody. I didn't want to."
- *(con la 6b e il ballo)* sp "I love him. I let Daniel touch my breasts. I danced with a stranger in front of him, and he waved. I can't make those into one sentence."
- *(con la 6b, senza ballo)* sp "I love him. I let Daniel touch my breasts. Both of those are still true. I keep waiting for one of them to stop being."
- menu, sp "I can still feel the song in my shoulders. I didn't choose that. I don't have to choose anything." **[nessun punto, solo flag `ep3_d39_pensiero`]**
  - **«It was a nice evening. That's all it was.»** → "niente"
    - sp "A nice evening. A man who likes my song. It happens to people. It's allowed to happen."
  - **«I liked it. I'm allowed to like things.»** → "piaciuto"
    - sp "I liked being looked at like that. I liked being asked what happens next. Liking it isn't doing anything."
  - **«I'm glad [nome_compagno] was there.»** → "josh"
    - n "She finds his hand under the covers. He's already half asleep. He squeezes back anyway."
    - sp "He was there. He was right there the whole time."
- **Retroscena: nessuno.** La decisione del 14/12 vieta retroscena che svelino il patto; nemmeno uno ambiguo.
- Telefono: sessione a minuti 23:45–24:00 come le altre notti; **Paul non scrive il 39** (la chat comincia il 40).

## 7. Sera senza Paul · il romanzo e la presentazione (senza `paul_abilitato`)
- n "A quiet Thursday. [nome_compagno] has the television on low. Sara has the laptop and the novel."
- *(senza la 6b)* n "The novel is winning, for once."
- *(con `ep3_d38_daniel_tocco`)* n "Chapter six. The woman in it is supposed to be at a railway station. She keeps ending up on a low sofa, with a man's hands coming up her sides and her own hands gone slack."
- *(con la 6b)* sp "I can't write her doing anything else until I've written her doing that. And I can't write that with him on the sofa behind me."
- *(con la 6b)* n "She writes it anyway, in a document called {i}notes 2{/i}. Three lines. His hands coming up, closing over the lace, and hers not stopping them. She reads them back once and closes the file without saving, and then opens it again and saves it."
- *(variante secondo il romanzo: usare le sessioni effettive del romanzo, decisione 09/12)*
- n "She stops to look up a word and ends up, the way you do, on a bookshop's events page."
- sp "Rebecca Grandeur. Wednesday. Here. In this city. And I'd have missed it."
- s "[nome_compagno]. Rebecca Grandeur is doing a reading on Wednesday."
- c "That's the one you made me read on holiday."
- s "You read four pages."
- c "Four good pages. Wednesday, though. I've got D&D. I'm sorry. I really am. You should go."
- s "Not on my own."
- c "Take Joanie. Or somebody. Somebody who'll stay awake for the questions."
- sp "Joanie. Or somebody. I've got until the weekend to decide who somebody is."
- *(con `ep3_d38_daniel_tocco`)* sp "Daniel would know who Rebecca Grandeur is. He'd have a first edition. I'm not going to ask him. I'm going to think about asking him all week."
- *(con la 6b, a letto)* n "[nome_compagno] puts his arm round her in the dark. His hand stops at her ribs, where it always stops."
- *(con la 6b, a letto)* sp "Last night I didn't stop anybody. I didn't want to. I still don't."
- Telefono: sessione 23:45–24:00.

---

## CG e video (elenco minimo)
| Sigla | Contenuto | Note |
|---|---|---|
| d39_p1_locale | il wine bar dall'ingresso, trio sul palco, Paul di spalle al bancone | Sara e Josh in primo piano di spalle |
| d39_p2_paul | Paul si volta dal bancone | prima immagine di Paul: scheda attore da generare prima |
| d39_p3_tavolo | il tavolino a tre | riusabile per §6.2, §6.4 (con Josh assente si usa p6) |
| d39_p4_biscuit | il telefono con la foto del cane | oggetto, nessun volto |
| d39_p5_pianista | Paul al pianoforte che parla col pianista | |
| **V-P1** | il ballo su «Disturbing Perfection» | video obbligatorio (decisione 14/12, Q&A 18/12) |
| d39_p6_soli | Sara e Paul soli, Josh lontano al bancone | |
| d39_p7_strada | Paul si volta una volta | |
| d39_p8_letto | Sara e Josh a letto, lei sveglia | |
| d39_m1_josh | colazione, Josh col pane imburrato | |
| d39_m2_cucina | Josh abbraccia Sara da dietro al bancone, la mano sulle costole | solo 6b |
| d39_d1_armadio | Sara davanti all'armadio aperto, tiene sollevato il top a portafoglio scollato, sorriso trattenuto | solo 6b |
| d39_d2_autobus | Sara in piedi sull'autobus, scollata, guarda fuori dal finestrino e si morde l'interno della guancia per non sorridere; un uomo in cappotto che guarda | solo 6b |
| d39_d3_chat | il telefono di Sara: la chat di Daniel, il messaggio scritto e non inviato | solo 6b |
| d39_t1_telefono | il volto di Sara al telefono | **unica CG della matrice** (riusabile) |
| d39_r1_romanzo | Sara al portatile, Josh e la tv | ramo senza Paul |
| d39_r2_presentazione | lo schermo con la pagina degli eventi | ramo senza Paul |
Più la scheda attore di **Paul** (regole §5).

## Domande aperte per Jody
1. **Autrice del 45: Rebecca Grandeur** (Jody, 18/12). Luogo: **libreria Halden's**, la grande libreria del centro, sala eventi al primo piano (Jody, 18/12).
2. ~~Incastro della canzone~~ **Approvato (18/12):** «Disturbing Perfection», con l'eco di Daniel per chi l'ha vissuta.
3. ~~Paul~~ **Approvato (18/12):** tennista, Kerrigan, 183 cm, aspetto come in §0.
4. ~~Interest Paul~~ **Approvato (18/12):** visibile dal 39; minimo 17, massimo 25 (ballo +5, romanzo +4).
5. ~~Terrazzino e Barbara~~ **Approvato (18/12)** (§3). Approvato anche **Howard dopo la notte** (§4). Approvata anche l'**inchiesta** (§2): nessuna nuova risolutiva, bacino e telefonate nel lotto.
6. ~~Uscita di coppia~~ **Confermata (18/12):** Paul «per caso», due momenti da soli.
7. ~~Incongruenze~~ **Approvate (18/12):** le tre della scheda; `ep3_d39_paul_dubbi` al 41 solo nei pensieri.
