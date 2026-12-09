label test_giorno29:
    call ep3_d29
    $ segna("test_giorno29_finito")
    jump test_giorno29_fermo

label test_giorno29_fermo:
    pause
    jump test_giorno29_fermo

label test_giorno29_invito:
    call palestra_invito_coppia
    $ segna("test_giorno29_risposta_invito", "si" if _return else "no")
    jump test_giorno29_fermo

label test_giorno29_modulo_howard:
    call howard_faccende_dopo_lavoro(True, True, False)
    jump test_giorno29_fermo

testsuite giorno29:
    testcase avvio_debug:
        parameter ramo = ["Article, Simon and Howard", "Helga and Hotel Gaston", "Taxi company"]
        $ _d29_scelte = [ramo]
        $ _test_menu_giorno15(_d29_scelte)
        run Jump("debug_d29")
        advance until eval episodio == 3 and giorno == 29 timeout 30.0
        assert eval not _d29_scelte
        assert eval inchiesta_attiva() == (ramo != "Article, Simon and Howard")
        assert eval bool(fatto("simon_coppia_fatto")) == (ramo == "Article, Simon and Howard")
        assert eval complesso_crocerossina == (ramo == "Article, Simon and Howard")
        assert eval howard_prossima_faccenda == (7 if ramo == "Article, Simon and Howard" else 1)
        assert eval ("inchiesta_helga" in inchiesta_azioni()) == (ramo == "Helga and Hotel Gaston")
        assert eval ("inchiesta_taxi" in inchiesta_azioni()) == (ramo == "Taxi company")

    testcase piste_conservate:
        $ debug_azzera_stato()
        $ giorno = 29
        $ segna("ep2_d22_targa")
        $ segna("ep2_d23_nadia_luogo_ritrovamento")
        $ segna("inchiesta_altra_vittima")
        $ segna("inchiesta_vecchio_caso")
        $ segna("inchiesta_dawn_cliente")
        $ segna("ep2_d23_nadia_versione_ufficiale")
        $ inchiesta_secondarie_offerte = ("inchiesta_cronista", "inchiesta_supermercato")
        assert eval inchiesta_azioni() == ["inchiesta_helga", "inchiesta_cronista", "inchiesta_supermercato"]
        $ segna("inchiesta_cronista")
        assert eval inchiesta_azioni() == ["inchiesta_helga", "inchiesta_supermercato", "inchiesta_taxi"]
        $ segna("ep2_d22_targa", False)
        assert eval "inchiesta_taxi" not in inchiesta_azioni()

    testcase ripresa_episodio2:
        $ debug_azzera_stato()
        $ _test_menu_giorno15(["Continue to Episode 3."])
        $ episodio = 2
        $ giorno = 28
        run Jump("ep2_fine")
        advance until eval episodio == 3 and giorno == 29 timeout 30.0
        assert eval sara_pseudonimo == ""

    testcase recupero_pista_precedente:
        $ debug_azzera_stato()
        $ giorno = 26
        $ segna("ep2_d23_nadia_luogo_ritrovamento")
        $ segna("inchiesta_altra_vittima")
        $ segna("ep2_d23_nadia_versione_ufficiale")
        $ inchiesta_secondarie_offerte = ("inchiesta_cronista", "inchiesta_foto_archivio")
        assert eval inchiesta_azioni() == ["inchiesta_vecchio_caso", "inchiesta_cronista", "inchiesta_foto_archivio"]

    testcase rifiuti_simon:
        parameter rifiuti = [1, 2]
        $ debug_azzera_stato()
        $ _d29_scelte = ["Another time."] + (["Confirm the refusal."] if rifiuti == 2 else [])
        $ _test_menu_giorno15(_d29_scelte)
        $ palestra_sessioni = 8
        $ percorso("simon").interest = 25
        $ simon_rifiuti_coppia = rifiuti
        assert eval palestra_coppia_pronta()
        run Jump("test_giorno29_invito")
        advance until eval fatto("test_giorno29_risposta_invito") timeout 30.0
        assert eval fatto("test_giorno29_risposta_invito") == "no" and not _d29_scelte
        assert eval simon_rifiuti_coppia == rifiuti + 1
        assert eval palestra_coppia_pronta() == (rifiuti == 1)
        assert eval valore_interest("simon") == 25

    testcase giorno_intero:
        parameter ramo = ["articolo", "abbandono", "helga", "taxi", "simon"]
        $ debug_azzera_stato()
        $ _d29_scelte = {
            "articolo": ["Pitch a practical piece.", "«Then let's find them together.»", "Penelope Quill", "Cover the notebook.", "Go home.", "Write the name on a napkin for him."],
            "abbandono": ["Start with a dedication.", "«Find them on your own. So it's yours.»", "Laura Fatal", "Let her read it.", "Go to the gym.", "Start on the bike.", "«Just work.»"],
            "helga": ["Meet the woman Dawn knows.", "«Then let's find them together.»", "Scarlett Lace", "Cover the notebook.", "Go home.", "«Just work.»"],
            "taxi": ["Call the taxi company.", "«Find them on your own. So it's yours.»", "Penelope Quill", "Let her read it.", "Go home.", "Write the name on a napkin for him."],
            "simon": ["Pitch a practical piece.", "«Then let's find them together.»", "Scarlett Lace", "Cover the notebook.", "Go to the gym.", "Wait for a treadmill.", "«Just work.»"],
            }[ramo]
        $ _test_menu_giorno15(_d29_scelte)
        $ sara_stagista = ramo in ("articolo", "helga")
        $ segna("ep2_d22_inchiesta_accettata", ramo in ("abbandono", "helga", "taxi"))
        $ segna("inchiesta_abbandonata", ramo == "abbandono")
        $ segna("ep2_d22_targa", ramo in ("helga", "taxi"))
        $ segna("ep2_d23_nadia_luogo_ritrovamento", ramo == "helga")
        $ segna("inchiesta_altra_vittima", ramo == "helga")
        $ segna("inchiesta_vecchio_caso", ramo == "helga")
        $ segna("inchiesta_dawn_cliente", ramo == "helga")
        $ inchiesta_secondarie_offerte = ("inchiesta_commissariato", "inchiesta_supermercato") if ramo == "taxi" else None
        $ segna("ep2_d23_nadia_supermercato", ramo == "taxi")
        $ segna("simon_coppia_fatto", ramo == "simon")
        $ palestra_sessioni = 8 if ramo == "simon" else 4
        $ palestra_ultimo_giorno = 25
        $ telefono_pilota = _test_telefono_chiudi
        run Jump("test_giorno29")
        advance until eval fatto("test_giorno29_finito") timeout 90.0
        assert eval not _d29_scelte
        $ telefono_pilota = None
        assert eval episodio == 3 and giorno == 29
        assert eval bool(fatto("ep3_d29_jessica_insieme")) == (ramo in ("articolo", "helga", "simon"))
        assert eval bool(fatto("ep3_d29_jessica_sola")) == (ramo in ("abbandono", "taxi"))
        assert eval bool(fatto("ep3_d29_nome_detto")) == (ramo in ("articolo", "taxi"))
        assert eval bool(fatto("ep3_d29_quaderno_coperto")) == (ramo in ("articolo", "helga", "simon"))
        assert eval bool(fatto("ep3_d29_quaderno_letto")) == (ramo in ("abbandono", "taxi"))
        assert eval barbara_ultima_convocazione == (29 if sara_stagista else 0)
        assert eval sara_pseudonimo == {"articolo": "Penelope Quill", "abbandono": "Laura Fatal", "helga": "Scarlett Lace", "taxi": "Penelope Quill", "simon": "Scarlett Lace"}[ramo]
        assert eval ep3_articolo_taglio == {"articolo": "convenzionale", "abbandono": "personale", "helga": "", "taxi": "", "simon": "convenzionale"}[ramo]
        assert eval bool(fatto("inchiesta_hotel_gaston")) == (ramo == "helga")
        assert eval bool(fatto("inchiesta_taxi")) == (ramo == "taxi")
        assert eval palestra_sessioni == {"abbandono": 5, "simon": 9}.get(ramo, 4)
        assert eval simon_allenamento_livello == int(ramo == "simon")

    testcase howard_al_rientro:
        parameter crocerossina = [False, True]
        $ debug_azzera_stato()
        $ percorso("howard").interest = 8 if crocerossina else 51
        $ complesso_crocerossina = crocerossina
        $ howard_prossima_faccenda = 3
        $ _d29_scelte = ["Pitch a practical piece.", "«Then let's find them together.»", "Laura Fatal", "Cover the notebook."] + (["Go to the gym.", "Start on the bike."] if crocerossina else ["Go home."]) + ["«Just work.»"]
        $ _test_menu_giorno15(_d29_scelte)
        $ telefono_pilota = _test_telefono_chiudi
        run Jump("test_giorno29")
        advance until eval fatto("test_giorno29_finito") timeout 90.0
        assert eval not _d29_scelte
        $ telefono_pilota = None
        assert eval howard_ultima_faccenda_giorno == 29
        assert eval howard_prossima_faccenda == (4 if crocerossina else 3)
        assert eval howard_aiuti_normali == (0 if crocerossina else 1)
        assert eval fascia_corrente == FASCE.index("notte")

    testcase cg_rientro_howard_episodio2:
        parameter tenuta = ["classica", "sexy"]
        $ debug_azzera_stato()
        $ episodio = 2
        $ giorno = 17
        $ fascia_corrente = FASCE.index("sera")
        $ complesso_crocerossina = True
        $ sara_corruption = 0 if tenuta == "classica" else 100
        $ _cg_rientro_howard = None
        run Jump("test_giorno29_modulo_howard")
        advance until eval _cg_rientro_howard and renpy.last_say().what == "Sara comes back from the bathroom with her apron tied." and renpy.showing("cg_corrente") timeout 30.0
        assert eval not in_retroscena and not sara_cameriera and renpy.showing("cg_corrente")
        assert eval _cg_rientro_howard == "images/cg/ep2/howard_faccenda_rientro_" + tenuta + ".webp"

    testcase cg_faccende_settima_ottava:
        parameter numero = [7, 8]
        parameter tenuta = ["classica", "sexy"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 29
        $ fascia_corrente = FASCE.index("sera")
        $ complesso_crocerossina = True
        $ sara_cameriera = True
        $ howard_prossima_faccenda = numero
        $ sara_corruption = 0 if tenuta == "classica" else 100
        $ _cg_faccenda_howard = None
        run Jump("test_giorno29_modulo_howard")
        advance until eval _cg_faccenda_howard and renpy.showing("cg_corrente") timeout 30.0
        assert eval _cg_faccenda_howard == "images/cg/ep2/howard_faccenda_%02d_%s.webp" % (numero, tenuta)
        assert eval renpy.loadable(_cg_faccenda_howard)
        advance until eval howard_prossima_faccenda == numero + 1 timeout 30.0
        assert eval howard_ultima_faccenda_giorno == 29
