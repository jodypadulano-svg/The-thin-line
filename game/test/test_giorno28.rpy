## Test del giorno 28 · «Sunday Best» (scheda docs/narrative/giorno28-scheda-2026-12-03.md).
## Tre rami: «alta» (biglietto detto, inchiesta attiva, rassicura, pensa a Daniel scritto a mano),
## «bassa» (niente inchiesta, delusa, pensa a Josh scritto a mano), «hugo» (inchiesta abbandonata,
## biglietto taciuto, pensa a Hugo: +5 nascosto). Il montaggio finale non è nel test (pause lunghe).

label test_giorno28:
    call ep2_d28
    $ segna("test_giorno28_finito")
    jump test_giorno28_fermo

label test_giorno28_fermo:
    pause
    jump test_giorno28_fermo

init python:
    D28_SCELTE = {
        "alta": ["Tell her about the novel, and the gym.", "Tell him about the envelope.", "Reassure him.", "Someone else..."],
        "bassa": ["«Nothing's changed, Mum.»", "Let him see you're disappointed.", "Someone else..."],
        "hugo": ["Make a joke of it.", "Say nothing.", "Reassure him.", "Someone else..."],
    }
    D28_NOME = {"alta": "Daniel Blake", "bassa": "josh", "hugo": "Hugo"}
    ## Josh, Daniel, Hugo, Corruption, Confidence, Suspicion.
    D28_ATTESI = {
        "alta": (4, 5, 0, 0, 1, 0),
        "bassa": (2, 0, 0, 1, 0, 0),
        "hugo": (3, 0, 5, 0, 0, 0),
    }

    def _d28_stato():
        return (store.interest_josh, valore_interest("daniel"), store.interest_hugo,
                store.sara_corruption, store.sara_confidence, store.josh_suspicion)

testsuite giorno28:
    testcase nomi:
        $ debug_azzera_stato()
        assert eval ep2_d28_riconosci("Daniel Blake") == "daniel"
        assert eval ep2_d28_riconosci("  joanie O'Naughfrey ") == "joanie"
        assert eval ep2_d28_riconosci("Hugo Barnett") == "hugo"
        assert eval ep2_d28_riconosci("roberta") == "roberta"
        assert eval ep2_d28_riconosci("Barnett") is None
        assert eval ep2_d28_riconosci("Sara") is None
        assert eval ep2_d28_riconosci("Daniel and Simon") is None
        assert eval ep2_d28_riconosci("") is None
        $ nome_compagno = "Tom"
        assert eval ep2_d28_riconosci("tom") == "josh"
        assert eval ep2_d28_riconosci("josh") == "josh"
        $ nome_compagno = "Josh"
        $ sara_corruption = 19
        assert eval ep2_d28_fascia() == "bassa"
        $ sara_corruption = 20
        assert eval ep2_d28_fascia() == "intermedia"
        $ segna("ep2_d27_brava_ragazza", False)
        assert eval ep2_d28_abito() == "14"
        $ segna("ep2_d27_brava_ragazza")
        assert eval ep2_d28_abito() == "sobrio" and ep2_d28_fascia() == "intermedia"
        $ sara_corruption = 40
        assert eval ep2_d28_fascia() == "alta"
        assert eval ep2_d28_abito() == "sobrio"
        $ segna("ep2_d27_brava_ragazza", False)
        assert eval ep2_d28_abito() == "deciso"

    testcase bivi:
        parameter ramo = ["alta", "bassa", "hugo"]
        $ debug_azzera_stato()
        $ _d28_scelte = list(D28_SCELTE[ramo])
        $ _test_menu_giorno15(_d28_scelte)
        $ ep2_d28_nome_test = D28_NOME[ramo]
        $ giorno_entrata = 28
        $ interest_josh = 50
        $ sara_corruption = {"alta": 45, "bassa": 10, "hugo": 25}[ramo]
        $ segna("ep2_d22_inchiesta_accettata", ramo != "bassa")
        $ segna("inchiesta_abbandonata", ramo == "hugo")
        $ segna("ep2_d22_consola_josh", ramo == "alta")
        python:
            for _k, _v in (("daniel", 30), ("simon", 15)):
                percorso(_k).incontrato = True
                percorso(_k).interest = _v
        $ _d28_prima = _d28_stato()
        $ segna("test_giorno28_finito", False)
        run Jump("test_giorno28")
        advance until eval fatto("test_giorno28_finito") timeout 120.0
        $ print("GIORNO28", ramo, [b - a for a, b in zip(_d28_prima, _d28_stato())])
        assert eval not _d28_scelte
        assert eval tuple(b - a for a, b in zip(_d28_prima, _d28_stato())) == D28_ATTESI[ramo]
        assert eval giorno == 28 and not in_retroscena
        assert eval fatto("ep2_d28_sally_fascia") == {"alta": "alta", "bassa": "bassa", "hugo": "intermedia"}[ramo]
        assert eval fatto("ep2_d28_sally_risposta") == {"alta": "apre", "bassa": "minimizza", "hugo": "scherza"}[ramo]
        assert eval bool(fatto("ep2_d28_busta_detta_josh")) == (ramo == "alta")
        assert eval bool(fatto("ep2_d28_josh_chiede_smettere")) == (ramo == "alta")
        assert eval bool(fatto("ep2_d28_busta_taciuta")) == (ramo == "hugo")
        assert eval ep2_d28_motivo_josh == ("busta" if ramo == "alta" else "daniel")
        assert eval fatto("ep2_d28_intimita") == ("delusa" if ramo == "bassa" else "rassicura")
        assert eval fatto("ep2_d28_pensa") == {"alta": "daniel", "bassa": "josh", "hugo": "hugo"}[ramo]
        assert eval fatto("ep2_d28_penelope_quill")
