## =============================================================================
## TEST AUTOMATICI — Episodio 2 completo e gioco intero
## =============================================================================
## Come «episodio1»: le scelte le fa _test_scegli (test_episodio1.rpy) con tre
## strategie, il telefono libero si chiude da solo (telefono_pilota) e gli epiloghi
## si saltano da soli. Da lanciare quando si chiude un episodio (Jody 06/12):
##   tools/test.sh episodio2         solo l'Episodio 2, dal giorno 14
##   tools/test.sh gioco_completo    prologo + Episodio 1 + Episodio 2 di fila

init python:
    def _test_telefono_chiudi():
        """Pilota del telefono: posa il telefono a ogni finestra libera."""
        return ("chiudi",)

label test_gioco_completo:
    $ nome_compagno = "Josh"
    call prologo_apertura
    jump ep1_inizio

testsuite episodio2:
    testcase gioca_tutto:
        description "Gioca tutto l'Episodio 2 con tre strategie di scelta."
        parameter strategia = ["prima", "ultima", "alternata"]
        $ debug_azzera_stato()
        $ _test_scelte(strategia)
        ## «Someone else...» del giorno 28: un nome riconosciuto, sennò la domanda torna.
        $ ep2_d28_nome_test = "Simon"
        $ telefono_pilota = _test_telefono_chiudi
        $ _test_esito["fine_ep2"] = False
        run Jump("ep2_inizio")
        advance until eval _test_esito["fine_ep2"] timeout 900.0
        $ telefono_pilota = None
        assert eval episodio == 2 and giorno == 28
        assert eval not in_retroscena

testsuite gioco_completo:
    testcase gioca_tutto:
        description "Prologo, Episodio 1 ed Episodio 2 di fila, per la continuità fra gli episodi."
        parameter strategia = ["prima", "ultima", "alternata"]
        $ debug_azzera_stato()
        $ _test_scelte(strategia)
        $ ep2_d28_nome_test = "Simon"
        $ telefono_pilota = _test_telefono_chiudi
        $ _test_esito["fine"] = False
        $ _test_esito["fine_ep2"] = False
        run Jump("test_gioco_completo")
        advance until eval _test_esito["fine_ep2"] timeout 1500.0
        $ telefono_pilota = None
        assert eval _test_esito["fine"]
        assert eval episodio == 2 and giorno == 28
        assert eval not in_retroscena
