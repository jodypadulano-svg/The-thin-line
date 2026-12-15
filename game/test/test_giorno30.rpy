## Giorno 30 · «Common Ground». Scheda: docs/narrative/giorno30-scheda-2026-12-08.md.

label test_giorno30:
    call ep3_d30
    $ segna("test_giorno30_finito")
    jump test_giorno30_fermo

label test_giorno30_fermo:
    pause
    jump test_giorno30_fermo

label test_giorno30_pianerottolo:
    call ep3_d30_pianerottolo
    $ segna("test_giorno30_pianerottolo_finito")
    jump test_giorno30_fermo

testsuite giorno30:
    testcase piste_albergo:
        $ debug_azzera_stato()
        $ giorno = 30
        $ inchiesta_secondarie_offerte = ()
        python:
            for _f in ("ep2_d23_nadia_luogo_ritrovamento", "inchiesta_altra_vittima", "inchiesta_vecchio_caso",
                       "inchiesta_dawn_cliente", "inchiesta_hotel_gaston", "ep2_d23_nadia_versione_ufficiale",
                       "inchiesta_cronista", "inchiesta_roberta", "inchiesta_lampione_vuoto",
                       "inchiesta_foto_archivio", "inchiesta_fotografo_auto"):
                segna(_f)
        assert eval inchiesta_azioni() == ["inchiesta_albergo", "inchiesta_altro_quotidiano"]
        $ segna("inchiesta_albergo_dettaglio")
        assert eval inchiesta_azioni() == ["inchiesta_altro_quotidiano"]
        $ giorno = 29
        assert eval inchiesta_azioni() == []

    testcase lite:
        parameter ramo = ["josh", "neutrale", "ridimensiona", "rientra", "howard", "chiuso"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 30
        $ fascia_corrente = FASCE.index("sera")
        $ percorso("howard").incontrato = True
        $ percorso("howard").chiuso = ramo == "chiuso"
        $ _d30_scelte = {
            "josh": ["«[nome_compagno]'s right, Howard.»"],
            "neutrale": ["Stay out of it."],
            "ridimensiona": ["«They're only boxes.»", "«He's got a point, Howard.»"],
            "rientra": ["«They're only boxes.»", "«He lives on his own. We can be patient.»", "Go home with [nome_compagno]."],
            "howard": ["«They're only boxes.»", "«He lives on his own. We can be patient.»", "«[nome_compagno], go on. I'll catch you up.»"],
            "chiuso": ["«They're only boxes.»", "«He lives on his own. We can be patient.»", "Go home with [nome_compagno]."],
            }[ramo]
        $ _test_menu_giorno15(_d30_scelte)
        $ _d30_josh = valore_interest("josh")
        $ _d30_howard = valore_interest("howard")
        run Jump("test_giorno30_pianerottolo")
        advance until eval fatto("test_giorno30_pianerottolo_finito") timeout 30.0
        assert eval not _d30_scelte
        assert eval ep3_d30_esito == {"josh": "josh", "howard": "howard"}.get(ramo, "neutrale")
        assert eval complesso_crocerossina == (ramo == "howard")
        assert eval bool(fatto("ep3_d30_crocerossina_attivata")) == (ramo == "howard")
        assert eval valore_interest("josh") - _d30_josh == {"josh": 1, "ridimensiona": 1, "howard": -2}.get(ramo, 0)
        assert eval valore_interest("howard") - _d30_howard == {"neutrale": 0, "josh": 0, "ridimensiona": 1, "rientra": 2, "chiuso": 0, "howard": 3}[ramo]

    testcase giorno_intero:
        parameter ramo = ["contratto", "rifiuto", "albergo_album", "nuova_crocerossina", "invito"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 29
        $ telefono_pilota = _test_telefono_chiudi
        $ percorso("howard").incontrato = True
        $ segna("ep2_d22_josh_dnd")
        $ ep3_articolo_taglio = "personale" if ramo == "contratto" else "convenzionale"
        $ sara_stagista = ramo not in ("contratto", "rifiuto")
        ## Niente sorteggio della stagista: le missioni hanno una suite propria.
        $ barbara_ultima_convocazione = 30 if sara_stagista else 0
        $ _albergo = ramo == "albergo_album"
        $ segna("ep2_d22_inchiesta_accettata", _albergo)
        $ segna("ep2_d23_nadia_luogo_ritrovamento", _albergo)
        $ segna("inchiesta_altra_vittima", _albergo)
        $ segna("inchiesta_vecchio_caso", _albergo)
        $ segna("inchiesta_dawn_cliente", _albergo)
        $ segna("inchiesta_hotel_gaston", _albergo)
        $ complesso_crocerossina = _albergo
        $ howard_visite = 5 if _albergo else 3
        $ percorso("amica").incontrato = True
        $ percorso("amica").interest = 15
        $ rubrica.append("amica")
        $ _d30_scelte = {
            "contratto": ["Sign it.", "«[nome_compagno]'s right, Howard.»", "«Give me a pencil.»", "Put the phone down."],
            "rifiuto": ["«Not this time.»", "Stay out of it.", "«Read it to me first. In your voice.»", "Text Joanie."],
            "albergo_album": ["Show the old photo at the Hotel Gaston.", "«They're only boxes.»", "«He lives on his own. We can be patient.»", "«[nome_compagno], go on. I'll catch you up.»", "Squeeze his hand.", "Put the phone down."],
            "nuova_crocerossina": ["«They're only boxes.»", "«He lives on his own. We can be patient.»", "«[nome_compagno], go on. I'll catch you up.»", "Put the phone down."],
            "invito": ["«[nome_compagno]'s right, Howard.»", "«Tomorrow. I'm falling asleep.»", "Text Joanie."],
            }[ramo]
        $ _test_menu_giorno15(_d30_scelte)
        $ _d30_corr = sara_corruption
        run Jump("test_giorno30")
        advance until eval fatto("test_giorno30_finito") timeout 90.0
        $ telefono_pilota = None
        assert eval not _d30_scelte
        assert eval episodio == 3 and giorno == 30
        assert eval sara_stagista == (ramo != "rifiuto")
        assert eval bool(fatto("ep3_d30_contratto_firmato")) == (ramo == "contratto")
        assert eval bool(fatto("ep3_d30_contratto_rifiutato")) == (ramo == "rifiuto")
        assert eval bool(fatto("inchiesta_albergo_dettaglio")) == _albergo
        assert eval howard_visite == (6 if _albergo else 3)
        assert eval bool(fatto("ep3_d30_album_mano")) == _albergo
        assert eval bool(fatto("ep3_d30_voto_insieme")) == (ramo == "contratto")
        assert eval bool(fatto("ep3_d30_voto_letto")) == (ramo == "rifiuto")
        assert eval complesso_crocerossina == (ramo in ("albergo_album", "nuova_crocerossina"))
        assert eval howard_ultima_faccenda_giorno == (30 if ramo == "nuova_crocerossina" else 0)
        assert eval sara_cameriera == (ramo == "nuova_crocerossina")
        assert eval ep2_d31_appuntamento == ("amica" if ramo in ("rifiuto", "invito") else None)
        ## T-069: l'invito e la risposta hanno l'ora della scena.
        assert eval ramo not in ("rifiuto", "invito") or [m[3] for m in chat_log["amica"] if len(m) >= 5 and m[4] == 30] == [D30_ORA_INVITO, D30_ORA_INVITO + 2]
        assert eval sara_corruption - _d30_corr == {"contratto": 10, "albergo_album": 1}.get(ramo, 0)
        assert eval fascia_corrente == FASCE.index("notte")

    testcase appuntamento_gia_fissato:
        $ debug_azzera_stato()
        $ percorso("amica").incontrato = True
        $ percorso("amica").interest = 30
        $ rubrica.append("amica")
        $ ep2_d31_appuntamento = "daniel"
        assert eval ep3_d30_invitabili() == []
        $ ep2_d31_appuntamento = None
        assert eval ep3_d30_invitabili() == ["amica"]
