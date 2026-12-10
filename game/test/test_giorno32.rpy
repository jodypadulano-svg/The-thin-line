## Giorno 32 (in lavorazione): confronto sulle bugie di Darius e confidenza a Joanie sul bacio.

label test_giorno32:
    call ep3_d32_darius_confronto
    call ep3_d32_joanie_bacio
    ## Una seconda chiamata non deve ripetere né scene né punti.
    call ep3_d32_darius_confronto
    call ep3_d32_joanie_bacio
    $ segna("test_giorno32_finito")
    jump test_giorno32_fermo

label test_giorno32_fermo:
    pause
    jump test_giorno32_fermo

testsuite giorno32:
    testcase darius:
        parameter caso = ["mai", "una_vera", "due_vere", "solo_24", "solo_31", "due_una_24", "due_una_31", "due_bugie", "vecchio_save", "altra_persona"]
        $ debug_azzera_stato()
        $ giorno = 32
        python:
            if caso in ("una_vera", "due_vere", "solo_24", "due_una_24", "due_una_31", "due_bugie", "vecchio_save"):
                ep2_d24_appuntamento = "amico"
            if caso in ("due_vere", "solo_31", "due_una_24", "due_una_31", "due_bugie"):
                ep2_d31_appuntamento = "amico"
            if caso in ("solo_24", "due_una_24", "due_bugie"):
                segna("ep2_d24_darius_bugia")
            if caso in ("solo_31", "due_una_31", "due_bugie"):
                segna("ep3_d31_darius_bugia")
            if caso == "vecchio_save":
                segna("ep2_d24_scusa_joanie")
            if caso == "altra_persona":
                ep2_d24_appuntamento = "simon"
                segna("ep2_d24_scusa_joanie")
        $ _d32_n = {"solo_24": 1, "solo_31": 1, "due_una_24": 1, "due_una_31": 1, "due_bugie": 2, "vecchio_save": 1}.get(caso, 0)
        $ _d32_scelte = [{"solo_24": "Play it down.", "due_bugie": "Get defensive."}.get(caso, "Admit it and say sorry.")] if _d32_n else []
        $ _test_menu_giorno15(_d32_scelte)
        $ _d32_susp = josh_suspicion
        $ _d32_corr = sara_corruption
        run Jump("test_giorno32")
        advance until eval fatto("test_giorno32_finito") timeout 60.0
        assert eval not _d32_scelte
        assert eval josh_suspicion - _d32_susp == 2 * _d32_n
        assert eval sara_corruption == _d32_corr
        assert eval bool(fatto("ep3_d32_darius_confronto")) == (_d32_n > 0)
        assert eval not fatto("ep3_d32_joanie_bacio")

    testcase joanie:
        parameter caso = ["nessun_bacio", "non_so", "si"]
        $ debug_azzera_stato()
        $ giorno = 32
        $ ep2_d31_appuntamento = "daniel"
        $ segna("ep3_d31_bacio_daniel", caso != "nessun_bacio")
        $ _d32_scelte = {"non_so": ["«I don't know.»"], "si": ["«Yes.»"]}.get(caso, [])
        $ _test_menu_giorno15(_d32_scelte)
        $ _d32_prima = (valore_interest("amica"), valore_interest("daniel"), sara_corruption, josh_suspicion)
        run Jump("test_giorno32")
        advance until eval fatto("test_giorno32_finito") timeout 60.0
        assert eval not _d32_scelte
        assert eval bool(fatto("ep3_d32_joanie_bacio")) == (caso != "nessun_bacio")
        assert eval tuple(b - a for a, b in zip(_d32_prima, (valore_interest("amica"), valore_interest("daniel"), sara_corruption, josh_suspicion))) == {"non_so": (1, 0, 0, 0), "si": (1, 1, 1, 0)}.get(caso, (0, 0, 0, 0))
