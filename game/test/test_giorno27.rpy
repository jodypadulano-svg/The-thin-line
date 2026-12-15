## Test del giorno 27: bilancio del mese (scelte «troppo vicina» −10 / +1 solo sopra soglia, Howard col Complesso,
## Barbara solo da stagista), Josh (+10 o niente), specchio (Corruption +1 / −10), Hugo, Tess, bowling (Susp −3 solo
## con Suspicion > 0), bagno con Joanie, telefono.

label test_giorno27:
    call ep2_d27
    $ segna("test_giorno27_finito")
    jump test_giorno27_fermo

label test_giorno27_fermo:
    pause
    jump test_giorno27_fermo

init python:
    def _d27_pilota():
        return ("chiudi", None)

    D27_SCELTE = {
        ## Daniel, Howard e Joanie più vicini, Jacob un passo indietro (4 valutati, «felice»); ama Josh; sorride; corregge Tess; racconta a Joanie.
        "pieno": ["«Let it come closer. I want to see.»", "«Maybe I'm getting too close to him.»",
                  "«Let it come closer. I want to see.»", "«Let it come closer. I want to see.»",
                  "«I love him.»", "Smile back.", "«We broke up. Years ago.»", "Tell her about Tess, and Jacob."],
        ## Nessun percorso sopra soglia; «non come prima»; brava ragazza; lascia correre; parla d'altro.
        "brava": ["«It's not like it used to be.»", "Turn off the light. «From now on, I'm the good girl.»",
                  "Let it go with a smile.", "Talk about something else."],
        ## Stagista: passo indietro da Barbara; Howard col Complesso (il −10 è grigio): più vicina.
        "croce": ["«Maybe I'm getting too close to her.»", "«Let it come closer. I want to see.»",
                  "«I love him.»", "Smile back.", "Let it go with a smile.", "Tell her about Tess, and Jacob."],
    }
    ## Daniel, Jacob, Howard, Joanie, Barbara, Josh, Corruption, Confidence, Suspicion.
    D27_ATTESI = {
        "pieno": (1, -10, 1, 3, 0, 10, 2, 1, -3),
        "brava": (0, 0, 0, 0, 0, 0, -10, 0, 0),
        "croce": (0, 0, 1, 2, -10, 10, 2, 0, 0),
    }

    def _d27_stato():
        return (valore_interest("daniel"), valore_interest("ex"), valore_interest("howard"),
                valore_interest("amica"), valore_interest("capa"), store.interest_josh,
                store.sara_corruption, store.sara_confidence, store.josh_suspicion)

testsuite giorno27:
    testcase soglia:
        $ debug_azzera_stato()
        $ percorso("simon").incontrato = True
        $ percorso("simon").interest = 19
        assert eval not ep2_d27_scelta_bilancio("simon")
        $ ep2_d31_appuntamento = "simon"
        assert eval ep2_d27_scelta_bilancio("simon")
        $ ep2_d31_appuntamento = None
        $ percorso("simon").interest = 20
        assert eval ep2_d27_scelta_bilancio("simon")
        $ percorso("capa").incontrato = True
        $ percorso("capa").interest = 40
        assert eval not ep2_d27_scelta_bilancio("capa")
        $ sara_stagista = True
        assert eval ep2_d27_scelta_bilancio("capa")

    testcase bivi:
        parameter ramo = ["pieno", "brava", "croce"]
        $ debug_azzera_stato()
        $ _d27_scelte = list(D27_SCELTE[ramo])
        $ _test_menu_giorno15(_d27_scelte)
        $ telefono_pilota = _d27_pilota
        $ giorno_entrata = 27
        $ interest_josh = 50
        $ sara_corruption = 20
        $ josh_suspicion = 5 if ramo == "pieno" else 0
        $ ep2_d24_appuntamento = "daniel" if ramo == "pieno" else None
        $ ep2_d31_appuntamento = "daniel" if ramo == "pieno" else None
        ## N-225: nel ramo pieno Hugo ha già ricevuto il discorso il 25.
        $ segna("ep2_d25_hugo_discorso_inviato", ramo == "pieno")
        $ sara_stagista = ramo == "croce"
        $ complesso_crocerossina = ramo == "croce"
        $ segna("ep2_d24_mark_parla", ramo == "pieno")
        $ segna("jacob_1_rivalutato", ramo == "pieno")
        $ segna("ep2_d22_inchiesta_accettata", ramo == "pieno")
        $ segna("inchiesta_dawn_cliente", ramo == "pieno")
        python:
            _aperti = {"pieno": (("daniel", 10), ("ex", 22), ("simon", 15), ("howard", 25), ("amica", 24)),
                       "brava": (),
                       "croce": (("howard", 30), ("capa", 20))}[ramo]
            for _k, _v in _aperti:
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
                if _k not in rubrica:
                    rubrica.append(_k)
        $ _d27_prima = _d27_stato()
        $ segna("test_giorno27_finito", False)
        run Jump("test_giorno27")
        advance until eval fatto("test_giorno27_finito") timeout 120.0
        $ telefono_pilota = None
        $ print("GIORNO27", ramo, [b - a for a, b in zip(_d27_prima, _d27_stato())])
        assert eval not _d27_scelte
        assert eval tuple(b - a for a, b in zip(_d27_prima, _d27_stato())) == D27_ATTESI[ramo]
        assert eval giorno == 27 and not in_retroscena
        assert eval bool(fatto("ep2_d27_brava_ragazza")) == (ramo == "brava")
        assert eval bool(fatto("ep2_d27_josh_non_come_prima")) == (ramo == "brava")
        assert eval bool(fatto("ep2_d27_tess_corretta")) == (ramo == "pieno")
        assert eval bool(fatto("ep2_d27_troppo_vicina_ex")) == (ramo == "pieno")
        assert eval bool(fatto("ep2_d27_troppo_vicina_capa")) == (ramo == "croce")
        assert eval fatto("ep2_d27_tess")
        assert eval fatto("ep2_d27_valutati") == {"pieno": 4, "brava": 0, "croce": 2}[ramo]
        assert eval fatto("ep2_d27_resoconto") == {"pieno": "felice", "brava": False, "croce": "a_meta"}[ramo]
