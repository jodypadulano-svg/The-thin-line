## Test del giorno 18: pranzo con Daniel (professionale, privato al primo ballo,
## ballo ripetuto) o assente, mezz'ora con Barbara, step della scala di Howard.

label test_giorno18:
    call ep2_d18
    $ segna("test_giorno18_finito")
    pause
    return

testsuite giorno18:
    testcase bivi:
        parameter ramo = ["professionale", "privato_primo", "privato_ripetuto", "senza_pranzo", "ragazzina_premio", "ragu_macchia", "rifiuto_professionale", "rifiuto_privato", "annulla_pranzo"]
        $ debug_azzera_stato()
        $ _d18_scelte = {
            "professionale": ["My usual work clothes.", "Laugh.", "«Of course.»", "Go in.", "Another cup."],
            "privato_primo": ["Joanie's black top, under the blazer.", "«Go on, then. What else did he do?»", "Take his hand.", "Skip the scene.", "«I'm sorry, I can't tonight.»", "Go in.", "Laugh and give it back."],
            "privato_ripetuto": ["My usual work clothes.", "Laugh.", "Take his hand.", "«Come on. Don't say that.»", "«Of course.»", "Go in.", "Let him guide the spoon.", "Stay for dessert."],
            "ragazzina_premio": ["Joanie's black top, under the blazer.", "Laugh.", "Give him exactly what he wants.", "«Of course.»", "Go in.", "Another cup."],
            "senza_pranzo": ["«Of course.»", "«Not tonight, Howard.»"],
            "ragu_macchia": ["«Of course.»", "Go in.", "Let him guide the spoon.", "Get home before [nome_compagno]."],
            ## Sempre contro Daniel (e niente Barbara né Howard): nessun bonus a Daniel.
            "rifiuto_professionale": ["My usual work clothes.", "«Don't talk about him like that.»", "«I'm sorry, I can't tonight.»", "«Not tonight, Howard.»"],
            "annulla_pranzo": ["Cancel. Text Daniel something came up.", "«Of course.»", "«Not tonight, Howard.»"],
            "rifiuto_privato": ["My usual work clothes.", "«Don't talk about him like that.»", "«Not here.»", "«Come on. Don't say that.»", "«I'm sorry, I can't tonight.»", "«Not tonight, Howard.»"],
            }[ramo]
        $ _test_menu_giorno15(_d18_scelte)
        $ segna("ep2_d18_pranzo_daniel_confermato", ramo not in ("senza_pranzo", "ragu_macchia"))
        ## Il sugo sulla camicetta: Interest Howard ≥ 15 oppure il Complesso.
        $ complesso_crocerossina = ramo == "ragu_macchia"
        $ segna("ep2_d17_top_ricevuto", ramo in ("privato_primo", "ragazzina_premio"))
        $ segna("ep1_d13_videoclip", ramo in ("privato_ripetuto", "rifiuto_privato"))
        $ segna("ep1_d13_cerniera", ramo in ("privato_ripetuto", "rifiuto_privato"))
        $ segna("ep1_d13_pranzo_no", ramo == "privato_ripetuto")
        $ sara_corruption = 30 if ramo == "privato_primo" else 10
        $ howard_visite = {"professionale": 1, "privato_primo": 2, "privato_ripetuto": 3, "senza_pranzo": 1, "ragazzina_premio": 1, "ragu_macchia": 3, "rifiuto_professionale": 1, "rifiuto_privato": 1, "annulla_pranzo": 1}[ramo]
        ## Sara «ragazzina» solo con Interest Daniel ≥ 12 all'arrivo.
        $ interest("daniel", 12 if ramo in ("privato_ripetuto", "ragazzina_premio", "rifiuto_privato") else 0)
        $ _d18_corr = sara_corruption
        $ _d18_conf = sara_confidence
        $ _d18_daniel = valore_interest("daniel")
        $ _d18_capa = valore_interest("capa")
        $ _d18_howard = valore_interest("howard")
        $ segna("test_giorno18_finito", False)
        run Jump("test_giorno18")
        advance until screen "telefono" timeout 120.0
        click "Go to bed"
        advance until eval fatto("test_giorno18_finito") timeout 120.0
        assert eval not _d18_scelte
        assert eval fatto("ep2_d18_pranzo_daniel") == (ramo not in ("senza_pranzo", "ragu_macchia", "annulla_pranzo"))
        ## N-256: dopo il pranzo il segreto del 13 non dice più «She said maybe».
        assert eval not fatto("ep2_d18_pranzo_daniel") or "maybe" not in segreti.get("ep1_pranzo_daniel", "")
        assert eval fatto("ep2_d18_pranzo_annullato") == (ramo == "annulla_pranzo")
        assert eval fatto("ep2_d18_cena_reggiseno") == (ramo == "ragu_macchia")
        assert eval fatto("ep2_d18_dolce_howard") == (ramo == "privato_ripetuto")
        assert eval fatto("ep2_d18_privato") == (ramo in ("privato_primo", "privato_ripetuto", "rifiuto_privato"))
        assert eval fatto("ep2_d18_ragazzina") == (ramo in ("privato_ripetuto", "ragazzina_premio", "rifiuto_privato"))
        assert eval fatto("ep2_d18_ballo") == (ramo in ("privato_primo", "privato_ripetuto"))
        assert eval fatto("ep2_d18_sfotto_josh") == (ramo == "ragazzina_premio")
        assert eval fatto("ep2_d18_ballo_ripetuto") == (ramo == "privato_ripetuto")
        assert eval fatto("ep2_d18_angolo_bocca") == (ramo == "privato_ripetuto")
        assert eval fatto("ep2_d18_bacio_orecchio") == (ramo == "privato_primo")
        assert eval fatto("ep2_d18_josh_avvisato") == (ramo == "privato_ripetuto")
        ## T-061: le chat di trama del 18 hanno l'ora della scena.
        assert eval all(m[3] is not None for k in ("daniel", "josh") for m in chat_log.get(k, []) if len(m) >= 5 and m[4] == 18 and m[1] in ("I'm so sorry, something's come up at work. I can't make lunch today.", "Of course. Another time, Sara. There will be one.", "I'm having lunch with Daniel today. He wants to talk about the book and Magnus. Just so you know.", "Daniel? Ok. Sure.", "Daniel's got me redoing Harrow. Back around nine. Sorry. Eat without me"))
        assert eval ramo != "annulla_pranzo" or [m[3] for m in chat_log["daniel"] if len(m) >= 5 and m[4] == 18] == [D18_ORA_ANNULLA, D18_ORA_ANNULLA + 1]
        assert eval sara_corruption == _d18_corr + {"professionale": 0, "privato_primo": 6, "privato_ripetuto": 3, "senza_pranzo": 0, "ragazzina_premio": 4, "ragu_macchia": 2, "rifiuto_professionale": 0, "rifiuto_privato": 0, "annulla_pranzo": 0}[ramo]
        assert eval sara_confidence == _d18_conf + {"privato_primo": 1, "rifiuto_professionale": 2, "rifiuto_privato": 3, "annulla_pranzo": 1}.get(ramo, 0)
        assert eval valore_interest("daniel") == _d18_daniel + {"professionale": 1, "privato_primo": 5, "privato_ripetuto": 4, "senza_pranzo": 0, "ragazzina_premio": 4, "ragu_macchia": 0, "rifiuto_professionale": 0, "rifiuto_privato": 0, "annulla_pranzo": 0}[ramo]
        assert eval valore_interest("capa") == _d18_capa + (0 if ramo in ("privato_primo", "rifiuto_professionale", "rifiuto_privato") else 1)
        assert eval ha_numero("capa") == (ramo not in ("privato_primo", "rifiuto_professionale", "rifiuto_privato"))
        assert eval valore_interest("howard") == _d18_howard + {"professionale": 4, "privato_primo": 2, "privato_ripetuto": 5, "senza_pranzo": 0, "ragazzina_premio": 4, "ragu_macchia": 6, "rifiuto_professionale": 0, "rifiuto_privato": 0, "annulla_pranzo": 0}[ramo]
        assert eval howard_visite == {"professionale": 2, "privato_primo": 3, "privato_ripetuto": 4, "senza_pranzo": 1, "ragazzina_premio": 2, "ragu_macchia": 4, "rifiuto_professionale": 1, "rifiuto_privato": 1, "annulla_pranzo": 1}[ramo]

    ## REV-18.3: ogni scelta d'abito deve risolvere le CG del giorno 18,
    ## comprese le scene con originale condiviso per i rami con pantaloni.
    testcase varianti_cg:
        parameter abito = ["top", "grigio", "lavoro"]
        $ debug_azzera_stato()
        $ segna("ep2_d18_top_nero", abito == "top")
        $ segna("ep2_d18_vestito_grigio", abito == "grigio")
        $ _d18_suffisso = {"top": "", "grigio": "_grigio", "lavoro": "_lavoro"}[abito]
        $ _d18_suffisso_esterno = {"top": "_top", "grigio": "_grigio", "lavoro": "_lavoro"}[abito]
        assert eval d18_abito_cg("autobus_avvisa_josh", "_top") == "images/cg/ep2/d18_autobus_avvisa_josh%s.webp" % _d18_suffisso_esterno
        assert eval d18_abito_cg("04_saletta") == "images/cg/ep2/d18_04_saletta%s.webp" % _d18_suffisso
        assert eval d18_abito_cg("09_mandibola") == "images/cg/ep2/d18_09_mandibola%s.webp" % _d18_suffisso
        assert eval d18_abito_cg("uscita_daniel_mano_schiena") == "images/cg/ep2/d18_uscita_daniel_mano_schiena%s.webp" % ("_grigio" if abito == "grigio" else "")
        assert eval d18_abito_cg("11_ritratti", "_top") == "images/cg/ep2/d18_11_ritratti%s.webp" % ("" if abito == "lavoro" else _d18_suffisso_esterno)
        assert eval d18_abito_cg("pianerottolo_messaggio_josh", "_top") == "images/cg/ep2/d18_pianerottolo_messaggio_josh%s.webp" % _d18_suffisso_esterno
