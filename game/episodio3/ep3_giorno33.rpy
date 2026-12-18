## Venerdì 33 · «Blowing Smoke». Scheda: docs/narrative/giorno33-scheda-2026-12-11.md (Q&A e battute, Jody 11/12/2026).
## Colazione, inchiesta (il registro degli ospiti) o speciale su Greene, terrazzino e primo fumo in faccia, Barbara
## (finestra del contratto, convocazione o Gattina), Joanie al bar, palestra obbligatoria. La sera, solo con
## ep3_d32_joanie_parla, Josh esce con Joanie: romanzo o Jacob. Nessuna apparizione fisica di Howard.
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini. Dalla console: jump debug_d33

## Pause vissute sul terrazzino: il 2 e il 19 sono di tutte le partite, anche dei salvataggi vecchi.
default pause_terrazzino = 2
## Ramo segreto di Barbara (Jody, 11/12): mai mostrato al giocatore.
default bimbo = 0


label ep3_d33:
    $ episodio = 3
    call nuovo_giorno(33, "Blowing Smoke")
    $ fascia_corrente = FASCE.index("mattina")
    call ep3_d33_colazione
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d33_dopo_inchiesta
    else:
        call ep3_d33_speciale

    $ fascia_corrente = FASCE.index("lavoro")
    call ep3_d33_terrazzino
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d33_dopo_convocazione
        call barbara_gattina from ep3_d33_dopo_gattina
    elif fatto("ep3_d33_fumo"):
        call ep3_d33_barbara
    call barbara_fine_turno from ep3_d33_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d33_joanie
    call ep3_d33_palestra
    if fatto("ep3_d32_joanie_parla"):
        call ep3_d33_josh_esce
    else:
        call ep3_d33_josh_casa

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d33_notte
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Colazione ------------------------------------------------------------------------------------

label ep3_d33_colazione:
    $ vai("casa", "Home — Friday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Breakfast in the kitchen: Josh in his grey sweatshirt at the table with a half-eaten slice of toast, chewing and looking worried; Sara in her dressing gown with a mug in both hands, watching him with a fond smile", "images/cg/ep3/d33_n1_colazione.webp")
    if fatto("ep3_d32_joanie_parla"):
        c "Joanie's asked me for a drink tonight. Just me."
        s "That's nice."
        c "Is it? What have I done?"
        s "You haven't done anything. She likes you."
        n "He thinks about it all the way through a slice of toast. [nome_compagno] can look worried while chewing. It's one of the first things she loved about him."
    else:
        c "Tonight I'm doing the thing with the chickpeas."
        s "The good thing, or the thing from October?"
        c "The good thing. I've found out what went wrong in October. It was me."
    $ via_cg()
    return


## --- Mattina · lo speciale (senza inchiesta) --------------------------------------------------------
## L'assistente è Whittaker, ma non si presenta e Sara non lo sa.

label ep3_d33_speciale:
    $ vai("redazione", "The newsroom — Friday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ cg("Sara at her newsroom desk in a pale blouse, the beige desk phone against her ear and a pen held still above an empty notebook, listening with a small frown as if she has just noticed something", "images/cg/ep3/d33_n2_greene_telefono.webp")
    n "Sara still hasn't typed {i}a modest neighbourhood{/i}. She rings Richard Greene's office instead."
    s "I only need the name of the street. Where he grew up."
    "Assistant" "What a thoughtful question. May I ask who else has asked it?"
    s "I don't think anybody has."
    "Assistant" "No. Mr Greene would much rather you wrote about what he's put up than about what's been pulled down."
    n "He has a lovely voice. He thanks her twice. It's only when she's put the phone down that she notices he never said no."
    $ via_cg()
    return


## --- Il terrazzino ------------------------------------------------------------------------------------
## Riusa le CG dei giorni 2 e 19 (stesso abito). Il fumo in faccia guarda la Corruption all'arrivo.

label ep3_d33_terrazzino:
    $ vai("redazione", "The newsroom — 10:45 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    n "Jessica taps on the glass of the fire door with one pink nail and points at the sky, as if she'd arranged it."
    menu:
        sp "Ten minutes. The page isn't going anywhere."
        "Go out with them.":
            pass
        "Stay at your desk.":
            n "Sara holds up her pen. Jessica makes a sad face against the glass and leaves a small round mark of breath on it."
            return
    $ pause_terrazzino += 1
    $ segna("ep3_d33_pausa")
    ## Soglia letta all'arrivo, prima dell'eventuale sigaretta segreta.
    $ _fumo_pronto = sara_corruption > 50 and bimbo == 0
    $ vai("redazione", "The back terrace — 10:45 a.m.")
    $ ambiente(None)
    $ cg("A small back terrace: Jessica and Roberta lean on the railing, smoking; Sara stops in the doorway", "images/cg/ep1/d2_19_terrazzino.webp")
    je "The number nine goes right past my stop. I've been letting it go past. I want to have the right shoes on."
    s "For a bus?"
    je "For the {i}driver{/i}, Sara."
    ro "She's changed her shoes twice since Wednesday."
    if fatto("sara_fuma"):
        n "Jessica doesn't offer any more. She just tilts the packet, and Sara takes one."
        ro "Three's nicer than two. I always said."
    else:
        $ via_cg()
        ## La CG serve alla scelta segreta: l'area invisibile è misurata su questa immagine.
        $ cg("Close-up of Sara in the doorway, Jessica's pink-nailed hand holding out a lit cigarette towards her", "images/cg/ep1/d2_22_sara_rifiuta.webp")
        n "Jessica holds out the cigarette between two fingers, the way you'd offer somebody the end of a secret."
        menu:
            sp "She always asks. She never seems to mind the answer."
            "«No, thanks. I don't smoke.»":
                je "I know. I just like asking."
            "«You'll have to stop asking one day.»":
                je "Will I? Or will you stop saying no?"
            "(secret)" (segreto=(0.0, 0.47, 0.30, 0.53)):
                call ep1_d2_segreto_fumo from ep3_d33_segreto_fumo
    $ via_cg()
    $ cg("Jessica and Roberta side by side at the terrace railing, smoking in exactly the same pose, Sara beside them", "images/cg/ep2/d19_04_terrazzino.webp")
    if sara_stagista:
        je "Does she do the thing with you? Where she takes her glasses off and doesn't say anything?"
        if barbara_missioni_completate:
            s "She did it last time. I told her about a dream I'd had when I was nine."
        else:
            s "She hasn't asked me for anything yet."
            ro "She will. She's deciding. It's nice, being decided about."
        ro "It's the quiet that gets you. You'd tell her anything, to be kept in it."
    if _fumo_pronto:
        call ep3_d33_fumo_in_faccia
    n "Jessica puts the end out and takes them both by the elbow. Sara goes in smelling of it. Nobody at the desks looks up."
    $ via_cg()
    return

## Primo episodio del fumo in faccia (Roberta). Video consegnato l'11/12;
## il filmato parte prima della CG di chiusura (V1).
label ep3_d33_fumo_in_faccia:
    n "Roberta turns to say something. First she takes a long, slow drag, and holds it."
    $ via_cg()
    $ filmato("images/video/ep3/d33_fumo_roberta.webm", stop_music=False)
    $ cg("Close two-shot on the back terrace: Roberta, glasses and ponytail, blowing a full plume of smoke through puckered lips straight into Sara's face; Sara in a pale blouse, blinking, brows knit, lips parted, bewildered", "images/cg/ep3/d33_v1_fumo.webp")
    $ bimbo = max(bimbo, 1)
    $ segna("ep3_d33_fumo")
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
        ro "You should go up and ask her, you know. Barbara. Don't wait for her to ask you."
        s "Ask her what?"
        ro "She likes a girl who knocks."
    return


## --- Barbara · la finestra per chi non è stagista ------------------------------------------------------
## Solo dopo il fumo in faccia. Stessi effetti del contratto del 17 e del 30.

label ep3_d33_barbara:
    $ vai("redazione", "The newsroom — 11:30 a.m.")
    $ ambiente("redazione")
    menu:
        sp "It's one flight of stairs. I could just knock."
        "Go up and knock.":
            pass
        "Go back to your desk.":
            sp "One flight of stairs. It'll still be one flight on Monday."
            return
    $ vai("redazione", "Barbara's office — 11:30 a.m.")
    $ ambiente(None)
    $ musica("barbara")
    $ cg("Barbara at her desk taking off her glasses, looking up with interest at Sara, who stands in front of the desk in a pale blouse and grey trousers", "images/cg/ep3/d33_b1_bussa.webp")
    ba "I didn't call you."
    if fatto("ep3_d30_contratto_rifiutato"):
        s "No. You said the drawer doesn't lock."
    else:
        s "I know. I thought I'd ask you something."
    n "Barbara takes off her glasses. She breathes in, very slightly, and looks at Sara's hair."
    ba "You've been on the terrace."
    ## Chi fuma non può dire «Only standing there.»
    if fatto("sara_fuma"):
        s "Is it that obvious?"
    else:
        s "Only standing there."
    ba "That's how it starts. Sit down."
    n "The sheet of paper is already on the desk by the time Sara has found the chair."
    ba "You keep your desk and your byline. Some days I'll call you up here, and you'll do what I ask. When you don't want to, you say no, and I'll believe you."
    menu:
        sp "I'm the one who knocked."
        "Sign it." (acceleratore=True):
            $ corruption(10, "Sara signed Barbara's special internship contract.")
            $ interest("capa", 10, "Sara signed Barbara's special internship contract.")
            $ sara_stagista = True
            $ tappa("capa", 2)
            $ segna("ep3_d33_contratto_firmato")
            ba "There. And nobody pushed."
        "«I only wanted to know it was still there.»":
            $ segna("ep3_d33_contratto_rifiutato")
            ba "It's paper, darling. It'll keep. I'm less sure about you."
    $ via_cg()
    $ musica(None)
    return


## --- Tardo pomeriggio · Joanie e l'uomo del secondo piano -------------------------------------------------
## Raccontare di Howard Joanie +1; tacere nessun effetto.

label ep3_d33_joanie:
    $ vai("strada", "A bar near the gym — 5:15 p.m.")
    $ ambiente("caffe")
    $ musica("casa")
    $ cg("A pavement café table in late afternoon light: Joanie leaning over two lemonades with a story to tell, Sara in a pale blouse and grey trousers with her gym bag at her feet, laughing", "images/cg/ep3/d33_c1_limonate.webp")
    n "Joanie's at a table outside, with two lemonades and the face she has when she's been saving something up."
    ch "I've got an admirer. Second floor, seventy if he's a day. He's started being on the stairs."
    s "Being on them?"
    ch "I come home, he's polishing the banister. I go out, he's polishing the banister. It's the shiniest banister in the world."
    ch "Yesterday he told me I had the ankles of a dancer. I had wellies on."
    n "Sara laughs. Then she stops, because she's thought of a green door."
    menu:
        sp "Somebody who's always just opening the door. I know somebody like that."
        "Tell her about Howard.":
            $ segna("ep3_d33_joanie_sa_howard")
            $ interest("amica", 1, "Sara told Joanie about Howard.")
            s "I've got one of those. Next door. He's always on the landing when I come up."
            ch "Howard? Cardigan Howard?"
            if complesso_crocerossina:
                s "It isn't like yours. Howard's just on his own. Somebody has to look in on him."
                ch "I didn't say anything. You went straight to his defence. I only said cardigan."
            else:
                s "He's lonely. Mostly he's lonely. Sometimes I think he's listening for my feet."
            $ via_cg()
            $ cg("The café table in late afternoon light: Joanie with her chin on her hand, leaning in and studying Sara with her lemonade forgotten; Sara in a pale blouse looking away at the street with a small guilty, wondering look", "images/cg/ep3/d33_n3_joanie_howard.webp")
            n "Joanie's chin has come down onto her hand. Her lemonade isn't getting any of her attention."
            ch "And when he looks at you. Do you mind?"
            s "Jo. He's sixty-four."
            ch "That isn't what I asked."
        "Keep it to yourself.":
            s "Maybe he just likes banisters."
            ch "Nobody likes banisters that much. What? You went somewhere."
            s "No. I was thinking about wellies."
    if fatto("ep3_d32_joanie_parla"):
        ch "Right. I've got your man at eight. Any last words?"
        s "Be kind."
        ch "Duvet. I told you."
    $ via_cg()
    $ ambiente(None)
    return


## --- Palestra obbligatoria ----------------------------------------------------------------------------------
## La nuova iscritta per tutte, poi il modulo: una sola sessione.

label ep3_d33_palestra:
    $ vai("palestra", "The gym — Friday, 6 p.m.")
    $ ambiente("palestra")
    $ musica("palestra")
    call palestra_nuova_iscritta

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
    else:
        call palestra_allenamento_generico
    $ ambiente(None)
    return


## --- Sera · Josh a casa ---------------------------------------------------------------------------------------

label ep3_d33_josh_casa:
    $ vai("casa", "Home — Friday, 8 p.m.")
    $ musica("casa")
    n "The thing with the chickpeas is the good thing. [nome_compagno] has two helpings to prove it, and then he falls asleep in front of a programme about canals."
    call ep3_d33_romanzo
    return


## --- Sera · Josh esce con Joanie, e Jacob scrive ------------------------------------------------------------------

label ep3_d33_josh_esce:
    $ vai("casa", "Home — Friday, 7:45 p.m.")
    $ musica("casa")
    $ cg("Josh on the landing outside the open wooden front door in a neatly ironed shirt, uneasy, hands at his sides; Sara leaning on the door frame", "images/cg/ep3/d33_e1_josh_esce.webp")
    n "[nome_compagno] has put on the shirt he wears to the dentist."
    c "Do I look like somebody who's about to be told something?"
    s "You look lovely. Go on."
    $ via_cg()
    $ cg("The hall just inside the closed front door: Sara alone with her back against the door and her arms loosely folded, in a pale blouse and grey trousers, looking into the quiet lamplit living room with two mugs on the table", "images/cg/ep3/d33_n4_porta_chiusa.webp")
    n "The door closes. It isn't Wednesday. The flat doesn't know what to do with itself."
    $ via_cg()
    $ segna("ep3_d33_joanie_josh")
    if "ex" in contatti() and jacob_incontri < 3:
        $ suono("telefono_vibra")
        ## T-072: i messaggi di Jacob hanno l'ora della scena; la risposta di Sara qualche minuto dopo.
        $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D33_ORA_JACOB)
        $ chat_aperta = "ex"
        show screen telefono_chat("ex")
        $ msg("ex", "Friday's my best night of the week.", premia_avvio=False)
        $ msg("ex", "I've just shut it. Come and see what that looks like.", premia_avvio=False)
        if jacob_incontri == 2:
            $ telefono_minuti_ora = giorno * 1440 + D33_ORA_JACOB + 1
            $ msg("ex", "Bring a coat. I want to show you something, and it isn't here.", premia_avvio=False)
        hide screen telefono_chat
        $ chat_aperta = None
        menu:
            sp "He's just turned away everyone in town. I've got a chapter open."
            "Go.":
                call ep3_d33_jacob
                return
            "Write.":
                $ chat_aperta = "ex"
                show screen telefono_chat("ex")
                $ telefono_minuti_ora = giorno * 1440 + D33_ORA_JACOB + 3
                $ msg("sara", "Open it again. I'm working.", premia_avvio=False)
                $ telefono_minuti_ora = giorno * 1440 + D33_ORA_JACOB + 4
                $ msg("ex", "Now I'm jealous of a book.", premia_avvio=False)
                hide screen telefono_chat
                $ chat_aperta = None
    call ep3_d33_romanzo
    return


label ep3_d33_romanzo:
    $ vai("casa", "Home — Friday evening")
    $ musica("notte")
    $ cg("Sara at the kitchen table in the lamplight with the laptop open and a pencil behind her ear", "images/cg/ep3/d31_f1_romanzo.webp")
    n "She gives the woman in the book a best friend. She hadn't planned to. The friend comes in without knocking and sits on the bed."
    sp "What does she want? She's so helpful. Nobody's that helpful."
    n "Sara writes a whole page before she lets the friend answer. Then she lets her lie."
    $ segna("ep3_d33_romanzo")
    $ confidence(1, "Sara spent Friday night writing.")
    $ via_cg()
    return


## Il prossimo incontro non ancora vissuto. Come il mercoledì: Corruption +1 e segreto; niente Howard né Mark.
label ep3_d33_jacob:
    $ segna("ep3_d33_uscita_jacob")
    $ corruption(1, "Sara went out on Friday and kept it to herself.")
    $ segreto("ep3_d33_uscita", "Friday: out with Jacob while {} was with Joanie.".format(nome_compagno), sospetto=0)
    if jacob_incontri == 0:
        n "Sara changes out of her work clothes and puts on the olive wrap dress before she goes. She takes her coat from the hook by the door."
    elif jacob_incontri == 1:
        n "Sara changes out of her work clothes and into a burgundy jumper and dark jeans. She takes her coat from the hook by the door."
    if jacob_incontri == 0:
        call jacob_incontro_1 from ep3_d33_jacob_1
        if _return:
            call ep2_d24_tardi("ex") from ep3_d33_tardi_1
            call jacob_incontro_1_saluto from ep3_d33_saluto_1
    elif jacob_incontri == 1:
        call jacob_incontro_2 from ep3_d33_jacob_2
        call ep2_d24_tardi("ex") from ep3_d33_tardi_2
        call jacob_incontro_2_saluto from ep3_d33_saluto_2
    else:
        call jacob_incontro_3 from ep3_d33_jacob_3
        ## Sul muretto il bicchiere contato di ep2_d24_tardi non avrebbe senso.
        menu:
            sp "It's nearly eleven. If I go now I'm home before him."
            "«Five more minutes.»":
                $ segna("ep3_d33_tardi")
                $ interest("ex", 1, "Sara stayed a little longer.")
            "«I should get back.»":
                pass
    return


## --- Notte ---------------------------------------------------------------------------------------------------------
## Dopo l'incontro Josh–Joanie: il messaggio enigmatico e il flag nascosto del futuro ramo di Paul.

label ep3_d33_notte:
    $ vai("camera", "Home — Friday night")
    $ ambiente(None)
    $ musica("notte")
    if fatto("ep3_d33_joanie_josh"):
        if fatto("ep3_d33_tardi"):
            $ cg("The bedroom late at night under the bedside lamp: Josh in his light blue ironed shirt sitting on the edge of the bed, turning towards the door; Sara in the doorway in her buttoned dark coat, bag still on her shoulder, caught", "images/cg/ep3/d33_n6_tardi.webp")
            $ suspicion(2, "Sara came home after him.")
            c "Hey. I thought you were writing."
            s "I was. I went for a walk. I couldn't get a sentence to end."
            c "Did it?"
            s "Sort of."
        elif fatto("ep3_d33_uscita_jacob"):
            n "She's in her pyjamas with a book open on her chest when the key turns. She's on page one. It's the third time this month she's been on page one."
        $ cg("The bedroom late at night under the bedside lamp: Josh in a plain white undershirt hanging the light blue ironed shirt on the wardrobe door, humming; Sara sitting on the bed in her sage green top with an open book on her chest, one eyebrow raised", "images/cg/ep3/d33_n5_josh_canta.webp")
        s "How was it?"
        c "Good. Yeah. It was good, actually."
        n "She waits for the rest. He hangs his shirt up, which he never does, and he's humming."
        c "She's a good friend."
        $ cg("The bedroom late at night under the bedside lamp: Josh asleep on his back, smiling slightly; Sara sitting up beside him in her sage green top, frowning at her phone", "images/cg/ep3/d33_f1_messaggio.webp")
        n "Her phone lights up on the bedside table."
        $ segna("paul_abilitato")
        $ suono("telefono_vibra")
        ## T-072: il messaggio di Joanie arriva poco prima della sessione.
        $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + (D33_ORA_JOANIE_TARDI if fatto("ep3_d33_uscita_jacob") else D33_ORA_JOANIE))
        $ chat_aperta = "amica"
        show screen telefono_chat("amica")
        $ msg("amica", "All sorted. I did it. Don't ask x", premia_avvio=False)
        hide screen telefono_chat
        $ chat_aperta = None
        sp "Did what?"
        n "She types it. She looks at it, and deletes it. On the other side of the bed [nome_compagno] is already asleep, with nothing at all between his eyebrows."
        $ via_cg()
        if fatto("ep3_d33_uscita_jacob"):
            call telefono_minuti_sessione(23 * 60 + 45, 24 * 60 + 15, "Go to sleep") from ep3_d33_telefono_tardi
        else:
            call telefono_minuti_sessione(22 * 60 + 30, 23 * 60 + 30, "Go to sleep") from ep3_d33_telefono_scrittura
    else:
        $ cg("Sara in bed in her sage green top, propped on the pillow under the bedside lamp, reading her phone", "images/cg/ep3/d29_i3_telefono.webp")
        pause 1.5
        $ via_cg()
        call telefono_minuti_sessione(22 * 60 + 30, 23 * 60 + 30, "Go to sleep") from ep3_d33_telefono_casa
    return
