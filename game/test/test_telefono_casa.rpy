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
        $ _casa_d2 = [m for m in chat_log["josh"] if _giorno_messaggio_josh(m) == 2]
        assert eval [m[1] for m in _casa_d2[1:]] == ["And what do I get?", "The watering can."]
        $ _casa_d3 = [m for m in chat_log["josh"] if _giorno_messaggio_josh(m) == 3]
        assert eval _casa_d3[-1] == ("sara", "Fine. You're putting it back up.", None, 787, 3)
        $ _casa_d5 = [m for m in chat_log["josh"] if _giorno_messaggio_josh(m) == 5]
        assert eval [m[3] for m in _casa_d5] == [505, 505, 506, 507]
        assert eval _casa_d5[0][2] == "images/cg/ep1/d5_01_patente.webp" and _casa_d5[1][1] == "NO."
        assert eval _casa_d5[-1] == ("sara", "Deal. The bad coffee had better be good.", None, 507, 5)
        $ _casa_d6 = [m for m in chat_log["josh"] if _giorno_messaggio_josh(m) == 6]
        assert eval [m[3] for m in _casa_d6] == [555, 631, 632]
        assert eval _casa_d6[1][1] == "I'm awake. Is there bread?" and _casa_d6[2][1] == "In the kitchen. Save me the crusty end."
        $ _casa_originale = list(chat_log["josh"])
        $ _casa_idx = chat_log["josh"].index(_casa_d2[1])
        $ chat_log["josh"][_casa_idx:_casa_idx+2] = [("josh", "We don't have plants.", None, 786, 2), ("sara", "Then she gets nothing.", None, 787, 2)]
        $ chat_log["josh"][chat_log["josh"].index(_casa_d3[-1])] = ("sara", "We've got blinds.", None, 787, 3)
        $ _casa_idx = chat_log["josh"].index(_casa_d5[0])
        $ chat_log["josh"][_casa_idx:_casa_idx+4] = [m[:3] + (505 + i, 5) for i, m in enumerate(_casa_d5[:3])]
        $ chat_log["josh"][chat_log["josh"].index(_casa_d6[0])] = _casa_d6[0][:3] + (630, 6)
        $ chat_log["josh"][chat_log["josh"].index(_casa_d6[2])] = ("sara", "There will be.", None, 632, 6)
        $ _aggiorna_storico_josh()
        $ _aggiorna_storico_josh()
        assert eval chat_log["josh"] == _casa_originale
        assert eval max(m[4] for m in chat_log["josh"] if len(m) > 4 and m[4] != 18) == 13
        $ aggiorna_josh(31)
        $ _casa_n = len(chat_log["josh"])
        $ aggiorna_josh(31)
        assert eval len(chat_log["josh"]) == _casa_n
        $ _casa_giorni = [_giorno_messaggio_josh(m) for m in chat_log["josh"]]
        assert eval _casa_giorni == sorted(_casa_giorni)
        assert eval not set((7, 14, 28)) & set(_casa_giorni) and set((4, 18, 31)) <= set(_casa_giorni)
        assert eval sum(1 for m in chat_log["josh"] if m[1].startswith("Again? It's")) == 1

    testcase martedi:
        $ debug_azzera_stato()
        $ segna("ep1_d9_risposta_josh", "irritata")
        $ _d9_irritata = _messaggi_journal_josh(9)
        assert eval [m[3] for m in _d9_irritata] == [920, 920, 940, 1080]
        assert eval _d9_irritata[2][2] is None and d9_ora_joanie() == 945
        assert eval _d9_irritata[-1] == ("sara", D9_MESSAGGIO_HOWARD, None, 1080, 9)
        $ segna("ep1_d9_risposta_josh", "dolce")
        $ _d9_dolce = _messaggi_journal_josh(9)
        assert eval [m[3] for m in _d9_dolce] == [920, 920, 920, 1080]
        assert eval _d9_dolce[2][:3] == ("josh", "❤", "d9_panino_josh") and d9_ora_joanie() == 925
        assert eval renpy.has_image("d9_panino_josh", exact=True) and renpy.loadable("images/cg/ep1/d2_03_pranzo_scrive.webp")
        assert eval _d9_dolce[-1] == _d9_irritata[-1]
        $ chat_log = {"amica": [("amica", "Well??", None, None, 9), ("sara", "Ok", None, None, 10)]}
        $ _aggiorna_ora_joanie_d9()
        $ _aggiorna_ora_joanie_d9()
        assert eval [m[3] for m in chat_log["amica"]] == [925, None]
        $ segna("ep1_d9_risposta_josh", False)
        assert eval _messaggi_journal_josh(9) == [_d9_dolce[0], _d9_dolce[-1]]
        ## Il vecchio storico può conservare lo scambio anche senza il flag.
        python:
            for attesi in (_d9_dolce, _d9_irritata, _messaggi_journal_josh(9)):
                chat_log["josh"] = [m[:2] + (None, 920 + i, 9) for i, m in enumerate(attesi[:-1])]
                _aggiorna_storico_josh()
                _aggiorna_storico_josh()
                assert chat_log["josh"] == attesi

    testcase giovedi:
        $ debug_azzera_stato()
        $ _d11_ritardo = ("josh", D11_RITARDO_JOSH, None, 1100, 11)
        assert eval _messaggi_journal_josh(11) == [_d11_ritardo]
        assert eval nome_mittente("howard") == nome_percorso(percorso("howard"))
        $ segna("ep1_d11_numero_howard")
        assert eval nome_mittente("howard") == "Howard (next door)"
        $ segna("ep1_d11_visita")
        $ _d11_visita = [_d11_ritardo, ("sara", D11_CAFFE_SARA, None, 1130, 11)]
        assert eval _messaggi_journal_josh(11) == _d11_visita
        $ segna("ep1_d11_uscita_anticipata")
        $ _d11_casa = _d11_visita + [("sara", D11_RIENTRO_SARA, None, 1131, 11)]
        assert eval _messaggi_journal_josh(11) == _d11_casa
        $ _d11_prima = _messaggi_journal_josh(10)
        $ _d11_dopo = _messaggi_journal_josh(12)
        $ chat_log = {"josh": _d11_prima + [("josh", D11_RITARDO_JOSH, None, 1095, 11)] + _d11_dopo}
        $ _aggiorna_storico_josh()
        $ _aggiorna_storico_josh()
        assert eval chat_log["josh"] == _d11_prima + _d11_casa + _d11_dopo
        $ segna("ep1_d11_uscita_anticipata", False)
        $ segna("ep1_d11_pantofole")
        assert eval _messaggi_journal_josh(11) == [_d11_ritardo, ("sara", D11_CAFFE_HOWARD, None, 1130, 11)]
        $ _aggiorna_storico_josh()
        assert eval chat_log["josh"] == _d11_prima + _d11_casa + _d11_dopo

    testcase articolo_venerdi:
        $ debug_azzera_stato()
        $ _d12_ritardo = ("josh", D12_RITARDO_JOSH, None, 1110, 12)
        assert eval _messaggi_journal_josh(12) == [_d12_ritardo]
        assert eval not _d12_articolo("amica")
        assert eval renpy.has_image("d12_foto_articolo", exact=True) and renpy.loadable("images/cg/ep1/d12_02_telefono.webp")
        $ segna("ep1_d12_primo_josh")
        $ _d12_j = _messaggi_journal_josh(12)
        $ _d12_a = _d12_articolo("amica")
        assert eval _d12_j[0] == ("sara", "Page 11. Look who's in the paper.", "d12_foto_articolo", 526, 12)
        assert eval tuple(m[1] for m in _d12_j[1:4]) == D12_JOSH_PRIMO and _d12_j[-1] == _d12_ritardo
        assert eval _d12_a[0] == ("sara", "", "d12_foto_articolo", 527, 12)
        assert eval _d12_a[1][1] == "!" * 11 and "screaming" in _d12_a[2][1]
        $ segna("ep1_d12_primo_josh", False)
        $ segna("ep1_d12_prima_joanie")
        $ segna("ep1_d3_proposta_cinema")
        $ _d12_j = _messaggi_journal_josh(12)
        $ _d12_a = _d12_articolo("amica")
        assert eval _d12_j == [("sara", "", "d12_foto_articolo", 528, 12), ("josh", D12_JOSH_SECONDO, None, 531, 12), _d12_ritardo]
        assert eval _d12_a[0] == ("sara", "Page 7. Don't laugh.", "d12_foto_articolo", 526, 12)
        assert eval "bathroom" in _d12_a[1][1] and _d12_a[1][3] == 526
        ## Il vecchio storico ha il solo ritardo delle 18:25 e nessuna foto.
        $ _d12_prima = _messaggi_journal_josh(11)
        $ _d12_dopo = _messaggi_journal_josh(13)
        $ _d12_foto = ("amica", "Well??", None, 925, 9)
        $ _d12_successivo = ("amica", "REPORT. NOW.", None, 72, 13)
        $ chat_log = {"josh": _d12_prima + [("josh", D12_RITARDO_JOSH, None, 1105, 12)] + _d12_dopo, "amica": [_d12_foto, _d12_successivo]}
        $ _aggiorna_storico_josh()
        $ d12_archivia_joanie()
        $ _aggiorna_storico_josh()
        $ d12_archivia_joanie()
        assert eval chat_log["josh"] == _d12_prima + _d12_j + _d12_dopo
        assert eval chat_log["amica"] == [_d12_foto] + _d12_a + [_d12_successivo]

    testcase festa_sabato:
        $ debug_azzera_stato()
        $ giorno = 13
        $ _d13_shopping = _messaggi_journal_josh(13)
        assert eval [m[3] for m in _d13_shopping] == [675, 676, 677]
        $ chat_log = {"josh": [m[:3] + (900 + i, 13) for i, m in enumerate(_d13_shopping)]}
        $ _aggiorna_storico_josh()
        $ _aggiorna_storico_josh()
        assert eval chat_log["josh"] == _d13_shopping
        $ _aggiorna_storico_festa_d13()
        assert eval not chat_log.get("amica") and not chat_log.get("daniel")
        $ segna("ep1_d13_biglietto")
        $ _aggiorna_storico_festa_d13()
        assert eval chat_log["amica"] == [("amica", D13_MANI, None, 1215, 13)]
        $ segna("ep1_d13_cerniera")
        $ segna("ep1_d13_pranzo_forse")
        $ _aggiorna_storico_festa_d13()
        assert eval chat_log["amica"][-1] == ("amica", D13_ROSSETTO, None, 1400, 13)
        assert eval not chat_log.get("daniel")
        $ _d13_festa = list(chat_log["amica"])
        ## Il vecchio salvataggio contiene la risposta effettiva di Sara, senza orario.
        $ giorno = 14
        $ _d13_prima = ("amica", "Earlier", None, 527, 12)
        $ _d13_dopo = ("amica", "Sunday", None, 1320, 14)
        $ _d13_report = [("amica", "REPORT. NOW.", None, None, 13), ("sara", "My reply", None, None, 13)]
        $ chat_log["amica"] = [_d13_prima] + _d13_report + [_d13_dopo]
        $ _d13_daniel_dopo = ("daniel", "Later", None, 900, 15)
        $ chat_log["daniel"] = [_d13_daniel_dopo]
        $ _aggiorna_storico_festa_d13()
        $ _aggiorna_storico_festa_d13()
        assert eval chat_log["amica"] == [_d13_prima] + _d13_festa + [m[:3] + (72, 13) for m in _d13_report] + [_d13_dopo]
        assert eval chat_log["daniel"] == [("daniel", d13_testo_daniel(), None, 72, 13), _d13_daniel_dopo]
        assert eval d13_testo_daniel().startswith("You tilted your head.")
        $ segna("ep1_d13_pranzo_forse", False)
        $ segna("ep1_d13_pranzo_no")
        assert eval d13_testo_daniel().startswith("I can still feel the zip")
        $ segna("ep1_d13_cerniera", False)
        $ segna("ep1_d13_cerniera_da_sola")
        assert eval d13_testo_daniel().startswith("You closed it yourself.")
        $ segna("ep1_d13_pranzo_no", False)
        $ segna("ep1_d13_pranzo_forse")
        assert eval d13_testo_daniel().startswith("Fifty pages for him.")
        $ _aggiorna_storico_festa_d13()
        assert eval len(chat_log["daniel"]) == 2 and chat_log["daniel"][0][1].startswith("You tilted your head.")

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
