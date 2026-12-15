## Giorno 37: inchiesta (il fotografo del Gaston, il prestito) o didascalie, pranzo con Hugo (ordina lui,
## esiti del 35, ramo speciale coi tre pensieri), Howard (tre faccende col Complesso, step 8 con l'abito
## dal guardaroba, aiuto normale e tè), Darius a cena (Josh/Darius, invito per mercoledì) o di passaggio.

label test_giorno37_intero:
    call ep3_d37
    $ segna("test_giorno37_finito")
    jump test_giorno37_fermo

label test_giorno37_fermo:
    pause
    jump test_giorno37_fermo

testsuite giorno37:
    testcase giornata:
        parameter ramo = ["base", "inchiesta", "speciale", "te"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 36
        $ telefono_pilota = _test_telefono_chiudi
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.0
        python:
            sara_corruption = 20
            abito_gala = "azzurro"
            segna("ep2_d25_hugo_obbedito")
            if ramo != "base":
                percorso("howard").incontrato = True
                percorso("howard").interest = {"inchiesta": 30, "speciale": 55, "te": 40}[ramo]
            percorso("amico").incontrato = True
            percorso("amico").interest = 30 if ramo in ("inchiesta", "speciale") else 10
            if ramo == "inchiesta":
                inchiesta_secondarie_offerte = ()
                for _f in ("ep2_d22_inchiesta_accettata", "ep2_d23_nadia_luogo_ritrovamento",
                           "inchiesta_altra_vittima", "inchiesta_vecchio_caso", "inchiesta_dawn_cliente",
                           "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio", "inchiesta_enoteca_fermata",
                           "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti", "inchiesta_segretario_magnus",
                           "inchiesta_appartamento", "inchiesta_viaggio_nadia"):
                    segna(_f)
                howard_visite = 8
                complesso_crocerossina = True
                howard_prossima_faccenda = 8
                segna("howard_abito_fatto")
                segna("darius_appuntamento_2")
                segna("ep2_d24_darius_pagine")
            if ramo == "speciale":
                howard_visite = 7
                for _f in ("ep3_d35_hugo_aperto", "ep3_d35_hugo_disponibile"):
                    segna(_f)
                segna("ep3_d35_hugo_ordini", 3)
                segna("ep3_d35_hugo_carezza", 3)
            if ramo == "te":
                howard_visite = 8
                segna("howard_abito_fatto")
                segna("ep3_d35_hugo_carezza", 2)
        $ _s37 = {
            "base": ["Order for yourself."],
            "inchiesta": ["Find out who shot the Gaston dinner.", "«Yes, Hugo.»", "Bring [nome_compagno] in.", "«Yes. Wednesday.»"],
            "speciale": ["Order for yourself.", "«Something's changed. I don't know what yet.»", "Stay with Darius."],
            "te": ["«Yes, Hugo.»", "Go in."],
            }[ramo]
        $ _test_menu_giorno15(_s37)
        $ _p37 = (valore_interest("howard"), valore_interest("amico"), valore_interest("josh"), sara_confidence,
                  sara_corruption, josh_suspicion, interest_hugo)
        run Jump("test_giorno37_intero")
        advance until eval fatto("test_giorno37_finito") timeout 120.0
        $ telefono_pilota = None
        assert eval not _s37
        assert eval giorno == 37 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        assert eval bool(fatto("ep3_d37_darius_viene")) == (ramo in ("inchiesta", "speciale"))
        assert eval bool(fatto("inchiesta_fotografo_magnus")) == (ramo == "inchiesta")
        assert eval bool(fatto("ep3_d37_hugo_ordina")) == (ramo in ("inchiesta", "te"))
        assert eval fatto("ep3_d37_hugo_pensiero") == ("cambiato" if ramo == "speciale" else False)
        assert eval bool(fatto("ep3_d37_tre_faccende")) == (ramo == "inchiesta")
        assert eval howard_prossima_faccenda == (11 if ramo == "inchiesta" else 1)
        assert eval howard_visite == {"inchiesta": 8, "speciale": 8, "te": 8}.get(ramo, 0)
        assert eval bool(fatto("ep3_d37_visita_howard")) == (ramo != "base")
        assert eval fatto("ep3_d37_darius_cena") == {"inchiesta": "josh", "speciale": "darius"}.get(ramo, False)
        assert eval fatto("ep3_d37_darius_invito") == ("accettato" if ramo == "inchiesta" else False)
        assert eval tuple(b - a for a, b in zip(_p37, (valore_interest("howard"), valore_interest("amico"), valore_interest("josh"),
                sara_confidence, sara_corruption, josh_suspicion, interest_hugo))) == {
            "base": (0, 0, 0, 1, 0, 0, 0), "inchiesta": (3, 1, 2, 1, 0, 0, 2),
            "speciale": (2, 2, -1, 1, 0, 0, 0), "te": (1, 0, 0, 0, 0, 0, 2)}[ramo]

    testcase inchiesta:
        $ debug_azzera_stato()
        $ giorno = 37
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "inchiesta_albergo_dettaglio",
                       "inchiesta_enoteca_fermata", "inchiesta_ricevimento_foto", "inchiesta_registro_ospiti"):
                segna(_f)
        ## Senza il segretario del lunedì niente fotografo il martedì; il prestito c'è, dopo Dawn.
        assert eval inchiesta_risolutiva() is None
        assert eval "inchiesta_prestito" in inchiesta_secondarie_disponibili()[1]
        $ segna("inchiesta_segretario_magnus")
        assert eval inchiesta_risolutiva() == "inchiesta_fotografo_gaston"
        assert eval "inchiesta_prestito" in inchiesta_secondarie_disponibili()[1]
        $ giorno = 36
        assert eval "inchiesta_prestito" not in inchiesta_secondarie_disponibili()[1]
        $ giorno = 37
        $ segna("inchiesta_fotografo_magnus")
        $ segna("inchiesta_prestito_nadia")
        assert eval inchiesta_risolutiva() is None
        assert eval "inchiesta_prestito" not in inchiesta_secondarie_disponibili()[1]

    testcase revisione:
        ## Il 37 Sara pranza fuori: niente missioni con gli abiti da tenere fino a fine turno.
        assert eval 37 in BARBARA_GIORNI_FUORI
        ## La chat di Josh delle 17:30 solo se Darius viene a cena.
        $ debug_azzera_stato()
        assert eval _messaggi_journal_josh(37) == []
        $ segna("ep3_d37_darius_viene")
        assert eval len(_messaggi_journal_josh(37)) == 2
