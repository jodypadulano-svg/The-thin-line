## Giovedì 39 · «Track Nine». Scheda: docs/narrative/giorno39-scheda-2026-12-18.md (Q&A e battute approvati da Jody
## il 18/12, scritte da Claude). Risvegli fuori casa (Howard, Joanie) o colazione con Josh; il filo della tappa 6b
## (`ep3_d38_daniel_tocco`) attraversa la giornata; inchiesta o posta dei lettori; moduli di Barbara senza terrazzino;
## Howard dopo il lavoro (o la riga sul pianerottolo dopo la notte da lui); sera: il wine bar con Paul
## (`paul_abilitato`) oppure il romanzo e la presentazione del 45. Telefono 23:45–24:00. Paul non scrive il 39.
## Il bacino delle secondarie e la riserva delle telefonate (§2 della scheda) non sono in questo lotto.
## Le CG nuove usano i segnaposto finché mancano; i video mancanti si saltano.

init python:
    def d39_tocco():
        """La tappa 6b di Daniel la sera prima: il tema centrale del 39 (Jody, 18/12)."""
        return bool(fatto("ep3_d38_daniel_tocco"))

    def d39_fuori_casa():
        return bool(fatto("ep3_d38_notte_howard") or fatto("ep3_d38_notte_joanie"))

    def d39_dubbio():
        segna("ep3_d39_paul_dubbi", (fatto("ep3_d39_paul_dubbi") or 0) + 1)


label ep3_d39:
    $ episodio = 3
    call nuovo_giorno(39, "Track Nine")
    $ fascia_corrente = FASCE.index("mattina")
    call ep3_d39_mattina
    if d39_tocco():
        call ep3_d39_armadio
        call ep3_d39_autobus
        call ep3_d39_spillatrice
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d39_dopo_inchiesta
    else:
        call ep3_d39_posta

    $ fascia_corrente = FASCE.index("lavoro")
    ## Niente terrazzino il 39, come il 37 (Jody, 18/12): contatore e `bimbo` invariati.
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d39_dopo_convocazione
        call barbara_gattina from ep3_d39_dopo_gattina
    $ fascia_corrente = FASCE.index("pranzo")
    if fatto("paul_abilitato") and d39_fuori_casa():
        call ep3_d39_messaggio_josh
    if d39_tocco():
        call ep3_d39_chat_daniel
    $ fascia_corrente = FASCE.index("lavoro")
    call barbara_fine_turno from ep3_d39_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d39_howard
    if fatto("paul_abilitato"):
        call ep3_d39_preparazione
        call ep3_d39_wine_bar
        $ fascia_corrente = FASCE.index("notte")
        call ep3_d39_letto
    else:
        call ep3_d39_romanzo
        $ fascia_corrente = FASCE.index("notte")
    call ep3_d39_telefono
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · 7:30 ------------------------------------------------------------------------------------------------
## Chi ha dormito da Howard o da Joanie: il risveglio già scritto al posto della colazione.

label ep3_d39_mattina:
    if fatto("ep3_d38_notte_howard"):
        call howard_prima_notte_risveglio
        return
    if fatto("ep3_d38_notte_joanie"):
        call joanie_risveglio
        $ vai("casa", "Home — Thursday, 7:50 a.m.")
        $ musica("casa")
        $ cg("The empty kitchen at home in the morning: a note in small square capitals propped against the kettle; Sara in yesterday's clothes reaching for it", "images/cg/ep3/d39_m0_biglietto.webp")
        n "She stops at home for a clean jumper. [nome_compagno] has already gone. There's a note propped against the kettle in his small square capitals."
        if fatto("paul_abilitato"):
            n "{i}THURSDAY. DON'T MAKE PLANS. x{/i}"
        else:
            n "{i}MILK. x{/i}"
        $ via_cg()
        return
    $ vai("casa", "Home — Thursday, 7:30 a.m.")
    $ musica("casa")
    $ cg("The kitchen in the morning: Josh in a shirt at the counter with two slices of toast buttered right to the edges on a plate; Sara in her dressing gown at the table, amused", "images/cg/ep3/d39_m1_josh.webp")
    n "Thursday. [nome_compagno] is up before her, which has happened perhaps four times since they've lived together."
    if d39_tocco():
        sp "{i}You want my breasts? Take them.{/i} I thought it, in those words. And then he did. It's the first thing in my head, before the kettle."
        n "Last night, on a low sofa with one lamp on, Daniel's hands came up her sides while the record played, and closed over her breasts, over the green lace. She didn't move them away."
        sp "Four times I could have said it felt wrong. Four times I let him. Nobody tricked me. I just stopped holding on."
        $ via_cg()
        $ cg("The kitchen counter in the morning: Josh behind Sara with one arm round her, under hers, kissing the top of her head, his hand flat against her ribs; Sara in her dressing gown holding a mug, eyes open, a small private smile", "images/cg/ep3/d39_m2_cucina.webp")
        n "[nome_compagno] comes up behind her at the counter and kisses the top of her head. His arm goes round her, under hers, the way it has every morning for years."
        n "His hand rests flat against her ribs. An inch below where Daniel's were."
        sp "His hands know them. He's held them a thousand times, half asleep, the way you hold something that's always been yours."
        sp "Last night another man held them as if they were becoming his. The first man who wasn't my boyfriend. Ever."
        sp "I keep looking for the guilt, the way you pat your pockets for your keys. It isn't there. There's only that feeling. His."
    if fatto("paul_abilitato"):
        c "Don't make plans tonight."
        s "Why? What have you done?"
        c "Nothing. I'm taking you out. Drinks. There's a place with a band."
        s "A band. You."
        c "I can be a man who goes to places with bands."
        sp "He's buttered my toast. Both slices. Right to the edges."
    else:
        c "I'm late. Are you in tonight?"
        s "With the book. If it lets me."
        c "It always lets you in the end."
    $ via_cg()
    return


## --- Il filo della tappa 6b (solo con `ep3_d38_daniel_tocco`) -------------------------------------------------------
## Si nomina il fatto per quello che è; nessuna descrizione nuova del seno (A4). Nessun punto: la 6b li ha già dati.

label ep3_d39_armadio:
    $ vai("camera", "Home — Thursday, 8 a.m.")
    $ cg("Sara in front of the open wardrobe in the bedroom in the morning, holding up a wrap top with a deep neckline, a smile she's trying to hold back", "images/cg/ep3/d39_d1_armadio.webp")
    n "She takes out the wrap top with the deep neckline, the one she keeps for days when she feels good. She's never been shy of it. Today she holds it up a second longer than usual."
    sp "I'm dressing them for him. He isn't even going to see me today, and I'm dressing them for Daniel."
    sp "Last night, under his hands, it felt as if they were stopping being mine. A little more with every second. This morning the feeling's still there. I don't want it to go."
    $ via_cg()
    return

label ep3_d39_autobus:
    $ vai("strada", "On the bus — 8:40 a.m.")
    $ ambiente(None)
    $ musica(None)
    $ cg("Sara standing on a morning bus in a wrap top with a deep neckline, holding the rail and looking out of the window, biting the inside of her cheek not to smile; a man in a good coat glancing at her", "images/cg/ep3/d39_d2_autobus.webp")
    n "On the bus a man in a good coat looks at her neckline, then at the window, then at her neckline again. Men have always looked. She's never minded much."
    sp "Look all you like. They aren't yours. This morning they aren't even all mine."
    sp "Daniel Blake had them in his hands last night, and I let him, and nobody on this bus will ever know."
    n "She looks out of the window, and has to bite the inside of her cheek not to smile."
    $ via_cg()
    return

label ep3_d39_spillatrice:
    $ vai("redazione", "The newsroom — Thursday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("Sara at her newsroom desk in a wrap top with a deep neckline, smiling kindly up at a young man from the sports desk who is holding out his hand for her stapler and not looking at her face", "images/cg/ep3/d39_d2b_spillatrice.webp")
    n "Somebody from Sport stops by her desk to borrow a stapler and talks to her neckline for the whole of the sentence."
    n "She lets him. She smiles at him, quite kindly, the way you'd smile at a man admiring a car that's already been sold."
    sp "Spoken for. And not by the person everybody would think."
    n "He forgets the stapler."
    $ via_cg()
    return


## --- Redazione · 9:00 senza inchiesta: la posta dei lettori -----------------------------------------------------------

label ep3_d39_posta:
    $ vai("redazione", "The newsroom — Thursday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("Sara at her newsroom desk buried in opened readers' letters, holding one up and smiling at it, a little pile of envelopes about the bins pushed to one side", "images/cg/ep3/d39_r0_posta.webp")
    n "Barbara has given her the letters page. Forty envelopes, three of them about the bins."
    sp "Somebody's cat has learnt to ring the doorbell. That's going in. I don't care what Barbara says."
    n "She puts it at the top. Barbara, reading the proofs, doesn't move it."
    $ segna("ep3_d39_posta")
    $ via_cg()
    return


## --- Pranzo · il telefono ---------------------------------------------------------------------------------------------

## Chi si è svegliato fuori casa non ha sentito Josh a colazione: lo invita per messaggio (nessuna scelta).
label ep3_d39_messaggio_josh:
    $ vai("redazione", "The newsroom — 12:30 p.m.")
    $ ambiente("redazione")
    $ suono("telefono_vibra")
    call ep3_d38_chat("josh", (("josh", "Drinks tonight. Just us. There's a place with a band. My treat. Don't argue"),
                               ("sara", "Who are you and what have you done with him?"),
                               ("josh", "Half eight. Wear the red one")), D39_ORA_JOSH)
    return

## Tremore dello schermo al culmine della telefonata (Jody, 19/12): breve, poi si ferma da solo.
define tremore_culmine = Move((0, 7), (0, -7), 0.06, bounce=True, repeat=True, delay=0.9)

## Quanto Sara si lascia andare nella telefonata del 13:00 (0-8, scheda giorno39-bivio-chat-daniel-2026-12-19.md).
default d39_grado_chiamata = 0

## 13:00, solo con la tappa 6b. Bivio libero (Jody, 19/12): «Send it.» manda la frase e Daniel richiama subito; in bagno
## la telefonata ha quattro bivi interni. Effetti: mandarla Corruption +1 e Interest Daniel +1; rispondere Corruption +1 in più.
label ep3_d39_chat_daniel:
    $ vai("redazione", "The newsroom — 1 p.m.")
    $ ambiente("redazione")
    $ cg("Close-up of Sara's phone at lunchtime: the chat with Daniel open, his last message at the bottom, and in the typing box an unsent line, «I can still feel your hands.»", "images/cg/ep3/d39_d3_chat.webp")
    n "At lunch she opens the chat with Daniel. His last message is still at the bottom, from the corner of her street."
    n "{i}Eleanor wants your number. I said she'd have to ask you. DR{/i}"
    n "She types {i}I can still feel your hands.{/i}"
    n "Her thumb hovers over the arrow."
    menu:
        "Send it.":
            $ segna("ep3_d39_frase_daniel_mandata")
            $ corruption(1, "Sara sent Daniel the line.")
            $ interest("daniel", 1, "Sara sent Daniel the line.")
            n "She sends it before she can improve it."
            call ep3_d38_chat("daniel", (("sara", "I can still feel your hands."),), D39_ORA_DANIEL)
            n "Two ticks. Before she has put the phone down on the desk, it's ringing. {i}Daniel.{/i}"
            sp "He's ringing. At lunch. In a newsroom with glass walls."
            menu:
                "Take it to the ladies'.":
                    $ segna("ep3_d39_daniel_chiamata_risposta")
                    $ corruption(1, "Sara took Daniel's call in the ladies'.")
                    call ep3_d39_chiamata_daniel
                "Let it ring.":
                    $ cg("Sara at her newsroom desk at lunchtime sitting on her own hands, flushed and biting her lip, the phone ringing face up beside her mug", "images/cg/ep3/d39_d8_squillo.webp")
                    n "It rings six times. She watches the name on the screen go dark."
                    n "A second later the phone lights up again."
                    call ep3_d38_chat("daniel", (("daniel", "As you like. I heard it ring out. It sounded like someone sitting on her hands. DR"),), D39_ORA_DANIEL + 2)
                    sp "Sitting on my hands. He isn't wrong. He's never wrong. That's the worst of it."
                    n "She puts the phone face down on the desk and picks up a letter about the bins. She reads the first line four times."
        "Delete it.":
            n "She reads it. She deletes it one letter at a time, slowly, like taking off a ring."
            sp "Not because it isn't true. Because he'd like reading it too much, and I'd like him liking it, and then where would I be."
            n "He doesn't write either. She checks twice more before two o'clock, and is annoyed with herself both times."
            sp "{i}Next time, Sara, I don't want you looking at the clock.{/i} I keep hearing it. He's already decided what next time is. I keep not saying no."
    $ via_cg()
    return


## La telefonata in bagno: quattro bivi, nessuno la interrompe; cambia quanto Sara si lascia andare (grado 0-8).
label ep3_d39_chiamata_daniel:
    $ d39_grado_chiamata = 0
    $ cg("The newsroom ladies' room: Sara leaning back against the locked door with the phone at her ear, the tap running, flushed and smiling", "images/cg/ep3/d39_d4_bagno_porta.webp")
    n "She's inside with the tap running and the door locked before the fourth ring. She answers on the fifth, so as not to seem eager."
    s "Hello."
    da "Say it again."
    menu:
        "«Daniel, I'm at work.»":
            s "Daniel, I'm at work."
            da "I know where you are. Say it."
            s "...I can still feel your hands."
        "«I can still feel your hands.»":
            $ d39_grado_chiamata += 1
            s "I can still feel your hands."
            da "Good. Again."
            s "I can still feel your hands. All day. It's been all day."
        "«I've thought about nothing else since last night.»":
            $ d39_grado_chiamata += 2
            s "I've thought about nothing else since last night."
            da "Nothing?"
            s "Nothing. I put the wrong sugar in Barbara's tea. I don't care."
    da "Where?"
    menu:
        "«You know where.»":
            s "You know where."
            da "I'd like to hear you say it."
            s "...Where you held me. Against the mirror."
        "«Everywhere you touched me.»":
            $ d39_grado_chiamata += 1
            s "Everywhere you touched me."
            da "Everywhere."
            s "Everywhere. I keep stopping in corridors."
        "«Everywhere. And I want it back.»":
            $ d39_grado_chiamata += 2
            s "Everywhere. And I want it back."
            da "Do you."
            s "God, yes. I'm not even pretending, am I."
    $ cg("Sara at the basin seen over her shoulder, her flushed laughing face in the mirror, the phone at her ear", "images/cg/ep3/d39_d5_bagno_specchio.webp")
    n "The mirror over the basin answers for her: pink to the collar, and smiling like a fool. She stops trying to arrange her face."
    da "Is the door locked?"
    s "Yes."
    da "Lean against it."
    n "She leans. The tiles are cold through the thin mustard top. It doesn't help."
    da "I've been thinking about it since the corner of your street. About how you went quiet, and then you didn't."
    s "You said you didn't want me looking at the clock."
    da "And have you?"
    s "...Twice."
    da "Only twice? Then I wasn't clear enough."
    n "His voice is low, unhurried, entirely sure of itself. It does something to the back of her knees that has nothing to do with the cold."
    da "Now. Your free hand."
    menu:
        "«Daniel, someone could walk in.»":
            s "Daniel, someone could walk in."
            da "Then you'd better be quiet."
            n "It isn't a refusal, and they both know it. Her hand is already moving."
        "«Tell me where.»":
            $ d39_grado_chiamata += 1
            s "Tell me where."
            da "Lower. Slower than you want to. Slower."
            n "She does as she's told, and it's the doing as she's told that undoes her."
        "«It's already there.»":
            $ d39_grado_chiamata += 2
            s "It's already there."
            da "Is it."
            s "Since you rang. I didn't even think about it."
            da "Then you don't need me to tell you anything."
            s "I do. I need you to."
    $ cg("Sara leaning back against the marble basin, trousers undone at the front, one hand down inside them, the other gripping the marble, looking straight ahead, flushed", "images/cg/ep3/d39_d9_bagno_specchio_mano.webp")
    n "She's breathing through her nose, the way you do when someone might hear. The phone is wedged between her shoulder and her ear; her other hand is flat on the cold sink. The tap goes on running, as if it were somebody's idea."
    da "Listen to me. You're not going to hurry. You're going to take exactly as long as I tell you. And you're going to look at yourself while you do it."
    n "She looks. Her mouth is open. Her eyes are bright and a little frightened and not frightened at all."
    sp "I'm in the ladies' of a newspaper and I'm doing as he says. I'd laugh, if I had the breath."
    da "Tell me how it feels."
    s "...Like I'm going to come apart."
    da "Not yet."
    n "A long, slow minute. His voice never changes, which is the worst of it, and the best. She bites the inside of her wrist and a small sound gets out anyway."
    da "There. That's what I wanted. That sound."
    da "Now. When you're ready. Not before I say."
    menu:
        "«Daniel.»":
            s "Daniel."
        "«Please.»":
            $ d39_grado_chiamata += 1
            s "Please."
            da "Please what?"
            s "Please let me."
            da "Go on."
        "«I'm yours. Whatever you want.»":
            $ d39_grado_chiamata += 2
            s "I'm yours. Whatever you want."
            da "I know."
            n "He says it so gently that it tips her over."
    ## Il culmine (Jody, 19/12): il gemito di Sara (lo stesso del giorno 28) e lo schermo che trema.
    $ suono("gemito_sara")
    $ cg("Close-up of Sara in profile against the pink tiles, the phone wedged at her ear, a hand over her mouth, eyes shut, a helpless smile", "images/cg/ep3/d39_d6_bagno_culmine.webp")
    $ renpy.with_statement(tremore_culmine)
    n "She comes with her teeth in her wrist and her forehead against the cold tiles, shaking from the knees up, and for those few seconds there's nothing in the world but his voice and the tap."
    $ cg("Sara slid down to sit on the tiled floor with her back against the locked door, the phone in her lap, laughing silently behind her hand", "images/cg/ep3/d39_d7_bagno_ride.webp")
    n "When it's over she's laughing, silently, a hand over her mouth, tears at the corners of her eyes."
    da "Good girl."
    n "He doesn't say anything else for a moment. She can hear him smiling."
    if d39_grado_chiamata == 8:
        call ep3_d39_chiamata_daniel_josh
    da "That was a very good lunch. Now I want something in return."
    s "Daniel..."
    da "A photograph. From your desk. Your face exactly as it is now. Don't fix it."
    s "People walk past my desk."
    da "Then be quick. And look straight into the camera."
    n "He hangs up first."
    $ segna("ep3_d39_daniel_chiamata_grado", d39_grado_chiamata)
    if d39_grado_chiamata <= 2:
        sp "I should have said no. I didn't want to. I keep waiting to feel sorry, and it's very quiet in there."
    elif d39_grado_chiamata <= 5:
        sp "I did everything he said. Every single thing. And when he said it, I wanted to. That's the part I can't file."
    else:
        sp "I told him I was his, in the ladies', with the tap running. And I'm standing here looking at my own face in the mirror, and I'm not even sorry. I'm not hiding it from him any more. I'm not hiding it from me."
    n "She washes her face. She looks at the clock. It's ten past one. She'll look at it again at two, and again at three, and she won't be annoyed with herself once."
    call ep3_d39_selfie_daniel
    return


## Il selfie che Daniel chiede in cambio (Jody, 19/12): dalla scrivania, il seno molto in vista (top tirato giù, non nudo) e la
## faccia di una donna che ha ancora la sua voce nell'orecchio. Corruption +1, Interest Daniel +1, segreto verso [nome_compagno].
label ep3_d39_selfie_daniel:
    $ cg("Sara's selfie from her desk: the mustard top pulled low, a great deal of her bust on show (not nude), lips parted, eyes half closed, flushed", "images/cg/ep3/d39_d10_selfie.webp")
    n "The newsroom is nearly empty. She props the phone against the mug and pulls the thin mustard top down, one inch and then another, until it shows more of her than she has ever let a newsroom see."
    sp "Look at the camera. Don't smile. Smile. He didn't say which."
    n "In the small square on the screen she hardly knows herself: lips parted, eyes half closed, pink from the collar to the hairline. The face of a woman who still has his voice in her ear."
    n "She takes it before she can think. She sends it before she can look at it."
    call ep3_d38_chat("daniel", (("sara", "", "images/cg/ep3/d39_d10_selfie.webp"),), D39_ORA_DANIEL + 12)
    n "{i}Photo sent.{/i} The answer takes forty seconds."
    call ep3_d38_chat("daniel", (("daniel", "I'll be keeping that. Don't wash it off. DR"),), D39_ORA_DANIEL + 13)
    sp "I sent a man a photograph of my face, and a great deal of everything underneath it. And I didn't even ask what for."
    $ segna("ep3_d39_daniel_selfie")
    $ corruption(1, "Sara sent Daniel a selfie from her desk.")
    $ interest("daniel", 1, "Sara sent Daniel a selfie from her desk.")
    $ segreto("ep3_d39_selfie_daniel", "Thursday the 39th: a photograph of herself, sent to Daniel from her desk.", sospetto=2)
    return


## Solo con grado 8, la telefonata più corrotta (Jody, 19/12): Sara chiede a Daniel se gli diventa duro quando lei parla male
## di [nome_compagno]; lui conferma e lei lo fa apposta, solo sul carattere (F2), mai sul corpo. DEROGA A D3 approvata da Jody
## il 19/12, valida solo in questa scena: Daniel perde un momento il filo. Corruption +1 e flag; nessun altro effetto.
label ep3_d39_chiamata_daniel_josh:
    n "She ought to let him hang up. She stays where she is, her cheek on the cold tile, and something loose and bright and wicked comes up in her."
    menu:
        "«Does it make you hard when I talk badly about [nome_compagno]?»":
            $ segna("ep3_d39_daniel_josh_parlato")
            $ corruption(1, "Sara talked badly about her partner to turn Daniel on.")
            s "Does it make you hard when I talk badly about [nome_compagno]?"
            n "The line goes quiet. Not the quiet of a man who's been caught. The quiet of a man who's been told something he's wanted for a long time."
            da "...Yes."
            s "Say it properly."
            da "Yes. It does. It makes me hard."
            n "His voice comes out of him half a tone too high. She has never heard that before."
            sp "I know exactly what I'm going to do. And I'm going to do it on purpose."
            s "He apologises before he kisses me. Did you know? Every time. {i}Sorry, is this all right?{/i}"
            da "Sara."
            s "He asks permission to turn the light off. He thanks me afterwards, like I've held a door open for him."
            da "...Sara, don't."
            s "He's so good. He's so good it's unbearable. He'd do anything you told him. Anything. He'd hold my coat, Daniel. He'd hold my coat while you took me home."
            n "A sound comes down the line that she has never heard from him: short, ragged, not in control of anything."
            da "Wait."
            s "Is that all it takes?"
            da "Give me a... Sara. Give me a moment."
            n "She hears him breathe. She hears him swallow. She hears, for the first time, Daniel Blake lose the thread of a sentence."
            n "She puts a hand over her mouth, because she's smiling so hard it hurts."
            sp "I did that. Nobody does that to him. And I did it in the ladies', with the tap running, in my work shoes."
            da "...You're enjoying this."
            s "Enormously."
            da "Don't get used to it."
            s "I'm going to get extremely used to it."
        "Let it end there.":
            n "She doesn't ask. Some things keep better unsaid, for another day."
    return


## --- Pomeriggio · Howard, 17:30 -------------------------------------------------------------------------------------------
## Dopo la notte da lui niente faccende (la notte vale come visita della settimana); altrimenti il modulo.

label ep3_d39_howard:
    if fatto("ep3_d38_notte_howard"):
        $ vai("pianerottolo", "The landing — Thursday, 5:30 p.m.")
        $ ambiente(None)
        $ musica("howard")
        $ cg("Howard alone at his half-open green door in his cardigan, peering down with a polite little smile", "images/cg/ep3/d31_howard_spia.webp")
        ho "Not today. Today you rest. Go on."
        n "He shuts the door before she can argue. Through it, she can hear him whistling."
        $ via_cg()
        return
    call howard_faccende_dopo_lavoro(True, True, False) from ep3_d39_dopo_faccenda
    return


## --- Sera senza Paul · il romanzo e la presentazione del 45 -----------------------------------------------------------

label ep3_d39_romanzo:
    $ vai("casa", "Home — Thursday evening")
    $ musica("notte")
    $ cg("The living room in the evening: Josh on the sofa with the television on low; Sara at the table with the laptop open and the lamp on", "images/cg/ep3/d39_r1_romanzo.webp")
    n "A quiet Thursday. [nome_compagno] has the television on low. Sara has the laptop and the novel."
    if d39_tocco():
        n "Chapter six. The woman in it is supposed to be at a railway station. She keeps ending up on a low sofa, with a man's hands coming up her sides and her own hands gone slack."
        sp "I can't write her doing anything else until I've written her doing that. And I can't write that with him on the sofa behind me."
        n "She writes it anyway, in a document called {i}notes 2{/i}. Three lines. His hands coming up, closing over the lace, and hers not stopping them. She reads them back once and closes the file without saving, and then opens it again and saves it."
    else:
        n "The novel is winning, for once."
    $ via_cg()
    $ cg("Close-up of the laptop screen: a bookshop's events page, a reading by Rebecca Grandeur on Wednesday at Halden's, the text too small to read", "images/cg/ep3/d39_r2_presentazione.webp")
    n "She stops to look up a word and ends up, the way you do, on a bookshop's events page."
    sp "Rebecca Grandeur. Wednesday. Here. In this city. And I'd have missed it."
    $ segna("ep3_d39_presentazione", "online")
    $ via_cg()
    $ cg("The living room in the evening: Josh on the sofa with the television on low; Sara at the table with the laptop open and the lamp on", "images/cg/ep3/d39_r1_romanzo.webp")
    s "[nome_compagno]. Rebecca Grandeur is doing a reading on Wednesday."
    c "That's the one you made me read on holiday."
    s "You read four pages."
    c "Four good pages. Wednesday, though. I've got D&D. I'm sorry. I really am. You should go."
    s "Not on my own."
    c "Take Joanie. Or somebody. Somebody who'll stay awake for the questions."
    sp "Joanie. Or somebody. I've got until the weekend to decide who somebody is."
    if d39_tocco():
        sp "Daniel would know who Rebecca Grandeur is. He'd have a first edition. I'm not going to ask him. I'm going to think about asking him all week."
        $ via_cg()
        $ vai("camera", "Home — Thursday, 11:20 p.m.")
        $ cg("The bedroom in the dark, a line of street light across the duvet: Josh asleep behind Sara with his arm round her; Sara awake on her side, eyes open in the dark", "images/cg/ep3/d39_p8_letto.webp")
        n "[nome_compagno] puts his arm round her in the dark. His hand stops at her ribs, where it always stops."
        sp "Last night I didn't stop anybody. I didn't want to. I still don't."
    $ via_cg()
    return


## --- Sera con Paul · preparazione, 19:30 ---------------------------------------------------------------------------------

label ep3_d39_preparazione:
    $ vai("camera", "Home — Thursday, 7:30 p.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The bedroom in the evening: Sara in a new long-sleeved wine-red dress to the knee, fastening an earring at the mirror; behind her Josh buttoning a second clean shirt, the first one thrown on the bed", "images/cg/ep3/d39_p0_preparazione.webp")
    n "The wine-red dress has been at the back of the wardrobe since a wedding she didn't enjoy. It deserves a better evening."
    n "[nome_compagno] puts on a clean shirt and then, after some thought, a different clean shirt."
    s "Since when do you change your shirt twice?"
    c "Since tonight. Come on. We'll be late."
    sp "Late for what? It's a bar."
    $ via_cg()
    return


## --- Sera · il wine bar «Blue Hour», 20:30 --------------------------------------------------------------------------------
## Il codice Josh–Paul (orologio girato = «lasciaci soli», due colpetti sul bicchiere = «sminuisciti») non si spiega mai:
## il gesto e la reazione stanno in due battute consecutive, senza commento. Nessun pensiero di Sara li collega.
## Interest Paul: minimo 17, massimo 25. Unica Corruption: +1 se Sara balla. Nessuna Suspicion, nessun punto a Josh.

label ep3_d39_wine_bar:
    $ segna("ep3_d39_paul_serata")
    $ vai("enoteca", "Blue Hour — Thursday, 8:30 p.m.")
    $ musica("enoteca")
    $ cg("A small brick wine bar seen from the door at night, candles in bottles, a trio on a tiny stage (piano, double bass, a singer with her eyes shut); Josh and Sara from behind in the foreground; a broad-shouldered man with copper-brown hair tied up in a bun, his back to them at the bar", "images/cg/ep3/d39_p1_locale.webp")
    n "The band is three people and a piano that has seen things. The singer has her eyes shut. Nobody is talking very loudly."
    s "This is nice. This is actually nice. Who told you about this place?"
    c "Nobody. I just— oh. No way."
    n "A man at the bar turns round."
    $ via_cg()
    $ cg("Paul turning round from the bar with a glass in his hand and a half smile: copper-brown hair tied up in a loose bun, full trimmed beard, green eyes, court tan, broad shoulders, white shirt with rolled sleeves, a thin steel watch", "images/cg/ep3/d39_p2_paul.webp")
    $ incontra("paul")
    $ tappa("paul", 1)
    n "It's not that he's handsome, although he is. It's that he turns round as if he'd known exactly when to."
    sp "Oh."
    sp "Oh, that's— no. That's just a face. Faces happen."
    $ interest("paul", 3, "Paul turned round at the bar.")
    c "Paul! Fancy seeing you here."
    pa "[nome_compagno]. Look at you, out after nine."
    n "He shakes [nome_compagno]'s hand and pats his shoulder, the way you'd pat a car you used to own."
    pa "And you're Sara."
    s "I'm Sara."
    pa "He said you were pretty. He undersold it. He undersells everything."
    sp "Say something normal. Say literally anything normal."
    s "And you're— Paul. Hi."
    n "His hand is warm and dry and he holds hers exactly one second too long, which she notices, which annoys her, which she also notices."
    if d39_tocco():
        sp "It's a handshake. Last night a man's hands were on my breasts, and my arms went slack, and I didn't stop him. And this is a handshake, and my face is hot."
        sp "Maybe that's what last night did. It took the lid off something, and now everything gets in."
    $ interest("paul", 2, "Sara and Paul were introduced.")

    ## 6.2 · al tavolo, l'amicizia (incongruenze 1 e 2). Il volto di Paul resta fino a «Sara doesn't mind.».
    c "Join us. Go on. We've got a table."
    pa "If Sara doesn't mind."
    s "Sara doesn't mind."
    $ via_cg()
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    s "So how do you two know each other?"
    pa "Tennis."
    c "Five-a-side."
    n "They look at each other. Paul laughs first."
    pa "Both. He was useless at both. I kept him around for morale."
    menu:
        sp "[nome_compagno] has never held a racket in his life. I'd know. I was there for all of it."
        "«Since when do you play tennis?»":
            $ d39_dubbio()
            s "Since when do you play tennis?"
            c "I didn't play. I kept score. For a season."
            pa "Badly."
            c "Badly."
        "Let it go.":
            sp "Boys. They meet in places. They never remember which."
    n "Paul taps the rim of his glass twice with one finger, thinking."
    c "Honestly, he's being kind. I was the one they picked last. Even after the kid with the cast."
    n "Paul laughs, and so does Sara, before she's decided whether she ought to."
    s "It's funny. I've known him since we were kids, and I've never once heard your name."
    pa "He keeps me in a drawer. I'm his bad influence."
    menu:
        sp "Since we were kids. Every friend he's ever had, I've met their mother."
        "«Which drawer? I've been through all of them.»":
            $ d39_dubbio()
            s "Which drawer? I've been through all of them."
            c "The top one. Under the socks. Where I keep my secrets."
            n "He says it so easily that it's obviously a joke."
        "Let it go.":
            sp "Everyone has a friend from somewhere else. Even [nome_compagno]."

    ## 6.2 bis · il cane del rifugio (A2)
    pa "Sorry. I have to show you this, it's a condition."
    $ via_cg()
    $ cg("Close-up of a phone on the candlelit table showing a photo of an old scruffy one-eared dog asleep on a pale sofa", "images/cg/ep3/d39_p4_biscuit.webp")
    pa "Biscuit. Eleven years old, one ear, from the shelter on the ring road. Nobody wanted him. He's ruined my sofa. Best thing I ever did."
    s "The shelter on the ring road? I used to walk dogs there on Sundays."
    pa "No. Really?"
    sp "Really. And now I'm thinking about a one-eared dog on a ruined sofa, and smiling at a man I met ten minutes ago."
    $ interest("paul", 2, "Paul adopted an old dog from the shelter where Sara used to walk dogs.")
    $ via_cg()

    ## 6.3 · il vino, il primo allontanamento
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    pa "[nome_compagno]. Be a hero. Get us a bottle of the red. The Rioja, not the other one."
    n "[nome_compagno] is on his feet before the sentence ends."
    c "The Rioja. Got it."
    menu:
        sp "He just sent him to the bar like a waiter. And he went like one."
        "Laugh.":
            n "It's so shameless that it's funny. She laughs into her hand."
            pa "He loves it. Look at him. Happiest man in the room."
            $ interest("paul", 2, "Sara laughed at Paul's nerve.")
        "Raise an eyebrow.":
            s "Do you always talk to him like that?"
            pa "Only when he deserves it. Which is always."
            sp "I should mind more than I do."
            $ interest("paul", 1, "Sara called Paul out, and didn't mind as much as she should.")
    n "Paul turns the watch on his wrist, face in, the way some men do when they're thinking about time."
    n "At the bar, [nome_compagno] takes out his phone, looks at it, and holds up one finger to her. {i}Sorry. Mark.{/i} He goes out on to the street with it to his ear."
    $ via_cg()

    ## 6.4 · soli, la prima volta: la scrittura (A3) e la carbonara
    $ cg("Sara and Paul alone at the small candlelit table, leaning towards each other over the glasses; Josh far away at the bar with his back to them", "images/cg/ep3/d39_p6_soli.webp")
    pa "So. He says you write."
    s "He says that to everyone. I work at a newspaper. I write about bins."
    pa "That's not what he said. He said you've got a novel in a drawer and you don't let anyone read it."
    sp "He tells people that? He's never said it to me like it mattered."
    menu:
        sp "He's looking at me as if it's the most interesting thing anyone's told him this year."
        "Tell him about the novel.":
            $ segna("ep3_d39_paul_romanzo")
            s "It's not in a drawer. It's in about four drawers. It's about a woman who— it's hard to say what it's about without it sounding stupid."
            pa "Try. I'll tell you if it sounds stupid."
            n "She tries. He doesn't tell her it sounds stupid. He asks what the woman does next, and Sara realises she's never been asked that by anybody who wasn't being polite."
            $ interest("paul", 4, "Paul asked what happens next in Sara's novel.")
        "Keep it vague.":
            s "It's a thing I do. It's not a thing I talk about."
            pa "Fair. The good ones never do. I'll ask again when I've earned it."
            sp "When he's earned it. As if there were going to be a when."
            $ interest("paul", 1, "Paul didn't push about the novel.")
    pa "They do a carbonara here on Thursdays. Proper. No cream. I'd fight a man over cream."
    s "So would I. I have. I nearly ended a friendship."
    pa "Then you're my kind of person."
    sp "Twice. That's twice in ten minutes he's said something I'd have said."
    $ interest("paul", 2, "Paul ordered the carbonara. No cream.")
    $ via_cg()
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    n "[nome_compagno] comes back with the bottle and three glasses held in one hand, like a man who's watched a lot of waiters and practised none of it."
    $ via_cg()

    call ep3_d39_canzone

    ## 6.6 · soli, la seconda volta: la presentazione del 45 e i numeri (incongruenza 3)
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    n "Paul turns the watch on his wrist again."
    c "I'm going to settle up before the queue gets silly. Stay. Talk. Be nice to him, he's fragile."
    pa "Devastated. Always."
    $ via_cg()
    $ cg("Sara and Paul alone at the small candlelit table, leaning towards each other over the glasses; Josh far away at the bar with his back to them", "images/cg/ep3/d39_p6_soli.webp")
    $ renpy.pause(1.5)
    $ via_cg()
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    c "Oh, Sara, did you see? Rebecca Grandeur is doing a reading on Wednesday. At Halden's."
    s "What? This Wednesday? How did I miss that?"
    c "You've had a lot on. I can't, I've got D&D."
    pa "Dungeons and what?"
    menu:
        sp "Every Wednesday for as long as I've known him. And his old friend has never heard of it."
        "«Every Wednesday. You didn't know?»":
            $ d39_dubbio()
            s "Every Wednesday. For years. You didn't know?"
            pa "I knew he disappeared on Wednesdays. I thought it was a woman. I was proud of him."
            c "It's a dragon, mostly."
        "Let it go.":
            pass
    n "Paul taps the rim of his glass twice."
    c "You two should go. Honestly. I'd only fall asleep. I fell asleep at the last one, didn't I?"
    s "You did. During the questions."
    pa "I've read everything Rebecca Grandeur has written. I'd go with you. If you wanted."
    s "I'll think about it."
    sp "That's not a yes. I didn't say yes."
    pa "Then you'd better have my number. So you can think about it properly."
    n "He holds out his hand for her phone. [nome_compagno] watches him type, and nods, as if it were the most normal thing in the world."
    $ segna("ep3_d39_presentazione", "paul")
    ## Il contatto entra nella rubrica il 40, quando la chat di Paul esiste (la scheda: Paul non scrive il 39).
    $ segna("ep3_d39_paul_numero")
    $ interest("paul", 2, "Paul gave Sara his number.")
    $ via_cg()

    ## 6.7 · il saluto in strada
    $ vai("strada", "Outside Blue Hour — Thursday, 10:50 p.m.")
    $ musica(None)
    $ cg("The wet street outside the wine bar at night: Paul walking away towards the corner with his jacket over one shoulder, turning round once; Sara and Josh under the lit sign", "images/cg/ep3/d39_p7_strada.webp")
    pa "[nome_compagno]. Sara. Thank you for letting me gatecrash."
    n "He kisses her cheek, one side only. It's the kind of thing that means nothing in some countries."
    n "He walks off up the street. Halfway to the corner he turns round, once, as if he'd known exactly when to."
    sp "Don't look back. Don't— he looked back."
    $ interest("paul", 3, "Paul looked back from the corner.")
    $ via_cg()
    return

## 6.5 · la canzone e il ballo (video V-P1). «Disturbing Perfection», traccia nove: Paul la conosce da Josh, come Daniel.
label ep3_d39_canzone:
    $ cg("Paul at the upright piano on the little stage, leaning down to say something to the pianist, who laughs and looks over at their table", "images/cg/ep3/d39_p5_pianista.webp")
    n "Between songs Paul goes up to the piano and says something to the pianist, who nods, and laughs, and looks over at their table."
    $ musica("disturbing_perfection", loop=False)
    n "A piano. Then the singer's voice, low and close, as if she'd pulled up a chair."
    sp "No."
    if d39_tocco():
        sp "Track nine. Last night it was playing on Daniel's record while his hands were on me. It finished while he was still holding them."
        sp "I can feel it. Right there, under this dress. As if the song knew where to find them."
    else:
        sp "Track nine. Nobody gets to track nine."
        if fatto("ep3_d31_canzone_alza") or fatto("ep3_d31_canzone_ascolta"):
            sp "Twice in a month. Two men in one month, and both of them know track nine."
    $ via_cg()
    $ cg("A small candlelit table in the wine bar: Josh and Sara on one side, Paul on the other with his navy jacket over the back of his chair", "images/cg/ep3/d39_p3_tavolo.webp")
    pa "Sorry. I always ask for this one. Nobody ever knows it."
    s "I know it."
    n "Paul taps the rim of his glass twice."
    c "Don't look at me. It sounds like a dentist's waiting room. I can't dance anyway. I dance like a folding chair."
    pa "Then somebody should. May I?"
    if d39_tocco():
        sp "He asks. Daniel waited."
    menu:
        sp "[nome_compagno] is smiling. He's actually waving me on."
        "Dance with Paul.":
            $ segna("ep3_d39_paul_ballo")
            $ interest("paul", 5, "Sara danced with Paul to track nine.")
            $ corruption(1, "Sara chose to dance with Paul.")
            $ via_cg()
            ## Sopra la soglia di Corruption di Paul (40) la versione lunga del video: Sara si lascia andare, Paul si trattiene (Jody, 18/12).
            if oltre_soglia("paul"):
                $ segna("ep3_d39_paul_ballo_audace")
                $ filmato("images/video/ep3/d39_v_paul_ballo_alto.webm", stop_music=False)
            else:
                $ filmato("images/video/ep3/d39_v_paul_ballo.webm", stop_music=False)
            $ cg("Last frame of the video d39_v_paul_ballo", "images/cg/ep3/d39_v_paul_ballo_fine.webp")
            n "He doesn't hold her too close. That's almost worse. He holds her exactly as close as the song does."
            sp "I'm dancing with a stranger to my song, and my boyfriend is sitting over there looking pleased about it."
            if fatto("ep3_d39_paul_ballo_audace"):
                n "Somewhere in the second verse she stopped counting. Her hips found the beat before her head did, and she let them. Her hands went up into her hair, and she looked straight across the room at the man she came with, and he grinned."
                sp "I wasn't dancing with Paul. I was dancing in front of him, in front of [nome_compagno]. There's a difference, and I just spent three minutes standing on it."
                n "Paul never took more than he was given. His hands stayed where they landed, his eyes stayed on her, and it was the most deliberate restraint she has ever been on the receiving end of."
                sp "He was waiting for me to cross the line by myself. Nobody has ever been that polite about it. I'd have preferred a hand an inch lower. I'm not sure I'd have stopped it."
            if d39_tocco():
                n "Paul's hand settles at her waist and stays there, exactly where a hand goes in a dance, and not an inch higher."
                sp "Twenty-four hours ago a man's hands went a lot higher than that, and I let them. Nobody in this room knows. Not Paul. Not [nome_compagno], smiling at us from the table."
                sp "He's dancing with a woman who's half somebody else's tonight, and he doesn't know it. Neither does [nome_compagno]. Only Daniel does."
            else:
                sp "It's a dance. People dance. My heart is going like it's been caught at something, and I haven't done anything."
        "Stay at the table.":
            s "I'm all right here. I want to listen to it."
            n "Paul sits back down without any fuss. All through the song she can feel him not looking at her."
            sp "I wanted to say yes. That's the bit I didn't expect."
            if d39_tocco():
                sp "One man's hands are enough to think about this week. I can still feel exactly where they were."
            $ interest("paul", 1, "Sara stayed at the table and listened to track nine.")
    $ via_cg()
    $ musica("enoteca")
    return


## --- A casa, a letto · 23:20 (con Paul) ---------------------------------------------------------------------------------
## Nessun retroscena: la decisione del 14/12 vieta retroscena che svelino il patto.

label ep3_d39_letto:
    $ vai("camera", "Home — Thursday, 11:20 p.m.")
    $ musica("notte")
    $ cg("The bedroom in the dark, a line of street light across the duvet: Josh asleep behind Sara with his arm round her; Sara awake on her side, eyes open in the dark", "images/cg/ep3/d39_p8_letto.webp")
    c "Well? He's all right, isn't he? Paul."
    s "He's all right."
    c "Just all right?"
    s "He sent you to the bar like a waiter."
    c "He does that. I don't mind. It's just Paul."
    sp "It's just Paul."
    if d39_tocco():
        n "In the dark [nome_compagno] fits himself against her back. His hand finds her stomach, and in his sleep it drifts up, and stops at her ribs."
        sp "There. Just there, and no further. Last night I didn't stop anybody. I didn't want to."
        if fatto("ep3_d39_paul_ballo"):
            sp "I love him. I let Daniel touch my breasts. I danced with a stranger in front of him, and he waved. I can't make those into one sentence."
        else:
            sp "I love him. I let Daniel touch my breasts. Both of those are still true. I keep waiting for one of them to stop being."
    menu:
        sp "I can still feel the song in my shoulders. I didn't choose that. I don't have to choose anything."
        "«It was a nice evening. That's all it was.»":
            $ segna("ep3_d39_pensiero", "niente")
            sp "A nice evening. A man who likes my song. It happens to people. It's allowed to happen."
        "«I liked it. I'm allowed to like things.»":
            $ segna("ep3_d39_pensiero", "piaciuto")
            sp "I liked being looked at like that. I liked being asked what happens next. Liking it isn't doing anything."
        "«I'm glad [nome_compagno] was there.»":
            $ segna("ep3_d39_pensiero", "josh")
            n "She finds his hand under the covers. He's already half asleep. He squeezes back anyway."
            sp "He was there. He was right there the whole time."
    $ via_cg()
    return


## --- Notte · telefono 23:45–24:00 --------------------------------------------------------------------------------------------

label ep3_d39_telefono:
    $ vai("camera", "Home — Thursday night")
    $ musica("notte")
    $ cg("Sara in bed in the dark with the phone glowing in her hands, Josh asleep with his back to her", "images/cg/ep3/d31_h1_telefono.webp")
    call telefono_minuti_sessione(23 * 60 + 45, 24 * 60, "Go to sleep") from ep3_d39_sessione
    $ via_cg()
    return
