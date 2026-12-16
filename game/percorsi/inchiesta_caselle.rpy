## Inchiesta · progressione a caselle (Jody, 28/11/2026). Scene riusabili, senza data.
## Ogni sessione offre la pista della casella corrente e due piste secondarie.
## Le secondarie già offerte restano fino al consumo; quelle nuove coprono solo i posti liberi.
## Il 23 conserva le scene originali e condivide i flag di avanzamento e consumo.

define mendicante = Character("Old man", color="#a89f8c")
define cronista = Character("Reporter", color="#9fb0a8")

default inchiesta_secondarie_offerte = None

init python:
    def inchiesta_risolutiva():
        """La label dell'azione che fa avanzare di una casella, oppure None."""
        if not fatto("ep2_d23_nadia_luogo_ritrovamento"):
            return "inchiesta_archivio"
        if not fatto("inchiesta_altra_vittima"):
            return "inchiesta_lampione"
        if not fatto("inchiesta_vecchio_caso"):
            return "inchiesta_vecchio_caso"
        if store.giorno >= 26 and not fatto("inchiesta_dawn_cliente"):
            return "inchiesta_dawn"
        if store.giorno >= 29 and not fatto("inchiesta_hotel_gaston"):
            return "inchiesta_helga"
        if store.giorno >= 30 and not fatto("inchiesta_albergo_dettaglio"):
            return "inchiesta_albergo"
        if store.giorno >= 31 and not fatto("inchiesta_enoteca_fermata"):
            return "inchiesta_enoteca"
        if store.giorno >= 32 and not fatto("inchiesta_ricevimento_foto"):
            return "inchiesta_ricevimento_foto"
        ## Ponte del 33 (Jody, 11/12) verso il segretario del circolo del 36.
        if store.giorno >= 33 and not fatto("inchiesta_registro_ospiti"):
            return "inchiesta_registro"
        ## Giorno 36 (Jody, 11/12 e 14/12): il segretario del circolo. N-D36-3: c'è solo il lunedì
        ## («He's only in on Mondays», «It's Monday.»); gli altri giorni nessuna risolutiva.
        if store.giorno >= 36 and (store.giorno - 1) % 7 == 0 and not fatto("inchiesta_segretario_magnus"):
            return "inchiesta_segretario"
        ## Giorno 37 (Jody, 11/12 e 15/12): il fotografo della redazione e lo scatto inedito.
        if store.giorno >= 37 and fatto("inchiesta_segretario_magnus") and not fatto("inchiesta_fotografo_magnus"):
            return "inchiesta_fotografo_gaston"
        ## Giorno 38 (Jody, 16/12): Dawn e il cerchio nero, anche senza il fotografo del 37.
        if store.giorno >= 38 and fatto("inchiesta_dawn_cliente") and not fatto("inchiesta_dawn_cerchio"):
            return "inchiesta_dawn_cerchio"
        return None

    def inchiesta_attiva():
        """Accettata il 22 e non abbandonata dopo la busta del 26."""
        return bool(fatto("ep2_d22_inchiesta_accettata")) and not fatto("inchiesta_abbandonata")

    def inchiesta_secondarie_disponibili():
        """Piste non consumate, distinte per tipo, con i prerequisiti attuali."""
        parziali = []
        infruttuose = []
        if not fatto("ep2_d23_nadia_versione_ufficiale"):
            parziali.append("inchiesta_commissariato")
        if not fatto("ep2_d23_nadia_supermercato") and fatto("ep2_d22_targa"):
            infruttuose.append("inchiesta_supermercato")
        if not fatto("inchiesta_cronista"):
            parziali.append("inchiesta_cronista")
        if store.giorno >= 25:
            if not fatto("inchiesta_roberta"):
                parziali.append("inchiesta_roberta")
            if fatto("inchiesta_altra_vittima") and not fatto("inchiesta_lampione_vuoto"):
                infruttuose.append("inchiesta_lampione_vuoto")
            if not fatto("inchiesta_foto_archivio"):
                infruttuose.append("inchiesta_foto_archivio")
        if store.giorno >= 26 and fatto("inchiesta_vecchio_caso") and not fatto("inchiesta_fotografo_auto"):
            parziali.append("inchiesta_fotografo_auto")
        if store.giorno >= 26 and not fatto("inchiesta_bar") and fatto("inchiesta_lampione_visto"):
            infruttuose.append("inchiesta_bar")
        if (store.giorno >= 29 and store.inchiesta_secondarie_offerte is not None
                and fatto("ep2_d22_targa") and not fatto("inchiesta_taxi")):
            infruttuose.insert(0, "inchiesta_taxi")
        ## Giorno 30 (Jody, 03/12): infruttuosa a qualunque casella; entra solo in un posto libero.
        if store.giorno >= 30 and not fatto("inchiesta_altro_quotidiano"):
            infruttuose.append("inchiesta_altro_quotidiano")
        ## Giorno 31 (Jody, 04/12 e 09/12): la segnalazione anonima sul litigio di Nadia.
        if store.giorno >= 31 and not fatto("inchiesta_biglietto_anonimo"):
            infruttuose.append("inchiesta_biglietto_anonimo")
        ## Giorno 32 (Jody, 10/12): il cambio di appartamento di Nadia.
        if store.giorno >= 32 and not fatto("inchiesta_appartamento"):
            infruttuose.append("inchiesta_appartamento")
        ## Giorno 36 (Jody, 11/12): il viaggio di Nadia, era una visita alla sorella.
        ## N-D36-2: «A woman moving out…» presuppone il trasloco scoperto con l'appartamento.
        if store.giorno >= 36 and fatto("inchiesta_appartamento") and not fatto("inchiesta_viaggio_nadia"):
            infruttuose.append("inchiesta_viaggio")
        ## Giorno 37 (Jody, 11/12 e 15/12): la somma di Nadia, raccontata da Dawn; era un prestito restituito.
        if store.giorno >= 37 and fatto("inchiesta_dawn_cliente") and not fatto("inchiesta_prestito_nadia"):
            infruttuose.append("inchiesta_prestito")
        ## Giorno 38 (Jody, 16/12): chi porta i fiori al lampione, e la serratura cambiata.
        if store.giorno >= 38 and fatto("inchiesta_lampione_visto") and not fatto("inchiesta_fiori_lampione"):
            infruttuose.append("inchiesta_fiori")
        if store.giorno >= 38 and fatto("inchiesta_appartamento") and not fatto("inchiesta_serratura_nadia"):
            infruttuose.append("inchiesta_serratura")
        return parziali, infruttuose

    def inchiesta_secondarie(durante_sessione=False):
        parziali, infruttuose = inchiesta_secondarie_disponibili()
        disponibili = parziali + infruttuose
        # Nei salvataggi precedenti si ricostruiscono le alternative dai flag.
        offerte = [p for p in store.inchiesta_secondarie_offerte or () if p in disponibili]
        if len(offerte) < 2 and "inchiesta_taxi" in infruttuose and "inchiesta_taxi" not in offerte:
            offerte.append("inchiesta_taxi")
        # Prima di riempire il secondo posto si preferisce l'altro tipo di pista.
        for gruppo in (parziali, infruttuose):
            if len(offerte) < 2 and gruppo and not any(p in gruppo for p in offerte):
                offerte.append(gruppo[0])
        offerte.extend(p for p in disponibili if p not in offerte)
        offerte = offerte[:2]
        if durante_sessione:
            store.inchiesta_secondarie_offerte = tuple(offerte)
        return offerte

    def inchiesta_azioni(durante_sessione=False):
        risolutiva = inchiesta_risolutiva()
        return ([risolutiva] if risolutiva else []) + inchiesta_secondarie(durante_sessione)


## La sessione di una giornata lavorativa: tre azioni, poi Confidence +1.
label inchiesta_sessione:
    $ _inchiesta_azioni = inchiesta_azioni(durante_sessione=True)
    if not _inchiesta_azioni:
        return
    menu:
        sp "I've got time for one thing today. What can I actually check?"
        "Trace the newspaper brief in the archive." if "inchiesta_archivio" in _inchiesta_azioni:
            call inchiesta_archivio
        "Go to the place where she was found." if "inchiesta_lampione" in _inchiesta_azioni:
            call inchiesta_lampione
        "Look for the other woman in the archive." if "inchiesta_vecchio_caso" in _inchiesta_azioni:
            call inchiesta_vecchio_caso
        "Ask at the police station." if "inchiesta_commissariato" in _inchiesta_azioni:
            call inchiesta_commissariato
        "Try the supermarket on the receipt." if "inchiesta_supermercato" in _inchiesta_azioni:
            call inchiesta_supermercato
        "Call the reporter who wrote the brief." if "inchiesta_cronista" in _inchiesta_azioni:
            call inchiesta_cronista
        "Ask Roberta. She's been here longer." if "inchiesta_roberta" in _inchiesta_azioni:
            call inchiesta_roberta
        "Go back to the corner and look for Len." if "inchiesta_lampione_vuoto" in _inchiesta_azioni:
            call inchiesta_lampione_vuoto
        "Ask the photo desk for pictures of that corner." if "inchiesta_foto_archivio" in _inchiesta_azioni:
            call inchiesta_foto_archivio
        "Find Dawn and ask about the other woman." if "inchiesta_dawn" in _inchiesta_azioni:
            call inchiesta_dawn
        "Ask the photographer about the other woman." if "inchiesta_fotografo_auto" in _inchiesta_azioni:
            call inchiesta_fotografo_auto
        "Try the café across from the lamppost." if "inchiesta_bar" in _inchiesta_azioni:
            call inchiesta_bar
        "Meet the woman Dawn knows." if "inchiesta_helga" in _inchiesta_azioni:
            call inchiesta_helga
        "Call the taxi company." if "inchiesta_taxi" in _inchiesta_azioni:
            call inchiesta_taxi
        "Show the old photo at the Hotel Gaston." if "inchiesta_albergo" in _inchiesta_azioni:
            call inchiesta_albergo
        "Check the other paper's archive." if "inchiesta_altro_quotidiano" in _inchiesta_azioni:
            call inchiesta_altro_quotidiano
        "Call the wine merchant about the bottle." if "inchiesta_enoteca" in _inchiesta_azioni:
            call inchiesta_enoteca
        "Follow up the anonymous note." if "inchiesta_biglietto_anonimo" in _inchiesta_azioni:
            call inchiesta_biglietto_anonimo
        "Look for the rowing club in the photo archive." if "inchiesta_ricevimento_foto" in _inchiesta_azioni:
            call inchiesta_ricevimento_foto
        "Count the faces in the photograph." if "inchiesta_registro" in _inchiesta_azioni:
            call inchiesta_registro
        "Ask the classifieds desk about Nadia." if "inchiesta_appartamento" in _inchiesta_azioni:
            call inchiesta_appartamento
        "Ring the rowing club. It's Monday." if "inchiesta_segretario" in _inchiesta_azioni:
            call inchiesta_segretario
        "Ring the coach companies about Nadia." if "inchiesta_viaggio" in _inchiesta_azioni:
            call inchiesta_viaggio
        "Find out who shot the Gaston dinner." if "inchiesta_fotografo_gaston" in _inchiesta_azioni:
            call inchiesta_fotografo_gaston
        "Ask Dawn about Nadia and money." if "inchiesta_prestito" in _inchiesta_azioni:
            call inchiesta_prestito
        "Ask Dawn about the men." if "inchiesta_dawn_cerchio" in _inchiesta_azioni:
            call inchiesta_dawn_cerchio
        "Find out who brings the flowers." if "inchiesta_fiori" in _inchiesta_azioni:
            call inchiesta_fiori
        "Ring the locksmith about Nadia's door." if "inchiesta_serratura" in _inchiesta_azioni:
            call inchiesta_serratura
    $ confidence(1, "Sara followed a lead on her own.")
    return


## --- Archivio: indirizzo del ritrovamento (risolutiva, casella 1) ----------------------------
label inchiesta_archivio:
    $ vai("redazione", "The newspaper archive")
    $ musica("inchiesta")
    $ cg("Sara's hands sorting a press clipping and its source sheet under a desk lamp, address out of focus", "images/cg/ep2/d23_b2_archivio.webp")
    $ suono("d23_pagina_bozze")
    n "Page nineteen. Under the weather. Four lines in a typeface that gets smaller the longer she looks at it."
    sp "There's no name on the page. Look for the words they did print."
    n "She finds the source sheet behind the proofs for that edition. The wording is almost identical, down to the woman's age."
    $ via_cg()
    $ cg("Close-up of Sara's pencil stopping beneath the line omitted from the newspaper brief", "images/cg/ep2/d23_b5_riga_omessa.webp")
    n "One line didn't make the paper. It gives the address where the body was found."
    sp "That's somewhere I could go."
    $ segna("ep2_d23_nadia_luogo_ritrovamento")
    $ via_cg()
    return


## --- Luogo del ritrovamento: i fiori e il mendicante (risolutiva, casella 2) -----------------
## Ascoltarlo apre la casella del vecchio caso (inchiesta_altra_vittima). Ignorarlo non fa avanzare.
label inchiesta_lampione:
    $ vai("strada", "The corner where she was found")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("A lamppost on a quiet street corner with a bunch of dried flowers tied to it with string, a small unsigned card tucked in; Sara's hand not quite touching it", "images/cg/ep2/d24_c1_lampione.webp")
    if fatto("inchiesta_lampione_visto"):
        n "The flowers are still on the lamppost. Someone has added a second bunch, still in its cellophane."
    else:
        n "Dried flowers on a lamppost, tied with string. A card with no name."
        sp "Somebody still comes here."
    $ segna("inchiesta_lampione_visto")
    $ via_cg()
    $ cg("An old man of about 60 in an oversized coat, a small scruffy dog on a string lead, shuffling up to Sara by the lamppost with a hopeful, toothy smile", "images/cg/ep2/inchiesta_mendicante_01.webp")
    mendicante "Spare a minute, love? Not money. Just a minute. You've got a face for good news."
    n "The dog sits on Sara's foot as if it had been arranged in advance."
    menu:
        sp "He's harmless. Probably. The dog definitely is."
        "Sit down and listen to him.":
            call inchiesta_mendicante_ascolta
        "Smile and walk on.":
            s "Sorry. I'm in a bit of a hurry."
            mendicante "Course you are. Everyone's in a hurry on this corner."
            n "The dog gets off her foot with great dignity. Sara feels like she's failed a test she didn't know she was sitting."
    $ via_cg()
    return

label inchiesta_mendicante_ascolta:
    $ via_cg()
    $ barbara_cg_turno("Sara sitting on a low wall beside the old man, scratching the little dog's ears while he talks with big gestures; the lamppost with the flowers behind them", "images/cg/ep2/inchiesta_mendicante_02.webp")
    n "His name is Len. The dog is called Duchess, though she's had to be talked into it."
    mendicante "Tea's gone up again. Did you know that? Twenty pence a cup at the station. Daylight robbery."
    n "Sara learns about the station tea, the pigeons that know him by name, a council worker with a squeaky trolley who never says hello. Duchess falls asleep across her shoes."
    s "Who brings the flowers?"
    mendicante "Couldn't say. Different hands. Funny spot to leave flowers, mind."
    mendicante "Second girl they found here, you know. Years back. Before the new lamps."
    n "He says it like the price of tea. Sara's hand stops on the dog's ear."
    s "Another woman? Here?"
    mendicante "Right here. Same corner. Nobody remembers anything round here, love. That's what corners are for."
    $ segna("inchiesta_altra_vittima")
    return


## --- Commissariato: comunicato ufficiale (parziale) ------------------------------------------
label inchiesta_commissariato:
    $ vai("commissariato", "Police station — Press desk")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("Wide view of the police station waiting room, with Sara standing at the press counter in her closed coat", "images/cg/ep2/d23_b3_commissariato.webp")
    s "I'm checking a short item we ran. Nadia Reyes, twenty-six. What did you release when the case was closed?"
    $ via_cg()
    $ barbara_cg_turno("Close view of Sara asking about Nadia at the press counter, with the clerk's hands and the sheet visible below the glass", "images/cg/ep2/d23_b3b_commissariato_vicino.webp")
    n "The clerk asks for the spelling. Sara gives it twice. Behind the glass, a printer pulls in a sheet of paper and waits."
    $ via_cg()
    $ cg("Reverse angle on the press officer behind the counter, with only Sara's notebook in the foreground", "images/cg/ep2/d23_b6_addetto.webp")
    "Press officer" "This is the statement we issued at the time. You can take a copy."
    s "Was there a follow-up?"
    "Press officer" "That's the release I have for you."
    $ via_cg()
    $ cg("Close-up of the freshly printed statement by the printer tray, Sara's hand reaching for the sheet", "images/cg/ep2/d23_b7_comunicato.webp")
    n "Sara puts the statement in her notebook. It gives her a version she can check against the letter."
    $ segna("ep2_d23_nadia_versione_ufficiale")
    $ via_cg()
    return


## --- Supermercato: niente di utile (infruttuosa) ---------------------------------------------
label inchiesta_supermercato:
    $ vai("negozio", "The supermarket")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("Sara's hand with the printed face of a supermarket receipt at the customer-service counter, the pencilled reverse hidden", "images/cg/ep2/d23_b4_supermercato.webp")
    s "Do you remember a big dark car outside? It might have stopped by the corner."
    "Shop assistant" "The corner by the deliveries?"
    s "I don't know. I was hoping you might."
    "Shop assistant" "Sorry, love. I'm looking at the tills most of the day."
    n "The assistant goes back to a roll of returns stickers. Sara folds the receipt along its old crease."
    $ segna("ep2_d23_nadia_supermercato")
    $ via_cg()
    return


## --- Cronista al telefono (parziale, approvato 28/11) ----------------------------------------
label inchiesta_cronista:
    $ vai("redazione", "The newsroom — On the phone")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone to her ear, the old newspaper brief open in front of her, pencil poised over her notebook", "images/cg/ep2/inchiesta_cronista.webp")
    n "The brief has initials at the bottom. It takes three transfers and a woman in accounts to turn them into a phone number."
    cronista "Reyes. Yeah. I remember the four lines. I remember thinking they were the shortest four lines I'd ever been asked to write."
    s "Asked by whom?"
    cronista "The desk. The desk asks everything. There was a line about the address and somebody wanted it gone. Space, they said."
    s "Who wanted it gone?"
    cronista "Love, I wrote nine stories that week. The police wrapped it up fast, that much I remember. Faster than I'd have liked."
    n "He wishes her luck in the voice people use for things they don't expect to go anywhere. Sara writes {i}fast{/i} and underlines it twice."
    $ segna("inchiesta_cronista")
    $ via_cg()
    return


## --- Archivio: il vecchio caso (risolutiva, casella 3, dal 25) --------------------------------
## Falsa pista del serial killer (Jody, 28/11): non esiste. Nome e data della donna restano aperti.
label inchiesta_vecchio_caso:
    $ vai("redazione", "The newspaper archive")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at the archive table under the desk lamp, a stack of old bound editions open in front of her, running her pencil down the index by street name", "images/cg/ep2/d25_b1_vecchio_caso.webp")
    $ suono("d23_pagina_bozze")
    n "The index doesn't go by names. It goes by streets. Sara starts from the corner and works backwards, year by year."
    n "Pigeons. A burst water main. A bus shelter, twice."
    $ via_cg()
    $ cg("Close-up of a yellowed newspaper clipping in an old typeface, a short paragraph circled lightly in pencil, the woman's name not visible", "images/cg/ep2/d25_b2_ritaglio.webp")
    n "Then: a short paragraph, smaller than Nadia's. A woman in her twenties, found at first light on the same corner. Known to police for soliciting. Inquiries continuing."
    n "Three weeks later, one line further down another page. No arrests. Nothing after that."
    sp "Same corner. Same kind of life. And then nobody wrote another word."
    $ via_cg()
    $ barbara_cg_turno("Sara sitting back from the archive table, the clipping and her notebook side by side, the lamp light on her face as she thinks", "images/cg/ep2/d25_b3_ipotesi.webp")
    sp "Two women, years apart, left in the same place. Somebody who does it more than once?"
    n "She writes the word down, looks at it, and draws a box around it so it can't get any bigger."
    $ segna("inchiesta_vecchio_caso")
    $ via_cg()
    return


## --- Roberta (parziale, dal 25) --------------------------------------------------------------
label inchiesta_roberta:
    $ vai("redazione", "The newsroom — Roberta's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Roberta at her desk with a mug, frowning as she tries to remember, Sara perched on the corner of the desk with her notebook", "images/cg/ep2/d25_b4_roberta.webp")
    s "You were here before me. Do you remember anything like the Reyes story? Before?"
    ro "Like it how?"
    s "A woman. Four lines. Nobody following it up."
    ro "There was another girl, years ago. I think. Or I'm mixing it up with something else. They all blur, the small ones."
    s "Where? When?"
    ro "Couldn't tell you. Sorry. I was doing the weddings page. Everything else was somebody else's."
    n "Sara writes {i}another girl?{/i} with the question mark. It's the only part of the sentence she's sure of."
    $ segna("inchiesta_roberta")
    $ via_cg()
    return


## --- Lampione vuoto (infruttuosa, dal 25, solo dopo il mendicante) -----------------------------
label inchiesta_lampione_vuoto:
    $ vai("strada", "The corner where she was found")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("The same lamppost with the dried flowers, the low wall empty, a chipped dog bowl with a little water left in it at the foot of the wall", "images/cg/ep2/d25_b5_lampione_vuoto.webp")
    n "The wall is empty. No Len. No Duchess. Just her bowl, with a little rainwater in it."
    sp "He'll be at the station, complaining about the tea."
    n "Sara waits ten minutes anyway. A man walks past with a squeaky trolley and doesn't say hello."
    $ segna("inchiesta_lampione_vuoto")
    $ via_cg()
    return


## --- Foto d'archivio (infruttuosa, dal 25) ----------------------------------------------------
label inchiesta_foto_archivio:
    $ vai("redazione", "The newsroom — Photo desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("A cluttered photo desk with contact sheets and a light box, a weary photographer shaking his head at Sara over a drawer of negatives", "images/cg/ep2/d25_b6_foto.webp")
    "Photographer" "That corner? Nobody's ever sent me there. Nothing happens on that corner."
    s "Something did."
    "Photographer" "Not anything they paid me to shoot."
    n "He lets her look through the drawer anyway. Shop openings, a council meeting, a dog show. Nothing with a lamppost in it."
    $ segna("inchiesta_foto_archivio")
    $ via_cg()
    return


## --- Dawn: la prima vittima e il cliente facoltoso (risolutiva, casella 4, dal 26) ----------------
## Registro 28/11: Dawn aveva sentito parlare dell'altra donna, non sapeva il luogo né aveva collegato
## le morti; teme un serial killer; la prima vittima aveva lasciato la strada per un cliente ricco.
## Dawn non sa chi fosse. Niente detective, agenda o mandante; Magnus non si nomina.
## Ricontatto (Jody, 02/12): ramo fiducia del 22 → biglietto nella porta del giornale «for the third
## bench», risposta in giornata; ramo fatti → Sara la ritrova alla terza panchina del fiume.
label inchiesta_dawn:
    $ ambiente(None)
    $ musica("inchiesta")
    if fatto("ep2_d22_dawn_fiducia"):
        $ vai("redazione", "The newspaper's side door — Morning")
        $ cg("Sara slipping a small sealed envelope marked «for the third bench» through the letterbox of the newspaper's side door", "images/cg/ep2/d26_h1_biglietto.webp")
        n "It isn't Saturday. Sara writes {i}for the third bench{/i} on an envelope anyway and pushes it through the side door, the way Dawn told her to."
        n "At ten past twelve there's a second envelope on the mat. Inside, in pencil: {i}One o'clock. Don't be early.{/i}"
        $ via_cg()
    $ vai("fiume", "The river path — 1:10 p.m.")
    $ cg("The river path at midday, Dawn in her hooded rain jacket at the far end of the third bench, sunglasses on, Sara sitting at the other end with her coat buttoned", "images/cg/ep2/d26_h2_dawn_panchina.webp")
    if fatto("ep2_d22_dawn_fiducia"):
        if giorno == 26:
            dawn "It's Friday. I said Saturday."
        else:
            dawn "I said Saturday."
        s "I know. It couldn't wait."
    else:
        n "Third bench past the boathouse. The man with the bread bag is there again. At twenty past one, so is Dawn."
        dawn "You came back. People don't, usually."
    s "Years ago, another woman was found on that same corner. Someone like Nadia. Did you know?"
    n "Dawn's thumb stops on her nail."
    dawn "I heard about a girl. Before my time. The older ones talked about her. I never knew where they found her."
    dawn "The same corner?"
    s "The same corner."
    $ cg("Dawn with her sunglasses pushed up, frightened, gripping her paper cup with both hands, Sara turned towards her on the bench", "images/cg/ep2/d26_h3_dawn_paura.webp")
    dawn "Then it's somebody. Somebody who does it, and waits, and does it again."
    dawn "It could be me next. It could be any of us, and nobody would write five lines."
    n "She's quiet for a long time. A jogger goes past. When she speaks again, it's lower."
    dawn "There's one thing they always said about her. She'd stopped. Just before. Stopped working the street."
    dawn "She'd found a client. One client. Rich, they said. He paid her so well she didn't need anyone else."
    dawn "The girls were jealous. They used to say she'd won the lottery."
    s "Who was he?"
    dawn "Nobody knew. That was the point of him."
    sp "A man rich enough to buy a woman off the street. And then she ends up on the same corner as Nadia."
    $ segna("inchiesta_dawn_cliente")
    $ via_cg()
    return


label inchiesta_helga:
    $ vai("fiume", "The river path — Helga")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("Daylight by the river. Wide shot of Sara in her work clothes and Helga, an older woman in street clothes, sitting on the same bench with space between them", "images/cg/ep3/d29_d1_incontro_helga.webp")
    n "Dawn puts Sara in touch with Helga. She'd known the woman from the old case well enough to remember what she drank when she could afford it."
    s "Dawn said she'd stopped taking clients on the street."
    $ via_cg()
    $ cg("Close three-quarter view of Helga as she recalls the hotel, with the river out of focus behind her and Sara's shoulder at the edge of frame", "images/cg/ep3/d29_d2_helga_ricorda.webp")
    "Helga" "For a while, yes. He always wanted to see her at the same hotel. The Gaston."
    s "The Hotel Gaston?"
    "Helga" "That's what she told me. I'd walk past it and wonder how much a room cost."
    s "Did she ever tell you his name?"
    "Helga" "No. I never saw him either."
    $ via_cg()
    $ cg("Detail of Sara's notebook on her knee, her pen just finishing the hotel name, the handwritten line seen at an angle and out of focus", "images/cg/ep3/d29_d3_nome_hotel.webp")
    n "Sara writes down the name of the hotel. She has somewhere to ask now."
    $ segna("inchiesta_hotel_gaston")
    $ via_cg()
    return


label inchiesta_taxi:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ cg("Daylight in the newsroom. Medium shot of Sara in office clothes at her desk on the phone, the folded supermarket receipt open beside her notebook", "images/cg/ep3/d29_e1_telefonata_taxi.webp")
    n "Sara reads the half plate to a dispatcher at the local taxi company. She describes the dark car and gives the street."
    "Dispatcher" "Doesn't ring a bell. Nobody here recognises it."
    $ via_cg()
    $ cg("Close-up from above the same desk: Sara folds the receipt again on its old crease as she ends the call", "images/cg/ep3/d29_e2_richiude_scontrino.webp")
    n "Sara thanks him, puts the phone down and folds the receipt again."
    $ segna("inchiesta_taxi")
    $ via_cg()
    return


## --- Hotel Gaston (risolutiva, dal 30, dopo Helga) · scheda del giorno 30 ----------------------
## La receptionist non la riconosce; un dipendente di lunga data ricorda che la donna saliva da un
## ospite senza mai essere registrata, e un particolare del cliente (Jody, 08/12): la stessa annata
## ordinata per nome e le mance in contanti piegate in quattro. Nessun nome, nessun volto.
label inchiesta_albergo:
    $ vai("albergo", "The Hotel Gaston — Lobby")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("Daylight in a grand old hotel lobby. Medium shot across the marble reception desk: Sara in her work clothes slides an old photograph towards a young receptionist in a dark uniform", "images/cg/ep3/d30_d1_reception.webp")
    n "The photo comes from the paper's own files: the picture of the woman that never ran beside the old paragraph. Sara puts it on the marble."
    "Receptionist" "I'm sorry. I've been here two years. I wouldn't know her."
    n "Behind the desk, an older man in a porter's waistcoat has stopped sorting the post."
    $ via_cg()
    $ cg("Close three-quarter view of the grey-haired porter at the end of the reception desk, holding the old photograph near the lamp and remembering", "images/cg/ep3/d30_d2_portiere.webp")
    "Porter" "I know her. Not her name. She came in by the side door, always the same evenings."
    "Porter" "She was never on the register. She went up to see somebody who was staying here."
    s "Do you remember who?"
    "Porter" "No. Names weren't my job. But I remember the room service."
    "Porter" "Same bottle every time. He asked for the year by name, as if we might bring the wrong one. And he tipped in cash, folded in four. Never handed it over flat."
    $ via_cg()
    $ cg("Detail of Sara's notebook on the reception counter, her pen underlining a short line of handwriting, the old photograph half under the page; the writing out of focus", "images/cg/ep3/d30_d3_appunti.webp")
    n "Sara writes it all down: the side door, the register, the bottle, the folded notes."
    sp "A man who orders the year by name and folds his money in four. That's not a face. But it's a habit."
    $ segna("inchiesta_albergo_dettaglio")
    $ via_cg()
    return


## --- Archivio di un altro quotidiano (infruttuosa, dal 30, a qualunque casella) -------------------
label inchiesta_altro_quotidiano:
    $ vai("redazione", "The other paper's archive")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("A cramped newspaper archive in another building. Sara at a reading table with a bound volume open, a bored archivist at the counter behind her", "images/cg/ep3/d30_e1_altro_archivio.webp")
    n "The other paper had more pages and more reporters. Sara hoped it might also have had more questions about Nadia."
    n "It ran the police statement word for word, under a smaller headline."
    $ via_cg()
    $ cg("Close-up of Sara's finger at the end of a short printed column in an old bound edition, the text out of focus", "images/cg/ep3/d30_e2_comunicato.webp")
    sp "The same five lines. They didn't even change the full stops."
    n "She thanks the archivist and goes back out into the light."
    $ segna("inchiesta_altro_quotidiano")
    $ via_cg()
    return


## --- Il fotografo e l'auto (parziale, dal 26, dopo il vecchio caso) -------------------------------
label inchiesta_fotografo_auto:
    $ vai("redazione", "The newsroom — Photo desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ cg("The weary photographer at his light box, rubbing his chin as he tries to remember, Sara holding up the old clipping", "images/cg/ep2/d26_h4_fotografo.webp")
    s "Years ago. A woman found on that corner. Do you remember anything about her? Anything at all?"
    "Photographer" "Not her. I remember a car. A girl who used to get into a car that was far too good for that street."
    s "What car? Whose?"
    "Photographer" "Big. Dark. Clean. That's all I've got. I noticed it because nothing on that street was ever clean."
    n "Sara writes {i}car — too good for the street{/i}. It could be anyone's. It could be nothing."
    $ segna("inchiesta_fotografo_auto")
    $ via_cg()
    return


## --- Il caffè di fronte al lampione (infruttuosa, dal 26) -----------------------------------------
label inchiesta_bar:
    $ vai("strada", "The café across from the corner")
    $ ambiente("caffe")
    $ musica("inchiesta")
    $ cg("A small shabby café across the street from the lamppost with the dried flowers, the owner behind the counter turning his back on Sara as she shows her press card", "images/cg/ep2/d26_h5_bar.webp")
    s "I'm from the paper. I wanted to ask about the corner over the road."
    "Café owner" "Paper. No. I don't talk to the paper."
    s "I'm not writing about you. I just want to know if you ever saw—"
    "Café owner" "I see coffee. I see cups. Tea's one-twenty if you want one."
    n "Sara buys a tea she doesn't want and drinks it by the window. The lamppost and its flowers look back at her across the road."
    $ segna("inchiesta_bar")
    $ via_cg()
    $ ambiente(None)
    return


## --- L'enoteca (risolutiva, dal 31, dopo l'albergo) · scheda del giorno 31 ------------------------
## Ponte dalla bottiglia (Jody, 09/12; sostituisce l'autista del 04/12): l'annata non era nella carta
## dell'albergo, la portava sempre la stessa enoteca. Una consegna mensile al circolo di canottaggio
## sul fiume, lo stesso del 22. Nessun nome, nessun volto, nessun poliziotto.
label inchiesta_enoteca:
    $ vai("redazione", "The newsroom — Wednesday morning")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ cg("The newsroom in the morning: Sara at her desk with the phone to her ear and the notebook open at the hotel notes, a wine list printed from the internet beside it", "images/cg/ep3/d31_d1_telefonata.webp")
    n "The Hotel Gaston's wine list is on its website. Sara reads it twice. The year the porter remembered isn't on it."
    sp "So the hotel didn't have it. Somebody brought it in."
    n "There are only two merchants in town old enough to stock that year. The first has never heard of it. The second goes quiet in a way that sounds like yes."
    s "It's for a present. Someone told me the Gaston used to get it from you."
    "Wine merchant" "Used to, for a gentleman staying there. We don't do the hotel any more."
    "Wine merchant" "We still deliver it, mind. Once a month. Same year, same case."
    $ via_cg()
    $ cg("Close detail of Sara's pen writing a short address line in her notebook under the hotel notes, the phone cord across the page; the writing out of focus", "images/cg/ep3/d31_d2_indirizzo.webp")
    s "Could I send mine to the same place? Then I'd be sure it gets there right."
    "Wine merchant" "Oh, it'd get there. It goes to the rowing club. The boathouse on the river, the first of the month."
    n "Sara thanks him and asks about wrapping paper, because that's what someone buying a present would do."
    n "Then she puts the phone down and looks at what she's written."
    if fatto("ep2_d22_inchiesta_accettata"):
        sp "The boathouse. The third bench is right past it. I sat there waiting for a stranger."
    sp "A rowing club. Nothing to do with a hotel. Nothing to do with that corner. That's exactly why it matters."
    $ segna("inchiesta_enoteca_fermata")
    $ via_cg()
    return


## --- Il biglietto anonimo (infruttuosa, dal 31) ----------------------------------------------------
## Un uomo avrebbe litigato con Nadia prima della morte; la fioraia conferma, ma era un debito con un
## ex cliente. Nessun avanzamento.
label inchiesta_biglietto_anonimo:
    $ vai("strada", "The flower stall opposite the station")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("A small folded note in Sara's pigeonhole at the newsroom, typed, three short lines out of focus; Sara's hand taking it out", "images/cg/ep3/d31_e1_biglietto.webp")
    n "Three typed lines in her pigeonhole. No name. A man shouted at Nadia by the flower stall opposite the station, a Tuesday, a week before."
    $ via_cg()
    $ cg("A flower stall opposite a railway station in daylight: an older florist in an apron wrapping tulips, Sara in front of the buckets with her notebook", "images/cg/ep3/d31_e2_fioraia.webp")
    "Florist" "Nadia? Yes. I remember. He was shouting about money."
    "Florist" "She owed him, he said. From before. When she used to see him."
    s "Did you know him?"
    "Florist" "He buys carnations for his mother. Every Sunday. He cried when I told him what happened to her."
    n "Sara finds him easily: a man with a carpet shop and a mother in a care home. He was in another city the week Nadia died. He has the hotel bill."
    sp "An argument about money. A sad man with a receipt. Nothing."
    $ segna("inchiesta_biglietto_anonimo")
    $ via_cg()
    return


## --- La cena del circolo all'Hotel Gaston (risolutiva, dal 32, dopo l'enoteca) · scheda del giorno 32 -------
## Sara riconosce la prima vittima sullo sfondo e ricava una lista di invitati; l'uomo non si identifica,
## nessun nome e nessuna accusa.
label inchiesta_ricevimento_foto:
    $ vai("redazione", "The newspaper's photo archive")
    $ ambiente(None)
    $ musica("inchiesta")
    ## N-D36-6: il 33 e il 36 Sara è in camicetta chiara e pantaloni grigi (variante da generare).
    if giorno in (33, 36):
        $ barbara_cg_turno("Sara in a pale blouse and grey trousers at the archive table under a desk lamp, a dozen glossy prints of a formal dinner spread out in front of her, an older portrait of a young woman beside them", "images/cg/ep3/d32_c1_archivio_foto_grigio.webp")
    else:
        $ barbara_cg_turno("Sara in a cream blouse and jeans at the archive table under a desk lamp, a dozen glossy prints of a formal dinner spread out in front of her, an older portrait of a young woman beside them", "images/cg/ep3/d32_c1_archivio_foto.webp")
    n "The rowing club has a page about its own history. Regattas, cups, a flood. And every spring, for years, a members' dinner."
    n "The dinner was never at the boathouse. It was at the Hotel Gaston."
    sp "There you are. The river and the hotel. Somebody belonged to both."
    n "The paper covered it once. One photograph printed, eleven left in the folder. Sara spreads them out under the lamp and puts the picture she showed the porter next to them."
    $ via_cg()
    $ cg("The ninth photograph: a candlelit dinner in a hotel ballroom, men in dinner jackets, one standing with a glass, his face turned away; at the edge by the service door a young woman in a dress that looks borrowed", "images/cg/ep3/d32_c2_nona_foto.webp")
    n "The ninth one. Dinner jackets, candles, a man making a toast. And at the edge, by the service door, a young woman in a borrowed-looking dress."
    sp "It's her."
    n "The caption has forty-one names in it. Hers isn't one of them."
    n "Sara copies out all forty-one. Some of them have streets."
    sp "One of these men knew who she was. And nobody told the photographer."
    $ segna("inchiesta_ricevimento_foto")
    $ via_cg()
    return


## --- L'appartamento di Nadia (infruttuosa, dal 32, a qualunque casella) ---------------------------------------
label inchiesta_appartamento:
    $ vai("redazione", "The newspaper — Classifieds desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    ## N-D36-6: il 33 e il 36 Sara è in camicetta chiara e pantaloni grigi (variante da generare).
    if giorno in (33, 36):
        $ barbara_cg_turno("The classifieds counter on the ground floor of the newspaper: a clerk turning a ledger of old ads towards Sara, who is in a pale blouse and grey trousers with her notebook open", "images/cg/ep3/d32_c3_annunci_grigio.webp")
    else:
        $ barbara_cg_turno("The classifieds counter on the ground floor of the newspaper: a clerk turning a ledger of old ads towards Sara, who is in a cream blouse and jeans with her notebook open", "images/cg/ep3/d32_c3_annunci.webp")
    "Classifieds clerk" "Your Nadia? She had an ad with us. Two weeks running. «Room wanted, good light.»"
    sp "She was leaving. Who was she running from? Or who was paying?"
    n "The letting agent remembers her. He remembers all six of them."
    "Letting agent" "The landlord sold up. The whole building had to be out by the end of the month. I felt bad about it. I sent flowers."
    s "So she wasn't running from anybody."
    "Letting agent" "Only the plumbing."
    n "Sara thanks him. She draws a line through it, and then, because it was hers, she leaves the words {i}good light{/i} where they are."
    $ segna("inchiesta_appartamento")
    $ via_cg()
    return


## --- Il registro degli ospiti (risolutiva, dal 33, dopo la foto) · scheda del giorno 33 ---------------------
## Ponte verso il 36: la didascalia nominava solo i soci; gli ospiti firmavano un registro, tenuto dal
## segretario del circolo. Nessun nome, nessuna accusa.
label inchiesta_registro:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone to her ear, a glossy black-and-white print of a formal dinner under a magnifying glass in front of her, a handwritten list of names beside it", "images/cg/ep3/d33_a1_registro.webp")
    n "Sara counts the faces again. Then she counts the names."
    sp "Forty-one names. Fifty-two people. And that's without the waiters."
    n "She starts ringing. The sixth number belongs to a member's widow, who picks up as if she'd been sitting beside the phone since spring."
    "Widow" "The dinner! Harold wore the same jacket eleven years running. They buried him in it."
    s "There are people in the photograph who aren't in the caption."
    "Widow" "Well, no. The paper printed the members. One didn't name the guests."
    s "Why not?"
    "Widow" "Some of them were wives, dear. And some of them weren't."
    n "Sara looks at the girl by the service door, in her borrowed dress."
    s "So nobody knows who they were."
    "Widow" "Oh, somebody does. Guests signed the book, and so did whoever brought them. The club secretary keeps it. He's only in on Mondays. He was born forty, that man, and he's stuck to it."
    sp "I copied out forty-one names. I've been reading the wrong list."
    $ segna("inchiesta_registro_ospiti")
    $ via_cg()
    return


## --- Il segretario del circolo (risolutiva, dal 36, dopo il registro) · scheda del giorno 36 ------------------
## Indizio vero, lettura aperta: Magnus andava a ogni cena e firmava sempre per un ospite senza nome.
## Nessun nome della ragazza, nessuna accusa (Jody, 14/12: «and guest» approvato).
label inchiesta_segretario:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone to her ear and her notebook open, a column of names each followed by «and guest» in her handwriting, her pen stopped on the page", "images/cg/ep3/d36_b1_segretario.webp")
    n "The rowing club answers on the ninth ring. The voice is exactly as old as the widow promised."
    "Club secretary" "The guest book. Yes. We don't lend it out."
    s "I don't need to borrow it. I only need you to read me one dinner."
    "Club secretary" "Which year?"
    n "She tells him. There's a long pause with pages in it. She can hear him licking his thumb."
    "Club secretary" "Spring dinner, Hotel Gaston. Who are you after?"
    s "A young woman. Dark hair. Somebody would have brought her."
    "Club secretary" "They were all brought by somebody, Miss Collins. That was rather the point of them."
    n "He reads her a column of signatures. Most of them are a member's name and then, in the same hand, {i}and guest{/i}."
    "Club secretary" "Larssen. And guest. Larssen again, the year before. Mr Larssen never missed one. Always signed somebody in. Never wrote down who."
    n "Sara's pen stops where it is."
    ## La scena non ha data: «last night» solo il giorno dopo il ricevimento.
    if giorno == 36:
        sp "Magnus. I was standing in his hall last night with a glass of his champagne."
    else:
        sp "Magnus. I've stood in his hall with a glass of his champagne in my hand."
    s "Magnus Larssen?"
    "Club secretary" "Is there another one? He's a life member. He paid for the roof."
    n "She thanks him. She puts the phone down very gently, as though it might go off."
    if fatto("ep3_d35_spilla_domanda"):
        sp "«I give one to friends who stay.» And here he is, signing in a guest nobody's allowed to name."
    sp "He went to every dinner. That's all it says. Lots of men went to every dinner."
    sp "It's just that he's the first name on any list that I've actually met."
    $ segna("inchiesta_segretario_magnus")
    $ via_cg()
    return


## --- Il viaggio di Nadia (infruttuosa, dal 36, a qualunque casella) · scheda del giorno 36 --------------------
label inchiesta_viaggio:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone to her ear, reading a booking note aloud from her notebook with a small, rueful smile, a coach timetable open on the screen", "images/cg/ep3/d36_b2_corriera.webp")
    n "A woman moving out might have been moving away. Sara rings round the coach companies with Nadia's name, and on the third call a girl in a booking office finds it."
    "Booking clerk" "Here. A return. The Friday after. Paid cash, the week before."
    sp "The Friday after. She was getting out. Somebody had frightened her, and she was getting out."
    "Booking clerk" "There's a note on it. «Sister meeting her off the coach. Bringing a cake, so a seat with a table, please.»"
    n "Sara reads it back to herself twice. A cake. A table."
    sp "She wasn't running away. She was going to see her sister, and she was worried about a cake."
    n "She draws the line through it more slowly than the others."
    $ segna("inchiesta_viaggio_nadia")
    $ via_cg()
    return


## --- Il fotografo del Gaston (risolutiva, dal 37, dopo il segretario) · scheda del giorno 37 ------------------
## Il fotografo del banco foto (piste del 25 e del 26). Indizio vero, lettura sbagliata: Magnus c'era e la
## conosceva. Il nome di Rachel non si dice mai: per Sara è ancora «the girl».
label inchiesta_fotografo_gaston:
    $ vai("redazione", "The newsroom — Photo desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("The newspaper's photo desk: the weary photographer holding an old shoebox labelled «GASTON / ROWING / SPRING» in biro, contact sheets spread on the glowing light box; Sara bent over them with a loupe to her eye", "images/cg/ep3/d37_b1_provini.webp")
    n "The back of the printed photograph has a stamp on it, faded to violet. The paper's own stamp, and under it two initials in biro."
    sp "Our paper. Our photographer. Seven years ago he was standing in that ballroom, and I never thought to ask."
    if fatto("inchiesta_foto_archivio") or fatto("inchiesta_fotografo_auto"):
        n "The photo desk is where it always is. So is he, at the light box, as if he'd never left it."
        "Photographer" "You again. You've got the face of somebody who wants a drawer opening."
    else:
        n "The photo desk is a light box, a kettle and a man who looks as if he's been developing the same afternoon since the nineties."
        "Photographer" "If it's a picture byline you want, they've misspelt me since the day I started."
    s "The rowing club dinner. Hotel Gaston, seven years ago. You took it."
    n "He looks at the violet stamp for a long time. Then he laughs, once, through his nose."
    "Photographer" "Dinner jackets and a band. They printed one. They always print one."
    s "There were eleven more in the folder."
    "Photographer" "There were forty more in my bag. The paper keeps what it pays for. I keep the rest. Nobody's ever asked."
    n "He goes into the cupboard behind him and comes out with a shoebox. On the lid, in the same biro: {i}GASTON / ROWING / SPRING{/i}."
    n "Contact sheets. Rows of little rooms, each one the size of a stamp. He hands her the loupe without being asked."
    n "Toasts. Hands. A waiter's back. And then, three frames from the end of a roll, a corridor by the service door."
    $ via_cg()
    $ cg("A black-and-white photograph, enlarged: a hotel service corridor seven years ago, a young woman with dark hair in a borrowed-looking evening dress up on her toes, talking close to a tall man of about sixty-four with silver hair in a dinner jacket, who holds her by the wrist, not roughly", "images/cg/ep3/d37_b2_fotogramma.webp")
    n "The girl in the borrowed dress. She's talking, close, up on her toes, to a man with silver hair. He has hold of her wrist. Not hard. The way you'd hold something you'd paid for."
    if giorno == 37:
        n "Seven years younger, he's still unmistakable. Sara stood in his hall on Sunday night."
    else:
        n "Seven years younger, he's still unmistakable. Sara has stood in his hall."
    sp "Magnus."
    if fatto("ep3_d35_spilla_domanda"):
        sp "«I give one to friends who stay.» And here's one of his friends, in a corridor, with his hand round her wrist."
    "Photographer" "Somebody you know?"
    s "Somebody everyone knows."
    "Photographer" "Then you didn't get it from me."
    n "He lets her take the frame away in an envelope. She carries it back to her desk flat on both hands, like something that might spill."
    sp "He signed her in. He never wrote down who she was. And here he is, holding on to her."
    sp "It doesn't prove anything. It's just that everything keeps pointing the same way, and I keep letting it."
    $ segna("inchiesta_fotografo_magnus")
    $ via_cg()
    return


## --- Il denaro di Nadia (infruttuosa, dal 37, dopo Dawn) · scheda del giorno 37 ------------------------------
## L'amica che restituisce il prestito è una collega del salone, senza cognome (Jody, 15/12).
label inchiesta_prestito:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone pressed to her ear, the hum of a public phone box almost audible, her notebook open on a single underlined word: «paid»", "images/cg/ep3/d37_b3_dawn.webp")
    n "Sara writes {i}for the third bench{/i} on an envelope again. This time Dawn rings her instead, from a phone box, which is somehow worse."
    s "In the last few weeks. Did Nadia have money? More than usual?"
    dawn "...How do you know that?"
    s "I don't. I'm asking."
    dawn "An envelope. Fat one. She showed me in the loo at the café, like a kid with a frog. She wouldn't say where from."
    sp "A fat envelope, and nobody's allowed to know where from."
    n "Sara has the word {i}paid{/i} written down before she's thought it."
    dawn "I asked around, after. You want to know what it was?"
    dawn "Lou. From the salon. Nadia lent her the deposit for a flat last year, and Lou paid her back, all at once, in cash, crying."
    dawn "That's all it was. A girl paying back a friend."
    n "Sara crosses it out. She keeps the frog."
    $ segna("inchiesta_prestito_nadia")
    $ via_cg()
    return


## --- Dawn e il cerchio nero (risolutiva, dal 38, dopo il cliente) · parti comuni del giorno 38, §2.1 -----------
## Non richiede il fotografo. Dawn cita orecchio e caviglia, mai il polso: Sara non collega Greene, il giocatore sì.
label inchiesta_dawn_cerchio:
    $ vai("fiume", "The river path — 9:40 a.m.")
    $ ambiente("fiume")
    $ musica("inchiesta")
    $ cg("Grey morning light on the river path: Dawn on the third bench in her hooded rain jacket with last night's make-up, a paper cup in both hands; Sara beside her in her buttoned coat, a closed notebook in her lap", "images/cg/ep3/d38_b2_dawn.webp")
    if fatto("inchiesta_prestito_nadia"):
        dawn "Twice in a week. People will think we're friends."
    else:
        dawn "It's morning. I don't do mornings. I'm still on last night."
    s "You told me about the client. I never asked you about the others. The ones who take the money."
    n "Dawn looks at the river for a bit."
    dawn "They're nobody. That's the thing. This one's got a car wash. That one's got a kid at my sister's school. You'd stand behind them in a queue."
    s "Do they know each other?"
    dawn "No. Different streets. They'd cross the road. I used to think they didn't."
    s "Used to?"
    dawn "Give us your pen."
    n "She doesn't take the notebook. She pulls her sleeve up and draws on her own arm: a circle, no bigger than a shirt button. Then she fills it in, very neatly, the way Nadia must have shown her."
    $ via_cg()
    $ cg("Close-up of Dawn's bare forearm in grey morning light, her sleeve pulled up: a small circle drawn in biro, no bigger than a shirt button, filled in solid black; the tip of Sara's pen just lifting away", "images/cg/ep3/d38_b3_cerchio.webp")
    dawn "That. Just that. One had it behind his ear. I thought it was a mole. Then there's another one, other side of town, and he's got it on his ankle. Same size. Same black."
    s "How many?"
    dawn "Four that I've seen. And I don't look at them more than I have to."
    sp "A gang? A prison thing? It's so small. If you wanted to frighten people, you'd make it bigger."
    s "Did you ever ask what it was?"
    dawn "Once. He was drunk, he was being nice. I said, what's that, then, did your pen leak?"
    dawn "He stopped being nice."
    n "She licks her thumb and rubs at the circle. It smudges. It doesn't come off."
    dawn "Great. Now I've got one."
    n "Neither of them laughs. She pulls her sleeve down over it, and goes home to bed."
    sp "It isn't for frightening people. It's so they can find each other."
    n "In the notebook she writes: {i}A small black circle. Four men who don't know each other. Dawn says they'd cross the road.{/i}"
    $ segna("inchiesta_dawn_cerchio")
    $ via_cg()
    $ ambiente(None)
    return


## --- Chi porta i fiori (infruttuosa, dal 38, dopo il lampione) · §2.2 ------------------------------------------------
label inchiesta_fiori:
    $ vai("strada", "The lamppost — Mid-morning")
    $ ambiente(None)
    $ musica("inchiesta")
    $ cg("A street corner in the morning: a woman in cleaning overalls tying fresh flowers to a lamppost, pulling the knot of string tight with her teeth, scissors in her pocket; Sara watching from a café doorway across the road", "images/cg/ep3/d38_b4_fiori.webp")
    n "There's a café doorway with a good view of the lamppost. Sara stands in it for an hour and ten minutes with a coffee going cold."
    sp "Somebody comes back. Somebody can't keep away. Guilty people bring flowers. I've read that."
    n "At twenty to eleven a woman in cleaning overalls crosses the road, takes a pair of scissors out of her pocket, and cuts the old string."
    s "Excuse me. Did you know her?"
    "Cleaner" "Nadia? She did my nails for my daughter's wedding. Wouldn't take a penny."
    s "So it's you. Every week."
    "Cleaner" "Me? No, love. I'm only this week."
    n "She takes a piece of paper out of her overalls. It's the back of a bus timetable. Eleven names in eleven different handwritings, and a tick by every one."
    "Cleaner" "There's a rota. The chemist does holidays."
    sp "Eleven people. I was looking for one who couldn't sleep."
    n "Sara holds the flowers while she ties the knot. She crosses it out in the notebook. Then she writes down all eleven names, because somebody ought to."
    $ segna("inchiesta_fiori_lampione")
    $ via_cg()
    return


## --- La serratura cambiata (infruttuosa, dal 38, dopo l'appartamento) · §2.3 ------------------------------------------
label inchiesta_serratura:
    $ vai("redazione", "The newsroom — At Sara's desk")
    $ ambiente("redazione")
    $ musica("inchiesta")
    $ barbara_cg_turno("Sara at her newsroom desk with the phone against her ear, starting to smile in spite of herself; on the open notebook in front of her a small drawing of a key", "images/cg/ep3/d38_b5_serratura.webp")
    n "The letting agent rings back on his own. He's been clearing out the file, and he's found a bill he never sent on. A new lock, for Nadia's door. It's dated five days before she died."
    sp "Five days. You don't change a lock unless you know who's got the key."
    n "The locksmith answers from inside somebody's cupboard."
    "Locksmith" "Nadia, Nadia. The nails! Yeah. I remember her. Half a key."
    s "Half a key?"
    "Locksmith" "Snapped off in the door. She'd tried to get it out herself with tweezers and nail glue. She'd glued the {i}tweezers{/i} in. I've still got it here. I show it to the apprentices."
    s "She didn't seem frightened?"
    "Locksmith" "She was crying with laughing, love. We both were. She made me a tea."
    n "Sara thanks him. She draws a line through {i}who had the key?{/i}"
    sp "Five days before. She was standing on a landing, laughing, with tweezers stuck in her door. I'm glad I know that. It isn't any use at all, and I'm so glad."
    $ segna("inchiesta_serratura_nadia")
    $ via_cg()
    return
