## Giorno 36: inchiesta (segretario del circolo) o pezzo sul ricevimento, terrazzino col fumo in faccia a step,
## pranzo con Jessica o con Joanie (fatti del 35), bilancia, livelli 3 e 4 di Simon, generico,
## terzo episodio Simon–Joanie con e senza scelta speciale, cena di Josh o romanzo.

label test_giorno36_intero:
    call ep3_d36
    $ segna("test_giorno36_finito")
    jump test_giorno36_fermo

label test_giorno36_fermo:
    pause
    jump test_giorno36_fermo

testsuite giorno36:
    testcase giornata:
        parameter ramo = ["base", "inchiesta", "jessica_fumo", "soglia55", "bacio_b", "bacio_c"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 35
        $ telefono_pilota = _test_telefono_chiudi
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.0
        python:
            for _k, _v in (("amica", 25), ("daniel", 45), ("simon", 30)):
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
                if _k not in rubrica:
                    rubrica.append(_k)
            palestra_sessioni = 13
            palestra_ultimo_giorno = 33
            segna("simon_progressi_fatto")
            abito_gala = "nero" if ramo == "bacio_c" else "azzurro"
            sara_corruption = {"inchiesta": 52, "jessica_fumo": 60, "soglia55": 55, "bacio_b": 75, "bacio_c": 75}.get(ramo, 20)
            if ramo in ("bacio_b", "bacio_c"):
                ## Niente allenamento in coppia: il generico (e la bilancia sulla bilancia vera).
                percorso("simon").interest = 10
                segna("ep2_d17_ha_guardato_joanie_simon")
                segna("ep2_d25_ha_guardato_joanie_simon")
            else:
                segna("simon_coppia_fatto")
                simon_allenamento_livello = 3 if ramo in ("inchiesta", "jessica_fumo") else 2
            if ramo in ("jessica_fumo", "soglia55"):
                bimbo = 1
                segna("ep3_d33_fumo")
            if ramo == "jessica_fumo":
                segna("ep3_d35_ballo", "daniel")
            if ramo == "bacio_b":
                segna("ep3_d35_stato_daniel", "B")
                segna("ep3_d35_bacio_daniel")
                segna("bacio_daniel")
                segna("ep3_d35_sfotto", 2)
            if ramo == "bacio_c":
                segna("ep3_d35_stato_daniel", "C")
                segna("ep3_d31_bacio_daniel")
                segna("ep3_d32_joanie_bacio")
                segna("ep3_d32_joanie_ancora", "si")
                segna("ep3_d35_bacio_daniel")
                segna("bacio_daniel")
                segna("ep3_d35_sfotto", 3)
            if ramo == "inchiesta":
                inchiesta_secondarie_offerte = ()
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti"):
                    segna(_f)
        $ _s36 = {
            "base": ["Stay at your desk.", "Walk past it.", "The ones you know.", "Go.", "Stay with him."],
            "inchiesta": ["Ring the rowing club. It's Monday.", "Go out with them.", "«No, thanks… Not today.»", "Walk past it.",
                "«Show me. Put them where they go.»", "Stay a moment.", "Write."],
            "jessica_fumo": ["Go out with them.", "«No, thanks. I don't smoke.»", "Walk past it.", "Fix it in the mirror.", "Go.", "Stay with him."],
            "soglia55": ["Go out with them.", "«No, thanks. I don't smoke.»", "Weigh yourself.", "The ones you know.", "Go.", "Stay with him."],
            "bacio_b": ["Stay at your desk.", "Weigh yourself.", "Stay a moment.", "Stay. All the way.", "Stay with him."],
            "bacio_c": ["Stay at your desk.", "Walk past it.", "Stay a moment.", "Go now.", "Write."],
            }[ramo]
        $ _test_menu_giorno15(_s36)
        $ _p36 = (valore_interest("simon"), valore_interest("amica"), sara_corruption, sara_confidence, josh_suspicion)
        run Jump("test_giorno36_intero")
        advance until eval fatto("test_giorno36_finito") timeout 120.0
        $ telefono_pilota = None
        assert eval not _s36
        assert eval giorno == 36 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        assert eval pause_terrazzino == (3 if ramo in ("inchiesta", "jessica_fumo", "soglia55") else 2)
        assert eval bimbo == {"inchiesta": 1, "jessica_fumo": 2, "soglia55": 1}.get(ramo, 0)
        assert eval (fatto("ep3_d36_fumo") or 0) == {"inchiesta": 1, "jessica_fumo": 2}.get(ramo, 0)
        assert eval bool(fatto("inchiesta_segretario_magnus")) == (ramo == "inchiesta")
        assert eval bool(fatto("ep3_d36_joanie_pranzo")) == (ramo in ("jessica_fumo", "bacio_b", "bacio_c"))
        assert eval simon_allenamento_livello == {"inchiesta": 4, "jessica_fumo": 4, "base": 3, "soglia55": 3}.get(ramo, 0)
        assert eval palestra_sessioni == 14 and palestra_bilancia_volte == 1
        assert eval bool(fatto("ep3_d36_ha_guardato_joanie_simon")) == (ramo in ("inchiesta", "bacio_b", "bacio_c"))
        assert eval bool(fatto("ep3_d36_joanie_simon_speciale")) == (ramo == "bacio_b")
        assert eval bool(fatto("ep3_d36_romanzo")) == (ramo in ("inchiesta", "bacio_c"))
        assert eval tuple(b - a for a, b in zip(_p36, (valore_interest("simon"), valore_interest("amica"), sara_corruption, sara_confidence, josh_suspicion))) == {
            "base": (1, 0, 0, 0, 0), "inchiesta": (2, 0, 0, 2, 0), "jessica_fumo": (1, 0, 0, 0, 0), "soglia55": (1, 0, 0, 0, 0),
            "bacio_b": (2, 2, 5, 0, 0), "bacio_c": (0, 0, 0, 1, 0)}[ramo]

    testcase inchiesta:
        $ debug_azzera_stato()
        $ giorno = 35
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio",
                       "inchiesta_enoteca_fermata", "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti"):
                segna(_f)
        assert eval inchiesta_risolutiva() is None
        assert eval "inchiesta_viaggio" not in inchiesta_secondarie_disponibili()[1]
        $ giorno = 36
        assert eval inchiesta_risolutiva() == "inchiesta_segretario"
        ## N-D36-2: il viaggio solo dopo il trasloco (l'appartamento).
        assert eval "inchiesta_viaggio" not in inchiesta_secondarie_disponibili()[1]
        $ segna("inchiesta_appartamento")
        assert eval "inchiesta_viaggio" in inchiesta_secondarie_disponibili()[1]
        ## N-D36-3: il segretario c'è solo il lunedì.
        $ giorno = 37
        assert eval inchiesta_risolutiva() is None
        $ giorno = 43
        assert eval inchiesta_risolutiva() == "inchiesta_segretario"
        $ giorno = 36
        $ segna("inchiesta_segretario_magnus")
        $ segna("inchiesta_viaggio_nadia")
        assert eval inchiesta_risolutiva() is None
        assert eval "inchiesta_viaggio" not in inchiesta_secondarie_disponibili()[1]

    testcase revisione:
        ## N-D36-1: niente abiti di Barbara il 36 (pranzo al caffè con Joanie).
        assert eval 36 in BARBARA_GIORNI_FUORI
        ## T-D36-1: il 36 Daniel non scrive per primo.
        assert eval ENTRATE["daniel"][2].get(36) == 0.0
        ## T-D36-2: «I saw you. Twice.» non si apre dopo lo spinning.
        $ debug_azzera_stato()
        $ giorno = 36
        $ segna("ep2_d17_ha_guardato_joanie_simon")
        $ segna("ep2_d25_ha_guardato_joanie_simon")
        assert eval eval(DISCORSI["amica_t10"].se)
        $ segna("ep3_d36_visto_joanie_simon")
        assert eval not eval(DISCORSI["amica_t10"].se)
        assert eval eval(DISCORSI["amica_t10"].scade)
