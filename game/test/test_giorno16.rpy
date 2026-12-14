label test_giorno16:
    call ep2_d16
    $ segna("test_giorno16_finito")
    pause
    return

testsuite giorno16:
    testcase bivi:
        parameter ramo = ["obbedisce", "rifiuta", "saluta", "senza_lite"]
        $ debug_azzera_stato()
        $ segna("ep1_d10_jessica_chiesto", ramo in ("obbedisce", "senza_lite"))
        $ _d16_lite = ramo != "senza_lite"
        $ segna("ep2_d15_proposta_barbara", ramo in ("obbedisce", "rifiuta"))
        $ segna("ep1_d3_proposta_cinema", ramo == "obbedisce")
        $ _d16_cena = {"obbedisce": "Confide in Joanie in the kitchen.", "rifiuta": "Laugh with Darius.", "saluta": "Laugh with Darius.", "senza_lite": "Stay close to [nome_compagno]."}[ramo]
        $ _d16_scelte = ["Ask what happened to her." if _d16_lite else "Let it go.", "Answer and say goodbye." if ramo == "saluta" else "Stay and talk a minute."]
        $ _d16_scelte.extend({"obbedisce": ["Put the bag down and sit."], "rifiuta": ["Stay on your feet."]}.get(ramo, []))
        $ _d16_scelte.append(_d16_cena)
        $ _test_menu_giorno15(_d16_scelte)
        $ _d16_hugo = interest_hugo
        $ _d16_josh = valore_interest("josh")
        $ _d16_darius = valore_interest("amico")
        $ _d16_joanie = valore_interest("amica")
        $ segna("ep2_d15_litigio_josh", _d16_lite)
        $ segna("ep2_d18_pranzo_daniel_confermato", _d16_lite)
        $ segna("ep1_d13_pranzo_no", True)
        ## N-206: col biglietto segreto nessuno parla dell'invio a un editore davanti a Josh.
        $ segna("ep1_d13_biglietto_segreto", ramo in ("senza_lite", "rifiuta"))
        $ segna("test_giorno16_finito", False)
        run Jump("test_giorno16")
        advance until screen "telefono" timeout 120.0
        assert eval any("Get Ada on her own" in (h.what or "") for h in _history_list) == (ramo == "obbedisce")
        assert eval any("Now I want to know if he drives" in (h.what or "") for h in _history_list) == (ramo == "rifiuta")
        assert eval telefono_minuti_ora == 16 * 1440 + 22 * 60 and telefono_minuti_rimasti() == 60
        assert eval any("Eleven thirty. And I still need a headline." in (h.what or "") for h in _history_list)
        assert eval any("you said I'd feel it too" in (h.what or "") for h in _history_list) == (ramo == "obbedisce")
        assert eval any("I'll tell him before I go to lunch" in (h.what or "") for h in _history_list) == (ramo == "obbedisce")
        assert eval percorso("amico").sai_tu.count(D16_CONFIDENZA_JACOB) == 1
        assert eval D16_CONFIDENZA_JACOB not in percorso("amico").sa_sara
        assert eval not in_retroscena and renpy.showing("cg_corrente")
        click "Go to bed"
        advance until eval fatto("test_giorno16_finito") timeout 120.0
        assert eval not telefono_minuti_attivo()
        assert eval not _d16_scelte
        assert eval interest_hugo == _d16_hugo + {"obbedisce": 3, "rifiuta": 1, "saluta": 0, "senza_lite": 0}[ramo]
        assert eval valore_interest("josh") == _d16_josh + (ramo == "senza_lite")
        assert eval valore_interest("amico") == _d16_darius + (ramo in ("rifiuta", "saluta"))
        assert eval valore_interest("amica") == _d16_joanie + (ramo == "obbedisce")
        assert eval fatto("ep2_d18_pranzo_daniel_confermato") == _d16_lite
        assert eval ramo not in ("senza_lite", "rifiuta") or not any(t in (h.what or "") for h in _history_list for t in ("publisher", "sent the pages", "sent copy", "glad you sent", "wait for him to read"))
        assert eval not in_retroscena

    testcase chat_minuto:
        parameter biglietto_segreto = [False, True]
        parameter cappotto = [False, True]
        $ _ttipi_prepara(["Her minute", "«"], 0)
        $ giorno = giorno_entrata = 16
        $ _ttipi_k = "amico"
        $ rubrica = ["amico"]
        $ interest("amico", 5)
        $ segna("ep2_d16_minuto_darius")
        $ segna("ep1_d13_biglietto_segreto", biglietto_segreto)
        $ chat_log["amico"] = [("sara", "She does. She sits on the bed and doesn't take her coat off.", None, 1320, 14)] if cappotto else []
        run Jump("test_telefono_tipi")
        advance until eval fatto("test_telefono_tipi_finito") timeout 30.0
        $ _ttipi_chiudi()
        $ _d16_bolle = [m[1] for m in chat_log["amico"] if m[4] == 16]
        assert eval "amico_t2" in discorsi_fatti
        assert eval any("her coat still on" in t for t in _d16_bolle) == cappotto
        assert eval any("Nearly a whole page" in t for t in _d16_bolle) != cappotto
        assert eval any("sending it?" in t for t in _d16_bolle) != biglietto_segreto
        assert eval any("moving commas" in t for t in _d16_bolle) == biglietto_segreto
        assert eval not any("sent copy" in t for t in _d16_bolle)

    testcase recupero_diario:
        $ debug_azzera_stato()
        $ giorno = 16
        $ _aggiorna_note_diario()
        assert eval D16_CONFIDENZA_JACOB not in percorso("amico").sai_tu
        $ josh_journal_giorni.append(16)
        $ _aggiorna_note_diario()
        $ giorno = 17
        $ _aggiorna_note_diario()
        assert eval percorso("amico").sai_tu.count(D16_CONFIDENZA_JACOB) == 1
        assert eval D16_CONFIDENZA_JACOB not in percorso("amico").sa_sara
