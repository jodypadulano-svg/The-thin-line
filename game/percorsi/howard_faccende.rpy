default howard_prossima_faccenda = 1
default howard_ultima_faccenda_giorno = 0
default howard_tenute_regalate = ()

define HOWARD_FACCENDE = (
    ("Scrub the kitchen floor, would you?", "Sara kneels on a folded towel and works the brush into the grout, one tile at a time."),
    ("The oven needs a good scrub.", "Sara crouches by the open oven and scours the baked-on grease from the rack."),
    ("Give the rug a good beating out on the balcony.", "Sara lifts the rug over the railing and beats it until the clouds of dust thin out."),
    ("Scrub the grease off the cupboards.", "Sara reaches above her shoulders and scrubs the sticky tops of the kitchen cupboards."),
    ("Wash the windows, inside and out where you can reach.", "Sara washes the glass and kneels to mop the water from the sill."),
    ("Move those boxes into the pantry.", "Sara carries the full boxes across the kitchen one at a time, holding each against her chest."),
    ("Get the limescale off the bath, would you?", "Sara bends over the bath and scrubs the white deposits along the rim."),
    ("Vacuum under the sofa properly.", "Sara gets down close to the floor and pushes the vacuum nozzle all the way under the sofa."),
    ("Wash those towels by hand.", "Sara works the towels through the water and wrings each heavy one out over the basin."),
    ("Strip the bed and make it up fresh.", "Sara lifts the corner of the mattress and works the clean sheet underneath."),
    ("Empty the fridge and clean it out.", "Sara lifts the drawers to the sink, washes them, then bends into the fridge to scrub the shelves."),
    ("The hall floor could do with a polish.", "Sara works the polish into the hall floor by hand, backing up one small patch at a time."),
    ("Empty the cupboard and scrub the shelves.", "Sara stacks the plates on the table and bends down to scrub the bottom shelf."),
    ("Wash the curtains for me.", "Sara lifts the wet curtains from the basin and wrings the heavy fabric before hanging it up."),
    ("See if you can get those pans clean.", "Sara braces a pan against the sink and scrapes away the black crust at the bottom."),
    ("Brush down the chair cushions.", "Sara puts her weight into the brush, cleaning one cushion at a time."),
    ("Give the balcony a proper wash.", "Sara leans into the deck brush and pushes the dirty water toward the drain."),
    ("Clear out the storage cupboard and sweep it.", "Sara hauls out the crates, sweeps the bare floor, then carries them back in."),
    ("Scrub the skirting boards all the way round.", "Sara works along the living-room wall on her knees, dragging the bucket with her."),
    ("Wash underneath the dining table.", "Sara moves each chair out and works the brush around the table legs."),
)

init python:
    def howard_tenuta_faccende(corruzione):
        ## Fasce raddoppiate da Jody il 27/11: 0-99, 100-199, 200-300, oltre 300.
        ## Nell'Episodio 2 al massimo la divisa sexy (Jody 06/12): seminuda e nuda dall'Episodio 3.
        if store.episodio <= 2:
            return "sexy" if corruzione >= 100 else "classica"
        if corruzione > 300:
            return "nuda"
        if corruzione >= 200:
            return "seminuda"
        if corruzione >= 100:
            return "sexy"
        return "classica"

    def howard_puo_fare_faccenda(giorno, fascia, libero, in_casa, altro_incontro, ultima_visita, interesse):
        ## Interest sopra 50, oppure il Complesso della Crocerossina: col complesso le
        ## faccende si attivano a qualunque Interest, se il percorso non è chiuso (Jody, 05/12).
        return (
            giorno >= 17 and fascia == "sera" and libero and in_casa
            and not altro_incontro and ultima_visita != giorno
            and (interesse > 50 or (store.complesso_crocerossina and not percorso("howard").chiuso))
        )

## Il calendario chiama questa label al rientro dal lavoro. Indica anche
## incontri già avvenuti e incontri fissi previsti più tardi nello stesso giorno.
## alla_porta=True: Sara e Howard sono già sulla soglia (giorno 23), niente bussata.
## alla_porta="dentro": Sara ha già varcato la soglia (giorno 30, N-240), niente porta.
## alla_porta="visita": Sara è già da Howard per un gradino della scala (giorno 37), nessuna riga d'ingresso.
label howard_faccende_dopo_lavoro(libero, howard_in_casa, altro_incontro_howard, alla_porta=False):
    if not howard_puo_fare_faccenda(giorno, FASCE[fascia_corrente], libero, howard_in_casa, altro_incontro_howard, howard_ultima_faccenda_giorno, valore_interest("howard")):
        return False
    ## Fuori dal Complesso della Crocerossina niente divisa: Sara gli dà una mano
    ## con qualcosa di normale (Jody, 27/11). La rotazione delle faccende non avanza.
    if not complesso_crocerossina:
        call howard_aiuto_normale(alla_porta)
        return True

    $ _faccenda_howard = howard_prossima_faccenda
    $ _tenuta_howard = howard_tenuta_faccende(sara_corruption)
    $ _richiesta_howard, _lavoro_howard = HOWARD_FACCENDE[_faccenda_howard - 1]
    $ vai("casa_howard", "Howard's flat — After work")
    if alla_porta == "dentro":
        n "Inside, Howard takes his hand from her hip at last and looks round the flat as if it had let him down."
    elif alla_porta == "visita":
        n "Before she goes, Sara looks round the flat for something that needs doing. There's always something."
    elif alla_porta:
        n "Howard steps back from the door to let her in."
    else:
        $ cg("Howard answers Sara's knock", "images/cg/ep1/d9_04_howard_porta.webp")
        n "Sara stops at Howard's door and knocks."
    s "Is there anything I can do to help?"
    ho "Yes. [_richiesta_howard]"
    $ cg("Inside Howard's flat", "images/cg/ep1/d9_05_casa_howard.webp")

    if _tenuta_howard != "nuda" and _tenuta_howard not in howard_tenute_regalate:
        if _tenuta_howard == "classica":
            $ cg("Howard gives Sara the classic maid uniform", "images/cg/ep2/howard_faccenda_regalo_classica.webp")
            ho "Here. I got you a dress and an apron to work in."
        elif _tenuta_howard == "sexy":
            if renpy.loadable("images/cg/ep2/howard_faccenda_regalo_sexy.webp"):
                $ cg("Howard gives Sara the shorter maid uniform", "images/cg/ep2/howard_faccenda_regalo_sexy.webp")
            ho "I got you a new uniform. This one's yours too."
            n "Sara unfolds the shorter black dress and the little white apron."
        else:
            ho "I've got something new for you to wear while you work."
            n "Sara lifts the new uniform out of the parcel. There isn't much fabric to it."
        s "Thank you, Howard."
        $ howard_tenute_regalate += (_tenuta_howard,)

    if not sara_cameriera:
        ho "Go and change in the bathroom. You'll get your own clothes dirty otherwise."
        n "Sara takes her things to the bathroom and closes the door."
        call inizio_retroscena
        if _tenuta_howard == "classica" and renpy.loadable("images/cg/ep2/howard_faccenda_bonus_serratura.webp"):
            $ cg("Howard watches Sara change through the keyhole", "images/cg/ep2/howard_faccenda_bonus_serratura.webp")
        rs "Out in the hall, Howard bends to the keyhole. From there he can see Sara changing."
        call fine_retroscena
    else:
        n "Sara goes straight to the bathroom to change. By now she knows where to put her things."

    if _tenuta_howard in ("classica", "sexy"):
        $ _cg_rientro_howard = "images/cg/ep2/howard_faccenda_rientro_%s.webp" % _tenuta_howard
        $ via_cg()
        $ cg("Sara joins Howard in the sitting room after changing into her uniform", _cg_rientro_howard)
        n "Sara comes back from the bathroom with her apron tied."
        $ via_cg()
    elif _tenuta_howard == "nuda":
        n "She leaves her clothes in the bathroom and comes back ready to work."
    $ _cg_faccenda_howard = "images/cg/ep2/howard_faccenda_%02d_%s.webp" % (_faccenda_howard, _tenuta_howard)
    if renpy.loadable(_cg_faccenda_howard):
        $ cg("Sara does the housework while Howard watches", _cg_faccenda_howard)
    else:
        $ cg("Inside Howard's flat", "images/cg/ep1/d9_05_casa_howard.webp")
    n "[_lavoro_howard]"
    ## Giorno 39, filo della tappa 6b (scheda del 39, §1 bis): una riga sola, mentre lavora chinata.
    if giorno == 39 and fatto("ep3_d38_daniel_tocco"):
        sp "Howard looks the way he always looks when I bend over. Let him look. He's looking at something that belongs to somebody else now, a little."
    n "Howard settles into his chair and watches while she finishes."
    if not sara_cameriera:
        sp "I suppose I'm his maid now. I don't mind doing it for free. I'm helping an older man who could use a hand."
    $ sara_cameriera = True
    $ howard_ultima_faccenda_giorno = giorno
    $ howard_prossima_faccenda = _faccenda_howard % len(HOWARD_FACCENDE) + 1
    $ via_cg()
    return True


## --- La faccenda successiva, già in divisa (giorno 37) -----------------------------------------
## Nessuna porta, nessun cambio, nessun regalo: Sara è già al lavoro. Avanza la rotazione.
label howard_faccenda_seguente:
    $ _faccenda_howard = howard_prossima_faccenda
    $ _tenuta_howard = howard_tenuta_faccende(sara_corruption)
    $ _richiesta_howard, _lavoro_howard = HOWARD_FACCENDE[_faccenda_howard - 1]
    ho "[_richiesta_howard]"
    $ _cg_faccenda_howard = "images/cg/ep2/howard_faccenda_%02d_%s.webp" % (_faccenda_howard, _tenuta_howard)
    if renpy.loadable(_cg_faccenda_howard):
        $ cg("Sara does the housework while Howard watches", _cg_faccenda_howard)
    else:
        $ cg("Inside Howard's flat", "images/cg/ep1/d9_05_casa_howard.webp")
    n "[_lavoro_howard]"
    n "Howard doesn't sit down this time. He watches from the doorway, the way you'd watch a kettle you didn't trust."
    $ howard_prossima_faccenda = _faccenda_howard % len(HOWARD_FACCENDE) + 1
    $ via_cg()
    return


## --- Tre faccende di fila (Jody, 15/12/2026): dopo lo step 8, col Complesso -------------------------
## La visita del 37 sono tre faccende in tutto, Howard +1 ciascuna, senza tetto della n. 9.
## Il cambio, la serratura e l'eventuale regalo della divisa solo alla prima (modulo ordinario).
## Restituisce False se il modulo non concede la prima faccenda.
label howard_tre_faccende:
    call howard_faccende_dopo_lavoro(True, True, False, alla_porta=True) from howard_tre_faccende_prima
    if not _return:
        return False
    $ cg("Sara does the housework while Howard watches", _cg_faccenda_howard if renpy.loadable(_cg_faccenda_howard) else "images/cg/ep1/d9_05_casa_howard.webp")
    $ interest("howard", 1, "Sara did a job for Howard after work.")
    n "Sara puts everything back where it lives and turns to go."
    ho "While you're dressed for it."
    n "He says it to the window, not to her. As if he were asking the weather."
    ho "Could you do one more thing? Since you're here."
    sp "I was going to say I've got people coming. The words are there. They just don't come out."
    s "Of course."
    call howard_faccenda_seguente from howard_tre_faccende_seconda
    $ cg("Sara does the housework while Howard watches", _cg_faccenda_howard if renpy.loadable(_cg_faccenda_howard) else "images/cg/ep1/d9_05_casa_howard.webp")
    $ interest("howard", 1, "Sara did a second job for Howard without being asked twice.")
    n "When she straightens up, he's already standing, as if he'd been waiting for the exact moment."
    ho "There's one more. Then I'll let you go. I promise."
    call howard_faccenda_seguente from howard_tre_faccende_terza
    $ cg("Sara does the housework while Howard watches", _cg_faccenda_howard if renpy.loadable(_cg_faccenda_howard) else "images/cg/ep1/d9_05_casa_howard.webp")
    $ interest("howard", 1, "Sara did a third job for Howard.")
    sp "Three. I've done three, and I didn't decide to do any of them. I just kept saying yes."
    sp "And the strange part is that I liked the last one best."
    ho "You're a kind girl, Sara. I don't know what I did to deserve you on my landing."
    $ cg("Howard's front door on the landing: Howard in his cardigan holding the door wide with a small old-fashioned bow, as if it were a car door; Sara stepping out still in her maid uniform, laughing at herself", "images/cg/ep3/d37_h5_tre_uscita.webp")
    n "He holds the door for her as if it were a car. She's halfway across the landing before she remembers what she's wearing."
    $ via_cg()
    call inizio_retroscena
    $ cg("Howard's small kitchen in the evening: a paper wall calendar pinned by the fridge, three short lines freshly written under today's date and, underneath, in smaller handwriting, «Wednesday?»; Howard's hand still holding the pencil", "images/cg/ep3/d37_h6_calendario.webp")
    rs "Howard writes three things on the calendar in his kitchen. Under them, in smaller writing, he puts {i}Wednesday?{/i}"
    $ via_cg()
    call fine_retroscena
    return True


## --- Aiuto normale, fuori dal Complesso (Jody, 27/11/2026) -------------------------------
## Una sola CG. Se Interest Howard e Corruption sono entrambe sopra 50 si converge sempre
## alla scena «Howard...»: Sara può proporsi di aiutarlo più spesso e riattiva il Complesso
## (acceleratore). Altrimenti «See you next time.» e la scena si ripropone alla visita dopo.

default howard_aiuti_normali = 0

label howard_aiuto_normale(alla_porta=False):
    $ vai("casa_howard", "Howard's flat — After work")
    $ musica("howard")
    $ cg("Sara in her own clothes at Howard's kitchen counter, putting his shopping away while he hands her the tins one at a time", "images/cg/ep2/howard_aiuto_normale.webp")
    if alla_porta:
        n "He's just back from the shops: the bags are still on the kitchen floor. Sara follows him in."
    else:
        n "Sara stops at Howard's door and knocks. He's just back from the shops, and the bags are still on the kitchen floor."
    s "Let me. You sit down."
    if howard_aiuti_normali == 0:
        ho "You don't have to, you know."
        s "I know. Pass me the tins."
    else:
        ho "Same shelf as last time. You remember."
        s "Beans on the left. I remember."
    n "He hands them up to her one at a time, and tells her which ones his mother used to buy. It takes twenty minutes. It's nice, mostly."
    $ howard_aiuti_normali += 1
    $ howard_ultima_faccenda_giorno = giorno
    $ via_cg()
    if valore_interest("howard") > 50 and sara_corruption > 50:
        call howard_proposta_aiuto
    return

label howard_proposta_aiuto:
    $ cg("Sara at Howard's door on her way out, turning back; Howard in his armchair looking up at her", "images/cg/ep1/d9_05_casa_howard.webp")
    sp "The dust on top of the cupboards. The oven. The rug on the balcony that nobody's beaten in years."
    sp "He really can't manage on his own. He just won't ask."
    s "Howard..."
    ho "Yes?"
    menu:
        sp "I could just say goodnight."
        "«See you next time.»":
            s "See you next time."
            ho "Next time, then."
        "«I could come by more often. Help you properly.»" (acceleratore=True):
            s "I could come by more often. Help you properly, with the house. Not just the shopping."
            n "Howard doesn't move, in case she takes it back."
            ho "Would you? I wouldn't want to be a bother."
            s "You're not a bother. Somebody should."
            $ complesso_crocerossina = True
            $ segna("howard_crocerossina_riattivata")
            n "{b}Trait activated: Savior Complex — Howard.{/b}"
            n "{b}From now on, choices that go against Howard are disabled: they will stay visible, in grey, for the rest of the playthrough.{/b}"
            sp "Poor Howard. No one should have to ask."
    $ via_cg()
    return
