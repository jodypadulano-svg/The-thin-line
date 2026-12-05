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
