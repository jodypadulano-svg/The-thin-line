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
        parameter ramo = ["romanzo", "romanzo_6b", "paul_min", "paul_max", "paul_6b", "paul_basso", "paul_joanie", "howard_notte", "chat_ring", "chat_bassa", "chat_alta", "chat_alta_tace"]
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
            if ramo in ("romanzo_6b", "paul_6b", "chat_ring", "chat_bassa", "chat_alta", "chat_alta_tace"):
                segna("daniel_tocco")
                segna("ep3_d38_daniel_tocco")
            if ramo == "paul_joanie":
                segna("ep3_d38_notte_joanie")
            if ramo == "howard_notte":
                segna("ep3_d38_notte_howard")
        $ _s39 = {
            "romanzo": [],
            "romanzo_6b": ["Delete it."],
            ## Bivio delle 13:00 (Jody, 19/12): mandare la frase e lasciar suonare; rispondere col grado minimo (0) e massimo (8).
            "chat_ring": ["Send it.", "Let it ring."],
            "chat_bassa": ["Send it.", "Take it to the ladies'.", "«Daniel, I'm at work.»", "«You know where.»",
                           "«Daniel, someone could walk in.»", "«Daniel.»"],
            "chat_alta": ["Send it.", "Take it to the ladies'.", "«I've thought about nothing else since last night.»",
                          "«Everywhere. And I want it back.»", "«It's already there.»", "«I'm yours. Whatever you want.»",
                          "«Does it make you hard when I talk badly about [nome_compagno]?»"],
            "chat_alta_tace": ["Send it.", "Take it to the ladies'.", "«I've thought about nothing else since last night.»",
                               "«Everywhere. And I want it back.»", "«It's already there.»", "«I'm yours. Whatever you want.»",
                               "Let it end there."],
            "paul_min": ["Let it go.", "Let it go.", "Raise an eyebrow.", "Keep it vague.", "Stay at the table.", "Let it go.",
                         "«It was a nice evening. That's all it was.»"],
            "paul_max": ["«Since when do you play tennis?»", "«Which drawer? I've been through all of them.»", "Laugh.",
                         "Tell him about the novel.", "Dance with Paul.", "«Every Wednesday. You didn't know?»",
                         "«I liked it. I'm allowed to like things.»"],
            "paul_6b": ["Delete it.", "Let it go.", "Let it go.", "Laugh.", "Tell him about the novel.", "Dance with Paul.", "Let it go.",
                        "«I'm glad [nome_compagno] was there.»"],
            "paul_basso": ["Let it go.", "Let it go.", "Laugh.", "Tell him about the novel.", "Dance with Paul.", "Let it go.",
                           "«I'm glad [nome_compagno] was there.»"],
            "paul_joanie": ["Let it go.", "Let it go.", "Laugh.", "Keep it vague.", "Stay at the table.", "Let it go.",
                            "«It was a nice evening. That's all it was.»"],
            "howard_notte": [],
            }[ramo]
        $ _test_menu_giorno15(_s39)
        $ _c39 = (sara_corruption, sara_confidence, josh_suspicion, interest_josh)
        $ _i39_daniel = valore_interest("daniel")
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
        assert eval sara_corruption - _c39[0] == (1 if ramo in ("paul_max", "paul_6b", "paul_basso") else 0) + {"chat_ring": 1, "chat_bassa": 3, "chat_alta": 4, "chat_alta_tace": 3}.get(ramo, 0)
        assert eval josh_suspicion - _c39[2] == (2 if ramo in ("chat_bassa", "chat_alta", "chat_alta_tace") else 0) and interest_josh == _c39[3]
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
        assert eval ("An inch below where Daniel's were" in _testo39) == (ramo in ("romanzo_6b", "paul_6b", "chat_ring", "chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval ("He asks. Daniel waited." in _testo39) == (ramo == "paul_6b")
        assert eval ("Not today. Today you rest." in _testo39) == (ramo == "howard_notte")
        assert eval ("DON'T MAKE PLANS" in _testo39) == (ramo == "paul_joanie")
        assert eval ramo != "paul_joanie" or any("Half eight" in str(r) for r in chat_log.get("josh", []))
        assert eval "[nome_compagno]" not in _testo39
        ## Bivio della chat con Daniel (13:00): «Delete it.» non cambia nulla; mandarla Interest Daniel +1 e flag; in bagno il grado (0-8).
        assert eval valore_interest("daniel") - _i39_daniel == {"chat_ring": 1, "chat_bassa": 2, "chat_alta": 2, "chat_alta_tace": 2}.get(ramo, 0)
        assert eval bool(fatto("ep3_d39_frase_daniel_mandata")) == ramo.startswith("chat_")
        assert eval bool(fatto("ep3_d39_daniel_chiamata_risposta")) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval (fatto("ep3_d39_daniel_chiamata_grado") or 0) == {"chat_alta": 8, "chat_alta_tace": 8}.get(ramo, 0)
        ## La chat con Daniel nel telefono (Jody, 19/12): prima e dopo la telefonata, il selfie compreso, con gli orari di D39_ORA_DANIEL.
        $ _chat_d39 = chat_log.get("daniel", [])
        $ _sara_d39 = [m for m in _chat_d39 if len(m) > 4 and m[4] == 39]
        assert eval ("I can still feel your hands." in [m[1] for m in _sara_d39 if m[0] == "sara"]) == (ramo.startswith("chat_"))
        assert eval any("sitting on her hands" in m[1] for m in _sara_d39 if m[0] == "daniel") == (ramo == "chat_ring")
        assert eval ("sitting on her hands" in _testo39) == (ramo == "chat_ring")
        assert eval ("I should have said no. I didn't want to" in _testo39) == (ramo == "chat_bassa")
        assert eval ("I'm not hiding it from him any more" in _testo39) == (ramo in ("chat_alta", "chat_alta_tace"))
        assert eval ("like taking off a ring" in _testo39) == (ramo in ("romanzo_6b", "paul_6b"))
        ## Ramo di Josh nella telefonata (grado 8, deroga a D3 solo qui, Jody 19/12): flag, Daniel perde il filo, nessun altro effetto.
        assert eval bool(fatto("ep3_d39_daniel_josh_parlato")) == (ramo == "chat_alta")
        assert eval ("Daniel Blake lose the thread of a sentence" in _testo39) == (ramo == "chat_alta")
        assert eval ("Some things keep better unsaid" in _testo39) == (ramo == "chat_alta_tace")
        ## Il selfie che Daniel chiede in cambio (chi risponde alla telefonata): flag, segreto (Suspicion +2), nessun altro effetto.
        assert eval bool(fatto("ep3_d39_daniel_selfie")) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval ("ep3_d39_selfie_daniel" in segreti) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval ("Photo sent" in _testo39) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval any(m[2] == "images/cg/ep3/d39_d10_selfie.webp" and m[0] == "sara" and m[3] == 13 * 60 + 12 for m in _sara_d39) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))
        assert eval any(m[0] == "daniel" and "Don't wash it off" in m[1] and m[3] == 13 * 60 + 13 for m in _sara_d39) == (ramo in ("chat_bassa", "chat_alta", "chat_alta_tace"))

