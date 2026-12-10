## Le chat di Josh, Mum e Dad (game/core/telefono_casa.rpy).

label test_casa:
    call telefono_minuti_sessione(22 * 60, 23 * 60, "Go to bed")
    $ segna("test_casa_finito")
    jump test_casa_fermo

label test_casa_fermo:
    pause
    jump test_casa_fermo

init python:
    _TEST_CASA_AZIONI = []
    _TEST_CASA_RIMASTI = []

    def _test_casa_pilota():
        _TEST_CASA_RIMASTI.append(telefono_minuti_rimasti())
        return _TEST_CASA_AZIONI.pop(0) if _TEST_CASA_AZIONI else ("chiudi", None)

    ## Sceglie «Write to…» quando c'è, altrimenti torna ai messaggi.
    def _test_casa_menu(items, **kwargs):
        testo, azione = [i for i in items if i[1] is not None][0]
        return getattr(azione, "value", azione)

testsuite telefono_casa:
    testcase journal:
        $ debug_azzera_stato()
        $ chat_log = {}
        $ josh_journal_giorni = []
        $ telefono_libero = False
        $ aggiorna_josh(31)
        assert eval not chat_log.get("josh") and contatti_casa() == []
        ## Un vecchio salvataggio: messaggi del 4 senza giorno, quelli del 18 con il giorno.
        $ chat_log["josh"] = [("josh", "Survived the morning?"), ("sara", "Barely."), ("josh", "Daniel? Ok. Sure.", None, 500, 18)]
        $ telefono_libero = True
        $ segna("ep1_d9_risposta_josh", "irritata")
        $ aggiorna_josh(14)
        assert eval contatti_casa() == ["josh", "mum", "dad"]
        assert eval chat_log["josh"][0][1].startswith("I'm so sorry") and chat_log["josh"][0][4] == 1
        assert eval max(m[4] for m in chat_log["josh"] if len(m) > 4 and m[4] != 18) == 13
        $ aggiorna_josh(31)
        $ _casa_n = len(chat_log["josh"])
        $ aggiorna_josh(31)
        assert eval len(chat_log["josh"]) == _casa_n
        $ _casa_giorni = [_giorno_messaggio_josh(m) for m in chat_log["josh"]]
        assert eval _casa_giorni == sorted(_casa_giorni)
        assert eval not set((7, 14, 28)) & set(_casa_giorni) and set((4, 18, 31)) <= set(_casa_giorni)
        assert eval sum(1 for m in chat_log["josh"] if m[1].startswith("Again? It's")) == 1

    testcase genitori:
        $ debug_azzera_stato()
        $ giorno = 15
        $ giorno_entrata = 15
        $ telefono_libero = True
        $ chat_log = {}
        $ josh_journal_giorni = []
        $ casa_racconti = []
        $ casa_generici = {}
        $ _test_casa_int = {k: percorso(k).interest for k in percorsi}
        $ _TEST_CASA_RIMASTI[:] = []
        $ _TEST_CASA_AZIONI[:] = [("casa", "josh"), ("casa", "mum"), ("casa", "mum"), ("casa", "dad")]
        $ telefono_pilota = _test_casa_pilota
        $ store.menu = _test_casa_menu
        run Jump("test_casa")
        advance until eval fatto("test_casa_finito") timeout 30.0
        $ telefono_pilota = None
        ## Leggere non costa; scrivere un minuto; due volte a Mum nella stessa sessione ne vale una.
        assert eval _TEST_CASA_RIMASTI == [60, 60, 59, 59, 58]
        assert eval casa_racconti == ["mum_articolo", "dad_articolo"]
        assert eval [m[0] for m in chat_log["mum"]] == ["sara", "mum", "sara", "mum"]
        assert eval chat_log["josh"][-1][4] == 15
        assert eval {k: percorso(k).interest for k in percorsi} == _test_casa_int
        ## Al giorno 15 resta un racconto per Mum e nessuno per Dad, poi i generici a rotazione.
        ## casa_scambio consuma: fuori dagli assert, che possono valutare l'espressione più volte.
        $ _casa_mum = [casa_scambio("mum") for i in range(7)]
        $ _casa_dad = casa_scambio("dad")
        assert eval _casa_mum[0][0][1].startswith("I've been thinking")
        assert eval _casa_mum[1:] == CASA_GENERICI["mum"] + CASA_GENERICI["mum"][:1]
        assert eval _casa_dad == CASA_GENERICI["dad"][0]
        assert eval not set(("josh", "mum", "dad")) & set(contatti())

    ## La rubrica vera, con le righe di casa e il journal intero.
    testcase schermo:
        $ debug_azzera_stato()
        $ giorno = 31
        $ giorno_entrata = 31
        $ telefono_libero = True
        $ chat_log = {}
        $ josh_journal_giorni = []
        $ telefono_pilota = None
        $ store.menu = renpy.display_menu
        run Jump("test_casa")
        advance until screen "telefono" timeout 20.0
        click "Mum"
        advance until screen "scelta_telefono" timeout 20.0
        assert eval chat_aperta == "mum"
        click "Back to messages."
        advance until screen "telefono" timeout 20.0
        $ nome_compagno = "Josh"
        click "Josh"
        advance until screen "scelta_telefono" timeout 20.0
        assert eval chat_aperta == "josh"
        click "Back to messages."
        advance until screen "telefono" timeout 20.0
        click "Go to bed"
        advance until eval fatto("test_casa_finito") timeout 20.0
