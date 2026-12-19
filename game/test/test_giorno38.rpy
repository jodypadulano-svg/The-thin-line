## Giorno 38, «Somewhere Else Tonight»: inviti del mattino, romanzo, le sei serate (Daniel, Darius, Joanie, Simon,
## Howard, Jacob), recupero di una serata precedente, alibi e segreti; poi inchiesta, palestra, telefono e risvegli del 39.

label test_giorno38_intero:
    call ep3_d38
    $ segna("test_giorno38_finito")
    jump test_giorno38_fermo

label test_giorno38_risvegli:
    call howard_prima_notte_risveglio
    call joanie_risveglio
    $ segna("test_giorno38_finito")
    jump test_giorno38_fermo

label test_giorno38_moduli:
    call inchiesta_dawn_cerchio
    call inchiesta_fiori
    call inchiesta_serratura
    $ palestra_generici_svolti = 4
    call palestra_allenamento_generico
    $ segna("test_giorno38_finito")
    jump test_giorno38_fermo

## Le varianti della revisione di coerenza (§11), una di seguito all'altra.
label test_giorno38_varianti:
    call ep3_d38_josh_esce
    call howard_serata_abito
    call ep2_d26_howard_tende
    call ep2_d24_uscita_amico
    call inchiesta_dawn_cerchio
    call appuntamento3_amico
    $ segna("test_giorno38_finito")
    jump test_giorno38_fermo

label test_giorno38_cinque:
    call ep3_d38_cinque
    $ segna("test_giorno38_finito")
    jump test_giorno38_fermo

label test_giorno38_fermo:
    pause
    jump test_giorno38_fermo

init python:
    def _d38_incontra(**interessi):
        for k, v in interessi.items():
            percorso(k).incontrato = True
            percorso(k).interest = v
            if k not in store.rubrica:
                store.rubrica.append(k)

    def _d38_punti():
        return tuple(valore_interest(k) for k in ("daniel", "amico", "amica", "simon", "howard", "ex")) + (
            store.sara_confidence, store.sara_corruption, store.josh_suspicion)

testsuite giorno38:
    testcase giornata:
        parameter ramo = ["romanzo", "daniel_6b", "daniel_primo", "darius_3", "darius_2", "joanie", "simon", "howard", "jacob"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 37
        $ telefono_pilota = _test_telefono_chiudi
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.0
        $ ep2_d24_tiri_forzati = {"howard": False, "mark": False}
        python:
            sara_corruption = 60
            sara_confidence = 40
            josh_suspicion = 10
            if ramo == "romanzo":
                sara_corruption = 10
                _d38_incontra(simon=10)
            if ramo in ("daniel_6b", "daniel_primo"):
                _d38_incontra(daniel=60)
                segna("daniel_appuntamento_2")
            if ramo == "daniel_6b":
                segna("ep3_d31_bacio_daniel")
                segna("bacio_daniel")
            if ramo == "darius_3":
                _d38_incontra(amico=30)
                segna("darius_appuntamento_2")
                segna("ep2_d24_darius_pagine")
                segna("ep3_d37_darius_invito", "accettato")
            if ramo == "darius_2":
                _d38_incontra(amico=15)
                segna("ep2_d24_darius_pagine")
                ep2_d24_appuntamento = "amico"
            if ramo == "joanie":
                _d38_incontra(amica=25, daniel=45)
                segna("joanie_appuntamento_2")
                segna("daniel_appuntamento_2")
                sara_bad_girl = True
            if ramo == "simon":
                _d38_incontra(simon=48)
                segna("simon_appuntamento_2")
                segna("simon_coppia_fatto")
                segna("simon_progressi_fatto")
                simon_allenamento_livello = 4
            if ramo == "howard":
                _d38_incontra(howard=55)
                howard_visite = 8
                howard_pigiama = "howard"
                complesso_crocerossina = True
            if ramo == "jacob":
                _d38_incontra(ex=50)
                jacob_incontri = 3
                segna("jacob_incontro_3")
        $ _s38 = {
            "romanzo": ["Stay at your desk.", "Read it tonight.", "Go home.", "Leave it.", "«Go on, then.»"],
            "daniel_6b": ["«Yes. Tonight.»", "Stay at your desk.", "Save it for another day.", "Go home.",
                "«At a dinner. He was rude about the wine.»", "«The soup.»", "«We could take a better one.»", "«Turn left.»", "Kiss him.",
                "Don't stop him.\n{size=-8}{i}This changes things between Sara and Daniel. For good.{/i}{/size}",
                ## V-D2: un bivio «It feels so wrong. / Let him.» dopo ciascuno dei quattro spezzoni.
                "Let him.", "Let him.", "Let him.", "Let him.",
                "«Just a walk. I couldn't settle.»"],
            "daniel_primo": ["«I'll think about it.»", "Stay at your desk.", "«Yes. Tonight.»", "Save it for another day.", "Go home.",
                "«We're not together. We know each other through work.»", "«You weren't frightened.»", "«He'd say we look nice.»",
                "«Turn left.»", "Cross the room.", "«Just a walk. I couldn't settle.»"],
            "darius_3": ["Go out with them.", "«No, thanks. I don't smoke.»", "Save it for another day.", "Go home.", "Get up."],
            "darius_2": ["Text Darius.", "Stay at your desk.", "Hide it in the bottom drawer.", "Go home.",
                "Play along. Take the next poster.", "«I should get back.»", "«I was at Joanie's.»"],
            "joanie": ["Answer Joanie.", "«Yes. Tonight.»", "Stay at your desk.", "Save it for another day.", "Go home.", "«Daniel.»",
                "Put your feet back in her lap.", "«I undid a button.»", "«Daniel.»", "Leave her there.", "Look a little longer."],
            "simon": ["«Yes. Tonight.»", "Stay at your desk.", "Save it for another day.", "Go to the gym.", "«You. Hold me up.»",
                "Close your eyes.", "«I want to see how far I can go.»", "Have some more stew.", "«I saw you with Joanie.»",
                "«Then leave the second.»", "«Just friends, Simon.»"],
            "howard": ["Put the phone away.", "Stay at your desk.", "Read it tonight.", "Go home.", "«I'll get changed and come over.»",
                "«Just the first act.»", "«...Second drawer?»", "«Wake me if I miss the boat.»"],
            "jacob": ["«Yes. Tonight.»", "Stay at your desk.", "Save it for another day.", "Go home.", "Put it in your bag.",
                "Dance with him.", "Kiss him back.", "Write to Jacob.", "«I was at Joanie's.»"],
            }[ramo]
        $ _test_menu_giorno15(_s38)
        $ _p38 = _d38_punti()
        $ _history_list[:] = []
        run Jump("test_giorno38_intero")
        advance until eval fatto("test_giorno38_finito") timeout 180.0
        $ telefono_pilota = None
        $ ep2_d24_tiri_forzati = {}
        $ _delta38 = tuple(b - a for a, b in zip(_p38, _d38_punti()))
        $ print("D38", ramo, _delta38, len(_s38))
        assert eval not _s38
        assert eval giorno == 38 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        ## Daniel, Darius, Joanie, Simon, Howard, Jacob, Confidence, Corruption, Suspicion.
        assert eval _delta38 == {
            "romanzo": (0, 0, 0, 0, 0, 0, 1, 0, 2),
            "daniel_6b": (7, 0, 0, 0, 0, 0, 2, 9, 2),
            "daniel_primo": (5, 0, 0, 0, 0, 0, 0, 3, 2),
            "darius_3": (0, 2, 0, 0, 0, 0, 1, 0, 0),
            "darius_2": (0, 2, 0, 0, 0, 0, 0, 1, 0),
            "joanie": (1, 0, 7, 0, 0, 0, 0, 4, 0),
            "simon": (0, 0, 0, 11, 0, 0, 0, 4, 0),
            "howard": (0, 0, 0, 0, 5, 0, 0, 2, 0),
            "jacob": (0, 0, 0, 0, 0, 6, 1, 3, 2)}[ramo]
        ## Revisione di coerenza (16/12): la cena da Howard rimanda il libro che Sara voleva leggere stasera.
        assert eval ramo != "howard" or fatto("ep3_d38_magnus_libro") == "rimandato"
        ## Daniel: il pensiero sull'equivoco non compare se ha chiarito; la bugia è «trovata» solo se l'ha indovinata;
        ## la terrazza la ricorda solo chi l'ha baciato il 35 (daniel_6b l'ha baciato il 31).
        $ _testo38 = " ".join(h.what or "" for h in _history_list)
        assert eval ("I forgot to put them right" in _testo38) == (ramo == "daniel_6b")
        assert eval ("She found the lie" in _testo38) == (ramo == "daniel_primo")
        assert eval "from a terrace this time" not in _testo38 and "slower than the other times" not in _testo38
        assert eval ("slower than the last time" in _testo38) == (ramo == "daniel_6b")
        assert eval ("I'm using it to get home" in _testo38) == (ramo == "simon")
        assert eval "Change of plan" not in _testo38
        assert eval ("lying about the chair" in _testo38) == (ramo == "howard")
        assert eval fatto("ep3_d38_numero") == {"romanzo": False, "darius_2": 2, "howard": 1, "jacob": 4}.get(ramo, 3)
        ## Segreto solo quando Josh non sa; chi resta fuori a dormire non ha il rientro.
        assert eval ("ep3_d38_uscita" in segreti) == (ramo in ("daniel_6b", "daniel_primo", "darius_2", "simon", "jacob"))
        assert eval d38_fuori_casa() == (ramo in ("joanie", "howard"))
        assert eval bool(fatto("ep3_d38_tardi")) == (ramo in ("daniel_6b", "daniel_primo", "jacob"))
        assert eval bool(fatto("ep3_d38_articolo"))
        assert eval bool(fatto("daniel_tocco")) == (ramo == "daniel_6b")
        assert eval bool(fatto("bacio_daniel")) == (ramo in ("daniel_6b", "daniel_primo"))
        assert eval bool(fatto("bacio_simon")) == (ramo == "simon") and bool(fatto("bacio_jacob")) == (ramo == "jacob")
        assert eval fatto("ep3_d38_romanzo") == ("tenuto" if ramo == "romanzo" else False)
        assert eval simon_allenamento_livello == (5 if ramo == "simon" else 0)
        ## Jacob aspetta che scriva Sara; scrivergli dal taxi scioglie l'attesa. Il quaderno è a casa.
        assert eval not fatto("jacob_aspetta_sara") and bool(fatto("sara_quaderno")) == (ramo == "jacob")
        ## Chi è rimasto senza risposta riceve un no: nella chat di Daniel, la sera di Joanie.
        assert eval ramo != "joanie" or any("Poor things" in str(r) for r in chat_log.get("daniel", []))

    testcase inviti:
        $ debug_azzera_stato()
        $ giorno = 38
        python:
            _d38_incontra(daniel=45, amico=30, amica=25, simon=40, howard=60, ex=30, editore=40)
            for _f in ("daniel_appuntamento_2", "darius_appuntamento_2", "simon_appuntamento_2", "howard_appuntamento_2"):
                segna(_f)
            ep2_d38_appuntamento = None
        ## Howard e Magnus non scrivono mai; Joanie e Jacob senza l'incontro prima nemmeno.
        assert eval ep3_d38_scrivono() == ["daniel", "amico", "simon"]
        assert eval ep3_d38_invitabili(["daniel", "amico", "simon"]) == ["amica", "howard", "ex"]
        assert eval prossimo_appuntamento("daniel") == 3 and prossimo_appuntamento("amica") == 1 and prossimo_appuntamento("ex") == 1
        ## Jacob si recupera anche dopo uno o due incontri; dal terzo scrive lui.
        $ jacob_incontri = 2
        assert eval "ex" in ep3_d38_invitabili() and d38_invita_testo("ex")[1].startswith("Bring a coat")
        $ jacob_incontri = 1
        assert eval "ex" in ep3_d38_invitabili() and "one drink" not in d38_invita_testo("ex")[0]
        $ jacob_incontri = 3
        assert eval "ex" not in ep3_d38_invitabili()
        $ jacob_incontri = 0
        assert eval d38_ispirazione() == "howard"
        $ percorso("howard").chiuso = True
        assert eval d38_ispirazione() == "daniel"
        $ percorso("howard").chiuso = False
        $ percorso("simon").chiuso = True
        assert eval ep3_d38_scrivono() == ["daniel", "amico"]
        $ ep2_d38_appuntamento = "amico"
        assert eval ep3_d38_scrivono() == [] and ep3_d38_invitabili() == []
        ## Josh sa di Joanie, Howard e del terzo appuntamento con Darius, non del secondo.
        $ segna("ep3_d38_numero", 3)
        assert eval d38_nota() and not d38_segreta()
        $ segna("ep3_d38_numero", 2)
        assert eval d38_segreta()

    testcase inchiesta:
        $ debug_azzera_stato()
        $ giorno = 38
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                       "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti"):
                segna(_f)
        ## Il cerchio nero c'è anche senza il segretario (solo di lunedì) e il fotografo.
        assert eval inchiesta_risolutiva() == "inchiesta_dawn_cerchio"
        assert eval not {"inchiesta_fiori", "inchiesta_serratura"} & set(inchiesta_secondarie_disponibili()[1])
        $ segna("inchiesta_lampione_visto")
        $ segna("inchiesta_appartamento")
        assert eval {"inchiesta_fiori", "inchiesta_serratura"} <= set(inchiesta_secondarie_disponibili()[1])
        ## Con il segretario fatto viene prima il fotografo del 37.
        $ segna("inchiesta_segretario_magnus")
        assert eval inchiesta_risolutiva() == "inchiesta_fotografo_gaston"
        $ segna("inchiesta_fotografo_magnus")
        $ segna("inchiesta_dawn_cerchio")
        $ segna("inchiesta_fiori_lampione")
        $ segna("inchiesta_serratura_nadia")
        assert eval inchiesta_risolutiva() is None
        assert eval not {"inchiesta_fiori", "inchiesta_serratura"} & set(inchiesta_secondarie_disponibili()[1])
        $ giorno = 37
        $ segna("inchiesta_dawn_cerchio", False)
        assert eval inchiesta_risolutiva() is None

    testcase telefono:
        ## Dopo il bacio Jacob non scrive per primo; dopo «Just friends» Simon scrive solo da amico.
        $ debug_azzera_stato()
        $ giorno = 39
        python:
            _d38_incontra(ex=70, simon=70)
            sara_corruption = 60
            _d38_romantico = type("D", (), {"chiave": "simon", "tipo": "Romantic"})()
            _d38_amico = type("D", (), {"chiave": "simon", "tipo": "Friendly"})()
            _d38_jacob = type("D", (), {"chiave": "ex", "tipo": "Casual"})()
        assert eval prende_iniziativa(_d38_romantico) and prende_iniziativa(_d38_jacob)
        $ segna("simon_solo_amici")
        $ segna("jacob_aspetta_sara")
        assert eval not prende_iniziativa(_d38_romantico) and prende_iniziativa(_d38_amico) and not prende_iniziativa(_d38_jacob)
        $ msg("sara", "Hello.", premia_avvio=False) if chat_aperta else segna("jacob_aspetta_sara", False)
        assert eval prende_iniziativa(_d38_jacob)
        assert eval len(D38_INVITI) == len(D38_SI) == len(D38_NO) == 5 and D38_ORA_INVITO < 12 * 60 < D38_ORA_RIPENSA

    testcase risvegli:
        ## I due risvegli li chiama il 39: qui si controlla solo che girino.
        $ debug_azzera_stato()
        $ giorno = 39
        python:
            _d38_incontra(howard=60, amica=40)
            segna("ep3_d38_notte_howard")
            segna("ep3_d38_notte_joanie")
        $ _s38 = []
        $ _test_menu_giorno15(_s38)
        run Jump("test_giorno38_risvegli")
        advance until eval fatto("test_giorno38_finito") timeout 60.0
        assert eval not in_retroscena

    testcase varianti:
        $ debug_azzera_stato()
        $ giorno = 38
        python:
            _d38_incontra(howard=20, amico=20)
            howard_visite = 7
            ep2_d38_appuntamento = "amico"
            for _f in ("ep3_d37_rifiuta_howard", "inchiesta_prestito_nadia"):
                segna(_f)
            segna("ep3_d38_numero", 3)
        $ _s38 = ["«I'm tired, Howard.»", "Thank him and go.", "Talk about the book.", "«I should get back.»", "Wave and go.", "Get up."]
        $ _test_menu_giorno15(_s38)
        $ _history_list[:] = []
        run Jump("test_giorno38_varianti")
        advance until eval fatto("test_giorno38_finito") timeout 90.0
        ## Il vestito rifiutato vale una cena tranquilla: +1, più +1 delle tende.
        assert eval fatto("ep3_d38_howard_serata") == "tranquilla" and valore_interest("howard") == 22
        $ _testo38 = " ".join(h.what or "" for h in _history_list)
        $ print("D38 varianti", [t for t in ("Change of plan", "It's another time", "been a long day", "Biscuits on a Wednesday", "You again", "settled on something with pockets") if t not in _testo38])
        assert eval all(t in _testo38 for t in ("Change of plan", "It's another time", "been a long day", "Biscuits on a Wednesday", "You again", "settled on something with pockets"))
        assert eval not any(t in _testo38 for t in ("There was a programme on", "waiting for me", "Twice in", "looked at in"))

    testcase in_sospeso:
        ## Due «ci penso» anche alle 17: tutti e due ricevono il no.
        $ debug_azzera_stato()
        $ giorno = 38
        $ _d38_incontra(daniel=45, simon=40)
        $ _d38_in_sospeso = ["daniel", "simon"]
        $ _s38 = ["Answer Daniel.", "«I'll think about it.»", "«I'll think about it.»"]
        $ _test_menu_giorno15(_s38)
        run Jump("test_giorno38_cinque")
        advance until eval fatto("test_giorno38_finito") timeout 60.0
        assert eval not _d38_in_sospeso and ep2_d38_appuntamento is None
        assert eval all(any("Not tonight." in str(r) for r in chat_log.get(k, [])) for k in ("daniel", "simon"))

    testcase moduli:
        ## Le tre piste nuove e il quinto allenamento generico, giocati di fila.
        $ debug_azzera_stato()
        $ giorno = 38
        $ _s38 = []
        $ _test_menu_giorno15(_s38)
        run Jump("test_giorno38_moduli")
        advance until eval fatto("test_giorno38_finito") timeout 60.0
        assert eval fatto("inchiesta_dawn_cerchio") and fatto("inchiesta_fiori_lampione") and fatto("inchiesta_serratura_nadia")
        assert eval palestra_generici_svolti == 5
