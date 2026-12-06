## Quando si attivano le faccende di Howard (Jody, 05/12): Interest > 50 oppure il
## Complesso della Crocerossina, con il percorso non chiuso.
## Lancia con:  ... test howard_faccende   (un secondo)

testsuite howard_faccende:
    testcase condizione:
        $ debug_azzera_stato()
        $ giorno = 22
        $ interest("howard", 10)
        ## Poco Interest, niente Crocerossina: niente faccende.
        assert eval not howard_puo_fare_faccenda(22, "sera", True, True, False, 0, valore_interest("howard"))
        ## Col complesso della Crocerossina partono anche con Interest basso.
        $ complesso_crocerossina = True
        assert eval howard_puo_fare_faccenda(22, "sera", True, True, False, 0, valore_interest("howard"))
        ## Le altre condizioni restano: non di giorno, non due volte lo stesso giorno, non prima del 17.
        assert eval not howard_puo_fare_faccenda(22, "lavoro", True, True, False, 0, valore_interest("howard"))
        assert eval not howard_puo_fare_faccenda(22, "sera", True, True, False, 22, valore_interest("howard"))
        assert eval not howard_puo_fare_faccenda(16, "sera", True, True, False, 0, valore_interest("howard"))
        ## Percorso chiuso: la Crocerossina da sola non basta.
        $ percorso("howard").chiuso = True
        assert eval not howard_puo_fare_faccenda(22, "sera", True, True, False, 0, valore_interest("howard"))
        ## Senza complesso, sopra 50 vale come prima.
        $ percorso("howard").chiuso = False
        $ complesso_crocerossina = False
        assert eval howard_puo_fare_faccenda(22, "sera", True, True, False, 0, 51)

## Punto 5 (Jody 06/12): con la Crocerossina e poco Interest la faccenda parte davvero
## e arriva in fondo. Punto 6: nell'Episodio 2 la tenuta resta classica o sexy.
label test_howard_faccenda_intera:
    call howard_faccende_dopo_lavoro(True, True, False)
    $ segna("test_howard_faccenda_finita")
    pause
    return

testsuite howard_faccende_flusso:
    testcase crocerossina_poco_interest:
        $ debug_azzera_stato()
        $ giorno = 22
        $ episodio = 2
        $ fascia_corrente = FASCE.index("sera")
        $ interest("howard", 8)
        $ complesso_crocerossina = True
        $ segna("test_howard_faccenda_finita", False)
        run Jump("test_howard_faccenda_intera")
        advance until eval fatto("test_howard_faccenda_finita") timeout 60.0
        assert eval sara_cameriera and howard_ultima_faccenda_giorno == 22 and howard_prossima_faccenda == 2

    testcase tenuta_episodio2:
        $ episodio = 2
        assert eval howard_tenuta_faccende(50) == "classica" and howard_tenuta_faccende(150) == "sexy"
        assert eval howard_tenuta_faccende(250) == "sexy" and howard_tenuta_faccende(400) == "sexy"
        $ episodio = 3
        assert eval howard_tenuta_faccende(250) == "seminuda" and howard_tenuta_faccende(400) == "nuda"
