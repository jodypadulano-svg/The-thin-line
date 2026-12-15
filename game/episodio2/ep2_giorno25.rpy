## Giorno 25 · giovedì · «Pair Work». Scheda: docs/narrative/giorno25-scheda-2026-12-01.md (approvata da Jody il 01/12).
## Colazione, redazione (Barbara, inchiesta a tre rami), Daniel con un'altra donna (pranzo), Hugo in banca,
## palestra facoltativa (Simon aiuta un signore, progressi a 8 sessioni, primo allenamento in coppia a
## 8 sessioni e Simon 25, Simon e Joanie dopo la chiusura), cena con Josh, telefono 22:30-23:00.
## Effetti approvati: Hugo, «Tell him it's stiff.» Confidence +1; «Sit and write.» → «Yes, Hugo.» (A6) Hugo +2;
## chiusura Hugo +1. Allenamento in coppia accettato Simon +2. Cena, «Tell him it went well.» Josh +1.
## Nessun effetto per Daniel e per Simon e Joanie (Jody, 28/11). Niente faccende di Howard: c'è Hugo.

image bg banca = Solid("#232a2a")

label ep2_d25:
    call nuovo_giorno(25, "Pair Work")
    $ palestra_allinea()
    $ fascia_corrente = FASCE.index("mattina")
    call ep2_d25_colazione

    $ fascia_corrente = FASCE.index("lavoro")
    call ep2_d25_redazione
    call barbara_convocazione
    if fatto("ep2_d22_inchiesta_accettata"):
        call inchiesta_sessione
    else:
        call ep2_d25_lavoro_ordinario
        call redazione_evento_ordinario
        $ via_cg()

    $ fascia_corrente = FASCE.index("pranzo")
    call ep2_d25_daniel
    $ fascia_corrente = FASCE.index("lavoro")
    call ep2_d25_telefonata_hugo
    call barbara_fine_turno from ep2_d25_dopo_fine_turno_barbara
    call ep2_d25_hugo

    $ fascia_corrente = FASCE.index("sera")
    call ep2_d25_dopo_hugo
    if _return:
        call ep2_d25_palestra
    call ep2_d25_cena
    if fatto("ep2_d25_hugo_scrive_a_casa"):
        n "At nine forty-eight, Sara sends Hugo the finished speech. She's kept the line about the man humming when the queue gets long."
        n "{i}Here’s the finished version. Give them a second after the line about the humming.{/i}"
        $ segna("ep2_d25_hugo_discorso_inviato")

    $ fascia_corrente = FASCE.index("notte")
    call ep2_d25_notte
    $ via_cg()
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    scene bg nero with fade
    return


## --- Mattina · colazione (raccordo col 24, senza scelte) -----------------------------------

label ep2_d25_colazione:
    $ vai("casa", "Home — Thursday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Josh at the kitchen counter in the morning, sliding a mug of coffee across to Sara, who is still in her dressing gown", "images/cg/ep2/d25_a1_colazione.webp")
    if fatto("ep2_d24_tardi"):
        n "[nome_compagno] is quieter than usual. He still makes her coffee. He still puts the mug by her hand, handle turned her way."
        c "Mark says the dwarf can come back next week. If I bring better biscuits."
    elif fatto("ep2_d24_romanzo"):
        ## N-223: la prima pagina Josh l'ha già sentita il 24 sera; ora chiede la seconda.
        c "Will you read me the second one tonight? I've been thinking about the first all the way to the kettle."
        s "If you're very quiet."
        c "I'm always very quiet."
    else:
        c "Mark says the dwarf can come back next week. If I bring better biscuits."
    s "Bring the ones with the chocolate on one side."
    c "Those are the expensive ones."
    s "That's how he'll know you mean it."
    $ via_cg()
    return


## --- Redazione · mattina ---------------------------------------------------------------------

label ep2_d25_redazione:
    $ vai("redazione", "The newsroom — Thursday, 9 a.m.")
    $ musica("redazione")
    $ ambiente("redazione")
    ## Variante con la camicetta aperta per chi il 22 ha scelto la scollatura (Barbara).
    if fatto("ep2_d22_scollatura_domani"):
        $ cg("Sara at her newsroom desk on Thursday morning, blouse open at the neck, a pencil in her hair and the proofs already spread out", "images/cg/ep2/d25_a2_redazione_scollatura.webp")
    else:
        $ cg("Sara at her newsroom desk on Thursday morning, a pencil in her hair and the proofs already spread out", "images/cg/ep2/d25_a2_redazione.webp")
    n "Thursday is proof day. Everything that will be wrong on Friday is still fixable on Thursday, if somebody finds it."
    if fatto("inchiesta_altra_vittima"):
        sp "Second girl they found here. Years back. Before the new lamps."
        n "Len's voice has been in her head since yesterday, with the price of tea in it."
    $ via_cg()
    return

label ep2_d25_lavoro_ordinario:
    $ vai("redazione", "The newsroom — Thursday morning")
    $ musica("redazione")
    $ cg("Close-up of Sara's pencil correcting the same misspelt street name in three places on a proof", "images/cg/ep2/d25_a3_lavoro.webp")
    n "Someone has spelt the high street three different ways in one article. Sara picks the one on the street sign and makes the other two agree with it."
    ro "Did you just correct the council?"
    s "Only twice."
    $ via_cg()
    return


## --- Pranzo · Daniel con un'altra donna (calendario 22–35; approvato in breve il 01/12) ------
## Nessuna scelta né numero. Curiosità, non gelosia imposta. Identità della donna non rivelata.

label ep2_d25_daniel:
    $ vai("strada", "The café opposite the newsroom — Lunch")
    $ ambiente("caffe")
    $ musica(None)
    $ cg("From inside the café window: across the street Daniel holds the rear door of a dark car open for an elegant woman in a camel coat, his hand lightly at her back; Sara's sandwich and reflection in the foreground glass", "images/cg/ep2/d25_c1_daniel_donna.webp")
    n "Sara is waiting for her sandwich when a dark car pulls up across the street. Daniel gets out first."
    n "He goes round and opens the other door. A woman in a camel coat steps out of it as if pavements were invented for her. His hand rests at her back for exactly as long as it takes her to find her footing."
    n "He doesn't look at the café. He doesn't look anywhere but at her."
    if ep2_d24_appuntamento == "daniel":
        sp "Last night I was the one he couldn't stop looking at."
        sp "I'd like to know who she is. That's all. I'd just like to know."
    elif valore_interest("daniel") >= 20:
        sp "Who is she? A client. A wife. A sister, with a coat like that?"
        sp "It's none of my business. I'd still like to know."
    else:
        sp "Of course he has someone like that. People like Daniel always have someone like that."
    n "By the time the sandwich arrives, the car has gone. Sara eats it at the counter, facing the wrong way."
    $ via_cg()
    $ ambiente(None)
    return


## --- Pomeriggio · la telefonata di Hugo ------------------------------------------------------
## Hugo è direttore di filiale di una banca (Jody, 01/12). Il discorso è per il pensionamento di un collega.

label ep2_d25_telefonata_hugo:
    $ vai("redazione", "The newsroom — Thursday, 3 p.m.")
    $ musica("redazione")
    $ ambiente("redazione")
    $ barbara_cg_turno("Sara at her desk with the newsroom phone to her ear, surprised, pencil stopped over the proofs", "images/cg/ep2/d25_d1_telefonata.webp")
    n "The desk phone rings. Nobody rings the desk phone except people who want to complain about the crossword."
    s "Newsroom, Sara Collins."
    hugo "Sara. Hugo."
    n "She sits up straighter without meaning to."
    hugo "You write for a living. I need twenty minutes of that. A man who's worked for me thirty-one years is retiring, and tomorrow night I have to say something about him in front of people who matter."
    hugo "The bank, half past five. Ask for my office."
    s "I can do half past five."
    hugo "Good."
    n "He hangs up. He didn't ask whether she could. He was right, which is somehow worse."
    $ via_cg()
    return


## --- Dopo il lavoro · l'ufficio di Hugo in banca ---------------------------------------------
## Regola A6: all'ordine perentorio, se il giocatore obbedisce Sara esegue e dice «Yes, Hugo.».
## Nessuna Corruption, nessun contatto fisico: Hugo resta sottotraccia.

label ep2_d25_hugo:
    $ vai("banca", "The bank — Manager's office, 5:30 p.m.")
    $ ambiente(None)
    $ musica("stranezza")
    $ cg("Wide view of a bank manager's office after hours: dark wood desk, tall window, framed certificates; Hugo standing behind the desk in shirt sleeves and tie, a few typed sheets in his hand, Sara just inside the door with her bag", "images/cg/ep2/d25_e1_ufficio.webp")
    n "The staff have gone home. The office is all dark wood and certificates, and very quiet, as if the money were sleeping somewhere close by."
    hugo "Sit. I'll read it to you. Tell me what's wrong with it."
    n "He reads standing up. Thirty-one years. Four branch moves. Two mergers. A reduction in processing errors of eleven per cent. He reads the percentage twice."
    hugo "Well?"
    $ via_cg()
    $ cg("Close-up of Sara in the visitor's chair, the typed speech on her knee, choosing her words while Hugo waits out of focus behind the desk", "images/cg/ep2/d25_e2_sara_legge.webp")
    sp "There isn't one word about the man. Not what he's like, not why anyone will miss him."
    menu:
        sp "He asked what's wrong with it. He might even mean it."
        "Tell him it's stiff.":
            $ confidence(1, "Sara told Hugo his speech was stiff.")
            s "It's stiff. It's a list. It tells them what he did, not who he was while he did it. Nobody's going to cry about eleven per cent."
            n "Hugo looks at her and doesn't look away. Neither does Sara, though her neck has gone hot."
            hugo "Fix it, then."
        "Polish it without changing it.":
            s "It's very clear. I'd change a few words. Maybe move the mergers further down."
            hugo "A few words. Is that what you'd do if it were yours?"
            n "It isn't a question, quite. Sara looks at the page so she doesn't have to answer it."
    $ via_cg()
    $ cg("Hugo pulling out his own leather chair behind the desk and pointing at it, the typed sheets and a fountain pen laid out on the blotter, Sara looking up at him from the visitor's chair", "images/cg/ep2/d25_e3_ordine.webp")
    hugo "Sit at my desk. Write it. I'll tell you when it's right."
    menu:
        sp "His chair. His desk. His pen."
        "Sit and write.":
            if fatto("ep2_d22_scollatura_domani"):
                $ cg("Sara sitting very straight in Hugo's leather chair at his desk, blouse open at the neck, his fountain pen in her hand, Hugo standing behind her looking down at the page", "images/cg/ep2/d25_e4_sara_scrive_scollatura.webp")
            else:
                $ cg("Sara sitting very straight in Hugo's leather chair at his desk, his fountain pen in her hand, Hugo standing behind her looking down at the page", "images/cg/ep2/d25_e4_sara_scrive.webp")
            n "Sara puts her bag down at once, goes round the desk and sits exactly where he pointed. The chair is still warm."
            s "Yes, Hugo."
            $ interest_hugo += 2
            $ segna("ep2_d25_hugo_obbedito")
            n "She uncaps his pen and writes. He stands behind her and doesn't say a word, and somehow that makes her write faster, and better."
            n "She hadn't expected to like it. Being told. Doing it well while he watched."
        "I'll send it to you tonight.":
            $ segna("ep2_d25_hugo_scrive_a_casa")
            s "I write better at home. I'll send it to you tonight."
            hugo "Tonight, then. Before ten."
            n "He says it the way other people sign things. Sara writes the first two lines on her knee while he watches, just to show him she's started."
    $ via_cg()
    $ cg("Hugo reading the new opening of the speech aloud by the window, page held at arm's length, Sara watching his face for the verdict", "images/cg/ep2/d25_e5_verdetto.webp")
    n "He reads her opening aloud. The man in it has a name now, and a habit of humming when the queue gets long."
    hugo "That'll do."
    $ interest_hugo += 1
    n "It's more than Hugo has ever said about anything she's done. She finds she's smiling at the carpet."
    $ via_cg()
    return


## --- Uscita dalla banca · palestra o casa ----------------------------------------------------
## Restituisce True se Sara va in palestra.

label ep2_d25_dopo_hugo:
    $ vai("strada", "Outside the bank — 6:30 p.m.")
    $ musica(None)
    $ cg("Sara on the bank steps in the evening, gym bag over her shoulder, looking down the street towards the bus stop", "images/cg/ep2/d25_f1_scalini.webp")
    if fatto("simon_palestra_frequente") and "simon" in contatti():
        $ chat_aperta = "simon"
        show screen telefono_chat("simon")
        ## T-067: il messaggio sui gradini della banca ha l'ora della scena.
        $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D25_ORA_SIMON)
        $ msg("simon", "Thursday. You promised three a week.", premia_avvio=False)
        hide screen telefono_chat
        $ chat_aperta = None
        sp "I did. On a wall, with a burger in my hand. It still counts."
    menu:
        sp "The gym bag's been in the corner of the newsroom all day."
        "Go to the gym.":
            $ via_cg()
            return True
        "Go home.":
            n "Sara walks to the bus stop with the bag over her shoulder. The clothes in it go home as clean as they came."
            $ via_cg()
            return False


## --- Sera · palestra -------------------------------------------------------------------------

label ep2_d25_palestra:
    $ palestra_sessione()
    $ segna("ep2_d25_palestra")
    $ vai("palestra", "The gym — Thursday evening")
    $ ambiente("palestra")
    $ musica("palestra")
    ## Calendario 22–35, nuovo 4: Simon aiuta con pazienza una persona in difficoltà.
    $ cg("Simon crouched beside a treadmill, patiently showing an elderly man in brand-new trainers where the stop button is, the man gripping the handrails; Sara watching from the mats in the background", "images/cg/ep2/d25_g1_signore.webp")
    n "There's an old man on the first treadmill, in trainers so new they still squeak. He's holding the rails as if the machine might throw him."
    si "There's no rush, Mr Ellis. Slowest it goes. You're walking to the shop, that's all."
    "Mr Ellis" "My doctor said to come. He didn't say it'd move."
    si "Red button. Anything you don't like, you press it. It's your machine. Not the other way round."
    n "Simon stays crouched beside him for ten whole minutes, talking about nothing, until the old man lets go of one rail. Then the other."
    sp "He never looked at the clock once."
    $ via_cg()

    if palestra_progressi_pronti():
        call ep2_d25_progressi
    else:
        $ cg("Sara working through her sets on the cable machine, focused, Simon glancing over from across the floor", "images/cg/ep2/d25_g2_serie.webp")
        si "Same as Tuesday. Then one more than Tuesday."
        n "Sara does the same as Tuesday. Then she does one more."
        $ via_cg()

    if palestra_coppia_pronta():
        call ep2_d25_coppia

    call ep2_d25_joanie_simon
    $ ambiente(None)
    return

## Progressi (Jody, 28/11; soglia 8 sessioni, 01/12): indipendenti dall'Interest. Una volta sola.
label ep2_d25_progressi:
    $ segna("simon_progressi_fatto")
    $ cg("Sara hanging from the pull-up bar in her training clothes, arms straight, about to pull, Simon standing a step back with his hands deliberately behind him", "images/cg/ep2/d25_g3_sbarra.webp")
    si "No band tonight."
    s "I've never done one without the band."
    si "You've never done eight sessions before either."
    n "Sara takes the bar. Her hands know it better than they did. She pulls, and keeps pulling, and her chin goes over the bar on its own."
    n "Then again. Then a third time, shaking, with a noise she would be embarrassed about anywhere else."
    $ via_cg()
    $ cg("Sara dropping from the bar laughing in disbelief, flexing her hands, Simon grinning at her with real pride", "images/cg/ep2/d25_g4_complimenti.webp")
    si "Three. Clean. Do you know how many people in this building can do three clean?"
    s "How many?"
    si "Fewer than you'd think. Your back's changed. Your shoulders have changed. You walk in differently."
    n "Sara looks at her hands. They're red across the palms. She has never been so pleased to be sore."
    $ via_cg()
    return

## Primo allenamento in coppia (Jody, 28/11): 8 sessioni e Interest Simon 25. Montaggio di CG, video e musica
## disco/techno, una sola volta, al primo allenamento in coppia davvero svolto. Rimandare non lo consuma.
label ep2_d25_coppia:
    $ cg("Simon tossing Sara a second pair of lifting gloves across the gym floor, Sara catching them against her chest, surprised", "images/cg/ep2/d25_h1_proposta.webp")
    si "Want to train with me tonight? Not for me. With me."
    s "Is there a difference?"
    si "One of them, I count your reps. The other one, you count mine."
    menu:
        sp "He's never trained next to anyone. Not that I've seen."
        "Train with him.":
            $ simon_registra_primo_allenamento()
            s "Fine. But I'm counting out loud."
            si "Everybody does, the first time."
            $ via_cg()
            call ep2_d25_montaggio
        "Another time.":
            $ simon_rifiuti_coppia += 1
            s "Another time. Tonight I just want to go home in one piece."
            ## N-241: Simon rinnova l'invito alle visite seguenti (modulo ricorrente).
            si "Offer stands. I'll ask again."
            $ via_cg()
    return

## Montaggio (Jody, 02/12): gira in ciclo fra CG e video finché la canzone non finisce; si può saltare
## (clic, invio, spazio o il pulsante «Skip»). La canzone suona una volta sola, senza loop.
## I video mancanti si saltano; senza canzone il montaggio fa un solo giro.
init python:
    MONTAGGIO_COPPIA = (
        ("img", "images/cg/ep2/d25_h2_specchio.webp", 3.0),
        ("vid", "images/video/ep2/d25_coppia_squat.webm", 14.4),
        ("img", "images/cg/ep2/d25_h3_bilanciere.webp", 3.0),
        ("img", "images/cg/ep2/d25_h4_sincronia.webp", 3.0),
        ("vid", "images/video/ep2/d25_coppia_vogatore.webm", 14.4),
        ("img", "images/cg/ep2/d25_h5_vogatore.webp", 3.0),
        ("img", "images/cg/ep2/d25_h6_tappetini.webp", 3.0),
    )
    MONTAGGIO_SCHERMO = (config.screen_width, config.screen_height)
    MONTAGGIO_VISTE = {}
    for _tipo, _file, _durata in MONTAGGIO_COPPIA:
        if _tipo == "img":
            MONTAGGIO_VISTE[_file] = Transform(_file, fit="cover", xysize=MONTAGGIO_SCHERMO)
        else:
            MONTAGGIO_VISTE[_file] = Movie(play=_file, loop=True, size=MONTAGGIO_SCHERMO)

    def montaggio_voci():
        """Le voci del montaggio i cui file esistono."""
        return [(f, d) for (t, f, d) in MONTAGGIO_COPPIA if renpy.loadable(f)]

    def montaggio_finito(giro_completo):
        """Finito quando la canzone non suona più; senza canzone, dopo un giro."""
        return giro_completo and not renpy.music.is_playing(channel="music")

## Uno schermo nuovo per ogni voce (02/12): un unico timer che cambia durata eredita la scadenza
## del precedente, e ogni voce finiva per durare quanto quella prima (i video solo 3 secondi).
screen montaggio_coppia(file, durata, giro_completo):
    modal True
    add MONTAGGIO_VISTE[file]
    timer durata action Return("avanti")
    timer 0.5 repeat True action If(montaggio_finito(giro_completo), Return("fine"))
    key "dismiss" action Return("salta")
    textbutton "Skip ▸":
        align (0.97, 0.95)
        text_size 26
        action Return("salta")

label ep2_d25_montaggio:
    $ via_cg()
    $ _f = _file_audio("musica", "simon_coppia")
    if _f:
        $ renpy.music.play(_f, channel="music", loop=False, fadein=0.5)
    $ _voci = montaggio_voci()
    $ _passo = 0
    while _voci:
        $ _voce = _voci[_passo % len(_voci)]
        call screen montaggio_coppia(_voce[0], _voce[1], _passo >= len(_voci))
        if _return != "avanti":
            $ _voci = []
        else:
            $ _passo += 1
            if not _f and _passo >= len(_voci):
                $ _voci = []
    $ cg("Sara and Simon flat on their backs on the mats, out of breath, laughing at the ceiling", "images/cg/ep2/d25_h6_tappetini.webp")
    $ musica("palestra")
    n "When it's over they lie on the mats and laugh at the ceiling, and neither of them can say what was funny."
    $ via_cg()
    return

## Simon e Joanie, sera del 25 (Jody, 28/11): secondo incontro intimo, distinto da quello del 17.
## Flag separato; «assistito» = rimasta a guardare (01/12). Nessun confronto stasera, nessun effetto.
label ep2_d25_joanie_simon:
    $ vai("palestra", "The gym — After closing")
    $ ambiente(None)
    $ musica(None)
    $ cg("The darkened gym after closing seen from the entrance: only the light behind the reception office blinds still on, Sara's water bottle left on the bench by the mats", "images/cg/ep2/d25_i1_chiusura.webp")
    n "Sara is at the bus stop when she realises her water bottle is still on the bench. The door isn't locked yet. The main lights are off."
    n "There's light behind the blinds of the little office behind reception. And a voice she knows better than her own."
    sp "Joanie. She must have come in the back."
    $ segna("ep2_d25_visto_joanie_simon")
    menu:
        sp "I should take the bottle and go."
        "Stay a moment.":
            $ segna("ep2_d25_ha_guardato_joanie_simon")
            $ cg("Through the slats of the office blinds: Joanie sitting on the edge of the desk with Simon close in front of her, her hands in his hair, both lit by a desk lamp; Sara's fingers on the reception counter in the foreground", "images/cg/ep2/d25_i2_veneziane.webp")
            n "Through the slats she sees Joanie on the edge of the desk and Simon close in front of her, her hands in his hair, and the desk lamp throwing the shape of them on the wall."
            $ via_cg()
            $ filmato("images/video/ep2/d25_ufficio_joanie_simon.webm")
            $ cg("The darkened gym after closing seen from the entrance: only the light behind the reception office blinds still on, Sara's water bottle left on the bench by the mats", "images/cg/ep2/d25_i1_chiusura.webp")
            n "Simon sits back in the desk chair, and Joanie slides down off the desk and kneels between his knees, in no hurry at all."
            n "Sara should look away. She doesn't. She watches Joanie's head move slowly against him, and Simon's hand settle in her hair, and the smile he can't keep off his face."
            n "This time Sara doesn't think about Mark. She thinks about how different Simon looks with his eyes shut."
            n "She lets her hand fall from the counter, picks up the bottle and goes, quietly, the way she came."
        "Take the bottle and go.":
            $ via_cg()
            n "Sara takes the bottle from the bench without looking at the blinds again. The door closes behind her with the smallest click she can manage."
    $ via_cg()
    return


## --- Casa · cena con Josh --------------------------------------------------------------------

label ep2_d25_cena:
    $ vai("casa", "Home — Thursday evening")
    $ musica("casa")
    $ cg("Josh at the kitchen table with two plates of pasta, looking up at Sara with surprise as she sits down", "images/cg/ep2/d25_j1_cena.webp")
    c "Dad asked you? To help him write something?"
    s "A speech. For a man who's retiring."
    c "He's never asked me to read anything. Not even a birthday card."
    menu:
        sp "He's waiting to hear what his father's like when he's not at the head of the table."
        "Tell him it went well.":
            $ interest("josh", 1, "Sara shared the good part of her afternoon.")
            s "It went well. He said «That'll do.»"
            c "That'll do? From Dad, that's practically a medal."
            n "[nome_compagno] laughs, and looks prouder of her than of anything that's happened to him all week."
        "Tell him what Hugo's like at work.":
            s "He's exactly the same. Just with more wood panelling."
            c "I know that voice. I grew up under it."
            n "He winds his pasta round and round and doesn't eat it."
    if fatto("ep2_d25_ha_guardato_joanie_simon"):
        n "Halfway through dinner, Sara thinks of Mark at his table last night, rolling dice with [nome_compagno]. She puts her fork down and picks it up again."
    $ via_cg()
    return


## --- Notte · telefono libero ------------------------------------------------------------------

label ep2_d25_notte:
    $ vai("camera", "Home — Thursday night")
    $ musica("notte")
    $ cg("Sara in bed with the bedside lamp on, phone in her hand, her arms aching pleasantly on top of the covers", "images/cg/ep2/d25_k1_notte.webp")
    if fatto("ep2_d25_palestra"):
        n "Her arms ache in a way that feels earned. She holds the phone above her face until they complain."
    else:
        n "The flat is quiet. [nome_compagno] is asleep before the end of his chapter."
    $ via_cg()
    call telefono_minuti_sessione(22 * 60 + 30, 23 * 60, "Go to bed")
    return
