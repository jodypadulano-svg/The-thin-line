## Il teaser dell'Episodio 3 arriva in fondo e sceglie le anteprime giuste (Jody 06/12).
## Lancia con:  ... test ep2_teaser   (pochi secondi)

label test_ep2_teaser:
    call ep2_teaser
    $ segna("test_ep2_teaser_finito")
    pause
    return

testsuite ep2_teaser:
    testcase senza_percorsi:
        $ debug_azzera_stato()
        $ sara_stagista = True
        assert eval [a[2] for a in ep3_teaser_anteprime()] == ["images/cg/ep3/teaser_josh.webp"]
        $ segna("test_ep2_teaser_finito", False)
        run Jump("test_ep2_teaser")
        advance until eval fatto("test_ep2_teaser_finito") timeout 60.0
        assert eval not renpy.get_screen("segnaposto_cg")

    testcase simon_e_barbara:
        $ debug_azzera_stato()
        $ sara_stagista = False
        $ percorso("simon").incontrato = True
        $ interest("simon", 20)
        $ percorso("capa").incontrato = True
        assert eval [a[2] for a in ep3_teaser_anteprime()] == ["images/cg/ep3/teaser_simon.webp", "images/cg/ep3/teaser_barbara.webp"]
