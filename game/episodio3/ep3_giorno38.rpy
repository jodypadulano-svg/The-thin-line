## Mercoledì 38 · «Somewhere Else Tonight». Schede: docs/narrative/giorno38-scheda-2026-12-15.md e
## giorno38-parti-comuni-2026-12-16.md (approvate da Jody il 16/12), più una scheda per ogni serata.
## Colazione, inviti (nessun punto), inchiesta o profilo con Barbara, terrazzino senza nuovo step del fumo, Jessica,
## il libro di Magnus, palestra facoltativa, Howard sul pianerottolo (chiede per ultimo), Josh al D&D.
## Sera: l'appuntamento che manca (percorsi/terzi_appuntamenti.rpy, howard_prima_notte.rpy, jacob_incontri.rpy)
## oppure il romanzo. Chi dorme da Howard o da Joanie salta rientro e telefono; il 39 apre col risveglio.
## Le CG nuove usano i segnaposto finché mancano; i video mancanti si saltano.

default ep2_d38_appuntamento = None
default ep3_d38_coperta = False

init python:
    D38_SECONDO = {"daniel": "daniel_appuntamento_2", "simon": "simon_appuntamento_2", "howard": "howard_appuntamento_2",
                   "amica": "joanie_appuntamento_2", "amico": "darius_appuntamento_2"}

    def prossimo_appuntamento(k):
        """Il prossimo appuntamento che manca con k: 1, 2 o 3 (Jacob fino al quarto incontro)."""
        if k == "ex":
            return store.jacob_incontri + 1
        if fatto(D38_SECONDO[k]):
            return 3
        if store.ep2_d24_appuntamento == k or fatto("ep3_d31_primo") == k:
            return 2
        return 1

    def ep3_d38_scrivono():
        """Chi scrive la mattina: chi ha già vissuto il secondo appuntamento (Jacob il terzo incontro),
        col percorso aperto. Howard e Magnus mai. Nessuno se la sera è già presa (Darius, 37)."""
        if store.ep2_d38_appuntamento is not None:
            return []
        chi = [k for k in ("daniel", "amico", "amica", "simon") if fatto(D38_SECONDO[k])]
        if fatto("jacob_incontro_3"):
            chi.append("ex")
        return [k for k in chi if k in contatti() and not percorso(k).chiuso]

    def ep3_d38_invitabili(scritto=()):
        """Chi può invitare Sara: le soglie del 30, escluso chi le ha già scritto stamattina."""
        if store.ep2_d38_appuntamento is not None:
            return []
        soglie = (("amica", 12), ("amico", 12), ("daniel", 24), ("howard", 14), ("simon", 16))
        chi = [k for k, v in soglie
               if k in contatti() and valore_interest(k) >= v and not percorso(k).chiuso and k not in scritto]
        ## Jacob: anche dopo uno o due incontri, per recuperare quello che manca (Jody, 16/12). Dal terzo scrive lui.
        if "ex" in contatti() and store.jacob_incontri < 3 and not percorso("ex").chiuso and "ex" not in scritto:
            chi.append("ex")
        return chi

    D38_INVITI = {
        "daniel": "Dinner tonight. Friends of mine. They don't know anyone you know. You'll like that. DR",
        "amico": "Still on. Back room of the bookshop, half past seven. Bring nothing, I mean it.",
        "amica": "TONIGHT. Take-away. Nail varnish. A film neither of us will watch. Bring your toothbrush. Or don't, I have yours.",
        "simon": "Tonight? I'll cook. You'll hold the spoon.",
        "ex": "I'm shutting early. There's something upstairs I want you to see.",
    }
    D38_SI = {
        "daniel": "Eight. Wear something you can laugh in. DR",
        "amico": "Good. Bring nothing. I'll know.",
        "amica": "YES. I've got two films and no intention of watching either",
        "simon": "Half seven for eight. Come hungry.",
        "ex": "good. mind the third step",
    }
    D38_NO = {
        "daniel": "Then they'll have to make do with me. Poor things. DR",
        "amico": "Fair. I'll save you a chair and put my coat on it. People will think it's dead.",
        "amica": "Rude. I'm painting my own toes then. Badly. You'll be sorry",
        "simon": "No worries. It freezes. Rest day's a training day too.",
        "ex": "ok. it's waited four years. it can do a thursday",
    }
    ## Quando è Sara a invitare: le battute del 30, riportate a stasera. Nessun punto (Jody, 16/12).
    D38_INVITA = {
        "amica": ("Are you free this evening?", "For you? Always. Come round."),
        "amico": ("Coffee this evening?", "Yes. I'll find somewhere with decent biscuits."),
        "daniel": ("Are you free this evening?", "For you, yes. I'll send a car to your corner at eight."),
        "howard": ("Would it be all right if I came round this evening?", "Of course. Come to mine."),
        "simon": ("Do you do anything on Wednesday evenings?", "I do now. Tonight?"),
        "ex": ("You said one drink. Is this evening any good?", "This evening is perfect. I'll be the one by the jukebox."),
    }

    def d38_invita_testo(k):
        """Domanda di Sara e risposta. Jacob già incontrato: niente «one drink»; per il terzo incontro, la riga del 33."""
        if k == "ex" and store.jacob_incontri:
            return (D38_INVITA["amica"][0], D38_INVITA["ex"][1] if store.jacob_incontri == 1
                    else "Bring a coat. I want to show you something, and it isn't here.")
        return D38_INVITA[k]

    def d38_invito_testo(k):
        ## Darius senza l'invito a voce del 37 (Interest basso): lo stesso messaggio senza «Still on».
        if k == "amico" and not fatto("ep3_d37_darius_invito"):
            return "There's a thing tonight. Back room of a bookshop, half past seven. Bring nothing, I mean it."
        return D38_INVITI[k]

    def d38_nota():
        """Josh sa dov'è Sara: da Joanie, da Howard, e con Darius al terzo appuntamento. Niente Corruption né segreto."""
        k = store.ep2_d38_appuntamento
        return k in ("amica", "howard") or (k == "amico" and fatto("ep3_d38_numero") == 3)

    def d38_segreta():
        return store.ep2_d38_appuntamento is not None and not d38_nota()

    def d38_fuori_casa():
        return bool(fatto("ep3_d38_notte_howard") or fatto("ep3_d38_notte_joanie"))

    def d38_ispirazione():
        """La persona con l'Interest più alto, Josh e Barbara esclusi; a parità l'ordine della rubrica, altrimenti Magnus."""
        chi = [k for k in contatti() if k in ("daniel", "simon", "ex", "amica", "amico", "howard", "editore")]
        chi = [k for k in chi if valore_interest(k) > 0 and not percorso(k).chiuso]
        return max(chi, key=valore_interest) if chi else "editore"

    def d38_riga_notte(k, quale):
        """Il messaggio della persona dell'appuntamento. Primo e secondo: le righe del 31."""
        if k == "daniel":
            return {1: "Slowly. As promised. Goodnight, Sara.", 2: "Get the heel fixed. I'd like to see that pair again.",
                    3: "Eleanor wants your number. I said she'd have to ask you. DR"}[quale]
        if k == "simon":
            if quale == 3:
                return ("Left arm's going to hurt tomorrow. Worth it?" if fatto("ep3_d38_simon_esito") == "bacio"
                        else "Left arm's going to hurt tomorrow. You still cheated.")
            return "Burgers were the right call. Night." if quale == 1 else "Paprika goes in at the start, not the end. Night."
        if k == "amico" and quale < 3:
            if quale == 1:
                return "Biscuits: success. Corner: respected. Night."
            return ("The woman with the vacuum cleaner is still planning her Thursday escape. Night." if fatto("darius_2_gioca")
                    else "The man in the hat is still waiting for that bus. Night.")
        if k == "amica" and quale < 3:
            return "Home? Love you. Tell me more next week x" if quale == 1 else "Maud says you have a kind face. I said I know. Night x"
        if k == "ex" and quale == 1:
            return "Same time next week. I'm counting."
        return None


label ep3_d38:
    $ episodio = 3
    call nuovo_giorno(38, "Somewhere Else Tonight")
    $ fascia_corrente = FASCE.index("mattina")
    $ ep2_d38_appuntamento = "amico" if fatto("ep3_d37_darius_invito") == "accettato" else None
    if ep2_d38_appuntamento == "amico":
        $ segna("ep3_d38_numero", 3)
    $ ep3_d38_coperta = False
    call ep3_d38_colazione
    call ep3_d38_inviti
    if inchiesta_attiva():
        call inchiesta_sessione from ep3_d38_dopo_inchiesta
    else:
        call ep3_d38_articolo

    $ fascia_corrente = FASCE.index("lavoro")
    call ep3_d38_terrazzino
    if sara_stagista:
        $ vai("redazione", "The newsroom — Before lunch")
        $ ambiente("redazione")
        call barbara_convocazione from ep3_d38_dopo_convocazione
        call barbara_gattina from ep3_d38_dopo_gattina
    $ fascia_corrente = FASCE.index("pranzo")
    call ep3_d38_jessica
    $ fascia_corrente = FASCE.index("lavoro")
    call barbara_fine_turno from ep3_d38_dopo_fine_turno_barbara
    call ep3_d38_cinque
    call ep3_d38_magnus

    $ fascia_corrente = FASCE.index("sera")
    menu:
        sp "Gym bag under the desk. Dice night at home."
        "Go to the gym.":
            call ep3_d38_palestra
        "Go home.":
            pass
    call ep3_d38_pianerottolo
    call ep3_d38_josh_esce
    if ep2_d38_appuntamento is None:
        call ep3_d38_romanzo
    else:
        call ep3_d38_uscita

    $ fascia_corrente = FASCE.index("notte")
    if not d38_fuori_casa():
        call ep3_d38_notte
        call ep3_d38_telefono
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Una breve conversazione scritta: righe = ((chi, testo), …), un minuto l'una ---------------------------------

## righe = ((chi, testo[, immagine]), ...): ogni messaggio un minuto dopo l'altro, a partire da «ora».
label ep3_d38_chat(k, righe, ora):
    $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + ora, _riga_chat=0)
    $ chat_aperta = k
    show screen telefono_chat(k)
    while _riga_chat < len(righe):
        $ telefono_minuti_ora = giorno * 1440 + ora + _riga_chat
        $ msg(righe[_riga_chat][0], righe[_riga_chat][1], righe[_riga_chat][2] if len(righe[_riga_chat]) > 2 else None, premia_avvio=False)
        $ _riga_chat += 1
    hide screen telefono_chat
    $ chat_aperta = None
    return


## --- Colazione -----------------------------------------------------------------------------------------------------

label ep3_d38_colazione:
    $ vai("casa", "Home — Wednesday, 7:30 a.m.")
    $ musica("casa")
    $ cg("The kitchen in the morning: Josh in a shirt pouring coffee, a bulging dice bag on the floor by the front door with a bag of crisps balanced on top of it; Sara at the table in her dressing gown looking at the crisps", "images/cg/ep3/d38_a1_colazione.webp")
    n "Wednesday. The dice bag is already by the front door, with a bag of crisps balanced on top like a flag."
    c "Mark says tonight the elves finally reach the mountain."
    s "Is that good?"
    c "For the elves, no. For me, yes."
    if fatto("ep3_d37_darius_invito") == "accettato":
        c "Say hi to Darius. Don't let him make you read out loud."
        n "He says it like a joke. [nome_compagno] has no idea how well he has aimed."
    else:
        c "You'll be writing?"
        s "I'll be writing."
    if fatto("ep3_d37_darius_cena") == "darius":
        sp "He didn't say a word about the pans last night. He folded the tea towel, though, very small."
    $ via_cg()
    return


## --- Gli inviti: arrivano insieme, un solo sì, nessun punto ------------------------------------------------------------

label ep3_d38_inviti:
    $ _d38_scrivono = ep3_d38_scrivono()
    $ _d38_in_sospeso = list(_d38_scrivono)
    if ep2_d38_appuntamento is not None:
        return
    if not _d38_scrivono and not ep3_d38_invitabili():
        return
    $ vai("redazione", "The newspaper lift — Wednesday, 8:50 a.m.")
    $ ambiente("redazione")
    $ musica(None)
    $ cg("Sara in a pale blouse alone in the old metal lift of the newspaper building, looking down at the phone lighting up in her hand, the floor numbers glowing above the door", "images/cg/ep3/d38_a2_ascensore.webp")
    if _d38_scrivono:
        $ suono("telefono_vibra")
        if len(_d38_scrivono) > 1:
            n "Her phone goes in the lift. Then it goes again. By the third floor it's stopped being a coincidence."
            sp "It's Wednesday. They've all worked out that it's Wednesday."
        else:
            n "Her phone goes in the lift. She knows who it is before she looks. It's Wednesday."
        $ _d38_i = 0
        while _d38_i < len(_d38_scrivono):
            $ _d38_k = _d38_scrivono[_d38_i]
            call ep3_d38_chat(_d38_k, ((_d38_k, d38_invito_testo(_d38_k)),), D38_ORA_MATTINA + _d38_i)
            $ _d38_i += 1
        call ep3_d38_risponde(D38_ORA_INVITO)
    $ _d38_invitabili = ep3_d38_invitabili(_d38_scrivono)
    if _d38_invitabili:
        menu:
            sp "[nome_compagno]'s out tonight. If I want to ask someone, it's now."
            "Text Joanie." if "amica" in _d38_invitabili:
                call ep3_d38_invita("amica")
            "Text Darius." if "amico" in _d38_invitabili:
                call ep3_d38_invita("amico")
            "Text Daniel." if "daniel" in _d38_invitabili:
                call ep3_d38_invita("daniel")
            "Text Howard." if "howard" in _d38_invitabili:
                call ep3_d38_invita("howard")
            "Text Simon." if "simon" in _d38_invitabili:
                call ep3_d38_invita("simon")
            "Text Jacob." if "ex" in _d38_invitabili:
                call ep3_d38_invita("ex")
            "Put the phone away.":
                pass
    $ via_cg()
    return

label ep3_d38_invita(contatto):
    call ep3_d38_chat(contatto, (("sara", d38_invita_testo(contatto)[0]), (contatto, d38_invita_testo(contatto)[1])), D38_ORA_INVITO + 10)
    $ ep2_d38_appuntamento = contatto
    $ segna("ep3_d38_numero", prossimo_appuntamento(contatto))
    $ segna("ep3_d38_invita_sara", contatto)
    call ep3_d38_declina(D38_ORA_INVITO + 12)
    return

## Le risposte di Sara. Il primo sì fissa la sera e gli altri ricevono un no.
label ep3_d38_risponde(ora):
    $ renpy.dynamic(_d38_rimandati=[], _d38_minuto=ora)
    while ep2_d38_appuntamento is None and len(_d38_rimandati) < len(_d38_in_sospeso):
        $ _d38_aperti = [k for k in _d38_in_sospeso if k not in _d38_rimandati]
        if len(_d38_aperti) == 1:
            $ _d38_k = _d38_aperti[0]
        else:
            menu:
                "Answer Daniel." if "daniel" in _d38_aperti:
                    $ _d38_k = "daniel"
                "Answer Darius." if "amico" in _d38_aperti:
                    $ _d38_k = "amico"
                "Answer Joanie." if "amica" in _d38_aperti:
                    $ _d38_k = "amica"
                "Answer Simon." if "simon" in _d38_aperti:
                    $ _d38_k = "simon"
                "Answer Jacob." if "ex" in _d38_aperti:
                    $ _d38_k = "ex"
        $ _d38_chi = nome_percorso(percorso(_d38_k))
        menu:
            sp "[_d38_chi]. Tonight."
            "«Yes. Tonight.»":
                $ ep2_d38_appuntamento = _d38_k
                $ segna("ep3_d38_numero", prossimo_appuntamento(_d38_k))
                $ _d38_in_sospeso.remove(_d38_k)
                call ep3_d38_chat(_d38_k, (("sara", "Yes. Tonight."), (_d38_k, D38_SI[_d38_k])), _d38_minuto)
                call ep3_d38_declina(_d38_minuto + 2)
            "«Not tonight.»":
                $ _d38_in_sospeso.remove(_d38_k)
                call ep3_d38_chat(_d38_k, (("sara", "Not tonight."), (_d38_k, D38_NO[_d38_k])), _d38_minuto)
            "«I'll think about it.»":
                $ _d38_rimandati.append(_d38_k)
                if ora < 12 * 60:
                    call ep3_d38_chat(_d38_k, (("sara", "I'll think about it."),), _d38_minuto)
        $ _d38_minuto += 2
    return

label ep3_d38_declina(ora):
    $ renpy.dynamic(_d38_minuto=ora)
    while _d38_in_sospeso:
        $ _d38_k = _d38_in_sospeso.pop(0)
        call ep3_d38_chat(_d38_k, (("sara", "Not tonight."), (_d38_k, D38_NO[_d38_k])), _d38_minuto)
        $ _d38_minuto += 2
    return

## Ore 17: i «ci penso» rimasti, se la sera è ancora libera.
label ep3_d38_cinque:
    if ep2_d38_appuntamento is not None or not _d38_in_sospeso:
        return
    $ vai("redazione", "The newsroom — 5 p.m.")
    $ ambiente("redazione")
    if len(_d38_in_sospeso) > 1:
        n "Five o'clock. The messages are still there, with their small blue dots. They've been very patient."
    else:
        n "Five o'clock. The message is still there, with its small blue dot. It's been very patient."
    call ep3_d38_risponde(D38_ORA_RIPENSA)
    if ep2_d38_appuntamento is None:
        ## Chi è ancora in sospeso riceve il no: nessuno resta senza risposta.
        call ep3_d38_declina(D38_ORA_RIPENSA + 10)
        sp "Nobody, then. An evening with nobody in it. I used to dream about those."
    return


## --- Mattina senza inchiesta · il profilo per Barbara -------------------------------------------------------------------

label ep3_d38_articolo:
    $ vai("redazione", "The newsroom — Wednesday, 9 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    $ barbara_cg_turno("Barbara standing at Sara's newsroom desk in a dark suit, holding a sheet of printed captions with a single bold line drawn through it; Sara in a pale blouse looking up at the page", "images/cg/ep3/d38_b1_profilo.webp")
    n "Barbara has read the captions. She has drawn one line through the whole sheet and written {i}more of this{/i} beside the last caption."
    ba "Thirty lines, and the only one I believe is the one about who he was standing next to. Do that for the profile. Eight hundred words."
    sp "A profile. With my name on it. Eight hundred words, and nobody's pushing."
    if fatto("ep3_d35_brindisi_merito"):
        sp "Daniel would call that a first draft of a better life. I'm still deciding whether I liked hearing it."
    $ segna("ep3_d38_articolo")
    $ via_cg()
    return


## --- Terrazzino · 10:45, senza nuovo step del fumo in faccia ------------------------------------------------------------

label ep3_d38_terrazzino:
    $ vai("redazione", "The newsroom — 10:45 a.m.")
    $ ambiente("redazione")
    $ musica("redazione")
    n "Half the newsroom's already got its coat within reach."
    menu:
        sp "Ten minutes. The page isn't going anywhere."
        "Go out with them.":
            pass
        "Stay at your desk.":
            return
    $ pause_terrazzino += 1
    $ segna("ep3_d38_pausa")
    $ vai("redazione", "The back terrace — 10:45 a.m.")
    $ ambiente(None)
    $ cg("A small back terrace: Jessica and Roberta lean on the railing, smoking; Sara stops in the doorway", "images/cg/ep1/d2_19_terrazzino.webp")
    je "Wednesdays. It's like a fire drill with lipstick."
    ro "I had a Wednesday once. He played the trombone."
    je "And?"
    ro "And he {i}played the trombone{/i}, Jess."
    je "What about you, Sara? What's [nome_compagno] do with his?"
    s "Elves."
    if ep2_d38_appuntamento is not None:
        ro "And what do you do with yours?"
        n "She says it lightly, tapping the ash off. It's only a question. Sara watches the ash all the way down."
        s "I write."
    else:
        ro "God. I'd sell a kidney for a quiet Wednesday."
    if fatto("sara_fuma"):
        n "Jessica tilts the packet. Sara takes one without looking."
    else:
        $ via_cg()
        ## La CG serve alla scelta segreta: l'area invisibile è misurata su questa immagine.
        $ cg("Close-up of Sara in the doorway, Jessica's pink-nailed hand holding out a lit cigarette towards her", "images/cg/ep1/d2_22_sara_rifiuta.webp")
        n "Jessica holds out the packet without even looking. It's a habit now, like holding a door."
        menu:
            sp "She always asks. She never seems to mind the answer."
            "«No, thanks. I don't smoke.»":
                je "One day you'll say that and I won't believe you."
            "«No, thanks… Not today.»":
                je "Not today."
                ro "She said {i}today{/i}, Jess."
                je "I heard her."
            "(secret)" (segreto=(0.0, 0.47, 0.30, 0.53)):
                call ep1_d2_segreto_fumo from ep3_d38_segreto_fumo
    $ via_cg()
    return


## --- Pranzo con Jessica, in redazione, senza punti --------------------------------------------------------------------------

label ep3_d38_jessica:
    $ vai("redazione", "The newsroom kitchen — 1 p.m.")
    $ ambiente("redazione")
    $ barbara_cg_turno("The small newsroom kitchen at lunchtime: Jessica sliding the larger half of a quiche across the table with a fork stuck in it, smiling with her lips pressed together; Sara in a pale blouse opposite her", "images/cg/ep3/d38_c1_quiche.webp")
    n "Jessica has brought half a quiche and two forks, and the look of someone with news she's decided not to tell."
    ## La battuta del «fire drill» l'ha già fatta sul terrazzino.
    if fatto("ep3_d38_pausa"):
        je "Wednesday. The one night of the week this office empties. Plans?"
    else:
        je "Wednesday. The one night of the week this office empties like a fire drill. Plans?"
    if ep2_d38_appuntamento in ("amico", "amica"):
        s "Out for a bit. A friend."
    if ep2_d38_appuntamento not in (None, "amico", "amica"):
        s "Writing. Same as always."
        sp "It's only half a lie. I'll write about it afterwards."
    if ep2_d38_appuntamento is None:
        s "Writing. Mostly."
    je "Mostly is how all the good ones start."
    n "She slides the larger half of the quiche across without asking."
    $ via_cg()
    return


## --- Il libro di Magnus · 17:10, per tutti --------------------------------------------------------------------------------------

label ep3_d38_magnus:
    $ vai("redazione", "The newsroom — 5:10 p.m.")
    $ ambiente("redazione")
    $ musica("magnus")
    $ cg("Close-up of Sara's newsroom desk in the late afternoon: a small parcel wrapped in grey paper, a blob of dark red sealing wax on the fold with a little key pressed into it, her hand stopping just above it", "images/cg/ep3/d38_m1_pacchetto.webp")
    n "The parcel's been on her desk since she got back from the printer. Nobody saw who left it. It's wrapped in grey paper, and there's a blob of dark red wax on the fold, with a little key pressed into it."
    if percorso("editore").tappa >= 3:
        sp "That key. He showed it to me on Sunday, in a leather case. «I only wanted you to know they exist.» Then he put it back in his pocket."
    $ via_cg()
    $ cg("An old leather-bound book the size of a hymnal open in Sara's hands over the grey wrapping paper, its spine worn blank, a faded ribbon near the last pages and a small handwritten card", "images/cg/ep3/d38_m2_libro.webp")
    n "It's an old book, the size of a hymnal. The leather's gone soft at the corners. There's no name on the spine; somebody's thumb has worn it off."
    if fatto("magnus_libro_regalo"):
        sp "«I will have a copy sent to you. Read it slowly. Not on the train.» I thought it was the sort of thing people say."
    n "There's a ribbon in it, a few pages from the end. And on a card, in small, upright handwriting: {i}Tell me what she should have done.{/i}"
    sp "He doesn't want to know if I liked it. He wants me to mark it."
    menu:
        sp "It smells of somebody else's house."
        "Read it tonight." if ep2_d38_appuntamento is None:
            $ segna("ep3_d38_magnus_libro", "stasera")
        "Save it for another day.":
            $ segna("ep3_d38_magnus_libro", "rimandato")
            n "It goes in her bag, next to her keys. It's heavier than it looks."
        "Hide it in the bottom drawer.":
            $ segna("ep3_d38_magnus_libro", "nascosto")
            n "She puts it under the old telephone directories. She couldn't say who she's hiding it from. Nobody on this floor would ask."
            sp "I'd have to explain the card. I'm not sure I could."
    $ via_cg()
    return


## --- Palestra · 17:45, facoltativa ------------------------------------------------------------------------------------------------

label ep3_d38_palestra:
    $ vai("palestra", "The gym — Wednesday, 5:45 p.m.")
    $ ambiente("palestra")
    $ musica("palestra")
    $ segna("ep3_d38_palestra")
    $ palestra_sessione()
    if palestra_progressi_pronti():
        call ep2_d25_progressi
    $ _coppia_attiva = fatto("simon_coppia_fatto") and not percorso("simon").chiuso
    if palestra_coppia_pronta():
        call palestra_invito_coppia
        if _return:
            $ simon_registra_primo_allenamento()
            call ep2_d25_montaggio
        else:
            call palestra_allenamento_generico
    elif _coppia_attiva and simon_allenamento_livello == 0:
        call palestra_lat_machine
    elif _coppia_attiva and simon_allenamento_livello == 1:
        call palestra_goblet_squat
    elif _coppia_attiva and simon_allenamento_livello == 2:
        call palestra_panca
    elif _coppia_attiva and simon_allenamento_livello == 3:
        call palestra_stacco
    elif _coppia_attiva and simon_allenamento_livello == 4:
        call palestra_trazioni
        $ segna("ep3_d38_trazioni")
    else:
        call palestra_allenamento_generico
    if ep2_d38_appuntamento == "simon" and fatto("ep3_d38_numero") == 3:
        si "Tonight. My place. Don't eat."
    $ ambiente(None)
    return


## --- Howard sul pianerottolo · 18:45: chiede per ultimo ---------------------------------------------------------------------------
## Sera presa: solo una battuta. Sera libera: la lasagna; col Complesso non si può rifiutare. Nessun punto.

label ep3_d38_pianerottolo:
    if not percorso("howard").incontrato or percorso("howard").chiuso:
        return
    if fatto("ep3_d37_rifiuta_howard") and ep2_d38_appuntamento != "howard":
        return
    $ vai("pianerottolo", "The landing — Wednesday, 6:45 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard at his half-open door on the landing in his cardigan, wearing a single padded oven glove; Sara in front of her own door searching her bag for the keys, turning towards him", "images/cg/ep3/d38_h1_guanto.webp")
    if ep2_d38_appuntamento is not None and ep2_d38_appuntamento != "howard":
        n "Howard's door is open by about the width of a face. The whole landing smells of something that's been in the oven for hours."
        ho "Sara. You're in a hurry."
        s "A bit. Is everything all right?"
        ho "Oh, yes. No, I was only checking that the landing was still there."
        n "He's wearing an oven glove. He puts that hand behind his back."
        if complesso_crocerossina:
            sp "He's cooked. He's cooked for two, and he isn't going to say so. I could have borne it better if he'd said so."
        else:
            s "Goodnight, Howard."
        ho "Have a lovely evening. Mind the step. There isn't one. I just like saying it."
    elif ep2_d38_appuntamento == "howard":
        n "Howard's door opens while she's still looking for her keys. He's wearing an oven glove. Just the one."
        ho "I've made far too much of my mother's dish. It's only twenty steps."
        s "Which dish?"
        ho "The lasagna. Four hours. It serves six, and I've counted, and I'm not six."
        ho "Come as you are. It's only me."
    else:
        n "Howard's door opens while she's still looking for her keys. He's wearing an oven glove. Just the one."
        ho "I've made far too much of my mother's dish. It's only twenty steps."
        s "Which dish?"
        ho "The lasagna. Four hours. It serves six, and I've counted, and I'm not six."
        if complesso_crocerossina:
            sp "I was going to write tonight. I had the sentence and everything."
        menu:
            sp "Four hours. He's been cooking since lunch."
            "«I'll get changed and come over.»":
                $ ep2_d38_appuntamento = "howard"
                $ segna("ep3_d38_numero", prossimo_appuntamento("howard"))
                ## La cena prende il posto della lettura: il libro di Magnus resta in borsa.
                if fatto("ep3_d38_magnus_libro") == "stasera":
                    $ segna("ep3_d38_magnus_libro", "rimandato")
                ho "Come as you are. It's only me."
            "«Not tonight, Howard.»" (rifiuto_howard=True):
                $ segna("ep3_d38_rifiuta_howard")
                ho "No. No, of course. I'll freeze it. It freezes."
    $ via_cg()
    return


## --- Josh esce · 19:00 -------------------------------------------------------------------------------------------------------------------

label ep3_d38_josh_esce:
    $ vai("pianerottolo", "Home — Wednesday, 7 p.m.")
    $ musica("casa")
    $ cg("Josh at the open wooden front door on the landing, backpack of dice over one shoulder and two packets of biscuits under his arm; Sara leaning on the door frame", "images/cg/ep2/d24_e1_josh_esce.webp")
    $ suono("dadi")
    c "Dice. Sheet. Crisps."
    s "Not biscuits?"
    c "It's a mountain. You need salt."
    if ep2_d38_appuntamento == "howard":
        c "You writing?"
        s "Howard's made his mother's lasagna. For six."
        c "Poor old boy. Go on, go and be five people."
        n "He kisses her on the forehead and takes his elves down the stairs."
        sp "He didn't even ask what time I'd be back. Why would he? It's Howard."
    else:
        if ep2_d38_appuntamento == "amico" and d38_nota():
            ## Se il 37 Sara non ha detto sì davanti a lui, Josh lo viene a sapere adesso.
            if fatto("ep3_d37_darius_invito") != "accettato":
                s "Change of plan. Darius has a thing at a bookshop. I said yes."
            c "Text me if he does a voice. I want to know {i}which{/i} voice."
        if ep2_d38_appuntamento == "amica":
            c "Say hi to Jo. If she gives you a fringe, ring me, and I'll come and get you."
        if not d38_nota():
            c "Write something good. Kill somebody."
        if d38_segreta():
            s "I'll see who turns up."
            n "He laughs, and kisses her, and goes. She listens to his feet all the way down. He jumps the last two stairs. He always jumps the last two."
            sp "That was a good line. I didn't even have to think about it. That's new."
    $ via_cg()
    if ep2_d38_appuntamento is None:
        $ cg("Sara alone in the hallway with the front door just closed, the flat quiet behind her", "images/cg/ep2/d24_e2_sola.webp")
        n "The door clicks. Third Wednesday. The flat breathes out."
        $ via_cg()
    return


## --- Sera · il romanzo ----------------------------------------------------------------------------------------------------------------------

label ep3_d38_romanzo:
    $ _d38_musa = d38_ispirazione()
    $ segna("ep3_d38_romanzo_dettaglio", _d38_musa)
    $ vai("casa", "Home — Wednesday evening")
    $ musica("notte")
    $ cg("Sara at the kitchen table in the lamplight with the laptop open and a pencil behind her ear, a printed page covered in her own crossings-out beside her", "images/cg/ep3/d31_f1_romanzo.webp")
    $ confidence(1, "Sara spent Wednesday night writing.")
    n "The flat's so quiet that she can hear the fridge thinking. She opens the file, and for once the woman behind the door gets on with it. Somebody comes into the room with her."
    if _d38_musa == "daniel":
        n "He doesn't interrupt her. He puts his glass down and waits for the end of her sentence, as if he'd paid for it."
    if _d38_musa == "simon":
        n "He stands just close enough. His hands are open. He isn't going to help. He wants her to know that he's there."
    if _d38_musa == "ex":
        n "He takes up most of the doorway. He doesn't ask if he can come in. He asks if she's still cross."
    if _d38_musa == "amica":
        n "She's eaten something off the other woman's plate before she's even sat down. It's the nicest thing anyone's done all day."
    if _d38_musa == "amico":
        n "He's got a pencil behind his ear. He reads what she's written, and he says nothing, and he underlines the one word she was going to cut."
    if _d38_musa == "howard":
        n "He's counted the steps between their doors. He tells her the number as if it were a present."
    if _d38_musa == "editore":
        n "He rests one finger on the paper and leaves it there, until she's the one who picks it up."
    n "It's good. It's the best page she's written in weeks. She scrolls up to read it again from the top."
    if _d38_musa == "amica":
        n "She's given her a name. She hasn't made one up. She's typed the real one, eleven times, without noticing."
    else:
        n "She's given him a name. She hasn't made one up. She's typed the real one, eleven times, without noticing."
    menu:
        sp "Eleven times. My fingers knew before I did."
        "Leave it.":
            $ segna("ep3_d38_romanzo", "tenuto")
            n "She saves it. She doesn't change a letter. It's only a file. It's only on her computer."
        "Change the name.":
            $ segna("ep3_d38_romanzo", "cambiato")
            if _d38_musa == "amica":
                n "Find. Replace. It takes a second. The new woman's called Thea. She does everything exactly the same, and Sara doesn't believe a word of it."
            else:
                n "Find. Replace. It takes a second. The new man's called Thomas. He does everything exactly the same, and she doesn't believe a word of it."
        "Delete the page.":
            $ segna("ep3_d38_romanzo", "cancellato")
            n "It's gone before she can get fond of it. The cursor blinks at the top of a white screen, like somebody clearing their throat."
            sp "It doesn't matter. I know it by heart."
    $ via_cg()
    if fatto("ep3_d38_magnus_libro") == "stasera":
        $ segna("ep3_d38_magnus_libro", "letto")
        $ cg("Sara curled up on the sofa under the lamp late in the evening, an antique leather-bound book open on her knees, its ribbon hanging down, a pencil held over a small card", "images/cg/ep3/d38_m3_lettura.webp")
        n "It isn't long. A woman stands on a station platform with a ticket in her glove. There's a husband at home who's never been unkind. There's a man on the train who hasn't promised anything."
        n "The ribbon's at the page where the whistle goes. She puts the ticket back in her glove, and goes home, and makes the supper. Everybody's very pleased with her. There are nine more pages, and nothing happens in any of them."
        sp "{i}Tell me what she should have done.{/i}"
        n "Sara takes a pencil. She sits with it over the card for a long time."
        sp "She should have got on. No. She should have stayed, and {i}said{/i} something."
        sp "She should have told somebody she'd bought a ticket."
        n "She writes that down. She looks at it, and turns the card over, so that it isn't looking at her."
        $ via_cg()
    return

label ep3_d38_romanzo_josh:
    $ vai("casa", "Home — Wednesday, 11:35 p.m.")
    $ musica("notte")
    $ cg("Josh coming in quietly with the empty backpack, Sara still on the sofa with the laptop, both smiling", "images/cg/ep2/d24_h1_josh_torna.webp")
    c "We got to the mountain. It was the wrong mountain."
    s "Oh, no."
    c "It was {i}brilliant{/i}. Did you write?"
    if fatto("ep3_d38_romanzo") == "cancellato":
        s "I wrote a page, and I took it out again."
        c "Was it any good?"
        s "Yes."
        n "He thinks about that. Then he puts the kettle on, which is what he does with things he doesn't understand."
    if fatto("ep3_d38_romanzo") != "cancellato":
        c "Can I read it? I'm asking, this time. I'm asking really well."
        menu:
            sp "He's standing there with crisps on his jumper. He's asking really well."
            "«Go on, then.»":
                if fatto("ep3_d38_romanzo") == "cambiato":
                    n "He reads it standing up, with his coat on. His lips move."
                    if _d38_musa == "amica":
                        c "I like this Thea. She's a bit much. But I get it."
                    else:
                        c "I like this Thomas. He's a bit much. But I get it."
                    s "What do you get?"
                    if _d38_musa == "amica":
                        c "Why she'd want to be in a room with her."
                    else:
                        c "Why she'd want to be in a room with him."
                    sp "He's never once been stupid. I forget that. It's easier when I forget it."
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa in ("daniel", "simon", "ex"):
                    n "He reads it standing up, with his coat on. His lips move. Then they stop."
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa == "daniel":
                    c "You've called him Daniel."
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa == "simon":
                    c "You've called him Simon."
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa == "ex":
                    c "You've called him Jacob."
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa in ("daniel", "simon", "ex"):
                    s "It's only so that I can see him. I'll change it."
                    c "Right. No, that makes sense."
                    n "He gives it back. He's holding it by the corner."
                    $ suspicion(2, "[nome_compagno] read a real name in her novel.")
                if fatto("ep3_d38_romanzo") == "tenuto" and _d38_musa not in ("daniel", "simon", "ex"):
                    c "Ha! That's {i}exactly{/i} what they're like. Do they know they're in it?"
                    s "Not yet. Don't tell."
                $ segna("ep3_d38_josh_legge")
            "«When it's finished.»":
                c "Okay. When it's finished."
                n "He means it. He really won't look. He walks round the desk the long way, to prove it."
    $ via_cg()
    return


## --- Sera · l'appuntamento --------------------------------------------------------------------------------------------------------------------
## Routine del 24 e del 31 solo quando Josh non sa: specchio, copertura di Joanie, Corruption +1 e segreto,
## Howard vede (50%), Mark (25%, senza copertura). Poi l'appuntamento che manca.

label ep3_d38_uscita:
    $ _contatto = ep2_d38_appuntamento
    $ _quale = fatto("ep3_d38_numero")
    if d38_nota():
        $ ep3_d38_coperta = True
    else:
        call ep3_d38_specchio
    if _contatto == "howard":
        call howard_serata
    elif _contatto == "ex":
        call ep3_d38_jacob
    elif _quale == 1:
        call expression ("ep2_d24_uscita_" + _contatto)
    elif _quale == 2:
        call expression ("appuntamento2_" + _contatto)
    else:
        call expression ("appuntamento3_" + _contatto)
    return

label ep3_d38_specchio:
    if _contatto == "daniel" and _quale == 1:
        call ep2_d24_daniel_abito
    elif _contatto == "daniel" and _quale == 2:
        call ep3_d31_daniel_abito
    $ vai("camera", "Home — Wednesday, 7:15 p.m.")
    $ musica("notte")
    $ cg("Close-up of Sara in the bedroom mirror fastening a small gold earring, her eyes lowered, a private smile", "images/cg/ep3/d31_orecchino.webp")
    if _contatto == "daniel" and _quale == 3:
        n "The midnight-blue dress, because it's the only one that's ever been anywhere. Different shoes. The other ones still have a heel missing."
        sp "Friends of his. They don't know anyone I know."
        sp "I could be anybody. I could be me, and nobody'd be able to check."
    elif _quale == 1:
        n "Earrings. Not the good ones. Then the good ones."
    else:
        n "The good earrings. She doesn't even pretend to choose this time."
    if "amica" in contatti() and valore_interest("amica") >= 12:
        menu:
            sp "If anyone asks, I could be at Joanie's. If Joanie knew."
            "Text Joanie: «Cover for me tonight?»":
                $ ep3_d38_coperta = True
                $ segna("ep3_d38_joanie_copre")
                if fatto("ep2_d24_joanie_copre") or fatto("ep3_d31_joanie_copre"):
                    call ep3_d38_chat("amica", (("sara", "Cover for me tonight?"), ("amica", "You live here now. I've told the neighbours. Go. GO. I want all of it tomorrow")), D38_ORA_COPERTA)
                else:
                    call ep3_d38_chat("amica", (("sara", "Cover for me tonight?"), ("amica", "Done. You're on my sofa and you're crying at a film. Go")), D38_ORA_COPERTA)
            "Leave Joanie out of it.":
                pass
    $ via_cg()
    ## Darius al primo o al secondo appuntamento: come il 31, lo decide Sara al rientro.
    if _contatto != "amico":
        $ corruption(1, "Sara went out on Wednesday and kept it to herself.")
        $ segreto("ep3_d38_uscita", "The third Wednesday: out with {} while {} played D&D.".format(nome_percorso(percorso(_contatto)), nome_compagno), sospetto=0)
    if ep2_d24_tiro("howard", 0.5):
        call ep3_d38_howard_vede
    if not ep3_d38_coperta and ep2_d24_tiro("mark", 0.25):
        $ segna("ep3_d38_mark_parla")
    return

label ep3_d38_howard_vede:
    $ vai("pianerottolo", "The landing — 7:20 p.m.")
    $ cg("Howard alone at his half-open green door in his cardigan, peering down with a polite little smile", "images/cg/ep3/d31_howard_spia.webp")
    $ _d38_gia_vista = any(fatto(f) for f in ("ep2_d24_howard_tace", "ep2_d24_howard_dice", "ep3_d31_howard_tace", "ep3_d31_howard_dice"))
    n "Howard's door is open a hand's width. Then two."
    if valore_interest("howard") >= 5:
        $ segna("ep3_d38_howard_tace")
        if _d38_gia_vista:
            ho "Another lovely Wednesday."
        else:
            ho "A lovely Wednesday for it."
        n "He says it to her shoes. Then he closes the door very softly."
    else:
        $ segna("ep3_d38_howard_dice")
        if _d38_gia_vista:
            ho "Out again? On a Wednesday?"
        else:
            ho "Out? On a Wednesday?"
        s "Just out."
        n "He nods for a long time after she's gone down the stairs."
    $ via_cg()
    return

## Jacob: il prossimo incontro che manca. Taxi, finestra e rientro del quarto li gestisce il giorno.
label ep3_d38_jacob:
    if _quale == 1:
        call jacob_incontro_1
        if _return:
            call ep2_d24_tardi("ex")
            call jacob_incontro_1_saluto
    elif _quale == 2:
        call jacob_incontro_2
        call ep2_d24_tardi("ex")
        call jacob_incontro_2_saluto
    elif _quale == 3:
        call jacob_incontro_3
    else:
        call jacob_incontro_4
        if _return == "bacio":
            $ segna("ep3_d38_tardi")
            call ep3_d38_jacob_taxi
    return

label ep3_d38_jacob_taxi:
    $ vai("strada", "In a taxi, near home — 11:30 p.m.")
    $ musica("jacob_ricordi")
    $ via_cg()
    $ cg("From the dark back seat of a taxi at night: through the side window Josh walking home along the opposite pavement with the dice bag over his shoulder, lips moving, cheerful, unaware; the edge of Sara's face reflected in the glass", "images/cg/ep3/d38_k6_taxi.webp")
    n "They're nearly at the corner when she sees him. He's walking home on the other side of the road with the dice bag over his shoulder, and his lips are moving. He's doing the voices."
    n "He looks at the taxi, the way you look at a taxi. He can't see in. He gives the driver a little nod, because he always does."
    "Driver" "This one here, is it?"
    s "No. Sorry. Could you... go round the block? Just once."
    $ via_cg()
    $ cg("Seen from the street at night through a taxi window: one lit window high in an old apartment building, Josh's shadow on the curtain trying to hang up a coat", "images/cg/ep3/d38_k7_finestra.webp")
    n "They go round the block. When they come back, the light's on upstairs. She watches [nome_compagno]'s shadow take its coat off, and hang it up, and miss the hook, and pick it up again."
    "Driver" "Take your time, love. It's your money."
    n "Her phone's in her hand. Jacob hasn't written. He said he wouldn't. The little box is empty, and the cursor's blinking in it, and the meter's going round."
    menu:
        sp "If there's a next time, I'd have to say so. He's up there looking for the other slipper."
        "Write to Jacob.":
            $ segna("ep3_d38_jacob_scrive_lei")
            $ segna("jacob_aspetta_sara", False)
            $ interest("ex", 1, "Sara wrote to him first.")
            call ep3_d38_chat("ex", (("sara", "I was leading."),), D38_ORA_TAXI)
            n "She presses send. Then she pays, and counts out the coins very carefully, so that her hands have got something to do."
            call ep3_d38_chat("ex", (("ex", "you were"),), D38_ORA_TAXI + 1)
            sp "Two words. He hasn't even used a capital letter. I'm standing in the street, and I'm smiling at a lamppost."
        "Put the phone away.":
            $ confidence(1, "Sara put the phone away.")
            n "She turns it over on her knee. She waits until the shadow's found its slipper. Then she pays, and gets out."
            sp "I could have. I know I could have. I'd like to know which of those two things is the one I'm proud of."
    $ via_cg()
    return


## --- Notte · rientro ---------------------------------------------------------------------------------------------------------------------------
## Tardi (dopo le 23:30) Suspicion +2; Mark +2; Howard +3. Mai quando Josh sa dov'era.

label ep3_d38_notte:
    if ep2_d38_appuntamento is None:
        call ep3_d38_romanzo_josh
        return
    if ep2_d38_appuntamento == "amico" and _quale == 3:
        call appuntamento3_amico_casa
        return
    if fatto("ep3_d38_daniel_tocco"):
        call appuntamento3_daniel_specchio
        return
    if fatto("ep3_d38_simon_esito") == "bacio":
        call appuntamento3_simon_casa
        call ep3_d38_voci
        $ via_cg()
        return
    $ vai("casa", "Home — Wednesday, 11:45 p.m." if fatto("ep3_d38_tardi") else "Home — Wednesday, 11:35 p.m.")
    $ musica("notte")
    if d38_nota():
        $ cg("Josh coming in quietly with the empty backpack, Sara still on the sofa with the laptop, both smiling", "images/cg/ep2/d24_h1_josh_torna.webp")
        call ep3_d38_racconto_josh
        if ep2_d38_appuntamento == "howard":
            c "And the lasagna?"
            s "Nobody's ever finished it. There's a square in the fridge with your name on it."
        $ via_cg()
        return
    if fatto("jacob_incontro_4") and fatto("ep3_d38_tardi"):
        $ suspicion(2, "Sara came home after him.")
        $ cg("Sara just inside the front door at night with her coat on and one hand pressed on her shoulder bag; Josh in his slippers in the hallway, smiling at her", "images/cg/ep3/d38_k8_rientro.webp")
        c "There you are! I only just got in."
        sp "I know. I watched you."
    elif fatto("ep3_d38_tardi"):
        $ suspicion(2, "Sara came home after him.")
        $ cg("Josh alone on the sofa in the dark, turning towards the front door", "images/cg/ep3/d31_tardi_josh.webp")
        n "The light's on. [nome_compagno] is on the sofa with the television muted, and he turns before she's closed the door."
        if fatto("ep2_d24_tardi") or fatto("ep3_d31_tardi"):
            c "Hey. Again I got back and you weren't here."
        else:
            c "Hey. I got back and you weren't here."
    else:
        $ cg("Sara on the sofa in comfortable clothes, hair down, as Josh comes in with the backpack; her shoes hidden under the sofa", "images/cg/ep2/d24_h3_in_tempo.webp")
        n "She's home before him. By the time his key turns, the good earrings are back in the box and her shoes are under the sofa."
        call ep3_d38_racconto_josh
    call ep3_d38_voci
    if fatto("jacob_incontro_4"):
        call ep3_d38_jacob_quaderno
    elif ep2_d38_appuntamento == "simon" and _quale == 3:
        if fatto("ep3_d38_simon_esito") == "sotto":
            sp "I beat Simon at arm wrestling. I've got nobody to tell."
        else:
            sp "He was going to leave me a second. I keep going back to look at it."
    $ via_cg()
    return

label ep3_d38_racconto_josh:
    c "We got to the mountain. It was the wrong mountain."
    s "Oh, no."
    c "It was {i}brilliant{/i}."
    return

## Chi ha visto Sara, e la scusa se qualcosa non torna.
label ep3_d38_voci:
    if fatto("ep3_d38_mark_parla"):
        $ suspicion(2, "Mark mentioned seeing Sara out.")
        if fatto("ep2_d24_mark_parla") or fatto("ep3_d31_mark_parla"):
            c "Mark went out for more beer and said he saw you. In town. Again."
        else:
            c "Mark went out for more beer and said he saw you. In town."
    if fatto("ep3_d38_howard_dice"):
        $ suspicion(3, "Howard mentioned that Sara went out.")
        if fatto("ep2_d24_howard_dice") or fatto("ep3_d31_howard_dice"):
            c "And Howard was on the landing. Said you went out on Wednesday again. All dressed up."
        else:
            c "And Howard was on the landing. Said you went out. All dressed up."
    if ep2_d38_appuntamento == "amico":
        call ep3_d38_darius_alibi
    elif fatto("ep3_d38_tardi") or fatto("ep3_d38_mark_parla") or fatto("ep3_d38_howard_dice"):
        call ep3_d38_scusa
    return

label ep3_d38_scusa:
    $ _d38_passeggiate = int(bool(fatto("ep2_d24_scusa_passeggiata"))) + int(bool(fatto("ep3_d31_scusa_passeggiata")))
    menu:
        sp "Say something. Something boring."
        "«I was at Joanie's.»":
            $ segna("ep3_d38_scusa_joanie")
            call ep3_d38_piastrelle
            c "The tiles. Right."
        "«Just a walk. I couldn't settle.»":
            $ segna("ep3_d38_scusa_passeggiata")
            s "Just a walk. I couldn't settle."
            if _d38_passeggiate == 2:
                c "Three Wednesdays you couldn't settle."
                s "Maybe it's Wednesdays."
            elif _d38_passeggiate == 1:
                c "Two Wednesdays you couldn't settle."
                s "Maybe it's Wednesdays."
            else:
                c "On your own? At this time?"
                s "It's not that late. The flat was too quiet."
    ## Dopo la tappa 6b Sara risponde da dietro la porta del bagno: lui non si vede.
    if not fatto("ep3_d38_daniel_tocco"):
        n "He nods. He takes a little longer to start talking about the game than last week."
    return

label ep3_d38_piastrelle:
    if fatto("ep2_d24_scusa_joanie") and fatto("ep3_d31_scusa_joanie"):
        s "I was at Joanie's. The tiles have got as far as the hall."
    elif fatto("ep2_d24_scusa_joanie") or fatto("ep3_d31_scusa_joanie"):
        s "I was at Joanie's. The tile crisis has spread to the kitchen."
    else:
        s "I was at Joanie's. She's having a crisis about a bathroom tile."
    if ep3_d38_coperta:
        n "Somewhere across town, Joanie's phone is ready to confirm it. With exclamation marks."
    return

## Darius al primo o al secondo appuntamento: la verità (nessun effetto) o l'alibi (Corruption +1 e segreto), come il 31.
label ep3_d38_darius_alibi:
    if not (fatto("ep3_d38_tardi") or fatto("ep3_d38_mark_parla") or fatto("ep3_d38_howard_dice")):
        c "How about you? Good night?"
    menu:
        sp "It was only Darius. I could just say so."
        "«I was out with Darius.»":
            $ segna("ep3_d38_darius_verita")
            if _quale == 2:
                s "I was out with Darius. Old posters in a gallery, and free wine in plastic cups."
            else:
                s "I was out with Darius. Biscuits, and then the long way home."
            c "Did he behave?"
            s "He never behaves."
            n "[nome_compagno] grins, and yawns. That's all. That's the whole conversation."
        "«I was at Joanie's.»":
            $ segna("ep3_d38_darius_bugia")
            $ segna("ep3_d38_scusa_joanie")
            $ corruption(1, "Sara lied about her evening with Darius.")
            $ segreto("ep3_d38_uscita", "The third Wednesday: out with Darius while {} played D&D.".format(nome_compagno), sospetto=0)
            call ep3_d38_piastrelle
            c "The tiles. Right."
            n "He nods. It takes him a second longer than it should."
    return

label ep3_d38_jacob_quaderno:
    if fatto("ep3_d38_tardi"):
        if fatto("sara_quaderno"):
            n "Later, when he's asleep, she gets the notebook out of her bag and looks for somewhere to put it. Not the desk. He'd never look. That isn't it. She puts it behind the winter jumpers, and stands there with her hand flat on the wool."
            sp "PRIVATE. I haven't got a label for this one. I don't know whose name I'd put."
        else:
            sp "He lets me lead. He stops when I say. He said he wouldn't ring. Four years ago I'd have given anything for that man."
    else:
        if fatto("sara_quaderno"):
            sp "There's sand in my bag. I'll have to think of something to say about the sand."
        else:
            sp "She's still up there, in the box. Bossy. Underlined three times. I hope he does get her an elastic."
    return


## --- Notte · telefono ----------------------------------------------------------------------------------------------------------------------------
## Un messaggio della persona dell'appuntamento, poi la sessione a minuti. La sessione finisce a mezzanotte (approvata):
## comincia alle 23:45, o alle 23:55 se Sara è rientrata tardi. Dopo la tappa 6b il giorno finisce allo specchio.

label ep3_d38_telefono:
    if fatto("ep3_d38_daniel_tocco"):
        return
    $ vai("camera", "Home — Wednesday night")
    $ musica("notte")
    $ cg("Sara in bed in the dark with the phone glowing in her hands, Josh asleep with his back to her", "images/cg/ep3/d31_h1_telefono.webp")
    $ _d38_riga = d38_riga_notte(ep2_d38_appuntamento, _quale) if ep2_d38_appuntamento is not None else None
    $ _d38_tardi = bool(fatto("ep3_d38_tardi"))
    if _d38_riga:
        $ suono("telefono_vibra")
        call ep3_d38_chat(ep2_d38_appuntamento, ((ep2_d38_appuntamento, _d38_riga),), D38_ORA_NOTTE_TARDI if _d38_tardi else D38_ORA_NOTTE)
        n "She reads it twice under the covers, with the brightness right down."
    if fatto("ep3_d38_simon_esito") == "bacio":
        call inizio_retroscena
        rs "Simon puts the coffee table back on its feet. One leg's cracked. He looks at it for a bit, and decides not to mend it."
        call fine_retroscena
    $ via_cg()
    call telefono_minuti_sessione((23 * 60 + 55) if _d38_tardi else (23 * 60 + 45), 24 * 60, "Go to sleep") from ep3_d38_sessione
    return
