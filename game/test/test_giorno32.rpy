## Giorno 32: confronto sulle bugie di Darius, bacio a Daniel, giornata intera e pigiama.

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

## La giornata intera (scheda del 10/12). Le due scene della checklist devono partire da ep3_d32.

label test_giorno32_intero:
    call ep3_d32
    $ segna("test_giorno32_intero_finito")
    jump test_giorno32_fermo

label test_pigiama:
    call howard_pigiama_regalo
    $ segna("test_pigiama_finito")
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

    testcase piste:
        $ debug_azzera_stato()
        $ giorno = 32
        $ inchiesta_secondarie_offerte = ()
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio",
                       "ep2_d23_nadia_versione_ufficiale", "inchiesta_cronista", "inchiesta_roberta",
                       "inchiesta_lampione_vuoto", "inchiesta_foto_archivio", "inchiesta_fotografo_auto",
                       "inchiesta_altro_quotidiano", "inchiesta_biglietto_anonimo"):
                segna(_f)
        ## Senza l'enoteca la foto non c'è ancora.
        assert eval inchiesta_azioni() == ["inchiesta_enoteca", "inchiesta_appartamento"]
        $ segna("inchiesta_enoteca_fermata")
        assert eval inchiesta_azioni() == ["inchiesta_ricevimento_foto", "inchiesta_appartamento"]
        $ giorno = 31
        assert eval inchiesta_azioni() == []
        $ giorno = 32
        $ segna("inchiesta_ricevimento_foto")
        $ segna("inchiesta_appartamento")
        assert eval inchiesta_azioni() == []

    testcase giornata:
        parameter ramo = ["base", "bugia", "bacio", "jacob", "joanie", "inchiesta", "chiusi"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 31
        $ telefono_pilota = _test_telefono_chiudi
        $ sara_stagista = False
        $ sara_pseudonimo = "" if ramo == "chiusi" else "Penelope Quill"
        $ ep2_d28_motivo_josh = "busta" if ramo == "inchiesta" else "daniel"
        $ segna("ep2_d28_intimita", "delusa" if ramo == "base" else "rassicura")
        python:
            for _k, _v in (("amica", 10 if ramo == "chiusi" else 20), ("amico", 20), ("daniel", 55), ("ex", 20), ("howard", 20)):
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
                if _k not in rubrica:
                    rubrica.append(_k)
            howard_visite = 6 if ramo == "base" else 5
            if ramo == "base":
                segna("ep3_d31_romanzo")
                segna("ep3_d29_jessica_insieme")
            elif ramo == "bugia":
                ep2_d31_appuntamento = "amico"
                segna("ep3_d31_darius_bugia")
            elif ramo == "bacio":
                ep2_d31_appuntamento = "daniel"
                segna("ep3_d31_bacio_daniel")
                segna("ep3_d31_tardi")
            elif ramo == "jacob":
                ep2_d31_appuntamento = "ex"
            elif ramo == "joanie":
                ep2_d31_appuntamento = "amica"
                segna("ep3_d31_secondo", "amica")
            elif ramo == "inchiesta":
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d22_targa", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "ep2_d28_josh_chiede_smettere"):
                    segna(_f)
            elif ramo == "chiusi":
                for _k in ("howard", "ex", "daniel"):
                    percorso(_k).chiuso = True
        $ _d32_scelte = {
            "base": ["«You blinked in all four.»", "Go in.", "«Thank you. I'll take them.»", "«Okay. Talk to him.»"],
            "bugia": ["Admit it and say sorry.", "Turn the phone over.", "«Not tonight, Howard.»", "«Leave it. It's ours to sort out.»"],
            "bacio": ["«I don't know.»", "«Not tonight, Howard.»", "«Okay. Talk to him.»"],
            "jacob": ["Go in.", "Answer him kindly.", "«Leave it. It's ours to sort out.»"],
            "joanie": ["Turn the phone over.", "«Not tonight, Howard.»", "«Okay. Talk to him.»"],
            "inchiesta": ["Look for the rowing club in the photo archive.", "Turn the phone over.", "«Not tonight, Howard.»", "«Leave it. It's ours to sort out.»"],
            "chiusi": ["«Leave it. It's ours to sort out.»"],
            }[ramo]
        $ _test_menu_giorno15(_d32_scelte)
        $ _d32_prima = (valore_interest("ex"), valore_interest("howard"), valore_interest("amica"), sara_corruption, josh_suspicion, sara_confidence)
        run Jump("test_giorno32_intero")
        advance until eval fatto("test_giorno32_intero_finito") timeout 90.0
        $ telefono_pilota = None
        assert eval not _d32_scelte
        assert eval episodio == 3 and giorno == 32
        assert eval fascia_corrente == FASCE.index("notte")
        assert eval not in_retroscena
        assert eval fatto("ep3_d32_ricevimento")
        assert eval bool(fatto("ep3_d32_darius_confronto")) == (ramo == "bugia")
        assert eval bool(fatto("ep3_d32_joanie_bacio")) == (ramo == "bacio")
        assert eval bool(fatto("ep3_d32_daniel_brindisi")) == (ramo in ("bacio", "jacob"))
        assert eval bool(fatto("ep3_d32_joanie_di_persona")) == (ramo in ("base", "bugia", "jacob", "inchiesta"))
        assert eval bool(fatto("ep3_d32_joanie_parla")) == (ramo in ("base", "bacio", "joanie"))
        assert eval bool(fatto("inchiesta_bacheca")) == (ramo == "inchiesta")
        assert eval bool(fatto("inchiesta_ricevimento_foto")) == (ramo == "inchiesta")
        assert eval howard_visite == {"base": 7, "jacob": 6}.get(ramo, 5)
        assert eval howard_pigiama == ("sara" if ramo == "base" else "")
        assert eval 32 in josh_journal_giorni or not telefono_libero
        assert eval tuple(b - a for a, b in zip(_d32_prima, (valore_interest("ex"), valore_interest("howard"), valore_interest("amica"), sara_corruption, josh_suspicion, sara_confidence))) == {"base": (1, 2, 0, 0, 0, 0), "bugia": (0, 0, 0, 0, 2, 0), "bacio": (0, 0, 1, 0, 0, 0), "jacob": (0, 3, 0, 0, 0, 0), "inchiesta": (0, 0, 0, 0, 0, 1)}.get(ramo, (0, 0, 0, 0, 0, 0))
        ## T-071: nel ramo base le fototessere e lo scambio hanno l'ora del pranzo.
        assert eval ramo != "base" or [m[3] for m in chat_log["ex"] if len(m) >= 5 and m[4] == 32] == [D32_ORA_JACOB, D32_ORA_JACOB + 1, D32_ORA_JACOB + 2]

    ## Le uscite del pigiama: 1 a casa di Sara, 2 da Howard accettato, 3 da Howard rifiutato.
    testcase pigiama:
        parameter caso = ["a_si", "a_no_prende", "a_no_rifiuta", "b_prende", "b_resta", "b_rifiuta", "b_solo_corr", "b_solo_howard"]
        $ debug_azzera_stato()
        $ giorno = 32
        $ percorso("howard").incontrato = True
        $ percorso("howard").interest = 51 if caso.startswith("a_") or caso == "b_solo_howard" else 50
        $ sara_corruption = 51 if caso.startswith("a_") or caso == "b_solo_corr" else 50
        $ _pg_scelte = {
            "a_si": ["«Keep them here for me.»"],
            "a_no_prende": ["«I've got my own bed, Howard.»", "«Thank you. I'll take them.»"],
            "a_no_rifiuta": ["«I've got my own bed, Howard.»", "«I can't accept them, Howard.»"],
            "b_prende": ["«Thank you. I'll take them.»"],
            "b_resta": ["«I can't accept them, Howard.»", "«All right. Just in case.»"],
            "b_rifiuta": ["«I can't accept them, Howard.»", "«I won't need them.»"],
            "b_solo_corr": ["«Thank you. I'll take them.»"],
            "b_solo_howard": ["«Thank you. I'll take them.»"],
            }[caso]
        $ _test_menu_giorno15(_pg_scelte)
        $ _pg_corr = sara_corruption
        run Jump("test_pigiama")
        advance until eval fatto("test_pigiama_finito") timeout 60.0
        assert eval not _pg_scelte
        assert eval howard_pigiama == {"a_si": "howard", "b_resta": "howard", "a_no_rifiuta": "rifiutato", "b_rifiuta": "rifiutato"}.get(caso, "sara")
        assert eval sara_pigiama == (howard_pigiama != "rifiutato")
        assert eval sara_corruption - _pg_corr == (1 if howard_pigiama == "howard" else 0)
        assert eval not in_retroscena
