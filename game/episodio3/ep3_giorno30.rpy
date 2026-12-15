## Martedì 30 · «Common Ground». Scheda: docs/narrative/giorno30-scheda-2026-12-08.md (Q&A 08/12).
## Mattina: inchiesta (Hotel Gaston, archivio dell'altro quotidiano) o pagina delle librerie.
## Fine turno: contratto di Barbara per chi non è stagista. Niente palestra.
## Pianerottolo: la lite sugli scatoloni, tre bivi; tre difese libere attivano la Crocerossina.
## Da Howard: prima faccenda in divisa se il complesso si è appena attivato, altrimenti il prossimo
## gradino della scala (5 visite → album, step 6). Cena in tre versioni; chi non è entrata da Howard
## ha poi «The vow» con Josh. Infine telefono e inviti per il 31.
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini.

default ep3_d30_esito = ""            ## "josh", "neutrale" o "howard"

init python:
    def ep3_d30_invitabili():
        """Chi Sara può invitare per mercoledì 31 (Jody, 08/12): soglie del 23, Jacob al primo
        incontro non ancora vissuto, Simon da Interest 16. Vuoto se c'è già un appuntamento."""
        if store.ep2_d31_appuntamento is not None:
            return []
        soglie = (("amica", 12), ("amico", 12), ("daniel", 24), ("howard", 14), ("simon", 16))
        rubrica_ = contatti()
        chi = [k for k, v in soglie
               if k in rubrica_ and valore_interest(k) >= v and not percorso(k).chiuso]
        if "ex" in rubrica_ and store.jacob_incontri == 0 and not percorso("ex").chiuso:
            chi.append("ex")
        return chi


label ep3_d30:
    $ episodio = 3
    call nuovo_giorno(30, "Common Ground")
    $ fascia_corrente = FASCE.index("mattina")
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d30_dopo_inchiesta
    else:
        call ep3_d30_articolo

    $ fascia_corrente = FASCE.index("lavoro")
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d30_dopo_convocazione
    call barbara_fine_turno from ep3_d30_dopo_fine_turno_barbara
    if not sara_stagista:
        call ep3_d30_barbara_contratto

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d30_pianerottolo
    if ep3_d30_esito == "howard":
        call ep3_d30_da_howard
    call ep3_d30_cena
    ## «The vow»: dopo la cena, per chi non è entrata da Howard (Jody, 09/12).
    if ep3_d30_esito != "howard" and fatto("ep2_d22_josh_dnd"):
        call ep3_d30_voto

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d30_telefono
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · la pagina delle librerie (senza inchiesta) -----------------------------------------
## Nessuna scelta, nessun effetto: prepara la consegna del 31 secondo il taglio del 29.

label ep3_d30_articolo:
    $ vai("redazione", "The newsroom — Tuesday morning")
    $ ambiente("redazione")
    $ musica("redazione")
    if ep3_articolo_taglio == "personale":
        $ vai("negozio", "A second-hand bookshop — Mid-morning")
        $ ambiente(None)
        $ cg("A narrow second-hand bookshop in daylight. Sara in her office clothes between two tall shelves, an old hardback open in her hands at the flyleaf, a handwritten dedication out of focus", "images/cg/ep3/d30_a1_dedica.webp")
        n "Barbara wanted a real dedication. The fourth shop on the street has a box of hardbacks by the door, a pound each."
        n "Inside the cover of a book about lighthouses, in blue ink:"
        n "{i}For M., who always reads the ending first. Don't, this time. — A.{/i}"
        sp "Did M. listen? Somebody sold it with the ending still a surprise. Or still not."
        n "Sara pays the pound and keeps the book in her bag for the rest of the day."
    else:
        $ cg("The newsroom in daylight. Sara in her office clothes at her desk with the phone to her ear, two names of bookshops written at the top of her notebook", "images/cg/ep3/d30_a1_telefonate.webp")
        n "Sara calls two second-hand booksellers before lunch."
        n "The first puts in the window whatever people have just brought back. The second puts in the window what she'd like to read herself."
        sp "Neither of them asks the customers. Maybe that's the piece."
        n "She underlines the question twice and moves on to the next page of notes."
    $ via_cg()
    return


## --- Fine turno · ufficio di Barbara (solo chi non è stagista) -----------------------------------
## Occasione ordinaria (calendario, 03/12): tre piccole mansioni, poi il contratto. Firma semplice,
## senza canzone né video. Firmare dà gli stessi effetti del 17; rifiutare nessuno (Jody, 08/12).
## Non presume il servizio fotografico extra o il colloquio del 17.

label ep3_d30_barbara_contratto:
    $ vai("redazione", "Barbara's office — End of the shift")
    $ ambiente(None)
    $ musica("barbara")
    $ cg("Late afternoon in Barbara's office. Barbara at her desk among open folders and boxes of papers, gesturing Sara in from the doorway", "images/cg/ep3/d30_b1_resta.webp")
    ba "Sara. Ten minutes. I need someone who reads properly and doesn't ask me where things go."
    s "Then you'll have to tell me where things go."
    ba "That's the point."
    $ via_cg()
    $ cg("Sara kneeling by a low cabinet in Barbara's office, filing old handwritten letters into folders, one letter held up to the light", "images/cg/ep3/d30_b2_lettere.webp")
    n "Old letters from contributors, some typed, most by hand. Sara files them by year."
    n "Near the top of the last pile there's a short note on pale paper. Sara knows the handwriting before she sees the name. Jessica."
    n "She doesn't read it. She puts it in the folder with the rest."
    $ via_cg()
    $ cg("Barbara sitting very straight in her chair while Sara, standing behind her, reties the silk scarf at her neck", "images/cg/ep3/d30_b3_foulard.webp")
    ba "My scarf. It's come loose and I can't see it."
    n "Sara stands behind the chair and reties it. Barbara keeps still and watches her in the dark glass of the window."
    if fatto("ep2_d17_glamour"):
        ba "You let me choose your lipstick once. Now you're doing my collar. That's fair."
    ba "And a glass of water. Then stand there while I drink it. I like to see who's helping me."
    n "Sara pours the water and waits by the desk. Barbara drinks slowly, and her eyes don't leave Sara."
    $ via_cg()
    $ cg("Barbara at her desk sliding a single typed sheet towards Sara, a pen laid across it; Sara standing at the desk", "images/cg/ep3/d30_b4_contratto.webp")
    ba "You did all of that without asking why."
    ba "I have a special internship. It has nothing to do with your job downstairs. You keep your desk, your pages, your byline."
    ba "Some days I'll call you up here before lunch and give you something to do. You'll wear what I give you to wear. And you'll do exactly what I ask, every little thing."
    s "And if I don't want to do something?"
    ba "Then you say so. I'd rather have a girl who says no than one who says yes and doesn't mean it."
    menu:
        sp "One sheet of paper, and a pen she's already put in front of me."
        "Sign it." (acceleratore=True):
            n "Sara picks up the pen. Her name goes on the line in one stroke."
            $ corruption(10, "Sara signed Barbara's special internship contract.")
            $ interest("capa", 10, "Sara signed Barbara's special internship contract.")
            $ sara_stagista = True
            $ tappa("capa", 2)
            $ segna("ep3_d30_contratto_firmato")
            $ via_cg()
            $ cg("Close view of Barbara's hand drawing the signed sheet back across the desk, Sara's hand still resting near the pen", "images/cg/ep3/d30_b5_firmato.webp")
            n "Barbara draws the sheet back across the desk and looks at the signature for a long moment."
            ba "Good girl. Not tomorrow. When I call you."
            n "Sara goes downstairs with her face warm and her stride a little longer than usual."
        "«Not this time.»":
            s "Not this time, Barbara."
            $ segna("ep3_d30_contratto_rifiutato")
            n "Barbara folds the sheet once and puts it in her top drawer."
            ba "The drawer doesn't lock."
            n "She says it as if it were information about furniture."
    $ via_cg()
    $ musica(None)
    return


## --- Dopo il lavoro · pianerottolo -----------------------------------------------------------------
## Calendario 03/12 e Q&A 08/12. Tre bivi a catena; col complesso già attivo sono grigie le scelte
## contro Howard e anche la neutralità. Percorso chiuso: la lite si gioca, ma il terzo bivio offre
## solo il rientro. Effetti: difendere Howard +1 per bivio, dare ragione a Josh +1, entrare Josh −2.

label ep3_d30_pianerottolo:
    $ ep3_d30_esito = "neutrale"
    $ _howard_chiuso = percorso("howard").chiuso
    $ vai("pianerottolo", "The landing — Tuesday, 6 p.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The landing in the evening: four taped cardboard boxes stacked against the wall by Howard's green door, one open on top with old magazines and a bedside lamp sticking out; Josh in his work clothes stopping in front of them, Sara a step behind him with her bag", "images/cg/ep3/d30_c1_scatoloni.webp")
    n "[nome_compagno] picked her up from work. They come up the stairs together, talking about nothing."
    n "There are four boxes by Howard's door now. The one on top is open: old magazines and a bedside lamp with its flex wound round the neck."
    c "They've been here since Sunday. The people on the third floor had to leave the pushchair on the stairs."
    n "He knocks on the green door. It opens so quickly that Howard must have been standing behind it."
    $ via_cg()
    $ cg("Howard in his cardigan in his open doorway, hands spread in a helpless gesture, looking past Josh straight at Sara", "images/cg/ep3/d30_c2_howard_porta.webp")
    ho "Is it the boxes? I'm sorting my things. At my age you start thinking about what you leave behind."
    c "Could you sort them inside, Howard? This is everyone's landing."
    n "Howard doesn't answer him. He looks at Sara."
    ho "Sara, dear. You don't think I'd be in the way on purpose, do you?"
    menu:
        sp "They're both waiting for me."
        "«[nome_compagno]'s right, Howard.»" (rifiuto_howard=True):
            s "[nome_compagno]'s right, Howard. The stairs are narrow enough as it is."
            $ interest("josh", 1, "Sara backed him up on the landing.")
            $ ep3_d30_esito = "josh"
            ho "Of course. Of course. I'll take them in."
            n "Howard bends for the first box with a small groan that's meant to be heard."
            $ via_cg()
            return
        "Stay out of it." (rifiuto_howard=True):
            s "I'm staying out of this one. You two can sort it."
            n "[nome_compagno] and Howard agree on tomorrow morning. Howard sighs, and drags one box inside to show willing."
            $ via_cg()
            return
        "«They're only boxes.»":
            s "They're only boxes, [nome_compagno]. Nobody's tripped over them."
            $ interest("howard", 1, "Sara took his side on the landing.")
            ho "At least you understand me, dear."
            n "[nome_compagno] turns to look at her. He looks more surprised than annoyed."

    $ via_cg()
    $ cg("Josh on the landing turning towards Sara with one hand still on the open box, Howard in his doorway behind him with his head lowered", "images/cg/ep3/d30_c3_josh_insiste.webp")
    c "Sara. They've been here since Sunday."
    ho "I don't want to cause any trouble between you two. Really I don't."
    menu:
        sp "He's looking at his slippers again."
        "«He's got a point, Howard.»" (rifiuto_howard=True):
            s "He's got a point, Howard. Since Sunday is a long time."
            $ interest("josh", 1, "Sara came round to his side.")
            ho "Yes. Yes, it is."
            n "Howard takes the lamp out of the open box and holds it against his chest, as if that were a start."
            $ via_cg()
            return
        "«He lives on his own. We can be patient.»":
            s "He lives on his own, [nome_compagno]. Nobody's helping him carry anything. We can be a bit patient."
            $ interest("howard", 1, "Sara defended him a second time.")
            n "[nome_compagno] opens his mouth and closes it again."

    $ via_cg()
    $ cg("Howard in his doorway looking mortified, one hand on the top box, Josh on the landing with his keys in his hand, Sara between them", "images/cg/ep3/d30_c4_mortificato.webp")
    ho "No. He's right. I'll take them in now. I don't want to make any more trouble."
    n "He bends to lift the top box and stops halfway, one hand on the small of his back."
    if _howard_chiuso:
        menu:
            sp "It's time to go in."
            "Go home with [nome_compagno].":
                n "Sara takes [nome_compagno]'s arm. Howard's door closes behind them very gently."
        $ via_cg()
        return
    menu:
        sp "He can barely straighten up."
        "Go home with [nome_compagno]." (rifiuto_howard=True):
            n "Sara takes [nome_compagno]'s arm. Howard's door closes behind them very gently."
            $ via_cg()
            return
        "«[nome_compagno], go on. I'll catch you up.»":
            s "[nome_compagno], go on in. I'll catch you up."
            $ ep3_d30_esito = "howard"
            $ interest("howard", 1, "Sara stayed to help him.")
            $ interest("josh", -2, "Sara went into Howard's flat instead of coming home.")
            $ segna("ep3_d30_entra_howard")

    $ via_cg()
    $ cg("The landing from behind Josh, who stands motionless with his keys; in the green doorway Howard holds Sara by the waist as he leads her inside, a small satisfied smile on his face", "images/cg/ep3/d30_c5_soglia.webp")
    n "[nome_compagno] doesn't move. Howard puts a hand at Sara's waist and guides her over his threshold, as if she might lose her way in a single step."
    $ via_cg()
    $ cg("Close detail: Howard's hand resting on the curve of Sara's hip over her work clothes as they cross the threshold", "images/cg/ep3/d30_c6_mano_fianco.webp")
    n "His hand stays on her hip. Sara thinks she's the one doing the comforting."
    if not complesso_crocerossina:
        $ complesso_crocerossina = True
        $ segna("ep3_d30_crocerossina_attivata")
        n "{b}Trait activated: Savior Complex — Howard.{/b}"
        n "{b}From now on, choices that go against Howard are disabled: they will stay visible, in grey, for the rest of the playthrough.{/b}"
    call inizio_retroscena
    rs "Behind her back, Howard looks at [nome_compagno] on the landing. Just for a second. Then he closes the door."
    call fine_retroscena
    $ via_cg()
    return


## --- Da Howard ---------------------------------------------------------------------------------------
## Q&A 08/12: complesso appena attivato → prima faccenda in divisa (modulo delle faccende).
## Complesso già attivo → prossimo gradino della scala (howard_visite + 1), senza ripetere o saltare.

label ep3_d30_da_howard:
    if fatto("ep3_d30_crocerossina_attivata"):
        ## N-240: Sara è già entrata, con la mano di Howard sul fianco.
        call howard_faccende_dopo_lavoro(True, True, False, alla_porta="dentro") from ep3_d30_dopo_faccenda
    else:
        $ _passo = howard_visite
        $ howard_visite += 1
        if _passo <= 1:
            call ep2_d18_howard_tazze
        elif _passo == 2:
            call ep2_d18_howard_lampadina
        elif _passo == 3:
            call ep2_d26_howard_ragu
        elif _passo == 4:
            call ep2_d26_howard_tende
        else:
            call ep3_howard_album
    $ via_cg()
    $ ambiente(None)
    return


## --- Step 6 della scala · l'album (approvato 03/12) --------------------------------------------------
## Riusabile, senza data. Affetto senza incoraggiarlo Howard +1; stringergli la mano Howard +2,
## Corruption +1 (Jody, 08/12). Può svolgersi con Josh a casa propria.

label ep3_howard_album:
    ## N-236: l'album si apre anche all'una (giorno 34): niente ora.
    $ vai("casa_howard", "Howard's flat")
    $ ambiente("tv_howard")
    $ musica("howard")
    $ cg("Howard's living room in lamplight: Howard and Sara side by side on his sofa, a heavy old photo album open across both their laps, the new curtains behind them", "images/cg/ep3/d32_howard_album.webp" if giorno >= 32 else "images/cg/ep3/howard_album_01_divano.webp")
    if giorno == 30:
        n "He doesn't bring the boxes in. He takes an album out of the top one and sits down on the sofa, patting the cushion next to him."
    else:
        n "Howard takes an album down from the shelf and sits on the sofa, patting the cushion next to him."
    ho "This is what I was sorting. Look. That's me."
    n "A thin young man on a motorbike, squinting into the sun. A wedding where he isn't the groom. The factory gates, a cake with a candle shaped like a seven."
    ho "Everyone in here is somewhere else now. Or nowhere."
    n "He turns the pages slowly. After a while he stops telling her who people are."
    $ via_cg()
    $ cg("Close view on the sofa: Howard's hand resting over Sara's on the open album page, faded photographs under their fingers", "images/cg/ep3/howard_album_02_mano.webp")
    ho "Since you've been coming round, this place feels less empty. I wanted you to know that."
    n "His hand is on hers, on top of a photograph of people she'll never meet."
    menu:
        sp "He's never said anything that simply before."
        "Answer him kindly.":
            $ interest("howard", 1, "Sara listened to his stories.")
            s "I like hearing about them, Howard. You should show me the rest another time."
            n "She slips her hand out to turn the page for him. He lets her."
        "Squeeze his hand.":
            $ interest("howard", 2, "Sara held his hand over the album.")
            $ corruption(1, "Sara squeezed Howard's hand.")
            $ segna("ep3_d30_album_mano")
            s "You know you can count on me, right?"
            n "She turns her hand over under his and holds it. Howard looks at their hands as if somebody had given him a present."
            ho "I know. That's the trouble. I've got used to it."
    $ nota_sara("howard", "The album: Howard young on a motorbike, the factory gates. «This place feels less empty.»")
    if giorno == 30:
        n "Twenty minutes later Sara lets herself out. The boxes are still on the landing."
    $ via_cg()
    return


## --- Sera · cena con Josh -----------------------------------------------------------------------------
## Tranquilla se Sara lo ha difeso, normale se è rimasta in mezzo, tesa se è entrata da Howard.

label ep3_d30_cena:
    $ vai("casa", "Home — Tuesday evening")
    $ musica("casa")
    if ep3_d30_esito == "josh":
        $ cg("Josh and Sara at the kitchen table at dinner, Josh laughing with his fork raised, two plates of pasta between them", "images/cg/ep3/d30_f1_cena_serena.webp")
        c "A bedside lamp. He's keeping a bedside lamp on the landing. For what, in case the stairs get sleepy?"
        n "Sara laughs into her pasta."
        c "Thanks, by the way. For backing me up. I hate being the neighbour who complains."
        s "You weren't. You were the neighbour with the pushchair on the stairs."
        $ interest("josh", 1, "A quiet dinner after the landing.")
    elif ep3_d30_esito == "howard":
        $ cg("The kitchen table with one plate half eaten and one still covered, Josh rinsing his fork at the sink with his back to Sara as she comes in", "images/cg/ep3/d30_f1_cena_tesa.webp")
        n "[nome_compagno] has already eaten half his dinner. Hers is under a plate to keep warm."
        c "Was it nice in there?"
        s "He couldn't lift them on his own. I just helped him for a bit."
        n "[nome_compagno] nods and goes on drying a fork that's already dry. They don't say much else."
        if complesso_crocerossina:
            sp "Why did I stay? It was nothing. Just helping him."
            n "Sitting at her own table, the visit next door already feels like a strange dream. She doesn't think about it for long."
    else:
        $ cg("Josh and Sara at dinner at the kitchen table, Josh with his folded character sheet by his plate, talking with his hands", "images/cg/ep3/d30_f1_cena_normale.webp")
        c "Tomorrow's the second session. Mark says there's a dragon. Mark always says there's a dragon."
        s "Is there ever a dragon?"
        c "Once. It was a lizard with ambitions."
        n "They talk about the game until the plates are empty. The landing doesn't come up again."
    $ via_cg()
    return


## --- Sera · «The vow» (approvata da Jody il 09/12) --------------------------------------------------
## Solo se Sara non è entrata da Howard, dopo la cena. Il voto della forgia è quello della scheda che
## Daniel ha letto in riunione il 22. Insieme Josh +1, letto da lui Josh +2, rimandato nessun effetto.

label ep3_d30_voto:
    $ vai("casa", "Home — Tuesday, later")
    $ musica("casa")
    $ cg("Evening on the sofa at home: Josh in his grey T-shirt holding a creased character sheet in both hands, Sara beside him with her feet tucked under her", "images/cg/ep3/d30_v1_foglio.webp")
    if ep3_d30_esito == "josh":
        n "After the plates, [nome_compagno] drops onto the sofa next to her and fishes a sheet of paper out of his back pocket. The creases from Monday last week are still in it."
        c "Since you're on my side tonight. Can you look at something? Don't laugh."
    else:
        n "After the plates, [nome_compagno] sits at the other end of the sofa for a while before he takes a sheet of paper out of his back pocket. The creases from Monday last week are still in it."
        c "Can you look at something? You don't have to. Just don't laugh."
    s "Is it the dwarf?"
    c "It's the vow. I can't read it any more without hearing Daniel do it."
    s "And tomorrow you have to say it out loud."
    c "At the table. In front of Mark and the others. You're the one who's good with words."
    menu:
        sp "He's holding it by the corners, as if it might go off."
        "«Give me a pencil.»":
            s "Give me a pencil."
            $ via_cg()
            $ cg("Close view on the sofa: the two heads bent over the creased sheet, Sara writing on it with a short pencil, Josh pointing at a line", "images/cg/ep3/d30_v2_matita.webp")
            n "She reads it through once, then starts crossing things out. He watches every line go."
            s "«By the forge that made me, I shall perhaps endeavour...»"
            c "A dwarf would never say perhaps."
            s "You wrote perhaps."
            c "I was tired. Take it out."
            n "It takes most of an hour. At the end there are three lines left, and half the words are his and half are hers."
            n "«By the forge that made me: I keep the fire. Whoever comes in cold will find it lit.»"
            c "That's him. That's better than him."
            $ interest("josh", 1, "Sara rewrote the vow with him.")
            $ segna("ep3_d30_voto_insieme")
        "«Read it to me first. In your voice.»":
            s "Read it to me first. In your voice."
            c "My voice is for quarterly reports. It's not a dwarf voice."
            s "Then read it in that one."
            $ via_cg()
            $ cg("Josh standing in the middle of the living room reading from the creased sheet with one hand on his chest, Sara on the sofa looking up at him with a soft smile", "images/cg/ep3/d30_v3_legge.webp")
            n "He stands up, because apparently it's that kind of vow. The first line comes out in a mumble."
            c "«I am Hollin Ashbeard. I was never the strongest at the forge. I swept it.»"
            n "Somewhere after that he stops looking at her to see if she's laughing."
            c "«And I swear, by the fire I did not make, that whoever comes in cold will find it lit.»"
            n "He stays like that for a second, hand on his chest, in his socks."
            s "Don't change a word."
            c "He read exactly that."
            s "He read it. He didn't say it."
            n "[nome_compagno] looks at the sheet for a long time. Then he folds it carefully along the old creases and puts it back in his pocket."
            $ interest("josh", 2, "Sara let him say the vow in his own voice.")
            $ segna("ep3_d30_voto_letto")
        "«Tomorrow. I'm falling asleep.»":
            s "Tomorrow? I'm falling asleep."
            c "Yeah. No, it's fine. It's probably fine as it is."
            n "He folds the sheet back up and puts an arm along the cushions so she can lean on him. They watch something neither of them chose."
    $ via_cg()
    return


## --- Notte · telefono -----------------------------------------------------------------------------------
## Un appuntamento alla volta: gli inviti per il 31 solo se non ce n'è già uno (calendario 03/12).
## Poi la sessione a minuti; ex_t5 è disponibile per l'ultima sera.

label ep3_d30_telefono:
    $ vai("camera", "Home — Tuesday night")
    $ musica("notte")
    $ cg("Sara sitting on the edge of the bed in the lamplight, phone in both hands, Josh's side of the bed still empty", "images/cg/ep3/d30_g1_telefono.webp")
    $ _invitabili = ep3_d30_invitabili()
    if _invitabili:
        menu:
            sp "[nome_compagno]'s out tomorrow night. If I want to ask someone, it's now."
            "Text Joanie." if "amica" in _invitabili:
                call ep3_d30_invito("amica", "Are you free tomorrow evening?", "For you? Always. Come round.")
            "Text Darius." if "amico" in _invitabili:
                call ep3_d30_invito("amico", "Coffee tomorrow evening?", "Yes. I'll find somewhere with decent biscuits.")
            "Text Daniel." if "daniel" in _invitabili:
                call ep3_d30_invito("daniel", "Are you free tomorrow evening?", "For you, yes. I'll send a car to your corner at eight.")
            "Text Howard." if "howard" in _invitabili:
                call ep3_d30_invito("howard", "Would it be all right if I came round tomorrow evening?", "Of course. Come to mine.")
            "Text Simon." if "simon" in _invitabili:
                call ep3_d30_invito("simon", "Do you do anything on Wednesday evenings?", "I do now. Tomorrow?")
            "Text Jacob." if "ex" in _invitabili:
                call ep3_d30_invito("ex", "You said one drink. Is tomorrow evening any good?", "Tomorrow is perfect. I'll be the one by the jukebox.")
            "Put the phone down.":
                n "She turns the phone over in her hands and leaves the question for another week."
    $ via_cg()
    call telefono_minuti_sessione(21 * 60 + 30, 22 * 60 + 30, "Go to sleep")
    return

label ep3_d30_invito(contatto, invito, risposta):
    $ ep2_d31_appuntamento = contatto
    $ interest(contatto, 1, "Sara invited them for Wednesday the 31st.")
    $ segna("ep3_d30_invito", contatto)
    ## T-069: l'invito ha l'ora della scena, la risposta due minuti dopo.
    $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D30_ORA_INVITO)
    $ chat_aperta = contatto
    show screen telefono_chat(contatto)
    $ msg("sara", invito, premia_avvio=False)
    $ telefono_minuti_ora = giorno * 1440 + D30_ORA_INVITO + 2
    $ msg(contatto, risposta, premia_avvio=False)
    hide screen telefono_chat
    $ chat_aperta = None
    return
