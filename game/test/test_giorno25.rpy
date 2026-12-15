## Test del giorno 25: inchiesta a tre rami, Daniel con un'altra donna, Hugo in banca (regola A6),
## palestra (progressi a 8 sessioni, primo allenamento in coppia a 8 sessioni e Simon 25, Simon e Joanie),
## cena con Josh, telefono.

label test_giorno25:
    call ep2_d25
    $ segna("test_giorno25_finito")
    jump test_giorno25_fermo

label test_giorno25_fermo:
    pause
    jump test_giorno25_fermo

init python:
    def _d25_pilota():
        return ("chiudi", None)

    D25_SCELTE = {
        ## Tutto: vecchio caso, Hugo obbedito, palestra con progressi e coppia, resta a guardare.
        "pieno": ["Look for the other woman in the archive.", "Tell him it's stiff.", "Sit and write.",
                  "Go to the gym.", "Train with him.", "Stay a moment.", "Tell him it went well."],
        ## Brava: niente inchiesta, ritocca la bozza, manda il discorso la sera, a casa.
        "brava": ["Polish it without changing it.", "I'll send it to you tonight.", "Go home.",
                  "Tell him what Hugo's like at work."],
        ## Poche sessioni: infruttuosa (foto), palestra senza progressi né coppia, se ne va.
        "poche": ["Ask the photo desk for pictures of that corner.", "Tell him it's stiff.",
                  "I'll send it to you tonight.", "Go to the gym.", "Take the bottle and go.", "Tell him it went well."],
        ## Coppia rimandata: parziale (Roberta), progressi sì, allenamento in coppia rimandato.
        "rimandata": ["Ask Roberta. She's been here longer.", "Polish it without changing it.", "Sit and write.",
                      "Go to the gym.", "Another time.", "Take the bottle and go.", "Tell him it went well."],
    }
    ## Hugo, Simon, Josh, Confidence.
    D25_ATTESI = {
        "pieno":     (3, 2, 1, 2),
        "brava":     (1, 0, 0, 0),
        "poche":     (1, 0, 1, 2),
        "rimandata": (3, 0, 1, 1),
    }

    def _d25_stato():
        return (store.interest_hugo, valore_interest("simon"), valore_interest("josh"), store.sara_confidence)

testsuite giorno25:
    testcase tre_rami:
        $ debug_azzera_stato()
        $ giorno = 25
        ## Casella 1 non fatta: archivio + commissariato + foto (senza scontrino).
        assert eval inchiesta_azioni() == ["inchiesta_archivio", "inchiesta_commissariato", "inchiesta_foto_archivio"]
        ## Casella 2 da fare, commissariato fatto, con lo scontrino: lampione + cronista + supermercato.
        $ segna("ep2_d23_nadia_luogo_ritrovamento")
        $ segna("ep2_d23_nadia_versione_ufficiale")
        $ segna("ep2_d22_targa")
        assert eval inchiesta_azioni() == ["inchiesta_lampione", "inchiesta_cronista", "inchiesta_supermercato"]
        ## Casella 3: vecchio caso + Roberta + lampione vuoto.
        $ segna("inchiesta_altra_vittima")
        $ segna("inchiesta_cronista")
        $ segna("ep2_d23_nadia_supermercato")
        assert eval inchiesta_azioni() == ["inchiesta_vecchio_caso", "inchiesta_roberta", "inchiesta_lampione_vuoto"]
        ## Il 24 resta col vecchio motore.
        $ giorno = 24
        $ segna("inchiesta_vecchio_caso")
        assert eval inchiesta_azioni() == []
        ## Contatore: 4 sessioni obbligatorie + 3 facoltative.
        $ debug_azzera_stato()
        assert eval palestra_sessioni_passate() == 4
        $ segna("ep1_palestra_da_sola")
        $ segna("ep1_d13_palestra")
        $ segna("ep2_d20_palestra")
        assert eval palestra_sessioni_passate() == 7

    testcase bivi:
        parameter ramo = ["pieno", "brava", "poche", "rimandata"]
        $ debug_azzera_stato()
        $ _d25_scelte = list(D25_SCELTE[ramo])
        $ _test_menu_giorno15(_d25_scelte)
        $ telefono_pilota = _d25_pilota
        $ giorno_entrata = 25
        $ interest_josh = 50
        $ redazione_prossimo_evento = len(REDAZIONE_EVENTI)
        $ _accettata = ramo != "brava"
        $ segna("ep2_d22_inchiesta_accettata", _accettata)
        $ segna("ep2_d22_inchiesta_rifiutata", not _accettata)
        $ segna("ep2_d23_nadia_luogo_ritrovamento", _accettata)
        $ segna("inchiesta_altra_vittima", ramo in ("pieno", "rimandata"))
        $ segna("ep2_d22_targa", ramo == "rimandata")
        $ segna("ep2_d23_nadia_versione_ufficiale", ramo == "rimandata")
        $ segna("inchiesta_cronista", ramo == "rimandata")
        $ _tutte = ramo in ("pieno", "rimandata")
        $ segna("ep1_palestra_da_sola", _tutte)
        $ segna("ep1_d13_palestra", _tutte)
        $ segna("ep2_d20_palestra", _tutte)
        $ percorso("simon").interest = 30 if _tutte else 10
        $ percorso("daniel").interest = 20
        ## T-067: nel ramo pieno Simon scrive sui gradini della banca.
        $ segna("simon_palestra_frequente", ramo == "pieno")
        $ rubrica.append("simon") if ramo == "pieno" and "simon" not in rubrica else None
        $ _d25_prima = _d25_stato()
        $ segna("test_giorno25_finito", False)
        run Jump("test_giorno25")
        advance until eval fatto("test_giorno25_finito") timeout 120.0
        $ telefono_pilota = None
        $ print("GIORNO25", ramo, [b - a for a, b in zip(_d25_prima, _d25_stato())])
        assert eval not _d25_scelte
        assert eval tuple(b - a for a, b in zip(_d25_prima, _d25_stato())) == D25_ATTESI[ramo]
        assert eval giorno == 25 and not in_retroscena
        assert eval bool(fatto("inchiesta_vecchio_caso")) == (ramo == "pieno")
        assert eval bool(fatto("inchiesta_roberta")) == (ramo == "rimandata")
        assert eval bool(fatto("inchiesta_foto_archivio")) == (ramo == "poche")
        assert eval bool(fatto("ep2_d25_palestra")) == (ramo != "brava")
        assert eval bool(fatto("ep2_d25_hugo_discorso_inviato")) == (ramo in ("brava", "poche"))
        ## T-067: i messaggi di Simon del 25 hanno l'ora.
        assert eval all(m[3] is not None for m in chat_log.get("simon", []) if len(m) >= 5 and m[4] == 25)
        assert eval any(m[3] == D25_ORA_SIMON for m in chat_log.get("simon", []) if len(m) >= 5 and m[4] == 25) == (ramo == "pieno")
        assert eval palestra_sessioni == {"pieno": 8, "brava": 4, "poche": 5, "rimandata": 8}[ramo]
        assert eval bool(fatto("simon_progressi_fatto")) == _tutte
        assert eval bool(fatto("simon_coppia_fatto")) == (ramo == "pieno")
        assert eval bool(fatto("ep2_d25_visto_joanie_simon")) == (ramo != "brava")
        assert eval bool(fatto("ep2_d25_ha_guardato_joanie_simon")) == (ramo == "pieno")
        assert eval howard_visite == 0
