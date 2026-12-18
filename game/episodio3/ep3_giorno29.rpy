## Lunedì 29: redazione, Jessica, Magnus, eventuale palestra e Howard, cena con Josh, romanzo, telefono.
## Le CG nuove usano i segnaposto della regia. I giorni 30 e 31 consumano il taglio
## dell'articolo; la futura copertina usa sara_pseudonimo.

default ep3_articolo_taglio = ""
default sara_pseudonimo = ""

label ep3_inizio:
    call ep3_d29 from ep3_dopo_giorno29
    call ep3_d30 from ep3_dopo_giorno30
    call ep3_d31 from ep3_dopo_giorno31
    call ep3_d32 from ep3_dopo_giorno32
    call ep3_d33 from ep3_dopo_giorno33
    call ep3_d34 from ep3_dopo_giorno34
    call ep3_d35 from ep3_dopo_giorno35
    call ep3_d36 from ep3_dopo_giorno36
    call ep3_d37 from ep3_dopo_giorno37
    call ep3_d38 from ep3_dopo_giorno38
    call ep3_d39 from ep3_dopo_giorno39
    $ musica(None, dissolvenza=0)
    scene bg nero with fade
    n "End of Day 39."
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
    call ep3_d29_quaderno
    call barbara_fine_turno from ep3_d29_dopo_fine_turno_barbara
    $ fascia_corrente = FASCE.index("sera")
    menu:
        sp "I've still got my gym bag under the desk."
        "Go to the gym.":
            call ep3_d29_palestra
        "Go home.":
            pass

    call howard_faccende_dopo_lavoro(True, True, False) from ep3_d29_dopo_faccenda
    call ep3_d29_cena
    call ep3_d29_romanzo
    call ep3_d29_telefono
    $ ambiente(None)
    $ musica(None)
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
    s "How long have I got?"
    ba "Wednesday. Midday would be kind. Five o'clock is what you'll do."
    s "And how many words?"
    ba "As many as it can stand. When it starts repeating itself, you've passed it."
    s "Is there anything you don't want?"
    ba "The smell of old books. If I read «the smell of old books», I'll give the page to the horoscopes."
    s "I wasn't going to."
    ba "You were. Everybody does. It's the first thing they reach for."
    n "Barbara taps the empty page twice with her nail, as if to wake it up."
    ba "It's got your name on it. Your actual name, at the top. Think about whether you like it there."
    n "Then she's gone, calling to somebody about a photograph before she's reached the next desk."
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
    je "How was your Sunday? You've got a Sunday face."
    s "What's a Sunday face?"
    je "Like somebody's fed you."
    s "Lunch at my parents'. My dad told [nome_compagno] about the newspaper I made when I was eight."
    je "You had a newspaper?"
    s "One copy. Under their bedroom door. All the news was about the neighbours' spaniel."
    je "Did you sign it?"
    s "Miss Penelope Quill."
    je "Oh, that's a very good name. She sounds like she checked her facts."
    s "She made every one of them up."
    n "Jessica laughs into her cup and has to wipe the window with her sleeve."
    s "What about yours?"
    je "My Sunday?"
    n "She thinks about it for longer than a Sunday should need."
    je "I was at home. Barbara didn't ring. I put my phone on the table where I could see it."
    je "About four o'clock I stopped looking at it. I don't know why four."
    s "What did you do then?"
    if fatto("ep2_d19_libro_restituito"):
        je "I read nine pages of {i}Middlemarch{/i}. Then I went back and read them again, because I'd been arguing with the first lot."
        s "Who won?"
        je "I don't know yet. I wrote something in the margin."
    elif fatto("ep2_d19_appunto_jessica"):
        je "I looked for {i}Middlemarch{/i}. All over the flat. Then I remembered I'd given it to you."
        s "I've still got it. Do you want it back?"
        je "Not yet. Keep arguing with me first. I want to see who wins."
    else:
        je "I looked at the shelf. There's a clean stripe in the dust where the books were."
        s "Did you dust it?"
        je "No. I left it."
    je "Anyway. Work."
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
    je "The box."
    s "What box?"
    je "The one I took to the charity shop. All my books."
    n "She says it carefully, one word at a time, as if somebody might correct her."
    je "I'd like to know who's got them now. Who's reading my {i}Anna Karenina{/i}. Whether they mind the coffee rings."
    menu:
        sp "That's the first thing I've heard her want that nobody gave her."
        "«Then let's find them together.»":
            s "Then let's find them. Together."
            je "Together. Yes. You can do the asking, and I'll... no. I'll do the asking. You stand next to me."
            s "Deal."
            $ segna("ep3_d29_jessica_insieme")
        "«Find them on your own. So it's yours.»":
            s "Do it. And do it on your own, so that it's yours."
            je "Mine."
            n "Her lips make the word once more, without any sound. Then she puts the teaspoon in her pocket instead of back in the drawer."
            $ segna("ep3_d29_jessica_sola")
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
    if sara_pseudonimo == "Penelope Quill":
        sp "The girl with the stapler. She never once asked anybody if she was allowed."
        sp "She'd be unbearable about this. She'd want it in capitals."
        n "Sara writes the two words in her old round handwriting without meaning to."
    elif sara_pseudonimo == "Laura Fatal":
        sp "Laura Fatal doesn't apologise for taking up a whole page."
        sp "It's a bit much. She'd say that was the point."
        n "Sara presses so hard on the F that it comes through to the sheet underneath."
    else:
        sp "Scarlett Lace. I couldn't read that out to my mother."
        sp "That might be what it's for."
        n "Sara looks over her shoulder before she writes it, as though the letters could be heard."
    n "Magnus asked which part of the book she'd write differently. She turns back a few pages of the notebook to look."
    ## N-230/N-231: dal giorno 15 la protagonista bacia lo sconosciuto, e a casa c'è il fidanzato.
    sp "The kiss. I wrote it, and then I spent half a page apologising for it. Nobody called [sara_pseudonimo] would apologise."
    sp "And the fiancé. I keep giving him an excuse. Would she?"
    $ via_cg()
    $ cg("Overhead detail of Sara's hand lifting the pen from the line she just wrote; the signature at the top edge is softly out of focus", "images/cg/ep3/d29_c3_firma.webp")
    n "She writes [sara_pseudonimo] at the top of the page and looks at it for a while."
    $ via_cg()
    return


## --- Fine turno · Barbara e il quaderno (approvata da Jody il 09/12) ------------------------------
## Nessun punteggio, solo il flag della scelta.

label ep3_d29_quaderno:
    $ vai("redazione", "The newsroom — Just before five")
    $ ambiente("redazione")
    $ musica("barbara")
    $ barbara_cg_turno("Side close-up at the same desk: Sara with the pen above the open notebook as someone stops beside her", "images/cg/ep3/d29_c2_prima_della_firma.webp")
    n "Half the desks are empty when a shadow stops across the notebook."
    ba "You've been very quiet down here. I don't trust it."
    s "I was thinking."
    ba "In ink. That's serious."
    n "Barbara doesn't look at the page. She looks at Sara not covering it yet."
    ba "Whose is that, at the top?"
    s "Nobody's. Not yet."
    menu:
        sp "Her hand's already on the back of my chair."
        "Cover the notebook.":
            n "Sara closes the notebook and leaves her palm on the cover."
            s "It isn't ready to be anybody's."
            ba "Good. Most people show me things much too early."
            n "She sounds pleased and a little put out, in about equal parts."
            ba "When it is ready, I'd like to be asked. Not told. Asked."
            $ segna("ep3_d29_quaderno_coperto")
        "Let her read it.":
            n "Sara turns the notebook round on the desk. Barbara bends, and reads one line without touching the paper."
            ba "[sara_pseudonimo]."
            n "She tries it once more, quietly, to hear where it falls."
            ba "She sounds like a woman who smokes."
            s "Is that good?"
            ba "From me? Very."
            ba "I won't ask what she writes. I'll wait until you can't help telling me."
            $ segna("ep3_d29_quaderno_letto")
    if ep3_articolo_taglio:
        ba "And, Sara. Whoever she is, my page is still due on your desk before hers."
        s "You'll get both."
        ba "I'm sure I will."
    else:
        ba "And, Sara. Whoever she is, I want you in by nine looking as if you've slept."
        s "I'll try."
        ba "Try prettily."
    n "Barbara straightens, and the smell of her perfume stays by the keyboard a good minute after she's gone."
    $ via_cg()
    return


label ep3_d29_palestra:
    $ vai("palestra", "The gym — Monday evening")
    $ ambiente("palestra")
    $ musica("palestra")
    call palestra_tapis_occupati

    $ palestra_sessione()
    if palestra_progressi_pronti():
        call ep2_d25_progressi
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


## --- Sera · cena con Josh (approvata da Jody il 09/12) -------------------------------------------
## Prima del romanzo. Dirgli lo pseudonimo Josh +1; tenerlo per sé nessun effetto.

label ep3_d29_cena:
    $ vai("casa", "Home — Monday evening")
    $ ambiente(None)
    $ musica("casa")
    $ cg("Monday dinner in the kitchen: Josh in a grey T-shirt serving from the pan, Sara in her sage green top sitting at the table with her chin on her hand", "images/cg/ep3/d29_i1_cena.webp")
    n "[nome_compagno] has made the one thing with chickpeas that he's sure of. He serves it straight from the pan."
    c "So? Good Monday?"
    s "Long. Mostly good."
    n "She hasn't stopped thinking about the line at the top of the page."
    menu:
        sp "I wrote a name down today. He doesn't know there is one."
        "Write the name on a napkin for him.":
            s "Promise you'll be normal about it."
            c "I'm famously normal."
            $ via_cg()
            $ cg("Close view across the kitchen table: Sara's hand sliding a paper napkin with a name written on it towards Josh, his fingers reaching for it, the writing out of focus", "images/cg/ep3/d29_i2_tovagliolo.webp")
            n "She writes [sara_pseudonimo] on a paper napkin and slides it past the salt."
            if sara_pseudonimo == "Penelope Quill":
                c "Penelope. The spaniel one? You're bringing her back?"
                s "She's had a long rest."
                c "She was fearless. I've only heard the stories, but she was fearless."
            else:
                c "[sara_pseudonimo]."
                n "He says it again, slower, like somebody announcing a prize."
                c "She sounds like she doesn't do the washing up."
                s "She definitely doesn't."
            n "He doesn't leave the napkin on the table. He folds it into his pocket."
            $ interest("josh", 1, "Sara told him her pen name.")
            $ segna("ep3_d29_nome_detto")
        "«Just work.»":
            s "Just work. Pages and coffee."
            c "The classics."
            n "He tells her about a man on the bus who was eating soup out of a mug. The name stays where it is, in her bag, on the first line of a notebook."
    $ via_cg()
    return


## --- Notte · telefono -----------------------------------------------------------------------------

label ep3_d29_telefono:
    $ vai("camera", "Home — Monday night")
    $ musica("notte")
    $ cg("Sara in bed in her sage green top, propped on the pillow under the bedside lamp, reading her phone", "images/cg/ep3/d29_i3_telefono.webp")
    n "She closes the laptop and takes the phone to bed."
    $ via_cg()
    call telefono_minuti_sessione(22 * 60, 23 * 60, "Go to sleep")
    return


label ep3_d29_romanzo:
    $ fascia_corrente = FASCE.index("notte")
    $ vai("casa", "Home — Monday night")
    $ ambiente(None)
    $ musica("notte")
    $ cg("Monday night at home. Wide side shot of Sara in home clothes, alone at the laptop under a single lamp, a mug within reach", "images/cg/ep3/d29_h1_romanzo.webp")
    ## N-229: «The Quiet Room» è il libro di Darius (giorno 24), non il romanzo di Sara.
    n "At home, Sara opens the manuscript. She rereads the last paragraph and starts typing from the line below it."
    $ via_cg()
    $ cg("Close view of Sara's fingers returning to the keys after a revision; the new paragraph is blurred and her untouched tea sits beside the laptop", "images/cg/ep3/d29_h2_revisione.webp")
    n "A few lines in, she takes a word out. The sentence is better without it. She lets the tea cool and keeps going."
    $ via_cg()
    return
