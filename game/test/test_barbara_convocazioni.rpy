define BARBARA_TEST_SCELTE = {
    1: ["Walk around the desk."],
    2: ["Go and stand behind her."],
    4: ["Choose white."],
    5: ["Lean in and kiss her."],
    6: ["Try the collar and lead.", "Stay a little longer."],
    8: ["Agree."],
    10: ["Let Barbara make the cast.", "Wait until the cast is finished."],
    11: ["Sit with Barbara and tell her."],
    12: ["Let Barbara write it.", "Keep the mark until the shift ends."],
    14: ["Talk about her writing."],
    16: ["Say the words for Barbara."],
    17: ["Change into the dress.", "Keep the dress on until the shift ends."],
    18: ["Kiss Barbara.", "Leave with Barbara's colour."],
    19: ["Change into the dress.", "Keep the dress on until the shift ends."],
}

label test_barbara_convocazioni:
    if _barbara_test_missione not in (2, 8):
        call barbara_ingresso
    call expression MISSIONI_BARBARA[_barbara_test_missione][0]
    $ _barbara_test_prima_fine_turno = _barbara_test_missione in barbara_missioni_completate
    call barbara_fine_turno
    $ segna("test_barbara_finito")
    pause
    return

label test_barbara_sorteggio_reale:
    call barbara_convocazione
    $ segna("test_barbara_finito")
    pause
    return

testsuite barbara_convocazioni:
    ## N-258: firmare senza bacio (30 o 33) non apre le chat intime di Barbara.
    testcase intime_dopo_un_bacio:
        $ debug_azzera_stato()
        $ sara_stagista = True
        $ segna("ep3_d30_contratto_firmato")
        assert eval not tipo_aperto("capa", "Sexting")
        $ segna("bacio_capa")
        assert eval tipo_aperto("capa", "Sexting")

    testcase catalogo:
        $ debug_azzera_stato()
        $ percorso("capa").interest = 50
        $ sara_corruption = 40
        assert eval barbara_missioni_disponibili() == [1, 2, 4, 5, 6, 8, 12, 14, 16, 17, 18, 19]
        $ barbara_completa(4)
        $ barbara_completa(5)
        $ barbara_completa(5)
        assert eval barbara_missioni_completate == [4, 5]
        assert eval 10 in barbara_missioni_disponibili() and 11 in barbara_missioni_disponibili()
        $ percorso("capa").interest = 49
        assert eval 11 not in barbara_missioni_disponibili() and 19 not in barbara_missioni_disponibili()
        ## N-242: niente abiti nei giorni in cui Sara esce prima della fine del turno.
        $ percorso("capa").interest = 50
        $ giorno = 24
        assert eval 17 not in barbara_missioni_disponibili() and 19 not in barbara_missioni_disponibili()
        $ giorno = 30
        assert eval 17 in barbara_missioni_disponibili() and 19 in barbara_missioni_disponibili()

    testcase convocazione_giornaliera:
        $ debug_azzera_stato()
        $ giorno = 19
        $ sara_stagista = True
        $ percorso("capa").interest = 20
        $ sara_corruption = 10
        $ BARBARA_CONVOCAZIONI["probabilita"] = 1.0
        $ _barbara_test_estrazioni = (barbara_sorteggia(), barbara_sorteggia())
        $ giorno = 20
        $ _barbara_test_sabato = barbara_sorteggia()
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.20
        assert eval _barbara_test_estrazioni == (2, None) and _barbara_test_sabato is None

    testcase rifiuto_dopo_sorteggio:
        $ debug_azzera_stato()
        $ giorno = 19
        $ sara_stagista = True
        $ percorso("capa").interest = 25
        $ sara_corruption = 15
        $ barbara_missioni_completate = [2, 8]
        $ BARBARA_CONVOCAZIONI["probabilita"] = 1.0
        $ _barbara_test_scelte = ["Leave it there."]
        $ _test_menu_giorno15(_barbara_test_scelte)
        run Jump("test_barbara_sorteggio_reale")
        advance until eval fatto("test_barbara_finito") timeout 30.0
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.20
        assert eval not _barbara_test_scelte and _barbara_missione == 1
        assert eval barbara_missioni_completate == [2, 8] and barbara_missioni_disponibili() == [1]
        assert eval barbara_sorteggia() is None

    testcase compiti:
        parameter missione = [1, 2, 4, 5, 6, 8, 10, 11, 12, 14, 16, 17, 18, 19]
        $ debug_azzera_stato()
        $ giorno = 29
        $ _barbara_test_missione = missione
        $ barbara_missioni_completate = [4] if missione == 10 else [5] if missione == 11 else []
        $ _barbara_test_scelte = list(BARBARA_TEST_SCELTE[missione])
        $ _test_menu_giorno15(_barbara_test_scelte)
        run Jump("test_barbara_convocazioni")
        advance until eval fatto("test_barbara_finito") timeout 30.0
        assert eval not _barbara_test_scelte and missione in barbara_missioni_completate
        assert eval _barbara_test_prima_fine_turno == (missione not in (12, 17, 19))
        assert eval barbara_impegno_turno is None
        assert eval missione not in (17, 19) or barbara_abiti_ricevuti == [missione]
        assert eval missione != 4 or barbara_colore_body_painting == "bianco"
        assert eval missione != 10 or barbara_ha_calco
        assert eval missione != 14 or barbara_confidenza == "scrittura"
        assert eval missione != 16 or barbara_dichiarazione_sincera is False
        assert eval missione != 18 or barbara_tiene_rossetto is True
        assert eval missione not in (2, 8) or fatto("barbara_missione_%02d_fatta" % missione)

    testcase interruzione:
        parameter missione = [6, 12, 17]
        $ debug_azzera_stato()
        $ giorno = 29
        $ _barbara_test_missione = missione
        $ _barbara_test_scelte = {
            6: ["Try the collar and lead.", "Ask to stop here."],
            12: ["Let Barbara write it.", "Wash it off before leaving."],
            17: ["Change into the dress.", "Change before the end of the shift."],
            }[missione]
        $ _test_menu_giorno15(_barbara_test_scelte)
        run Jump("test_barbara_convocazioni")
        advance until eval fatto("test_barbara_finito") timeout 30.0
        assert eval not _barbara_test_scelte and not barbara_missioni_completate
        assert eval barbara_impegno_turno is None
        assert eval missione != 17 or barbara_abiti_ricevuti == [17]
