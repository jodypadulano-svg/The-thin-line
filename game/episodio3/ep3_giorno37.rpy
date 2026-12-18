## Martedì 37 «Table for Two» · scheda: docs/narrative/giorno37-scheda-2026-12-15.md
## (pianificazione dell'11/12, pranzo con Hugo del 14/12, Q&A del 15/12). Inchiesta (il fotografo del Gaston,
## il prestito di Nadia) o didascalie dello speciale, pranzo con Hugo (ordina lui; ramo speciale col video),
## Howard al rientro (gradino mancante e faccenda, oppure tre faccende di fila), Darius a cena o di passaggio,
## telefono. Niente terrazzino il 37. Le CG nuove usano i segnaposto finché mancano; i video mancanti si saltano.

init python:
    def d37_darius_viene():
        """Darius a cena con Interest Darius strettamente sopra 20, letto la mattina (flag ep3_d37_darius_viene)."""
        return bool(fatto("ep3_d37_darius_viene"))

    def d37_hugo_speciale():
        return bool(fatto("ep3_d35_hugo_disponibile"))


label ep3_d37:
    $ episodio = 3
    call nuovo_giorno(37, "Table for Two")
    $ fascia_corrente = FASCE.index("mattina")
    if valore_interest("amico") > 20:
        $ segna("ep3_d37_darius_viene")
    call ep3_d37_colazione
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d37_dopo_inchiesta
    else:
        call ep3_d37_didascalie

    $ fascia_corrente = FASCE.index("lavoro")
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d37_dopo_convocazione
        call barbara_gattina from ep3_d37_dopo_gattina
    $ fascia_corrente = FASCE.index("pranzo")
    call ep3_d37_hugo
    $ fascia_corrente = FASCE.index("lavoro")
    call barbara_fine_turno from ep3_d37_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d37_howard
    if d37_darius_viene():
        call ep3_d37_darius_cena
    else:
        call ep3_d37_darius_passaggio

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d37_notte
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Colazione ---------------------------------------------------------------------------------------------------

label ep3_d37_colazione:
    $ vai("casa", "Home — Tuesday, 7:30 a.m.")
    $ musica("casa")
    $ cg("Breakfast in the kitchen: Josh in a shirt and tie eating a slice of toast standing up by the counter; Sara at the table in her dressing gown with a mug, watching him", "images/cg/ep3/d37_a1_toast.webp")
    n "Tuesday. [nome_compagno] eats his toast standing up, because standing up makes it a weekday."
    c "Are you in all day?"
    s "Lunch out. Then home. Why?"
    c "No reason. I might cook something with a sauce."
    if d37_darius_viene():
        sp "He's got the face he has when he's already invited somebody."
    $ via_cg()
    return


## --- Mattina senza inchiesta · le didascalie dello speciale Greene ---------------------------------------------

label ep3_d37_didascalie:
    $ vai("redazione", "The newsroom — Tuesday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ barbara_cg_turno("Sara at her newsroom desk in a cream blouse, thirty glossy photographs of Richard Greene fanned out around her keyboard, a caption half-typed on the screen", "images/cg/ep3/d37_b4_didascalie.webp")
    n "Barbara wants captions for the Greene special. Thirty photographs, thirty lines, nothing that sounds like a press release."
    sp "Richard Greene cutting a ribbon. Richard Greene shaking a hand. Richard Greene, for once, not in the middle."
    n "Sara writes the last one three times. In the end she just says who's standing next to him, and what they were laughing at."
    if fatto("ep3_d35_brindisi_merito"):
        sp "If I'd written the toast, it would have been better than this. Daniel would say so. That's not why I'd like to hear him say it."
    $ via_cg()
    return


## --- Pranzo con Hugo -------------------------------------------------------------------------------------------------
## Per tutti: il grazie per il discorso del 25. Ordina lui: «Yes, Hugo.» (A6) Hugo +2 nascosto, oppure Confidence +1.
## Ramo speciale con ep3_d35_hugo_disponibile: il video degli sguardi, nessuno dice niente, tre pensieri senza punti.
## Esiti intermedi del 35 (carezza, «Open.»): un solo pensiero. Nessuna avance, nessuna rivelazione del percorso.

label ep3_d37_hugo:
    $ vai("ristorante", "A restaurant near the bank — Tuesday, 1 p.m.")
    $ ambiente("ristorante")
    $ musica("ristorante")
    $ cg("A quiet, old-fashioned restaurant at lunchtime with heavy white tablecloths: Hugo in a dark suit standing beside a corner table; Sara in a cream blouse and jeans arriving, slipping off her coat", "images/cg/ep3/d37_c1_hugo_tavolo.webp")
    n "The restaurant is round the corner from the bank and has the sort of tablecloths you're afraid of. Hugo's already there. He stands up when she comes in, and doesn't sit down again until she has."
    hugo "Sara."
    $ via_cg()
    $ cg("Hugo across the white tablecloth holding out his hand for Sara's menu, his own already handed back to the waiter; Sara with the open menu, caught halfway through reading it", "images/cg/ep3/d37_c2_menu.webp")
    n "The waiter brings two menus. Hugo hands his back without opening it, and holds out his hand for hers."
    hugo "Give me that. You'll have the sole, and a glass of the white. I know what's good here."
    menu:
        sp "He hasn't asked me what I like."
        "«Yes, Hugo.»":
            $ segna("ep3_d37_hugo_ordina")
            $ interest_hugo += 2
            n "Sara closes the menu and gives it to him."
            s "Yes, Hugo."
            n "He orders for both of them, in a voice the waiter clearly knows. She finds she doesn't mind not knowing what's coming."
        "Order for yourself.":
            $ confidence(1, "Sara ordered her own lunch.")
            s "I'll have the risotto, please. And water."
            n "Hugo looks at her across the tablecloth for a moment. Then he smiles, as if she'd passed something, or failed it, and he hasn't decided which."
            hugo "The risotto. Well. Somebody has to."
    ## Buchi CG 18/12: la CG del grazie sale qui, così il ricordo del discorso non scorre sul nero.
    $ cg("Hugo seated at the white tablecloth lifting his wine glass a few centimetres, almost a toast; Sara surprised, her fork stopped halfway to her plate", "images/cg/ep3/d37_c5_grazie.webp")

    if fatto("ep2_d25_hugo_obbedito"):
        hugo "You wrote it at my desk. With my pen. Three people asked me afterwards who'd written it for me."
        s "What did you tell them?"
        hugo "That I had."
    elif fatto("ep2_d25_hugo_scrive_a_casa"):
        hugo "Nine forty-eight. Twelve minutes to spare. I gave them the second after the humming, the way you said."
        s "Did they laugh?"
        hugo "They laughed. The chairman laughed. He doesn't."
    hugo "So. Thank you for the speech. I don't say it often, so you'll have to take my word that I mean it."

    $ cg("Hugo leaning back with his arms folded, looking straight at Sara across the tablecloth; Sara answering with her chin lifted, one hand beside her plate", "images/cg/ep3/d37_c6_cinque_anni.webp")
    hugo "Where do you see yourself in five years?"
    s "Is this a job interview?"
    hugo "Everything is. Answer the question."
    s "Writing. Not captions. Books. One book first. With my name on it, and nobody else's."
    hugo "Good. Then stop asking permission."
    s "I don't ask permission."
    hugo "You just asked me if this was a job interview."
    n "He means it as a joke. It lands somewhere else."
    hugo "Men who get on decide what they want and then behave as if they've already got it. Women are allowed to do that too, these days. I'm told."
    if fatto("ep3_d35_hugo_greene") == "ragione":
        hugo "You agreed with me on Sunday. About Greene. Don't think I didn't notice who at that table had the sense to."
    elif fatto("ep3_d35_hugo_greene") == "sua":
        hugo "You argued with me on Sunday. About Greene. Wrongly. But you argued, and nobody else at that table bothered."
    if (fatto("ep3_d35_hugo_ordini") or 0) >= 2:
        hugo "And on Sunday night. Did he behave? My son."
        s "He was fine. He was lovely."
        hugo "Lovely. Yes. That's always been his problem."

    if d37_hugo_speciale():
        call ep3_d37_hugo_speciale
    elif fatto("ep3_d35_hugo_aperto"):
        sp "His thumb, on Sunday. «Open.» He's buttering his bread as if it never happened. Maybe it didn't, for him."
    elif (fatto("ep3_d35_hugo_carezza") or 0) >= 1:
        sp "He touched my face on Sunday. He's looking at the wine list as if he's never touched anything."

    $ cg("The pavement outside the bank's tall doors at the end of lunch: Hugo in his dark overcoat shaking Sara's hand like a client's, holding it a moment too long; Sara looking up at him", "images/cg/ep3/d37_c4_saluto.webp")
    n "On the pavement he shakes her hand, like a client. He holds it a moment longer than a client."
    hugo "Back to work, Sara. Decide what you want."
    n "He walks back to the bank without looking round. She watches him go all the way to the door."
    $ via_cg()
    $ ambiente(None)
    return


label ep3_d37_hugo_speciale:
    n "He talks about the bank. About the chairman's new car. He talks exactly the way he talked before Sunday, and that's the thing she can't stop hearing."
    sp "He's not going to say anything. He's waiting to see if I will."
    n "The waiter takes the plates. For a second there's nothing on the table between them."
    $ suono("battito")
    ## Video V1 (Jody, 15/12): occhi di lui, occhi di lei, labbra di lui, labbra di lei, il battito; nessuno parla.
    $ filmato("images/video/ep3/d37_v1_hugo_sguardi.webm", stop_music=False)
    $ cg("Two coffee cups on the white tablecloth: Hugo slowly stirring his, eyes on Sara; Sara sitting very straight with her hands in her lap, looking at her cup", "images/cg/ep3/d37_c3_caffe.webp")
    n "Then the waiter is back with the coffee, and Hugo is asking whether she takes sugar, and the room is just a room."
    hugo "Sugar?"
    s "No. Thank you."
    hugo "No. I didn't think so."
    sp "Was that about the coffee?"
    n "He stirs his own for a long time, although he doesn't take sugar either."
    menu:
        sp "He's paying. He's already looking at the door."
        "«It happened once. That's all it was.»":
            $ segna("ep3_d37_hugo_pensiero", "isolato")
            sp "Once. A strange afternoon at a family lunch. People have strange afternoons."
        "«Something's changed. I don't know what yet.»":
            $ segna("ep3_d37_hugo_pensiero", "cambiato")
            sp "Something's moved. I can feel where it used to be."
        "«I need to keep my distance.»":
            $ segna("ep3_d37_hugo_pensiero", "distanza")
            sp "He's [nome_compagno]'s father. I need to remember that, even if he doesn't."
    $ via_cg()
    return


## --- Howard al rientro · 18:00 -------------------------------------------------------------------------------------
## Gradino mancante (2–7) come al 32/34, poi la faccenda ordinaria; step 8 con l'abito dal guardaroba;
## dopo lo step 8 la visita sono tre faccende di fila col Complesso (Howard +1 ciascuna, niente tetto della n. 9),
## senza il Complesso un aiuto normale e il tè (Howard +1). Le pose restano bloccate fino al pernottamento.

label ep3_d37_howard:
    if not percorso("howard").incontrato or percorso("howard").chiuso:
        return
    $ vai("pianerottolo", "The landing — Tuesday, 6 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard at his half-open door on the landing, looking out hopefully in his cardigan", "images/cg/ep3/d32_howard_porta.webp")
    n "Twenty steps. Howard's door is open before she reaches the top. He must listen for the street door now."
    if howard_visite >= 8:
        call ep3_d37_howard_dopo_abito
    elif howard_visite == 7:
        call ep3_d37_howard_abito
    else:
        call ep3_d37_howard_gradino
    $ via_cg()
    $ ambiente(None)
    return


label ep3_d37_howard_gradino:
    if howard_visite <= 1:
        ho "The cups. The new ones. Nobody's had coffee out of them yet."
    elif howard_visite == 2:
        ho "The bulb in my bathroom. I stood on the edge of the bath and my knees told me not to be stupid."
    elif howard_visite == 3:
        ho "My mother's ragù. Half an hour, I'll show you the secret. You can take a jar to your [nome_compagno]."
    elif howard_visite == 4:
        ho "The curtains. You've got taste. I haven't. Never have."
    elif howard_visite == 5:
        ho "I found the old album. I'd rather not look at it by myself."
    else:
        ho "Sara. Something's come in the post, and I don't know what to do with it."
    menu:
        sp "I've got the whole evening. Haven't I?"
        "Go in.":
            $ interest("howard", 2, "Sara came round after work.")
            $ segna("ep3_d37_visita_howard")
            $ _passo = howard_visite
            $ howard_visite += 1
            $ via_cg()
            if _passo <= 1:
                call ep2_d18_howard_tazze
            elif _passo == 2:
                call ep2_d18_howard_lampadina
            elif _passo == 3:
                call ep2_d26_howard_ragu
            elif _passo == 4:
                call ep2_d26_howard_tende
            elif _passo == 5:
                call ep3_howard_album
            else:
                call howard_pigiama_regalo
            ## La faccenda ordinaria dopo il gradino (coesistenza approvata l'11/12 solo per il 37).
            call howard_faccende_dopo_lavoro(True, True, False, alla_porta="visita") from ep3_d37_faccenda_dopo_gradino
        "«Not today, Howard.»" (rifiuto_howard=True):
            $ segna("ep3_d37_rifiuta_howard")
            s "Not today, Howard."
            ho "Another day, then. It'll keep. I keep."
    return


## Step 8 per chi non l'ha fatto il 34: Howard chiede di vedere l'abito della festa, Sara lo prende a casa.
## Prima l'eventuale faccenda ordinaria (Sara è già sulla soglia), poi la richiesta.
label ep3_d37_howard_abito:
    ## La divisa c'è solo se il Complesso era attivo prima della faccenda (l'aiuto normale può riattivarlo).
    $ _d37_in_divisa = bool(complesso_crocerossina)
    call howard_faccende_dopo_lavoro(True, True, False, alla_porta=True) from ep3_d37_faccenda_prima_abito
    if _return:
        if _d37_in_divisa:
            n "She changes back into her own clothes. He waits until she's buttoning her blouse to start talking."
    else:
        n "Howard doesn't let go of the door. He's got something to say, and he's been saving it."
    $ cg("Howard at his half-open door on the landing in the evening, one hand on the door, the other sweeping a long gown through the air as he talks; Sara in a cream sweater and jeans listening with her head tilted", "images/cg/ep3/d37_h8_abito_richiesta.webp")
    ho "There was a programme on last night. All the old dances. The women in long gowns, coming down the stairs."
    ho "My mother had one good dress. I used to do the zip up for her, for weddings."
    if fatto("ep3_d34_rifiuta_howard"):
        ho "And you never showed me yours. The party's been and gone, and I never saw it."
    else:
        ho "You went to a party on Sunday. A proper one. You must have worn something."
    if not howard_abito_senza_esitare():
        menu:
            sp "It's in the wardrobe, next door. It's only next door."
            "Show him.":
                pass
            "«I'm tired, Howard.»":
                $ segna("ep3_d37_rifiuta_howard")
                s "I'm tired, Howard. You'll see it another time."
                ho "Another time. I'll hold you to it. I hold people to things."
                return
    s "Howard, it's in my wardrobe. Next door."
    ho "Then it's only next door."
    $ via_cg()
    $ vai("casa", "Home — Tuesday, 6:30 p.m.")
    n "Sara goes home for it. The dress is still in its tissue. [nome_compagno] isn't back yet; the flat is quiet, and the dress feels heavier than it did on Sunday."
    $ segna("ep3_d37_visita_howard")
    $ howard_visite += 1
    call howard_abito_prova(dal_guardaroba=True)
    return


## Dopo lo step 8: tre faccende di fila col Complesso, altrimenti un aiuto normale e il tè.
label ep3_d37_howard_dopo_abito:
    if complesso_crocerossina:
        call howard_tre_faccende from ep3_d37_tre_faccende
        if _return:
            $ segna("ep3_d37_tre_faccende")
            $ segna("ep3_d37_visita_howard")
        return
    ho "Come in for a minute. The shopping's still on the floor and my back's having opinions."
    menu:
        sp "A minute. With Howard, a minute is a figure of speech."
        "Go in.":
            $ via_cg()
            call howard_aiuto_normale(True)
            $ segna("ep3_d37_visita_howard")
            $ interest("howard", 1, "Sara stayed for tea after helping Howard.")
            $ cg("Howard's small kitchen table in the evening: two of the new cups of tea, Howard in his cardigan talking with his hands, Sara listening with her chin on her palm", "images/cg/ep3/d37_h7_te.webp")
            n "He makes tea in the new cups. They drink it at the kitchen table, and he tells her about a woman on the second floor who's started feeding the pigeons again."
            ho "You'll come in again? Not to help. Just to come in."
            s "I'll come in again."
        "«Not today, Howard.»" (rifiuto_howard=True):
            $ segna("ep3_d37_rifiuta_howard")
            s "Not today, Howard."
            ho "Another day, then. It'll keep. I keep."
    return


## --- Sera · Darius a cena (Interest Darius > 20) --------------------------------------------------------------------
## Coinvolgere Josh: Josh +2, Darius +1. Concentrarsi su Darius: Darius +2, Josh −1. Suspicion invariata.
## Con darius_appuntamento_2 l'invito per mercoledì, a voce davanti a Josh, senza punti (Jody, 15/12).

label ep3_d37_darius_cena:
    $ vai("casa", "Home — Tuesday, 8 p.m.")
    $ musica("darius_caffe")
    $ cg("The kitchen table laid for three in the evening: a pan of creamy pasta with a single basil leaf on top, a bottle of wine with a showy label; Darius in his socks pulling out a chair, Josh proudly serving, Sara in a soft jumper laughing", "images/cg/ep3/d37_e1_cena.webp")
    n "[nome_compagno] has made a sauce. It's mostly cream, but there's a basil leaf on top, and he's proud of the basil leaf."
    n "Darius arrives at eight with a bottle of wine he's clearly chosen for the label, and kicks his shoes off in the hall like he did on Saturday."
    dr "I've been told there's a basil leaf."
    c "There's one basil leaf. It's for the table."
    n "Dinner is easy. It always is with Darius; he's the friend who makes [nome_compagno] funnier."
    n "Afterwards [nome_compagno] gathers the plates and Darius tops up Sara's glass without asking, which [nome_compagno] would never think to do."
    if fatto("ep2_d24_darius_pagine"):
        dr "How's the pencil holding up? Have you rubbed any of me out yet?"
        s "Two words. The rest I kept."
        if fatto("ep3_d31_darius_ha_ragione"):
            dr "Two women, and one of them's her. Is she still winning?"
        elif fatto("ep3_d31_darius_sbaglia"):
            dr "Does she still love him? Your woman behind the door. You were very sure."
    if fatto("ep3_d34_darius_aperta"):
        dr "Have you given her anything else you want? Since Saturday?"
        n "[nome_compagno] looks up from the sink. Sara laughs it off before he can ask what that means."
    if not (fatto("ep2_d24_darius_pagine") or fatto("ep3_d34_darius_aperta")):
        dr "[nome_compagno] says you're writing a book with a door in it. He says it like it's a DIY project."
    $ via_cg()
    $ cg("The kitchen window at night: Sara and Darius side by side, leaning towards the glass and the lit window of the flat across the street where a couple are washing up; Josh in the kitchen doorway behind them with a tea towel over his shoulder", "images/cg/ep3/d37_e2_finestra.webp")
    dr "Play the game? The couple at the window across the street. What aren't they saying?"
    n "Across the street, two people are washing up in a lit window. One washes; the other dries and talks."
    s "He's apologising for something. She's already forgiven him. She just hasn't told him yet."
    dr "Annoying. I was going to say that."
    n "[nome_compagno] comes back with a tea towel over his shoulder and stands in the doorway, waiting for the joke to be explained to him."
    menu:
        sp "[nome_compagno] is standing in the doorway like a guest in his own kitchen."
        "Bring [nome_compagno] in.":
            $ segna("ep3_d37_darius_cena", "josh")
            $ interest("josh", 2, "Sara brought [nome_compagno] into the game.")
            $ interest("amico", 1, "An easy evening with Darius and [nome_compagno].")
            s "Your turn. The man drying. What isn't he saying?"
            c "...That she's using the wrong sponge?"
            n "Darius laughs so hard he has to put his glass down. [nome_compagno] goes pink, and pleased, and sits down between them."
            n "They play it for an hour, all three of them. [nome_compagno] is terrible at it and keeps winning anyway."
        "Stay with Darius.":
            $ segna("ep3_d37_darius_cena", "darius")
            $ interest("amico", 2, "Sara and Darius played their game all evening.")
            $ interest("josh", -1, "[nome_compagno] was left out of the game.")
            n "Sara points out another window. Darius leans closer to see it. Neither of them looks at the doorway."
            n "They go on for an hour. People, and why they do what they do."
            n "At some point [nome_compagno] says he'll do the pans, and goes and does the pans, and nobody stops him."
            sp "He's not jealous. He just looks like someone who's been left out of a film."
    $ via_cg()
    if fatto("darius_appuntamento_2"):
        call ep3_d37_darius_invito
    return


label ep3_d37_darius_invito:
    $ cg("The flat's hallway late in the evening: Darius by the front door with one trainer on and the other in his hand, turned back towards Josh and Sara; Josh leaning on the wall, smiling", "images/cg/ep3/d37_e3_invito.webp")
    n "At the door, with one shoe on, Darius stops."
    dr "Mate. Wednesday. You've got your goblins."
    c "Elves. It's a whole elf campaign."
    dr "Can I borrow her? There's a thing at a bookshop. Nothing fancy. Bring nothing."
    c "Ask her, not me. She's not a lawnmower."
    n "But he's smiling. He likes that Darius asked him."
    menu:
        sp "A thing at a bookshop. He's got the face of someone who's already done something."
        "«Yes. Wednesday.»":
            $ segna("ep3_d37_darius_invito", "accettato")
            s "Yes. Wednesday."
            dr "Good. Wear something you can be looked at in. It's a small bookshop."
        "«I'll think about it.»":
            $ segna("ep3_d37_darius_invito", "aperto")
            s "I'll think about it."
            dr "Think fast. It's tomorrow."
    $ via_cg()
    return


## --- Sera · Darius di passaggio (Interest Darius ≤ 20), poi serata a due senza scelte ----------------------------

label ep3_d37_darius_passaggio:
    $ vai("casa", "Home — Tuesday, 8:30 p.m.")
    $ musica("casa")
    $ cg("The flat's front door at night: Darius in his jacket on the doormat holding out a power drill in a carrier bag; Josh in an apron taking it; Sara behind him in a soft jumper, waving", "images/cg/ep3/d37_e4_trapano.webp")
    n "At half past eight the buzzer goes. It's Darius, with [nome_compagno]'s drill in a carrier bag."
    dr "Your drill. I put up one shelf. It's still up. I'm as surprised as you are."
    c "Come in. There's sauce."
    dr "Can't. I've got a thing. Hi, Sara."
    s "Hi."
    n "He's gone before the lift arrives. [nome_compagno] puts the drill on the table between the plates, like a guest."
    $ via_cg()
    $ cg("The sofa in the evening: Josh with a plate on his knees, gesturing enthusiastically while he talks; Sara beside him with her own plate, smiling and listening; the drill on the kitchen table in the background", "images/cg/ep3/d37_e5_divano.webp")
    n "They eat on the sofa. [nome_compagno] tells her about the elves, in more detail than anybody has ever wanted about elves."
    if d37_hugo_speciale():
        sp "His father told me to stop asking permission. His son's telling me about elves. I love him. I can't stop hearing the other voice."
    else:
        n "She lets him. It's a nice thing, being told about something by someone who loves it."
    $ via_cg()
    return


## --- Notte -----------------------------------------------------------------------------------------------------------

label ep3_d37_notte:
    $ vai("camera", "Home — Tuesday night")
    $ ambiente(None)
    $ musica("notte")
    $ cg("The dark bedroom: Josh asleep on his back with his hands folded on his chest; Sara lying awake beside him with her phone glowing", "images/cg/ep3/d37_g1_notte.webp")
    n "[nome_compagno] is asleep by eleven, on his back, like a man who's finished a long job."
    if fatto("ep3_d37_tre_faccende"):
        sp "My arms ache. Three jobs. I'd do a fourth. That's the part I don't say out loud."
    if fatto("ep3_d37_darius_invito") == "accettato":
        sp "Wednesday. A bookshop. Bring nothing."
    $ via_cg()
    call telefono_minuti_sessione(22 * 60 + 30, 23 * 60 + 30, "Go to sleep") from ep3_d37_telefono
    return
