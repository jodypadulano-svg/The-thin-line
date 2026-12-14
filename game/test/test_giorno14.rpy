## Test del giorno 14: pranzo delle due famiglie (Hugo, Sally, Samantha), sblocco del
## telefono, Darius al supermercato e il maglione di Joanie solo se Sara ha risposto
## «forse» o «no» a Daniel il 13. Usa _test_menu_giorno15 (test_giorno15.rpy).

label test_giorno14:
    call ep2_d14
    $ segna("test_giorno14_finito")
    pause
    return

testsuite giorno14:
    testcase bivi:
        parameter ramo = ["difende", "lascia", "sorride"]
        parameter cerniera = [False, True]
        $ debug_azzera_stato()
        $ segna("ep1_d7_scrive", ramo == "difende")
        $ segna("ep1_d11_pranzo_sola", ramo == "sorride")
        $ segna("ep1_d13_difende_josh", ramo == "difende")
        $ segna("ep1_d13_tace", ramo == "lascia")
        $ segna("ep1_d13_sorride", ramo == "sorride")
        $ segna("ep1_d13_cerniera", cerniera)
        $ segna("ep1_d13_cerniera_da_sola", not cerniera)
        $ segna("ep1_d13_magnus_pagine", ramo == "difende")
        $ _d14_scelte = {
            "difende": ["Tell Hugo what [nome_compagno] did on Harrow.", "Tell Sally she likes the dress as it is.", "Take Samantha up on it."],
            "lascia": ["Let the remark pass.", "Lower her eyes and take the plate.", "Thank Samantha and decline."],
            "sorride": ["Smile at Hugo's joke.", "Tell Sally she likes the dress as it is.", "Thank Samantha and decline."],
            }[ramo]
        $ _test_menu_giorno15(_d14_scelte)
        ## Il maglione arriva solo dopo un «no» o un «forse» a Daniel al giorno 13.
        $ segna("ep1_d13_pranzo_no", ramo == "difende")
        $ segna("ep1_d13_pranzo_forse", ramo == "sorride")
        $ _d14_josh = valore_interest("josh")
        $ _d14_darius = valore_interest("amico")
        $ _d14_conf = sara_confidence
        $ segna("test_giorno14_finito", False)
        run Jump("test_giorno14")
        advance until screen "telefono" timeout 120.0
        assert eval telefono_minuti_ora == 14 * 1440 + 22 * 60 and telefono_minuti_rimasti() == 60
        click "Go to bed"
        advance until eval fatto("test_giorno14_finito") timeout 120.0
        assert eval not _d14_scelte
        assert eval telefono_libero and not telefono_minuti_attivo()
        assert eval not fatto("ep2_pagine_magnus") and not fatto("ep2_d15_josh_letto_di_nascosto")
        assert eval valore_interest("josh") == _d14_josh + {"difende": 3, "lascia": 0, "sorride": -2}[ramo]
        assert eval sara_confidence == _d14_conf + {"difende": 2, "lascia": 0, "sorride": 1}[ramo]
        assert eval valore_interest("amico") == _d14_darius + 2
        assert eval fatto("ep2_d14_shopping_samantha") == (ramo == "difende")
        assert eval fatto("ep2_d14_maglione_ordinato") == (ramo != "lascia")
        ## T-057: la chat del maglione ha l'ora della scena, prima della sessione delle 22.
        assert eval ramo == "lascia" or next(m for m in chat_log["amica"] if m[1].startswith("sunday check-in"))[3:] == (D14_ORA_MAGLIONE, 14)
        assert eval not in_retroscena
