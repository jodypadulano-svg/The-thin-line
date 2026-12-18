## =============================================================================
## BARBARA — convocazioni della stagista speciale (decisioni del 24/11/2026)
## =============================================================================
## Con sara_stagista, ogni giorno lavorativo dal 19 Barbara convoca Sara con
## probabilità 20%, per una missione non completata di cui sono soddisfatte
## soglie e prerequisiti. Presentarsi è obbligatorio; la missione si può sempre
## rifiutare, e in quel caso resta estraibile. Si estraggono solo le missioni
## già scritte: per aggiungerne una basta una riga in MISSIONI_BARBARA e il label.
##
## Uso nella giornata, in orario di lavoro:
##     call barbara_convocazione

default barbara_missioni_completate = []
default barbara_ultima_convocazione = 0
default barbara_impegno_turno = None
default barbara_abiti_ricevuti = []
default barbara_colore_body_painting = None
default barbara_confidenza = None
default barbara_dichiarazione_sincera = None
default barbara_tiene_rossetto = None
default barbara_ha_calco = False

init python:
    ## Nei test si cambia la probabilità per avere un esito certo.
    BARBARA_CONVOCAZIONI = {"probabilita": 0.20}

    ## numero: (label, Interest Barbara minimo, Corruption minima, prerequisiti)
    MISSIONI_BARBARA = {
        1: ("barbara_missione_01", 25, 15, ()),
        2: ("barbara_missione_02", 20, 10, ()),
        4: ("barbara_missione_04", 35, 25, ()),
        5: ("barbara_missione_05", 40, 30, ()),
        6: ("barbara_missione_06", 35, 25, ()),
        8: ("barbara_missione_08", 25, 15, ()),
        10: ("barbara_missione_10", 35, 25, (4,)),
        11: ("barbara_missione_11", 50, 40, (5,)),
        12: ("barbara_missione_12", 35, 25, ()),
        14: ("barbara_missione_14", 50, 10, ()),
        16: ("barbara_missione_16", 40, 30, ()),
        17: ("barbara_missione_17", 30, 20, ()),
        18: ("barbara_missione_18", 30, 20, ()),
        19: ("barbara_missione_19", 50, 40, ()),
    }

    ## N-242: gli abiti delle missioni 17 e 19 vanno portati in redazione fino a fine turno.
    ## Nei giorni in cui Sara esce prima della fine del turno (fiume, casa editrice, caffè)
    ## quelle due missioni non si estraggono. N-D36-1: anche il 36 (pranzo al caffè con Joanie).
    BARBARA_ABITI = (17, 19)
    ## Il 37 Sara pranza con Hugo vicino alla banca (scheda del giorno 37).
    BARBARA_GIORNI_FUORI = (22, 23, 24, 25, 31, 32, 36, 37)

    def barbara_missioni_disponibili():
        fatte = store.barbara_missioni_completate
        return [m for m, (_label, _int, _corr, _pre) in sorted(MISSIONI_BARBARA.items())
                if m not in fatte
                and not (m in BARBARA_ABITI and store.giorno in BARBARA_GIORNI_FUORI)
                and valore_interest("capa") >= _int
                and store.sara_corruption >= _corr
                and all(p in fatte for p in _pre)]

    def barbara_completa(missione):
        if missione not in store.barbara_missioni_completate:
            store.barbara_missioni_completate.append(missione)

    def barbara_compito_in_turno():
        impegno = store.barbara_impegno_turno
        if impegno is not None and impegno[0] == store.giorno:
            return impegno[1]
        return None

    def barbara_cg_turno(descrizione, immagine):
        """Evita una CG che mostra Sara con l'abito ordinario durante il compito."""
        if barbara_compito_in_turno() in (17, 19):
            via_cg()
        else:
            cg(descrizione, immagine)

    def barbara_sorteggia():
        """Il numero della missione di oggi, oppure None. Una sola estrazione al giorno."""
        lavorativo = (store.giorno - 1) % 7 < 5
        if store.giorno < 19 or not store.sara_stagista or not lavorativo or store.barbara_ultima_convocazione == store.giorno:
            return None
        store.barbara_ultima_convocazione = store.giorno
        if renpy.random.random() >= BARBARA_CONVOCAZIONI["probabilita"]:
            return None
        disponibili = barbara_missioni_disponibili()
        return renpy.random.choice(disponibili) if disponibili else None

default _barbara_missione = None

label barbara_convocazione:
    $ _barbara_missione = barbara_sorteggia()
    if _barbara_missione is not None:
        if _barbara_missione not in (2, 8):
            $ suono("telefono_vibra")
            n "Sara's phone lights up. {i}My office, please.{/i}"
            call barbara_ingresso
        call expression MISSIONI_BARBARA[_barbara_missione][0]
    return


label barbara_ingresso(ufficio="Barbara's office"):
    $ via_cg()
    $ vai("redazione", ufficio)
    $ musica("barbara")
    $ cg("Barbara at her desk as Sara salutes in her burgundy intern uniform", "images/cg/barbara/divisa_stagista.webp")
    s "I've changed and I'm ready. What do you need me to do?"
    $ via_cg()
    return


## --- Missione 2: massaggio alle spalle (Interest 20, Corruption 10) -------------------------

label barbara_missione_02:
    ## Nella visita spontanea (Gattina) Barbara non ha scritto nessun messaggio.
    if not barbara_visita_spontanea:
        $ suono("telefono_vibra")
        $ cg("Sara reads Barbara's summons at her newsroom desk", "images/cg/ep2/barbara_m02_00_convocazione.webp")
        n "The message on her screen is four words long. {i}My office, please. Now.{/i}"
        sp "I signed it. When she calls, I go. That's what I signed."
    if giorno == 19:
        call barbara_ingresso("Barbara's office — 12:10 p.m.")
    else:
        call barbara_ingresso("Barbara's office — During the workday")
    $ cg("Barbara in her office armchair and Sara in the intern uniform", "images/cg/barbara/m02_poltrona.webp")
    n "Barbara is in the armchair instead of behind the desk. She has taken off her necklace and is holding it in her lap as if it weighed something."
    ba "Close the door. I've been on the telephone to idiots since eight."
    ba "My shoulders, Sara. Ten minutes."
    menu:
        "Go and stand behind her.":
            $ barbara_completa(2)
            $ segna("barbara_missione_02_fatta")
            $ via_cg()
            $ cg("Sara behind the armchair, her hands on Barbara's shoulders", "images/cg/barbara/m02_massaggio.webp")
            n "Sara goes round the chair. Barbara's shoulders are as hard as the desk."
            ba "You've got strong hands for a girl who types."
            s "I knead bread. When I'm stuck on a chapter."
            ba "What's the chapter doing?"
            s "She's about to lie to someone who loves her. I can't decide if she enjoys it."
            n "Under her thumbs something gives way. Barbara lets out a breath Sara feels all the way up her arms."
            ba "Of course you can. You're only deciding whether to write it down."
            $ via_cg()
            $ cg("Barbara, without turning, holds Sara's hand on her shoulder", "images/cg/barbara/m02_mano.webp")
            n "When the ten minutes are up, Barbara reaches back without turning and takes Sara's hand where it is. She keeps it there. Five seconds. Ten."
            if giorno == 19:
                ba "Good girl. Go and have your lunch."
            else:
                ba "Good girl. Back to work."
            sp "She said it like a full stop. Why am I still smiling in the corridor?"
        "«I'd rather not, today.»":
            $ segna("barbara_missione_02_rifiutata")
            s "I'd rather not, today."
            n "It comes out quite steady. Barbara opens one eye."
            ba "Then sit down and keep me company. You can do that, I hope."
            s "I can do that."
            n "They sit. Barbara asks about the piece Sara is working on, and listens to the answer. After ten minutes she puts her necklace back on."
    $ via_cg()
    return

## --- Missione 8: le bozze (Interest 25, Corruption 15) ------------------------------------
label barbara_missione_08:
    ## Nella visita spontanea (Gattina) Barbara non ha scritto nessun messaggio.
    if not barbara_visita_spontanea:
        $ suono("telefono_vibra")
        $ cg("The summons lighting up Sara's phone among the proofs", "images/cg/ep2/barbara_m08_00_convocazione.webp")
        n "Barbara's message arrives without a greeting. {i}My office, please.{/i}"
    call barbara_ingresso("Barbara's office — During the workday")
    $ cg("Barbara in the armchair with galley proofs; Sara in the intern uniform", "images/cg/barbara/m08_bozze.webp")
    ba "I need to get through these before they send a second pile."
    s "Do you want me to read them to you?"
    ba "No. I'd like you to kiss my feet. One at a time. While I read."
    n "She lifts the corner of the first page, then lets it settle again. She gives Sara time to answer."
    menu:
        "Agree.":
            s "All right. You'll have to tell me if they put the wrong headline back in."
            ba "You'll hear me if they do."
            $ via_cg()
            $ cg("Barbara pauses over a proof while Sara kneels beside the armchair", "images/cg/barbara/m08_pagina.webp")
            n "Sara kneels by the armchair and kisses first one foot, then the other. The paper goes very quiet above her."
            s "Was it the headline?"
            ba "No. I think I've read the same line three times."
            n "Sara looks up. Barbara is still holding the same page. They both laugh."
            $ barbara_completa(8)
            $ segna("barbara_missione_08_fatta")
        "Decline.":
            s "I can help with the proofs. I'd rather leave it there today."
            ba "All right. Tell me if you see yesterday's headline. I keep asking them to take it out."
            n "Barbara hands her half the pile. They find the headline on page three."
    $ via_cg()
    return


## --- Opzione Gattina (Jody, 24/11, 09/12 e 11/12/2026) -------------------------------------
## Dal 33, con Interest Barbara sopra 50: una visita spontanea al giorno. Solo se oggi Barbara
## non ha convocato Sara e non è il giorno della firma. Si chiama dopo barbara_convocazione.
default barbara_visita_spontanea = False

label barbara_gattina:
    if giorno < 33 or not sara_stagista or valore_interest("capa") <= 50 or _barbara_missione is not None:
        return
    menu:
        sp "She hasn't called. I keep looking at the phone to check that she hasn't."
        "Go up anyway.":
            pass
        "Work.":
            return
    $ _gattina_disponibili = barbara_missioni_disponibili()
    if _gattina_disponibili:
        $ _barbara_missione = renpy.random.choice(_gattina_disponibili)
        $ barbara_visita_spontanea = True
        if _barbara_missione not in (2, 8):
            call barbara_ingresso from barbara_gattina_ingresso
        call expression MISSIONI_BARBARA[_barbara_missione][0] from barbara_gattina_missione
        $ barbara_visita_spontanea = False
    else:
        call barbara_gattina_te from barbara_gattina_dopo_te
    return

## La ventunesima scena: nessuna missione disponibile. Suggestiva, non esplicita.
label barbara_gattina_te:
    $ vai("redazione", "Barbara's office")
    $ ambiente(None)
    $ musica("barbara")
    $ segna("barbara_gattina_te")
    $ cg("Barbara at her desk taking off her glasses; Sara standing in front of the desk", "images/cg/ep3/d33_b1_bussa.webp")
    ba "I didn't send for you."
    s "I know. Have you got anything for me to do?"
    ba "Not a thing. I've got forty minutes and a pot of tea."
    n "Barbara goes back to her page. Sara locks the door. Nobody's told her to."
    $ cg("Barbara's office: a blouse folded over the back of a chair in the foreground, two teacups and a plate of biscuits on the desk; Sara seen from behind, bare shoulders above the chair back, Barbara across the desk turning a newspaper page towards her", "images/cg/ep3/d33_b2_te.webp")
    n "She hangs her blouse on the back of the chair, then everything else on top of it, folded, because it's an office. Then she sits down and reaches for the biscuits."
    ba "Aren't you cold?"
    if giorno == 33:
        s "A bit. Is that the Greene spread?"
    else:
        s "A bit. Is that tomorrow's front page?"
    n "Barbara turns it round so she can see. They argue about a headline for half an hour. Sara wins. It's only on the stairs, buttoned to the neck, that her heart starts going."
    sp "She didn't ask me to. That's the part I can't put anywhere."
    $ via_cg()
    return
