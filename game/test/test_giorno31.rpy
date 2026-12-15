## Giorno 31 · «Called Shot». Scheda: docs/narrative/giorno31-scheda-2026-12-09.md.

label test_giorno31:
    call ep3_d31
    $ segna("test_giorno31_finito")
    jump test_giorno31_fermo

label test_giorno31_fermo:
    pause
    jump test_giorno31_fermo

testsuite giorno31:
    ## N-251: C3 di Simon (il posto degli hamburger) non esce dopo la prima uscita con lui.
    testcase simon_c3_dopo_uscita:
        $ debug_azzera_stato()
        $ ep2_d24_appuntamento = None
        assert eval discorso_contesto_ok(DISCORSI["simon_c3"])
        $ ep2_d24_appuntamento = "simon"
        assert eval not discorso_contesto_ok(DISCORSI["simon_c3"])
        $ ep2_d24_appuntamento = "daniel"
        $ segna("ep3_d31_primo", "simon")
        assert eval not discorso_contesto_ok(DISCORSI["simon_c3"])

    testcase primo_o_secondo:
        $ debug_azzera_stato()
        assert eval ep3_d31_primo_appuntamento("ex")
        $ jacob_incontri = 1
        assert eval not ep3_d31_primo_appuntamento("ex")
        assert eval ep3_d31_primo_appuntamento("amico")
        $ ep2_d24_appuntamento = "amico"
        assert eval not ep3_d31_primo_appuntamento("amico")
        assert eval ep3_d31_primo_appuntamento("daniel")

    testcase piste_enoteca:
        $ debug_azzera_stato()
        $ giorno = 31
        $ inchiesta_secondarie_offerte = ()
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio",
                       "ep2_d23_nadia_versione_ufficiale", "inchiesta_cronista", "inchiesta_roberta",
                       "inchiesta_lampione_vuoto", "inchiesta_foto_archivio", "inchiesta_fotografo_auto",
                       "inchiesta_altro_quotidiano"):
                segna(_f)
        assert eval inchiesta_azioni() == ["inchiesta_enoteca", "inchiesta_biglietto_anonimo"]
        $ segna("inchiesta_enoteca_fermata")
        assert eval inchiesta_azioni() == ["inchiesta_biglietto_anonimo"]
        $ giorno = 30
        assert eval inchiesta_azioni() == []

    testcase giorno_intero:
        parameter ramo = ["romanzo", "daniel", "jacob", "darius_primo", "darius_bugia", "joanie"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 30
        $ telefono_pilota = _test_telefono_chiudi
        $ ep2_d24_tiri_forzati = {"howard": False, "mark": False}
        $ segna("ep2_d22_josh_dnd")
        $ sara_stagista = False
        $ sara_corruption = 50
        $ ep3_articolo_taglio = "convenzionale" if ramo.startswith("darius") else "personale"
        $ segna("ep2_d24_darius_pagine", not ramo.startswith("darius"))
        python:
            for _k, _v in (("amico", 20), ("daniel", 49), ("ex", 20), ("simon", 26), ("amica", 20)):
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
                rubrica.append(_k)
        ## Il primo allenamento in coppia è già fatto, la lat machine anche: il 31 tocca al goblet squat.
        $ segna("simon_coppia_fatto")
        $ simon_allenamento_livello = 1
        $ palestra_sessioni = 9
        $ palestra_ultimo_giorno = 29
        python:
            if ramo == "daniel":
                ep2_d24_appuntamento = "daniel"
                ep2_d31_appuntamento = "daniel"
            elif ramo == "jacob":
                jacob_incontri = 1
                ep2_d31_appuntamento = "ex"
            elif ramo.startswith("darius"):
                ep2_d31_appuntamento = "amico"
            elif ramo == "joanie":
                ep2_d24_appuntamento = "amica"
                ep2_d31_appuntamento = "amica"
        $ _d31_scelte = {
            "romanzo": ["Defend it.", "«You're right. That's exactly it.»", "Go to the gym.", "«Count them for me. Out loud.»"],
            "daniel": ["Accept the cut.", "«You're wrong. She loves him.»", "Go home.", "Leave Joanie out of it.",
                       "Laugh and tell him about the shelves.", "«One more…»", "Think of the shower tap.", "«Turn it up.»",
                       "Call him back and kiss him.", "«I was at Joanie's.»"],
            "jacob": ["Defend it.", "«You're right. That's exactly it.»", "Go home.", "Leave Joanie out of it.",
                      "«Deal.»", "Miss it. Badly.", "«I should get back.»"],
            "darius_primo": ["«Give me an hour. I'll redo the opening.»", "Go home.", "Leave Joanie out of it.",
                             "Ask him about himself.", "«I should get back.»", "Wave and go.", "«I was out with Darius.»"],
            "darius_bugia": ["«Give me an hour. I'll redo the opening.»", "Go home.", "Leave Joanie out of it.",
                             "Ask him about himself.", "«I should get back.»", "Wave and go.", "«I was at Joanie's.»"],
            "joanie": ["Defend it.", "«You're right. That's exactly it.»", "Go home.", "Let her stay there."],
            }[ramo]
        $ _test_menu_giorno15(_d31_scelte)
        $ _d31_corr = sara_corruption
        $ _d31_conf = sara_confidence
        $ _d31_daniel = valore_interest("daniel")
        $ _d31_ex = valore_interest("ex")
        $ _d31_amico = valore_interest("amico")
        $ _d31_amica = valore_interest("amica")
        $ _d31_simon = valore_interest("simon")
        $ _d31_susp = josh_suspicion
        run Jump("test_giorno31")
        advance until eval fatto("test_giorno31_finito") timeout 90.0
        $ telefono_pilota = None
        assert eval not _d31_scelte
        assert eval episodio == 3 and giorno == 31
        assert eval fascia_corrente == FASCE.index("notte")
        assert eval bool(fatto("ep3_d31_dedica_difesa")) == (ramo in ("romanzo", "jacob", "joanie"))
        assert eval bool(fatto("ep3_d31_dedica_tagliata")) == (ramo == "daniel")
        assert eval bool(fatto("ep3_d31_attacco_riscritto")) == ramo.startswith("darius")
        assert eval bool(fatto("ep3_d31_darius_ha_ragione")) == (ramo in ("romanzo", "jacob", "joanie"))
        assert eval bool(fatto("ep3_d31_romanzo")) == (ramo == "romanzo")
        assert eval simon_allenamento_livello == (2 if ramo == "romanzo" else 1)
        assert eval valore_interest("simon") - _d31_simon == (2 if ramo == "romanzo" else 0)
        assert eval sara_confidence - _d31_conf == (1 if ramo == "romanzo" else 0)
        assert eval sara_corruption - _d31_corr == {"romanzo": 0, "darius_primo": 0, "daniel": 2, "jacob": 2}.get(ramo, 1)
        assert eval valore_interest("daniel") - _d31_daniel == (9 if ramo == "daniel" else 0)
        assert eval ep3_d31_daniel_punti == (8 if ramo == "daniel" else 0)
        assert eval bool(fatto("bacio_daniel")) == (ramo == "daniel")
        ## N-247: tappe per tutti i percorsi; dopo il bacio la tappa 3 di Daniel ha un testo.
        assert eval all(k in TAPPE for k in percorsi)
        assert eval ramo != "daniel" or (percorso("daniel").tappa == 3 and testo_tappa(percorso("daniel")) != "")
        assert eval jacob_incontri == (2 if ramo == "jacob" else 0)
        assert eval valore_interest("ex") - _d31_ex == (3 if ramo == "jacob" else 0)
        assert eval valore_interest("amico") - _d31_amico == {"romanzo": 1, "jacob": 1, "joanie": 1, "darius_primo": 1, "darius_bugia": 1}.get(ramo, 0)
        assert eval valore_interest("amica") - _d31_amica == (2 if ramo == "joanie" else 0)
        assert eval fatto("ep3_d31_primo") == ("amico" if ramo.startswith("darius") else False)
        assert eval bool(fatto("ep3_d31_darius_bugia")) == (ramo == "darius_bugia")
        assert eval ("ep3_d31_uscita" in segreti) == (ramo not in ("romanzo", "darius_primo"))
        assert eval fatto("ep3_d31_secondo") == {"daniel": "daniel", "jacob": "ex", "joanie": "amica"}.get(ramo, False)
        assert eval josh_suspicion - _d31_susp == (2 if ramo == "daniel" else 0)
        ## T-070: i messaggi del 31 hanno tutti un orario; la riga della notte alle 23:25.
        assert eval all(m[3] is not None for k in ("amica", "amico", "daniel", "howard", "simon", "ex") for m in chat_log.get(k, []) if len(m) >= 5 and m[4] == 31)
        assert eval ramo == "romanzo" or any(m[3] == D31_ORA_NOTTE for m in chat_log.get(ep2_d31_appuntamento, []) if len(m) >= 5 and m[4] == 31)

label test_cena_howard:
    call appuntamento2_howard
    $ segna("test_cena_howard_finita")
    jump test_cena_howard_fermo

label test_cena_howard_fermo:
    pause
    jump test_cena_howard_fermo

## La cena di Howard (Jody, 10/12): i piatti per tutti; «Is there anything else I can do for you?»
## solo con Interest Howard > 50 e Corruption > 50.
testsuite cena_howard:
    testcase piatti_e_scelta:
        parameter caso = ["sotto_soglia", "corruption_bassa", "senza_complesso", "con_complesso", "rifiuta"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 31
        $ telefono_pilota = _test_telefono_chiudi
        $ ep3_articolo_taglio = "personale"
        python:
            percorso("howard").incontrato = True
            percorso("howard").interest = 40 if caso == "sotto_soglia" else 60
            rubrica.append("howard")
            sara_corruption = 40 if caso == "corruption_bassa" else 60
            complesso_crocerossina = (caso == "con_complesso")
        $ _ch_scelte = {
            "sotto_soglia": ["«To company.»", "«I should get back.»"],
            "corruption_bassa": ["«To company.»", "«I should get back.»"],
            "senza_complesso": ["«To company.»", "«Is there anything else I can do for you?»", "«I should get back.»"],
            "con_complesso": ["«To company.»", "«Is there anything else I can do for you?»"],
            "rifiuta": ["«To company.»", "«That's the lot. Goodnight, Howard.»", "«I should get back.»"],
            }[caso]
        $ _test_menu_giorno15(_ch_scelte)
        $ _ch_corr = sara_corruption
        $ _ch_howard = valore_interest("howard")
        run Jump("test_cena_howard")
        advance until eval fatto("test_cena_howard_finita") timeout 90.0
        $ telefono_pilota = None
        assert eval not _ch_scelte
        assert eval bool(fatto("howard_2_altro")) == (caso in ("senza_complesso", "con_complesso"))
        assert eval bool(fatto("howard_2_piu_spesso")) == (caso == "senza_complesso")
        assert eval bool(fatto("howard_crocerossina_cena")) == (caso == "senza_complesso")
        assert eval bool(fatto("howard_2_camera")) == (caso == "con_complesso")
        ## N-244: dopo la camera niente «One more…», il rientro è tardivo.
        assert eval bool(fatto("ep3_d31_tardi")) == (caso == "con_complesso")
        assert eval complesso_crocerossina == (caso in ("senza_complesso", "con_complesso"))
        assert eval sara_corruption - _ch_corr == {"senza_complesso": 1, "con_complesso": 2}.get(caso, 0)
        assert eval valore_interest("howard") - _ch_howard >= {"senza_complesso": 2, "con_complesso": 2}.get(caso, 0)
