## Giovedì 32 · «Plus One». Scheda: docs/narrative/giorno32-scheda-2026-12-10.md (Q&A e battute, Jody 10/12/2026).
## Colazione (confronto sulle bugie di Darius, oppure breve), speciale su Greene e inchiesta, invito di Magnus,
## pranzo (Joanie dopo il bacio a Daniel, Daniel al telefono dopo Jacob, sennò Jessica), prossimo gradino di
## Howard, la confidenza a Joanie, la bacheca, Josh e il ricevimento, telefono 22:30–23:30. Niente palestra.
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini. Dalla console: jump debug_d32

init python:
    def darius_bugie():
        """I mercoledì in cui Sara era con Darius e ha detto a Josh di essere da Joanie.
        Nei salvataggi vecchi la bugia del 24 o del 31 è la scusa di allora."""
        giorni = []
        if store.ep2_d24_appuntamento == "amico" and (fatto("ep2_d24_darius_bugia") or fatto("ep2_d24_scusa_joanie")):
            giorni.append(24)
        if store.ep2_d31_appuntamento == "amico" and (fatto("ep3_d31_darius_bugia") or fatto("ep3_d31_scusa_joanie")):
            giorni.append(31)
        return giorni


## --- Mattina · Josh ha parlato con Darius -------------------------------------------------------
## Solo se c'è almeno una bugia. Suspicion +2 per bugia, e basta: le tre risposte non spostano altro.

label ep3_d32_darius_confronto:
    $ _bugie = darius_bugie()
    if not _bugie or fatto("ep3_d32_darius_confronto"):
        return
    $ segna("ep3_d32_darius_confronto")
    $ vai("casa", "Home — Thursday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Breakfast in the kitchen, both serious: Josh standing at the counter with his hand still round the mug he has put in front of Sara, Sara in her dressing gown not taking it", "images/cg/ep3/d32_a1_colazione_seria.webp")
    n "[nome_compagno] puts the mug by her hand, handle turned her way. Then he doesn't let go of it."
    c "Darius texted this morning. He wanted to know how the dwarf got on."
    if len(_bugie) == 2:
        c "He said you two have had a lovely time, both Wednesdays. He said it like I already knew."
        c "You told me you were at Joanie's. Twice."
    elif _bugie == [31]:
        c "He said you two had a lovely time last night. He said it like I already knew."
        if ep2_d24_appuntamento == "amico":
            c "Last week you told me. Last night you were at Joanie's."
        else:
            c "You told me you were at Joanie's."
    else:
        if ep2_d31_appuntamento == "amico":
            c "He said you two have had a lovely time, both Wednesdays. Last night I knew about. The one before, you told me you were at Joanie's."
        else:
            c "He said you two had a lovely time last Wednesday. He said it like I already knew."
            c "Last Wednesday you told me you were at Joanie's."
    $ suspicion(2 * len(_bugie), "Darius mentioned the evenings Sara had lied about." if len(_bugie) == 2 else "Darius mentioned the evening Sara had lied about.")
    sp "Darius. He wasn't telling on me. He didn't know there was anything to tell."
    s "We're friends, [nome_compagno]. You know we're friends."
    c "I do know. That's the bit I can't work out. It's only Darius. Why would you need to lie about Darius?"
    n "He isn't angry. She could do something with angry."
    menu:
        sp "He's waiting. He actually wants to know."
        "Play it down.":
            $ segna("ep3_d32_darius_risposta", "minimizza")
            s "It was nothing. It didn't seem worth a whole conversation."
            c "Then it would've been a short one."
        "Admit it and say sorry.":
            $ segna("ep3_d32_darius_risposta", "scusa")
            s "You're right. I should have told you. I'm sorry."
            c "Okay."
            n "He nods, and goes on nodding a bit longer than the word needs."
            c "Next time just say it's Darius. I'd have told you to say hi."
        "Get defensive.":
            $ segna("ep3_d32_darius_risposta", "difesa")
            s "Do I have to sign out now, every time I leave the flat?"
            c "No. I never asked you to."
            n "He hadn't. That's what makes it a stupid thing to have said."
    $ via_cg()
    $ cg("Breakfast in the kitchen: Josh in his grey sweatshirt bending from behind to kiss the top of Sara's head, quick and tender, already half turned towards the door; Sara in her dressing gown staring ahead at the untouched mug, lips pressed", "images/cg/ep3/d32_n3_bacio_testa.webp")
    n "He lets go of the mug. He kisses the top of her head on his way to the door, because he always does. It's a little quicker than usual."
    $ via_cg()
    return


## --- Pausa pranzo · Joanie e il bacio ------------------------------------------------------------
## Scena approvata da Jody il 10/12: trama obbligatoria, solo se il 31 Sara ha baciato Daniel.
## «I don't know.» Joanie +1 · «Yes.» Joanie +1, Daniel +1, Corruption +1.

label ep3_d32_joanie_bacio:
    if not fatto("ep3_d31_bacio_daniel") or fatto("ep3_d32_joanie_bacio"):
        return
    $ segna("ep3_d32_joanie_bacio")
    $ vai("strada", "The café opposite the newsroom — Thursday, lunch")
    $ ambiente("caffe")
    $ musica("casa")
    $ cg("The café opposite the newsroom at lunchtime: Joanie leaning far across the small window table towards Sara, eyes shining, her sandwich forgotten; Sara looking down at her cup with a smile she's trying to hide", "images/cg/ep3/d32_e1_joanie_caffe.webp")
    ch "I got you the cheese one. Why have you got a face on?"
    s "I haven't got a face on."
    ch "You've got Daniel's face on. How was it?"
    s "It was nothing."
    n "She nearly manages it. Then the smile gets out, the same one that came up the stairs with her last night, and she has to look at the sandwich."
    n "Joanie puts hers down."
    ch "He kissed you?"
    s "...I kissed him."
    n "Sara waits for the joke. Joanie always has a joke. This time there isn't one."
    ch "Where?"
    s "Outside my building. I'd already got out of the car. I'd said goodnight."
    ch "And you went back."
    s "I called him back. I could've just gone in, Joanie. The door was right there."
    ch "No, slower. Who was standing where? What did he do with his hands? Did he shut his eyes? Did you?"
    s "Joanie."
    ch "I'm serious. Don't leave anything out."
    $ via_cg()
    $ cg("Close shot across the café table: Sara with both hands round her cup, telling it quietly with a smile she can't hide, Joanie so far across the table that her sleeve rests in the pickle dish, flushed to the neck, eyes shining", "images/cg/ep3/d32_n2_racconto_bacio.webp")
    n "So Sara tells her. All of it, quietly, with her hands round the cup. It takes longer to tell than it took to do."
    s "I keep waiting to feel terrible. And I don't. I'm not ashamed of it."
    s "It's how much I liked it. That's what frightens me."
    n "Joanie has come so far across the table that her sleeve is in the pickle. There's colour all the way down her neck."
    sp "Look at her. Her eyes are shining. She's that happy for me."
    menu:
        ch "Will you do it again?"
        "«I don't know.»":
            $ segna("ep3_d32_joanie_ancora", "non_so")
            $ interest("amica", 1, "Sara told Joanie about the kiss.")
            s "I don't know."
            ch "You don't have to know. You only have to tell me."
        "«Yes.»":
            $ segna("ep3_d32_joanie_ancora", "si")
            $ interest("amica", 1, "Sara told Joanie about the kiss.")
            $ interest("daniel", 1, "Sara wants to kiss Daniel again.")
            $ corruption(1, "Sara said she'd do it again.")
            s "Yes."
            n "It comes out before she's decided to say it. Joanie lets out a breath, as if she'd been the one holding it."
    ch "Right. Then you're at mine. Any night you like. If [nome_compagno] asks, you've been on my sofa since seven and we've cried at a film."
    s "You don't have to do that."
    ch "I want to."
    n "She squeezes Sara's wrist, and doesn't let go until the coffee comes."
    $ via_cg()
    $ ambiente(None)
    return


## --- La giornata -----------------------------------------------------------------------------------

label ep3_d32:
    $ episodio = 3
    call nuovo_giorno(32, "Plus One")
    $ fascia_corrente = FASCE.index("mattina")
    if darius_bugie():
        call ep3_d32_darius_confronto
    else:
        call ep3_d32_colazione

    call ep3_d32_annuncio
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d32_dopo_inchiesta
    else:
        call ep3_d32_fascicolo

    $ fascia_corrente = FASCE.index("lavoro")
    call ep3_d32_magnus
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d32_dopo_convocazione

    ## Pranzo: Joanie dopo il bacio a Daniel; Daniel al telefono dopo l'uscita con Jacob; sennò Jessica.
    $ fascia_corrente = FASCE.index("pranzo")
    if fatto("ep3_d31_bacio_daniel"):
        call ep3_d32_joanie_bacio
    elif ep2_d31_appuntamento == "ex" and "daniel" in contatti():
        call ep3_d32_daniel_brindisi
    else:
        call ep3_d32_jessica

    $ fascia_corrente = FASCE.index("lavoro")
    if fatto("ep3_d31_bacio_daniel") and "daniel" in contatti():
        call ep3_d32_daniel_brindisi
    call barbara_fine_turno from ep3_d32_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d32_howard
    call ep3_d32_joanie_sera

    $ fascia_corrente = FASCE.index("notte")
    if inchiesta_attiva():
        call ep3_d32_bacheca
    call ep3_d32_josh_ricevimento
    call ep3_d32_telefono
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · colazione senza bugie su Darius -----------------------------------------------------

label ep3_d32_colazione:
    $ vai("casa", "Home — Thursday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Josh at the kitchen counter in the morning, sliding a mug of coffee across to Sara, who is still in her dressing gown", "images/cg/ep2/d25_a1_colazione.webp")
    if fatto("ep3_d31_tardi"):
        n "[nome_compagno] has made two coffees and drunk half of his."
        c "I kept listening for the door last night."
        s "I know. I'm sorry."
        c "No, it's fine. I just listen. It's a thing I do now, apparently."
    elif fatto("ep3_d31_romanzo"):
        c "I've been thinking about the dangerous page."
        s "You haven't read the dangerous page."
        c "That's why I'm thinking about it."
    else:
        c "The dwarf's got a goat now. Mark gave it to him so he'd stop talking to the horses."
        s "Has it got a name?"
        c "I'm taking suggestions. Nothing dignified."
    n "He slides the mug across, handle turned her way, and kisses the top of her head on his way out."
    $ via_cg()
    return


## --- Mattina · lo speciale su Richard Greene ---------------------------------------------------------
## Trent'anni di attività; nessun sospetto (Jody, 10/12). «The boy next door» è O'Connor: nessuno lo nota.

label ep3_d32_annuncio:
    $ vai("redazione", "The newsroom — Thursday, 9:15 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("The newsroom in the morning: Barbara standing on the bottom step of the stairs with a large photograph held against her chest, the whole staff turned towards her, seen from behind", "images/cg/ep3/d32_b1_annuncio.webp")
    n "Barbara doesn't call meetings on Thursdays. This morning she's standing on the bottom step of the stairs, where everyone can see her, with a photograph held against her chest."
    ba "Richard Greene. Thirty years in business this month. We're giving him eight pages."
    $ via_cg()
    $ cg("The photograph itself: Richard Greene, 56, silver-haired, in an impeccable suit, cutting a ribbon and laughing at something outside the frame", "images/cg/ep3/d32_b2_greene_foto.webp")
    n "She turns the photograph round. A silver-haired man cutting a ribbon, laughing at something outside the frame."
    je "The reading room at my school had his name over the door. I thought he'd written all the books."
    ro "Half of this city's got his name over the door. He'd put it on the river if it stood still."
    $ via_cg()
    $ cg("The newsroom in the morning: Barbara standing on the bottom step of the stairs with a large photograph held against her chest, the whole staff turned towards her, seen from behind", "images/cg/ep3/d32_b1_annuncio.webp")
    ba "He came from nothing. One room, five people, a building they pulled down years ago. Everybody likes that story. I'd like us to be the ones who tell it best."
    s "Has anyone asked him about it? The one room?"
    ba "He tells it himself, darling. Beautifully. That's usually when people stop asking."
    $ via_cg()
    return


label ep3_d32_fascicolo:
    $ vai("redazione", "The newsroom — Thursday morning")
    $ cg("Sara at her newsroom desk in a cream blouse and dark jeans, a clippings file as thick as a loaf open in front of her, eleven printed profiles fanned across the desk, a pen against her lip and a small puzzled frown", "images/cg/ep3/d32_n1_fascicolo.webp")
    n "Sara gets the beginning: one column, the early years. The clippings file is as thick as a loaf."
    n "She reads eleven profiles. They all start with the same boy on the same staircase, sharing one good pair of shoes with the boy next door."
    sp "Eleven journalists. Not one of them says which staircase."
    s "Roberta? Where was it, the building?"
    ro "No idea. Gone before my time. Put «a modest neighbourhood». Everybody does."
    n "Sara types {i}a modest neighbourhood{/i}, looks at it, and takes it out again."
    $ via_cg()
    return


## --- Fine mattina · Magnus telefona --------------------------------------------------------------------
## Invito al ricevimento di domenica 35 per Sara e il compagno; Sara accetta sempre (Jody, 10/12).

label ep3_d32_magnus:
    $ vai("redazione", "The newsroom — 11:50 a.m.")
    $ ambiente("redazione")
    $ musica("magnus")
    $ barbara_cg_turno("Late morning in the newsroom: Sara in a cream blouse and jeans at her desk, lifting the phone to her ear, surprised by the caller", "images/cg/ep3/d32_d1_sara_telefono.webp")
    n "Her phone lights up on the desk. Magnus. He usually writes."
    ed "Sara. Am I interrupting a sentence?"
    s "A bad one."
    $ via_cg()
    $ cg("Magnus standing at the tall window of his study with the phone to his ear, the river and the city behind the glass, faintly amused", "images/cg/ep3/d32_d2_magnus_telefono.webp")
    ed "Then you're welcome. On Sunday a great many people will gather to congratulate Richard Greene on being Richard Greene. I should like you to come."
    s "Greene? We've been talking about him all morning."
    ed "Everyone always is. There will be people there who publish books, and people who buy them by the yard. I would like them to have met you before they read you."
    if sara_pseudonimo:
        ed "You never answered my letter about the name, by the way. I take it you have found one."
        s "I have. I'm not telling you yet."
        ed "Good. Bring her too."
    s "Can I bring [nome_compagno]?"
    ed "Bring whoever lets you stay late. From five. And wear something you couldn't possibly write in."
    $ via_cg()
    $ barbara_cg_turno("Late morning in the newsroom: Sara in a cream blouse and jeans at her desk, lifting the phone to her ear, surprised by the caller", "images/cg/ep3/d32_d1_sara_telefono.webp")
    s "Then yes. Thank you. Yes."
    n "He's gone before the second yes. Sara sits there with the phone against her cheek until Roberta asks if it's bad news."
    s "No. I think I need a dress."
    $ segna("ep3_d32_ricevimento")
    $ via_cg()
    return


## --- Daniel · il parere sul brindisi ----------------------------------------------------------------------
## Nessun punteggio. A pranzo dopo l'uscita con Jacob, a metà pomeriggio dopo il bacio.

label ep3_d32_daniel_brindisi:
    $ _bacio = bool(fatto("ep3_d31_bacio_daniel"))
    $ segna("ep3_d32_daniel_brindisi")
    if _bacio:
        $ vai("redazione", "The newspaper stairwell — 3:50 p.m.")
        $ ambiente(None)
        $ musica("daniel")
        $ barbara_cg_turno("Close-up of Sara in a cream blouse with the phone to her ear, listening, a neutral blurred background", "images/cg/ep3/d32_f2_sara_ascolta.webp")
        n "Ten to four. His name on the screen. Sara takes it out to the stairwell without deciding to."
        da "I'm not ringing about last night."
        s "No?"
        da "If I were, I'd have rung last night."
    else:
        $ vai("strada", "The café opposite the newsroom — Lunch")
        $ ambiente("caffe")
        $ musica("daniel")
        $ barbara_cg_turno("Close-up of Sara in a cream blouse with the phone to her ear, listening, a neutral blurred background", "images/cg/ep3/d32_f2_sara_ascolta.webp")
        n "She's halfway through a sandwich when Daniel rings."
        da "This is a work call. You could put me on speaker in a church."
    $ via_cg()
    $ cg("Daniel in his office on the phone, standing by the window in a dark suit, reading from a single sheet of paper held at arm's length", "images/cg/ep3/d32_f1_daniel_telefono.webp")
    da "Magnus says you're coming on Sunday. I'm giving the toast. Ninety seconds. I want you to hear it before they do."
    s "Is something wrong with it?"
    da "Nothing's wrong with it. That's what I'd like you to look into."
    n "He reads it to her without any expression, the way he'd read out a bill."
    da "«Thirty years ago, Richard Greene had an idea and an empty pocket. Today this city can't imagine itself without him.»"
    $ via_cg()
    $ barbara_cg_turno("Close-up of Sara in a cream blouse with the phone to her ear, listening, a neutral blurred background", "images/cg/ep3/d32_f2_sara_ascolta.webp")
    s "It's a plaque."
    da "Go on."
    s "It's all about what he's got. They'll be standing in what he's got. Tell them one thing you've seen him do."
    n "The line is quiet for a moment. She can hear him thinking, and she can hear that he doesn't mind her hearing."
    $ via_cg()
    $ cg("Daniel in his office on the phone, standing by the window in a dark suit, reading from a single sheet of paper held at arm's length", "images/cg/ep3/d32_f1_daniel_telefono.webp")
    da "He knows the waiters. Every one, by name. He asks after their mothers."
    s "Then say that, and sit down."
    da "That's eleven seconds."
    s "They'll remember eleven seconds."
    da "They will, won't they."
    $ via_cg()
    $ barbara_cg_turno("Close-up of Sara in a cream blouse with the phone to her ear, listening, a neutral blurred background", "images/cg/ep3/d32_f2_sara_ascolta.webp")
    if _bacio:
        da "Until Sunday, Sara."
        n "That's all. Sara stays in the stairwell a little longer, in case it isn't."
        sp "He didn't say a word about it. So why am I smiling at a fire extinguisher?"
    else:
        da "I pay people for this, and they send me plaques. Until Sunday, Sara."
        n "He hangs up. She eats the rest of the sandwich standing, for some reason."
    $ via_cg()
    $ ambiente(None)
    return


## --- Pausa pranzo · Jessica, e un messaggio di Jacob --------------------------------------------------------
## Jacob solo se in rubrica, percorso aperto e senza l'uscita del 31: rispondere a tono Jacob +1.

label ep3_d32_jessica:
    $ vai("strada", "The café opposite the newsroom — Lunch")
    $ ambiente("caffe")
    $ musica("redazione")
    $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Jessica at the window table showing Sara a paper napkin with a bus route drawn on it, Sara in a cream blouse and jeans, two plates between them", "images/cg/ep3/d32_g1_jessica.webp")
    je "I rang the charity shop."
    if fatto("ep3_d29_jessica_insieme"):
        je "You said together, so I waited until you'd sat down to tell you."
    elif fatto("ep3_d29_jessica_sola"):
        je "By myself, like you said. I wrote out what to say first. I even wrote «hello»."
    s "And?"
    je "They don't keep names. But the lady remembered the coffee rings. She says the man who bought it drives the number nine."
    s "A bus driver's got your {i}Anna Karenina{/i}."
    je "He reads it at the terminus, with the engine off. She's seen him."
    n "Jessica has drawn the route of the number nine on a napkin. She's put a small star at the end of it."
    if "ex" in contatti() and ep2_d31_appuntamento != "ex":
        call ep3_d32_jacob_messaggio
        ## Buchi CG 18/12: dopo il telefono si torna al tavolo del caffè, non al nero.
        $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Jessica at the window table showing Sara a paper napkin with a bus route drawn on it, Sara in a cream blouse and jeans, two plates between them", "images/cg/ep3/d32_g1_jessica.webp")
    je "Do you think he minds the coffee rings?"
    s "I think he's adding his own."
    $ via_cg()
    $ ambiente(None)
    return

label ep3_d32_jacob_messaggio:
    $ suono("telefono_vibra")
    n "Sara's phone buzzes against her plate. Jacob."
    ## T-071: le fototessere arrivano a pranzo, lo scambio nei due minuti dopo.
    $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D32_ORA_JACOB)
    $ chat_aperta = "ex"
    show screen telefono_chat("ex")
    $ msg("ex", "Found this in an old jacket. Third one along, you're telling me I blinked.", immagine="images/cg/ep3/d32_g2_fototessere.webp", premia_avvio=False)
    hide screen telefono_chat
    $ chat_aperta = None
    $ cg("A worn strip of four photo-booth pictures: Sara and Jacob in their twenties squashed into the booth, pulling faces, Sara wearing his hat", "images/cg/ep3/d32_g2_fototessere.webp")
    n "She was wearing his hat. She'd forgotten he ever owned a hat."
    menu:
        sp "I look so pleased with myself."
        "«You blinked in all four.»":
            $ segna("ep3_d32_jacob_risposta")
            $ interest("ex", 1, "Sara answered Jacob's old photo.")
            $ chat_aperta = "ex"
            show screen telefono_chat("ex")
            $ telefono_minuti_ora = giorno * 1440 + D32_ORA_JACOB + 1
            $ msg("sara", "You blinked in all four.", premia_avvio=False)
            $ telefono_minuti_ora = giorno * 1440 + D32_ORA_JACOB + 2
            $ msg("ex", "I was dazzled.", premia_avvio=False)
            hide screen telefono_chat
            $ chat_aperta = None
            $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Jessica at the window table showing Sara a paper napkin with a bus route drawn on it, Sara in a cream blouse and jeans, two plates between them", "images/cg/ep3/d32_g1_jessica.webp")
            je "Who's that?"
            s "Somebody who blinks."
        "Turn the phone over.":
            $ barbara_cg_turno("The café opposite the newsroom at lunchtime: Jessica at the window table showing Sara a paper napkin with a bus route drawn on it, Sara in a cream blouse and jeans, two plates between them", "images/cg/ep3/d32_g1_jessica.webp")
            n "She puts the phone face down next to the salt."
            je "Is it important?"
            s "It's old."
    return


## --- Rientro · Howard, il prossimo gradino ------------------------------------------------------------------
## Un solo incontro, niente faccende. Album (step 6) e pigiama (step 7, percorsi/howard_pigiama.rpy).

label ep3_d32_howard:
    if not percorso("howard").incontrato or percorso("howard").chiuso:
        return
    $ vai("pianerottolo", "The landing — Thursday, 5:45 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard at his half-open door on the landing, looking out hopefully in his cardigan", "images/cg/ep3/d32_howard_porta.webp")
    n "Howard's door is open before she reaches the top step."
    if fatto("howard_2_piu_spesso"):
        ho "You did say you'd come by more often. I've been trying not to count the days. It's one."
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
        sp "It's been a long day. It's only twenty steps."
        "Go in.":
            $ interest("howard", 2, "Sara came round on Thursday after work.")
            $ segna("ep3_d32_visita_howard")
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
        "«Not tonight, Howard.»" (rifiuto_howard=True):
            $ segna("ep3_d32_rifiuta_howard")
            s "Not tonight, Howard."
            ho "Another night, then. It'll keep. I keep."
    $ via_cg()
    $ ambiente(None)
    return


## --- Sera · la confidenza a Joanie ---------------------------------------------------------------------------
## La mancata intimità del 28. Di persona; al telefono dopo il bacio, dopo l'uscita con lei il 31 o con
## Interest Joanie sotto 12. ep3_d32_joanie_parla decide l'incontro del 33; nessun punteggio.

label ep3_d32_joanie_sera:
    $ _bacio = bool(fatto("ep3_d31_bacio_daniel"))
    $ _di_persona = not _bacio and ep2_d31_appuntamento != "amica" and valore_interest("amica") >= 12
    if _di_persona:
        $ segna("ep3_d32_joanie_di_persona")
        $ vai("casa", "Home — Thursday, 7:30 p.m.")
        $ musica("casa")
        $ cg("The living room in the evening lamplight: Sara at the front door in her dark brown belted coat with her bag on her shoulder, looking back with a small apologetic smile; Josh in the kitchen doorway with a tea towel over his shoulder and a wooden spoon in his hand", "images/cg/ep3/d32_n4_porta_joanie.webp")
        s "I'm going to Joanie's for an hour."
        if fatto("ep3_d32_darius_confronto"):
            c "Actually Joanie's?"
            n "He hears how it sounds as soon as it's out."
            s "Actually Joanie's. You can ring her."
            c "No. I don't want to be somebody who rings."
        else:
            c "Tell her Mark's still talking about the bowling. He's had it checked by an accountant."
        $ via_cg()
        $ vai("casa_joanie", "Joanie's flat — 8 p.m.")
        $ cg("Joanie's flat in the evening: Joanie and Sara on the sofa facing each other, Joanie in odd socks leaning in, all attention, Sara in a cream blouse and jeans with her hands round a glass", "images/cg/ep3/d32_i1_joanie_divano.webp")
        n "Joanie opens the door in odd socks, with a slice of toast in her mouth."
        ch "You've got your serious coat on. Come in. Sit."
    else:
        $ vai("camera", "Home — Thursday, 8 p.m.")
        $ musica("casa")
        $ cg("Sara sitting on the bed in the evening with the phone to her ear, the bedroom door closed, a line of kitchen light under it", "images/cg/ep3/d32_i2_telefono_letto.webp")
        n "Sara sits on the bed with the door closed. In the kitchen [nome_compagno] is washing up with the radio on."
        if _bacio:
            ch "Twice in one day. Is it him?"
            s "No. It's the other one."
        elif ep2_d31_appuntamento == "amica":
            ch "Missing me already?"
            if fatto("ep3_d31_secondo") == "amica":
                s "You said you wanted something real. I didn't need the week."
            else:
                s "You said more next week. I didn't need the week."
        else:
            ch "You're ringing. Like a person from the past. What's happened?"
    s "Can I tell you something, and you don't make a joke?"
    ch "I can make it a small one."
    s "On Sunday, [nome_compagno] and I started to... And he couldn't."
    ch "Couldn't tired, or couldn't couldn't?"
    s "Couldn't couldn't."
    if fatto("ep2_d28_intimita") == "delusa":
        s "I said «it's fine». You know the way. He went and made dinner."
    else:
        s "I told him it didn't matter. I was very good about it. I've been very good about it all week."
    if ep2_d28_motivo_josh == "busta":
        s "He's frightened for me. There's something at work. He can't get it out of his head."
    else:
        s "It's that meeting. Daniel reading the dwarf out loud. He shuts his eyes and Daniel's there."
        if _bacio:
            n "Neither of them says anything for a moment. Sara can hear Joanie not saying it."
            ch "Well. It's getting crowded in there."
            s "You said a small one."
    ch "And you? After?"
    s "I stayed where I was for a bit."
    ch "On your own?"
    s "...On my own."
    n "Joanie breathes out. When she speaks again her voice has gone warm and a little quick."
    ch "Good. No, really. Good. You shouldn't have to wait for anybody."
    ch "Let me talk to him."
    s "Absolutely not."
    ch "I won't say you said. I'll buy him a drink tomorrow and ask how he is. Who does he tell things to? Mark? Mark thinks sadness is when you're hungry."
    menu:
        sp "He'd hate it. He might also need it."
        "«Okay. Talk to him.»":
            $ segna("ep3_d32_joanie_parla")
            s "Okay. Talk to him. Gently."
            ch "I'm always gentle. I'm a duvet."
            s "You're going to tell him off."
            ch "A bit. Like a duvet with opinions."
        "«Leave it. It's ours to sort out.»":
            s "Leave it, Joanie. It's ours to sort out."
            ch "Fine. Then sort it out. And if you can't sort it out, go round it."
            s "Go round it?"
            ch "I'm just saying there's a lot of road."
    $ via_cg()
    if _di_persona:
        $ vai("strada", "On the way home — 9 p.m.")
        $ cg("A quiet street at nine in the evening, wet pavement under the lamps: Sara walking home with her hands in the pockets of her dark brown belted coat, shoulders loosened, a faint smile, glancing back once as if she had left something behind", "images/cg/ep3/d32_n5_ritorno.webp")
        n "She walks home with her hands in her pockets. She feels lighter, and slightly as if she'd left something behind on Joanie's sofa."
    else:
        $ cg("Sara sitting on the edge of the bed in her cream blouse and jeans, phone face down on the covers, both hands smoothing her cheeks and mouth into a neutral face with her eyes closed, a line of kitchen light under the door", "images/cg/ep3/d32_n6_faccia.webp")
        n "She hangs up. In the kitchen the radio goes off, and she puts her face straight before he comes in."
    $ via_cg()
    return


## --- Notte · la bacheca (solo con inchiesta attiva) ------------------------------------------------------------
## Solo la scena, con gli indizi posseduti; l'interfaccia è un lotto a parte.

label ep3_d32_bacheca:
    $ vai("casa", "Home — Sara's study, Thursday night")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("Sara's study at night, the door shut: the hidden inner side of the door with a few scraps of paper pinned to it, Sara standing in front of it with a pin between her lips", "images/cg/ep3/d32_l1_bacheca.webp")
    n "While [nome_compagno] is in the shower, Sara shuts the study door and looks at the back of it. When the door's open, nobody ever sees that side."
    n "She starts with the paragraph from page nineteen. Four lines. She pins it at eye level."
    if fatto("ep2_d23_nadia_luogo_ritrovamento"):
        n "A street corner, drawn from memory, with a lamppost."
    if fatto("ep2_d22_targa"):
        n "Half a number plate, on the back of a supermarket receipt."
    if fatto("inchiesta_vecchio_caso"):
        n "Another paragraph, yellow, years older. The same corner."
    if fatto("inchiesta_dawn_cliente"):
        n "{i}One client. Rich.{/i} In Dawn's words."
    if fatto("inchiesta_albergo_dettaglio"):
        n "A bottle, a year, a banknote she's folded in four herself to see how it looks."
    if fatto("inchiesta_enoteca_fermata"):
        n "The address of a boathouse."
    if fatto("inchiesta_ricevimento_foto"):
        n "A copy of the ninth photograph. Forty-one names."
    n "Last, on its own, the sentence from the envelope, copied out by hand. She doesn't pin it close to anything. She doesn't know yet what it's close to."
    if fatto("ep2_d28_josh_chiede_smettere"):
        sp "He asked me to let it go. I never said I would. I noticed that he noticed."
    n "The shower stops. She opens the door, and the whole thing turns to the wall."
    $ segna("inchiesta_bacheca")
    $ via_cg()
    return


## --- Notte · Josh e il ricevimento, poi il telefono ---------------------------------------------------------------

label ep3_d32_josh_ricevimento:
    $ vai("camera", "Home — Thursday night")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The bedroom at night: Josh standing at the open wardrobe with a tie in his hand, his back half turned, Sara watching him from the bed", "images/cg/ep3/d32_m1_cravatta.webp")
    s "Magnus rang. We're going to a party on Sunday. For Richard Greene."
    c "Sunday's my parents'."
    s "After. From five."
    c "Richard Greene. Will there be tiny food?"
    s "The tiniest."
    c "Do I need the tie?"
    s "You need the tie."
    n "He goes to look for it, pleased, and then stops with his hand on the wardrobe door."
    c "Will Daniel be there?"
    if fatto("ep3_d32_daniel_brindisi"):
        sp "He's giving the toast. I fixed it for him."
    s "I should think so. It's that kind of room."
    c "Right. Yeah. No, of course."
    n "He finds the tie almost at once. He goes on looking for a while anyway."
    $ via_cg()
    return

label ep3_d32_telefono:
    $ vai("camera", "Home — Thursday night")
    $ musica("notte")
    $ cg("Sara in bed in her sage green top, propped on the pillow under the bedside lamp, reading her phone", "images/cg/ep3/d29_i3_telefono.webp")
    pause 1.5
    $ via_cg()
    call telefono_minuti_sessione(22 * 60 + 30, 23 * 60 + 30, "Go to sleep")
    return
