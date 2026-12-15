## Test del giorno 17: foto per il sito (al naturale o glamour), il pranzo con lo
## sconosciuto, lo shooting privato e il contratto di Barbara, la palestra con Simon
## e Joanie. Include il ritiro del pacco ordinato; niente faccende da Howard.
## Usa _test_menu_giorno15 (test_giorno15.rpy).

label test_giorno17:
    call ep2_d17
    $ segna("test_giorno17_finito")
    pause
    return

testsuite giorno17:
    testcase bivi:
        parameter ramo = ["glamour_porta", "firma"]
        $ debug_azzera_stato()
        $ _d17_scelte = {
            "semplice": ["I think I'll keep it simple.", "Wear the loose T-shirt.", "Walk away quietly.", "Train with Simon."],
            "glamour_porta": ["All right. What would you do?", "Answer him as yourself.", "The portrait's enough for me.",
                              "Wear the fitted workout top.", "Stay for another moment.", "Train on your own."],
            "firma": ["All right. What would you do?", "Play along. Do it like Jessica.",
                      "I'll do one.", "Open another two buttons.", "All right. Give me a second.", "I am. Give me a second.",
                      "All right. Tell him to wait until I look up.", "All right. But this time I'll tell him when to shoot.",
                      "You really are greedy, Barbara.", "All right. I'll bring my clothes.",
                      "I don't know... I may have to think about it.", "Skip the scene.",
                      "Wear the loose T-shirt.", "Walk away quietly.", "Train on your own."],
            }[ramo]
        $ _test_menu_giorno15(_d17_scelte)
        $ _d17_corr = sara_corruption
        $ _d17_conf = sara_confidence
        $ _d17_simon = valore_interest("simon")
        $ _d17_capa = valore_interest("capa")
        ## T-060: nel ramo semplice arriva il pacco di Joanie.
        $ segna("ep2_d14_maglione_ordinato", ramo == "semplice")
        $ segna("test_giorno17_finito", False)
        run Jump("test_giorno17")
        advance until screen "telefono" timeout 180.0
        assert eval telefono_minuti_ora == 17 * 1440 + 22 * 60 and telefono_minuti_rimasti() == 60
        click "Put the phone down"
        advance until eval fatto("test_giorno17_finito") timeout 120.0
        assert eval not _d17_scelte
        assert eval not telefono_minuti_attivo()
        assert eval fatto("ep2_d17_glamour") == (ramo != "semplice")
        assert eval fatto("ep2_d17_top_palestra_aderente") == (ramo == "glamour_porta")
        assert eval fatto("ep2_d17_ha_guardato_joanie_simon") == (ramo == "glamour_porta")
        assert eval fatto("ep2_d17_top_ricevuto") == (ramo == "semplice")
        assert eval ramo != "semplice" or next(m for m in chat_log["amica"] if m[1] == "Joanie. Where are my spirals?")[3:] == (D17_ORA_PACCO, 17)
        assert eval sara_stagista == (ramo == "firma")
        assert eval sara_corruption == _d17_corr + {"semplice": 0, "glamour_porta": 3, "firma": 13}[ramo]
        assert eval sara_confidence == _d17_conf + (ramo != "semplice")
        assert eval valore_interest("simon") == _d17_simon + {"semplice": 3, "glamour_porta": 1, "firma": 0}[ramo]
        assert eval valore_interest("capa") == _d17_capa + (20 if ramo == "firma" else 0)
        assert eval not in_retroscena

    testcase ritiro_pacco:
        $ debug_azzera_stato()
        $ _d17_choice_original = renpy.random.choice
        $ renpy.random.choice = lambda opzioni: True if opzioni == (False, True) else _d17_choice_original(opzioni)
        $ _d17_scelte = ["I think I'll keep it simple.", "Wear the loose T-shirt.", "Walk away quietly.", "Train with Simon."]
        $ _test_menu_giorno15(_d17_scelte)
        $ segna("ep2_d14_maglione_ordinato")
        $ segna("test_giorno17_finito", False)
        run Jump("test_giorno17")
        advance until screen "telefono" timeout 180.0
        $ renpy.random.choice = _d17_choice_original
        assert eval telefono_minuti_ora == 17 * 1440 + 18 * 60 + 5
        assert eval fatto("ep2_pacco_joanie_da_howard") and not fatto("ep2_d17_ritiro_howard")
        click "Go and get the parcel"
        advance until screen "telefono" timeout 180.0
        assert eval telefono_minuti_ora == 17 * 1440 + 22 * 60
        click "Put the phone down"
        advance until eval fatto("test_giorno17_finito") timeout 120.0
        assert eval not _d17_scelte
        assert eval fatto("ep2_d17_top_ricevuto")
        assert eval next(m for m in chat_log["amica"] if m[1] == "Joanie. Where are my spirals?")[3:] == (D17_ORA_PACCO, 17)
