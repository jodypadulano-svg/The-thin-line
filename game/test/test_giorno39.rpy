## Giorno 39, «Track Nine»: risvegli fuori casa, il filo della tappa 6b, la sera con Paul (minimo e massimo
## dell'Interest, incongruenze, ballo) e la sera del romanzo con la presentazione del 45.
## Scritto il 18/12 senza SDK Ren'Py a disposizione: da eseguire prima di considerare verificata la giornata.

label test_giorno39_intero:
    call ep3_d39
    $ segna("test_giorno39_finito")
    jump test_giorno39_fermo

label test_giorno39_fermo:
    pause
    jump test_giorno39_fermo

testsuite giorno39:
    testcase giornata:
        parameter ramo = ["romanzo", "romanzo_6b", "paul_min", "paul_max", "paul_6b", "paul_basso", "paul_joanie", "howard_notte"]
        $ debug_azzera_stato()
        $ episodio = 3
        $ giorno = 38
        $ telefono_pilota = _test_telefono_chiudi
        $ BARBARA_CONVOCAZIONI["probabilita"] = 0.0
        python:
            ## «paul_basso»: Corruption sotto la soglia di Paul (40), quindi il ballo è la versione corta (Jody, 18/12).
            sara_corruption = 20 if ramo == "paul_basso" else 60
            if ramo in ("paul_min", "paul_max", "paul_6b", "paul_basso", "paul_joanie"):
                segna("paul_abilitato")
            if ramo in ("romanzo_6b", "paul_6b"):
                segna("daniel_tocco")
                segna("ep3_d38_daniel_tocco")
            if ramo == "paul_joanie":
                segna("ep3_d38_notte_joanie")
            if ramo == "howard_notte":
                segna("ep3_d38_notte_howard")
        $ _s39 = {
            "romanzo": [],
            "romanzo_6b": [],
            "paul_min": ["Let it go.", "Let it go.", "Raise an eyebrow.", "Keep it vague.", "Stay at the table.", "Let it go.",
                         "«It was a nice evening. That's all it was.»"],
            "paul_max": ["«Since when do you play tennis?»", "«Which drawer? I've been through all of them.»", "Laugh.",
                         "Tell him about the novel.", "Dance with Paul.", "«Every Wednesday. You didn't know?»",
                         "«I liked it. I'm allowed to like things.»"],
            "paul_6b": ["Let it go.", "Let it go.", "Laugh.", "Tell him about the novel.", "Dance with Paul.", "Let it go.",
                        "«I'm glad [nome_compagno] was there.»"],
            "paul_basso": ["Let it go.", "Let it go.", "Laugh.", "Tell him about the novel.", "Dance with Paul.", "Let it go.",
                           "«I'm glad [nome_compagno] was there.»"],
            "paul_joanie": ["Let it go.", "Let it go.", "Laugh.", "Keep it vague.", "Stay at the table.", "Let it go.",
                            "«It was a nice evening. That's all it was.»"],
            "howard_notte": [],
            }[ramo]
        $ _test_menu_giorno15(_s39)
        $ _c39 = (sara_corruption, sara_confidence, josh_suspicion, interest_josh)
        $ _history_list[:] = []
        run Jump("test_giorno39_intero")
        advance until eval fatto("test_giorno39_finito") timeout 180.0
        $ telefono_pilota = None
        $ _testo39 = " ".join(h.what or "" for h in _history_list)
        assert eval not _s39
        assert eval giorno == 39 and fascia_corrente == FASCE.index("notte") and not in_retroscena
        ## Interest Paul: minimo 17 tutto automatico, massimo 25 (Jody, 18/12). Nessuna Suspicion, nessun punto a Josh.
        assert eval valore_interest("paul") == {"paul_min": 17, "paul_max": 25, "paul_6b": 25, "paul_basso": 25, "paul_joanie": 18}.get(ramo, 0)
        assert eval percorso("paul").incontrato == ramo.startswith("paul")
        assert eval sara_corruption - _c39[0] == (1 if ramo in ("paul_max", "paul_6b", "paul_basso") else 0)
        assert eval josh_suspicion == _c39[2] and interest_josh == _c39[3]
        ## Il ballo: la versione lunga (flag «audace» e quattro righe in più) solo con Corruption >= 40 (soglia di Paul).
        assert eval bool(fatto("ep3_d39_paul_ballo")) == (ramo in ("paul_max", "paul_6b", "paul_basso"))
        assert eval bool(fatto("ep3_d39_paul_ballo_audace")) == (ramo in ("paul_max", "paul_6b"))
        assert eval ("I wasn't dancing with Paul" in _testo39) == (ramo in ("paul_max", "paul_6b"))
        assert eval (fatto("ep3_d39_paul_dubbi") or 0) == (3 if ramo == "paul_max" else 0)
        assert eval bool(fatto("ep3_d39_paul_numero")) == ramo.startswith("paul")
        ## Il contatto di Paul entra in rubrica il 40, quando la sua chat esiste.
        assert eval "paul" not in rubrica
        assert eval fatto("ep3_d39_presentazione") == ("paul" if ramo.startswith("paul") else "online")
        ## Il filo della 6b solo a chi l'ha vissuta; il codice Josh–Paul mai spiegato.
        assert eval ("An inch below where Daniel's were" in _testo39) == (ramo in ("romanzo_6b", "paul_6b"))
        assert eval ("He asks. Daniel waited." in _testo39) == (ramo == "paul_6b")
        assert eval ("Not today. Today you rest." in _testo39) == (ramo == "howard_notte")
        assert eval ("DON'T MAKE PLANS" in _testo39) == (ramo == "paul_joanie")
        assert eval ramo != "paul_joanie" or any("Half eight" in str(r) for r in chat_log.get("josh", []))
        assert eval "[nome_compagno]" not in _testo39
