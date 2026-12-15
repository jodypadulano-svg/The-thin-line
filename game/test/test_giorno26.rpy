## Test del giorno 26: busta (Barbara o cassetto, continuare o abbandonare), casella 4 di Dawn, Howard
## (tace il 24, invito sul gradino: ragù breve o tende), Joanie (uscita del 24, invito per il 31, fotografie),
## messaggio di Hugo, telefono.

label test_giorno26:
    call ep2_d26
    $ segna("test_giorno26_finito")
    jump test_giorno26_fermo

label test_giorno26_fermo:
    pause
    jump test_giorno26_fermo

init python:
    def _d26_pilota():
        return ("chiudi", None)

    D26_SCELTE = {
        ## Tutto: Barbara, continua, Dawn; Howard tende col massaggio; Daniel, sì al 31; nostalgia; risponde a Hugo.
        "pieno": ["Take it to Barbara.", "Keep going.", "Find Dawn and ask about the other woman.",
                  "Go in.", "Let him.", "«Yes. I think I do.»", "Say yes.", "«I miss her a little.»",
                  "Reply: «I'm glad.»"],
        ## Cassetto e abbandona; ragù breve senza mani; Jacob, no al 31; presente; non risponde.
        "cassetto": ["Put it in the drawer.", "Let the story go.", "Go in.", "Step aside and hand him the spoon.",
                     "«No. That's done.»", "Say no.", "«I like who I am now.»", "Leave it unanswered."],
        ## Niente inchiesta; rifiuta Howard; romanzo il 24, solo fotografie.
        "brava": ["«Not tonight, Howard.»", "«I like who I am now.»", "Leave it unanswered."],
    }
    ## Barbara, Howard, Daniel, Jacob, Hugo, Confidence, Corruption.
    D26_ATTESI = {
        "pieno":    (1, 6, 2, 1, 1, 1, 1),
        "cassetto": (0, 2, 0, -1, 0, 1, 0),
        "brava":    (0, 0, 0, 0, 0, 1, 0),
    }

    def _d26_stato():
        return (valore_interest("capa"), valore_interest("howard"), valore_interest("daniel"),
                valore_interest("ex"), store.interest_hugo, store.sara_confidence, store.sara_corruption)

testsuite giorno26:
    testcase casella4:
        $ debug_azzera_stato()
        $ giorno = 26
        $ segna("ep2_d23_nadia_luogo_ritrovamento")
        $ segna("inchiesta_altra_vittima")
        $ segna("inchiesta_vecchio_caso")
        $ segna("inchiesta_lampione_visto")
        $ segna("ep2_d23_nadia_versione_ufficiale")
        $ segna("inchiesta_cronista")
        $ segna("inchiesta_roberta")
        $ segna("inchiesta_lampione_vuoto")
        $ segna("inchiesta_foto_archivio")
        assert eval inchiesta_azioni() == ["inchiesta_dawn", "inchiesta_fotografo_auto", "inchiesta_bar"]
        ## Il 25 Dawn, il fotografo e il caffè non ci sono ancora.
        $ giorno = 25
        assert eval inchiesta_azioni() == []
        $ segna("ep2_d22_inchiesta_accettata")
        assert eval inchiesta_attiva()
        $ segna("inchiesta_abbandonata")
        assert eval not inchiesta_attiva()

    testcase bivi:
        parameter ramo = ["pieno", "cassetto", "brava"]
        $ debug_azzera_stato()
        $ _d26_scelte = list(D26_SCELTE[ramo])
        $ _test_menu_giorno15(_d26_scelte)
        $ telefono_pilota = _d26_pilota
        $ giorno_entrata = 26
        $ interest_josh = 50
        $ redazione_prossimo_evento = len(REDAZIONE_EVENTI)
        $ _accettata = ramo != "brava"
        $ segna("ep2_d22_inchiesta_accettata", _accettata)
        $ segna("ep2_d22_dawn_fiducia", ramo == "pieno")
        $ segna("ep2_d23_nadia_luogo_ritrovamento", _accettata)
        $ segna("inchiesta_altra_vittima", _accettata)
        $ segna("inchiesta_vecchio_caso", _accettata)
        $ segna("ep2_d24_howard_tace", ramo == "pieno")
        $ ep2_d24_appuntamento = {"pieno": "daniel", "cassetto": "ex", "brava": None}[ramo]
        $ segna("ep2_d24_romanzo", ramo == "brava")
        $ segna("ep2_d24_spalla", ramo == "pieno")
        $ segna("jacob_1_rivalutato", ramo == "cassetto")
        $ howard_visite = {"pieno": 4, "cassetto": 3, "brava": 1}[ramo]
        python:
            for _k in ("daniel", "ex", "howard"):
                percorso(_k).incontrato = True
                percorso(_k).interest = 20
                if _k not in rubrica:
                    rubrica.append(_k)
        $ _d26_prima = _d26_stato()
        $ segna("test_giorno26_finito", False)
        run Jump("test_giorno26")
        advance until eval fatto("test_giorno26_finito") timeout 120.0
        $ telefono_pilota = None
        $ print("GIORNO26", ramo, [b - a for a, b in zip(_d26_prima, _d26_stato())])
        assert eval not _d26_scelte
        assert eval tuple(b - a for a, b in zip(_d26_prima, _d26_stato())) == D26_ATTESI[ramo]
        assert eval giorno == 26 and not in_retroscena
        assert eval bool(fatto("inchiesta_dawn_cliente")) == (ramo == "pieno")
        assert eval bool(fatto("inchiesta_abbandonata")) == (ramo == "cassetto")
        assert eval ep2_d31_appuntamento == ("daniel" if ramo == "pieno" else None)
        assert eval howard_visite == {"pieno": 5, "cassetto": 4, "brava": 1}[ramo]
        ## T-068: l'invito per il 31 e la risposta hanno l'ora della scena.
        assert eval all(m[3] is not None for k in ("daniel", "simon", "ex") for m in chat_log.get(k, []) if len(m) >= 5 and m[4] == 26)
        assert eval ramo != "pieno" or [m[3] for m in chat_log["daniel"] if len(m) >= 5 and m[4] == 26] == [D26_ORA_INVITO, D26_ORA_INVITO + 2]
