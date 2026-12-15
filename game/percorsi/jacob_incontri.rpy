## Jacob · incontri numerati, indipendenti dalla data (Jody, 26-27/11/2026).
## Ogni incontro è una label a sé: il giorno che lo ospita la chiama e basta.
## Effetti generali della serata (Corruption, segreto, rientro tardivo) li dà il giorno, non questo file.
## Se in futuro succede qualcosa di importante, si aggiungono qui brevi righe condizionali,
## senza riscrivere la scena (regola della modularità).

default jacob_incontri = 0

init python:
    def cg_ricordo(descrizione, immagine=None):
        """CG di un ricordo, mostrata in seppia. L'immagine si genera a colori:
        il viraggio lo fa il gioco. Se manca, segnaposto con la didascalia."""
        if immagine and renpy.loadable(immagine):
            renpy.show("cg_corrente", what=Transform(immagine, fit="cover",
                xysize=(config.screen_width, config.screen_height), matrixcolor=SepiaMatrix()))
            renpy.with_statement(dissolve)
        else:
            renpy.show_screen("segnaposto_cg", descrizione="Sepia memory: " + descrizione)


## --- Incontro #1 · «One drink» -----------------------------------------------------------
## Jacob prova a farle rivivere solo le cose belle; nella testa di Sara passano anche i litigi.
## Unica scelta: rivalutarlo (Jacob +2) o no (la serata finisce presto, nessun romanticismo).
## Se lo rivaluta le scappa «Lighthouse»: smitizzare (Jacob +1) o infastidirsi (Confidence +1).
## Restituisce True se la serata è arrivata in fondo: allora il giorno può offrire «One more…»
## e poi chiama jacob_incontro_1_saluto. Con False la serata si è già chiusa sulla porta.

label jacob_incontro_1:
    $ jacob_incontri = max(jacob_incontri, 1)
    $ segna("jacob_incontro_1")
    ## Il mercoledì il Lantern è chiuso e ci si passa davanti; negli altri giorni si comincia nel locale.
    if (giorno - 1) % 7 == 2:
        $ vai("strada", "Outside The Lantern — 8:05 p.m.")
        $ ambiente(None)
        $ musica("jacob_ricordi")
        $ cg("The Lantern's shutters down with a small CLOSED WEDNESDAYS card (not readable); Jacob leaning beside the door with his hands in his jacket pockets, Sara arriving under the street light", "images/cg/ep2/jacob1_01_arrivo.webp")
        n "Same bar, he said. The shutters are down. There's a card in the window, and Jacob is leaning beside it as if he'd put it there himself."
        s "It's closed."
        jacob "Wednesdays. I know. Mine isn't."
        s "Yours is closed too, I'd bet."
        jacob "For everyone else."
        n "He walks her two streets towards the station. He keeps half a step behind, the way he used to on crowded pavements. There's nobody on this one."
        $ via_cg()

        $ vai("strip_club", "Jacob's place — 8:20 p.m.")
    else:
        ## Fuori dal mercoledì Jacob ha chiuso apposta il suo locale: niente Lantern (Jody, 11/12).
        $ vai("strip_club", "Jacob's place — 8:30 p.m.")
        $ ambiente(None)
        $ musica("jacob_ricordi")
        $ cg("Night outside Jacob's club with its sign switched off: a puzzled customer reading a notice on the door (not readable), Jacob holding the door ajar for Sara to slip past in her closed coat, chairs upside down on the tables inside", "images/cg/ep3/d33_j4_chiuso_cappotto.webp")
        n "The chairs are upside down on the tables, at half past eight, on a Friday. There's a man outside reading the sign for the second time."
        s "You're losing a fortune."
        jacob "I'm spending it. It's different."
        $ via_cg()
    $ ambiente("locale_chiuso")
    $ cg("Jacob's empty club after hours: chairs upside down on the tables, the stage dark, only the bar and an old jukebox lit; Jacob behind the bar setting down two glasses, Sara on a stool", "images/cg/ep2/jacob1_02_bancone.webp")
    if (giorno - 1) % 7 == 2:
        n "The chairs are upside down on the tables. The stage is dark. Only the bar is lit, and a jukebox in the corner that looks older than both of them put together."
    else:
        n "The stage is dark. Only the bar is lit, and a jukebox in the corner that looks older than both of them put together."
    ## N-099: è il loro jukebox (chat A4, finale del 19): suona una sola canzone.
    n "Sara knows it before she's halfway across the room. The place with the sticky floor, where he asked her name."
    s "You kept it."
    jacob "Some things you don't let go."
    jacob "One drink."
    n "He pours it, and holds up a finger. One."
    s "You're really counting."
    jacob "I said I would. I keep the promises that don't cost me anything."
    $ via_cg()

    $ cg("Close shot of Jacob across the bar, forearms on the counter, smiling as he starts a story", "images/cg/ep2/jacob1_03_racconta.webp")
    jacob "Do you remember the car? The red one. On the coast road."
    s "The one that died."
    jacob "The one that died beautifully. Right in front of the sea. You said it had chosen the spot."
    $ via_cg()
    $ cg_ricordo("Jacob and Sara, younger, sitting on the bonnet of a broken-down red car by the sea, both laughing in light rain, her hair damp", "images/cg/ep2/jacob1_r1_auto.webp")
    n "Rain. The bonnet still warm. They waited three hours for the tow truck and she laughed for most of them."
    $ via_cg()
    $ cg_ricordo("A small kitchen at night: Sara, younger, standing with her arms crossed, Jacob's phone face down on the table between them", "images/cg/ep2/jacob1_r2_telefono.webp")
    n "The same month. A phone face down on a kitchen table. She'd asked who it was, and he'd said nobody, and turned it over."
    $ via_cg()

    $ cg("Jacob at the jukebox feeding it a coin, his back half-turned, Sara watching from the bar stool", "images/cg/ep2/jacob1_04_jukebox.webp")
    $ suono("jukebox")
    n "He goes to the jukebox and feeds it a coin. There's nothing to choose. It only ever plays one."
    jacob "Festival. The second year. You danced on my shoes because the field was mud."
    s "I danced on your shoes because you said I couldn't dance."
    jacob "You couldn't. You could stand on shoes very well."
    $ via_cg()
    $ cg_ricordo("At a muddy summer festival at dusk, Sara, younger, dancing standing on Jacob's boots, his hands on her elbows, both laughing", "images/cg/ep2/jacob1_r3_festival.webp")
    n "Mud to the ankles. Someone's lights strung through a tree. She'd felt very tall."
    $ via_cg()
    $ cg_ricordo("Night, a doorway: Sara, younger, leaving with a holdall over her shoulder, not looking back; Jacob's hand on the door frame", "images/cg/ep2/jacob1_r4_porta.webp")
    n "And the night with the holdall. She'd packed it in eleven minutes. She'd timed it, afterwards, to have something to hold on to."
    $ via_cg()

    $ cg("Sara on the bar stool holding her glass with both hands, looking at Jacob across the bar; the jukebox glow behind her", "images/cg/ep2/jacob1_05_sara.webp")
    jacob "We were good, Sara. Most of the time we were good."
    sp "He's telling it with the bad bits cut out. Like a trailer."
    sp "...Some of the good bits were real, though."
    menu:
        sp "What do I do with the good bits?"
        "Let herself remember them.":
            $ segna("jacob_1_rivalutato")
            $ interest("ex", 2, "Sara let the good memories back in.")
            call jacob_incontro_1_rivalutato
            return True
        "Keep the whole picture.":
            $ segna("jacob_1_quadro_intero")
            s "You've cut the trailer very well. I saw the film."
            jacob "That's what memories are for. The edit."
            s "Mine don't edit. That's sort of the problem."
            n "He laughs, not at all offended, and puts the bottle back on the shelf. One was one."
            $ via_cg()
            $ cg("Jacob holding the door of his closed club open for Sara, the street light outside, the bar lights going off behind him", "images/cg/ep2/jacob1_08_uscita.webp")
            $ suono("serranda")
            jacob "Same time next week? I'll bring better stories."
            s "Bring true ones."
            $ via_cg()
            return False

label jacob_incontro_1_rivalutato:
    s "The car. You fixed the wiper with my hair tie."
    jacob "It worked until the motorway."
    s "It worked until the first bend."
    n "It goes on like that. A story each. Hers are funnier. He tells her so, and he's right, and she stops keeping score of who's telling the better version."
    $ via_cg()
    $ cg("Sara laughing on the bar stool, head tipped back, Jacob grinning across the counter; the single glass nearly empty", "images/cg/ep2/jacob1_06_risata.webp")
    s "You haven't changed at all, Lighthouse."
    $ via_cg()
    $ cg("Close-up: Sara with a hand half-raised to her mouth, cheeks going red, the word still in the air", "images/cg/ep2/jacob1_07_silenzio.webp")
    n "The jukebox chooses that moment to finish its song."
    n "Lighthouse. Because he was the tallest thing in any room, and she always found her way back to him. She hasn't said it in four years. She hasn't thought it in three."
    pause 1.0
    $ via_cg()
    $ cg("Reverse angle on Jacob: a slow, satisfied smile, one finger lifted as if marking a point on a scoreboard", "images/cg/ep2/jacob1_09_punto.webp")
    jacob "Forty minutes."
    s "What?"
    jacob "Four years, and it took you forty minutes."
    menu:
        sp "He's going to be unbearable."
        "Give him the point, and laugh it off.":
            $ interest("ex", 1, "Sara laughed off the old nickname.")
            s "Fine. One point to you. Don't let it go to your head, there's already a lot of room up there."
            jacob "That's why they called me Lighthouse."
            s "Nobody called you Lighthouse. I called you Lighthouse."
            jacob "I know."
        "Don't. Don't make it a thing.":
            $ confidence(1, "Sara didn't let Jacob turn a slip into a win.")
            s "Don't. It's a word. I've had a glass of wine."
            jacob "One glass."
            s "And it was a word."
            n "He lifts both hands. The finger goes down. Point withdrawn, his face says, though not very far."
    $ via_cg()
    return

## Chiusura della serata dopo il rientro facoltativo «One more…» (la chiama il giorno).
label jacob_incontro_1_saluto:
    $ cg("Jacob holding the door of his closed club open for Sara, the street light outside, the bar lights going off behind him", "images/cg/ep2/jacob1_08_uscita.webp")
    $ suono("serranda")
    jacob "Same time next week?"
    s "Count to one first."
    $ nota_sara("ex", "A drink in his closed club, after hours. «Same time next week?»")
    $ via_cg()
    return


## --- Incontro #2 · «Called Shot» (Jody, 03/12 e 09/12/2026) ------------------------------------
## Biliardo nel retro del suo locale chiuso. Jacob propone sempre una scommessa: accettarla Jacob +1.
## Primo colpo fisso: la palla si ferma sul bordo della buca. Secondo colpo facilissimo, uguale per
## tutti: imbucare Jacob +1 (con la scommessa beve l'analcolico con l'ombrellino rosa); sbagliare
## apposta con la scommessa Jacob +2 e Corruption +1 (il lento: lui se ne accorge e non lo dice).
## Senza scommessa nessuna penitenza. Nessun bacio. Restituisce True: la serata è piena.

label jacob_incontro_2:
    $ jacob_incontri = max(jacob_incontri, 2)
    $ segna("jacob_incontro_2")
    $ vai("strip_club", "Jacob's place — 8:20 p.m.")
    $ ambiente("locale_chiuso")
    $ musica("jacob_ricordi")
    $ cg("The back room of Jacob's closed club: a pool table under a single low lamp, a dust sheet folded on a chair; Jacob chalking a cue, Sara in the doorway with her coat over her arm", "images/cg/ep3/d31_j1_biliardo.webp")
    n "The jukebox is still in its corner. This time he walks her past it, through a door behind the bar."
    n "A pool table under one lamp. Somebody has taken the dust sheet off it very recently."
    jacob "You used to be terrible at this."
    s "I used to let you win."
    jacob "Nobody lets anybody win at pool. That's what pool is for."
    $ via_cg()
    $ cg("Jacob leaning on his cue across the table with a slow grin, holding up a small cocktail umbrella between two fingers; Sara laughing with her hands on her hips", "images/cg/ep3/d31_j2_scommessa.webp")
    jacob "Bet."
    s "Of course."
    jacob "You win, I drink whatever you order me. In front of you. With this in it."
    n "He holds up a paper umbrella. Pink."
    jacob "I win, you dance with me. One song. It's the only one the jukebox knows anyway."
    $ _jacob_scommessa = False
    menu:
        sp "One dance. One pink umbrella. He always made everything sound smaller than it was."
        "«Deal.»":
            $ _jacob_scommessa = True
            $ segna("jacob_2_scommessa")
            $ interest("ex", 1, "Sara took Jacob's bet at pool.")
            s "Deal. I hope you like grenadine."
            jacob "I'll learn."
        "«No bets. Just play.»":
            s "No bets. We just play."
            jacob "Just play. You've changed."
            s "I've grown up. It's different."
    $ via_cg()
    $ cg("Low angle along the green cloth: a ball stopping right on the lip of a corner pocket, Sara behind it still bent over her cue, Jacob in the background with his hands over his face", "images/cg/ep3/d31_j3_bordo.webp")
    n "He breaks. He's still good. By the end there's only the black and one of hers left, and it's her turn."
    n "She lines it up the way he taught her, years ago, on a table with a cigarette burn in the cloth. She hits it far too hard."
    n "The ball runs the length of the table, kisses the cushion, and stops on the lip of the corner pocket. It doesn't fall."
    jacob "No. No, that's not fair. Breathe on it."
    s "I'm not breathing on it."
    n "He takes his shot at the black, showing off, and it rattles in the jaws and comes back out. He looks at the ceiling."
    $ via_cg()
    $ cg("Sara bent over the pool table for an easy shot, her ball a hand's width from the pocket, her eyes lifting to Jacob across the table; Jacob very still, watching her", "images/cg/ep3/d31_j4_colpo.webp")
    n "Her ball is still on the lip. A child could pot it. A child with their eyes shut."
    jacob "Go on, then."
    pause 1.0
    menu:
        sp "I can't miss this. Unless I want to."
        "Pot it.":
            $ segna("jacob_2_imbucata")
            $ interest("ex", 1, "Sara beat Jacob at pool.")
            n "She barely touches it. It drops."
            if _jacob_scommessa:
                $ via_cg()
                $ cg("Jacob at the bar solemnly drinking a bright pink alcohol-free cocktail with a pink paper umbrella in it, little finger raised; Sara on a stool laughing into her hand", "images/cg/ep3/d31_j5_ombrellino.webp")
                n "He goes behind the bar and makes it himself: grenadine, lemonade, a cherry, the umbrella. He drinks it standing up, little finger raised, without blinking."
                jacob "It's very good. Don't tell anyone it's very good."
                s "I'm telling everyone."
            else:
                jacob "Fine. Fine. You've grown up. It's horrible."
        "Miss it. Badly.":
            $ segna("jacob_2_sbagliata")
            n "She hits it with the edge of the cue. The white goes off somewhere on its own. Her ball doesn't even move."
            if _jacob_scommessa:
                $ interest("ex", 2, "Sara missed on purpose and chose the dance.")
                $ corruption(1, "Sara lost to Jacob on purpose to dance with him.")
                n "Jacob looks at the ball on the lip. Then at her. He doesn't say anything. He just pots the black, very gently."
                $ via_cg()
                ## Il lento con Jacob è un filmato di 15 s (Jody, 10/12), sostituisce la CG J6; l'audio è del video.
                $ filmato("images/video/ep3/d31_lento_jacob.webm")
                n "The jukebox plays the only song it knows. He holds her the way you'd hold something you'd already dropped once."
                n "She doesn't stand on his shoes. She doesn't need to any more."
                n "He doesn't say it. She can see him not saying it, all the way through the song."
            else:
                jacob "That was the worst shot I've ever seen. In my life. In anyone's life."
                s "I was aiming for the lamp."
                n "He pots the black and doesn't gloat, which is new."
    $ via_cg()
    $ cg("Sara and Jacob sitting side by side on the edge of the pool table with their cues across their knees, talking quietly under the low lamp", "images/cg/ep3/d31_j7_bordo_tavolo.webp")
    jacob "I'm not trying to get back the girl with the holdall, you know."
    s "Good. She's not coming back."
    jacob "I know. I've met the new one. I like her better at pool."
    sp "He cheated on me. I know that. I also know he's making me laugh."
    n "Both things sit in the room with them, and neither of them gets up to leave."
    $ via_cg()
    return True

label jacob_incontro_2_saluto:
    $ cg("Jacob alone in the doorway of his closed club, holding the door open and smiling", "images/cg/ep3/d31_jacob_porta.webp")
    $ suono("serranda")
    jacob "Same time next week? I'll practise."
    s "Practise losing."
    $ nota_sara("ex", "Pool in the back of his club, after closing. «I'll practise.»")
    $ via_cg()
    $ vai("strada", "On the way home — 11 p.m.")
    $ cg("Sara walking home alone under the street lamps with her hands in her coat pockets, a small private smile", "images/cg/ep3/d31_j8_ritorno.webp")
    n "She walks home the long way, past shop windows with nothing in them."
    sp "I'm not the girl with the holdall. Nobody's asking me to go back to anything."
    sp "It was just a good evening. In this life. The one I've got now."
    $ via_cg()
    return


## --- Incontro #3 · «Eleven Minutes» (Jody, 11/12/2026) ------------------------------------------
## Le scuse davanti al portone da cui Sara se ne andò: per le bugie, non per aver desiderato altre (A5).
## Credergli Jacob +2; «That's half of it.» Jacob +1 e Confidence +1. Nessun bacio. Restituisce True.

label jacob_incontro_3:
    $ jacob_incontri = max(jacob_incontri, 3)
    $ segna("jacob_incontro_3")
    $ vai("strada", "Another part of town — 8:30 p.m.")
    $ ambiente(None)
    $ musica("jacob_ricordi")
    n "He drives. He doesn't put any music on. After a while she stops asking where, because she's seen the bakery, and then the church."
    s "No. Jacob."
    jacob "You don't have to get out."
    n "She gets out."
    $ cg("Night on a quiet residential street: the freshly painted front door of an old apartment building under a street lamp, a stranger's bicycle beside it; Sara in her coat standing in front of it, seen from behind, Jacob by the parked car", "images/cg/ep3/d33_j1_portone.webp")
    n "It's only a door. They've painted it. There's somebody else's bicycle where hers used to be."
    s "Eleven minutes. That's how long it took me to pack."
    jacob "I know. I was sitting on the bath. I listened to every one of them."
    n "She didn't know that. She'd always thought he was asleep."
    $ via_cg()
    $ cg("Close shot by the old front door at night: Jacob, shaved head, hands in his jacket pockets, serious and not smiling; Sara in her coat facing him with her arms folded", "images/cg/ep3/d33_j2_scuse.webp")
    jacob "I lied to you. I don't mean once. I lied about where I was and who rang, and when you worked it out I told you that you were tired. That's the one I think about. I made you doubt your own head."
    jacob "I'm sorry for that. I've been meaning to say it at this door for four years."
    s "And the others? The women?"
    jacob "I could say I'm sorry I wanted them. You'd like it better. It'd be another lie."
    n "Upstairs somebody puts a light on in what used to be the kitchen."
    menu:
        sp "He's just said the truest thing he's ever said to me. I think."
        "«I believe you.»":
            $ segna("jacob_3_creduto")
            $ interest("ex", 2, "Sara believed Jacob's apology.")
            s "I believe you."
            n "He nods, and goes on nodding, and for once he hasn't got anything to put after it."
            jacob "I'd rather have that than the door."
        "«That's half of it.»":
            $ segna("jacob_3_meta")
            $ interest("ex", 1, "Sara heard Jacob out.")
            $ confidence(1, "Sara saw through half of Jacob's apology.")
            s "That's half of it. You're sorry you lied. You're not sorry it worked."
            n "He opens his mouth. Then he laughs, once, at the pavement."
            jacob "Four years ago you wouldn't have caught that."
            s "Four years ago you'd told me I was tired."
    $ via_cg()
    $ cg("Sara and Jacob sitting side by side on a low wall across the street from the old building, their shoulders an inch apart, looking up at one lit window", "images/cg/ep3/d33_j3_muretto.webp")
    jacob "I'd like to be somebody you see. That's all. A friend who's met you."
    $ nota_sara("ex", "He apologised outside the door I walked out of. For the lies.")
    n "They sit on the wall opposite with their shoulders an inch apart until the kitchen light goes out."
    call inizio_retroscena from jacob_3_retroscena
    rs "He'd driven past in the afternoon to see whether the door still looked sad enough. It didn't. He'd come anyway, at night."
    call fine_retroscena from jacob_3_fine_retroscena
    $ via_cg()
    return True
