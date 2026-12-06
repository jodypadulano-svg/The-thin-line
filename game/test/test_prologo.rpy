## Il prologo d'apertura arriva in fondo senza errori, con o senza CG e voci.
## Lancia con:  ... test prologo   (pochi secondi)

label test_prologo:
    call prologo_apertura
    $ segna("test_prologo_finito")
    pause
    return

testsuite prologo:
    testcase fino_in_fondo:
        $ segna("test_prologo_finito", False)
        run Jump("test_prologo")
        advance until eval fatto("test_prologo_finito") timeout 120.0
        assert eval not renpy.get_screen("segnaposto_cg")
