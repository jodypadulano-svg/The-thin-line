## I terzi appuntamenti del mercoledì (giorno 38, Jody 16/12/2026): Daniel «A Different Life», Darius «A Paragraph»,
## Joanie «Not Sorry», Simon «The Brave One». Schede approvate: docs/narrative/giorno38-*-2026-12-16.md.
## Le chiama ep3_d38_uscita; Howard sta in howard_prima_notte.rpy, il quarto incontro di Jacob in jacob_incontri.rpy.
## Le soglie di baci e intimità si leggono dopo i punti della serata. Le parti esplicite sono segnaposto NSFW.

define eleanor = Character("Eleanor", color="#d9b0a3")
define victor = Character("Victor", color="#a9b48f")
define libraia = Character("Bookseller", color="#b9a7c9")


## ==========================================================================================
## Daniel · «A Different Life». Tetto Interest +10.
## ==========================================================================================

label appuntamento3_daniel:
    $ segna("daniel_appuntamento_3")
    ## I baci di prima si leggono adesso, prima che quello di stasera segni bacio_daniel.
    $ _bacio_prima = bool(fatto("bacio_daniel") or fatto("ep3_d35_bacio_daniel"))
    $ _bacio_lungo = bool(fatto("ep3_d35_bacio_daniel") and fatto("ep3_d35_stato_daniel") == "C" and abito_gala == "nero")
    $ vai("strada", "The corner of Sara's street — 7:45 p.m.")
    $ ambiente(None)
    $ musica("daniel_notte")
    $ cg("The corner of Sara's street at dusk under the first street lamps: Daniel standing beside his long dark car holding the passenger door open, not leaning on it; Sara walking towards him with her coat open over a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, a small amused smile", "images/cg/ep3/d38_d0_angolo.webp")
    n "He doesn't wait at the corner with the engine running. He gets out."
    da "You'll like them. They're rude, and they cook."
    s "What have you told them about me?"
    da "Your name."
    s "That's all?"
    da "I didn't want to spoil it for them."

    $ vai("casa_eleanor", "Eleanor and Victor's house — 8 p.m.")
    $ musica("ristorante")
    $ via_cg()
    $ cg("A warm, crowded dining room in a tall narrow house full of books: six places, short candles, a wine stain on the cloth; Eleanor, silver-haired and laughing, opening her arms to Sara in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything; Daniel beside her, Victor moving his chair to make room", "images/cg/ep3/d38_d1_tavola.webp")
    n "It's a tall, narrow house with books on the stairs. Six places at the table. Somebody has already spilled something, and nobody minds."
    da "This is Sara."
    n "That's the whole introduction. He says it the way you'd put a card face up on a table."
    eleanor "At last. Sit by me. Daniel, go away and be useful."
    n "Nobody asks what she does for him. Nobody asks whose she is. Eleanor puts a glass in her hand and Victor moves his chair to make room, and that's that. They've decided."
    sp "They think I'm with him. I should say something."
    sp "In a minute."
    eleanor "So. How did you two meet? He never tells us anything. We assumed he'd ordered you."
    n "Daniel looks at Sara over his glass. He's not going to help."
    menu:
        sp "Everyone's waiting, and they're all smiling."
        "«We're not together. We know each other through work.»":
            $ segna("ep3_d38_daniel_conoscenza", "chiarito")
            s "We're not together, actually. We know each other through work."
            eleanor "Oh! I'm so sorry. How disappointing for him."
            da "I bear up."
            n "It doesn't change anything. They go on passing her the bread first."
        "«At a dinner. He was rude about the wine.»":
            $ segna("ep3_d38_daniel_conoscenza", "equivoco")
            $ interest("daniel", 1, "Sara let his friends think what they liked.")
            s "At a dinner. He ordered for the whole table and dared me to disagree."
            victor "And did you?"
            s "I'm still deciding."
            n "It's all true. She hasn't told a single lie. She notices how carefully she hasn't."
        "«He looked at me across a table. I looked back.»":
            $ segna("ep3_d38_daniel_conoscenza", "alimentato")
            $ interest("daniel", 3, "Sara told his friends she had looked back.")
            $ corruption(1, "Sara let strangers believe she was with Daniel.")
            s "He looked at me across a table. I looked back. It's been going on for weeks."
            n "Eleanor puts her hand on her heart. Daniel doesn't move. Only his eyes do, and only for her."
            sp "That just came out. It came out as if I'd been saying it for years."
        "«My boyfriend introduced us, actually.»" if fatto("ep3_d35_sfotto") or fatto("ep3_d31_daniel_rincara"):
            $ segna("ep3_d38_daniel_conoscenza", "fidanzato")
            $ interest("daniel", 3, "Sara told the truth, and made the whole table laugh.")
            $ corruption(1, "Sara made a joke of how she met Daniel.")
            s "My boyfriend introduced us, actually."
            n "One second of silence. Then Victor roars, and Eleanor hits him with her napkin, and the whole table decides it's the best joke of the night."
            da "He did. I've never thanked him properly."
            sp "It's the only completely honest thing anyone's said all evening."
    n "Over the main course Sara tells them about the newsroom. About the man who comes in every Friday to renew an advert for a lost cat."
    s "And the cat's been home for a month. He told us himself. So I ask him why he's still paying for the—"
    victor "We had a cat like that! Nell, what was it called, the one that lived in the piano—"
    n "Daniel puts down his fork. He doesn't raise his voice. If anything he lowers it."
    $ via_cg()
    $ cg("The whole dinner table frozen and listening: Victor with his mouth half open, Eleanor leaning in, Daniel's fork laid down on his plate; Sara in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything in the middle of the picture with every face turned to her", "images/cg/ep3/d38_d2_let_her_finish.webp")
    da "Let her finish."
    n "Victor stops with his mouth open. The table stops with him. The candles seem to stop."
    n "And then they're all looking at her, five people, with their forks down, waiting to hear about a man and his cat."
    sp "He didn't speak for me. He just moved everyone else out of the way."
    if fatto("ep3_d37_hugo_ordina"):
        sp "Yesterday a man chose my lunch. Tonight a man's made a whole table wait for the end of my sentence."
    s "...For the advert. And he says, «Well. People ring.»"
    n "Nobody says anything. Eleanor is looking at her plate. Victor gets up and fills Sara's glass, and only hers."
    victor "I'm an oaf. Go on. Please."
    $ via_cg()
    $ cg("The candlelit dinner table in the tall narrow house: Victor on his feet holding his hands impossibly far apart to show the size of a fish, Eleanor rolling her eyes with her glass raised, Daniel leaning back amused; Sara in the close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers laughing with her elbows on the table", "images/cg/ep3/d38_d2b_pesce.webp")
    s "My turn to be rude. Everybody tells a story. One thing in it's a lie. We find it."
    eleanor "Oh, I like her."
    n "Victor's lie is the size of the fish. Eleanor's is her age. Then it's Daniel's turn, and the room leans in."
    da "My first board meeting. Eleven men, all older than my father. I was so frightened I put my tie in my soup."
    victor "The soup! There was no soup. Who has soup at a board meeting?"
    eleanor "It's the tie. He's never spilled anything in his life."
    $ cg("The end of a long dinner by candlelight: Daniel and Sara looking straight at each other across the table, his face almost still, hers about to smile, in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything; Eleanor between them looking from one to the other", "images/cg/ep3/d38_d3_gioco.webp")
    menu:
        sp "He's looking at me. He wants to know if I've got it."
        "«You weren't frightened.»":
            $ segna("ep3_d38_daniel_bugia")
            $ interest("daniel", 1, "Sara found the lie in his story.")
            s "There was soup. There was a tie. You weren't frightened."
            n "For a moment Daniel doesn't say anything at all."
            da "No. I wasn't."
            eleanor "Twenty years I've known that man, and it's taken you one dinner. Darling, you're the first one who's ever given him a game."
            n "He isn't annoyed. He looks like a man who's been handed back something he'd dropped on purpose."
        "«The soup.»":
            s "I'm with Victor. The soup."
            da "It was leek."
            n "Everybody groans. Eleanor leans over."
            eleanor "You let him have that one. I saw you. You can handle him, you know. Most of them can't."
    $ via_cg()
    $ cg("Close-up under the edge of a white tablecloth: Sara's phone glowing on the black trousers over her knees, her thumb still, the candlelit table out of focus above", "images/cg/ep3/d38_d4_messaggio.webp")
    n "{i}[nome_compagno]: We reached the mountain!! Mark's done nachos. Hope the book's being nice to you. Love you x{/i}"
    n "She reads it under the tablecloth. She reads it twice."
    sp "He's so happy. He's in a kitchen with four men and some nachos, and he's so happy."
    n "Nobody asks who it was. She writes back {i}Love you too. Beat the mountain x{/i}, and it's true, and she puts the phone away."
    if fatto("ep2_d24_gioco_daniel"):
        da "Where is he tonight?"
        s "Up a mountain. With elves."
        da "And where are you?"
        n "He asked her that once before, with his mouth at her ear and a band playing. She'd had an answer ready. Tonight she looks round the table instead."
        s "I'm not sure yet. It's nice, though."
    $ via_cg()
    eleanor "Bring her back. That's not a question, Daniel."
    if fatto("ep3_d38_daniel_conoscenza") != "chiarito":
        sp "I forgot to put them right. No. I didn't forget."

    $ vai("strada", "In Daniel's car — 10 p.m.")
    $ musica("daniel_notte")
    $ via_cg()
    $ cg("Close-up of Daniel's phone in his hand in the dark car: on the screen a candid photo of him and Sara at the candlelit table, both laughing, Sara in the dark-green lace top turned towards him with her eyes half shut", "images/cg/ep3/d38_d5_fotografia.webp")
    n "His phone lights up before they've reached the end of the street. Eleanor. A photograph, and no words."
    n "The two of them at the table. Sara's laughing at something off to the left. Daniel isn't looking at whatever it was."
    sp "I didn't know anyone had taken that. I didn't know I looked like that."
    da "What do you think Barnett would say, if he saw it?"
    menu:
        sp "It's a good photograph. That's the problem with it."
        "«He'd probably be hurt.»":
            $ segna("ep3_d38_daniel_foto", "ferito")
            s "He'd probably be hurt."
            n "Daniel nods, once, and puts the phone away in his jacket."
            da "Victor's fish was never that big, by the way. I was in the boat."
            n "He doesn't mention it again. She's grateful, and she notices that he knew she would be."
        "«He'd say we look nice.»":
            $ segna("ep3_d38_daniel_foto", "carini")
            $ interest("daniel", 1, "Sara liked the photograph.")
            s "He'd say we look nice. And he'd mean it."
            da "We do look nice."
        "«We could take a better one.»":
            $ segna("ep3_d38_daniel_foto", "migliore")
            $ interest("daniel", 3, "Sara wanted a better photograph of the two of them.")
            $ corruption(1, "Sara posed for a photograph with Daniel.")
            $ via_cg()
            $ cg("Daniel and Sara cheek to cheek in the front of his dark car at a red light, his arm holding the phone out, both faces lit red and laughing, Sara in the dark-green lace top, its fabric hugging her shoulders and bust", "images/cg/ep3/d38_d5b_migliore.webp")
            s "My eyes are half shut. We could take a better one."
            n "At the red light he holds the phone out at arm's length. She leans in. Her cheek's almost against his. She looks straight into the lens, and this time she knows exactly what she looks like."
            da "That one I'll keep."
    $ via_cg()
    $ cg("Night, inside Daniel's dark car stopped at the bottom of a hill under a green traffic light, the road splitting two ways in the headlights: Daniel with one hand on the wheel, turned towards Sara, calm, asking; Sara in the passenger seat in the close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, looking straight ahead through the windscreen, lips pressed together", "images/cg/ep3/d38_d5c_bivio.webp")
    n "At the bottom of the hill there are two ways to go. He stops, although the light's green."
    da "Come home with me."
    s "Is there something you want to show me?"
    da "No. No book, no view, no bottle I've been saving. I'd like you in my house. That's all it is."
    da "Or I'll take you back, and I'll have had a very good evening. I'm only going to ask once."
    menu:
        sp "He hasn't dressed it up at all. That makes it so much harder to pretend."
        "«Turn left.»":
            $ segna("ep3_d38_daniel_villa")
            n "She says it to the windscreen. He turns left."
        "«Take me home, Daniel.»":
            da "Home it is."
            n "He's as good as his word. He talks about Victor's fish the whole way, and at her corner he gets out to open the door."
            da "You were the best thing at that table. I'd have said so on the way there, but you'd have thought I wanted something."
    if fatto("ep3_d38_daniel_villa"):
        call appuntamento3_daniel_villa
        $ vai("strada", "The corner of Sara's street — " + ("11:50 p.m." if fatto("ep3_d38_tardi") else "11:15 p.m."))
        $ musica("daniel_notte")
        da "I'll stop at the corner."
    if fatto("ep3_d38_daniel_conoscenza") == "alimentato" or (fatto("ep3_d38_daniel_foto") == "migliore" and fatto("ep3_d38_daniel_conoscenza") != "chiarito"):
        sp "Five people think I live in a different life. I keep checking whether it's the wrong one."
    else:
        sp "It's strange how easy they were. I kept waiting to be found out, and there was nothing to find."
    if fatto("ep3_d38_daniel_bugia"):
        call inizio_retroscena
        ## Se rientra tardi Josh è già in casa, con la luce accesa.
        if fatto("ep3_d38_tardi"):
            rs "Eleanor rings while he's still parked at the corner. «Well?» she says. «She found the lie,» he says."
        else:
            rs "Eleanor rings while he's still parked at the corner. «Well?» she says. Daniel watches a light go on in her building. «She found the lie,» he says."
        call fine_retroscena
    $ musica(None)
    return True


label appuntamento3_daniel_villa:
    $ vai("villa_daniel", "Daniel's villa — 10:25 p.m.")
    $ musica("daniel_villa")
    $ cg("The great room of a modern villa almost in the dark, a single lamp lit, the lights of the valley spread out behind the glass wall; Sara in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything alone in the middle of the empty floor", "images/cg/ep3/d38_d6_villa.webp")
    n "She's only ever seen this room with a hundred people in it. He turns on one lamp. It's enormous, and it's very quiet, and it's just a house."
    if fatto("ep1_d13_cerniera"):
        sp "That's the terrace. That's where he did up my zip."
    else:
        sp "That's the terrace. He put his jacket on me out there, and I smelled of him all the way home."
    s "Do you ever get lonely in here?"
    da "No. But I've started noticing when it's empty."
    n "He doesn't come any closer. He leans on the back of the sofa with his hands in his pockets, and waits to see what she'll do with all that room."
    $ _d38_bacio = False
    if _bacio_prima:
        ## La voce dalla terrazza ha interrotto il bacio del 35: chi l'ha baciato solo il 31 non la conosce.
        if fatto("ep3_d35_bacio_daniel"):
            $ _d38_pensiero = "Nobody's going to call him from a terrace this time."
        else:
            $ _d38_pensiero = "He's waiting. He'd wait all night. He'd drive me home and never mention it."
        menu:
            sp "[_d38_pensiero]"
            "Kiss him.":
                $ _d38_bacio = True
                $ segna("ep3_d38_daniel_bacio", "altro")
                $ interest("daniel", 3, "Sara kissed Daniel in his house.")
                $ corruption(2, "Sara kissed Daniel in his house.")
                $ via_cg()
                $ cg("Daniel and Sara on a low sofa with a single lamp behind them, the valley lights beyond the glass: she, in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything, holds his face in both hands, her forehead against his, laughing with her eyes closed", "images/cg/ep3/d38_d7_divano.webp")
                if fatto("ep3_d35_bacio_daniel"):
                    n "It's slower than the other times. There's no car waiting and no party, and nobody's counting. She laughs against his mouth, for no reason except that it's nice."
                else:
                    n "It's slower than the last time. Nobody's counting. She laughs against his mouth, for no reason except that it's nice."
                da "What?"
                s "Nothing. I'm just here."
            "«I only wanted to see the house.»":
                pass
    elif valore_interest("daniel") > 50 and sara_corruption > 50:
        if fatto("ep3_d38_daniel_conoscenza") == "alimentato":
            $ _d38_pensiero = "I told them I'd looked back. I could do it now. I could stop saying it and do it."
        else:
            $ _d38_pensiero = "He's waiting. He'd wait all night. He'd drive me home and never mention it."
        menu:
            sp "[_d38_pensiero]"
            "Cross the room.":
                $ _d38_bacio = True
                $ segna("ep3_d38_daniel_bacio", "primo")
                $ segna("bacio_daniel")
                $ tappa("daniel", 3)
                $ interest("daniel", 3, "Sara crossed the room and kissed Daniel.")
                $ corruption(2, "Sara kissed Daniel for the first time.")
                $ via_cg()
                $ filmato("images/video/ep3/d38_v_daniel_primo_bacio.webm")
                $ cg("Last frame of the video d38_v_daniel_primo_bacio", "images/cg/ep3/d38_v_daniel_primo_bacio_fine.webp")
                s "You didn't move."
                da "I wanted to be sure it was you."
                sp "It was me. Every single step of it."
            "Stay where you are.":
                pass
    if not _d38_bacio:
        n "They drink a glass of water each, like people after a long walk, and she tells him what she'd change about the room. All of it, it turns out."
        da "Write it down. I'm serious."
        n "When she looks for her coat he already has it."
        $ via_cg()
        return
    ## Il bacio alla villa fa rientrare tardi (Jody, 16/12).
    $ segna(appuntamento_flag_tardi())
    ## Tappa 6b: solo con un bacio prima del 38 e uno stasera, dopo i punti della serata.
    if _bacio_prima and valore_interest("daniel") >= 55 and sara_corruption >= 48 and not fatto("daniel_tocco"):
        call appuntamento3_daniel_tocco
    $ via_cg()
    $ cg("The entrance of the dark villa: Daniel holding Sara's coat open behind her, her dark-green lace top clinging to her figure, both seen from the side, the valley lights in the glass", "images/cg/ep3/d38_d8_cappotto.webp")
    n "The clock on the wall has a very quiet tick. She's been looking at it. She didn't know she had, until he turns his head and looks at it too."
    da "Twenty past eleven. He'll be packing up his dice."
    s "I could..."
    da "No. I don't want what's left of an evening. I've got no use for twenty minutes of you."
    n "He says it kindly. He gets her coat, and holds it, and she puts her arms in it without feeling them."
    if fatto("ep3_d38_daniel_tocco"):
        da "Next time, Sara, I don't want you looking at the clock."
        sp "Next time. He's already decided what it's going to be. And I haven't said no."
    $ via_cg()
    return


## «The Last Few Inches». Una volta sola, scena capitale (Jody, 16/12). La scelta è di Sara; la parte esplicita è il
## segnaposto d38_daniel_tocco (docs/nsfw/brief/d38_daniel_tocco.md).
label appuntamento3_daniel_tocco:
    n "He goes over to the shelf and puts a record on. Not loud. A piano, and then a woman's voice, low and close."
    sp "Track nine. He didn't even look for it. It was already on the right side."
    da "I told you. I always skip straight to this one."
    if _bacio_lungo:
        da "You owe me two seconds."
        s "{i}I{/i} owe you?"
        da "Magnus's garden. Somebody called my name. I've been counting them ever since."
        n "She remembers. She remembers exactly how far away his hand was."
    elif fatto("ep3_d35_bacio_daniel"):
        da "Last time I had a toast to give."
        s "Four minutes. You counted."
        da "I've got longer tonight."
    else:
        da "On your doorstep you kissed me and walked away. You didn't look back."
        s "If I'd looked back I'd have done it again."
        da "I know. I sat in the car for ten minutes, knowing it."
    n "His hand comes up her side, slowly, over the green lace. It gets as far as her ribs. And it stops."
    n "He doesn't look down. He looks at her."
    da "Say no, and I'll get your coat. And I'll still have had the best evening of the year."
    $ musica(None)
    $ suono("battito")
    sp "Nobody but my boyfriend has ever touched me there. Not once."
    sp "He knows exactly what he is. So do I."
    sp "And right now I don't want to know if it's right. I want to know what it feels like."
    sp "A few more inches, and they won't be only [nome_compagno]'s any more."
    $ renpy.pause(1.5)
    menu:
        sp "It's only a few inches. I could live my whole life on this side of them."
        "Don't stop him.\n{size=-8}{i}This changes things between Sara and Daniel. For good.{/i}{/size}":
            n "She doesn't say anything. She lets her hands go slack on top of his, and lets the record carry them."
            $ via_cg()
            ## V-D2 in quattro spezzoni (circa 14 s l'uno). Dopo ogni spezzone una scelta a due strade:
            ## «It feels so wrong.» interrompe tutto; l'altra prosegue con tre pensieri (paragoni con
            ## [nome_compagno] ed esaltazioni di Daniel, 12 in tutto). Gli effetti si applicano solo
            ## se Sara arriva in fondo. Se un file manca ancora, filmato() lo salta.
            $ musica("daniel_wins")
            $ filmato("images/video/ep3/d38_v_daniel_tocco_1.webm", stop_music=False)
            $ cg("Last frame of V-D2 clip 1: Sara and Daniel in the great room of his villa", "images/cg/ep3/d38_v_daniel_tocco_1_fine.webp")
            menu:
                sp "It's only a dance. ...Isn't it?"
                "It feels so wrong.":
                    jump appuntamento3_daniel_tocco_sbagliato
                "Let him.":
                    pass
            sp "Daniel moves like he owns the floor, and still asks it nicely."
            sp "[nome_compagno] holds me as if I might break. Daniel holds me as if he knows I won't."
            sp "He smells of cedar and something warm I can't name. I could pick him out in a dark room."
            $ filmato("images/video/ep3/d38_v_daniel_tocco_2.webm", stop_music=False)
            $ cg("Last frame of V-D2 clip 2: Sara and Daniel in the great room of his villa", "images/cg/ep3/d38_v_daniel_tocco_2_fine.webp")
            menu:
                sp "His hands are rising, and I'm so confused. Do I let him carry on, or don't I?"
                "It feels so wrong.":
                    jump appuntamento3_daniel_tocco_sbagliato
                "Let him.":
                    pass
            sp "[nome_compagno] would have asked three times by now. Daniel hasn't asked once, and I've never felt more asked."
            sp "Those hands sign contracts that move whole companies. And they're moving this slowly for me."
            sp "Nobody's ever been this patient with me. Nobody's ever made patience feel like a compliment."
            $ filmato("images/video/ep3/d38_v_daniel_tocco_3.webm", stop_music=False)
            $ cg("Last frame of V-D2 clip 3: Sara and Daniel in the great room of his villa", "images/cg/ep3/d38_v_daniel_tocco_3_fine.webp")
            menu:
                sp "He's really going to do it."
                "It feels so wrong.":
                    jump appuntamento3_daniel_tocco_sbagliato
                "Let him.":
                    pass
            sp "[nome_compagno] would be fidgeting by now. Daniel doesn't fidget. He waits, and the waiting is the best thing he does."
            sp "At that party every eye was on him. All of it is on me now."
            sp "Every woman in that villa would trade places with me. I know she would. I'm not giving it to her."
            $ filmato("images/video/ep3/d38_v_daniel_tocco_4.webm", stop_music=False)
            $ cg("Last frame of V-D2 clip 4: Sara and Daniel in the great room of his villa", "images/cg/ep3/d38_v_daniel_tocco_4_fine.webp")
            menu:
                sp "I've never felt like this. I ought to say something."
                "It feels so wrong.":
                    jump appuntamento3_daniel_tocco_sbagliato
                "Let him.":
                    pass
            sp "[nome_compagno] has never once made me feel like the most dangerous thing in a room. Daniel does it just by looking at my face."
            sp "He could have anyone, and he's here, with his hands on me, and he hasn't looked anywhere but my face."
            sp "You want my breasts? Take them."
            ## Quinto spezzone, senza bivio: il palpaggio e il bacio che chiude (circa 26 s).
            $ filmato("images/video/ep3/d38_v_daniel_tocco_5.webm", stop_music=False)
            $ cg("Last frame of V-D2 clip 5: Sara and Daniel in the great room of his villa", "images/cg/ep3/d38_v_daniel_tocco_5_fine.webp")
            $ segna("daniel_tocco")
            $ segna("ep3_d38_daniel_tocco")
            $ corruption(5, "Sara let Daniel's hands find her breasts.")
            $ confidence(2, "Sara decided, and did it.")
            $ segreto("daniel_tocco", "I didn't stop him. I didn't want to.", sospetto=0)
            $ musica("daniel_villa")
            call scena_nsfw("d38_daniel_tocco")
            $ via_cg()
            $ cg("Sara in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything on the low sofa in the lamplight, her forehead resting on Daniel's shoulder, her eyes open and a smile she isn't hiding; his head bent towards hers", "images/cg/ep3/d38_d9_dopo.webp")
            n "The record finished a while ago. The needle is ticking round and round in the last groove, and neither of them has got up."
            n "Daniel always has the next sentence ready. She waits for it. It takes him a long time."
            da "There you are."
            sp "Nobody took anything. I gave it to him. I keep turning it over, and it keeps being true."
            sp "I thought I'd feel like somebody else. I feel like me, with the lights on."
        "«This is enough. This is lovely.»":
            da "Then it's enough."
            n "He takes his hand away as carefully as he'd put it there, and the song goes on without them."
            $ musica("daniel_villa")
    return

## Sara interrompe la scena di V-D2 («It feels so wrong.»): nessun effetto, come «This is enough».
label appuntamento3_daniel_tocco_sbagliato:
    $ musica(None)
    s "Stop. Please. I'm sorry. I can't."
    n "His hands are gone before she's finished the word. He steps back, and he doesn't look hurt. He looks like a man who has heard a no and means to honour it."
    da "Then that's all it is. Tonight was already more than I'd asked for."
    n "The needle ticks round and round in the last groove of the record."
    sp "It feels so wrong. And I can still feel exactly where his hands were."
    $ musica("daniel_villa")
    return


## A casa dopo la tappa 6b: lo specchio, la scusa, le mani di Josh. Il giorno finisce qui, senza telefono.
label appuntamento3_daniel_specchio:
    $ vai("casa", "Home — Wednesday, 11:50 p.m.")
    $ ambiente(None)
    $ musica(None)
    $ cg("Sara seen in the bathroom mirror at night in a close-fitting dark-green lace top with a high mock neckline and short sleeves, fully lined so nothing shows through, tucked into high-waisted black trousers, the fabric clinging to her figure and her large bust without baring anything, one hand resting at the hem of the lace top as if about to lift it but not doing it, the other arm loose at her side, looking at her own face", "images/cg/ep3/d38_d10_specchio.webp")
    n "She locks the bathroom door and looks at herself in the mirror. Same face. Same green lace."
    n "Under it she can still feel exactly where his hands were, as if they'd left something there and kept the key."
    sp "They were mine this morning. I'm not sure whose they are now. I like not being sure."
    c "Babe? You in there? How was the book?"
    $ suspicion(2, "Sara came home after him.")
    call ep3_d38_voci
    s "She made up her mind."
    c "About time!"
    $ via_cg()
    $ vai("camera", "Home — Wednesday night")
    $ musica("notte")
    call ep3_d38_chat("daniel", (("daniel", d38_riga_notte("daniel", 3)),), D38_ORA_NOTTE_TARDI)
    $ cg("The bedroom in the dark, a line of street light across the duvet: Josh asleep-warm behind Sara with his arms round her waist; Sara on her side in her sage green top, eyes open, holding both his hands where they are against her stomach, thoughtful, not sad", "images/cg/ep3/d38_d16_abbraccio.webp")
    n "In the dark [nome_compagno] puts his arms round her waist from behind, the way he has every night for years. Sara takes hold of both his hands, and keeps them where they are."
    sp "He smells of nachos. I love him. Both of those are still true."
    sp "It's just that there's another true thing now."
    $ musica(None)
    scene bg nero with fade
    $ renpy.pause(2.0)
    return


## ==========================================================================================
## Darius · «A Paragraph». Solo amici. Josh lo sa: niente Corruption, segreto o Suspicion.
## ==========================================================================================

label appuntamento3_amico:
    $ segna("darius_appuntamento_3")
    $ vai("libreria", "A second-hand bookshop — Wednesday, 7:30 p.m.")
    $ ambiente(None)
    $ musica("darius_caffe")
    ## «Something you can be looked at in» lo dice Darius il 37, solo a chi accetta.
    if fatto("ep3_d37_darius_invito") == "accettato":
        n "She's changed twice. Something you can be looked at in. She's decided that means something with pockets."
    else:
        n "She's changed twice. She's settled on something with pockets."
    $ cg("Outside a second-hand bookshop at dusk, its window lit with four books on display: Darius leaning under the faded awning eating a pear; Sara arriving with her bag on her shoulder, her hands in her pockets, eyebrows raised", "images/cg/ep3/d38_a0_pera.webp")
    n "Darius is outside under the awning, eating a pear, as if people did."
    dr "You came. You brought a bag. I said bring nothing."
    s "It's a bag. It's got keys in it."
    dr "Fine. But if there's a notebook in there, you didn't hear it from me that you'd be needing one."
    s "Needing one for what?"
    dr "Pear?"
    $ via_cg()
    $ cg("The back room of a second-hand bookshop in the evening: mismatched chairs, thirty people in coats, a microphone standing on a fruit crate under a reading lamp; the bookseller with a clipboard looking up at Sara and Darius in the doorway", "images/cg/ep3/d38_a1_libreria.webp")
    n "It's one of those shops that goes on further than it should. At the back they've pushed the shelves apart and put out every chair they own, and none of them match."
    n "The woman with the clipboard puts in the window only what she'd like to read herself. Tonight there are four books in it."
    if ep3_articolo_taglio:
        libraia "You're the one who wrote about us. I've got it by the till. My sister's got it on her fridge."
    if ep3_articolo_taglio == "personale" and not fatto("ep3_d31_dedica_tagliata"):
        libraia "«For M., who always reads the ending first.» I've had four people in asking for that book. I tell them you've got it."
    if not ep3_articolo_taglio:
        libraia "Collins. From the paper. I know your name. You're the one whose pieces sound as if somebody's in the room."
    sp "She knows my name. From the top of a page. Not from anybody introducing me."
    libraia "I'm glad. We don't often get a real one."
    s "A real what?"
    n "But she's already gone to find another chair."
    $ via_cg()
    $ cg("Sara and Darius side by side at the very back of the bookshop, knees against a shelf of old cookery books, heads together, whispering, trying not to laugh", "images/cg/ep3/d38_a2_facce.webp")
    n "They sit at the back, knees against the Cookery section."
    dr "Grey scarf. Second row. Go."
    s "He's reading tonight. He's told everybody he isn't nervous. He's told them twice."
    dr "His wife?"
    s "She's got a copy in her handbag, in case he drops his. She's read it more times than he has."
    dr "That's nearly nice. Are you ill?"
    s "Your turn. The girl by the fire exit."
    dr "She's come to read something about her ex. He's here. He's brought his mum."
    n "The man in the grey scarf gets up and reads a poem about his dishwasher. He drops a page. A hand comes up out of the second row with another one."
    n "Darius turns his head very slowly and stares at Sara."
    s "I know."
    dr "I'm a bit scared of you."
    libraia "Next. Sara Collins."
    n "People start to clap. Sara claps too. It takes her about four claps."
    s "Darius."
    dr "Mm."
    s "Darius, what have you done?"
    dr "I put your name down. On Monday."
    s "You never asked me!"
    dr "You'd have said no. And then you'd have thought about it for a year."
    if fatto("ep3_d37_darius_invito") == "aperto":
        dr "On Monday you hadn't even said you'd come. I had a very bad Tuesday."
    dr "It's one paragraph. Two minutes. Or it's nothing, and I tell her you've lost your voice, and we go and get chips. I mean it. I won't even do the face."
    if fatto("ep2_d24_darius_pagine"):
        n "He holds out an index card. It's her own opening, copied out in pencil, in his terrible handwriting. The corners have gone soft."
        sp "He's been carrying that about."
    else:
        n "Her notebook's in the bag. Of course it is. The first page has been the first page for so long that she doesn't need to look at it."
    ## Buchi CG 18/12: resta la CG delle facce in fondo alla sala anche durante la scelta e il ramo «Chips».
    menu:
        sp "Thirty people. None of them love me. None of them have to be nice."
        "Get up.":
            $ segna("ep3_d38_darius_lettura", "leggere")
            $ confidence(1, "Sara read her own words into a microphone.")
            $ interest("amico", 2, "Sara got up and read.")
            $ via_cg()
            $ cg("Sara at a microphone in the back room of the bookshop, lit by a reading lamp, a sheet of paper just trembling in her hands, her eyes lifted towards the listening backs of heads", "images/cg/ep3/d38_a3_microfono.webp")
            n "It's nine steps. The microphone's too high, and nobody comes to help, so she bends it down herself."
            s "Hello. This is the start of something. It hasn't got an end."
            n "{i}She had been standing at the door for so long that she knew its faults by heart. The scratch beside the lock. The place where the paint had given up.{/i}"
            n "{i}People asked her what was on the other side, and she told them, politely, that she had no idea. It was the only lie she had ever told well.{/i}"
            n "She hears the room go quiet at {i}politely{/i}. It isn't the quiet of people being kind. It's the quiet of people who want to know."
            n "Then it's over, and somebody breathes, and the clapping starts in the middle and goes outwards."
            sp "I did that. With forty seconds and a door."
        "«You read it.»":
            $ segna("ep3_d38_darius_lettura", "lui")
            $ interest("amico", 1, "Sara made Darius read it.")
            s "You read it. You put my name down, you can do the standing up."
            dr "...That's fair. That's horrible, but it's fair."
            $ via_cg()
            $ cg("Darius at the microphone in the back room of the bookshop, completely serious, holding a sheet of paper in both hands; Sara small in the last row, her hand over her mouth", "images/cg/ep3/d38_a4_darius_legge.webp")
            n "He doesn't do a voice. She'd been sure he'd do a voice. He reads it slowly and quite badly, and he stops exactly where she'd have stopped."
            n "{i}...It was the only lie she had ever told well.{/i}"
            dr "That's not mine, by the way. I'd never have thought of «politely». It's hers. She's at the back, by Cookery, pretending to be a shelf."
            n "Thirty people turn round."
            sp "So that's what it sounds like. From outside."
        "«Chips.»":
            $ segna("ep3_d38_darius_lettura", "rifiuta")
            s "Chips."
            dr "Chips it is."
            n "He goes up to the woman with the clipboard and says something in her ear, and she nods, and reads out another name. That's all. Nobody dies."
            n "He doesn't do the face. She watches him not do it, all the way back to his chair."
            n "At the door the bookseller stops them."
    $ via_cg()
    if fatto("ep3_d38_darius_lettura") != "rifiuta":
        $ via_cg()
        $ cg("A tiny woman of eighty-four leaning on a stick among the bookshop's shelves, looking up at Sara with complete seriousness; Sara holding a mug of wine, bending down to hear her", "images/cg/ep3/d38_a5_anziana.webp")
        n "Afterwards there's wine in mugs. A very small, very old woman with a stick comes straight across the room, and people get out of her way."
        "Old woman" "The door. Where can I buy it?"
        s "Oh, you can't. It isn't finished. It isn't anything yet."
        "Old woman" "Then finish it. I'm eighty-four."
        n "She doesn't smile. She's not being charming. She writes {i}Sara Collins{/i} on the back of her hand with a biro, and checks the spelling."
    if fatto("ep3_d38_darius_lettura") == "rifiuta":
        $ cg("The back room of a second-hand bookshop in the evening: mismatched chairs, thirty people in coats, a microphone standing on a fruit crate under a reading lamp; the bookseller with a clipboard looking up at Sara and Darius in the doorway", "images/cg/ep3/d38_a1_libreria.webp")
        libraia "Next time, then. I'll keep your name on the list. Writers always want a second go at saying yes."
        s "I'm not really a—"
        libraia "You are. I'd put you in the window."
    sp "She said it as if it were a job. As if it were a thing I already was, and everyone knew, and nobody had thought to tell me."
    $ via_cg()
    $ vai("strada", "A doorway in the rain — 10:15 p.m.")
    $ ambiente("pioggia_auto")
    $ via_cg()
    $ cg("A narrow doorway at night behind a curtain of rain: Sara and Darius shoulder to shoulder under one coat held over both their heads, a paper cone of chips between them", "images/cg/ep3/d38_a6_portone.webp")
    n "It starts between the chip shop and the corner, all of it at once. They make it as far as a doorway that's meant for one person and a milk bottle."
    dr "One coat. Two idiots."
    n "He holds it over both their heads with one hand and the chips with the other. It smells of vinegar and wet wool. It's the least romantic thing that's ever happened to anyone."
    if fatto("ep3_d38_darius_lettura") != "rifiuta":
        dr "Can I say something about the paragraph?"
        s "No."
        dr "«Politely.»"
        s "Don't you dare."
        dr "I'd cut it."
    if fatto("ep3_d38_darius_lettura") == "leggere":
        s "It's the best word in it! It's the whole woman! The room went quiet on it!"
    if fatto("ep3_d38_darius_lettura") == "lui":
        s "It's the best word in it! You told thirty people you'd never have thought of it!"
    if fatto("ep3_d38_darius_lettura") != "rifiuta":
        dr "I know. I just wanted to see what you'd do."
        n "She opens her mouth, and shuts it again, and takes the biggest chip."
    if fatto("ep3_d38_darius_lettura") == "rifiuta":
        dr "For what it's worth, I'd have been sick. If anybody'd put {i}my{/i} name down."
        s "Then why did you do it to me?"
        dr "Because you wouldn't have been."
    s "Do you ever bring anyone to these things?"
    dr "No."
    s "Nobody? Ever?"
    dr "The people I meet aren't really bookshop people."
    s "What people?"
    dr "Eat your chips, Collins."
    sp "Collins. Like the woman with the clipboard. He's never called me that before."
    n "They wait for the rain to get bored. It takes twenty minutes. Nobody tries to fill them."
    dr "Tell him everything. He'll want the dishwasher."
    s "You could come up and tell him yourself."
    dr "No. It's yours. You tell it."
    $ via_cg()
    $ ambiente(None)
    return True


## A casa, al posto del rientro comune: Sara racconta tutto a Josh.
label appuntamento3_amico_casa:
    $ vai("casa", "Home — Wednesday, 11:40 p.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The living room late at night: Sara with wet hair and a towel round her neck, acting out somebody at an invisible microphone; Josh on the sofa still in his coat, crying with laughter", "images/cg/ep3/d38_a7_racconto.webp")
    if fatto("ep3_d37_darius_cena") == "darius":
        c "How was it? No, wait, coat. No. How was it?"
    n "She's towelling her hair when [nome_compagno] comes in. She's told him about the dishwasher before he's got his coat off."
    c "He had a {i}spare{/i}?"
    s "She had a spare. In her handbag."
    c "That's the most beautiful thing I've ever heard."
    if fatto("ep3_d38_darius_lettura") == "leggere":
        s "And then they called my name."
    if fatto("ep3_d38_darius_lettura") == "leggere" and fatto("ep3_d37_darius_invito") == "accettato":
        c "I {i}told{/i} you not to let him. I told you this morning!"
    if fatto("ep3_d38_darius_lettura") == "leggere":
        c "What? Why? ...Did you read? You {i}read{/i}? Out loud? What did you read?"
        s "A paragraph."
    if fatto("ep3_d38_darius_lettura") == "lui":
        s "And then they called my name. And I made Darius do it."
        c "Ha! Good. Serves him right. Did he do a voice?"
        s "No. He didn't."
    if fatto("ep3_d38_darius_lettura") == "rifiuta":
        s "And then they called my name, and I said chips."
        c "I'd have said chips. I'd have said chips before they got to the surname."
    if fatto("ep3_d38_darius_lettura") != "rifiuta":
        s "An old lady wanted to know where she could buy it."
        c "You're joking. Sara! That's... She wanted to {i}buy{/i} it!"
    n "He's so proud that he has to walk round the sofa. He does a whole lap."
    c "And he just put your name down? Without asking you?"
    s "Without asking me."
    n "[nome_compagno] shakes his head, smiling. Then he goes on smiling, a little longer than he needs to."
    c "I'd never have dared."
    sp "No. You'd have asked me if I was sure. You'd have asked so kindly that I wouldn't have been."
    n "She puts her wet head on his shoulder, and he says {i}eugh{/i}, and doesn't move."
    if fatto("ep3_d38_darius_lettura") == "leggere":
        sp "I'm eighty-four, she said. I should probably get on with it."
    $ via_cg()
    return


## ==========================================================================================
## Joanie · «Not Sorry». Sara resta a dormire; Josh lo sa. Nessuna tocca l'altra.
## ==========================================================================================

init python:
    def joanie_storie():
        """Chi Sara sta vedendo davvero, per Joanie: seconda uscita vissuta (Jacob la terza), percorso aperto."""
        chi = [k for k, f in (("daniel", "daniel_appuntamento_2"), ("simon", "simon_appuntamento_2"), ("ex", "jacob_incontro_3")) if fatto(f)]
        return [k for k in chi if not percorso(k).chiuso]


label appuntamento3_amica:
    $ segna("joanie_appuntamento_3")
    $ _storie = joanie_storie()
    ## Letto prima dei punti della serata. Con entrambe le condizioni valgono gli occhiolini.
    $ _joanie_chiede = bool(sara_bad_girl or sara_corruption > 70)
    $ _joanie_occhiolini = bool(sara_bad_girl)
    $ vai("casa_joanie", "Joanie's flat — Wednesday, 7:45 p.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("Joanie in the doorway of her flat with two bags of take-away stacked under her chin, a bottle under her arm and only one sock on; Sara on the landing with an overnight bag, laughing", "images/cg/ep3/d38_j1_porta.webp")
    n "Joanie opens the door with her elbow. She's holding two bags of take-away and a bottle, and she's got one sock on."
    ch "Did you bring a toothbrush?"
    s "I brought a toothbrush."
    ch "I'd already unwrapped you one. Now you've got two. You live here."
    if fatto("ep3_d31_scusa_joanie") or fatto("ep2_d24_scusa_joanie"):
        sp "«I was at Joanie's.» I've said it so often that it feels odd to be here."
    ch "Last Wednesday I told you to go and get something real. I gave you a week."
    s "You gave me a deadline."
    ch "And?"
    s "Can I take my coat off?"
    ch "You can take your coat off."
    n "The pyjamas have foxes on them. Joanie's had them since before either of them had a job. They're exactly the same height, and they've been stealing each other's clothes since they were nineteen."
    s "These are mine."
    ch "They were yours. There's a statute of limitations on foxes."
    if howard_pigiama == "howard":
        sp "I've got silk ones, as it happens. They're in a drawer at Howard's. I think I'll leave that for another evening."
    $ via_cg()
    $ cg("Joanie's living-room carpet with open take-away cartons and an old black-and-white film on the screen: Joanie cross-legged with Sara's bare foot in her lap, painting the toenails red, tongue between her teeth; Sara in fox pyjamas leaning back on her hands", "images/cg/ep3/d38_j2_smalto.webp")
    n "There's a film on. It's in black and white, and somebody's just been handed a telegram. Neither of them has seen his face yet."
    ch "Foot."
    n "Sara gives her a foot. Joanie puts it in her lap and bends over it like a watchmaker."
    s "What's that one called?"
    n "Joanie turns the little bottle upside down to read it."
    ch "«Not Sorry.»"
    s "It's red."
    ch "It's {i}very{/i} red. Don't move."
    s "For how long?"
    ch "Till I say."
    n "So she doesn't. The noodles are just out of reach. Joanie notices, and passes her the box without looking up, and goes back to the little toe."
    sp "I haven't decided anything for ten minutes. Not one thing. I'd no idea how tired I was of it."
    ch "Other foot."
    $ via_cg()
    $ cg("Close-up of an old television screen: a black-and-white film, a woman in an evening dress stopped halfway down a staircase, a man at the bottom looking up at her", "images/cg/ep3/d38_j3_scala.webp")
    n "On the screen a woman stops halfway down a staircase. There's a man at the bottom, looking up. She was about to say something, and you can see it go."
    ch "There. That. Who does that to you?"
    s "Does what?"
    ch "Makes you forget the end of your own sentence."
    n "She says it to Sara's foot. The brush has stopped moving."
    $ via_cg()
    $ cg("Joanie's living-room carpet by the light of the black-and-white film: Joanie with the nail-varnish brush stopped above Sara's foot, looking up at her, serious and soft for once; Sara in fox pyjamas, caught, her mouth just open", "images/cg/ep3/d38_j3a_domanda.webp")
    $ _persona = None
    menu:
        sp "She said something real. She gave me a week."
        "«Daniel.»" if "daniel" in _storie:
            $ _persona = "daniel"
            s "Daniel. He waits. I'll be halfway through a sentence and he just... waits for the rest of it. As if he'd cancelled everything else."
            ch "And you?"
            s "I can hear my own earrings."
            if fatto("bacio_daniel") or fatto("ep3_d35_bacio_daniel"):
                ch "And that's {i}before{/i} he's kissed you."
                s "That's before he's put his glass down."
        "«Simon.»" if "simon" in _storie:
            $ _persona = "simon"
            s "Simon. When he fixes my shoulders. It's two fingers. He's only moving a shoulder blade, and I forget what number I'm on."
            if fatto("ep2_d19_sa_di_simon"):
                ch "He counts under his breath. Have you noticed? When he's trying to be good."
                s "{i}Jo.{/i}"
                ch "What? I'm only saying he's trying."
            else:
                n "Joanie goes very carefully round the edge of a nail. It takes her longer than the others did."
                ch "Two fingers. Yeah. I can see how that would do it."
                sp "She can. I've seen how she can. Neither of us says so."
        "«Jacob.»" if "ex" in _storie:
            $ _persona = "ex"
            s "Jacob. He remembers things. What I ordered. What I had on. I'd forgotten I was somebody people remembered."
            ch "I remember you."
            s "You remember me being sick in a bin."
            ch "It was a very good bin."
        "«[nome_compagno].»":
            $ _persona = "josh"
            $ interest("amica", 1, "Sara told Joanie the truth about [nome_compagno].")
            s "[nome_compagno]. When he reads the rulebook in bed. He does all the voices under his breath. He thinks I'm asleep."
            n "Joanie smiles. It's a real one. She likes him, she always has."
            ch "That's lovely."
            n "She screws the top back on the bottle."
            ch "Are there any prawn crackers left?"
            sp "She asked. I answered. And then she asked about the prawn crackers."
        "«Nobody. Not lately.»":
            $ _persona = "nessuno"
            $ interest("amica", 1, "Sara told Joanie there was nobody.")
            s "Nobody. Not lately."
            n "Joanie doesn't laugh. She blows on Sara's toes, one after the other, all five."
            ch "Someone's going to. And I want to be told before your mum."
            s "Why would I tell my {i}mum{/i}?"
            ch "Good. That's settled."
    $ segna("ep3_d38_joanie_effetto", _persona)
    if _persona in ("daniel", "simon", "ex"):
        $ interest("amica", 2, "Sara told Joanie who stops her in the middle of a sentence.")
        $ corruption(1, "Sara said it out loud, to Joanie.")
        $ cg("Joanie on the carpet with the nail-varnish brush forgotten in mid-air, blushing up to her ears, a drop of red on her own wrist, listening to Sara with her lips slightly parted", "images/cg/ep3/d38_j4_ascolta.webp")
        n "The colour has come up Joanie's neck, all the way to her ears. There's varnish on the carpet, and a bit on her wrist, and she hasn't seen either."
        ch "What else?"
        s "That's all. That's the whole thing. It lasts about a second."
        ch "It's a good second."
        $ via_cg()
    if _joanie_chiede:
        call appuntamento3_amica_golosa
    call appuntamento3_amica_notte
    return True


## «Can I be greedy?»: solo parole. Con gli occhiolini del 19 oppure con Corruption sopra 70 (Jody, 16/12).
label appuntamento3_amica_golosa:
    $ _racconta = False
    if _joanie_occhiolini:
        $ cg("Joanie sitting on the carpet with the closed red bottle in her fist, very slowly winking at Sara, the film flickering behind her", "images/cg/ep3/d38_j3b_occhiolino.webp")
        n "Joanie puts the little bottle down on the carpet, very neatly, with the label facing out. Then she looks up, and one eye closes. Slowly."
        s "I haven't done anything!"
        ch "I know. That's the problem."
        n "She laughs, and then she stops, and starts picking at her sock. Sara's seen her do that once before, on this same carpet."
        ch "Can I be greedy?"
        s "You warned me you would be."
        ch "Tease me. Properly. Tell me something you've done that you shouldn't have. And don't be nice about it."
        $ _joanie_pensiero = "She's doing the wanting. I'd only have to open my mouth."
    else:
        $ cg("Joanie sitting on the carpet in front of the flickering black-and-white film, blushing, picking at her one sock and looking up at Sara from under her fringe; Sara in fox pyjamas leaning back on her hands, surprised and amused", "images/cg/ep3/d38_j3d_golosa.webp")
        n "Joanie puts the little bottle down on the carpet, very neatly, with the label facing out. She doesn't get up. She doesn't reach for the remote either."
        s "What?"
        ch "Nothing. You've changed, that's all. You used to go pink when I said {i}ankle{/i}."
        s "And now?"
        ch "Now I do."
        n "She laughs, and then she stops, and starts picking at her sock. Joanie, who's never been shy in her life."
        ch "Can I be greedy?"
        s "You're always greedy."
        ch "Tease me. Properly. Tell me something you've done that you shouldn't have. And don't be nice about it."
        $ _joanie_pensiero = "I ought to be surprised. I'm already choosing which one."
    menu:
        sp "[_joanie_pensiero]"
        "Put your feet back in her lap.":
            n "Sara leans back on her elbows, and puts both feet back in Joanie's lap, and takes her time about it."
            s "You're not allowed to move either."
            ch "For how long?"
            s "Till I say."
            $ _racconta = True
        "«Not tonight, Jo.»":
            ch "Then not tonight. Foot. I've missed a bit."
            n "And she means it. She does the bit she missed, humming."
    if _racconta:
        call appuntamento3_amica_racconto
    $ via_cg()
    return

label appuntamento3_amica_racconto:
    menu:
        sp "Something I've done. There's more to choose from than there used to be."
        "«The bit I didn't tell you about Daniel.»" if fatto("bacio_daniel") or fatto("ep3_d35_bacio_daniel"):
            $ segna("ep3_d38_joanie_vera", "daniel")
            s "I told you I kissed him. I didn't tell you what I did afterwards."
            ch "What did you do afterwards?"
            s "I went home and got into bed next to [nome_compagno]. And I lay there with my mouth shut, so it wouldn't wear off."
            n "Joanie makes a very small noise, like somebody putting down something hot."
        "«On Monday I was outside the spinning studio.»" if fatto("ep3_d36_ha_guardato_joanie_simon"):
            $ segna("ep3_d38_joanie_vera", "spinning")
            s "On Monday. The front corridor was being mopped, so I went the long way round."
            n "It takes Joanie a moment. Sara watches it arrive."
            ch "...There's a window in that door."
            s "It's round."
            ch "How long?"
            s "I could have gone. There's a fire exit. I counted the steps to it. Ten."
            s "I didn't take one of them."
            n "Joanie puts both hands over her face. When she takes them away she's scarlet, and she's grinning like a child."
            ch "You're {i}much{/i} better at this than I am."
        "«I undid a button.»":
            $ segna("ep3_d38_joanie_vera", "bottone")
            s "There was a man on the bus on Tuesday. He looked. You know how they look. I've been doing my coat up for that look for years."
            s "On Tuesday I undid a button."
            ch "Just one?"
            s "Just one. Then I read my book. I didn't turn a page for six stops, and neither did he."
    $ interest("amica", 1, "Sara told Joanie something she had really done.")
    $ corruption(1, "Sara confessed, and liked confessing.")
    if _joanie_occhiolini:
        n "Joanie winks. It comes out a bit crooked. She's forgotten to do it slowly."
    else:
        n "Joanie opens her mouth to say something clever, and nothing comes. Sara has never seen that happen before. She likes it very much."
    ch "Now one that hasn't happened."
    s "It hasn't happened."
    ch "I know. That's why you have to do it out loud."
    $ _fantasia = None
    menu:
        sp "I could pick anyone. That's a lie. I know exactly who it's going to be."
        "«Daniel.»" if "daniel" in _storie:
            $ _fantasia = "daniel"
        "«Simon.»" if "simon" in _storie:
            $ _fantasia = "simon"
        "«Jacob.»" if "ex" in _storie:
            $ _fantasia = "ex"
        "«The man at the bottom of the stairs.»" if not _storie:
            $ _fantasia = "scala"
        "«That's enough for one night.»":
            ch "That's plenty. I'll be living off that till Christmas."
            return
    $ segna("ep3_d38_joanie_fantasia", _fantasia)
    $ interest("amica", 2, "Sara made up a story for Joanie.")
    $ corruption(2, "Sara made up a story, and put herself in it.")
    if _fantasia != "scala":
        $ interest(_fantasia, 1, "Sara told a story about him out loud.")
    $ via_cg()
    $ cg("Sara in fox pyjamas leaning back on her elbows on the carpet with her feet in Joanie's lap, telling a story straight into her eyes and smiling; Joanie completely still, the black-and-white film playing to nobody behind them", "images/cg/ep3/d38_j3c_racconta.webp")
    if _joanie_occhiolini:
        s "There's an armchair in the corner."
        ch "What armchair?"
        s "Yours. You're in it. You're just there. You said you only wanted to be there."
        n "Joanie's hand stops on Sara's ankle, with the cotton wool still in it. She doesn't say anything at all."
        sp "She told me that crying. I thought I'd give it back to her like this."
    else:
        s "There's an armchair in the corner."
        ch "What armchair?"
        s "Yours. You're in it. You've got the face you've got now."
        n "Joanie's hand stops on Sara's ankle. All the colour goes out of her face, and then all of it comes back."
        ch "...Why would you put me in it?"
        s "I don't know. You looked as if you'd like a seat."
        sp "I was only being funny. Why's she looking at me as if I'd read her diary?"
    if _fantasia == "daniel":
        s "It's his house. One lamp. He hasn't asked me to sit down, so I haven't. He's on the sofa and I'm standing, and he's got all evening."
        s "He says, «Turn round.» Not like an order. Like he'd like to see the back of a painting."
        s "And I do. Slowly. And I hear him put down his glass."
    elif _fantasia == "simon":
        s "It's the gym, and it's shut. Only the blue lights. He's counting for me. He's behind me, and he's being very good about it."
        s "And I stop at seven. He says, «Three more.» And I say, «No. You do them.»"
        s "And he stops counting."
    elif _fantasia == "ex":
        s "It's after closing. I'm sitting on the pool table. He keeps telling me I'm ruining the felt, and he keeps not asking me to get down."
        s "He's got the chalk in his hand. He puts it down on the edge, very carefully, like a man who's going to need both of them."
        s "And I don't say «don't». I've got it ready. I just never get round to it."
    else:
        s "I'm on the stairs. I've got the telegram. He's at the bottom, and he's looking at me the way he's looking at her."
        s "I'm supposed to read it out. And instead I let go of it. And we both watch it go down, one step at a time."
    n "Her own voice has gone low. She's doing it on purpose. She's fairly sure she's doing it on purpose."
    s "And I look over at the armchair."
    ch "...And?"
    s "And I'm not sorry at all."
    if _joanie_occhiolini:
        n "The film's gone quiet. Joanie's lips have come apart. One eye closes, very slowly, and for a moment it looks as if she's forgotten how to open it again."
    else:
        n "The film's gone quiet. Joanie's lips have come apart. She looks at Sara as if somebody had finally said it, and it hadn't been her."
    menu:
        sp "She'd give me anything for the next sentence. I've never had that before. It's lovely."
        "Leave her there.":
            $ segna("ep3_d38_joanie_finale", "sospeso")
            $ interest("amica", 1, "Sara left Joanie hanging.")
            s "And then your noodles go cold."
            ch "{i}WHAT?{/i}"
            s "You said tease."
            n "Joanie falls over backwards on the carpet and lies there with her arms out, laughing at the ceiling, and calls her something that would have to be bleeped."
            ch "You're a monster. I've made a monster. I'm so {i}proud{/i}."
        "Give her the ending.":
            $ segna("ep3_d38_joanie_finale", "dato")
            $ corruption(1, "Sara gave Joanie the ending.")
            call scena_nsfw("d38_joanie_racconto")
            n "When she's finished there's a silence, and then the fridge comes on in the kitchen, and they both jump."
            ch "I'd like to be buried with that."
    n "Sara reaches for her glass. It's empty. She'd like to know when that happened."
    sp "That was for Joanie. That's what it was for."
    if _fantasia != "scala":
        sp "So why do I want to know what happens next?"
    else:
        sp "He hasn't even got a face. I could give him one. Anybody's."
    return


label appuntamento3_amica_notte:
    $ cg("Close-up of Sara's phone: a photo of Josh at a table covered in dice and maps, wearing a paper crown and giving two thumbs up, Mark behind him with his arms spread like a mountain", "images/cg/ep3/d38_j5_foto_josh.webp")
    n "{i}[nome_compagno]: The elves reached the mountain. It was the wrong mountain. Night night. Say hi to Jo x{/i}"
    s "He says hi."
    ch "Is that my boyfriend, in the back, being a tree?"
    s "I think he's a mountain."
    n "They look at it for a while, heads together. Two men in paper hats, having the best night of their week."
    ch "We did all right, didn't we."
    n "It sounds like half a sentence. Sara waits, but the other half doesn't come."
    n "Sara types {i}Wrong mountain!! Night. Love you x{/i}, and puts the phone under a cushion."
    $ via_cg()
    $ vai("casa_joanie", "Joanie's bedroom — 12:40 a.m.")
    $ musica("notte")
    $ cg("Joanie's small bedroom at night, a lamp with a scarf thrown over it, a bed with only one side ever slept in: Sara and Joanie under the same blanket, a hand's width apart, both looking at the ceiling", "images/cg/ep3/d38_j6_letto.webp")
    n "The film ended some time ago. They never did find out what was in the telegram."
    ch "That's your side. You kick."
    s "I don't kick."
    ch "You kicked me all through our twenties."
    s "We're still {i}in{/i} our twenties."
    ch "Then there's more to come. Night, Collins."
    if fatto("ep3_d38_joanie_fantasia"):
        if _joanie_occhiolini:
            ch "Sara? Was I in the armchair the whole time?"
            s "The whole time."
            ch "...Thank you."
        else:
            ch "Sara? What made you think of the armchair?"
            s "I told you. I don't know."
            ch "...Okay. It was a good armchair."
    n "She puts the lamp out. About four seconds later her breathing changes."
    $ musica(None)
    $ via_cg()
    $ cg("From Sara's pillow, very close: Joanie asleep on the pillow beside her, streetlight across half her face, her mouth just open, one freckle by the corner of her mouth", "images/cg/ep3/d38_j7_addormentata.webp")
    n "Sara lies on her side and waits to be tired."
    n "Joanie's face is about a foot away. She's known it for eight years. It's always doing something. Selling you something, or about to laugh, or pretending it hasn't heard."
    n "Now it isn't doing anything. There's a freckle by the corner of her mouth. Sara's never seen it before. It must have been there the whole time."
    sp "Has she always looked like that?"
    sp "Like what?"
    n "She can't find the word. She looks for it for quite a long time, and she looks for it in Joanie's face."
    menu:
        sp "It's nearly one. I ought to shut my eyes."
        "Look a little longer.":
            $ segna("ep3_d38_joanie_guarda")
            $ interest("amica", 1, "Sara stayed awake a little longer.")
            n "Another car goes by. The light comes across the ceiling, and down the wall, and over Joanie, and Sara finds she was waiting for it."
            sp "It's the wine. It's just nice, that's all. It's nice when somebody's quiet."
            n "She waits for the next car."
        "Close your eyes.":
            n "She shuts her eyes. It doesn't help as much as it should. She can still see exactly where the freckle is."
    call inizio_retroscena
    rs "Joanie has never in her life fallen asleep before two in the morning."
    call fine_retroscena
    $ via_cg()
    $ segna("ep3_d38_notte_joanie")
    return


## Il risveglio da Joanie, giovedì 39, 7:10: lo chiama il giorno 39 al posto della colazione con Josh.
label joanie_risveglio:
    $ vai("casa_joanie", "Joanie's kitchen — 7:10 a.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("Joanie's small kitchen in the early morning: Joanie with two mugs and her hair standing straight up, singing; Sara at the table pulling her shoes on over freshly painted red toenails", "images/cg/ep3/d39_j8_cucina.webp")
    n "Joanie is already up, singing something with the wrong words. The other half of the bed has been made around Sara, as if she were a cushion."
    ch "You didn't kick."
    s "I told you."
    ch "You didn't do anything. You were very still. All night."
    n "She hands over a mug. She's looking at the toast."
    s "Was I?"
    ch "Like a person in a museum. Drink that, you're going to be late."
    n "Sara puts her shoes on over «Not Sorry». By the time she's done up the second one you'd never know."
    sp "Nobody at work's going to see it. I keep thinking about it anyway."
    $ via_cg()
    return


## ==========================================================================================
## Simon · «The Brave One». Tetto Interest +10. Sara lo ferma sempre; lui si ferma sempre.
## ==========================================================================================

init python:
    def simon_joanie_episodi():
        """Quante volte Sara li ha visti: il 17 tutte, il 25 e il 36 secondo i flag."""
        return 1 + sum(1 for f in ("ep2_d25_visto_joanie_simon", "ep3_d36_visto_joanie_simon") if fatto(f))


label appuntamento3_simon:
    $ segna("simon_appuntamento_3")
    $ vai("casa_simon", "Simon's flat — Wednesday, 7:50 p.m.")
    $ ambiente(None)
    $ musica("simon_coppia")
    $ cg("Simon at his front door in a white T-shirt and a striped apron far too small for him, holding a wooden spoon upright; Sara on the landing in her coat, trying not to laugh", "images/cg/ep3/d38_s1_porta.webp")
    n "He lives above a shop that mends bicycles. He opens the door in a white T-shirt and a striped apron, holding a wooden spoon like something he's been told to guard."
    s "You've got an apron."
    si "I own one. It was my nan's."
    s "I was told to bring nothing. I've brought nothing."
    if fatto("simon_2_spezie_scelte"):
        n "That's nearly true. There's a folded paper packet in her coat pocket, with a word on it in his blocky handwriting."
    si "I said I'd cook. I meant with you. Slightly different thing."
    n "He holds out the spoon."
    $ via_cg()
    $ cg("A very small kitchen with a radio on top of the fridge and a pull-up bar in the doorway with two tea towels hung over it: Simon filling most of the space at the stove, Sara looking up at the bar", "images/cg/ep3/d38_s2_cucina.webp")
    n "It's a very small kitchen. There's a radio on the fridge, playing something slow and old. There's a pull-up bar across the doorway, and he dries his tea towels on it."
    if fatto("ep3_d38_trazioni"):
        s "Not that. I can't look at that. I've been on one of those since six o'clock."
        si "That's why I've put towels on it. I'm not an animal."
    n "It's the stew. The one that takes all Sunday. He started it at five this morning, before his first client, and came home at lunch to stir it."
    sp "He's been thinking about tonight since five o'clock this morning. He says it as if it were about the onions."
    si "Close your eyes. Tell me what's in it."
    menu:
        sp "Closed eyes, a spoon, and a man who's a good foot wider than the door."
        "Close your eyes.":
            $ interest("simon", 1, "Sara played the tasting game.")
            $ via_cg()
            $ cg("Sara in the small kitchen with her eyes closed and a smile already starting, Simon holding a wooden spoon to her lips with his other hand cupped underneath", "images/cg/ep3/d38_s3_assaggio.webp")
            n "The spoon touches her lip, and waits there until she's ready for it."
            s "Smoke. The good paprika. Something sweet. ...Is that {i}chocolate{/i}?"
            si "One square. Nobody's ever got the chocolate."
            s "Your turn. Shut them."
            n "He shuts them at once, all the way, like somebody who's never been tricked."
            if fatto("simon_2_spezie_scelte"):
                n "Sara takes the paper packet out of her pocket. She uses about four grains."
                si "That's... oh. Oh, no. That's the {i}brave{/i} one."
                n "His eyes are streaming. He's delighted. He holds on to the pull-up bar with one hand and gives her a thumbs up with the other."
            else:
                n "She gives him a spoonful of plain sugar, out of the jar marked FLOUR."
                si "That's my nan's jar. She did that to me when I was six. You've been talking to my {i}nan{/i}."
            sp "He's so big, and he's so easy to surprise."
        "«I'll watch. You're the expert.»":
            si "That's what they all say on day one."
            n "He tastes it himself, and frowns at the ceiling, and puts in one square of chocolate when he thinks she isn't looking."
    s "No coriander."
    si "No coriander."
    s "You never told me why."
    si "I was with somebody for three years. She put it on everything. She put it on {i}toast{/i}."
    s "And?"
    si "And she said I loved the gym more than her. And I went to the gym to think about it."
    n "He laughs, and stirs. It's a real laugh, with something underneath it that's had a long time to cook."
    $ via_cg()
    $ cg("Close-up of a fridge door: under a magnet, an old school photograph of a painfully thin boy in a blazer, all ears and elbows, with Simon's eyebrows", "images/cg/ep3/d38_s4_fotografia.webp")
    n "There's a photograph on the fridge. It's a boy in a school blazer. He's all ears and elbows, and he's squinting at the sun as if it owed him money."
    s "Who's that?"
    si "That's the coat hanger."
    n "She looks at the photograph. She looks at him. He's holding two bowls in one hand."
    s "He's got your eyebrows."
    si "He's got my everything. I just put stuff round him."
    s "Why do you keep him there?"
    si "So I see him when I'm hungry. He's the one who went. Nine times round the block, and then in. I only turned up later, when it was easy."
    if palestra_sessioni >= PALESTRA_SOGLIA_PROGRESSI:
        si "You've got a before, too. You used to come in with your arms crossed. You did cables as if you were apologising to them. Look at you now."
    else:
        si "You've not really started yet. I'm not being rude. I see it when you forget yourself. There's a lot in there you haven't used."
    si "So what's it for? I ask everyone. Nobody ever gives me the real one first time."
    menu:
        sp "He's put his spoon down. He really wants to know."
        "«I just want to stay healthy.»":
            $ segna("ep3_d38_simon_motivo", "salute")
            si "That's a good one. That's the one on the poster."
        "«I like getting stronger.»":
            $ segna("ep3_d38_simon_motivo", "forte")
            $ interest("simon", 2, "Sara said she likes getting stronger.")
            s "I like getting stronger. I opened a jar last week. [nome_compagno] had already tried."
            n "She's never said it to anyone. It sounds so small. Simon puts his hand flat on the table, as if somebody had scored."
            si "{i}That's{/i} why I do this job."
        "«I want to see how far I can go.»":
            $ segna("ep3_d38_simon_motivo", "lontano")
            $ interest("simon", 3, "Sara wants to see how far she can go.")
            s "I want to see how far I can go."
            n "It comes out with nothing round it. No «maybe», no «silly, I know». She hears it land on the table between the bowls."
            si "With the weights?"
            s "I don't know. I only know I'd like to see."
            n "He looks at her for a while. He isn't looking at her the way a trainer does."
            si "Yeah. I'd like to see that too."
    menu:
        sp "There are two names we're both not saying."
        "«Does Joanie know I'm here?»":
            si "No. Do you want her to?"
            s "I don't know. She'd want details."
            si "Then that's yours to give her. I don't carry things from one person to another."
            sp "No. I've noticed that he doesn't."
        "Have some more stew.":
            n "She has some more stew. It's very good. The radio plays something about somebody leaving, and neither of them gets up to change it."
    $ via_cg()
    $ cg("A living-room rug in lamplight: Sara and Simon lying on their stomachs with their elbows on a low coffee table, hands locked in an arm-wrestle; Sara with her tongue between her teeth, Simon perfectly serious", "images/cg/ep3/d38_s5_braccio.webp")
    s "Arm wrestle me."
    si "No."
    if fatto("ep3_d38_simon_motivo") == "lontano":
        s "You said you'd like to see how strong I'd got."
        si "I said that about the {i}cables{/i}."
    else:
        s "Come on. See how strong I've got."
    n "But he's already moving the coffee table."
    n "They lie on the rug with their elbows on the wood. Her hand disappears inside his. He's warm, and he isn't doing anything at all. He's just there, like a wall somebody's painted nicely."
    s "Are you even trying?"
    si "I'm spotting."
    n "She uses two hands. He lets her. She gets up on her knees and puts her whole weight on it, and his arm goes back an inch, and he looks really surprised."
    si "Hang on. That's—"
    n "And the table goes."
    $ via_cg()
    $ cg("The coffee table on its side and the rug in a heap: Sara fallen across Simon's chest on the floor, both of them laughing with their eyes shut", "images/cg/ep3/d38_s6_caduta.webp")
    n "It goes sideways, and so does the rug, and so does Sara. When things stop moving she's on top of Simon, and her hair's in his mouth, and they're both laughing too hard to do anything about it."
    s "I won."
    si "You cheated."
    s "I {i}won{/i}."
    ## Le soglie si leggono dopo i punti della cena (Jody, 16/12).
    if valore_interest("simon") < 50 or sara_corruption < 15:
        $ segna("ep3_d38_simon_esito", "sotto")
        n "It takes a while to stop. For about a second, in the middle of it, she sees his face from closer than she ever has. There's a speck of paprika on his chin. Then he sneezes, because of the hair."
        si "Right. There's pudding. Loser washes up."
        sp "That was quite close. It was only close, though. It's a small rug."
        $ via_cg()
        $ cg("The narrow hallway of Simon's flat: Simon holding Sara's coat open for her like a doorman, grinning; Sara turning her back to slip her arms into it, cheeks still pink from laughing", "images/cg/ep3/d38_s6b_cappotto.webp")
        si "I'll walk you to the bus."
        s "I can walk to a bus."
        si "I know you can. I've seen your calves. I'll walk you anyway."
        return True
    $ _simon_bacio = False
    n "Then the laughing runs out, the way it does, and nobody moves."
    $ musica(None)
    n "His heart's going. She can feel it through the T-shirt. She'd thought it would be slower. He's always told her that's the point of training."
    n "His hands are open on the carpet, on either side of her. He hasn't put them anywhere. He's looking at her mouth, and then he makes himself look at her eyes."
    si "I'm going to kiss you in a second. I'm just leaving the second."
    menu:
        sp "He spots. He's always just close enough. It's me who does the lifting."
        "Let him.":
            $ _simon_bacio = True
        "«I saw you with Joanie.»":
            $ segna("ep3_d38_simon_sa")
        "«Simon. No.»":
            $ segna("ep3_d38_simon_esito", "no")
            si "Okay."
            n "And that's all. He sits her up as if she weighed nothing, and picks the table up after her, and checks its leg."
            si "It's fine. It's had worse. ...There's pudding."
            sp "I said no and nothing broke. Not even the table."
    if fatto("ep3_d38_simon_sa"):
        call appuntamento3_simon_joanie
    if not _simon_bacio:
        $ via_cg()
        $ cg("The narrow hallway of Simon's flat: Simon holding Sara's coat open for her like a doorman, grinning; Sara turning her back to slip her arms into it, cheeks still pink from laughing", "images/cg/ep3/d38_s6b_cappotto.webp")
        si "I'll walk you to the bus."
        s "I can walk to a bus."
        si "I know you can. I've seen your calves. I'll walk you anyway."
        return True
    call appuntamento3_simon_bacio
    $ vai("strada", "Outside the bicycle shop — 11:05 p.m.")
    $ musica("muretto")
    $ cg("Sara running along an empty pavement at night with her coat open and her hair flying behind her, laughing out loud, the shut bicycle shop behind her", "images/cg/ep3/d38_s8_corsa.webp")
    n "The bus has gone. The next one's in nineteen minutes. [nome_compagno] will be home by half past eleven."
    n "Sara looks at the timetable. Then she does up her coat, and runs."
    n "She runs past the shop with the bicycles and past the bakery, and over the bridge. She waits for the stitch, and for the burning, and for the bit where she has to stop and hold on to a wall."
    n "It doesn't come."
    if palestra_sessioni >= PALESTRA_SOGLIA_PROGRESSI:
        sp "A month ago I couldn't run for a bus. Now I'm beating one."
        sp "He did that. He gave me the legs. I'm using them to get home before my boyfriend."
    else:
        sp "I didn't know I could do that."
        sp "He said there was a lot in there I hadn't used. I'm using it to get home before my boyfriend."
    n "She's laughing. There's nobody in the street, and she's laughing out loud."
    $ via_cg()
    $ musica(None)
    return True

label appuntamento3_simon_joanie:
    n "She hadn't known she was going to say it."
    s "I saw you. With Joanie."
    n "He doesn't move. He doesn't look away either. She feels him breathe in, underneath her, and out."
    si "When?"
    if simon_joanie_episodi() == 1:
        s "A while ago. At the gym."
    if simon_joanie_episodi() > 1:
        s "More than once. You're not very careful, the two of you."
    if fatto("ep2_d19_sa_di_simon"):
        s "She knows. I told her. I never told you."
    si "Okay. Do you want me to say sorry, or do you want me to explain?"
    s "Explain."
    si "I don't promise people things. That's it. That's the whole system. If I don't promise, I never have to break one."
    si "Joanie knows that. She likes it. We have a laugh, and she goes home. I don't ask her about home. That's hers."
    s "And me? Do I get the system?"
    n "It takes him a long time. He's not somebody who usually needs a long time."
    si "I ironed a shirt for you. I don't iron shirts, Sara. I've been trying not to think about what that means."
    menu:
        sp "It isn't a promise. He's just told me he doesn't make them. So why does it feel like one?"
        "«Then leave the second.»":
            $ _simon_bacio = True
            $ interest("simon", 2, "Sara heard the truth from him, and stayed.")
            $ corruption(1, "Sara knew about Joanie, and stayed.")
            s "Then leave the second again."
            n "He smiles. It starts on one side."
            si "One."
        "«I think I should go home.»":
            $ segna("ep3_d38_simon_esito", "via")
            si "Then I'll get your coat."
            n "He gets her coat. He's put some stew in a tub, with a lid on, and he holds it out to her like something he's borrowed."
            s "I can't take that home, Simon."
            n "They both look at the tub."
            si "No. Course not. ...I'll have it for lunch."
    return

label appuntamento3_simon_bacio:
    $ segna("ep3_d38_simon_esito", "bacio")
    $ segna("bacio_simon")
    $ tappa("simon", 5)
    $ interest("simon", 3, "Sara let Simon kiss her.")
    $ corruption(2, "Sara kissed Simon.")
    $ via_cg()
    $ musica("simon_bacio", dissolvenza=1.5)
    $ filmato("images/video/ep3/d38_v_simon_bacio.webm", stop_music=False)
    $ cg("Simon and Sara sitting on the rug against the sofa, shoulder to shoulder and out of breath, the coffee table still on its side in front of them", "images/cg/ep3/d38_s7_divano.webp")
    $ musica("simon_coppia")
    n "He kisses the way he trains. He isn't in a hurry, he's paying attention, and he's got a great deal in reserve."
    n "She'd thought she'd be kissed. It turns out she's got two fistfuls of his T-shirt."
    sp "I can feel how strong he is. And I can feel him not using it. Nobody's ever {i}not used{/i} something at me before."
    n "Then his hand comes to rest at her waist, and opens, and everything in her says yes, so loudly that it frightens her."
    s "Stop. Stop there."
    n "He stops. It's immediate. His hand goes up in the air, where she can see it, like a man at a border."
    si "Stopped."
    s "It isn't that I don't—"
    si "I know. I was here."
    n "They sit up against the sofa with their shoulders touching. The radio's playing something with a trumpet in it. Her lips feel as if they belonged to somebody who did this all the time."
    si "No rush. I mean it. I've had people take two years to do one pull-up."
    s "Did you just compare me to a pull-up?"
    si "It's the highest thing I've got."
    menu:
        sp "He'd wait. He's not even making a thing of it. What do I tell him?"
        "«Just give me a little time.»":
            $ segna("ep3_d38_simon_dopo", "tempo")
            $ interest("simon", 1, "Sara asked for a little time.")
            s "Just give me a little time."
            si "Take the long count."
            n "He holds out his little finger. It's ridiculous. She hooks hers round it."
            s "I thought you didn't promise things."
            n "He looks down at their two fingers, and he seems as surprised as she is."
            si "...Huh."
        "«Just friends, Simon.»":
            $ segna("ep3_d38_simon_dopo", "amici")
            $ segna("simon_solo_amici")
            s "Just friends, Simon. It has to be."
            si "Okay. Friends."
            n "He means it. He'll be exactly the same on Friday, with his clipboard. He won't ask again. That's the trouble with people who listen."
            sp "If it ever happens, it'll have to be me. He's just handed it to me, and I don't think he even knows."
    $ via_cg()
    return

## A casa dopo il bacio: Sara è arrivata prima di Josh, nessun Suspicion.
label appuntamento3_simon_casa:
    $ vai("casa", "Home — Wednesday, 11:35 p.m.")
    $ ambiente(None)
    $ musica("notte")
    $ cg("Sara on the sofa late at night with an empty document open on the laptop on her knees, her cheeks bright pink; Josh in the doorway with the dice bag, tilting his head at her", "images/cg/ep3/d38_s9_casa.webp")
    n "When the key turns she's on the sofa with her laptop on her knees, and her shoes kicked under the sofa."
    c "You're all pink."
    s "It's a tense chapter."
    c "Who's winning?"
    s "I don't know yet."
    n "He kisses the top of her head, and stops, and sniffs."
    c "You smell like a barbecue. It's nice. Did you cook?"
    s "I thought about it."
    sp "Smoked paprika. The good one. I'd forgotten that it stays."
    if fatto("ep3_d38_simon_dopo") == "tempo":
        sp "He doesn't promise people things. He did it with one finger, and he looked so surprised."
    else:
        sp "Friends. I said it, and I meant it. I can still feel the carpet on my elbows."
    return
