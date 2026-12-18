## =============================================================================
## DEBUG — simulare i giorni precedenti nei test automatici
## =============================================================================
## Il test debug_salta sceglie il giorno e la configurazione, quindi ripercorre
## i giorni precedenti con le scelte previste per ottenere uno stato realistico.
##
## Ogni configurazione è una lista di inizi di frase delle scelte, in ordine di
## preferenza; se nessuna corrisponde si usa la «riserva» (prima/ultima/alternata).
## Se il testo di una scelta cambia, aggiornare qui (il test debug_salta avvisa).

init python:
    PRESET_DEBUG = {
        "brava": {
            "nome": "Brava ragazza: tutto abbottonato, rifiuta gli inviti",
            "riserva": "prima",
            "scelte": [
                ## Giorno 1
                "Apologize right away.",
                "Blush and clutch her collar", "Decline politely.",
                "Close the laptop and spend the evening with him.",
                "Cook something nice for him.", "Say yes, excited.",
                ## Giorno 2
                "Eat with the girls from the office.", "«No thanks, I don't smoke.»",
                "Look away and think about something else.", "Pull your hand back.",
                "Keep the baggy t-shirt.", "«I'm here to work out, not to look.»",
                "Give him a quick nod.", "Look away: it's none of her business.",
                "Be excited for him.",
                ## Giorno 3
                "Take the piece she's given.", "The navy dress.",
                "Order something else, just for herself.", "Laugh it off",
                "Squeeze [nome_compagno]'s hand under the table.",
                "Smile and go back to the table.", "Smile politely.", "Comfort him",
                ## Giorno 4
                "«You look amazing.»", "«You have nothing to be sorry for.»",
                "«I was harsh in the car. Sorry.»",
                "«Make it the most beautiful spreadsheet ever.»",
                "Decline with a smile.", "Stick with water.",
                "An evening with [nome_compagno].",
                ## Giorno 5
                "Stop for a minute.", "Ignore him.",
                "A film on the sofa with [nome_compagno].",
                ## Giorno 6
                "Thank him.", "The grey dress.", "Dance with [nome_compagno].",
                ## Giorno 7
                "A walk by the river with [nome_compagno].", "Take the initiative.",
                ## Giorno 8
                "Focus on the piece.", "Go home.",
                ## Giorno 9
                "Something sweet.", "Pretend not to notice.", "Kind words, from her chair.",
                "«I'm sorry, Howard, I really don't have much time.»",
                ## Giorno 10
                "Accept without a word.", "Do it up again", "Let it go.", "Tell him everything about Howard.",
                ## Scelte Corr +1 aggiunte il 21/11 (giorni 5, 7, 9)
                "«There won't be a next time.»", "She asks him who he is.", "Send back an eye-roll.",
                ## Giorno 11
                "Eat with Roberta.", "A handshake.", "«I'll just knock, Howard.", "«Another time, Howard.",
                ## Giorno 12
                "Send it to [nome_compagno] first.", "«Not tonight, Howard.", "Only work.", "Laugh at her.",
                ## Giorno 13
                "Keep it simple", "Skip it", "Defend [nome_compagno].", "Downplay it, shyly.",
                "Stay cool with him.", "«I can do it myself.»", "«[nome_compagno] will know.»",
                "Tell [nome_compagno] about Magnus.",
                ## Giorno 18
                "Cancel. Text Daniel something came up.", "«Don't talk about him like that.»", "«Not here.»",
                "«I'm sorry, I can't tonight.»", "Get down and leave it there.",
                "Step aside and hand him the spoon.", "«Come on. Don't say that.»", "Get home before [nome_compagno].",
                ## Giorno 21
                "Make him a coffee and talk", "«It was a drink, Jo.", "«It was lunch.", "Take the phone back",
                "Tell him about Jacob.", "Turn the phone over.", "Leave the chat", "«Not much.»",
                ## Giorno 22
                "Dress as usual tomorrow.", "«I'll look into it.»", "Ask about Nadia.", "Comfort him.",
                ## Giorno 24
                "Keep them for now.", "Go home.", "Leave Joanie out of it.", "Keep the whole picture.",
                "«Just a walk. I couldn't settle.»",
                "«I've got so much on. And I come enough already.»", "«I'll wait for the chair.»",
                "Stay where she is.", "Pass him the blanket and stay put.", "«Nothing, really. Tell me about you.»",
                "Talk about the book.", "Wave and go.",
                ## Giorno 25
                "Polish it without changing it.", "I'll send it to you tonight.", "Another time.",
                "Take the bottle and go.", "Tell him it went well.",
            ],
        },
        "barbara": {
            "nome": "Verso Barbara: aperitivo accettato, guarda le colleghe fumare, vestito audace",
            "riserva": "ultima",
            "scelte": [
                ## Giorno 1
                "A joke:", "«Thanks... I think.»",
                "Accept.", "Write for one more hour", "Order a pizza.",
                "Say yes, with a sigh.",
                ## Giorno 2
                "Eat with the girls from the office.",
                "«No thanks... since when do you smoke, Jess?»",
                "Keep watching them.", "Put it to your lips.",
                "Try on Joanie's top.", "«Okay, he's a good-looking guy.»",
                "Give him a quick nod.", "Keep watching.",
                "Say she's a bit worried about Daniel.",
                ## Giorno 3
                "Propose her own idea.", "The most daring dress she owns.",
                "Order something else, just for herself.",
                "Tell him about it, with passion.", "Change the subject, gracefully.",
                "Smile and go back to the table.", "Answer coldly.",
                "Ask him why he didn't react.",
                ## Giorno 4
                "«You look amazing.»", "«Tell me about your dad, one day.»",
                "«Next time, answer him back.»",
                "«After all, that's how you conquered me.»",
                "Accept the drink.", "Let herself go.", "Write.",
                ## Giorno 5
                "Cut it short: she's late.", "Ignore him.", "Go out with Joanie.",
                ## Giorno 6
                "Thank him.", "The short dress Joanie picked.",
                "Laugh a little too much at Simon's jokes.",
                ## Giorno 7
                "Write.", "She's tired: sleep.",
                ## Giorno 8
                "Chat with Joanie under the desk.", "Go in anyway.", "«Fix the other one too?",
                "«Sure.»", "Save it.", "Don't mention it.",
                ## Giorno 9
                "Let him know she's annoyed.", "Pretend not to notice.", "Hug him.", "Pull away from the hug.",
                "«When it happens, gladly.»",
                ## Giorno 10
                "Accept without a word.", "Leave it open.", "Ask her what happened.", "Play it down.",
                ## Scelte Corr +1 aggiunte il 21/11 (giorni 5, 7, 9)
                "«...He's not ugly.", "She lets him come closer", "Zoom in.",
                ## Giorno 11
                "Eat with Roberta.", "A hug.", "Save it.", "Go in for a coffee.", "Stay for a second coffee.", "Undo a button", "Undo another button.",
                ## Giorno 12
                "Send it to Joanie first.", "Go in and celebrate.", "Laugh, and give it back", "Another glass.",
                "Tell her about Simon.", "Take her advice.",
                ## Giorno 13
                "Let Joanie choose.", "Watch the scene.", "Go to the open gym.", "«Show me. Hands on.»", "«Just tell me.",
                "Smile at the joke.", "Tell him about the novel", "Thank Daniel, sincerely.",
                "Let him do it.", "«Maybe.»", "Keep the card to herself",
                ## Giorno 18
                "The good grey dress.", "Laugh.", "Take his hand.", "Skip the scene.",
                "«Of course.»", "Go in.", "Another cup.", "Laugh and give it back.",
                "Let him guide the spoon.", "Stay for dessert.",
                ## Giorno 21
                "Send him on", "«He was... good.", "«All right. He's a bit much.", "Let her send it.",
                "Keep it to herself.", "Turn the phone over.", "Delete the chat.",
                "«Yes. And I feel guilty", "«No, Jo. Not him.»",
                ## Giorno 22
                "A little more neckline tomorrow.", "«I'll look into it.»", "Stick to the facts.", "Comfort him.",
                ## Giorno 24
                "Give him the pages.", "Offer to help Howard.", "Text Joanie: «Cover for me tonight?»",
                "Let herself remember them.", "Don't. Don't make it a thing.", "«One more…»", "«I was at Joanie's.»",
                "«Deal. I'll come more often.»", "Sit on his knee.",
                "Rest her head on his shoulder.", "Stay in the spell and play along.", "Admit it.",
                "Share the blanket.", "Let it be.", "Let him sleep.", "Ask him about himself.", "Hug him goodbye.",
                ## Giorno 25
                "Tell him it's stiff.", "Sit and write.", "Go to the gym.", "Train with him.",
                "Stay a moment.", "Tell him what Hugo's like at work.",
            ],
        },
        "daniel": {
            "nome": "Verso Daniel: proposta del cinema, vestito audace, lascia scegliere lui",
            "riserva": "prima",
            "scelte": [
                ## Giorno 1
                "Explain calmly", "Pretend she didn't hear.",
                "Decline politely.", "Write for one more hour", "Order a pizza.",
                "Say yes, with a sigh.",
                ## Giorno 2
                "Eat alone at her desk", "«No thanks, I don't smoke.»",
                "Look away and think about something else.", "Pull your hand back.",
                "Keep the baggy t-shirt.", "«I'm here to work out, not to look.»",
                "Give him a quick nod.", "Look away: it's none of her business.",
                "Be excited for him.",
                ## Giorno 3
                "Propose her own idea.", "The most daring dress she owns.",
                "Let him choose.", "Tell him about it, with passion.",
                "Answer him back.", "Ask her what Daniel is really like.",
                "Smile politely.", "Ask him why he didn't react.",
                ## Giorno 4
                "«I liked you better before.»", "«Tell me about your dad, one day.»",
                "«Next time, answer him back.»",
                "«After all, that's how you conquered me.»",
                "Decline with a smile.", "Stick with water.", "Write.",
                ## Giorno 5
                "Cut it short: she's late.", "«At least he doesn't forget people.»",
                "Ignore him.", "Go out with Joanie.",
                ## Giorno 6
                "Insist on making him a coffee.", "The short dress Joanie picked.",
                "Stay and talk with Simon.",
                ## Giorno 7
                "Write.", "Take the initiative.",
                ## Giorno 8
                "Focus on the piece.", "Go in anyway.", "«I'll do it myself",
                "«Thanks. I'll ask Joanie.»", "Tell [nome_compagno] about the session",
                ## Giorno 9
                "Something sweet.", "Offer to help him tidy up", "Hug him.", "Keep holding him a little longer.",
                "«Of course, Howard. A coffee now and then.»",
                ## Giorno 10
                "Point out it isn't her job.", "Leave it open.", "Ask her what happened.", "Play it down.",
                ## Scelte Corr +1 aggiunte il 21/11 (giorni 5, 7, 9)
                "«...He's not ugly.", "She asks him who he is.", "Send back an eye-roll.",
                ## Giorno 11
                "Eat alone, and write.", "A hug.", "Save it.", "Go in for a coffee.", "Stay for a second coffee.", "Undo a button", "Undo another button.",
                ## Giorno 12
                "Send it to [nome_compagno] first.", "Go in and celebrate.", "Climb down", "«I'd better go.»",
                "Tell her about Daniel.", "Take her advice.",
                ## Giorno 13
                "Something elegant.", "Skip it", "Say nothing.", "«I'll send you the first fifty pages",
                "Tell him about the novel", "Thank Daniel, sincerely.", "Let him do it.", "«Maybe.»",
                "Keep the card to herself",
                ## Giorno 18
                "Joanie's black top, under the blazer.", "«Go on, then. What else did he do?»",
                "Laugh.", "Take his hand.", "Watch the scene.", "«Of course.»", "Go in.",
                "Another cup.", "Laugh and give it back.", "Let him guide the spoon.",
                "Give him exactly what he wants.", "Stay for dessert.",
                ## Giorno 21
                "Make him a coffee and talk", "«It was a drink, Jo.", "«All right. He's a bit much.",
                "Take the phone back", "Tell him about Jacob.", "Turn the phone over.", "Leave the chat",
                "«Yes. And I feel guilty", "«No, Jo. Not him.»",
                ## Giorno 22
                "Dress as usual tomorrow.", "«I don't think I'm the right person.»", "Get annoyed at how weak he is.",
                ## Giorno 24
                "Give him the pages.", "Leave Joanie out of it.", "Let herself remember them.",
                "Give him the point, and laugh it off.", "«I should get back.»", "«I was at Joanie's.»",
                "«Deal. I'll come more often.»", "Sit on his knee.",
                "Rest her head on his shoulder.", "Stay in the spell and play along.", "Admit it.",
                "Share the blanket.", "Let it be.", "Let him sleep.", "Ask him about himself.", "Hug him goodbye.",
                ## Giorno 25
                "Tell him it's stiff.", "Sit and write.", "Go to the gym.", "Train with him.",
                "Stay a moment.", "Tell him what Hugo's like at work.",
            ],
        },
        "mista": {
            "nome": "Mista: scelte alternate, un po' di tutto",
            "riserva": "alternata",
            "scelte": [],
        },
    }
    ## Stato del salto: None quando non si sta saltando.
    _debug_salto = None
    _foto_debug = {}
    _debug_menu_originale = None
    _debug_skip_unseen = None

    def opzioni_sceglibili(items):
        """Le scelte che il giocatore può davvero cliccare: (testo, valore)."""
        opzioni = []
        for (t, v) in items:
            if v is None:
                continue
            kw = getattr(v, "kwargs", None) or {}
            if rifiuto_howard_bloccato(kw) or (kw and not requisiti_ok(kw)):
                continue
            if kw.get("segreto"):
                continue
            opzioni.append((t, v))
        return opzioni

    def _debug_scegli_con(preset):
        contatore = [0]
        def scegli(items, **kwargs):
            opzioni = opzioni_sceglibili(items)
            contatore[0] += 1
            scelta = None
            for pref in preset["scelte"]:
                for (t, v) in opzioni:
                    if t.startswith(pref):
                        scelta = v
                        break
                if scelta is not None:
                    break
            if scelta is None:
                _debug_salto["senza_preferenza"].append(opzioni[0][0] if opzioni else "?")
                if preset["riserva"] == "prima":
                    scelta = opzioni[0][1]
                elif preset["riserva"] == "ultima":
                    scelta = opzioni[-1][1]
                else:
                    scelta = opzioni[contatore[0] % len(opzioni)][1]
            return getattr(scelta, "value", scelta)
        return scegli

    def debug_azzera_stato():
        """Rimette ogni variabile dichiarata con `default` al valore d'inizio partita
        (il nome del compagno resta). Serve anche ai test, che non ripartono da zero."""
        compagno = store.nome_compagno
        d = renpy.python.store_dicts["store"]
        for s in renpy.ast.default_statements:
            if s.store == "store":
                d[s.varname] = renpy.python.py_eval_bytecode(s.code.bytecode)
        store.nome_compagno = compagno

    def debug_prepara(giorno_arrivo, chiave):
        """Fa giocare da soli i giorni prima di giorno_arrivo con il preset scelto."""
        global _debug_salto, _debug_menu_originale, _debug_skip_unseen
        if not renpy.is_in_test():
            return
        debug_azzera_stato()
        _debug_salto = {"arrivo": "ep1_d%d" % giorno_arrivo, "preset": chiave,
                        "arrivato": False, "senza_preferenza": []}
        _debug_menu_originale = store.menu
        store.menu = _debug_scegli_con(PRESET_DEBUG[chiave])
        _debug_skip_unseen = _preferences.skip_unseen
        _preferences.skip_unseen = True
        renpy.config.skipping = "fast"

    def _debug_fine_salto():
        global _debug_salto
        store.menu = _debug_menu_originale
        _preferences.skip_unseen = _debug_skip_unseen
        renpy.config.skipping = None
        _debug_salto["arrivato"] = True

    def _debug_traccia(nome, abnormal):
        if _debug_salto and not _debug_salto["arrivato"] and nome == _debug_salto["arrivo"]:
            _debug_fine_salto()
            ## Foto dello stato all'arrivo, per i test (fuori dal rollback).
            _foto_debug.clear()
            _foto_debug.update({"preset": _debug_salto["preset"], "giorno": giorno,
                                "fatti": dict(fatti), "corruption": sara_corruption,
                                "interest": {k: p.interest for k, p in percorsi.items()},
                                "senza_preferenza": list(_debug_salto["senza_preferenza"])})
            mancate = len(_debug_salto["senza_preferenza"])
            renpy.notify("DEBUG: preset «%s»%s" % (_debug_salto["preset"],
                         (", %d scelte senza preferenza" % mancate) if mancate else ""))
    config.label_callbacks.append(_debug_traccia)


## Scorciatoia per guardare la palestra del giorno 25 (Jody, 02/12/2026).
## Dalla console di Ren'Py (Shift+O, solo in modalità sviluppo): jump debug_d25_palestra
## Porta le sessioni a 7 (la palestra del 25 fa l'ottava) e l'Interest Simon alla soglia della coppia,
## poi fa partire la palestra: progressi, montaggio in coppia, Simon e Joanie dopo la chiusura.
label debug_d25_palestra:
    python:
        debug_azzera_stato()
        episodio = 2
        giorno = 25
        fascia_corrente = FASCE.index("sera")
        palestra_sessioni = PALESTRA_SOGLIA_COPPIA - 1
        palestra_ultimo_giorno = 24
        percorso("simon").incontrato = True
        percorso("simon").interest = SIMON_SOGLIA_COPPIA
    call ep2_d25_palestra
    call ep2_d25_cena
    $ renpy.notify("DEBUG: fine della palestra del giorno 25")
    return

## Dalla console: jump debug_d26
## Giorno 26 completo nel ramo più ricco: inchiesta alla casella 4 (fiducia con Dawn), Howard al gradino 5
## che ha taciuto il 24, uscita del 24 con Daniel andata bene (invito per il 31), Hugo obbedito il 25.
label debug_d26:
    python:
        debug_azzera_stato()
        episodio = 2
        for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_dawn_fiducia", "ep2_d22_targa",
                   "ep2_d23_nadia_luogo_ritrovamento", "inchiesta_lampione_visto", "inchiesta_altra_vittima",
                   "inchiesta_vecchio_caso", "ep2_d24_howard_tace", "ep2_d24_spalla", "ep2_d25_hugo_obbedito"):
            segna(_f)
        ep2_d24_appuntamento = "daniel"
        howard_visite = 4
        for _k, _v in (("daniel", 25), ("howard", 20)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    call ep2_d26
    $ renpy.notify("DEBUG: fine del giorno 26")
    return

## Dalla console: jump debug_d27
## Giorno 27 nel ramo più ricco: tutti gli otto percorsi aperti (Daniel, Jacob, Howard, Joanie sopra soglia; Sara
## stagista e bad girl, Complesso attivo), uscita del 24 con Daniel e appuntamento del 31, inchiesta con Dawn e il
## cliente, foto «nostalgia», Jacob rivalutato, Joanie e Simon visti, Mark che aveva parlato il 24, Suspicion 5.
label debug_d27:
    python:
        debug_azzera_stato()
        episodio = 2
        for _f in ("ep2_d22_inchiesta_accettata", "inchiesta_dawn_cliente", "jacob_1_rivalutato", "jacob_tornato",
                   "ep2_d17_ha_guardato_joanie_simon", "ep2_d25_ha_guardato_joanie_simon", "ep2_d24_mark_parla",
                   "simon_coppia_fatto"):
            segna(_f)
        segna("ep2_d26_foto_reazione", "nostalgia")
        ep2_d24_appuntamento = "daniel"
        ep2_d31_appuntamento = "daniel"
        sara_stagista = True
        sara_bad_girl = True
        complesso_crocerossina = True
        josh_suspicion = 5
        interest_josh = 45
        for _k, _v in (("daniel", 30), ("ex", 22), ("simon", 15), ("amico", 10), ("editore", 12),
                       ("capa", 8), ("howard", 25), ("amica", 24)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    call ep2_d27
    $ renpy.notify("DEBUG: fine del giorno 27")
    return

## Dalla console: jump debug_d28
## Giorno 28 nel ramo più ricco: Corruption alta (pranzo «alta»), inchiesta accettata e ancora attiva
## (biglietto, Josh chiede di smettere), Barbara informata, Daniel sopra 25, Josh consolato il 22,
## «non come prima» il 27, Suspicion 3. Poi il montaggio e la fine dell'episodio.
label debug_d28:
    python:
        debug_azzera_stato()
        episodio = 2
        for _f in ("ep2_d22_inchiesta_accettata", "ep2_d26_busta_detta_barbara", "ep2_d22_consola_josh",
                   "ep2_d27_josh_non_come_prima", "ep2_d27_tess"):
            segna(_f)
        sara_corruption = 45
        josh_suspicion = 3
        interest_josh = 45
        for _k, _v in (("daniel", 30), ("ex", 22), ("simon", 15), ("amico", 10), ("editore", 12),
                       ("capa", 8), ("howard", 25), ("amica", 24)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    call ep2_d28
    call ep2_d28_montaggio
    $ renpy.notify("DEBUG: fine del giorno 28")
    return

## Dalla console: jump debug_d29
label debug_d29:
    $ debug_azzera_stato()
    menu:
        "Day 29 — Test starting state"
        "Article, Simon and Howard":
            python:
                sara_stagista = True
                segna("simon_coppia_fatto")
                palestra_sessioni = PALESTRA_SOGLIA_COPPIA
                palestra_ultimo_giorno = 25
                percorso("simon").incontrato = True
                percorso("simon").interest = SIMON_SOGLIA_COPPIA
                percorso("howard").incontrato = True
                complesso_crocerossina = True
                sara_cameriera = True
                howard_prossima_faccenda = 7
        "Helga and Hotel Gaston":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente"):
                    segna(_f)
        "Taxi company":
            python:
                segna("ep2_d22_inchiesta_accettata")
                segna("ep2_d22_targa")
                segna("ep2_d23_nadia_supermercato")
                inchiesta_secondarie_offerte = ("inchiesta_commissariato", "inchiesta_supermercato")
    jump ep3_inizio

## Dalla console: jump debug_d30
## Giorno 30 da solo. Per i rami fuori dal debug basta scegliere sul pianerottolo.
label debug_d30:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 29
        segna("ep2_d22_josh_dnd")
        for _k, _v in (("howard", 20), ("amica", 15), ("daniel", 30), ("ex", 10), ("capa", 8)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    menu:
        "Day 30 — Test starting state"
        "Article and Barbara's contract":
            $ ep3_articolo_taglio = "personale"
        "Hotel Gaston, Savior Complex, album":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston"):
                    segna(_f)
                sara_stagista = True
                complesso_crocerossina = True
                sara_cameriera = True
                howard_visite = 5
        "Appointment already set for the 31st":
            python:
                sara_stagista = True
                ep2_d31_appuntamento = "daniel"
    call expression "ep3_d30"
    $ renpy.notify("DEBUG: fine del giorno 30")
    return


## Dalla console: jump debug_d33
## Giorno 33 da solo: Corruption e contratto, l'inchiesta, la sera di Josh e l'incontro con Jacob.
label debug_d33:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 32
        for _k, _v in (("amica", 20), ("amico", 20), ("ex", 20), ("howard", 55), ("simon", 30), ("capa", 60)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
        palestra_sessioni = 12
        palestra_ultimo_giorno = 31
        segna("simon_coppia_fatto")
        simon_allenamento_livello = 2
    menu:
        "Day 33 — Barbara?"
        "Not an intern, Corruption 55 (the smoke, the contract)":
            $ sara_corruption = 55
        "Intern, Interest 60, Corruption 55 (the smoke, Gattina)":
            $ sara_corruption = 55
            $ sara_stagista = True
        "Intern, no task available (the tea)":
            $ sara_corruption = 5
            $ sara_stagista = True
    menu:
        "Day 33 — The investigation?"
        "Active, ready for the guest book":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto"):
                    segna(_f)
        "Not active":
            pass
    menu:
        "Day 33 — Tonight?"
        "[nome_compagno] stays home":
            pass
        "[nome_compagno] out, Jacob's first date":
            $ segna("ep3_d32_joanie_parla")
        "[nome_compagno] out, Jacob's second date":
            $ segna("ep3_d32_joanie_parla")
            $ jacob_incontri = 1
        "[nome_compagno] out, Jacob's third date":
            $ segna("ep3_d32_joanie_parla")
            $ jacob_incontri = 2
    call expression "ep3_d33"
    $ renpy.notify("DEBUG: fine del giorno 33")
    return


## Dalla console: jump debug_d34
## Giorno 34 da solo: Corruption (chi telefona), Joanie, il gradino di Howard e le pagine di Darius.
label debug_d34:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 33
        for _k, _v in (("amica", 20), ("amico", 20), ("howard", 40)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    menu:
        "Day 34 — Who calls?"
        "Corruption 55 (Sara calls Joanie)":
            $ sara_corruption = 55
        "Corruption 50 (Joanie calls)":
            $ sara_corruption = 50
    menu:
        "Day 34 — Joanie?"
        "Knows about Daniel, talked to [nome_compagno]":
            python:
                segna("ep3_d31_bacio_daniel")
                segna("ep3_d32_joanie_bacio")
                segna("paul_abilitato")
        "Nothing":
            pass
    menu:
        "Day 34 — Howard?"
        "Pyjamas done, Interest 40 (Sara chooses)":
            $ howard_visite = 7
        "Pyjamas done, Savior Complex":
            python:
                howard_visite = 7
                complesso_crocerossina = True
        "Album next":
            $ howard_visite = 5
    menu:
        "Day 34 — Darius?"
        "He read the pages and was right":
            python:
                segna("ep2_d24_darius_pagine")
                segna("ep3_d31_darius_ha_ragione")
        "No pages":
            pass
    call expression "ep3_d34"
    $ renpy.notify("DEBUG: fine del giorno 34")
    return


## Dalla console: jump debug_d35
## Giorno 35 da solo: stato di Daniel (A/B/C), abito del gala, Hugo, brindisi del 32.
label debug_d35:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 34
        for _k, _v in (("daniel", 40), ("editore", 30)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    menu:
        "Day 35 — Daniel?"
        "A: no evening out with him":
            pass
        "B: jazz club on the 24th, no kiss":
            $ ep2_d24_appuntamento = "daniel"
        "B: the restaurant on the 31st, no kiss":
            python:
                ep2_d24_appuntamento = "daniel"
                ep2_d31_appuntamento = "daniel"
                segna("ep3_d31_secondo", "daniel")
                segna("daniel_appuntamento_2")
        "C: kissed him on the 31st":
            python:
                ep2_d24_appuntamento = "daniel"
                ep2_d31_appuntamento = "daniel"
                segna("daniel_appuntamento_2")
                segna("ep3_d31_bacio_daniel")
                segna("bacio_daniel")
    menu:
        "Day 35 — Daniel's interest?"
        "40 (normal)":
            pass
        "60 (dance video possible with the black dress)":
            $ percorso("daniel").interest = 60
    menu:
        "Day 35 — Dress?"
        "Black":
            $ abito_gala = "nero"
        "Blue":
            $ abito_gala = "azzurro"
    menu:
        "Day 35 — Hugo and the toast?"
        "Hugo 8 (caress possible), toast advice given":
            python:
                interest_hugo = 8
                segna("ep3_d32_daniel_brindisi")
        "Hugo 0, no toast call":
            $ interest_hugo = 0
    call expression "ep3_d35"
    $ renpy.notify("DEBUG: fine del giorno 35")
    return


## Dalla console: jump debug_d36
## Giorno 36 da solo: inchiesta, fumo in faccia, fatti del 35 con Daniel, livello di Simon, terzo episodio.
label debug_d36:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 35
        for _k, _v in (("amica", 25), ("daniel", 45), ("howard", 55), ("simon", 35), ("editore", 30)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
        palestra_sessioni = 13
        palestra_ultimo_giorno = 33
        segna("simon_coppia_fatto")
        abito_gala = "nero"
    menu:
        "Day 36 — The investigation?"
        "Active, ready for the club secretary":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti"):
                    segna(_f)
        "Not active":
            pass
    menu:
        "Day 36 — The terrace?"
        "Corruption 52, no smoke yet (Roberta catches up)":
            $ sara_corruption = 52
        "Corruption 60, Roberta on the 33rd (Jessica, step 2)":
            python:
                sara_corruption = 60
                bimbo = 1
                segna("ep3_d33_fumo")
        "Corruption 20 (no smoke)":
            $ sara_corruption = 20
    menu:
        "Day 36 — The 35th with Daniel?"
        "Nothing (lunch with Jessica)":
            pass
        "Danced with Daniel, no kiss":
            $ segna("ep3_d35_ballo", "daniel")
        "First kiss in the garden, two digs at [nome_compagno]":
            python:
                segna("ep3_d35_stato_daniel", "B")
                segna("ep3_d35_bacio_daniel")
                segna("bacio_daniel")
                segna("ep3_d35_sfotto", 2)
        "Second kiss (told Joanie on the 32nd), three digs":
            python:
                segna("ep3_d35_stato_daniel", "C")
                segna("ep3_d31_bacio_daniel")
                segna("ep3_d32_joanie_bacio")
                segna("ep3_d32_joanie_ancora", "si")
                segna("ep3_d35_bacio_daniel")
                segna("bacio_daniel")
                segna("ep3_d35_sfotto", 3)
    menu:
        "Day 36 — Simon?"
        "Bench done on the 33rd (level 4)":
            $ simon_allenamento_livello = 3
        "Squat done (level 3, the bench)":
            $ simon_allenamento_livello = 2
    menu:
        "Day 36 — Joanie and Simon?"
        "Watched on the 17th and 25th, Corruption 75 (special choice)":
            python:
                segna("ep2_d17_ha_guardato_joanie_simon")
                segna("ep2_d25_ha_guardato_joanie_simon")
                sara_corruption = max(sara_corruption, 75)
        "Walked away both times":
            pass
    call expression "ep3_d36"
    $ renpy.notify("DEBUG: fine del giorno 36")
    return


## Dalla console: jump debug_d37
## Giorno 37 da solo: inchiesta (fotografo), Hugo dopo il 35, gradino di Howard e Complesso, Darius.
label debug_d37:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 36
        for _k, _v in (("amica", 25), ("daniel", 45), ("howard", 55), ("simon", 35), ("editore", 30)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
        abito_gala = "nero"
        segna("ep2_d25_hugo_obbedito")
        sara_corruption = 60
    menu:
        "Day 37 — The investigation?"
        "Active, the club secretary done on the 36th":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti", "inchiesta_segretario_magnus"):
                    segna(_f)
        "Not active":
            pass
    menu:
        "Day 37 — Hugo on the 35th?"
        "Nothing past the orders":
            $ segna("ep3_d35_hugo_ordini", 3)
        "The caress and «Open.»":
            python:
                segna("ep3_d35_hugo_ordini", 3)
                segna("ep3_d35_hugo_carezza", 3)
                segna("ep3_d35_hugo_aperto")
        "All the way («Good girl.»)":
            python:
                segna("ep3_d35_hugo_ordini", 3)
                segna("ep3_d35_hugo_carezza", 3)
                segna("ep3_d35_hugo_aperto")
                segna("ep3_d35_hugo_disponibile")
    menu:
        "Day 37 — Howard?"
        "Step 8 done on the 34th, Savior Complex (three jobs)":
            python:
                percorso("howard").incontrato = True
                howard_visite = 8
                complesso_crocerossina = True
                howard_prossima_faccenda = 8
                segna("howard_abito_fatto")
        "Pyjamas done, dress not yet (step 8 today)":
            python:
                howard_visite = 7
        "Step 8 done, no Complex (tea)":
            python:
                howard_visite = 8
                segna("howard_abito_fatto")
    menu:
        "Day 37 — Darius?"
        "Interest 30, second date lived (dinner and invitation)":
            python:
                percorso("amico").incontrato = True
                percorso("amico").interest = 30
                segna("darius_appuntamento_2")
                segna("ep2_d24_darius_pagine")
                segna("ep3_d31_darius_ha_ragione")
        "Interest 10 (just passing)":
            python:
                percorso("amico").incontrato = True
                percorso("amico").interest = 10
    call expression "ep3_d37"
    $ renpy.notify("DEBUG: fine del giorno 37")
    return


## Dalla console: jump debug_d32
## Giorno 32 da solo: che cosa è successo mercoledì, l'inchiesta e il gradino di Howard.
label debug_d32:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 31
        sara_pseudonimo = "Penelope Quill"
        segna("ep2_d28_intimita", "rassicura")
        for _k, _v in (("amica", 20), ("amico", 20), ("daniel", 55), ("ex", 20), ("howard", 55)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
    menu:
        "Day 32 — What happened on the Wednesdays?"
        "Nothing (novel on the 31st)":
            $ segna("ep3_d31_romanzo")
        "Jacob on the 31st":
            $ jacob_incontri = 1
            $ ep2_d31_appuntamento = "ex"
        "Darius: lied on the 24th":
            $ ep2_d24_appuntamento = "amico"
            $ segna("ep2_d24_darius_bugia")
        "Darius: lied both times":
            $ ep2_d24_appuntamento = "amico"
            $ ep2_d31_appuntamento = "amico"
            $ segna("ep2_d24_darius_bugia")
            $ segna("ep3_d31_darius_bugia")
        "Daniel: kiss on the 31st":
            $ ep2_d24_appuntamento = "daniel"
            $ ep2_d31_appuntamento = "daniel"
            $ segna("ep3_d31_bacio_daniel")
    menu:
        "Day 32 — The investigation?"
        "Active, ready for the photographs":
            python:
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata"):
                    segna(_f)
        "Not active":
            pass
    menu:
        "Day 32 — Howard's next step?"
        "The album":
            $ howard_visite = 5
        "The pyjamas (scene A: Corruption 55)":
            $ howard_visite = 6
            $ sara_corruption = 55
        "The pyjamas (scene B)":
            $ howard_visite = 6
    call expression "ep3_d32"
    $ renpy.notify("DEBUG: fine del giorno 32")
    return


## Dalla console: jump debug_d31
## Giorno 31 da solo: un appuntamento a scelta, primo o secondo.
label debug_d31:
    $ debug_azzera_stato()
    python:
        episodio = 3
        giorno = 30
        segna("ep2_d22_josh_dnd")
        for _k, _v in (("amica", 20), ("amico", 20), ("daniel", 49), ("ex", 20), ("simon", 26), ("howard", 20)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
        sara_corruption = 52
        palestra_sessioni = 9
        palestra_ultimo_giorno = 29
        segna("ep2_d24_darius_pagine")
        ep3_articolo_taglio = "personale"
    menu:
        "Day 31 — Who is the date with?"
        "Nobody (novel)":
            pass
        "Daniel, second date (kiss possible)":
            $ ep2_d24_appuntamento = "daniel"
            $ ep2_d31_appuntamento = "daniel"
        "Jacob, second date (pool)":
            $ jacob_incontri = 1
            $ ep2_d31_appuntamento = "ex"
        "Simon, second date (market)":
            $ ep2_d24_appuntamento = "simon"
            $ ep2_d31_appuntamento = "simon"
        "Darius, second date (gallery)":
            $ ep2_d24_appuntamento = "amico"
            $ ep2_d31_appuntamento = "amico"
        "Joanie, second date (concert)":
            $ ep2_d24_appuntamento = "amica"
            $ ep2_d31_appuntamento = "amica"
        "Howard, second date (dinner)":
            $ ep2_d24_appuntamento = "howard"
            $ ep2_d31_appuntamento = "howard"
        "Darius, first date (replay of the 24th)":
            $ ep2_d31_appuntamento = "amico"
    call expression "ep3_d31"
    $ renpy.notify("DEBUG: fine del giorno 31")
    return

## Dalla console: jump debug_d38
## Giorno 38 da solo: chi ha già vissuto il secondo appuntamento scrive la mattina; Howard chiede sul pianerottolo.
label debug_d38:
    $ debug_azzera_stato()
    $ _debug_sera = None
    python:
        episodio = 3
        giorno = 37
        for _k, _v in (("amica", 30), ("daniel", 60), ("howard", 55), ("simon", 50), ("editore", 30), ("amico", 30), ("ex", 52)):
            percorso(_k).incontrato = True
            percorso(_k).interest = _v
            if _k not in rubrica:
                rubrica.append(_k)
        simon_allenamento_livello = 4
        segna("simon_coppia_fatto")
        segna("simon_progressi_fatto")
        segna("ep3_d37_darius_invito", "aperto")
    menu:
        "Day 38 — Who has already had the second date?"
        "Everyone (and Jacob three meetings)":
            python:
                for _f in ("daniel_appuntamento_2", "darius_appuntamento_2", "joanie_appuntamento_2", "simon_appuntamento_2",
                           "howard_appuntamento_2", "jacob_incontro_3"):
                    segna(_f)
                jacob_incontri = 3
        "Darius, invited out loud on the 37th":
            python:
                segna("darius_appuntamento_2")
                segna("ep3_d37_darius_invito", "accettato")
        "Nobody":
            $ segna("ep3_d37_darius_invito", False)
    menu:
        "Day 38 — Corruption?"
        "20 (few kisses)":
            $ sara_corruption = 20
        "60 (kisses, and Daniel's last few inches)":
            $ sara_corruption = 60
        "75 (Joanie asks to be teased)":
            $ sara_corruption = 75
    menu:
        "Day 38 — Daniel kissed before?"
        "Yes, on the 31st":
            python:
                segna("ep3_d31_bacio_daniel")
                segna("bacio_daniel")
        "Never":
            pass
    menu:
        "Day 38 — Howard?"
        "Step 8 done, pyjamas accepted, Savior Complex":
            python:
                howard_visite = 8
                howard_pigiama = "howard"
                complesso_crocerossina = True
        "Step 8 done, pyjamas taken home (quiet dinner)":
            python:
                howard_visite = 8
                howard_pigiama = "sara"
        "Still on the ladder (step 5, the album)":
            $ howard_visite = 5
    menu:
        "Day 38 — Where do we start?"
        "The whole day, from the breakfast":
            pass
        "Straight to the evening: Daniel, third date (V-D1 kiss, V-D2 touch)":
            python:
                ## V-D2 chiede un bacio prima, Interest 55, Corruption 48 e la tappa 6b non fatta.
                segna("daniel_appuntamento_2")
                segna("ep3_d35_bacio_daniel")
                segna("bacio_daniel")
                percorso("daniel").interest = max(percorso("daniel").interest, 60)
                sara_corruption = max(sara_corruption, 60)
                abito_gala = "nero"
                _debug_sera = ("daniel", 3)
        "Straight to the evening: Daniel, third date, never kissed (V-D1 only)":
            python:
                segna("daniel_appuntamento_2")
                percorso("daniel").interest = max(percorso("daniel").interest, 60)
                sara_corruption = max(sara_corruption, 60)
                _debug_sera = ("daniel", 3)
        "Straight to the evening: Simon, third date (V-S1 kiss)":
            python:
                segna("simon_appuntamento_2")
                _debug_sera = ("simon", 3)
        "Straight to the evening: Jacob, fourth meeting (V-J1 kiss)":
            python:
                segna("jacob_incontro_3")
                jacob_incontri = 3
                _debug_sera = ("ex", 4)
        "Straight to the evening: Howard (V-H)":
            python:
                howard_visite = max(howard_visite, 8)
                segna("howard_appuntamento_2")
                _debug_sera = ("howard", 3)
        "Straight to the evening: Joanie, third date":
            python:
                segna("joanie_appuntamento_2")
                _debug_sera = ("amica", 3)
        "Straight to the evening: Darius, third date":
            python:
                segna("darius_appuntamento_2")
                _debug_sera = ("amico", 3)
    if _debug_sera:
        ## Salta il giorno: stesso stato di ep3_d38 a metà pomeriggio, poi la sera scelta e la notte.
        call nuovo_giorno(38, "Somewhere Else Tonight")
        $ ep3_d38_coperta = False
        $ ep2_d38_appuntamento = _debug_sera[0]
        $ segna("ep3_d38_numero", _debug_sera[1])
        $ fascia_corrente = FASCE.index("sera")
        call ep3_d38_uscita
        $ fascia_corrente = FASCE.index("notte")
        if not d38_fuori_casa():
            call ep3_d38_notte
            call ep3_d38_telefono
        $ ambiente(None)
        $ musica(None)
        $ luogo_corrente = ""
    else:
        call expression "ep3_d38"
    $ renpy.notify("DEBUG: fine del giorno 38")
    return
