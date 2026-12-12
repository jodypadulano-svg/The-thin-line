## Giorno 34: telefonata, boutique e abito, Howard (step 8 o gradino precedente), Darius, reading.

label test_giorno34_intero:
    call ep3_d34
    $ segna("test_giorno34_finito")
    jump test_giorno34_fermo

label test_giorno34_fermo:
    pause
    jump test_giorno34_fermo

testsuite giorno34:
    testcase giornata:
        parameter ramo = ["azzurro", "nero_crocerossina", "stanca", "rifiuta_porta", "senza_howard"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 33
        $ telefono_pilota = _test_telefono_chiudi
        python:
            for _k, _v in (("amica", 20), ("amico", 20), ("howard", 40)):
                percorso(_k).incontrato = ramo != "senza_howard" or _k != "howard"
                percorso(_k).interest = _v
                if _k not in rubrica:
                    rubrica.append(_k)
            sara_corruption = 55 if ramo == "azzurro" else 20
            howard_visite = 0 if ramo == "rifiuta_porta" else 7
            complesso_crocerossina = ramo == "nero_crocerossina"
            if ramo == "nero_crocerossina":
                segna("ep3_d31_bacio_daniel")
                segna("ep3_d32_joanie_bacio")
                segna("paul_abilitato")
            if ramo == "azzurro":
                segna("ep2_d24_darius_pagine")
                segna("ep3_d31_darius_ha_ragione")
        $ _s34 = {
            "azzurro": ["The blue one.", "Go in.", "Open up.", "Go home."],
            "nero_crocerossina": ["Laugh.", "The black one.", "Keep it vague.", "Walk for a bit."],
            "stanca": ["The blue one.", "«I'm tired, Howard.»", "Keep it vague.", "Go home."],
            "rifiuta_porta": ["The black one.", "«Not today, Howard.»", "Open up.", "Walk for a bit."],
            "senza_howard": ["The black one.", "Open up.", "Go home."],
            }[ramo]
        $ _test_menu_giorno15(_s34)
        $ _p34 = (valore_interest("howard"), valore_interest("amico"), interest_josh, sara_corruption)
        run Jump("test_giorno34_intero")
        advance until eval fatto("test_giorno34_finito") timeout 120.0
        $ telefono_pilota = None
        assert eval not _s34
        assert eval giorno == 34 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        assert eval abito_gala == ("azzurro" if ramo in ("azzurro", "stanca") else "nero")
        assert eval bool(fatto("ep3_d34_chiama_sara")) == (ramo == "azzurro")
        assert eval bool(fatto("howard_abito_fatto")) == (ramo in ("azzurro", "nero_crocerossina"))
        assert eval howard_visite == {"azzurro": 8, "nero_crocerossina": 8, "stanca": 7, "rifiuta_porta": 0, "senza_howard": 7}[ramo]
        assert eval tuple(b - a for a, b in zip(_p34, (valore_interest("howard"), valore_interest("amico"), interest_josh, sara_corruption))) == {
            "azzurro": (2, 2, 2, 0),
            "nero_crocerossina": (3, 0, 1, 2),
            "stanca": (0, 0, 2, 0),
            "rifiuta_porta": (0, 2, 1, 1),
            "senza_howard": (0, 2, 2, 1),
            }[ramo]
