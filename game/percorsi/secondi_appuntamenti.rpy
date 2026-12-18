## Secondi appuntamenti · scene modulari, indipendenti dalla data (registro 03/12; scheda del 31, Q&A 09/12).
## Il giorno che li ospita gestisce segreto, rischi, rientro e congedo; ogni label restituisce True se la
## serata arriva in fondo (il giorno non aggiunge altro: «One more…» è già dentro la scena, Joanie esclusa).
## Jacob ha il suo file: jacob_incontro_2 in jacob_incontri.rpy.
## Prima del secondo si gioca sempre il primo (le uscite del 24): vedi ep3_d31_primo_appuntamento().

default ep3_d31_daniel_punti = 0      ## Interest presi da Daniel nei tre momenti (massimo 8)

init python:
    def appuntamento_flag_tardi():
        """Il flag del rientro tardivo del giorno, come in ep2_d24_tardi (N-244, N-245)."""
        return {24: "ep2_d24_tardi", 33: "ep3_d33_tardi", 38: "ep3_d38_tardi"}.get(store.giorno, "ep3_d31_tardi")


## --- Simon · il mercatino serale (Simon: la cucina) -------------------------------------------------
## Lasciare che scelga lui le spezie per lei Simon +2; guardarlo trattare col venditore Simon +1.
## La cena a casa sua resta per il terzo appuntamento.

label appuntamento2_simon:
    $ segna("simon_appuntamento_2")
    $ vai("mercatino", "The evening market — 8 p.m.")
    $ ambiente("mercatino")
    $ musica("muretto")
    $ cg("An open-air evening market along the river: strings of bulbs over the stalls, Simon in his blue shirt waiting by a burger van with two paper bags, Sara arriving through the crowd", "images/cg/ep3/d31_s1_mercatino.webp")
    n "The good shirt again. He's standing by a burger van with two paper bags, as if he were afraid she'd go hungry on the way from the bus."
    si "I promised burgers. I keep promises. Then we walk."
    s "Where to?"
    si "Nowhere. That's the point of a market. You go nowhere slowly."
    $ via_cg()
    $ cg("Simon bent over a spice stall under the market lights, holding a small paper cone of red spice under Sara's nose, the old stallholder watching with folded arms", "images/cg/ep3/d31_s2_spezie.webp")
    n "They eat walking. Past the second-hand records, past the stall that sells only honey, he stops dead in front of a table of open sacks and jars."
    si "Smell that. No. Properly. Close your eyes."
    n "Smoke and something sweet underneath it. She opens her eyes and he's grinning."
    s "You know what that is."
    si "Smoked paprika. The good one. He keeps the cheap one at the front for tourists."
    "Stallholder" "I heard that."
    si "You were meant to."
    s "Since when do you cook? I thought you lived on protein bars and chicken out of a tub."
    si "That's at the gym. At home I cook like my nan. Badly, for hours, with the radio on."
    n "He tells her about a stew that takes all Sunday. He describes it with his hands, the way he describes a squat."
    $ via_cg()
    menu:
        sp "He's choosing between three kinds of pepper like it matters more than anything."
        "«Choose some for me. I'll cook something.»":
            $ segna("simon_2_spezie_scelte")
            $ interest("simon", 2, "Sara let Simon choose spices for her.")
            s "Choose some for me. I'll cook something with them. Badly, for hours."
            $ cg("Close view of Simon's hands folding a small paper packet of spice and pressing it into Sara's palm, the market bulbs blurred behind", "images/cg/ep3/d31_s3_bustina.webp")
            n "He takes it very seriously. Three little paper packets, folded the stallholder's way, each with a word on it in his blocky handwriting."
            si "That one for meat. That one for anything. That one only if you're brave."
            s "And if I'm brave?"
            si "Then you call me and I'll talk you through it."
        "Watch him haggle.":
            $ interest("simon", 1, "Sara watched Simon haggle at the spice stall.")
            n "She leans on a post and watches him haggle over twenty grams of pepper like a man buying a car. He loses. He's delighted."
            si "He always wins. It's tradition."
    $ via_cg()
    $ cg("Simon and Sara walking slowly along the end of the market by the river, the stalls packing up behind them, both laughing", "images/cg/ep3/d31_s4_passeggiata.webp")
    n "They walk to the end of the stalls and back again, slower. She learns that he can't stand coriander and won't say why."
    sp "A month ago I thought he was all shoulders. He's got a whole kitchen I didn't know about."
    call ep2_d24_tardi("simon")
    si "Next time I cook. The real thing. You bring nothing."
    s "Not even the brave one?"
    si "Especially not the brave one."
    $ via_cg()
    return True


## --- Darius · la mostra di manifesti (contrasto con il jazz club di Daniel) ---------------------------
## Giocare anche lei a inventare le storie delle facce Darius +2; guardarlo giocare Darius +1.

label appuntamento2_amico:
    $ segna("darius_appuntamento_2")
    $ vai("galleria", "A small gallery — 8 p.m.")
    $ ambiente(None)
    $ musica("darius_caffe")
    $ cg("A small bright gallery full of framed 1960s advertising posters in bold flat colours, Darius in streetwear in front of a poster of a smiling housewife with a toaster, Sara beside him with a paper cup of wine", "images/cg/ep3/d31_r1_mostra.webp")
    n "Old advertising posters. Toasters, soap, holidays by the sea. Everybody in them is smiling as if they've just been told a secret."
    dr "Free wine. Plastic cups. Nobody here knows anything about art. It's perfect."
    ## N-246: il secondo con Darius esiste solo se il primo (il 24) era con lui; il ramo di Daniel non scattava mai.
    sp "Nobody's dressed up. Nobody's looking to see who came with who."
    $ via_cg()
    $ cg("Darius pointing with his plastic cup at a poster of a man in a hat lighting a woman's cigarette, leaning towards Sara to whisper, Sara trying not to laugh", "images/cg/ep3/d31_r2_storie.webp")
    dr "Him. With the hat. Do the thing."
    s "The thing? Here?"
    dr "Especially here. These people have been smiling for sixty years. Somebody has to say why."
    n "The man in the hat is lighting the woman's cigarette. She's looking past him, out of the frame."
    dr "He thinks it's going well. It's not going well. She's looking at the bus stop."
    menu:
        sp "It's our game. Only now the people can't hear us."
        "Play along. Take the next poster.":
            $ segna("darius_2_gioca")
            $ interest("amico", 2, "Sara played Darius's game at the gallery.")
            n "Sara takes the next one. A family on a beach, every child holding an ice cream."
            s "The mother. She's counting the children. She's done it three times. She's sure there were four."
            dr "Oh, that's dark. That's very dark. I love it."
            n "They go round the whole room like that. A woman with a vacuum cleaner who is planning to leave on Thursday. A man with a new car who has no idea how to drive it."
            n "By the end they're the loudest people in the gallery, and a man in a scarf is watching them as if they were part of the exhibition."
        "Watch him do it.":
            $ interest("amico", 1, "Sara enjoyed Darius's stories at the gallery.")
            n "She lets him do it. He's better than she remembered: every face gets a name, a job, a secret, and a reason not to tell anyone."
            n "She laughs until the man at the desk looks over, and then she laughs because he looked."
    $ via_cg()
    $ cg("Darius and Sara sitting on a bench in the middle of the gallery, plastic cups on the floor between their feet, Darius telling a story with both hands", "images/cg/ep3/d31_r3_panchina.webp")
    dr "My first job was in a shop like the one on that poster. Selling televisions to people who already had a television."
    dr "I lasted three weeks. I kept telling them the old one was fine."
    s "That's the most honest thing I've ever heard about you."
    dr "Don't spread it around. It ruins my whole image."
    if fatto("ep2_d24_darius_pagine"):
        sp "He's said that before. About reading. It's beginning to sound like a list of things he only tells me."
    call ep2_d24_tardi("amico")
    dr "Same corner as last time. Dice night rules."
    $ via_cg()
    return True


## --- Joanie · il piccolo concerto -------------------------------------------------------------------
## Lasciarle la testa sulla spalla Joanie +2; spostarsi con un sorriso Joanie +1. Nessun bacio.

label appuntamento2_amica:
    $ segna("joanie_appuntamento_2")
    $ vai("locale", "A tiny music bar — 8:30 p.m.")
    $ ambiente(None)
    $ musica(None)
    $ cg("A tiny candlelit music bar with about thirty chairs, a woman with an acoustic guitar on a stool on a low stage; Joanie and Sara squeezed onto a small sofa near the front with two glasses of wine", "images/cg/ep3/d31_a1_concerto.webp")
    n "Thirty chairs, most of them odd. A singer on a stool with a guitar that's older than her."
    ch "That's Maud. We did French together at school. She failed and now she sings in it. I'm so jealous I could die."
    s "You never told me you knew a singer."
    ch "I'm telling you now. Tonight's a night for telling things."
    $ via_cg()
    $ cg("Joanie leaning close to Sara on the little sofa, whispering into her ear and laughing, the singer blurred behind them", "images/cg/ep3/d31_a2_sussurri.webp")
    n "Between songs Joanie whispers the singer's whole life into Sara's ear: two boyfriends, a girlfriend, a dog called Brian."
    ch "And you? Anyone whispering anything into your ear lately?"
    s "You are. Right now."
    ch "That doesn't count. I'm furniture."
    sp "She's fishing. She always fishes. She'd be disappointed if I didn't let her."
    $ via_cg()
    $ cg("Close view: Joanie's head resting on Sara's shoulder on the little sofa while the singer plays a slow song, candlelight on their faces, Sara looking down at her", "images/cg/ep3/d31_a3_spalla.webp")
    n "The singer starts something slow in French. Joanie goes quiet for the first time all evening and puts her head on Sara's shoulder."
    menu:
        sp "Her hair smells of the same shampoo as always. She's very still."
        "Let her stay there.":
            $ segna("joanie_2_spalla")
            $ interest("amica", 2, "Sara let Joanie rest her head on her shoulder.")
            n "Sara doesn't move. After a verse she tilts her head until her cheek rests on Joanie's hair."
            n "They stay like that until the song ends, and for a moment after, while everyone else claps."
            ch "...I didn't understand a word of that."
            s "Neither did I."
        "Shift with a smile.":
            $ interest("amica", 1, "Sara shared a quiet song with Joanie.")
            n "Sara shifts to reach her glass, smiling, and Joanie sits up as if she'd only been resting her neck."
            ch "My neck. Old French songs are very heavy."
    $ via_cg()
    $ cg("Joanie and Sara outside the little bar at night, Joanie hugging her goodbye on the pavement, the candlelit window behind them", "images/cg/ep3/d31_a4_saluto.webp")
    ch "Next Wednesday you're telling me something real. I've decided."
    s "And if I haven't got anything real?"
    ch "Then get some. You've got a week."
    $ via_cg()
    return True


## --- Howard · la cena a casa sua (fuori dalla scala delle visite: howard_visite non sale) -------------
## Per Howard conta più che per Sara. «To company.» Howard +1; «To good neighbours.» Howard +1, ma lui
## ci resta male (pensiero). Nessuna scelta grigia: Howard non chiede nulla.

label appuntamento2_howard:
    $ segna("howard_appuntamento_2")
    $ vai("casa_howard", "Howard's flat — 8 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard's small dining table laid with a white lace tablecloth, two tall candles and the good plates, Howard in a tie under his cardigan pulling out a chair for Sara", "images/cg/ep3/d31_o1_tavola.webp")
    n "The lace tablecloth. Candles, two of them, tall. Plates with a gold rim that have the look of plates kept in a cupboard for a reason."
    n "And Howard is wearing a tie. Under the cardigan, but a tie."
    ho "Sit, sit. Not there, that one wobbles. There."
    s "Howard. You've gone to so much trouble."
    ho "No trouble. Well. Some trouble. The roast and I had a disagreement around six o'clock."
    $ via_cg()
    $ cg("Howard carving a roast at the table with great concentration, one end of it clearly burnt, Sara holding out her plate and smiling kindly", "images/cg/ep3/d31_o2_arrosto.webp")
    n "One end of the roast is perfect. The other end is a dark, crunchy argument. Howard carves from the middle with great care."
    ho "I used to do this every Sunday. For a lot of people. Then for a few. Then I stopped buying meat that size."
    sp "He bought it for two. He thought about it, and he bought it for two."
    n "He asks her about the newspaper and listens to every answer as if she were reading him the news."
    $ via_cg()
    $ cg("Howard raising a glass of red wine across the candles towards Sara, his face very hopeful; Sara lifting her own glass", "images/cg/ep3/d31_o3_brindisi.webp")
    ho "A toast. You choose. I'm out of practice."
    menu:
        sp "He's looking at me like the toast is a question."
        "«To company.»":
            $ segna("howard_2_brindisi_compagnia")
            $ interest("howard", 1, "Sara toasted to company at Howard's dinner.")
            s "To company."
            ho "To company."
            n "He drinks as if the word had a taste. He doesn't put the glass down for a long time."
        "«To good neighbours.»":
            $ segna("howard_2_brindisi_vicini")
            $ interest("howard", 1, "Sara came to Howard's dinner.")
            s "To good neighbours."
            ho "...To good neighbours. Yes."
            n "He smiles. It takes him half a second longer than it should."
            call inizio_retroscena
            rs "Neighbours. Howard looks at the candles he bought this afternoon, at the tie he hasn't worn in years. He drinks anyway."
            call fine_retroscena
    $ via_cg()
    $ cg("Late in the evening at Howard's table, the candles burnt halfway down, Howard telling a story with his hands while Sara laughs with her chin on her palm", "images/cg/ep3/d31_o4_candele.webp")
    n "Pudding is from a box and he says so, which makes it better. He tells her about the factory, the man who brought a goat to work, the foreman who married the goat's owner."
    sp "He's lonely. That's all it is. It's nice to make someone's evening."
    call inizio_retroscena
    rs "Howard has already decided which day of next week to invite her again. He's written it on the calendar in the kitchen, in pencil, so it can be rubbed out if it has to be."
    call fine_retroscena
    n "When the pudding is gone he starts to stack the plates, slowly, the way he does everything. Sara puts her hand flat on the pile."
    s "No. Sit. I'll wash up."
    ho "You're a guest."
    s "I'm a guest who's been fed. That's a different job."
    $ via_cg()
    $ cg("Sara at Howard's kitchen sink in her plum dress with her sleeves pushed up, washing the good plates, Howard beside her drying them with a tea towel", "images/cg/ep3/d31_o4b_piatti.webp")
    n "He dries. She washes. The gold-rimmed plates come out of the water one by one, and he holds each of them up to the light before he puts it away."
    n "They hardly talk. It's the kind of quiet that doesn't need filling."
    ## Proposta di Sara (Jody, 10/12): solo con Interest Howard > 50 e Corruption > 50. Senza il Complesso,
    ## Howard le chiede di venire più spesso e il Complesso si attiva da solo; con il Complesso già attivo
    ## le chiede di seguirlo in camera e parlare seduti sul letto (nessuna scena esplicita).
    if valore_interest("howard") > 50 and sara_corruption > 50:
        $ via_cg()
        $ cg("Close view of Sara at Howard's kitchen sink, tea towel in her hands, her head tilted a little, a very sweet, shy, docile smile, looking up at Howard with soft eyes", "images/cg/ep3/d31_o4d_dolce.webp")
        menu:
            sp "The last plate. The tea towel. There's nothing left to wash, and he hasn't moved."
            "«Is there anything else I can do for you?»":
                $ segna("howard_2_altro")
                s "Is there anything else I can do for you?"
                n "He looks at the plate in his hands as if it were the one asking."
                if not complesso_crocerossina:
                    $ segna("howard_2_piu_spesso")
                    ho "...There is, actually. If it isn't too much."
                    ho "The flat. I can't keep up with it any more, Sara. The oven, the windows, everything up high. Would you come by more often? Just to help. I'd feel I had earned the company."
                    s "Of course I can."
                    n "She says it before she has thought about it. It sounds like the most natural thing in the world."
                    $ interest("howard", 2, "Sara offered to come by more often to help Howard.")
                    $ corruption(1, "Sara offered Howard more help than he had dared to ask for.")
                    $ complesso_crocerossina = True
                    $ segna("howard_crocerossina_cena")
                    n "{b}Trait activated: Savior Complex — Howard.{/b}"
                    n "{b}From now on, choices that go against Howard are disabled: they will stay visible, in grey, for the rest of the playthrough.{/b}"
                    sp "Poor Howard. No one should have to ask."
                else:
                    $ segna("howard_2_camera")
                    ho "Yes. Well. Only if you'd like to."
                    ho "Come and sit with me in the bedroom for a while. The lamp is better in there, and the chairs here are no good for talking. We'd sit on the bed. Just to talk."
                    n "Sara looks at him and smiles. It's a perfectly ordinary request. Of course it is."
                    s "Lead the way."
                    $ via_cg()
                    $ cg("Howard's bedroom by lamplight: Howard and Sara sitting side by side on the edge of the bed in their dinner clothes, talking quietly, Sara relaxed and smiling", "images/cg/ep3/d31_o4c_camera.webp")
                    n "The bedspread is crocheted and the lamp is better. They sit side by side on the edge of the bed with their shoes still on, and he talks, and she listens, and then she talks."
                    sp "It doesn't feel strange at all. That's the strange part."
                    $ via_cg()
                    $ cg("Howard's bedroom: Sara on the edge of the bed suddenly looking at the little bedside clock, one hand over her mouth, eyes wide, realising how late it is; Howard beside her, gently surprised", "images/cg/ep3/d31_o4e_tardi.webp")
                    ## N-244: Josh rientra prima delle 23:40; Sara è dal vicino, non dopo mezzanotte.
                    n "She loses track of the time. When she looks at the little clock on the bedside table, it's nearly half past eleven."
                    s "Oh no. Howard, look at the time. I'm so sorry. I'm so, so sorry, I didn't mean to keep you up like this."
                    ho "Nothing to be sorry for. Nothing at all."
                    s "No, really. I'm so sorry. I'll go. I'm going. Thank you, thank you for tonight."
                    n "She says sorry twice more on the way down the hall, and once at the door of the bedroom, and puts her shoes back on standing up, hopping."
                    $ interest("howard", 2, "Sara followed Howard into his bedroom to talk on the bed.")
                    $ corruption(2, "Sara found it perfectly normal to sit on Howard's bed.")
            "«That's the lot. Goodnight, Howard.»":
                s "That's the lot. Goodnight, Howard."
                n "He folds the tea towel in four, and puts it on the rail, and doesn't say what he was about to."
    ## N-244: dopo la camera l'ora è già passata, niente «One more…»: il rientro è tardivo.
    if fatto("howard_2_camera"):
        $ segna(appuntamento_flag_tardi())
    else:
        call ep2_d24_tardi("howard")
    $ via_cg()
    $ cg("Howard at his door seeing Sara out onto the landing after dinner, the candlelight behind him, his tie loosened", "images/cg/ep3/d31_o5_porta.webp")
    ho "Thank you for coming, Sara. I mean that. Properly."
    sp "Twenty steps to my own door. He watches me take every one."
    $ via_cg()
    return True


## --- Daniel · il secondo appuntamento riservato --------------------------------------------------------
## Registro 03/12; Q&A 09/12. Salottino privato di un ristorante dove lo conoscono per nome; abito blu
## notte con i tacchi (lo sceglie il giorno). Tre momenti, massimo 8 Interest:
##  1. il rubinetto allagato da Josh: difenderlo 0 · neutrale +1 · rincarare +3 e Corruption +1;
##  2. il tacco rotto, Daniel porta l'auto: gesto apprezzato 0 · la sua sicurezza +1 · il confronto con
##     Josh (nasce da Sara; Daniel non lo nomina) +3;
##  3. «Disturbing Perfection» di Patty Ivory (Life in Watercolor): Daniel l'ha saputo da Josh il 22,
##     Sara non lo sa e non viene rivelato. Fino a +2. Video del gioco di sguardi.
## Sotto casa, bacio solo con Interest Daniel > 50 e Corruption > 50, e solo su iniziativa di Sara.

label appuntamento2_daniel:
    $ segna("daniel_appuntamento_2")
    $ ep3_d31_daniel_punti = 0
    $ vai("ristorante", "A private room — 8:30 p.m.")
    $ ambiente(None)
    $ musica("jazz_club")
    $ cg("A small private dining room in an elegant restaurant: dark wood, one round table for two, a single lamp; a waiter closing the door behind Daniel and Sara, Sara in a midnight-blue dress", "images/cg/ep3/d31_n1_salottino.webp")
    n "The waiter calls him Mr Blake and doesn't bring a menu. He brings Daniel the wine he was going to order and Sara a glass of something she didn't know she wanted."
    n "Then he closes the door. It's a room with one table in it, and the table is theirs."
    da "Nobody comes in unless I ring. Nobody listens. I like to hear what people say when nobody's listening."
    s "And what do people say?"
    da "The truth, mostly. Eventually. It's very boring until it isn't."
    $ via_cg()
    $ cg("Sara at the small round table telling a story with both hands, mimicking a gushing tap, Daniel leaning back in his chair with his glass, amused", "images/cg/ep3/d31_n2_aneddoto.webp")
    da "Tell me something about your week. Something small."
    s "Small. Okay. On Saturday [nome_compagno] decided to fix the shower tap. On his own. With a video."
    da "Already I'm worried."
    s "He put his phone on the shelf so he could follow along. Then he took the tap off. Then the water came out of the wall. Then the video stopped, because the phone was underwater."
    da "So the man in the video went on explaining, very calmly, to nobody."
    s "Until the screen died. [nome_compagno] stood in the bath holding the tap like a microphone."
    da "A man who reads the instructions after the flood. I know the type. I've hired several."
    menu:
        sp "He's laughing at him. Not cruelly. But he's laughing."
        "«He fixed it in the end. He always does.»":
            $ segna("ep3_d31_daniel_difende")
            s "He fixed it in the end. He always does. It just takes a flood first."
            da "Loyal. Good. I like loyal people. They're so rare."
            n "He says it as if he means it, and as if it were a fact about the weather."
        "Shrug and let it go.":
            $ segna("ep3_d31_daniel_neutrale")
            $ ep3_d31_daniel_punti += 1
            $ interest("daniel", 1, "Sara told Daniel a story about home.")
            s "It's a tap. Nobody drowned."
            da "Not this time."
        "Laugh and tell him about the shelves.":
            $ segna("ep3_d31_daniel_rincara")
            $ ep3_d31_daniel_punti += 3
            $ interest("daniel", 3, "Sara laughed with Daniel about her boyfriend's DIY.")
            $ corruption(1, "Sara made fun of her boyfriend with Daniel.")
            s "That's nothing. Last spring he put up shelves. In the living room. They're beautiful. They're also not level."
            s "Everything on them slides to the left. We keep a dictionary at the end so the books don't fall off."
            da "A dictionary as a doorstop for a shelf. That's almost poetry."
            n "She laughs harder than the story deserves. So does he. She's not sure, for a second, which of them started it."
    $ via_cg()
    call ep2_d24_tardi("daniel")
    $ vai("strada", "Outside the restaurant — Late evening")
    $ cg("A quiet street at night outside the restaurant, Sara stopped on the cobbles holding a broken high heel in her hand, laughing in disbelief, Daniel turning back towards her", "images/cg/ep3/d31_n3_tacco.webp")
    n "His car is three streets away. On the second street the heel of her left shoe goes into a gap between two cobbles and stays there. The rest of her doesn't."
    n "He catches her elbow before she's even worked out she's falling."
    s "Oh no. Oh, these were new."
    da "Sit. There."
    n "There's a low wall outside a closed bookshop. He sits her on it, takes the shoe out of her hand, looks at it the way a mechanic looks at a car, and gives it back."
    da "Don't move. Two minutes."
    $ via_cg()
    $ cg("Sara sitting on a low wall at night with one shoe off, as Daniel's dark car pulls up right in front of her and he gets out to open the passenger door", "images/cg/ep3/d31_n4_auto.webp")
    n "It's less than two. The car comes round the corner and stops exactly in front of her, as if the street had been measured for it."
    n "He gets out, opens her door, and offers his arm. She hops the two steps to the car with one shoe in her hand, and nobody laughs, which is somehow the most impressive part."
    menu:
        sp "No fuss. No phone call. No video."
        "«Thank you. That was kind.»":
            $ segna("ep3_d31_tacco_grazie")
            s "Thank you. That was really kind."
            da "It was a shoe. Kind is for bigger things."
        "«You do that like you've done it a hundred times.»":
            $ segna("ep3_d31_tacco_sicuro")
            $ ep3_d31_daniel_punti += 1
            $ interest("daniel", 1, "Sara admired how calmly Daniel handled it.")
            s "You do that like you've done it a hundred times."
            da "Never with a shoe. But things break. Somebody has to decide what happens next."
        "Think of the shower tap.":
            $ segna("ep3_d31_tacco_confronto")
            $ ep3_d31_daniel_punti += 3
            $ interest("daniel", 3, "Sara felt looked after by Daniel.")
            sp "[nome_compagno] would have called a taxi app, then his mother, then a video about heels."
            sp "And I'd have been the one sitting on the wall telling him it was fine."
            n "She settles into the leather seat with her bare foot tucked under her, and for once she lets someone else decide what happens next. It feels like taking off a coat."
    $ via_cg()
    $ cg("Inside Daniel's car at night: Sara in the passenger seat turning towards the dashboard in surprise as a song starts, Daniel driving with one hand, the city lights sliding past", "images/cg/ep3/d31_n5_canzone.webp")
    $ musica("disturbing_perfection", loop=False)
    n "He presses something on the dashboard. A piano. Then a woman's voice, low and close, as if she were sitting in the back seat."
    n "Sara knows it from the first two notes. Track nine. The one nobody gets to, because the album's already perfect by then."
    s "This is Patty Ivory."
    da "{i}Disturbing Perfection{/i}. Do you know it? Nobody knows it. Everybody stops at track eight."
    s "It's my favourite. On my favourite album. How do you—"
    da "{i}Life in Watercolor{/i}. I've had it since it came out. I always skip straight to this one."
    menu:
        sp "Nobody likes this one. Nobody. [nome_compagno] says it sounds like a dentist's waiting room."
        "«Turn it up.»":
            $ segna("ep3_d31_canzone_alza")
            $ ep3_d31_daniel_punti += 2
            $ interest("daniel", 2, "Sara and Daniel share a favourite song.")
            s "Turn it up."
            n "He does. She sings the second verse under her breath, then not under her breath. He doesn't sing. He looks at the road and smiles as if she were the song."
        "Listen in silence.":
            $ segna("ep3_d31_canzone_ascolta")
            $ ep3_d31_daniel_punti += 1
            $ interest("daniel", 1, "Sara listened to her favourite song with Daniel.")
            n "She doesn't say anything. She leans her head on the window and listens to it all the way through, the way she used to, in the dark, years ago."
    $ filmato("images/video/ep3/d31_daniel_sguardi.webm", stop_music=False)
    $ cg("Last frame of the video d31_daniel_sguardi", "images/cg/ep3/d31_daniel_sguardi_fine.webp")
    n "At the red lights she looks at him. He looks back. Neither of them looks away first, and the song goes on deciding for them."
    call inizio_retroscena
    rs "On Monday the 22nd, between two agenda items, Daniel asked [nome_compagno] what Sara listens to. [nome_compagno] answered straight away, and even named the track nobody gets to."
    call fine_retroscena
    $ via_cg()
    ## N-245: con «One more…» Josh è già a casa quando lei arriva.
    $ vai("strada", "Outside Sara's building — " + ("Nearly midnight" if fatto(appuntamento_flag_tardi()) else "11 p.m."))
    $ cg("Daniel's car stopped at night right outside the front door of Sara's building, Sara half out of the passenger door with her broken shoe in her hand, Daniel still at the wheel looking at her", "images/cg/ep3/d31_n6_sotto_casa.webp")
    $ musica(None)
    n "He doesn't stop at the corner this time. He stops at her door."
    da "The shoe decides tonight. Not me."
    s "Goodnight, Daniel."
    da "Goodnight."
    n "She's out of the car. She's on the step. He hasn't moved, and he isn't going to: he's waiting to see what she does."
    if valore_interest("daniel") > 50 and sara_corruption > 50:
        menu:
            sp "I could just go in. That would be the normal thing."
            "Call him back and kiss him.":
                call appuntamento2_daniel_bacio
            "Go inside.":
                n "She lifts the broken shoe in a little wave. He lifts two fingers off the wheel. The car doesn't leave until the front door has closed behind her."
    else:
        n "She lifts the broken shoe in a little wave. He lifts two fingers off the wheel. The car doesn't leave until the front door has closed behind her."
    $ via_cg()
    return True

label appuntamento2_daniel_bacio:
    $ segna("ep3_d31_bacio_daniel")
    $ segna("bacio_daniel")
    ## Primo bacio di Sara verso qualcuno: filmato di 40 s (09/12), sostituisce le CG D7 e D8.
    $ via_cg()
    $ filmato("images/video/ep3/d31_bacio_daniel.webm")
    $ cg("Last frame of the video d31_bacio_daniel", "images/cg/ep3/d31_bacio_daniel_fine.webp")
    sp "I did that. Not him. Me."
    $ nota_sara("daniel", "Outside my door I called him back and kissed him. Me, not him.")
    $ tappa("daniel", 3)
    n "She's smiling. She can't stop. She goes in without looking back, because if she looks back she'll do it again."
    return
