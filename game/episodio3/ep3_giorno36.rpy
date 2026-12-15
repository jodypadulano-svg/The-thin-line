## Lunedì 36 «After the Party» · scheda: docs/narrative/giorno36-scheda-2026-12-14.md
## (pianificazione dell'11/12, Q&A del 14/12). Inchiesta o pezzo sul ricevimento, terrazzino col fumo
## in faccia a step, pranzo con Jessica o con Joanie (fatti del 35), faccenda di Howard, palestra con la
## bilancia e il terzo episodio Simon–Joanie, cena di Josh o romanzo, telefono.
## Le CG nuove usano i segnaposto finché mancano; i video mancanti si saltano.

init python:
    def d36_pranzo_joanie():
        """Il pranzo è di Joanie se al 35 Sara ha ballato con Daniel o l'ha baciato (fatti, non Interest)."""
        return fatto("ep3_d35_ballo") == "daniel" or bool(fatto("ep3_d35_bacio_daniel"))

    def d36_sfotto():
        return fatto("ep3_d35_sfotto") or 0

    def d36_speciale_possibile():
        """La scelta speciale del terzo episodio: guardati il 17 e il 25, Corruption strettamente > 70."""
        return (bool(fatto("ep2_d17_ha_guardato_joanie_simon"))
                and bool(fatto("ep2_d25_ha_guardato_joanie_simon"))
                and store.sara_corruption > 70)


label ep3_d36:
    $ episodio = 3
    call nuovo_giorno(36, "After the Party")
    $ fascia_corrente = FASCE.index("mattina")
    call ep3_d36_colazione
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d36_dopo_inchiesta
    else:
        call ep3_d36_colore

    $ fascia_corrente = FASCE.index("lavoro")
    call ep3_d36_terrazzino
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d36_dopo_convocazione
        call barbara_gattina from ep3_d36_dopo_gattina
    $ fascia_corrente = FASCE.index("pranzo")
    if d36_pranzo_joanie():
        call ep3_d36_joanie
    else:
        call ep3_d36_jessica
    $ fascia_corrente = FASCE.index("lavoro")
    call barbara_fine_turno from ep3_d36_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call howard_faccende_dopo_lavoro(True, True, False) from ep3_d36_dopo_faccenda
    call ep3_d36_palestra
    call ep3_d36_spinning
    call ep3_d36_cena

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d36_notte
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Colazione -------------------------------------------------------------------------------------------------
## Dopo il 3° sfottò Josh è gentile e silenzioso; nessuna Suspicion.

label ep3_d36_colazione:
    $ vai("casa", "Home — Monday, 7:30 a.m.")
    $ musica("casa")
    if d36_sfotto() == 3:
        $ cg("Breakfast in the kitchen: Josh in his grey sweatshirt at the table reading the back of a cereal box, Sara's mug already set out with its handle turned towards her chair; Sara in her dressing gown in the doorway", "images/cg/ep3/d36_a1_cereali.webp")
        n "[nome_compagno] is up before her. The coffee's made. Her cup is out with the handle turned the way she likes it, and he's reading the back of the cereal box as if it were news."
        s "Morning."
        c "Morning. Good party."
        n "He said that in the taxi. He says it again now, in exactly the same voice, and goes back to reading about fibre."
        sp "He hasn't asked me anything. I think I'd rather he did."
    else:
        $ cg("Breakfast in the kitchen: Josh in a vest and suit trousers ironing a shirt on a towel spread over the kitchen table; Sara in her dressing gown with a mug, laughing", "images/cg/ep3/d36_a2_stiro.webp")
        n "[nome_compagno] is ironing a shirt on the kitchen table, on a towel, because the ironing board went missing in the summer and nobody's been brave enough to look for it."
        c "Do you think he meant it? Greene? God bless me?"
        s "He said it to the waiter as well."
        c "Then I'm in very good company."
    $ via_cg()
    return


## --- Mattina senza inchiesta · il colore del ricevimento -------------------------------------------------------

label ep3_d36_colore:
    $ vai("redazione", "The newsroom — Monday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("Sara at her newsroom desk in a pale blouse, typing, a printed page beside the keyboard covered in crossed-out adjectives", "images/cg/ep3/d36_b3_aggettivi.webp")
    n "Barbara wants four hundred words on the reception by eleven. «Colour,» she said. «Not facts. Everybody's got the facts.»"
    sp "Colour. Two hundred people, a band without a singer, and a man who knew the waiters' names."
    n "Sara starts with the waiter. Then she crosses out every adjective she's proud of, and it gets better."
    if fatto("ep3_d35_brindisi_merito"):
        sp "I don't put myself in it. It's the only true sentence nobody would believe."
    $ via_cg()
    return


## --- Il terrazzino ------------------------------------------------------------------------------------------
## Riusa le CG dei giorni 2 e 19 (stesso abito del 33). Il fumo in faccia guarda la Corruption all'arrivo,
## prima dell'eventuale sigaretta segreta; uno step al giorno (Ramo Bimbo, 11/12; soglia dello step 2: 14/12).

label ep3_d36_terrazzino:
    $ vai("redazione", "The newsroom — 10:45 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    n "Monday comes in grey. At a quarter to eleven Roberta passes Sara's desk without stopping and lifts two fingers to her lips, like a question."
    menu:
        sp "I've got the whole week to be good."
        "Go out with them.":
            pass
        "Stay at your desk.":
            n "Sara shakes her head at the screen. Roberta shrugs, the way you shrug at weather, and goes."
            return
    $ pause_terrazzino += 1
    $ segna("ep3_d36_pausa")
    $ _fumo_step = 1 if (bimbo == 0 and sara_corruption > 50) else (2 if (bimbo == 1 and sara_corruption > 55) else 0)
    $ vai("redazione", "The back terrace — 10:45 a.m.")
    $ ambiente(None)
    $ cg("A small back terrace: Jessica and Roberta lean on the railing, smoking; Sara stops in the doorway", "images/cg/ep1/d2_19_terrazzino.webp")
    je "He said good morning. The driver. He's never once said good morning."
    ro "He says it to everybody, Jess."
    je "He said it {i}to{/i} me. There's a difference. You can hear where it lands."
    ro "And you? The big party. Did [nome_compagno] behave?"
    if d36_sfotto() == 3:
        s "He was lovely. I wasn't, very."
        ro "Oh?"
        s "It doesn't matter. He made breakfast."
        n "Roberta looks at her for a second longer than the answer needs, and lets it go."
    else:
        s "He met one of the richest men in the country and asked him about his pension."
        ro "That's a keeper."
        je "That's a {i}husband{/i}."
    if fatto("ep3_d35_bacio_daniel"):
        sp "And I kissed somebody behind a hedge. That's not going out on this terrace."
    if fatto("sara_fuma"):
        n "Jessica tilts the packet. Sara takes one without looking either."
        ro "Monday. Thank God for it."
    else:
        $ via_cg()
        ## La CG serve alla scelta segreta: l'area invisibile è misurata su questa immagine.
        $ cg("Close-up of Sara in the doorway, Jessica's pink-nailed hand holding out a lit cigarette towards her", "images/cg/ep1/d2_22_sara_rifiuta.webp")
        n "Jessica holds out the packet without even looking. It's a habit now, like holding a door."
        menu:
            sp "She'll ask again on Wednesday. And on Thursday."
            "«No, thanks. I don't smoke.»":
                je "One day you'll say that and I won't believe you."
            "«No, thanks… Not today.»":
                je "Not today."
                ro "She said {i}today{/i}, Jess."
                je "I heard her."
            "(secret)" (segreto=(0.0, 0.47, 0.30, 0.53)):
                call ep1_d2_segreto_fumo from ep3_d36_segreto_fumo
    $ via_cg()
    $ cg("Jessica and Roberta side by side at the terrace railing, smoking in exactly the same pose, Sara beside them", "images/cg/ep2/d19_04_terrazzino.webp")
    if _fumo_step == 1:
        call ep3_d36_fumo_roberta
    elif _fumo_step == 2:
        call ep3_d36_fumo_jessica
    n "Roberta puts the end out on the railing and holds the door. Sara goes back to her desk with the grey still in her hair."
    $ via_cg()
    return


## Recupero dello step 1 (Roberta): stesso video e stesse battute del 33, ma nessuna finestra per firmare.
label ep3_d36_fumo_roberta:
    n "Roberta turns to say something. First she takes a long, slow drag, and holds it."
    $ via_cg()
    $ filmato("images/video/ep3/d33_fumo_roberta.webm", stop_music=False)
    $ cg("Close two-shot on the back terrace: Roberta, glasses and ponytail, blowing a full plume of smoke through puckered lips straight into Sara's face; Sara in a pale blouse, blinking, brows knit, lips parted, bewildered", "images/cg/ep3/d33_v1_fumo.webp")
    $ bimbo = max(bimbo, 1)
    $ segna("ep3_d36_fumo", 1)
    n "It comes slowly, in one thick plume, warm and a little sweet. It goes over Sara's mouth and her eyelashes and into her hair. Sara blinks and frowns, quite lost."
    if fatto("sara_fuma"):
        ro "There. Now you've had some of mine."
        n "Sara laughs, and blows hers back. Roberta closes her eyes for it, as if it were weather."
    else:
        ro "Oh. Sorry. Wrong way."
        n "She doesn't sound sorry, and she doesn't sound as if she isn't. Sara ought to step back. She notices that she ought to."
    sp "What was I about to say?"
    n "It comes back to her a second later. It just doesn't seem very urgent."
    if sara_stagista:
        ro "You did the right thing, going up there. I can see it on you. You stand better."
    else:
        ro "You should go up and see Barbara one day. Not today. One day. She likes a girl who knocks."
    return


## Step 2 (Jessica), gesto casuale. Video dedicato: il 36 non si chiude senza.
label ep3_d36_fumo_jessica:
    n "Jessica is laughing at something Roberta said about the driver. She takes a drag in the middle of it and turns round to tell Sara the end."
    $ via_cg()
    $ filmato("images/video/ep3/d36_fumo_jessica.webm", stop_music=False)
    $ cg("Close two-shot on the back terrace: Jessica, laughing, blowing a cloud of smoke straight into Sara's face; Sara in a pale blouse with her eyes half closed and her lips parted, a slow, puzzled smile", "images/cg/ep3/d36_v2_fumo.webp")
    $ bimbo = max(bimbo, 2)
    $ segna("ep3_d36_fumo", 2)
    n "The laugh and the smoke come out together, straight into Sara's face. It's warmer than Roberta's was, and it smells faintly of strawberry lip balm."
    if fatto("sara_fuma"):
        je "Ha. Got you."
        n "Sara blows hers straight back. Jessica squeals and ducks, and for a moment it's just three girls on a fire escape."
    else:
        je "Oh! Sorry, sorry. It was the laugh. Did it go in your eyes?"
        s "...No. Mostly my mouth."
        n "Sara laughs too, a second late, as if the joke had to come the long way round."
    ro "Jess. Manners."
    n "She says it smiling. It doesn't sound much like a telling-off."
    sp "I was going to say something. About [nome_compagno], or the driver. It was a good thing to say."
    n "It doesn't come back. She finds she doesn't mind waiting for it."
    return


## --- Pranzo · Jessica e il ricevimento ----------------------------------------------------------------------------

label ep3_d36_jessica:
    $ vai("redazione", "The newsroom kitchen — Monday, 1 p.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    if abito_gala == "nero":
        $ cg("The newsroom kitchen at lunchtime: Sara and Jessica at the little table with sandwiches; Sara, laughing, showing on her own hip how high a slit went, Jessica with her sandwich forgotten halfway to her mouth", "images/cg/ep3/d36_c1_jessica_nero.webp")
        je "Right. Tell me everything. Start with the dress and go slowly."
        s "Black. Long. Slits up to here."
        je "Up to {i}where{/i}?"
        n "Sara shows her, on her own hip, under the table. Jessica puts her sandwich down for it."
    else:
        $ cg("The newsroom kitchen at lunchtime: Sara and Jessica at the little table with sandwiches, Jessica leaning in with her chin on her hand, Sara smiling into her coffee", "images/cg/ep3/d36_c2_jessica_azzurro.webp")
        je "Right. Tell me everything. Start with the dress and go slowly."
        s "Blue. Long sleeves. Very sensible."
        je "Sara. One night in a villa, and you went as a librarian."
        s "A very expensive librarian."
    je "And Richard Greene? Is he as nice as he looks in the pictures?"
    s "Nicer. He knew the waiters' names. All of them."
    je "My dad says nobody gets that rich by being nice."
    s "Maybe he got rich first, and then he was nice."
    je "Anyone… you know. Interesting?"
    s "Magnus Larssen brought a girl. [nome_compagno] says girlfriend. I say assistant."
    je "What did she do all night?"
    s "Whatever he told her to."
    je "Girlfriend."
    if fatto("ep3_d35_brindisi_merito"):
        s "Daniel Blake thanked me. In his toast. In front of everyone."
        je "{i}Thanked{/i} you? What for?"
        s "An anecdote. It's a long story."
        n "It isn't. She just likes having it to herself."
    $ via_cg()
    return


## --- Pranzo · Joanie, la confidenza -----------------------------------------------------------------------------
## Dopo il ballo con Daniel o il bacio del 35. Nessun punto, nessuna scelta (Jody, 14/12). G2: Joanie si accende.

label ep3_d36_joanie:
    $ segna("ep3_d36_joanie_pranzo")
    $ _d36_stato = fatto("ep3_d35_stato_daniel")
    $ vai("strada", "The café opposite the newsroom — Monday, lunch")
    $ ambiente("caffe")
    $ musica("casa")
    $ cg("The café opposite the newsroom at lunchtime: Joanie already at the small window table with two coffees, pointing Sara into the chair opposite; Sara in a pale blouse, coat over her arm, trying not to smile", "images/cg/ep3/d36_d1_joanie_caffe.webp")
    ch "You haven't texted me since Saturday. That means something happened. Sit."
    if not fatto("ep3_d35_bacio_daniel"):
        s "Nothing happened. I danced."
        ch "With?"
        s "...Daniel."
        ch "Nothing happened, she says."
        s "It was one dance. His hand was on my back. That's where hands go."
        ch "Where on your back?"
        n "Sara reaches behind her to show her. It comes out lower than she meant to show."
        ch "Mm-hm."
        ## N-D36-4: col videoclip del 13 o il ballo del 18 Sara ha già ballato con Daniel.
        if fatto("ep1_d13_videoclip") or fatto("ep2_d18_ballo"):
            s "He didn't say a word. He just knew where we were going before I did."
        else:
            s "He didn't say a word. He just knew where we were going before I did. I've only ever danced with people who say sorry."
        $ via_cg()
        $ cg("Close shot across the café table: Sara with both hands round her cup, telling it quietly with a smile she can't hide, Joanie leaning far across the table with her chin on her hand, flushed, eyes shining", "images/cg/ep3/d36_d2_racconto.webp")
        n "Joanie's chin is on her hand. She isn't eating, and she's forgotten to pretend she is."
    elif _d36_stato == "B" or not fatto("ep3_d32_joanie_bacio"):
        if _d36_stato == "B":
            s "I kissed Daniel."
            ch "You {i}what{/i}?"
        else:
            s "I kissed Daniel. It's the second time."
            ch "The {i}second{/i}—"
            s "Let me finish."
        s "Behind a hedge. In Magnus Larssen's garden. With two hundred people on the other side of it."
        ch "Who saw?"
        s "Nobody. A hedge, Jo."
        ch "No, slower. Who moved first? Where were his hands? Did you shut your eyes?"
        $ via_cg()
        $ cg("Close shot across the café table: Sara with both hands round her cup, telling it quietly with a smile she can't hide, Joanie leaning far across the table with her chin on her hand, flushed, eyes shining", "images/cg/ep3/d36_d2_racconto.webp")
        n "So Sara tells her, quietly, with both hands round her cup. Joanie comes further and further across the table, and the colour comes up her neck."
        s "I thought I'd feel terrible this morning. I made [nome_compagno] toast. I felt fine. That's the bit I can't get over."
    else:
        if fatto("ep3_d32_joanie_ancora") == "si":
            ch "You said yes. On Thursday. You said yes, and then you went and did it."
        else:
            ch "«I don't know,» she said. On Thursday. Look at you."
        s "In the garden. Behind a hedge. I didn't even pretend to decide this time."
        $ via_cg()
        $ cg("Close shot across the café table: Sara with both hands round her cup, telling it quietly with a smile she can't hide, Joanie leaning far across the table with her chin on her hand, flushed, eyes shining", "images/cg/ep3/d36_d2_racconto.webp")
        if abito_gala == "nero":
            s "Somebody called him for the toast. If they hadn't, I don't know where his hand would've ended up."
            s "I know where I wanted it."
            n "Joanie doesn't laugh. She lets out a breath she's been holding since the word {i}hand{/i}."
        else:
            n "Joanie wants it all again, slower. Sara gives it to her, and the colour comes up Joanie's neck as if it had happened to her."
    if d36_sfotto() >= 1:
        s "And I made fun of [nome_compagno]. For Daniel. He asked me to, and I did."
        ch "...And [nome_compagno]?"
        s "He laughed. He always laughs."
        if d36_sfotto() == 3:
            s "Then he stopped."
        ch "And you liked it."
        n "It isn't a question. Sara doesn't answer it, and Joanie doesn't ask it again."
    if fatto("ep3_d32_joanie_bacio"):
        ch "My sofa's still there. Any night."
    else:
        ch "If you ever need to have been at mine, you were at mine. Since seven. We cried at a film."
    ch "I've got to run. Gym tonight."
    sp "She looks the way I feel. Why does she look the way I feel?"
    $ via_cg()
    $ ambiente(None)
    return


## --- Palestra · obbligatoria ----------------------------------------------------------------------------------------
## La bilancia ogni giorno; poi una sola sessione: coppia, livello successivo o generico.

label ep3_d36_palestra:
    $ vai("palestra", "The gym — Monday, 6 p.m.")
    $ ambiente("palestra")
    $ musica("palestra")
    call palestra_bilancia

    $ palestra_sessione()
    if palestra_progressi_pronti():
        call ep2_d25_progressi
    $ _coppia_attiva = fatto("simon_coppia_fatto") and not percorso("simon").chiuso
    if palestra_coppia_pronta():
        call palestra_invito_coppia
        if _return:
            $ simon_registra_primo_allenamento()
            call ep2_d25_montaggio
        else:
            call palestra_allenamento_generico
    elif _coppia_attiva and simon_allenamento_livello == 0:
        call palestra_lat_machine
    elif _coppia_attiva and simon_allenamento_livello == 1:
        call palestra_goblet_squat
    elif _coppia_attiva and simon_allenamento_livello == 2:
        call palestra_panca
    elif _coppia_attiva and simon_allenamento_livello == 3:
        call palestra_stacco
    else:
        call palestra_allenamento_generico
    return


## --- Il terzo episodio Simon–Joanie · lo studio di spinning ------------------------------------------------------
## Per tutte. Nessuno vede Sara, nemmeno nella scelta speciale (Jody, 14/12). Video dedicato.

label ep3_d36_spinning:
    $ vai("palestra", "The gym — Monday, 7:15 p.m.")
    $ ambiente(None)
    $ musica(None)
    $ segna("ep3_d36_visto_joanie_simon")
    $ cg("Through the round window of a door into a darkened spinning studio: only the small blue lights of the bikes, Joanie sitting on the handlebars of the instructor's bike, Simon standing close in front of her", "images/cg/ep3/d36_f1_oblo.webp")
    n "The last class has gone home. Sara's hair is still wet from the shower when she takes the long way out, past the spinning studio, because they're mopping the front corridor."
    n "The studio lights are off. The little blue lights on the bikes are still on, and there's music, low, the kind nobody teaches a class to."
    n "Through the round window in the door: Joanie, sitting on the handlebars of the instructor's bike, and Simon standing in front of her."
    if fatto("ep2_d17_ha_guardato_joanie_simon") and fatto("ep2_d25_ha_guardato_joanie_simon"):
        sp "The stretching room. The office. And now here. I know what happens next. I know where I'm standing."
    else:
        sp "Joanie. Of course it's Joanie."
    if fatto("ep3_d36_joanie_pranzo"):
        sp "«Gym tonight.» She said it over her coffee, with her eyes shining. I thought it was for me."
    else:
        n "Mark's face comes to her, the way it did the first time. It doesn't stay as long."
    menu:
        sp "There's a fire door ten steps away. Nobody would ever know which way I went."
        "Stay a moment.":
            $ segna("ep3_d36_ha_guardato_joanie_simon")
            $ via_cg()
            $ filmato("images/video/ep3/d36_spinning_joanie_simon.webm")
            $ cg("Through the round window of the spinning studio door: Joanie leaning back on her hands on the handlebars, laughing at the ceiling, Simon kissing the side of her throat, both lit blue", "images/cg/ep3/d36_f2_spinning.webp")
            n "Joanie leans back on her hands. Simon kisses the side of her throat, slowly, as if he were counting, and she laughs at the ceiling."
            if d36_speciale_possibile():
                call ep3_d36_speciale
            else:
                n "Sara stays until Joanie's laugh turns into something else. Then she goes, before the song ends, while the music still covers her steps."
        "Go.":
            n "Sara goes round the front after all, across the wet floor. The cleaner tuts at her. She apologises more than the floor needs."
    $ via_cg()
    return


## Scelta speciale (pianificazione dell'11/12): Simon +2, Joanie +2, Corruption +5. Rinunciare: nessun effetto.
label ep3_d36_speciale:
    menu:
        sp "My heart's going like I've done the whole class."
        "Stay. All the way.":
            $ segna("ep3_d36_joanie_simon_speciale")
            $ interest("simon", 2, "Sara stayed at the spinning studio window.")
            $ interest("amica", 2, "Sara stayed at the spinning studio window.")
            $ corruption(5, "Sara stayed at the window all the way.")
            $ via_cg()
            $ cg("The dark corridor outside the spinning studio: Sara with her back half to us at the round window, the blue light on her face, her lips parted in a small secret smile", "images/cg/ep3/d36_f3_sara_oblo.webp")
            n "Neither of them looks at the door. In there, there's only the two of them and the blue lights. Out here, there's only Sara."
            call scena_nsfw("d36_spinning")
            n "When Sara opens her eyes again, the song has changed. She goes, quietly, and on the bus she can't stop smiling at the window."
        "Go now.":
            n "Sara takes a step back from the glass, then another. In the car park the cold air feels like an answer to something."
    return


## --- Sera · la cena di Josh -----------------------------------------------------------------------------------------
## Stare con lui (nessun effetto) o scrivere (Confidence +1, Jody 14/12).

label ep3_d36_cena:
    $ vai("casa", "Home — Monday, 8 p.m.")
    $ musica("casa")
    $ cg("The kitchen in the evening: Josh in an apron stirring a pan of risotto, a lit candle on the laid table; Sara in the doorway with her gym bag on her shoulder", "images/cg/ep3/d36_g1_risotto.webp")
    n "[nome_compagno] has made risotto. Real risotto, the kind you have to stand over. He's been standing over it, by the look of the kitchen."
    if fatto("ep3_d36_ha_guardato_joanie_simon"):
        c "It was ready twenty minutes ago. It's fine. It's just {i}more{/i} risotto now."
    if d36_sfotto() == 3:
        n "There's a candle on the table. On a Monday. He doesn't say anything about yesterday, and he's been cooking for an hour not to."
    menu:
        sp "He's lit a candle. I've got a chapter open."
        "Stay with him.":
            $ segna("ep3_d36_sera", "josh")
            n "They eat on the sofa with the plates on their knees. He tells her about a man at work who writes every email in capitals, and she laughs in the right places, and in a few of the wrong ones, and he doesn't mind."
            if d36_sfotto() == 3:
                c "I was a bit of an idiot yesterday. Wasn't I?"
                s "You weren't."
                n "He looks so relieved that she has to look at her plate."
        "Write.":
            $ segna("ep3_d36_sera", "romanzo")
            call ep3_d36_romanzo
    $ via_cg()
    return


label ep3_d36_romanzo:
    n "She takes her plate to the desk. [nome_compagno] says of course, and means it, which makes it both better and worse."
    $ via_cg()
    $ cg("Sara at her desk in the lamplight with the laptop open and a half-finished plate of risotto beside it, a pencil behind her ear", "images/cg/ep3/d36_g2_romanzo.webp")
    n "She writes a party. She hadn't meant to. A big house, a band without a singer, a woman in a dress she'd never have chosen for herself."
    if fatto("ep3_d35_bacio_daniel"):
        n "Then she writes a hedge. She looks at the hedge for a long time. She doesn't put anybody behind it yet."
    else:
        n "The woman spends the whole party waiting for something to happen to her. On the last page, Sara sends her out into the garden on her own."
    sp "Something ought to happen to her. She ought to make it happen."
    $ segna("ep3_d36_romanzo")
    $ confidence(1, "Sara spent Monday night writing.")
    return


## --- Notte ---------------------------------------------------------------------------------------------------------------

label ep3_d36_notte:
    $ vai("camera", "Home — Monday night")
    $ ambiente(None)
    $ musica("notte")
    $ cg("The dark bedroom with the bedside lamp still on: Josh asleep on his side with one hand stretched across to Sara's side of the bed; Sara propped up beside him with her phone", "images/cg/ep3/d36_h1_notte.webp")
    n "[nome_compagno] falls asleep with the light on, one hand still on her side of the bed."
    $ via_cg()
    call telefono_minuti_sessione(22 * 60 + 30, 23 * 60 + 30, "Go to sleep") from ep3_d36_telefono
    return
