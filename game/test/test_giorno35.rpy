## Giorno 35: pranzo da Hugo (ordini e carezza), abito, ricevimento (stati A/B/C di Daniel), giardino, brindisi,
## alleanza e sfottò, ballo, capannello, spilla di Magnus, rientro.

label test_giorno35_intero:
    call ep3_d35
    $ segna("test_giorno35_finito")
    jump test_giorno35_fermo

label test_giorno35_fermo:
    pause
    jump test_giorno35_fermo

testsuite giorno35:
    testcase giornata:
        parameter ramo = ["a_azzurro", "b_nero_tutto", "b_azzurro", "c_nero_rifiuta", "c_azzurro_via"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 34
        $ telefono_pilota = _test_telefono_chiudi
        python:
            for _k in ("daniel", "editore"):
                percorso(_k).incontrato = True
                percorso(_k).interest = 30
                if _k not in rubrica:
                    rubrica.append(_k)
            abito_gala = "nero" if "nero" in ramo else "azzurro"
            interest_hugo = {"b_nero_tutto": 8, "c_azzurro_via": 10}.get(ramo, 0)
            if ramo != "a_azzurro":
                ep2_d24_appuntamento = "daniel"
            if ramo in ("b_azzurro", "c_nero_rifiuta", "c_azzurro_via"):
                ep2_d31_appuntamento = "daniel"
                segna("ep3_d31_secondo", "daniel")
                segna("daniel_appuntamento_2")
            if ramo.startswith("c_"):
                segna("ep3_d31_bacio_daniel")
                segna("bacio_daniel")
            if ramo in ("b_nero_tutto", "c_azzurro_via"):
                segna("ep3_d32_daniel_brindisi")
        $ _s35 = {
            "a_azzurro": ["Say what you think.", "Stay where you are.", "[nome_compagno].", "Change the subject."],
            "b_nero_tutto": ["Agree with Hugo.", "Do as he says.", "Do as he says.", "Do as he says.",
                "Stay still.", "Stay still.", "Stay still.", "Part your lips.", "Suck.", "Behave like daddy's girl.", "Flirt.", "«Just for tonight.»", "Tease him.",
                "Daniel.", "Tease him.", "Say it.", "Ask who these women are."],
            "b_azzurro": ["Agree with Hugo.", "Do as he says.", "«He's not a clot.»", "Magnus.", "Change the subject."],
            "c_nero_rifiuta": ["Say what you think.", "Do as he says.", "Do as he says.", "«I'll talk to whoever I like.»",
                "Flirt.", "«No. Not him.»", "Daniel.", "Change the subject."],
            "c_azzurro_via": ["Agree with Hugo.", "Do as he says.", "Do as he says.", "Do as he says.",
                "Stay still.", "Pull away.", "Not here.", "[nome_compagno].", "Ask who these women are."],
            }[ramo]
        $ _test_menu_giorno15(_s35)
        $ _p35 = (valore_interest("daniel"), valore_interest("editore"), interest_josh, interest_hugo, sara_corruption, sara_confidence)
        run Jump("test_giorno35_intero")
        advance until eval fatto("test_giorno35_finito") timeout 120.0
        $ telefono_pilota = None
        assert eval not _s35
        assert eval giorno == 35 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        assert eval fatto("ep3_d35_stato_daniel") == {"a_azzurro": "A", "b_nero_tutto": "B", "b_azzurro": "B", "c_nero_rifiuta": "C", "c_azzurro_via": "C"}[ramo]
        assert eval bool(fatto("ep3_d35_bacio_daniel")) == (ramo in ("b_nero_tutto", "c_nero_rifiuta"))
        assert eval bool(fatto("bacio_daniel")) == (ramo != "a_azzurro" and ramo != "b_azzurro")
        assert eval bool(fatto("ep3_d35_ballo_daniel")) == (ramo in ("b_nero_tutto", "c_nero_rifiuta"))
        assert eval bool(fatto("ep3_d35_alleanza")) == (ramo == "b_nero_tutto")
        assert eval (fatto("ep3_d35_sfotto") or 0) == (3 if ramo == "b_nero_tutto" else 0)
        assert eval bool(fatto("ep3_d35_brindisi_merito")) == (ramo in ("b_nero_tutto", "c_azzurro_via"))
        assert eval bool(fatto("ep3_d35_hugo_aperto")) == (ramo == "b_nero_tutto")
        assert eval bool(fatto("ep3_d35_hugo_disponibile")) == (ramo == "b_nero_tutto")
        assert eval (fatto("ep3_d35_hugo_carezza") or 0) == {"b_nero_tutto": 3, "c_azzurro_via": 1}.get(ramo, 0)
        assert eval tuple(b - a for a, b in zip(_p35, (valore_interest("daniel"), valore_interest("editore"), interest_josh, interest_hugo, sara_corruption, sara_confidence))) == {
            "a_azzurro": (0, 0, 2, 0, 0, 1),
            "b_nero_tutto": (14, 1, 0, 20, 16, 0),
            "b_azzurro": (0, 2, 0, 4, 0, 0),
            "c_nero_rifiuta": (6, 0, 0, 3, 4, 1),
            "c_azzurro_via": (3, 1, 2, 8, 2, 0),
            }[ramo]
