## =============================================================================
## EPISODIO 2 · GIORNO 28 · domenica · «Sunday Best»
## =============================================================================
## Scheda: docs/narrative/giorno28-scheda-2026-12-03.md (Q&A di Jody del 03/12).
## Decisioni: docs/pianificazione/giorno_28_decisioni_approvate_2026-11-28.md.
## Pranzo dai genitori di Sara (fasce di Corruption <20 / 20-39 / >=40), romanzo, biglietto
## detto o taciuto a Josh, intimità mancata (due parti esplicite in LM Studio), cena e film del
## primo appuntamento, poi il montaggio musicale e il video del monitor. Niente telefono il 28.
## Il confronto di Josh è al giorno 42, la villa di Magnus verso il 65: qui non compaiono.

label ep2_d28:
    call nuovo_giorno(28, "Sunday Best")
    $ fascia_corrente = FASCE.index("mattina")
    call ep2_d28_mattina
    $ fascia_corrente = FASCE.index("pranzo")
    call ep2_d28_pranzo
    call ep2_d28_cucina
    $ fascia_corrente = FASCE.index("lavoro")   ## fascia diurna: la domenica non si lavora
    call ep2_d28_romanzo
    call ep2_d28_busta
    call ep2_d28_intimita
    $ fascia_corrente = FASCE.index("sera")
    call ep2_d28_cena
    $ fascia_corrente = FASCE.index("notte")
    call ep2_d28_letto
    $ via_cg()
    $ ambiente(None)
    $ luogo_corrente = ""
    return


## --- Fasce di Corruption del pranzo (Jody, 03/12) -------------------------------------------------

init python:
    def ep2_d28_fascia():
        if store.sara_corruption >= 40:
            return "alta"
        if store.sara_corruption >= 20:
            return "intermedia"
        return "bassa"

    def ep2_d28_abito():
        fascia = ep2_d28_fascia()
        if fatto("ep2_d27_brava_ragazza") or fascia == "bassa":
            return "sobrio"
        return "14" if fascia == "intermedia" else "deciso"


## --- Mattina · l'abito e gli scatoloni -----------------------------------------------------------
## L'abito segue la fascia; con «brava ragazza» (27) sempre il sobrio. Gli scatoloni accanto alla
## porta di Howard preparano il pianerottolo del 30: Howard non compare, nessun indizio.

label ep2_d28_mattina:
    $ vai("camera", "Home — Sunday, 11 a.m.")
    $ musica("casa")
    $ _abito = ep2_d28_abito()
    if _abito == "sobrio":
        $ cg("Sara at the bedroom mirror in a modest Sunday dress, high neckline, cardigan over her arm, fastening a small earring", "images/cg/ep2/d28_a1_abito_sobrio.webp")
        n "The navy dress with the high collar. The one her mother bought her, two Christmases ago, with a look that said «finally»."
        if fatto("ep2_d27_brava_ragazza"):
            sp "Good girl. Starting with the dress."
    elif _abito == "14":
        $ cg("Sara at the bedroom mirror in the same Sunday dress she wore at the family lunch on day 14, smoothing the neckline, half a smile", "images/cg/ep2/d28_a1_abito_14.webp")
        n "The dress from two weeks ago. The one her mother said she should save for an evening."
        sp "It's lunchtime. It's still a nice dress at lunchtime."
    else:
        $ cg("Sara at the bedroom mirror in a fitted black knit dress with a square neckline, bolder than her usual Sunday clothes, checking herself with quiet confidence", "images/cg/ep2/d28_a1_abito_deciso.webp")
        n "She tries the navy one, takes it off, and puts on the black one instead. She doesn't ask the mirror's opinion."
    c "We're going to be late. Your mum'll have started counting the potatoes."
    $ via_cg()
    $ vai("pianerottolo", "The landing — Sunday, 11:40 a.m.")
    ## Tre varianti come l'abito della camera (Jody 03/12): _sobrio, _14, _deciso.
    $ cg("The landing: two taped cardboard boxes stacked beside Howard's green door, Josh stepping round them with the car keys in his hand", "images/cg/ep2/d28_a2_scatoloni_" + _abito + ".webp")
    n "Two cardboard boxes are stacked against the wall by Howard's door, taped shut, in the exact place where the pushchair from the third floor usually goes."
    c "Again?"
    n "[nome_compagno] steps round them with the exaggerated care of a man who intends to mention it later. Sara steps round them too."
    $ via_cg()
    return


## --- Pranzo dai genitori di Sara (decisioni 28/11; ricordo d'infanzia, Jody 03/12) ---------------
## Scena quotidiana, niente consigli sentimentali. Andrew racconta il giornalino di Sara a otto anni,
## firmato con un nome inventato (prepara lo pseudonimo di Magnus del 29). Josh a tavola reagisce
## secondo la Suspicion, solo un pensiero di Sara; niente mercoledì 24.

label ep2_d28_pranzo:
    $ vai("casa_genitori", "Sally and Andrew's — Sunday lunch, 12:30 p.m.")
    $ musica("casa")
    ## Tre varianti come A1 e A2 (Jody 03/12).
    $ _abito = ep2_d28_abito()
    $ cg("Sunday lunch at Sara's parents': a small dining room with lace curtains, Sally serving at the head of the table, Andrew opposite her, Sara and Josh side by side", "images/cg/ep2/d28_b1_tavola_" + _abito + ".webp")
    n "Her parents' dining room hasn't changed since she was nine. The same lace at the window, the same clock that runs four minutes fast because her father once said he liked being early and her mother took him at his word."
    sally "Elbows, Andrew."
    andrew "Sorry, love."
    n "He moves them. [nome_compagno] moves his too, a second later, though nobody asked him."
    if _abito == "sobrio":
        n "Sally glances at the high collar of the navy dress, then passes Sara the gravy without a word."
    elif _abito == "14":
        n "Sally's eyes rest on the neckline of the dress for exactly as long as they did two weeks ago. This time she doesn't say anything. She passes the gravy instead."
    else:
        n "Sally looks at her daughter twice when she sits down. The second time is longer, and it isn't the dress she's looking at. It's the way Sara sat down."
    $ via_cg()

    $ cg("Andrew at the table holding up his hands, laughing shyly, telling a story; Sara covering her face, Josh delighted, Sally correcting him", "images/cg/ep2/d28_b2_giornalino_" + _abito + ".webp")
    andrew "Did she ever tell you about the newspaper, [nome_compagno]?"
    s "Dad. No."
    andrew "When she was eight. A newspaper. Stapled. One copy. Delivered under our bedroom door every Sunday."
    andrew "All the news was about the Hendersons' dog. Every week. The dog had adventures. The dog had a love life."
    c "The dog had a love life?"
    andrew "A complicated one. And she signed it... what was the name, Sally?"
    sally "«Miss Penelope Quill.» And it was the Hendersons' spaniel, Andrew, not their dog. They had two."
    andrew "The spaniel. Yes. Sorry, love."
    n "[nome_compagno] laughs so hard he has to put his fork down. Sara keeps her face in her hands and doesn't mind at all."
    sp "Penelope Quill. I'd forgotten her. She was braver than me. She wrote whatever she liked, because nobody knew it was her."
    $ segna("ep2_d28_penelope_quill")
    $ via_cg()

    if ep2_d28_fascia() != "bassa":
        if josh_suspicion > 0:
            n "When Sally makes a little joke about Sara being «so sure of herself these days», everybody laughs. [nome_compagno] laughs a second after the others."
            sp "Just a second late. Like he's checking first whether it's a joke."
        else:
            n "When Sally makes a little joke about Sara being «so sure of herself these days», [nome_compagno] laughs the loudest, and squeezes her knee under the table."
    return


## --- Cucina dopo pranzo · Sally (richiamo al 14; Jody 03/12) -------------------------------------
## Tre risposte: minimizzare e scherzare nessun effetto, aprirsi Confidence +1. Nessun indizio su Hugo.

label ep2_d28_cucina:
    $ vai("casa_genitori", "Sally and Andrew's — the kitchen, after lunch")
    $ cg("Sara and Sally side by side at an old kitchen sink after lunch, sleeves rolled up, the dining room voices out of sight", "images/cg/ep2/d28_c1_lavello_" + _abito + ".webp")
    n "In the kitchen her mother runs the water too hot, as always, and hands her the tea towel, as always."
    sally "Well. Did you make a plan of your own, then?"
    if ep2_d28_fascia() == "bassa":
        sally "You look exactly the same. I'm glad. People change so quickly these days, as if it were a sport."
    elif ep2_d28_fascia() == "intermedia":
        sally "You're suddenly so sure of yourself. You came in and sat down as if you'd booked the table."
        n "One corner of her mouth goes up. It's the nearest Sally gets to teasing."
    else:
        $ cg("Sally at the sink turning to look at Sara properly, a wet plate forgotten in her hands, not disapproving, almost curious", "images/cg/ep2/d28_c2_sally_guarda.webp")
        n "Sally stops with a plate in her hands and looks at her. Properly. A moment too long."
        sally "You look... well. Different. It suits you."
    $ segna("ep2_d28_sally_fascia", ep2_d28_fascia())
    menu:
        sp "She wants an answer. She always wants an answer, and she always knows which one she wants."
        "«Nothing's changed, Mum.»":
            $ segna("ep2_d28_sally_risposta", "minimizza")
            s "Nothing's changed, Mum. Same old me."
            sally "Mm."
            n "Sally rinses the plate she's already rinsed."
        "Make a joke of it.":
            $ segna("ep2_d28_sally_risposta", "scherza")
            s "I've joined a cult. We meet on Wednesdays. There's cake."
            sally "Don't be silly. Pass me that dish."
            n "But she's smiling at the dish."
        "Tell her about the novel, and the gym.":
            $ segna("ep2_d28_sally_risposta", "apre")
            $ segna("ep2_d28_sally_aperta")
            $ confidence(1, "Sara told her mother about her own plans.")
            s "I'm writing properly. A novel. A publisher read fifty pages and didn't throw them away. And I go to the gym. On purpose."
            if ep2_d28_fascia() == "alta":
                sally "Good. Good. Do it while you want to."
                n "From Sally, that's practically a blessing."
            else:
                sally "Well. That's a plan of your own, I suppose."
                n "From Sally it sounds like applause."
    $ via_cg()
    return


## --- Pomeriggio · il romanzo (Jody 03/12: CG e due righe, la riscrittura resta rinviata) --------

label ep2_d28_romanzo:
    $ vai("casa", "Home — Sunday, 3:30 p.m.")
    $ musica("casa")
    if fatto("ep2_d27_brava_ragazza"):
        $ cg("Sara at her desk on Sunday afternoon writing, the page on the screen neat and gentle, her expression slightly doubtful", "images/cg/ep2/d28_d1_scrive_gentile.webp")
        n "She writes two pages that afternoon. They're kind, and tidy, and every sentence knows where it's going."
        sp "It's a good page. It just sounds like someone being careful in front of her mother."
    else:
        $ cg("Sara at her desk on Sunday afternoon writing fast, leaning towards the screen, surprised by her own words, a pencil between her teeth", "images/cg/ep2/d28_d1_scrive_audace.webp")
        n "She writes two pages that afternoon, faster than she has all month, and at the end of the second one she stops and reads it back."
        sp "Where did that come from? Penelope Quill would have liked it. I think I like it."
    $ via_cg()
    return


## --- Il biglietto (decisioni 29/11; Jody 03/12) --------------------------------------------------
## Solo con il biglietto ricevuto il 26 (stessa condizione della chiamata ep2_d26_busta).
## Dirlo: Josh +1; con l'inchiesta ancora attiva Josh le chiede di smettere, senza scelta.

label ep2_d28_busta:
    $ ep2_d28_motivo_josh = "daniel"
    if not fatto("ep2_d22_inchiesta_accettata"):
        return
    $ cg("Josh in the doorway of Sara's study with two mugs of tea, Sara at her desk with a hand resting on her closed notebook", "images/cg/ep2/d28_d2_josh_tazze.webp")
    n "[nome_compagno] brings her tea without being asked and leans in the doorway, the way he does when he wants to talk and is pretending he doesn't."
    c "Good day? You've been typing like the house is on fire."
    menu:
        sp "The envelope. Four lines. I haven't told him."
        "Tell him about the envelope.":
            $ segna("ep2_d28_busta_detta_josh")
            $ ep2_d28_motivo_josh = "busta"
            $ interest("josh", 1, "Sara told him about the threat.")
            $ via_cg()
            $ cg("Josh sitting on the edge of Sara's desk, mugs forgotten, holding her hand in both of his, frightened for her", "images/cg/ep2/d28_d3_josh_paura.webp")
            s "On Friday somebody left an envelope on my keyboard. About the story. «Four lines were more than enough.»"
            c "What? Somebody... at the paper? Sara. That's a threat. That's an actual threat."
            if fatto("ep2_d26_busta_detta_barbara"):
                s "Barbara knows. She was... very good about it, actually."
            if fatto("inchiesta_abbandonata"):
                s "I've dropped it. It's over."
                c "Good. Good. Then it's over."
                n "He says it twice, as if the second time locks the door."
            else:
                s "I haven't decided what to do."
                c "Please let it go. Please. It's one story. I'm not... I can't tell you what to do. I'm asking."
                n "Sara doesn't promise. He notices that she doesn't, and he doesn't ask again."
                $ segna("ep2_d28_josh_chiede_smettere")
        "Say nothing.":
            $ segna("ep2_d28_busta_taciuta")
            s "Good day. Penelope Quill's back."
            c "Who?"
            s "Long story. Thank you for the tea."
            sp "Not today. Today is a nice day. I want one nice day."
    $ via_cg()
    return


## --- Tardo pomeriggio · intimità (decisioni 29/11; Jody 03/12) ------------------------------------
## In tutti i rami Josh non raggiunge l'erezione; il motivo dipende dal biglietto (paura per lei)
## o dalla riunione del 22 con Daniel (F2: Josh non dice che lo affronterà).
## Parti esplicite in LM Studio: docs/nsfw/brief/d28_josh.md e d28_sara_sola.md.
## Rassicurarlo (Josh 30) Josh +3 · disappunto Josh −3, Corruption +1.
## Poi Sara da sola: a chi pensa (Josh, nessuno, un nome scritto): +5 a quella persona.

default ep2_d28_motivo_josh = "daniel"

label ep2_d28_intimita:
    $ vai("camera", "The bedroom — Sunday, 6 p.m.")
    $ musica("casa")
    ## Una sola E1 per tutte le fasce, già senza abito (Jody 04/12).
    $ cg("Late afternoon light in the bedroom: Sara in her underwear on top of Josh on the bed, both laughing into a kiss, his glasses on the bedside table", "images/cg/ep2/d28_e1_inizio.webp")
    n "It starts the way the nice ones start: a joke about Penelope Quill, a kiss that was meant to be short, the Sunday dress in a heap on the floor, his glasses on the bedside table."
    n "The light is orange and low. Sara is smiling into his mouth."
    $ via_cg()
    call scena_nsfw("d28_josh")
    $ via_cg()
    $ cg("Josh sitting on the edge of the bed with his back to Sara, head down, his hand over his eyes; Sara behind him among the sheets", "images/cg/ep2/d28_e3_bordo_letto.webp")
    c "Sorry. Sorry. I don't know what's... It's not you. God, it's not you."
    if ep2_d28_motivo_josh == "busta":
        c "I keep seeing that envelope. On your keyboard. Somebody standing at your desk. I can't get it out of my head."
    else:
        if fatto("ep2_d22_consola_josh"):
            c "You were so good about it on Monday. I just can't stop hearing them laugh."
        else:
            c "It's that stupid meeting. The dragons. I can't stop hearing them laugh."
        c "Every time I close my eyes he's doing the voice."
    menu:
        sp "He's waiting for me to say something. Anything."
        "Reassure him." (josh=30):
            $ segna("ep2_d28_intimita", "rassicura")
            $ interest("josh", 3, "Sara made it not matter.")
            $ cg("Sara kneeling behind Josh on the bed with her arms round his shoulders and her cheek against his, smiling, his hand on her wrist", "images/cg/ep2/d28_e4_rassicura.webp")
            s "Hey. Hey. It doesn't matter. It really doesn't. Look at me."
            s "I had a lovely time. I'm having a lovely time. Go and make me something terrible to eat."
            n "He laughs, a small one, and leans back into her."
        "Let him see you're disappointed.":
            $ segna("ep2_d28_intimita", "delusa")
            $ interest("josh", -3, "Sara didn't hide it.")
            $ corruption(1, "Sara let him see she was disappointed.")
            $ cg("Sara sitting up against the headboard with the sheet pulled to her chest, looking at the ceiling, Josh pulling his shirt on at the foot of the bed", "images/cg/ep2/d28_e4_delusa.webp")
            s "It's fine."
            n "It's the way she says it. They both hear it."
            c "I'll... I'll start dinner."
            if ep2_d28_motivo_josh == "daniel" and valore_interest("daniel") >= 25:
                sp "Every time he closes his eyes, Daniel is there. Funny. Every time I close mine, so is he."
    $ via_cg()
    n "[nome_compagno] goes to the kitchen. She hears the tap, a pan, the radio coming on low."
    n "Sara stays where she is. The light has gone from orange to blue. She's still warm, and nothing has finished."
    call ep2_d28_sola
    return


## --- Sara da sola · a chi pensa (Jody 03/12) ------------------------------------------------------
## [nome_compagno], nessuno in particolare, oppure un nome scritto con la tastiera.
## Riconosciuti nome e cognome (senza soprannomi) dei nove percorsi visibili: +5, anche Barbara non
## stagista e i percorsi chiusi; Hugo +5 nascosto, senza riferimenti al percorso segreto; personaggi
## noti senza percorso: solo il volto. Nome sconosciuto: la domanda si ripete.
## Volti: CG già esistenti (Jody 03/12), da ritagliare in primo piano con le inquadrature.

default ep2_d28_nome_test = ""

init python:
    ## chiave -> (chiave Interest o None, CG del volto)
    D28_VOLTI = {
        "josh": ("josh", "images/cg/ep2/d23_g2_josh.webp"),
        "simon": ("simon", "images/cg/ep1/d2_14_simon_sorride.webp"),
        "jacob": ("ex", "images/cg/ep2/d19_23_jacob.webp"),
        "darius": ("amico", "images/cg/ep2/d14_09_caffe_darius.webp"),
        "daniel": ("daniel", "images/cg/ep1/d13_10c_daniel_pp.webp"),
        "joanie": ("amica", "images/cg/ep1/d2_15_joanie_sussurra.webp"),
        "magnus": ("editore", "images/cg/ep1/d13_08_magnus.webp"),
        "howard": ("howard", "images/cg/ep2/howard_aiuto_normale.webp"),
        "barbara": ("capa", "images/cg/ep1/d1_04c_barbara_ride.webp"),
        "hugo": ("hugo", "images/cg/ep2/d26_g1_hugo.webp"),
        "roberta": (None, "images/cg/ep1/d1_05b_roberta_sguardo.webp"),
        "jessica": (None, "images/cg/ep1/d1_06c_jessica_sognante.webp"),
        "mark": (None, "images/cg/ep2/d16_03_arrivo_mark.webp"),
        "samantha": (None, "images/cg/ep2/d14_02_tavola.webp"),
        "sally": (None, "images/cg/ep2/d14_06_cucina.webp"),
        "andrew": (None, "images/cg/ep2/d14_02_tavola.webp"),
        "tess": (None, "images/cg/ep2/d27_c1_tess.webp"),
        "emma": (None, "images/cg/ep1/d3_18_emma.webp"),
        "dawn": (None, "images/cg/ep2/d22_b2_dawn_arriva.webp"),
    }
    ## Nomi e cognomi canonici (vademecum). «Barnett» e «Collins» sono condivisi: non bastano da soli.
    D28_NOMI = {
        "josh": "josh", "simon": "simon", "piacentini": "simon", "jacob": "jacob", "trevor": "jacob",
        "darius": "darius", "zedman": "darius", "daniel": "daniel", "blake": "daniel",
        "joanie": "joanie", "o'naughfrey": "joanie", "onaughfrey": "joanie",
        "magnus": "magnus", "larssen": "magnus", "howard": "howard", "white": "howard",
        "barbara": "barbara", "dupont": "barbara", "hugo": "hugo",
        "roberta": "roberta", "newton": "roberta", "jessica": "jessica", "hummels": "jessica",
        "mark": "mark", "andersson": "mark", "samantha": "samantha", "green": "samantha",
        "sally": "sally", "spencer": "sally", "andrew": "andrew", "tess": "tess",
        "emma": "emma", "dona": "emma", "dawn": "dawn",
    }

    def ep2_d28_riconosci(testo):
        """Chiave di D28_VOLTI per il nome scritto, oppure None se non è un personaggio noto."""
        import re
        t = (testo or "").strip().lower().replace("’", "'")
        if not t:
            return None
        if t == store.nome_compagno.strip().lower():
            return "josh"
        trovati = set()
        for parola in re.findall(r"[a-z']+", t):
            parola = parola.strip("'")
            if parola == store.nome_compagno.strip().lower():
                trovati.add("josh")
            elif parola in D28_NOMI:
                trovati.add(D28_NOMI[parola])
        return trovati.pop() if len(trovati) == 1 else None

    def ep2_d28_pensa_a(chiave):
        """+5 a chi Sara pensa (Jody 03/12). Hugo nascosto; personaggi senza percorso: niente."""
        k = D28_VOLTI[chiave][0]
        if k is None:
            return
        if k == "hugo":
            store.interest_hugo += 5
        elif k == "josh":
            interest("josh", 5, "Sara thought of him.")
        else:
            p = percorso(k)
            if p.chiuso:
                p.interest = _limita(p.interest + 5)
                _annuncia("Interest " + nome_interest(k), 5, COLORI.get(k, "#ffffff"), "Sara thought of them.")
            else:
                interest(k, 5, "Sara thought of them.")

    def ep2_d28_volto(chiave):
        """Il volto pensato: la CG dedicata d28_volto_<chiave> se esiste (Jody 06/12),
        altrimenti la CG riusata di D28_VOLTI."""
        dedicato = "images/cg/ep2/d28_volto_%s.webp" % chiave
        return dedicato if renpy.loadable(dedicato) else D28_VOLTI[chiave][1]

    def ep2_d28_alterna(volto):
        """Montaggio sempre più veloce: Sara e il volto pensato, fino al punto."""
        sara = "images/cg/ep2/d28_f2_sara_sola.webp"
        tempi = (2.4, 2.0, 1.6, 1.3, 1.0, 0.8, 0.6, 0.45, 0.35, 0.25, 0.2, 0.15)
        for i, t in enumerate(tempi):
            img = sara if (volto is None or i % 2 == 0) else volto
            renpy.hide_screen("segnaposto_cg")
            if renpy.loadable(img):
                renpy.show("cg_corrente", what=Transform(img, fit="cover", xysize=(config.screen_width, config.screen_height)))
                renpy.with_statement(Dissolve(min(0.3, t / 2.0)))
            else:
                renpy.hide("cg_corrente")
                renpy.show_screen("segnaposto_cg", descrizione=("Sara alone (explicit)" if img == sara else "Face: " + img))
            renpy.pause(t, hard=True)

label ep2_d28_sola:
    $ cg("Sara alone on the bed in the blue evening light, the sheet tangled, eyes half closed, a slow private smile", "images/cg/ep2/d28_f1_sola.webp")
    $ _pensa = None
    while _pensa is None:
        menu:
            sp "Who am I thinking about?"
            "[nome_compagno].":
                $ _pensa = "josh"
            "No one in particular.":
                $ _pensa = "nessuno"
            "Someone else...":
                if renpy.is_in_test():
                    $ _scritto = ep2_d28_nome_test
                else:
                    $ _scritto = renpy.input("Who is she thinking about?", length=30)
                $ _pensa = ep2_d28_riconosci(_scritto)
                if _pensa is None:
                    sp "No... not them. Who, then?"
    $ segna("ep2_d28_pensa", _pensa)
    $ via_cg()
    call scena_nsfw("d28_sara_sola")
    if _pensa != "nessuno":
        $ ep2_d28_pensa_a(_pensa)
    $ ep2_d28_alterna(None if _pensa == "nessuno" else ep2_d28_volto(_pensa))
    ## Il culmine (Jody 04/12): CG di Sara che gode e il gemito, poi il «dopo».
    $ renpy.hide_screen("segnaposto_cg")
    $ suono("gemito_sara")
    $ cg("Sara at the peak: back arched off the sheets, head thrown back, eyes shut, mouth open in a cry that is half a laugh", "images/cg/ep2/d28_f2b_culmine.webp")
    $ renpy.pause(3.0, hard=True)
    $ via_cg()
    $ cg("Sara lying back on the pillows afterwards, flushed, laughing softly to herself, one arm over her eyes", "images/cg/ep2/d28_f3_dopo.webp")
    n "Afterwards she lies there laughing at nothing, very quietly, with her arm over her eyes, until the smell of onions comes under the door."
    $ via_cg()
    return


## --- Sera · cena e il film del primo appuntamento (decisioni 29/11; Jody 03/12) ------------------
## Niente mercoledì 24 a cena (confronto al 42). Il film recupera la sorpresa di Josh (Nuovo 9).

label ep2_d28_cena:
    $ vai("casa", "Home — Sunday, 8 p.m.")
    $ musica("casa")
    $ cg("Sara and Josh at the kitchen table on Sunday evening, simple pasta, the radio on low, talking easily", "images/cg/ep2/d28_g1_cena.webp")
    n "Pasta with whatever was left, the radio on low. They talk about Penelope Quill and the Hendersons' spaniel and whether Andrew has ever won an argument in his life."
    if fatto("ep2_d28_intimita") == "delusa":
        n "Neither of them mentions the bedroom. It sits at the table with them for a while, and then, somewhere around the second glass, it gets up and leaves."
    else:
        n "Neither of them mentions the bedroom. There's nothing to mention."
    $ via_cg()
    $ cg("Sara and Josh on the sofa under a blanket in the dark, the TV light on their faces, Josh glancing sideways at her to see if she recognises the film", "images/cg/ep2/d28_g2_film.webp")
    n "Afterwards he puts a film on without asking her what she wants to watch, which he never does, and sits back watching her instead of the screen."
    n "It takes her four minutes. Then she sits up."
    s "This is... this is the one. From our first date. You found it."
    c "It took me three weeks. It's not on anything. I had to buy it. Like an animal."
    if fatto("ep2_d27_josh_non_come_prima"):
        sp "It's the same film. It's not the same us."
        n "She leans against him anyway. It's warm, and it's Sunday, and some things are allowed to be both."
    else:
        $ cg("Sara curled up against Josh on the sofa, his chin on her head, both watching the old film, smiling", "images/cg/ep2/d28_g3_abbraccio.webp")
        n "She curls into him so far that he has to move the bowl of popcorn to the other side."
    n "She falls asleep twice before the end and pretends she didn't."
    $ via_cg()
    return


## --- Notte · Sara si addormenta (Jody 03/12: ultima scena, poi il montaggio) ----------------------

label ep2_d28_letto:
    $ vai("camera", "Home — Sunday night")
    $ musica("notte")
    $ cg("Sara in bed in the dark, falling asleep on her side, Josh already asleep beside her, the curtains slightly open", "images/cg/ep2/d28_h1_dorme.webp")
    ## N-228: gli orecchini sono già la notte del 27; qui Josh si addormenta sul film.
    n "[nome_compagno] falls asleep halfway through telling her the best line of the film, and finishes it in a mumble."
    n "Sara lies on her side and listens to the building settle. Somewhere a pipe knocks. Somewhere a door closes."
    sp "A nice day. One whole nice day."
    n "She closes her eyes."
    $ via_cg()
    return


## --- Epilogo dell'Episodio 2 · montaggio e monitor (decisioni 28-29/11; Jody 03/12) --------------
## Canzone con testo `chiusura_ep2` (docs/prompt-audio.md), che continua sul video del monitor.
## Ordine: Magnus per primo, poi Jacob, Darius, Daniel (il piano non si sente), Roberta, Joanie e
## Simon; nero; video del monitor in diretta. Nessuna battuta a schermo, nessun teaser.
## Non mostrare chi guarda il monitor. Howard non compare (non si rivela).

screen salta_epilogo_ep2():
    zorder 70
    textbutton "Skip epilogue":
        xalign 0.98 ypos 30
        padding (24, 12)
        background Solid("#00000080")
        hover_background Solid("#000000d0")
        text_size 26
        text_color "#d9c8d0"
        text_hover_color "#ffffff"
        action Jump("ep2_d28_montaggio_fine")

init python:
    ## Secondo del brano a cui deve partire il nero prima del video: 151,5 s di canzone,
    ## 2,5 s di nero e il video di 15 s, così la canzone finisce verso il 13° secondo del video.
    D28_CANZONE_VIDEO = 136.0

    def ep2_d28_attendi_canzone():
        pos = renpy.music.get_pos("music")
        if pos is not None and pos < D28_CANZONE_VIDEO:
            renpy.pause(min(D28_CANZONE_VIDEO - pos, 20.0), hard=True)

    def ep2_d28_riallinea_canzone():
        pos = renpy.music.get_pos("music")
        if pos is None or pos < D28_CANZONE_VIDEO - 6.0:
            musica("chiusura_ep2", dissolvenza=1.0, loop=False, da=D28_CANZONE_VIDEO)

label ep2_d28_montaggio:
    $ luogo_corrente = ""
    scene bg nero with fade
    ## «Episode II» (Mureka, 2:31, Jody 03/12): suona una volta sola e deve finire durante il video
    ## del monitor (15 s). I quadri durano in tutto ~132 s; ep2_d28_attendi_canzone corregge lo scarto.
    $ musica("chiusura_ep2", loop=False)
    call inizio_retroscena
    show screen salta_epilogo_ep2
    if renpy.is_in_test() and not test_guarda_epilogo:
        jump ep2_d28_montaggio_fine
    $ quadro("Magnus alone in his dim study at night, standing very still in front of a wall of blurred black-and-white photographs, looking at it with an almost predatory stare", "images/cg/ep2/d28_m1_magnus_parete.webp", "destra", 22.0)
    $ renpy.pause(22.0, hard=True)
    $ quadro("Close-up: among blurred black-and-white photographs, the only sharp one in colour is Sara's, circled in red marker", "images/cg/ep2/d28_m2_foto_cerchiata.webp", "sinistra", 14.0)
    $ renpy.pause(14.0, hard=True)
    $ quadro("Jacob driving alone at night, city lights sliding over his face through the windscreen", "images/cg/ep2/d28_m3_jacob_guida.webp", "destra", 21.0)
    $ renpy.pause(21.0, hard=True)
    $ quadro("Darius at home in an armchair under a reading lamp, reading a paperback, The Quiet Room, a mug beside him", "images/cg/ep2/d28_m4_darius_legge.webp", "sinistra", 21.0)
    $ renpy.pause(21.0, hard=True)
    $ quadro("Daniel alone in his villa at night playing the grand piano with virtuosity and abandon, eyes closed, sleeves rolled up", "images/cg/ep2/d28_m5_daniel_piano.webp", "destra", 12.0)
    $ renpy.pause(12.0, hard=True)
    $ quadro("Roberta at night in her bedroom, serenely unbuckling a leather collar from her neck and laying it on the bedside table, reaching for the lamp", "images/cg/ep2/d28_m6_roberta_collare.webp", "sinistra", 21.0)
    $ renpy.pause(21.0, hard=True)
    $ quadro("Joanie and Simon together in the empty gym after hours, an intimate moment under a single light", "images/cg/ep2/d28_m7_joanie_simon.webp", "destra", 21.0)
    $ renpy.pause(21.0, hard=True)
    $ ep2_d28_attendi_canzone()
    hide screen salta_epilogo_ep2
    call fine_retroscena

label ep2_d28_montaggio_fine:
    hide screen salta_epilogo_ep2
    if in_retroscena:
        call fine_retroscena
    ## Con «Skip epilogue» la canzone salta al suo finale, così chiude comunque sul video.
    $ ep2_d28_riallinea_canzone()
    $ via_cg()
    scene bg nero with fade
    $ renpy.pause(1.5, hard=True)
    ## Il video del monitor (Jody 03/12): Sara addormentata nella sua camera, ripresa in diretta
    ## dall'angolo alto; nessuna traccia di chi guarda. La canzone continua fino al nero.
    if renpy.loadable("images/video/ep2/d28_monitor_live.webm"):
        $ filmato("images/video/ep2/d28_monitor_live.webm", stop_music=False)
    else:
        $ cg("A dark room; the only light is a monitor showing a grainy live feed from a high corner of Sara's bedroom: Sara asleep in her bed, breathing, turning in her sleep", "images/video/ep2/d28_monitor_live.webm")
        $ renpy.pause(15.0, hard=True)
        $ via_cg()
    scene bg nero
    $ musica(None, dissolvenza=4.0)
    $ renpy.pause(4.0, hard=True)
    return
