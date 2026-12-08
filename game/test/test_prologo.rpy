## Il prologo d'apertura arriva in fondo senza errori, con o senza CG e voci.
## Lancia con:  ... test prologo   (pochi secondi)

label test_prologo:
    call prologo_apertura
    $ segna("test_prologo_finito")
    pause
    return

label test_avviso_contenuti:
    call avviso_contenuti
    $ _test_esito_avviso_contenuti = _return
    pause
    return

testsuite avviso_contenuti:
    before testcase:
        $ _test_vecchio_avviso = persistent.avviso_visto
        $ _test_accettazione_avviso = persistent.avviso_contenuti_accettato

    after testcase:
        $ persistent.avviso_visto = _test_vecchio_avviso
        $ persistent.avviso_contenuti_accettato = _test_accettazione_avviso

    testcase scelta_avviso_aggiornato:
        parameter scelta = ["Yes", "No"]
        $ persistent.avviso_visto = True
        $ persistent.avviso_contenuti_accettato = False
        $ _test_esito_avviso_contenuti = None
        run Jump("test_avviso_contenuti")
        advance until eval renpy.get_screen("schermata_avviso_contenuti") is not None timeout 5.0
        click expression scelta
        advance until eval _test_esito_avviso_contenuti is not None timeout 10.0
        assert eval _test_esito_avviso_contenuti == (scelta == "Yes")
        assert eval persistent.avviso_contenuti_accettato == (scelta == "Yes")

testsuite prologo:
    testcase fino_in_fondo:
        $ segna("test_prologo_finito", False)
        run Jump("test_prologo")
        advance until eval fatto("test_prologo_finito") timeout 120.0
        assert eval not renpy.get_screen("segnaposto_cg")
