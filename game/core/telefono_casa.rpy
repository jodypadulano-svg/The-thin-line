## Le chat di casa (Jody, 10/12/2026): Josh, Mum, Dad. In rubrica dal giorno 14, nessun punto.
## Josh: journal automatico e di sola lettura, dal giorno 1; la sera Sara non gli scrive, è lì con lei.
## Mum e Dad: uno scambio per sessione ciascuno; prima i racconti nuovi (una volta), poi i generici a rotazione.
## Testi: docs/narrative/chat-josh-giorni1-31-2026-12-10.md e chat-mamma-papa-2026-12-10.md.
## Non sono percorsi: restano fuori da contatti(), che passa tutto a percorso().

default josh_journal_giorni = []       # giorni già scritti nella chat di Josh
default casa_racconti = []             # racconti già fatti a Mum e Dad
default casa_generici = {}             # chiave -> prossimo scambio generico
default casa_scritti = []              # a chi Sara ha già scritto in questa sessione

## Dettaglio del panino sulla scrivania, senza Sara o la redazione.
image d9_panino_josh = Transform("images/cg/ep1/d2_03_pranzo_scrive.webp", crop=(1040, 747, 306, 175))
## Solo la pagina fotografata, senza mostrare il telefono di Sara nella foto.
image d12_foto_articolo = Transform("images/cg/ep1/d12_02_telefono.webp", crop=(0.737, 0.015, 0.26, 0.51))

init -4 python:

    NOMI_CASA = {"mum": "Mum", "dad": "Dad"}

    ## T-047: la scena e lo storico usano gli stessi testi.
    D11_RITARDO_JOSH = "Daniel strikes again. An hour late, maybe more. Sorry sorry sorry. Your doorman owes you."
    D11_CAFFE_SARA = "Howard found my keys!! Behind the post boxes of all places. Having a coffee next door."
    D11_CAFFE_HOWARD = "I'm at Howard's for coffee. He found my keys!! They were behind the post boxes. See you in a bit."
    D11_RIENTRO_SARA = "Back home now. I got to use my own key ❤"

    ## T-049/050. Le risposte dipendono da chi riceve la foto per primo.
    D12_JOSH_PRIMO = ("OH MY GOD",
                      "I'm in a meeting. I'm reading it under the table. I'm going to cry in front of the sales team.",
                      "I'm so proud of you I could burst. Printing it. Putting it on my monitor. Everybody is going to see it.")
    D12_JOSH_SECONDO = "AMAZING. Printing it. So proud of you."
    D12_VOCALE_JOANIE = ("WHO'S LAUGHING? WHO IS LAUGHING? I'm buying ten copies. I'm buying the newsagent. I'm framing it in my bathroom!",
                         "My best friend is a JOURNALIST. A real one. With a NAME.")
    D12_RITARDO_JOSH = "Daniel wants the big contract signed before his party tomorrow. Eight o'clock. Then I'm ALL yours, Miss Front Page."

    def d12_didascalia_articolo():
        pagina = "7" if fatto("ep1_d3_proposta_cinema") else "11"
        testo = "Look who's in the paper." if fatto("ep1_d12_primo_josh") else "Don't laugh."
        return "Page {}. {}".format(pagina, testo)

    def _d12_articolo(chi):
        josh_primo = fatto("ep1_d12_primo_josh")
        if not josh_primo and not fatto("ep1_d12_prima_joanie"):
            return []
        primo = josh_primo if chi == "josh" else not josh_primo
        minuto = 526 if primo else (528 if chi == "josh" else 527)
        foto = ("sara", d12_didascalia_articolo() if primo else "", "d12_foto_articolo", minuto, 12)
        if chi == "josh":
            if primo:
                return [foto] + [("josh", testo, None, minuto, 12) for testo in D12_JOSH_PRIMO]
            return [foto, ("josh", D12_JOSH_SECONDO, None, 531, 12)]
        if primo:
            return [foto, ("amica", "Voice message · " + " ".join(D12_VOCALE_JOANIE), None, minuto, 12)]
        return [foto, ("amica", "!!!!!!!!!!!", None, minuto, 12),
                ("amica", "Voice message · (mostly screaming)", None, minuto, 12)]

    def d12_archivia_joanie():
        """Stessa operazione dopo la scena e nei vecchi salvataggi, senza punti chat."""
        nuovi = _d12_articolo("amica")
        if not nuovi:
            return
        log = store.chat_log.setdefault("amica", [])
        if any(len(m) >= 5 and m[4] == 12 and m[2] == "d12_foto_articolo" for m in log):
            return
        i = next((i for i, m in enumerate(log) if len(m) >= 5 and m[4] is not None and m[4] > 12), len(log))
        log[i:i] = nuovi

    config.after_load_callbacks.append(d12_archivia_joanie)

    ## Un minuto iniziale (+1 per riga) oppure gli orari espliciti dello scambio.
    ## giorno -> (orario, [(chi, testo[, immagine])])
    JOSH_JOURNAL = {
        1: (785, [("sara", "I'm so sorry. I was clearing space and I deleted our whole chat. All of it."),
                  ("josh", "Even the goat?"), ("sara", "Especially the goat.")]),
        2: (785, [("sara", "Joanie's dragging me to the gym tonight. If I don't come back, she gets my plants."),
                  ("josh", "And what do I get?"), ("sara", "The watering can.")]),
        3: (785, [("sara", "What do I wear to meet your boss?"),
                  ("josh", "Anything. You'd look good in a curtain."), ("sara", "Fine. You're putting it back up.")]),
        ## T-043: «NO.» arriva quattro secondi dopo la foto, sempre alle 8:25.
        5: ((505, 505, 506, 507), [("sara", "", "images/cg/ep1/d5_01_patente.webp"), ("josh", "NO."),
                  ("josh", "You are an angel. A saint. Lunch? My office is ten minutes from yours. I'll buy you the bad coffee from the machine."),
                  ("sara", "Deal. The bad coffee had better be good.")]),
        ## T-044: Sara esce alle 9:15. Josh risponde alle 10:31, dopo la visita di Howard.
        6: ((555, 631, 632), [("sara", "Gone shopping. You were diagonal. I didn't want to disturb the geometry."),
                  ("josh", "I'm awake. Is there bread?"), ("sara", "In the kitchen. Save me the crusty end.")]),
        8: (785, [("josh", "Daniel smiled at me in the lift. Should I be worried?"), ("sara", "Check your pockets.")]),
        9: (920, [("josh", "Bad news. Daniel's put me on until nine. Maybe later. Don't wait up for dinner, I'll grab something. Sorry sorry sorry.")]),
        10: (785, [("sara", "Any news of my keys?"), ("josh", "Your doorman is investigating.")]),
        11: (1100, [("josh", D11_RITARDO_JOSH)]),
        12: (1110, [("josh", D12_RITARDO_JOSH)]),
        13: (675, [("sara", "Joanie's put me in six dresses."), ("josh", "Did you get one?"),
                   ("sara", "I got one. You'll see.")]),
        15: (785, [("sara", "Barbara's spread my article across the whole meeting table. I'm being very normal about it."),
                   ("josh", "Are you?"), ("sara", "No.")]),
        16: (785, [("sara", "If Joanie gets there before me tonight, hide the good wine."),
                   ("josh", "Already hidden. She knows where.")]),
        17: (960, [("sara", "They took my photo for the website. I didn't smile."),
                   ("josh", "Did they get your good side?"), ("sara", "Which one's my good side?"), ("josh", "Yes.")]),
        19: (785, [("sara", "I've read Magnus's email four times. It still says ten o'clock."),
                   ("josh", "Try a fifth. It might say eleven.")]),
        20: (785, [("sara", "He didn't say yes."), ("josh", "Did he say no?"),
                   ("sara", "He let me have the chair by the window."), ("josh", "I'll paint a chair on the shield.")]),
        21: (785, [("josh", "There's a gryphon. I need you to know there's a gryphon."), ("sara", "Don't let it out.")]),
        22: (785, [("sara", "How's your Monday?"), ("josh", "I'll tell you tonight.")]),
        23: (785, [("josh", "Mark wants to know my dwarf's shoe size. I think he's taking this seriously."),
                   ("sara", "What did you say?"), ("josh", "Wide.")]),
        24: (660, [("josh", "Eight hours to the dwarf."), ("sara", "Biscuits?"), ("josh", "Two packets.")]),
        25: (785, [("sara", "Proof day. If I stop answering, I'm under the commas."),
                   ("josh", "I'll send Howard with a shovel.")]),
        26: (785, [("sara", "Any word from your dad?"),
                   ("josh", "No. That's how I know he's nervous. How's your day?"), ("sara", "Quiet.")]),
        27: (690, [("sara", "Two bottles of wine, same price. Help."), ("josh", "The one with the animal on it."),
                   ("sara", "They've both got an animal on it.")]),
        29: (785, [("sara", "Jessica says I've got a Sunday face."), ("josh", "What's a Sunday face?"),
                   ("sara", "Like somebody's fed me.")]),
        30: (1060, [("josh", "Outside. Double-parked. Come down before I'm a parking ticket."), ("sara", "Two minutes.")]),
        31: (785, [("josh", "Do clerics wear hats?"), ("sara", "You're asking the wrong girl."),
                   ("josh", "I'm asking the only girl.")]),
        32: (785, [("sara", "Eight pages on Richard Greene. Barbara's walking about like it's her wedding."),
                   ("josh", "Is there cake?"), ("sara", "There's a flatplan.")]),
        33: (785, [("sara", "There's a biscuit tin in the newsroom kitchen with no biscuits in it. Somebody put the lid back on."),
                   ("josh", "That's the saddest thing you've ever sent me.")]),
        36: (785, [("sara", "Monday has opinions."), ("josh", "Tell Monday I'm doing risotto.")]),
        ## Solo se Darius viene a cena (ep3_d37_darius_viene, scheda del giorno 37).
        37: (1050, [("josh", "Darius is coming for dinner. I said yes before I asked you. Sorry x"),
                    ("sara", "Make the sauce.")]),
    }

    ## Giorno 9: Sara risponde subito. Josh risponde subito o dopo venti minuti.
    ## Il messaggio delle 18 è comune anche ai vecchi salvataggi privi della scelta.
    D9_MESSAGGIO_HOWARD = "I'm next door at Howard's. He's making coffee. I'll wait here till you get home."
    JOSH_JOURNAL_D9 = {
        "dolce": [("sara", "Poor love. I'll keep the bed warm. Eat something that isn't from a machine.", None, 920, 9),
                  ("josh", "❤", "d9_panino_josh", 920, 9)],
        "irritata": [("sara", "Again? It's the second time this month. Does Daniel know you have a life?", None, 920, 9),
                     ("josh", "I know. I'm sorry. It's not up to me.", None, 940, 9)],
    }

    def _martedi_josh(scelta):
        ora, righe = JOSH_JOURNAL[9]
        primo = righe[0] + (None, ora, 9)
        ultimo = ("sara", D9_MESSAGGIO_HOWARD, None, 18 * 60, 9)
        return [primo] + JOSH_JOURNAL_D9.get(scelta, []) + [ultimo]

    def d9_ora_joanie():
        """La foto arriva cinque minuti dopo la risposta di Josh."""
        scambio = JOSH_JOURNAL_D9.get(fatto("ep1_d9_risposta_josh"))
        return (scambio[-1][3] if scambio else JOSH_JOURNAL[9][0]) + 5

    def _aggiorna_ora_joanie_d9():
        if fatto("ep1_d9_risposta_josh") not in JOSH_JOURNAL_D9:
            return
        log = store.chat_log.get("amica", [])
        for i, m in enumerate(log):
            if len(m) == 5 and m[4] == 9 and m[3] is None:
                log[i] = m[:3] + (d9_ora_joanie(), 9)

    config.after_load_callbacks.append(_aggiorna_ora_joanie_d9)

    ## I messaggi di trama dei vecchi salvataggi non hanno il giorno: sono del 4, salvo questi del 18.
    _JOSH_D18 = ("I'm having lunch with Daniel", "Daniel? Ok. Sure.", "That's good, actually.",
                 "He's keeping me late", "Daniel's got me redoing Harrow")

    def _giorno_messaggio_josh(m):
        if len(m) > 4:
            return m[4]
        return 18 if m[1].startswith(_JOSH_D18) else 4

    def _messaggi_journal_josh(g):
        if g == 9:
            return _martedi_josh(fatto("ep1_d9_risposta_josh"))
        if g == 19 and fatto("ep1_d13_biglietto_segreto"):
            return []
        if g == 37 and not fatto("ep3_d37_darius_viene"):
            return []
        orario, righe = JOSH_JOURNAL[g]
        messaggi = []
        for i, r in enumerate(righe):
            minuto = orario[i] if isinstance(orario, tuple) else orario + i
            messaggi.append((r[0], r[1], r[2] if len(r) > 2 else None, minuto, g))
        if g == 12:
            return _d12_articolo("josh") + messaggi
        if g == 11 and fatto("ep1_d11_visita"):
            ## Conta quello che è successo giovedì, anche se il Complesso cambia.
            testo = D11_CAFFE_HOWARD if fatto("ep1_d11_pantofole") else D11_CAFFE_SARA
            messaggi.append(("sara", testo, None, 1130, 11))
            if fatto("ep1_d11_uscita_anticipata"):
                messaggi.append(("sara", D11_RIENTRO_SARA, None, 1131, 11))
        return messaggi

    def _aggiorna_storico_josh():
        """Corregge solo gli scambi riconosciuti delle versioni precedenti del journal."""
        log = store.chat_log.get("josh", [])
        risposte = {
            (2, "josh", "We don't have plants."): 1,
            (2, "sara", "Then she gets nothing."): 2,
            (3, "sara", "We've got blinds."): 2,
        }
        sabato = _messaggi_journal_josh(6)
        for i, m in enumerate(log):
            if len(m) > 4:
                if m[4] == 17 and m[0] in ("sara", "josh"):
                    foto_d17 = _messaggi_journal_josh(17)
                    for j, r in enumerate(foto_d17):
                        if m[:3] == r[:3] and m[3] == 785 + j:
                            log[i] = r
                            break
                if m[4] == 6:
                    if m == sabato[0][:3] + (630, 6):
                        log[i] = sabato[0]
                    elif m == ("sara", "There will be.", None, 632, 6):
                        log[i] = sabato[2]
                    continue
                indice = risposte.get((m[4], m[0], m[1]))
                if indice is not None:
                    _, righe = JOSH_JOURNAL[m[4]]
                    testo = righe[indice][1]
                    log[i] = (m[0], testo) + tuple(m[2:])

        ## Il vecchio venerdì conteneva tre messaggi consecutivi, uno al minuto.
        venerdi = [i for i, m in enumerate(log) if _giorno_messaggio_josh(m) == 5]
        if len(venerdi) == 3:
            inizio = venerdi[0]
            nuovi = _messaggi_journal_josh(5)
            vecchi = [m[:3] + (505 + i, 5) for i, m in enumerate(nuovi[:3])]
            if log[inizio:inizio + 3] == vecchi:
                log[inizio:inizio + 3] = nuovi

        ## T-045: riconosciamo il vecchio scambio dalle righe effettivamente salvate.
        ## Senza la risposta del giocatore non ricostruiamo una scelta arbitraria.
        martedi = [i for i, m in enumerate(log) if _giorno_messaggio_josh(m) == 9]
        if len(martedi) in (1, 3):
            inizio = martedi[0]
            fine = martedi[-1] + 1
            for scelta in (None, "dolce", "irritata"):
                nuovi = _martedi_josh(scelta)
                vecchi = [m[:2] + (None, 920 + i, 9) for i, m in enumerate(nuovi[:-1])]
                if log[inizio:fine] == vecchi:
                    log[inizio:fine] = nuovi
                    break

        ## Il vecchio giovedì conteneva solo il ritardo delle 18:15.
        giovedi = [i for i, m in enumerate(log) if _giorno_messaggio_josh(m) == 11]
        if len(giovedi) == 1:
            i = giovedi[0]
            if log[i] == ("josh", D11_RITARDO_JOSH, None, 1095, 11):
                log[i:i + 1] = _messaggi_journal_josh(11)

        articolo = [i for i, m in enumerate(log) if _giorno_messaggio_josh(m) == 12]
        if len(articolo) == 1:
            i = articolo[0]
            if log[i] == ("josh", D12_RITARDO_JOSH, None, 1105, 12):
                log[i:i + 1] = _messaggi_journal_josh(12)

        shopping = [i for i, m in enumerate(log) if _giorno_messaggio_josh(m) == 13]
        if len(shopping) == 3:
            i = shopping[0]
            nuovi = _messaggi_journal_josh(13)
            if log[i:i + 3] == [m[:3] + (900 + j, 13) for j, m in enumerate(nuovi)]:
                log[i:i + 3] = nuovi

        if fatto("ep1_d13_biglietto_segreto"):
            log[:] = [m for m in log if not (len(m) >= 5 and m[4] == 19 and m[1] in
                      ("I've read Magnus's email four times. It still says ten o'clock.", "Try a fifth. It might say eleven."))]

    config.after_load_callbacks.append(_aggiorna_storico_josh)

    def aggiorna_josh(fino):
        """Aggiunge al journal i giorni mancanti, in ordine con i messaggi di trama già scambiati."""
        if not store.telefono_libero:
            return
        if fino >= 13 and 13 not in store.josh_journal_giorni:
            ## Copre anche i vecchi salvataggi caricati durante il finale del 13.
            _aggiorna_storico_festa_d13()
        nuovi = []
        for g in sorted(JOSH_JOURNAL):
            if g > fino or g in store.josh_journal_giorni:
                continue
            nuovi.extend(_messaggi_journal_josh(g))
            store.josh_journal_giorni.append(g)
        if nuovi:
            store.chat_log["josh"] = sorted(nuovi + list(store.chat_log.get("josh", [])), key=_giorno_messaggio_josh)

    CASA_GENERICI = {
        "mum": [
            [("sara", "Hi Mum. How are you?"), ("mum", "Very well, thank you. Are you eating properly?"), ("sara", "Yes, Mum.")],
            [("sara", "What are you up to?"), ("mum", "Ironing. One of us has to.")],
            [("sara", "How do you get the potatoes so crisp?"), ("mum", "You watch them, Sara. That's all anything is.")],
            [("sara", "Sorry I haven't called."), ("mum", "I had noticed."), ("sara", "I'm calling now."), ("mum", "You're typing.")],
            [("sara", "Miss you, Mum."), ("mum", "Stand up straight, darling.")],
        ],
        "dad": [
            [("sara", "Hi Dad. All good?"), ("dad", "Yes. Sorry. Yes. You?"), ("sara", "All good."), ("dad", "Good. Good.")],
            [("sara", "What are you reading?"), ("dad", "The instructions for this phone. I'm on page nine.")],
            [("sara", "Is the dining room clock still fast?"), ("dad", "Four minutes. I've got used to being early.")],
            [("sara", "Did you win the argument with Mum?"), ("dad", "Which one? No.")],
            [("sara", "Love you, Dad."), ("dad", "I'm trying to send you the heart. I keep getting a lobster.")],
        ],
    }

    ## (id, dal giorno, scambio), in ordine di racconto.
    CASA_RACCONTI = {
        "mum": [
            ("mum_articolo", 14, [("sara", "Did you see my article?"), ("mum", "I did. They spelt your name correctly."),
                                  ("sara", "And the article?"), ("mum", "I read it twice.")]),
            ("mum_piano", 15, [("sara", "I've been thinking about what you said. A plan of my own."),
                               ("mum", "Thinking isn't a plan, Sara.")]),
            ("mum_foto", 18, [("sara", "They took my photo for the paper's website."), ("mum", "Were your shoulders back?"),
                              ("sara", "Mostly."), ("mum", "Mostly.")]),
            ("mum_dadi", 25, [("sara", "[nome_compagno] plays Dungeons and Dragons on Wednesdays now."), ("mum", "At his age."),
                              ("sara", "There are dice."), ("mum", "There usually are.")]),
            ("mum_pranzo", 29, [("sara", "Thank you for lunch."),
                                ("mum", "You're welcome. You left your tea towel on the wrong hook.")]),
        ],
        "dad": [
            ("dad_articolo", 14, [("sara", "Did you see my article?"),
                                  ("dad", "I bought four copies. The man asked if I was in it."),
                                  ("sara", "What did you say?"), ("dad", "I said nearly.")]),
            ("dad_foto", 18, [("sara", "My photo's going on the paper's website."), ("dad", "I'll put a tie on before I look.")]),
            ("dad_magnus", 21, [("sara", "A publisher's read my first fifty pages. Don't tell Mum yet."), ("dad", "The real kind?"),
                                ("sara", "With a brass plate."),
                                ("dad", "Oh, well. A brass plate. I'm very good at not telling your mother things.")]),
            ("dad_dadi", 25, [("sara", "[nome_compagno] plays Dungeons and Dragons on Wednesdays now."),
                              ("dad", "Can anybody be a wizard?"), ("sara", "Anybody."), ("dad", "Hm.")]),
            ("dad_pranzo", 29, [("sara", "I can't believe you told him about Penelope Quill."),
                                ("dad", "Sorry. I was proud. It came out as the spaniel.")]),
        ],
    }

    def contatti_casa():
        return ["josh", "mum", "dad"] if store.telefono_libero else []

    def casa_scambio(k):
        """Il prossimo scambio con Mum o Dad, segnato come usato."""
        for id, dal, righe in CASA_RACCONTI[k]:
            if store.giorno >= dal and id not in store.casa_racconti:
                store.casa_racconti.append(id)
                return righe
        n = store.casa_generici.get(k, 0)
        store.casa_generici[k] = n + 1
        return CASA_GENERICI[k][n % len(CASA_GENERICI[k])]


## Una chat di casa dalla rubrica. Scrivere costa un minuto in tutto; leggere, niente.
label telefono_casa(k):
    $ chat_aperta = k
    show screen telefono_chat(k)
    $ _nome_casa = nome_mittente(k)
    menu (screen="scelta_telefono"):
        "Write to [_nome_casa]." if k != "josh" and k not in casa_scritti and telefono_minuti_rimasti() > 0:
            $ casa_scritti.append(k)
            $ _righe_casa = list(casa_scambio(k))
            while _righe_casa:
                $ _chi_casa, _testo_casa = _righe_casa.pop(0)
                $ msg(_chi_casa, _testo_casa, premia_avvio=False)
            $ telefono_minuti_ora += 1
            $ _telefono_notifica_minuti()
            menu (screen="scelta_telefono"):
                "Back to messages.":
                    pass
        "Back to messages.":
            pass
    hide screen telefono_chat
    $ chat_aperta = None
    return


## La riga in rubrica: sempre leggibile.
screen tel_riga_casa(k):
    $ ultimo = tel_ultimo(k)
    button:
        xfill True
        ysize 104
        padding (18, 10)
        background None
        hover_background Solid("#ecd5d3")
        action Return(("casa", k))
        hbox:
            spacing 16
            yalign 0.5
            add tel_foto(k, 76) yalign 0.5
            vbox:
                xsize 330
                yalign 0.5
                spacing 2
                text nome_mittente(k) style "tel_testo" size 26
                if ultimo:
                    text ultimo style "tel_piccolo" size 18
            text "›" style "tel_testo" size 30 color "#a08a93" yalign 0.5
    add Solid("#e2cfc8") xysize (410, 1) xpos 110
