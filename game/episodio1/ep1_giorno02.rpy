## =============================================================================
## EPISODE 1 — DAY 2 (Tuesday)
## =============================================================================
## Calendar: docs/mese-1.md, day 2. Simon scenes 1-2 (docs/personaggi/simon.md),
## Joanie as a catalyst (decisioni: «Joanie — profilo psicologico»).
## Draft for Jody's review. Game text in English (A11); comments in Italian.
## Le CG indicate (images/cg/ep1/d2_*.webp) non esistono ancora: finché mancano
## compare la didascalia [CG].

init python:
    def tuta_d2(nome):
        """CG della palestra con Sara in vista: variante «_top» se ha accettato il top di Joanie."""
        return "images/cg/ep1/d2_%s%s.webp" % (nome, "_top" if fatto("ep1_top_joanie") else "")


label ep1_d2:
    call nuovo_giorno(2, "Tuesday")
    call ep1_d2_redazione
    call ep1_d2_palestra
    call ep1_d2_sera
    return


## --- Lavoro: una giornata normale ---------------------------------------------

label ep1_d2_redazione:
    $ vai("redazione", "The newsroom — 12:30 p.m.")
    $ musica("redazione")
    $ ambiente("redazione")
    $ cg("Sara at her desk, stretching, a half-written review of a bakery on the screen", "images/cg/ep1/d2_01_scrivania.webp")

    n "A quiet morning. No doors banging, no one shouting her name across the room."
    n "Barbara's glass office stays closed. Somebody says she's out with the advertisers."
    sp "The bakery review is done. Four hundred words about croissants. Pulitzer, here I come."

    n "At half past twelve the newsroom starts to empty out for lunch."

    menu:
        sp "Lunch break."
        "Eat with the girls from the office.":
            $ cg("Lunch table in the break corner: Jessica chatting, Roberta listening and watching Sara", "images/cg/ep1/d2_02_pranzo_colleghe.webp")
            n "Jessica talks for forty minutes about a new lip gloss. Roberta listens to everything and says almost nothing."
            n "Every time Sara looks up, Roberta is already looking at her."
            sp "Nice. Normal. Completely normal."
        "Eat alone at her desk and write a page of the novel.":
            $ confidence(1, "Sara steals an hour for her novel.")
            $ cg("Sara alone at her desk with a sandwich, typing on a notebook, absorbed", "images/cg/ep1/d2_03_pranzo_scrive.webp")
            n "A sandwich, a notebook, and the empty newsroom all to herself."
            n "Chapter three doesn't move. But she writes a little scene for chapter five, and it's good. She knows it's good."
            sp "One page a day. That's how books get written, right?"
        "Send sweet messages to [nome_compagno].":
            $ interest("josh", 1, "A few sweet words in the middle of the day.")
            $ cg("Sara smiling at her phone, chin in her hand", "images/cg/ep1/d2_04_messaggi_josh.webp")
            if fatto("ep1_d1_cena") == "risotto":
                n "{i}Thinking about you. And about the risotto. Mostly about you.{/i}"
                $ suono("notifica")
                n "The answer comes in less than a minute: a heart, a bowl of rice, and «Good luck at the gym tonight, champion»."
            elif fatto("ep1_d1_cena") == "pizza":
                n "{i}Thinking about you. Still trying to remember how that awful film ended.{/i}"
                $ suono("notifica")
                n "{i}No idea. Same time next Monday?{/i}"
                n "{i}Good luck at the gym tonight, champion.{/i}"
            else:
                n "{i}Wish you were here for lunch.{/i}"
                $ suono("notifica")
                n "He sends a heart, then another message. {i}Good luck at the gym tonight, champion.{/i}"
            sp "Champion. He has no idea what's waiting for me."

    call ep1_d2_terrazzino

    $ vai("redazione", "The newsroom — 5:00 p.m.")
    $ cg("Golden late-afternoon light: Sara leaves her desk at five o'clock sharp", "images/cg/ep1/d1_07_le_17.webp")
    $ suono("telefono_vibra")
    n "At five o'clock sharp, her phone buzzes. Joanie."
    n "{i}Downstairs. Don't make me come up there.{/i}"
    return


## --- La pausa sigaretta (decisione 17/11: il segno della cerchia di Barbara) -----
## Jessica e Roberta fumano con le labbra arricciate, nello stesso identico modo.
## Sara non fuma. Il significato (chi è stata plagiata da Barbara) si scopre molto
## più avanti: qui è solo un dettaglio strano. Nessun retroscena, niente spoiler.

label ep1_d2_terrazzino:
    $ vai("redazione", "The back terrace — 2:10 p.m.")
    $ ambiente(None)
    $ cg("A small back terrace: Jessica and Roberta lean on the railing, smoking; Sara stops in the doorway", "images/cg/ep1/d2_19_terrazzino.webp")

    n "After lunch the newsroom feels like a sauna with keyboards. Sara slips out through the fire door to the little terrace at the back, for two minutes of air."
    n "She isn't the only one with the idea."
    n "Jessica and Roberta are leaning side by side on the railing, each holding a slim white cigarette."
    sp "Since when do they come out here together?"

    $ cg("Close-up of Jessica blowing a thin stream of smoke through very puckered lips, eyes half closed", "images/cg/ep1/d2_20_fumo_jessica.webp")
    n "Jessica lifts the cigarette to her glossy lips, draws slowly, and then blows the smoke out in a long, thin stream, her lips pursed into a tight little pout."
    n "Slow. Careful. Almost as if someone had taught her how."
    je "Saaara! Come, come! The sun is so nice out here."

    $ cg("Close-up of Sara in the doorway, puzzled, a wisp of smoke drifting past", "images/cg/ep1/d2_22_sara_rifiuta.webp")
    sp "Jessica. Smoking."
    sp "The Jessica I met three months ago wouldn't even sit at the table next to a smoker. She said it made the pages of her books smell."
    s "Hi. I just needed some air."
    je "Air is good. Smoke is better."
    n "She giggles at her own joke and holds out the pack."
    je "Want one?"

    menu:
        sp "A cigarette."
        "«No thanks, I don't smoke.»":
            s "No, thanks. I don't smoke."
            je "Not {i}yet{/i}!"
            n "She says it in a sing-song voice, as if it were the funniest thing in the world."
        "«No thanks... since when do you smoke, Jess?»":
            $ segna("ep1_jessica_fuma_notato")
            s "No, thanks. Since when do you smoke, Jess? You used to hate it."
            je "Did I?"
            n "Jessica tilts her head, honestly puzzled, as if Sara had asked her about someone else."
            je "I don't remember. It's just... nicer this way. You'll see."
            sp "\"You'll see.\" Why does everyone in this office keep telling me what I'll see?"
        ## SCELTA SEGRETA (decisione 17/11): area invisibile sulla sigaretta che
        ## Jessica porge, in basso a sinistra nella CG A8 (mano + sigaretta,
        ## misurata sull immagine vera). Non mostrata nella lista delle scelte.
        "(secret)" (segreto=(0.0, 0.47, 0.30, 0.53)):
            call ep1_d2_segreto_fumo

    if fatto("sara_fuma"):
        jump ep1_d2_terrazzino_fumatrice

    $ cg("Close-up of Roberta exhaling smoke with exactly the same puckered lips, eyes fixed on Sara", "images/cg/ep1/d2_21_fumo_roberta.webp")
    n "Roberta hasn't said a word. She brings her cigarette to her lips, and Sara watches her do it."
    n "The same slow drag. The same tight little pout. The same thin stream of smoke, let out a little at a time."
    n "Exactly the same. Like two dancers who learned the same choreography."
    n "Only Roberta doesn't close her eyes. She keeps them on Sara the whole time."
    ro "You look tired, Sara. Barbara works us hard, doesn't she?"
    s "It's just the cheese festival. It keeps coming back. Like a curse."
    ro "Mm. She only works hard the people she likes."
    n "Roberta smiles. The same sweet smile from yesterday. A little too wide."

    menu:
        sp "Something about the way they smoke..."
        "Look away and think about something else.":
            n "Sara looks at the rooftops, at a pigeon on the gutter, at anything else."
            sp "People smoke. It's not a mystery. Stop being a journalist for five minutes."
        "Keep watching them.":
            $ corruption(1, "Something about the way they smoke stays with Sara.")
            $ segna("ep1_guarda_fumo")
            n "Sara can't take her eyes off their mouths. The pout. The patience. The way the smoke leaves them like a sigh."
            sp "It's ridiculous. It's just smoke."
            $ cg("Reverse angle from the railing: Sara at the newsroom door, watching offscreen with parted lips; a thin wisp of smoke drifts past the railing", "images/cg/ep1/d2_22b_sara_guarda_fumo.webp")
            sp "So why does it look so... pleasant?"

label ep1_d2_terrazzino_fine:
    $ cg("A small back terrace: Jessica and Roberta lean on the railing, smoking; Sara stops in the doorway", "images/cg/ep1/d2_19_terrazzino.webp")
    n "Jessica stubs out her cigarette in the standing ashtray and stretches like a cat."
    je "Break's over! Barbara's back at four and she likes us at our desks. All smiley."
    ro "See you inside, Sara."
    n "They walk back in together, in step. Sara stays out on the terrace a little longer."
    n "The air still smells sweetly of smoke."
    sp "Two minutes of air. That's all I wanted."
    $ via_cg()
    return


## --- Scelta segreta: Sara fuma (segreto dei dev, decisione 17/11) ------------------
## Si arriva qui solo cliccando la sigaretta nascosta nella CG A8. «No»: la scena
## prosegue come se Sara avesse rifiutato. «Sì»: flag sara_fuma, filmato,
## Corruption a 100 (le tappe restano legate all'Interest).

label ep1_d2_segreto_fumo:
    $ cg("Sara's fingers close around the cigarette held out by Jessica's pink-nailed hand", "images/cg/ep1/d2_23_sara_prende.webp")
    n "Before she knows what she's doing, Sara's fingers close around the cigarette."
    n "Jessica's eyes go wide. Then she smiles, slowly, like a cat watching a door open."
    je "Oh! Oh, Sara."
    ro "Do you want to try? Just one. With us."
    sp "What am I doing? I don't smoke. I've never smoked."
    sp "And yet it's right there, between my fingers. Light. Warm from her hand."

    menu:
        sp "Just one?"
        "Pull your hand back.":
            n "Sara lets go as if the cigarette had burned her."
            s "No. No, sorry. I don't smoke."
            je "Not {i}yet{/i}!"
            n "Jessica sings it, as if it were the funniest thing in the world."
            return
        "Put it to your lips.":
            pass

    $ segna("sara_fuma")
    n "It's Jessica's own cigarette, already lit, still warm from her lips. Roberta leans in, close enough that Sara can smell her perfume."
    ro "Slowly. Lips like this. Like a kiss you're not giving to anyone."
    $ filmato("images/video/ep1/d2_v1_sara_fuma.webm")
    $ cg("Sara exhales through puckered lips, half-lidded, licking her lips with a slow, knowing smile; the top buttons of her blouse undone", "images/cg/ep1/d2_24_sara_fuma.webp")
    n "Sara draws. The smoke is warm and strange. She purses her lips, the way they do, and lets it out slowly, in a long thin stream that curls in the sunlight."
    n "She doesn't cough. She doesn't know why she doesn't cough."
    n "She opens her eyes and she's smiling. Almost laughing."
    n "Without thinking, she undoes the top button of her blouse. Then the second. Then the third. It's warm out here. That's all. It's just warm."
    n "She runs the tip of her tongue over her lips. They taste of smoke, and of something she doesn't have a name for yet."
    je "Look at her! Look at her, Roberta! She's a natural!"
    ro "I knew it. I always know."
    sp "It's just a cigarette. It's just one."
    sp "So why do I feel so... light?"

    $ corruption(100 - sara_corruption, "Sara smokes like them now.")
    $ segreti["fumo"] = "Smokes on the office terrace with Jessica and Roberta."
    $ segreto_trovato("Sara smokes, like Jessica and Roberta.")
    return

## Il seguito del terrazzino per chi ha appena fumato.
label ep1_d2_terrazzino_fumatrice:
    $ cg("Close-up of Roberta exhaling smoke with exactly the same puckered lips, eyes fixed on Sara", "images/cg/ep1/d2_21_fumo_roberta.webp")
    n "Three of them now, at the railing. Three slow drags. Three tight little pouts. Three thin streams of smoke."
    n "Roberta never takes her eyes off her."
    ro "Barbara works us hard, doesn't she? But she'll be so pleased with you."
    s "Pleased? Why would Barbara care if I smoke?"
    ro "Mm. She cares about everything we do."
    n "Roberta smiles. The same sweet smile from yesterday. A little too wide."
    sp "I should be worried. I should be thinking about [nome_compagno], about the smell on my blouse."
    sp "Instead I'm thinking that I'd like another one."
    jump ep1_d2_terrazzino_fine


## --- Sera: la palestra (Simon 1 e 2) --------------------------------------------

label ep1_d2_palestra:
    $ vai("palestra", "The gym — 6:00 p.m.")
    $ ambiente(None)
    $ musica("palestra")
    $ suono("armadietto")
    $ cg("Women's locker room: Joanie holds up a tight sports top; Sara clutches her baggy t-shirt", "images/cg/ep1/d2_05_spogliatoio.webp")

    n "The locker room smells like deodorant and somebody else's ambition."
    n "Sara pulls a baggy old t-shirt out of her bag. Joanie looks at it the way people look at a car accident."
    ch "No. Absolutely not. What is that?"
    s "It's a t-shirt. People wear them to the gym. I checked."
    ch "It's a tent, Sara. You could go camping in it."
    n "Joanie digs in her own bag and pulls out a sports top. Small. Black. Very small."
    ch "Here. I brought you a spare. Trust me."
    ch "You've been hiding under clothes like that since college. Nobody here is going to bite you."

    menu:
        sp "That thing is basically a bra with ambitions."
        "Keep the baggy t-shirt.":
            s "I'll keep my tent, thank you. First day. Baby steps."
            ch "Fine. Baby steps. But it's coming with us next time."
            n "Joanie puts the top back in her bag. She doesn't seem disappointed. She seems patient."
        "Try on Joanie's top.":
            $ confidence(1, "Sara dares a little.")
            $ corruption(1, "Sara likes being looked at a little.")
            $ segna("ep1_top_joanie")
            $ cg("Sara in front of the locker room mirror in the tight black top, surprised by herself", "images/cg/ep1/d2_06_top_specchio.webp")
            n "Sara turns to the mirror. For a second she doesn't recognize the woman looking back."
            sp "Oh. Oh, wow. That's... a lot of me."
            ch "That's {i}exactly{/i} enough of you. See? You look amazing."
            sp "[nome_compagno] has never seen me like this. Nobody has."

    $ vai("palestra", "The gym — 6:15 p.m.")
    $ ambiente("palestra")
    $ cg("Sara at the edge of the weight room, lost; Joanie beside her, completely at home", tuta_d2("07_ingresso"))
    ch "Breathe. Nobody bites."
    s "Joanie, everyone here is... sculpted."
    ch "And soon you will be too. More or less."

    n "Joanie elbows her and nods towards the trainers' desk."
    ch "And that is Simon. The reason I never skip a session."
    $ cg("Simon explaining an exercise to a client: not very tall, broad shoulders, dark hair, easy smile", "images/cg/ep1/d2_08_simon.webp")
    $ incontra("simon")
    ## N-061: Simon è alto 184 cm (vademecum S1).
    sp "He's tall. And those arms..."
    sp "He's definitely more muscular than [nome_compagno]. Not that it matters."

    $ cg("Joanie leaning towards Sara with a sly grin", "images/cg/ep1/d2_09_joanie_ammicca.webp")
    menu:
        ch "So? Tell me he's not hot."
        "«Okay, he's a good-looking guy.»":
            $ nota_sara("simon", "A good-looking guy. She admits it without a problem.")
            s "Okay, fine. He's a good-looking guy."
            ch "See? I knew you still had eyes. Having a boyfriend doesn't make you blind."
        "«I'm here to work out, not to look.»":
            $ nota_sara("simon", "Good-looking, but she's not interested. Or so she says.")
            s "I'm here to work out, Joanie. Not to look."
            ch "Sure. And I come here for the treadmill."
            sp "I'm not saying he isn't. It's just none of my business."

    n "As if he'd heard his name, Simon looks up from the desk. He sees Joanie, waves, and then his eyes stop on Sara."
    if fatto("ep1_top_joanie"):
        n "Just for a moment. A professional, polite moment. But Sara feels it all the same, all over the very small black top."
    else:
        n "Just for a moment. A polite nod for the new girl in the big t-shirt."
    $ cg("Simon at the desk raising a hand in greeting, looking straight at Sara", "images/cg/ep1/d2_10_simon_saluta.webp")
    ch "Hey, Simon! This is Sara."

    menu:
        sp "He's saying hello. To me."
        "Smile back at him.":
            $ interest("simon", 1, "Sara smiles back at him.")
            n "Sara smiles. Simon smiles back: a quick, open smile, like it costs him nothing."
            $ cg("Joanie leaning towards Sara with a sly grin", "images/cg/ep1/d2_09_joanie_ammicca.webp")
            ch "Ooh. Look at you."
            s "It's called being polite, Joanie."
        "Give him a quick nod.":
            n "Sara gives him a small nod and looks away, suddenly very interested in her shoelaces."
            $ cg("Joanie leaning towards Sara with a sly grin", "images/cg/ep1/d2_09_joanie_ammicca.webp")
            ch "Wow. Ice queen."

    $ tappa("simon", 1)

    ## Simon 2 — Joanie chiede a Simon di correggerle lo squat.
    $ vai("palestra", "The gym — 6:45 p.m.")
    $ cg("Stretching corner: Sara red-faced and out of breath on a mat; Joanie fresh and smiling", tuta_d2("11_fiatone"))
    n "Half an hour later Sara can barely breathe. Joanie, on the other hand, has a plan."
    n "She walks over to the squat rack and waves at the trainers' desk."
    ch "Simon? Sorry... could you check my squat? I think I'm doing something wrong with my back."
    si "Sure. Show me."
    $ cg("Weight room, squat rack: Simon behind Joanie: one hand on her hip, the other between her shoulder blades, correcting her posture", "images/cg/ep1/d2_12_squat_joanie.webp")
    si "Chest up. Weight on your heels... like that. Good."
    ch "Like this? Are you sure?"
    n "Joanie laughs a little too much. Leans back a little too much."
    sp "Joanie has a boyfriend. Mark. Sweet, patient Mark. Three years together."
    sp "He's being professional, you can tell. But she..."

    menu:
        sp "Where does a correction end and a flirt begin?"
        "Look away: it's none of her business.":
            n "Sara turns towards the window and counts the cars in the parking lot."
            sp "That's Joanie's business. Not mine."
        "Keep watching.":
            $ corruption(1, "Sara asks herself a new question.")
            $ segna("ep1_guarda_joanie")
            $ cg("Close-up of Sara on the mat, watching, lips parted, cheeks flushed from the workout", tuta_d2("13_sara_guarda"))
            sp "One hand on her hip. One on her back. Is that how it's done?"
            sp "And what if it were my back?"

    $ cg("Simon walks over to the mats, towel over his shoulder, friendly smile", "images/cg/ep1/d2_14_simon_sorride.webp")
    si "Great job, both of you. And you're new, right? Sara?"
    s "Sara. Yes. New and dying."
    si "If you need a hand with anything, just ask. That's what I'm here for."
    s "Thanks. For now I'm just trying to survive."
    si "Surviving is step one. Everything else comes later."
    $ nota_sara("simon", "He was kind with Joanie, and he didn't take advantage.")

    $ cg("Joanie, out of Simon's earshot, whispering to Sara with a satisfied smile", tuta_d2("15_joanie_sussurra"))
    ch "He remembered your name. After one hello. Just saying."
    s "He's a trainer, Joanie. Remembering names is his job."
    ch "Mm-hm."
    return


## --- Sera: a casa, l'invito alla cena aziendale ---------------------------------

label ep1_d2_sera:
    $ vai("casa", "Home — evening")
    $ ambiente(None)
    $ musica("casa")
    $ cg("Sara collapsed on the sofa, gym bag on the floor; Josh laughing and handing her an ice pack", "images/cg/ep1/d2_16_divano_dolori.webp")
    c "So? Did you survive the gym?"
    s "I found muscles I didn't know I had. All of them hurt. Even the ones in my ears."
    c "I'm proud of you. Seriously."
    n "He sits on the arm of the sofa. He's smiling, but he keeps turning his phone over in his hands."
    $ cg("Josh sitting on the arm of the sofa, nervous, turning his phone in his hands", "images/cg/ep1/d2_17_josh_invito.webp")
    c "I've got news that will make you forget the pain. Tomorrow night there's the company dinner. And this year partners are invited too."
    $ cg("Sara on the sofa with the ice pack, curious and a little wary", "images/cg/ep1/d2_18_sara_invito.webp")
    s "So I'm finally meeting the famous boss?"
    $ cg("Josh sitting on the arm of the sofa, nervous, turning his phone in his hands", "images/cg/ep1/d2_17_josh_invito.webp")
    c "Daniel. He's... a type. Difficult. But he's the one who matters. If I make a good impression, it's important for me."
    $ cg("Sara on the sofa with the ice pack, curious and a little wary", "images/cg/ep1/d2_18_sara_invito.webp")
    sp "I've never heard him talk about work with that face."

    menu:
        sp "A company dinner. With Daniel."
        "Be excited for him.":
            $ interest("josh", 1, "Sara is on his side.")
            s "Then we'll make a great impression. Both of us. I'll be the most charming partner in the room."
            c "You always are."
            n "He kisses her forehead and finally puts the phone down."
        "Say she's a bit worried about Daniel.":
            $ segna("ep1_preoccupata_daniel")
            s "Babe... every time you talk about him you look like you're going to the dentist."
            c "He's not that bad. He just likes to... test people."
            s "And what if he tests you in front of everyone?"
            c "Then I'll pass the test. Like always."
            sp "He said it like he was trying to convince himself."

    sp "Tomorrow night. Company dinner. I'll need something to wear."
    sp "And a body that doesn't hurt."
    return
