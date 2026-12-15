## Giorno 33: giornata intera nei rami principali, terzo incontro con Jacob, Gattina, pista-ponte.

label test_giorno33_intero:
    call ep3_d33
    $ segna("test_giorno33_finito")
    jump test_giorno33_fermo

label test_gattina:
    $ _barbara_missione = 1 if _g33_convocata else None
    call barbara_gattina
    $ segna("test_gattina_finito")
    jump test_giorno33_fermo

label test_giorno33_fermo:
    pause
    jump test_giorno33_fermo

testsuite giorno33:
    testcase giornata:
        parameter ramo = ["scrivania", "fumo50", "firma", "rifiuta", "segreto", "stagista", "gattina", "inchiesta", "jacob1", "jacob2", "jacob3", "jacob3_tardi", "jacob_no", "crocerossina"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 32
        $ telefono_pilota = _test_telefono_chiudi
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.0
        $ _sera_fuori = ramo.startswith("jacob")
        python:
            for _k, _v in (("amica", 20), ("amico", 20), ("ex", 20), ("howard", 55), ("simon", 30), ("capa", 60)):
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
                if _k not in rubrica:
                    rubrica.append(_k)
            sara_stagista = ramo in ("stagista", "gattina")
            sara_corruption = {"fumo50": 50, "firma": 51, "rifiuta": 51, "segreto": 120, "stagista": 60, "gattina": 5}.get(ramo, 20)
            if ramo == "stagista":
                percorso("capa").interest = 50
            palestra_sessioni = 12
            palestra_ultimo_giorno = 31
            segna("simon_coppia_fatto")
            simon_allenamento_livello = 2
            if ramo == "rifiuta":
                segna("ep3_d30_contratto_rifiutato")
            complesso_crocerossina = ramo == "crocerossina"
            if _sera_fuori:
                segna("ep3_d32_joanie_parla")
                jacob_incontri = {"jacob1": 0, "jacob2": 1}.get(ramo, 2)
            if ramo == "inchiesta":
                inchiesta_secondarie_offerte = ()
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto"):
                    segna(_f)
        $ _no = "«No, thanks. I don't smoke.»"
        $ _s33 = {
            "fumo50": ["Go out with them.", _no],
            "firma": ["Go out with them.", _no, "Go up and knock.", "Sign it."],
            "rifiuta": ["Go out with them.", _no, "Go up and knock.", "«I only wanted to know it was still there.»"],
            "segreto": ["Go out with them.", "(secret)", "Put it to your lips.", "Go back to your desk."],
            "stagista": ["Go out with them.", _no],
            "gattina": ["Stay at your desk.", "Go up anyway."],
            "inchiesta": ["Count the faces in the photograph.", "Stay at your desk."],
            }.get(ramo, ["Stay at your desk."])
        $ _s33 += ["Tell her about Howard.", "Show her.", "The heavy ones. With him there."] if ramo == "crocerossina" else ["Keep it to yourself.", "Leave it to him.", "The ones you know."]
        $ _s33 += {
            "jacob1": ["Go.", "Let herself remember them.", "Give him the point, and laugh it off.", "«I should get back.»"],
            "jacob2": ["Go.", "«No bets. Just play.»", "Pot it.", "«One more…»"],
            "jacob3": ["Go.", "«That's half of it.»", "«I should get back.»"],
            "jacob3_tardi": ["Go.", "«I believe you.»", "«Five more minutes.»"],
            "jacob_no": ["Write."],
            }.get(ramo, [])
        $ _test_menu_giorno15(_s33)
        $ _p33 = (valore_interest("ex"), valore_interest("simon"), valore_interest("amica"), sara_corruption, josh_suspicion, sara_confidence)
        run Jump("test_giorno33_intero")
        advance until eval fatto("test_giorno33_finito") timeout 120.0
        $ telefono_pilota = None
        assert eval not _s33
        assert eval giorno == 33 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        assert eval pause_terrazzino == (3 if ramo in ("fumo50", "firma", "rifiuta", "segreto", "stagista") else 2)
        assert eval bimbo == (1 if ramo in ("firma", "rifiuta", "segreto", "stagista") else 0)
        assert eval sara_stagista == (ramo in ("firma", "stagista", "gattina"))
        assert eval bool(fatto("barbara_gattina_te")) == (ramo == "gattina")
        assert eval bool(fatto("inchiesta_registro_ospiti")) == (ramo == "inchiesta")
        assert eval bool(fatto("paul_abilitato")) == _sera_fuori
        assert eval ("All sorted" in repr(chat_log.get("amica", []))) == _sera_fuori
        assert eval bool(fatto("ep3_d33_romanzo")) == (not _sera_fuori or ramo == "jacob_no")
        assert eval ("ep3_d33_uscita" in segreti) == (_sera_fuori and ramo != "jacob_no")
        ## T-072 e N-235: i messaggi del 33 hanno un orario, il segreto non ha la data del giorno di gioco.
        assert eval all(m[3] is not None for k in ("ex", "amica") for m in chat_log.get(k, []) if len(m) >= 5 and m[4] == 33)
        assert eval "33rd" not in segreti.get("ep3_d33_uscita", "")
        assert eval simon_allenamento_livello == 3 and palestra_sessioni == 13
        assert eval tuple(b - a for a, b in zip(_p33, (valore_interest("ex"), valore_interest("simon"), valore_interest("amica"), sara_corruption, josh_suspicion, sara_confidence))) == {"firma": (0, 1, 0, 10, 0, 1), "inchiesta": (0, 1, 0, 0, 0, 2), "jacob1": (3, 1, 0, 1, 0, 0), "jacob2": (2, 1, 0, 1, 2, 0), "jacob3": (1, 1, 0, 1, 0, 1), "jacob3_tardi": (3, 1, 0, 1, 2, 0), "crocerossina": (0, 2, 1, 0, 0, 2)}.get(ramo, (0, 1, 0, 0, 0, 1))

    testcase gattina:
        parameter caso = ["missione2", "missione8", "altra", "soglia", "convocata", "giorno32"]
        $ debug_azzera_stato()
        $ giorno = 32 if caso == "giorno32" else 33
        $ sara_stagista = True
        $ percorso("capa").interest = 50 if caso == "soglia" else 60
        $ sara_corruption = 60
        $ _g33_convocata = caso == "convocata"
        $ _resta = {"missione2": 2, "missione8": 8}.get(caso, 18)
        $ barbara_missioni_completate = [m for m in MISSIONI_BARBARA if m != _resta]
        $ _s33 = {"missione2": ["Go up anyway.", "Go and stand behind her."], "missione8": ["Go up anyway.", "Agree."], "altra": ["Work."]}.get(caso, [])
        $ _test_menu_giorno15(_s33)
        run Jump("test_gattina")
        advance until eval fatto("test_gattina_finito") timeout 60.0
        assert eval not _s33
        assert eval not barbara_visita_spontanea
        assert eval (_resta in barbara_missioni_completate) == (caso in ("missione2", "missione8"))

    testcase ponte:
        $ debug_azzera_stato()
        $ giorno = 33
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata"):
                segna(_f)
        assert eval inchiesta_risolutiva() == "inchiesta_ricevimento_foto"
        $ segna("inchiesta_ricevimento_foto")
        assert eval inchiesta_risolutiva() == "inchiesta_registro"
        $ giorno = 32
        assert eval inchiesta_risolutiva() is None
        $ giorno = 33
        $ segna("inchiesta_registro_ospiti")
        assert eval inchiesta_risolutiva() is None
