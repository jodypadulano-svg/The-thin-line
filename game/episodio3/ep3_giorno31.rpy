## Mercoledì 31 · «Called Shot». Scheda: docs/narrative/giorno31-scheda-2026-12-09.md (Q&A 09/12).
## Mattina: inchiesta (enoteca, biglietto anonimo) o consegna dell'articolo a Barbara.
## Pranzo con Darius (con le pagine del 24, la sua lettura di The Quiet Room). Palestra facoltativa:
## la borraccia, poi il modulo (coppia, lat machine, goblet squat o generico). Sera: Josh va alla
## seconda serata D&D; con ep2_d31_appuntamento l'uscita, altrimenti il romanzo. Notte: rientro di Josh,
## messaggio della persona dell'appuntamento, telefono 23:30–00:00.
## Chi non è uscito il 24 con la persona invitata gioca il primo appuntamento (le uscite del 24, Jody 09/12).
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini.

default ep3_d31_coperta = False

init python:
    def ep3_d31_primo_appuntamento(k):
        """Il 31 è il primo appuntamento con k se il primo non è mai avvenuto (Jody, 09/12)."""
        if k == "ex":
            return store.jacob_incontri == 0
        return store.ep2_d24_appuntamento != k


label ep3_d31:
    $ episodio = 3
    call nuovo_giorno(31, "Called Shot")
    $ fascia_corrente = FASCE.index("mattina")
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d31_dopo_inchiesta
    else:
        call ep3_d31_articolo

    $ fascia_corrente = FASCE.index("lavoro")
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d31_dopo_convocazione

    $ fascia_corrente = FASCE.index("pranzo")
    call ep3_d31_darius

    $ fascia_corrente = FASCE.index("lavoro")
    call barbara_fine_turno from ep3_d31_dopo_fine_turno_barbara
    $ fascia_corrente = FASCE.index("sera")
    menu:
        sp "Gym bag under the desk. Dice night at home."
        "Go to the gym.":
            call ep3_d31_palestra
        "Go home.":
            pass

    call ep3_d31_josh_esce
    if ep2_d31_appuntamento is None:
        call ep3_d31_romanzo
    else:
        call ep3_d31_uscita

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d31_notte
    call ep3_d31_telefono
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · la consegna dell'articolo (senza inchiesta) -------------------------------------------
## Q&A 09/12: commento di Barbara secondo il taglio del 29; solo flag, nessun punteggio.

label ep3_d31_articolo:
    $ vai("redazione", "Barbara's office — Wednesday morning")
    $ ambiente("redazione")
    $ musica("barbara")
    $ cg("Morning in Barbara's office: Barbara at her desk reading a printed full-page layout with a red pen in her hand, Sara standing in front of the desk waiting", "images/cg/ep3/d31_a1_consegna.webp")
    n "The page is printed out full size, the way Barbara likes it. Sara puts it on the desk at nine exactly and stands there while she reads."
    n "Barbara reads without moving anything but her eyes and the red pen."
    if fatto("sara_fuma"):
        ba "You've been smoking on the back stairs. It's in your hair."
        n "She says it without looking up, and she doesn't sound like she minds. She sounds like she's noticed something she likes."
    if ep3_articolo_taglio == "personale":
        $ via_cg()
        $ cg("Close detail of Barbara's red pen drawing a line through a short italic paragraph at the end of the printed page, Sara's hand flat on the desk beside it", "images/cg/ep3/d31_a2_dedica.webp")
        ba "It's good. It's warm. People will cut it out and put it on the fridge."
        ba "And this. The dedication in the book about lighthouses."
        n "The red pen hovers over it."
        ba "Too much you."
        menu:
            sp "It's the best thing on the page. It's the reason the page exists."
            "Defend it.":
                $ segna("ep3_d31_dedica_difesa")
                s "It's not me. It's M. and A. Nobody knows who they are. That's why people will read it."
                s "Everything above it is about the shops. That's the only line about why people sell books at all."
                n "Barbara looks at her over the top of the page for a long moment."
                ba "...M. and A. stay. If anyone writes in to complain, you answer them. Personally."
                n "The red pen goes back in the pot. Barbara is smiling, very slightly, at the page."
            "Accept the cut.":
                $ segna("ep3_d31_dedica_tagliata")
                s "Fine. Cut it."
                ba "Good. Keep it for yourself. The best lines usually are."
                n "Sara watches the line go. She knows exactly where the book is: in her bag, under her lunch."
    else:
        $ via_cg()
        $ cg("Barbara leaning back in her chair holding the printed page at arm's length, Sara standing at the desk with her notebook pressed to her chest", "images/cg/ep3/d31_a2_attacco.webp")
        ba "It's clean. It's accurate. Nobody will complain."
        ba "Nobody will remember it, either."
        n "She says it like a weather report. Sara's face goes warm anyway."
        menu:
            sp "She's right. I can feel she's right."
            "«Give me an hour. I'll redo the opening.»":
                $ segna("ep3_d31_attacco_riscritto")
                s "Give me an hour. I'll redo the opening."
                ba "Forty minutes. And start with a person, not a shop."
                n "It takes her thirty-five. She starts with the bookseller who puts in the window only what she'd like to read herself."
                n "Barbara reads the new paragraph twice and doesn't say anything. She just initials the corner."
            "Leave it as it is.":
                $ segna("ep3_d31_attacco_lasciato")
                s "It's what you asked for. A page on bookshops."
                ba "It is. It'll run as it is."
                n "Barbara initials the corner and hands it back. It's done. It just isn't hers."
    $ via_cg()
    return


## --- Pausa pranzo · Darius ---------------------------------------------------------------------------
## Con ep2_d24_darius_pagine le ha lette: «not between two men, between two women, and one is her».
## Ha ragione Darius +1; si sbaglia nessun effetto. Senza pagine: il gioco del 24, nessuna scelta.

label ep3_d31_darius:
    $ vai("strada", "The café opposite the newsroom — Lunch")
    $ ambiente("caffe")
    $ musica("darius_caffe")
    if fatto("ep2_d24_darius_pagine"):
        $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Darius at the window table sliding a stack of printed pages full of pencil notes across to Sara, Sara sitting down with a sandwich", "images/cg/ep3/d31_b1_pagine.webp")
        n "Darius is at the window table again. Her fifty pages are in front of him, squared off, and the margins are grey."
        dr "I warned you about the pencil."
        s "You did. Oh, God. There's a lot of pencil."
        dr "Most of it is «yes». Some of it is «YES». One of it is «no, she wouldn't»."
        n "She turns the pages. He's underlined the sentences she was proudest of, and two she'd forgotten writing."
        $ via_cg()
        $ barbara_cg_turno("Darius leaning across the café table with his elbows on the pages, serious for once, tapping one paragraph with his pencil; Sara listening with her sandwich forgotten", "images/cg/ep3/d31_b2_lettura.webp")
        dr "Can I tell you what I think she's doing? Your woman behind the door."
        s "Go on."
        ## N-233: nel romanzo c'è il fidanzato (giorno 15, N-231).
        dr "Everyone's going to read it as the fiancé against the other man. Loyalty against wanting. That's the obvious bit."
        dr "I don't think it's that. She's not choosing between two men."
        dr "She's choosing between two women. And one of them is her."
        n "Sara puts the pages down. Somebody at the counter drops a spoon, and it sounds very far away."
        s "And the other one?"
        dr "The other one's the one she's been pretending to be. She's quite good at it. That's what makes it sad."
        menu:
            sp "Nobody has said that about the book. Not Magnus. Not me."
            "«You're right. That's exactly it.»":
                $ segna("ep3_d31_darius_ha_ragione")
                $ interest("amico", 1, "Darius saw what her book was really about.")
                s "You're right. That's exactly it. I didn't know it until you said it."
                dr "Don't tell [nome_compagno] I said something clever. I've got a reputation."
                n "She takes the pages back and puts them in her bag very carefully, as if they'd got heavier."
            "«You're wrong. She loves him.»":
                $ segna("ep3_d31_darius_sbaglia")
                s "You're wrong. She loves him. That's the whole point. That's why it hurts."
                dr "Maybe. You wrote it. I just read it with a pencil."
                n "He shrugs and steals one of her crisps. But he's left the pencil on top of the pages, like a question he hasn't finished asking."
    else:
        $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Darius and Sara at the window table, both pretending to read the menu while discreetly watching an older couple at the next table", "images/cg/ep3/d31_b1_gioco.webp")
        n "Darius is at the window table again, with a paperback face down and no pencil today."
        dr "Couple by the door. Don't look. He's ordered for both of them."
        s "And she's letting him, because she's going to order dessert on her own and he'll have to watch."
        dr "That's mean. That's very good."
        n "They do two more tables. A man on a first date counting his change under the table. Two sisters who haven't spoken for an hour and seem perfectly happy."
        $ via_cg()
        $ barbara_cg_turno("Darius leaning back in his café chair with his hands behind his head, asking Sara something casual; Sara smiling at her sandwich", "images/cg/ep3/d31_b2_libro.webp")
        dr "And the book? The door?"
        s "Still shut. I'm still behind it."
        dr "Good. Doors are better shut for a while. More fun when they open."
        n "He doesn't push. He never does. It's one of the reasons she keeps telling him things."
    $ via_cg()
    return


## --- Dopo il lavoro · palestra -------------------------------------------------------------------------
## Evento quotidiano: la borraccia (approvato 04/12). Poi il modulo (palestra-modulo-ricorrente.md):
## primo allenamento in coppia, livello 1 (lat machine), livello 2 (goblet squat, 09/12) o generico.

label ep3_d31_palestra:
    $ vai("palestra", "The gym — Wednesday evening")
    $ ambiente("palestra")
    $ musica("palestra")
    call palestra_borraccia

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
    else:
        call palestra_allenamento_generico

    $ ambiente(None)
    return

## Evento quotidiano riutilizzabile, senza effetti.
label palestra_borraccia:
    $ cg("Evening at the gym: a lone water bottle left on the floor beside a rowing machine, Sara in training clothes bending to pick it up", "images/cg/ep3/d31_g1_borraccia.webp")
    n "Someone has left a water bottle by the rowing machine. Metal, dented, covered in stickers from places with mountains."
    sp "Somebody's going to be very sad about this at about nine o'clock tonight."
    $ via_cg()
    $ cg("The gym reception desk: Sara handing the dented sticker-covered water bottle to the young receptionist, who adds it to a crowded lost-property box", "images/cg/ep3/d31_g2_reception.webp")
    n "She takes it to reception. The girl behind the desk drops it into a box that already holds three other bottles, a glove and a single trainer."
    "Receptionist" "Thanks. Nobody ever comes back for them. The trainer's been here since spring."
    s "Someone went home with one shoe?"
    "Receptionist" "We think about it a lot."
    $ via_cg()
    return


## --- Sera · Josh esce per la seconda serata D&D -------------------------------------------------------
## Riusa le CG del 24. Il voto della forgia del 30, se l'hanno riscritto o se l'ha letto con la sua voce.

label ep3_d31_josh_esce:
    $ vai("pianerottolo", "Home — 7:10 p.m.")
    $ musica("casa")
    $ cg("Josh at the open wooden front door on the landing, backpack of dice over one shoulder and two packets of biscuits under his arm; Sara leaning on the door frame", "images/cg/ep2/d24_e1_josh_esce.webp")
    $ suono("dadi")
    c "Dice. Sheet. Biscuits. Biscuits."
    s "Still two packets?"
    c "The dwarf has a reputation."
    if fatto("ep3_d30_voto_insieme"):
        c "And the vow. Our vow. Three lines. I've got it in my pocket and I'm not going to look at it."
        s "You're going to look at it on the stairs."
        c "I'm going to look at it on the stairs."
    elif fatto("ep3_d30_voto_letto"):
        c "And the vow. I'm saying it exactly like last night. Hand on the chest and everything."
        s "In your socks?"
        c "If it comes to that."
    else:
        c "Mark says there's a dragon tonight. There's never a dragon."
    n "He kisses her on the corner of the mouth because his hands are full, and takes the stairs two at a time."
    $ via_cg()
    $ cg("Sara alone in the hallway with the front door just closed, the flat quiet behind her", "images/cg/ep2/d24_e2_sola.webp")
    n "The door clicks. Second Wednesday. The flat already knows the sound."
    $ via_cg()
    return


## --- Romanzo · Sara resta a casa (come il 24: Confidence +1) ------------------------------------------

label ep3_d31_romanzo:
    $ vai("casa", "Home — Wednesday evening")
    $ musica("notte")
    $ cg("Sara at the kitchen table in the lamplight with the laptop open and a pencil behind her ear, a printed page covered in her own crossings-out beside her", "images/cg/ep3/d31_f1_romanzo.webp")
    if fatto("ep3_d31_darius_ha_ragione"):
        n "Two women. One of them is her. Sara writes it at the top of a blank page and leaves it there, like a sign on a door."
        sp "Then the other one has to say something. Something she'd never say in front of him."
        n "She writes the woman's pretend self a whole page of perfect manners. Then she lets the real one interrupt."
    elif fatto("ep3_d31_darius_sbaglia"):
        n "She opens the chapter Darius had pencilled the most and reads it again, ready to prove him wrong."
        sp "She loves him. Look. It's right there."
        n "It's right there. So is the door. She writes until both are a little clearer."
    else:
        n "The flat is quiet in the way it's only quiet on Wednesdays. She opens the file before she can think of something else to do."
        sp "No dinner, no television, nobody waiting for me to finish a sentence."
        n "The woman behind the door gets a scene with nobody else in it. Just her, and a window, and the decision she keeps not making."
    $ via_cg()
    $ cg("Close-up of Sara's face lit by the laptop screen, a small private smile, fingers on the keys", "images/cg/ep2/d24_f2_libera.webp")
    n "By eleven she has three new pages. One of them she'd show to Magnus. One of them she wouldn't show to anyone."
    $ segna("ep3_d31_romanzo")
    $ confidence(1, "Sara spent Wednesday night writing.")
    $ via_cg()
    return


## --- Sera · l'appuntamento ------------------------------------------------------------------------------
## Routine del 24 (Jody, 09/12): abito, specchio, copertura di Joanie, Corruption +1 e segreto, Howard
## vede (50%, non se esce con lui), Mark (25%, senza copertura). Poi il primo appuntamento se non è mai
## avvenuto (le label del 24), altrimenti il secondo (secondi_appuntamenti.rpy, jacob_incontro_2).

label ep3_d31_uscita:
    $ _contatto = ep2_d31_appuntamento
    $ _primo = ep3_d31_primo_appuntamento(_contatto)
    if _primo:
        $ segna("ep3_d31_primo", _contatto)
    else:
        $ segna("ep3_d31_secondo", _contatto)
    $ ep3_d31_coperta = _contatto == "amica"
    if _contatto == "daniel":
        if _primo:
            call ep2_d24_daniel_abito
        else:
            call ep3_d31_daniel_abito
    $ vai("camera", "Home — 7:30 p.m.")
    $ musica("notte")
    $ cg("Close-up of Sara in the bedroom mirror fastening a small gold earring, her eyes lowered, a private smile", "images/cg/ep3/d31_orecchino.webp")
    if _primo:
        n "Earrings. Not the good ones. Then the good ones."
    else:
        n "The good earrings. She doesn't even pretend to choose this time."
    if _contatto not in ("amica", "howard") and "amica" in contatti() and valore_interest("amica") >= 12:
        menu:
            sp "If anyone asks, I could be at Joanie's. If Joanie knew."
            "Text Joanie: «Cover for me tonight?»":
                $ ep3_d31_coperta = True
                $ segna("ep3_d31_joanie_copre")
                ## T-070: la copertura ha l'ora della scena, la risposta un minuto dopo.
                $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D31_ORA_COPERTA)
                $ chat_aperta = "amica"
                show screen telefono_chat("amica")
                $ msg("sara", "Cover for me tonight?", premia_avvio=False)
                $ telefono_minuti_ora = giorno * 1440 + D31_ORA_COPERTA + 1
                if fatto("ep2_d24_joanie_copre"):
                    $ msg("amica", "AGAIN?? Yes. Obviously. You're here. We're eating crisps. TELL ME EVERYTHING", premia_avvio=False)
                else:
                    $ msg("amica", "OMG. Yes. You're here, we're watching something terrible. Tell me EVERYTHING after", premia_avvio=False)
                hide screen telefono_chat
                $ chat_aperta = None
                n "The exclamation marks keep arriving while she does her shoes."
            "Leave Joanie out of it.":
                pass
    $ via_cg()

    ## Darius (Jody, 09/12): l'uscita in sé non è un segreto, lo decide Sara al rientro.
    if _contatto == "amico":
        $ segna("ep3_d31_darius_uscita")
    else:
        $ corruption(1, "Sara went out on Wednesday and kept it to herself.")
        $ segreto("ep3_d31_uscita", "Wednesday the 31st: out with {} while {} played D&D.".format(nome_percorso(percorso(_contatto)), nome_compagno), sospetto=0)

    if _contatto != "howard":
        if ep2_d24_tiro("howard", 0.5):
            call ep3_d31_howard_vede
        if not ep3_d31_coperta and ep2_d24_tiro("mark", 0.25):
            $ segna("ep3_d31_mark_parla")

    if _contatto == "ex":
        if _primo:
            call jacob_incontro_1
        else:
            call jacob_incontro_2
        if _return:
            call ep2_d24_tardi("ex")
            if _primo:
                call jacob_incontro_1_saluto
            else:
                call jacob_incontro_2_saluto
    elif _primo:
        call expression ("ep2_d24_uscita_" + _contatto)
    else:
        call expression ("appuntamento2_" + _contatto)
    return

## Daniel aveva scritto «You choose the dress» (26): il secondo appuntamento ha l'abito blu notte
## con i tacchi (Q&A 09/12); il primo resta quello verde del jazz club.
label ep3_d31_daniel_abito:
    $ vai("camera", "Home — 7:25 p.m.")
    $ cg("Sara in front of the bedroom mirror in a midnight-blue dress, holding a pair of new high-heeled shoes by their straps", "images/cg/ep3/d31_n0_abito.webp")
    $ segna("ep3_d31_abito_blu")
    n "The midnight-blue one. Bought on a lunch break and never explained to anyone."
    n "And the new shoes. Higher than she'd normally dare. She practises three steps across the bedroom and decides they'll do."
    $ via_cg()
    return

label ep3_d31_howard_vede:
    $ vai("pianerottolo", "The landing — 7:40 p.m.")
    $ cg("Howard alone at his half-open green door in his cardigan, peering down with a polite little smile", "images/cg/ep3/d31_howard_spia.webp")
    n "Howard's door is open a hand's width. Then two."
    if valore_interest("howard") >= 5:
        $ segna("ep3_d31_howard_tace")
        ## N-234: «Another» e «again» solo se Howard l'ha vista uscire anche il 24.
        if fatto("ep2_d24_howard_tace") or fatto("ep2_d24_howard_dice"):
            ho "Another lovely Wednesday."
        else:
            ho "A lovely Wednesday for it."
        n "He says it to her shoes. Then he closes the door very softly, as if they had a little secret between them now and he'd decided to keep it."
    else:
        $ segna("ep3_d31_howard_dice")
        if fatto("ep2_d24_howard_tace") or fatto("ep2_d24_howard_dice"):
            ho "Out again? On a Wednesday?"
        else:
            ho "Out? On a Wednesday?"
        s "Just out."
        n "He nods for a long time after she's gone down the stairs."
    $ via_cg()
    return


## --- Notte · rientro di Josh -----------------------------------------------------------------------------
## Come il 24: tardi Suspicion +2, Mark +2, Howard +3; la scusa se qualcosa non torna.

label ep3_d31_notte:
    $ vai("casa", "Home — 11:40 p.m.")
    $ musica("notte")
    if ep2_d31_appuntamento is None:
        $ cg("Josh coming in quietly with the empty backpack, Sara still on the sofa with the laptop, both smiling", "images/cg/ep2/d24_h1_josh_torna.webp")
        call ep3_d31_racconto_josh
        c "How was the book?"
        s "Three pages. One of them is dangerous."
        c "Dangerous how?"
        s "You'll see. In about a year."
        n "He sits down next to her with his coat still on. She doesn't read him the dangerous one."
        $ via_cg()
        return

    if fatto("ep3_d31_tardi"):
        $ cg("Josh alone on the sofa in the dark, turning towards the front door", "images/cg/ep3/d31_tardi_josh.webp")
        n "The light's on. [nome_compagno] is on the sofa with the television muted, and he turns before she's closed the door."
        if fatto("ep2_d24_tardi"):
            c "Hey. Again I got back and you weren't here."
        else:
            c "Hey. I got back and you weren't here."
        $ suspicion(2, "Sara came home after him.")
    else:
        $ cg("Sara on the sofa in comfortable clothes, hair down, as Josh comes in with the backpack; her shoes hidden under the sofa", "images/cg/ep2/d24_h3_in_tempo.webp")
        if fatto("ep3_d31_abito_blu"):
            n "She's home at ten past eleven. By twenty past, the broken shoe is at the back of the wardrobe and the other one is next to it, keeping it company."
        else:
            n "She's home at ten past eleven. By twenty past, the good earrings are back in the box and her shoes are under the sofa."
        call ep3_d31_racconto_josh

    if fatto("ep3_d31_mark_parla"):
        $ suspicion(2, "Mark mentioned seeing Sara out.")
        if fatto("ep2_d24_mark_parla"):
            c "Mark went out for more beer and said he saw you. In town. Again."
        else:
            c "Mark went out for more beer and said he saw you. In town."
    if fatto("ep3_d31_howard_dice"):
        $ suspicion(3, "Howard mentioned that Sara went out.")
        if fatto("ep2_d24_howard_dice"):
            c "And Howard was on the landing. Said you went out on Wednesday again. All dressed up."
        else:
            c "And Howard was on the landing. Said you went out. All dressed up."

    if ep2_d31_appuntamento == "amico":
        call ep3_d31_darius_alibi
    elif fatto("ep3_d31_tardi") or fatto("ep3_d31_mark_parla") or fatto("ep3_d31_howard_dice"):
        menu:
            sp "Say something. Something boring."
            "«I was at Joanie's.»":
                $ segna("ep3_d31_scusa_joanie")
                if fatto("ep2_d24_scusa_joanie"):
                    s "I was at Joanie's. The tile crisis has spread to the kitchen."
                else:
                    s "I was at Joanie's. She's having a crisis about a bathroom tile."
                if ep3_d31_coperta:
                    n "Somewhere across town, Joanie's phone is ready to confirm it. With exclamation marks."
                if fatto("ep2_d24_scusa_joanie"):
                    c "The tiles. Right."
                else:
                    c "A tile crisis. Right."
            "«Just a walk. I couldn't settle.»":
                $ segna("ep3_d31_scusa_passeggiata")
                s "Just a walk. I couldn't settle."
                if fatto("ep2_d24_scusa_passeggiata"):
                    c "Two Wednesdays you couldn't settle."
                    s "Maybe it's Wednesdays."
                else:
                    c "On your own? At this time?"
                    s "It's not that late. The flat was too quiet."
        n "He nods. He takes a little longer to start talking about the game than last week."
    $ via_cg()
    return

## Dopo Darius: la verità (nessun effetto) o l'alibi di Joanie (Corruption +1 e segreto), come il 24.
label ep3_d31_darius_alibi:
    if not (fatto("ep3_d31_tardi") or fatto("ep3_d31_mark_parla") or fatto("ep3_d31_howard_dice")):
        c "How about you? Good night?"
    menu:
        sp "It was only Darius. I could just say so."
        "«I was out with Darius.»":
            $ segna("ep3_d31_darius_verita")
            if fatto("ep3_d31_secondo") == "amico":
                s "I was out with Darius. Old posters in a gallery, and free wine in plastic cups."
            else:
                s "I was out with Darius. Biscuits, and then the long way home."
            c "Did he behave?"
            s "He never behaves."
            n "[nome_compagno] grins, and yawns. That's all. That's the whole conversation."
        "«I was at Joanie's.»":
            $ segna("ep3_d31_darius_bugia")
            $ segna("ep3_d31_scusa_joanie")
            $ corruption(1, "Sara lied about her evening with Darius.")
            $ segreto("ep3_d31_uscita", "Wednesday the 31st: out with Darius while {} played D&D.".format(nome_compagno), sospetto=0)
            if fatto("ep2_d24_scusa_joanie"):
                s "I was at Joanie's. The tile crisis has spread to the kitchen."
            else:
                s "I was at Joanie's. She's having a crisis about a bathroom tile."
            if ep3_d31_coperta:
                n "Somewhere across town, Joanie's phone is ready to confirm it. With exclamation marks."
            c "The tiles. Right."
            n "He nods. It takes him a second longer than it should."
    return

label ep3_d31_racconto_josh:
    if fatto("ep3_d30_voto_insieme") or fatto("ep3_d30_voto_letto"):
        c "I said the vow."
        s "And?"
        c "Nobody laughed. Mark said «Huh». Then he made the dragon wait a whole round so the dwarf could finish."
        n "He's still standing in the doorway with the backpack on, as if he'd come straight from the table to tell her."
    else:
        c "There was a dragon. A real one this time. The dwarf hid behind a barrel."
        s "Very brave."
        c "Strategic. It was a big barrel."
    return


## --- Notte · telefono --------------------------------------------------------------------------------------
## Un messaggio della persona dell'appuntamento (una riga, nessuna scelta), poi la sessione a minuti.

label ep3_d31_telefono:
    $ vai("camera", "Home — Wednesday night")
    $ musica("notte")
    $ cg("Sara in bed in the dark with the phone glowing in her hands, Josh asleep with his back to her", "images/cg/ep3/d31_h1_telefono.webp")
    $ _k = ep2_d31_appuntamento
    if _k is not None:
        $ _secondo = fatto("ep3_d31_secondo") == _k
        if _k == "daniel":
            $ _riga = "Get the heel fixed. I'd like to see that pair again." if _secondo else "Slowly. As promised. Goodnight, Sara."
        elif _k == "simon":
            $ _riga = "Paprika goes in at the start, not the end. Night." if _secondo else "Burgers were the right call. Night."
        elif _k == "amico":
            if _secondo and fatto("darius_2_gioca"):
                $ _riga = "The woman with the vacuum cleaner is still planning her Thursday escape. Night."
            elif _secondo:
                $ _riga = "The man in the hat is still waiting for that bus. Night."
            else:
                $ _riga = "Biscuits: success. Corner: respected. Night."
        elif _k == "amica":
            $ _riga = "Maud says you have a kind face. I said I know. Night x" if _secondo else "Home? Love you. Tell me more next week x"
        elif _k == "howard":
            $ _riga = "Thank you for the company. The candles are still going." if _secondo else "Thank you for watching it with me. Sleep well."
        else:
            if _secondo and fatto("jacob_2_scommessa") and fatto("jacob_2_imbucata"):
                $ _riga = "Grenadine. Never again."
            elif _secondo and fatto("jacob_2_scommessa"):
                $ _riga = "One song. I counted."
            elif _secondo and fatto("jacob_2_imbucata"):
                $ _riga = "You still make winning look too easy. Night."
            elif _secondo:
                $ _riga = "I still think you were aiming for the lamp. Night."
            else:
                $ _riga = "Same time next week. I'm counting."
        $ suono("telefono_vibra")
        ## T-070: la riga della notte arriva alle 23:25, prima della sessione.
        $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D31_ORA_NOTTE)
        $ chat_aperta = _k
        show screen telefono_chat(_k)
        $ msg(_k, _riga, premia_avvio=False)
        hide screen telefono_chat
        $ chat_aperta = None
        n "She reads it twice under the covers, with the brightness right down."
    $ via_cg()
    call telefono_minuti_sessione(23 * 60 + 30, 24 * 60, "Go to sleep")
    return
