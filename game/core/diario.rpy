## =============================================================================
## DIARIO DI SARA
## =============================================================================
## Una pagina per ogni personaggio incontrato, divisa in due:
##   - "Cosa sa Sara": la sua impressione, come la scriverebbe lei;
##   - "Cosa sai tu":  i retroscena che il giocatore ha visto e lei no.
## È il cuore dell'ironia drammatica del gioco.

default diario_pagina = "sara"

define D16_CONFIDENZA_JACOB = "[nome_compagno] told Darius that what Sara once said about Jacob still bothers him. Darius promised to keep it between them."

init python:
    def descrizione_josh(v):
        if v >= 80: return "Head over heels."
        if v >= 60: return "In love, but something is bothering her."
        if v >= SOGLIA_GENTILE_CON_JOSH: return "She feels distant from him."
        return "She can't be sweet with him anymore."

    def descrizione_corruption(v):
        if v >= 75: return "She no longer recognises the woman she was."
        if v >= 45: return "She has crossed lines she swore she'd never touch."
        if v >= 15: return "She allows herself things she never used to."
        if v > 0: return "A few small cracks."
        return "True to herself and to him."

    def descrizione_suspicion(v):
        if v >= 60: return "He knows something is wrong."
        if v >= 30: return "He asks questions. Too many."
        if v > 0: return "Sometimes he looks at her strangely."
        return "He trusts her blindly."

    def descrizione_confidence(v):
        if v >= 70: return "She knows her worth and isn't afraid to show it."
        if v >= 40: return "She's starting to believe in herself."
        return "A dreamer who doesn't believe in herself enough."

    ## N-247/N-248: note di Sara riscritte in prima persona e nota di Jacob chiarita (14/12/2026).
    _NOTE_SARA_RISCRITTE = {
        "A good-looking guy. She admits it without a problem.": "A good-looking guy. I can admit that.",
        "Good-looking, but she's not interested. Or so she says.": "Good-looking. Not that I'm interested.",
        "He was kind with Joanie, and he didn't take advantage.": "He was kind to Joanie, and he didn't take advantage.",
        "He understood straight away that she'd rather not be touched.": "He understood straight away that I'd rather not be touched.",
        "A lonely man. She feels enormously tender towards him.": "A lonely man. I feel enormously tender towards him.",
        "Jacob, after four years. Out of nowhere, at The Lantern.": "Jacob. Four years since I last saw him. Out of nowhere, at The Lantern.",
    }

    def _aggiorna_note_diario():
        for p in getattr(store, "percorsi", {}).values():
            p.sa_sara = [_NOTE_SARA_RISCRITTE.get(r, r) for r in p.sa_sara]
        ## Il retroscena è comune a tutti i rami. Il diario di Josh del 16
        ## viene aggiornato alla sessione delle 22, dopo la confidenza.
        if store.giorno > 16 or (store.giorno == 16 and 16 in getattr(store, "josh_journal_giorni", [])):
            darius = store.percorsi.get("amico")
            if darius is not None and D16_CONFIDENZA_JACOB not in darius.sai_tu:
                darius.sai_tu.append(D16_CONFIDENZA_JACOB)
        ## N-258: i baci di Barbara nei salvataggi fatti prima che venissero segnati.
        if getattr(store, "sara_stagista", False) and not store.fatti.get("ep3_d30_contratto_firmato") and not store.fatti.get("ep3_d33_contratto_firmato"):
            store.fatti["bacio_capa"] = True
            store.fatti["ep2_d17_bacio_firma"] = True
        if any(m in getattr(store, "barbara_missioni_completate", []) for m in (5, 18)):
            store.fatti["bacio_capa"] = True
        ## N-256: il segreto del pranzo con Daniel nei salvataggi fatti dopo il 18.
        segreti = getattr(store, "segreti", {})
        if store.fatti.get("ep2_d18_pranzo_daniel") and "maybe" in segreti.get("ep1_pranzo_daniel", ""):
            segreti["ep1_pranzo_daniel"] = "Lunch with Daniel on Thursday the 18th, about the book. [nome_compagno] doesn't know."

    config.after_load_callbacks.append(_aggiorna_note_diario)

    def testo_tappa(p):
        lista = TAPPE.get(p.chiave, [])
        if 0 <= p.tappa < len(lista):
            return lista[p.tappa]
        return ""

screen diario():
    tag menu

    use game_menu(_("Diary"), scroll="viewport"):

        style_prefix "diario"

        vbox:
            spacing 24

            ## Indice delle pagine
            hbox:
                spacing 18
                box_wrap True
                textbutton "Sara" action SetVariable("diario_pagina", "sara")
                for chiave, p in sorted(percorsi.items(), key=lambda kv: nome_percorso(kv[1])):
                    if p.incontrato:
                        textbutton nome_percorso(p) action SetVariable("diario_pagina", chiave)

            if diario_pagina == "sara":
                use diario_sara
            else:
                use diario_personaggio(percorsi[diario_pagina])

screen diario_sara():
    vbox:
        spacing 14
        label "Sara"
        use riga_variabile("Interest [nome_compagno]", interest_josh, "josh", descrizione_josh(interest_josh))
        use riga_variabile("Corruption", sara_corruption, "corruption", descrizione_corruption(sara_corruption))
        use riga_variabile("Confidence", sara_confidence, "confidence", descrizione_confidence(sara_confidence))
        use riga_variabile("[nome_compagno]'s Suspicion", josh_suspicion, "suspicion", descrizione_suspicion(josh_suspicion))

        null height 10
        label "What she hides from [nome_compagno]"
        if segreti:
            for chiave, descrizione in segreti.items():
                text "• " + descrizione
        else:
            text "Nothing. For now." color "#ffffff88"

        if segreti_trovati:
            null height 10
            label "Secrets found"
            for s in segreti_trovati:
                text "• " + s

        if persistent.finali_visti:
            null height 10
            label "Endings found"
            for f in persistent.finali_visti:
                text "• " + f

        null height 10
        label "Wardrobe"
        for a in abiti_sbloccati():
            text "• " + a.nome + " — " + a.descrizione

screen riga_variabile(nome, valore, chiave_colore, descrizione):
    vbox:
        spacing 4
        hbox:
            spacing 16
            text nome color COLORI[chiave_colore] min_width 380
            if persistent.numeri_visibili:
                if chiave_colore == "corruption":
                    ## Corruption non ha un massimo: niente barra percentuale né denominatore.
                    text "[valore]" color COLORI[chiave_colore] yalign 0.5
                else:
                    bar value StaticValue(valore, 100) xmaximum 400 yalign 0.5
                    text "[valore]/100" color "#ffffff88"
        text descrizione size 24 color "#ffffffaa"

screen diario_personaggio(p):
    vbox:
        spacing 14
        label nome_percorso(p)
        text ruolo_percorso(p) color "#ffffff99"
        if p.chiuso:
            text "Sara closed this door." color "#c8385a"
        else:
            text testo_tappa(p)
        if persistent.numeri_visibili:
            hbox:
                spacing 16
                text "Interest" color COLORI.get(p.chiave, "#ffffff") min_width 180
                bar value StaticValue(p.interest, 100) xmaximum 400 yalign 0.5
                text "[p.interest]/100" color "#ffffff88"
            if p.soglia:
                if sara_corruption >= p.soglia:
                    text "Enough Corruption to go further ([p.soglia])." color COLORI["corruption"]
                else:
                    text "To go further she needs Corruption [p.soglia]." color "#ffffff88"

        null height 10
        label "What Sara knows"
        if p.sa_sara:
            for riga in p.sa_sara:
                text "• " + riga
        else:
            text "She hasn't thought about it yet." color "#ffffff88"

        null height 10
        label "What you know"
        if p.sai_tu:
            for riga in p.sai_tu:
                text "• " + riga color "#ff9fb0"
        else:
            text "Nothing Sara doesn't know." color "#ffffff88"

style diario_label_text:
    color "#ffb3c1"
    size 36

style diario_text:
    size 28

style diario_button_text:
    size 30
    idle_color "#ffffffaa"
    hover_color "#c8385a"
    selected_color "#ffffff"
