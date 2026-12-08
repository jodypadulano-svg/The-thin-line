## Lunedì 29: redazione, Jessica, Magnus, eventuale palestra e Howard, romanzo a casa.
## Le CG nuove usano i segnaposto della regia. I giorni 30 e 31 consumano il taglio
## dell'articolo; la futura copertina usa sara_pseudonimo.

default ep3_articolo_taglio = ""
default sara_pseudonimo = ""

label ep3_inizio:
    call ep3_d29 from ep3_dopo_giorno29
    call ep3_d30 from ep3_dopo_giorno30
    $ musica(None, dissolvenza=0)
    scene bg nero with fade
    n "End of Day 30."
    return


label ep3_d29:
    $ episodio = 3
    call nuovo_giorno(29, "Byline")
    $ fascia_corrente = FASCE.index("mattina")
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d29_dopo_inchiesta
    else:
        call ep3_d29_articolo

    $ fascia_corrente = FASCE.index("lavoro")
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d29_dopo_convocazione
    call ep3_d29_jessica
    call ep3_d29_magnus
    call barbara_fine_turno from ep3_d29_dopo_fine_turno_barbara
    $ fascia_corrente = FASCE.index("sera")
    menu:
        sp "I've still got my gym bag under the desk."
        "Go to the gym.":
            call ep3_d29_palestra
        "Go home.":
            pass

    call howard_faccende_dopo_lavoro(True, True, False) from ep3_d29_dopo_faccenda
    call ep3_d29_romanzo
    $ ambiente(None)
    $ luogo_corrente = ""
    return


label ep3_d29_articolo:
    $ vai("redazione", "The newsroom — Monday morning")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("Newsroom, Monday morning. Medium two-shot in office clothes: Barbara puts the open flatplan on Sara's desk and points to a full empty page", "images/cg/ep3/d29_a1_barbara_pagina.webp")
    ba "Leave the horoscopes today. I've got a whole page for you. Second-hand bookshops."
    s "A whole page?"
    ba "Yes. What would you do with it?"
    menu:
        "Pitch a practical piece.":
            $ ep3_articolo_taglio = "convenzionale"
            $ via_cg()
            $ cg("Reverse angle from Barbara's shoulder: Sara leans forward at the desk and counts off booksellers and readers on two fingers", "images/cg/ep3/d29_a2_taglio_pratico.webp")
            s "I'd ask the booksellers what they put out front and why. Then I'd ask the people who've just bought something what they came in looking for."
            ba "Good. See how often those are the same thing."
        "Start with a dedication.":
            $ ep3_articolo_taglio = "personale"
            $ via_cg()
            $ cg("Reverse angle from Barbara's shoulder: Sara looks up from the empty page as the idea of a dedication takes shape, one hand resting flat on the paper", "images/cg/ep3/d29_a2_taglio_personale.webp")
            s "I'd start with a dedication in a book somebody bought second-hand. A sentence written for one person, and now the only person reading it is a stranger."
            ba "Find me a real one. I want to know what it says."
    $ via_cg()
    $ cg("Over Sara's shoulder after Barbara leaves: the open flatplan beside her keyboard and the opening lines of a new document, screen text out of focus", "images/cg/ep3/d29_a3_prime_domande.webp")
    n "Sara opens a new document and starts writing the questions she'll need answered before she can finish the page."
    $ via_cg()
    return


label ep3_d29_jessica:
    $ vai("redazione", "The newsroom — Afternoon break")
    $ ambiente("redazione")
    $ musica("redazione")
    $ barbara_cg_turno("Afternoon in the newsroom. Wide two-shot of Jessica and Sara in office clothes by the window, coffee cups in hand, desks behind them", "images/cg/ep3/d29_b1_caffe.webp")
    je "Coffee? I'll get it if you come with me."
    n "They drink it by the window. Jessica has brought a teaspoon for a cup she hasn't put sugar in."
    je "You know when a piece comes back from layout and you can see exactly what you fixed?"
    s "Usually I can see what I missed."
    $ via_cg()
    $ barbara_cg_turno("Close profile of Jessica by the window as she admits what she wants, coffee cup and unused teaspoon held at chest height, Sara's shoulder in the foreground", "images/cg/ep3/d29_b2_confidenza.webp")
    je "Well, that too. I like doing it. But I'd love to take something from the first phone call all the way to the page, just once."
    je "I'd like to be able to point at a piece and say I did that."
    s "What would you start with?"
    $ via_cg()
    $ barbara_cg_turno("Reverse two-shot by the same window: Sara is listening, cup lowered; Jessica turns to her, suddenly ready to answer", "images/cg/ep3/d29_b3_risposta.webp")
    n "Jessica turns towards her. She already has an answer."
    $ via_cg()
    return


label ep3_d29_magnus:
    $ vai("redazione", "The newsroom — Late afternoon")
    $ ambiente("redazione")
    $ musica("magnus")
    $ barbara_cg_turno("Late afternoon in the newsroom. Over Sara's shoulder at her desk: the open email, keyboard and notebook, with the message text unreadable", "images/cg/ep3/d29_c1_email_magnus.webp")
    n "There's a short email from Magnus waiting when Sara gets back to her desk."
    ed "{i}A question for when you have five minutes. Would you write any part of the book differently if you knew it would appear under another name? If so, try one on paper.{/i}"
    $ via_cg()
    $ barbara_cg_turno("Side close-up at the same desk: Sara reflecting, pen poised above the first blank line of the open notebook", "images/cg/ep3/d29_c2_prima_della_firma.webp")
    if fatto("ep2_d28_penelope_quill"):
        sp "Penelope Quill never worried about anybody finding her name on the front."
    n "Sara pulls her notebook out from under the keyboard and leaves a line free for the name."
    menu:
        "Penelope Quill":
            $ sara_pseudonimo = "Penelope Quill"
        "Laura Fatal":
            $ sara_pseudonimo = "Laura Fatal"
        "Scarlett Lace":
            $ sara_pseudonimo = "Scarlett Lace"
    $ via_cg()
    $ cg("Overhead detail of Sara's hand lifting the pen from the line she just wrote; the signature at the top edge is softly out of focus", "images/cg/ep3/d29_c3_firma.webp")
    n "She writes [sara_pseudonimo] at the top of the page and looks at it for a while."
    $ via_cg()
    return


label ep3_d29_palestra:
    $ vai("palestra", "The gym — Monday evening")
    $ ambiente("palestra")
    $ musica("palestra")
    call palestra_tapis_occupati

    $ palestra_allinea()
    if palestra_coppia_pronta():
        call palestra_invito_coppia
        if _return:
            $ simon_registra_primo_allenamento()
            call ep2_d25_montaggio
        else:
            call palestra_allenamento_generico
    elif fatto("simon_coppia_fatto") and not percorso("simon").chiuso and simon_allenamento_livello == 0:
        call palestra_lat_machine
    else:
        call palestra_allenamento_generico

    $ palestra_sessione()
    $ ambiente(None)
    return


label palestra_tapis_occupati:
    $ cg("Monday evening at the gym. Wide shot from behind Sara in training clothes, occupied treadmills in a row and one free stationary bike in the foreground", "images/cg/ep3/d29_g1_palestra.webp")
    n "Every treadmill is taken. One of the bikes is free."
    menu:
        "Wait for a treadmill.":
            $ via_cg()
            $ cg("Medium shot beside the water fountain, Sara waiting as the woman on the end treadmill steps down", "images/cg/ep3/d29_g2_aspetta_tapis.webp")
            n "Sara waits by the water fountain. When the woman on the end machine steps off, Sara takes her place."
        "Start on the bike.":
            $ via_cg()
            $ cg("Low three-quarter shot of Sara in the same training clothes, lowering the saddle of the stationary bike with the row of treadmills behind her", "images/cg/ep3/d29_g2_cyclette.webp")
            n "Sara lowers the saddle a notch and starts pedalling. By the time a treadmill comes free, she's settled into a rhythm."
    $ via_cg()
    return


label ep3_d29_romanzo:
    $ fascia_corrente = FASCE.index("notte")
    $ vai("casa", "Home — Monday night")
    $ ambiente(None)
    $ musica("notte")
    $ cg("Monday night at home. Wide side shot of Sara in home clothes, alone at the laptop under a single lamp, a mug within reach", "images/cg/ep3/d29_h1_romanzo.webp")
    n "At home, Sara opens {i}The Quiet Room{/i}. She rereads the last paragraph and starts typing from the line below it."
    $ via_cg()
    $ cg("Close view of Sara's fingers returning to the keys after a revision; the new paragraph is blurred and her untouched tea sits beside the laptop", "images/cg/ep3/d29_h2_revisione.webp")
    n "A few lines in, she takes a word out. The sentence is better without it. She lets the tea cool and keeps going."
    $ via_cg()
    return
