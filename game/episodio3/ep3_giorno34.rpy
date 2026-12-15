## Sabato 34 · «Dress Rehearsal». Scheda: docs/narrative/giorno34-scheda-2026-12-12.md (Q&A e battute, Jody 12/12/2026).
## Shopping con Joanie e scelta dell'abito del gala (abito_gala), Howard sul pianerottolo (prossimo gradino o
## step 8 dell'abito, percorsi/howard_abito.rpy), Darius nel pomeriggio, reading in libreria con Josh, telefono.
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini. Dalla console: jump debug_d34


label ep3_d34:
    $ episodio = 3
    call nuovo_giorno(34, "Dress Rehearsal")
    $ fascia_corrente = FASCE.index("mattina")
    call ep3_d34_telefonata
    call ep3_d34_boutique

    $ fascia_corrente = FASCE.index("lavoro")   ## fascia diurna: il sabato non si lavora
    call ep3_d34_howard
    call ep3_d34_casa
    call ep3_d34_darius

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d34_reading

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d34_notte
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · la telefonata ---------------------------------------------------------------------------------------
## Con Corruption strettamente > 50 chiama Sara; con 50 o meno chiama Joanie. La soglia è letta qui una volta sola.

label ep3_d34_telefonata:
    $ vai("casa", "Home — Saturday, 9 a.m.")
    $ musica("casa")
    $ _d34_chiama_sara = sara_corruption > 50
    $ segna("ep3_d34_chiama_sara" if _d34_chiama_sara else "ep3_d34_chiama_joanie")
    $ cg("The kitchen on Saturday morning: Sara in a soft jumper and jeans by the window with her phone to her ear; behind her Josh in his grey sweatshirt at the hob, whistling", "images/cg/ep3/d34_a1_telefono.webp")
    ## N-237: il 33 mattina Josh non fischiettava; canticchiava la sera, solo dopo Joanie.
    if fatto("ep3_d33_joanie_josh"):
        n "Saturday. [nome_compagno] is in the kitchen whistling something he doesn't know the end of. He was humming it last night, too."
    else:
        n "Saturday. [nome_compagno] is in the kitchen whistling something he doesn't know the end of."
    if _d34_chiama_sara:
        n "Sara has the phone in her hand before she's decided to call. She decides on the second ring."
        s "I need a dress. For tomorrow. And I need somebody who'll tell me the truth about it."
        ch "Finally."
        s "Finally what?"
        ch "Finally you've asked me for something I'm actually good at. Ten thirty. Wear shoes you can take off quickly."
    else:
        ch "I've got nothing to wear and I've decided it's your problem."
        s "I've got a party tomorrow. Magnus's. I was going to wear the green one again."
        ch "Again? Sara. Then it's both our problems. Ten thirty, by the arcade."
    $ via_cg()
    return


## --- Mattina · la boutique ---------------------------------------------------------------------------------------
## Il messaggio del 33 solo con paul_abilitato (nessun indizio su Paul). La foto solo se Joanie sa del bacio.
## Abito nero Corruption +1; azzurro nessun effetto.

label ep3_d34_boutique:
    $ vai("negozio", "A boutique by the arcade — 10:30 a.m.")
    $ ambiente(None)
    $ musica("aperitivo")
    $ cg("An elegant little boutique with no prices in the window: Joanie and Sara in her coat in front of two long gowns hanging side by side, one pale powder blue, one black; a sleek shop assistant holding them out", "images/cg/ep3/d34_b1_boutique.webp")
    n "The shop has no prices in the window, which Joanie says is the first good sign."
    n "The assistant looks at Sara, then looks again a little lower, and then goes and fetches two dresses without being asked."
    if fatto("paul_abilitato"):
        s "Last night. «I did it.» Did what?"
        ch "I said don't ask."
        s "You put a kiss after «don't ask». What am I supposed to do with that?"
        ch "You're supposed to stop asking. Hold this."
        n "She hands Sara a bag, a scarf and a coffee, and disappears into a changing room to try on something she has no intention of buying."
        sp "She's never changed the subject that fast. Not even when she's lying."
    $ via_cg()

    $ cg("A boutique changing room: Sara in a pale powder-blue floor-length gown with a modest square neckline and ruffled bell sleeves, looking at herself in the tall mirror; Joanie behind her with her head on one side", "images/cg/ep3/d34_b2_azzurro.webp")
    n "Two dresses on two hooks. One is the colour of a winter sky. The other one is black and mostly isn't there."
    n "The blue one fits as if somebody had measured her and been polite about it."
    ch "It's lovely. You look like the nicest person in the room."
    s "Is that bad?"
    ch "It's not bad. It's a choice."
    $ via_cg()

    $ cg("A boutique changing room: Sara three-quarters to the tall mirror in a long, body-hugging black jersey gown with a high halter neck, bare shoulders and open back, two extremely high side slits; her bare back reflected in the mirror; Joanie behind her, cheeks pink, phone in hand", "images/cg/ep3/d34_b3_nero.webp")
    n "The black one doesn't have a neckline to worry about. It has everything else."
    n "There's a slit up each side to the hip. When she turns, the mirror catches her bare back and she makes a sound she didn't plan."
    ch "Oh. Oh, they're going to have to sit down."
    s "Who?"
    ch "Anyone."
    n "Joanie's cheeks are pink. She's standing very still, the way she does when something's important."
    if fatto("ep3_d32_joanie_bacio"):
        n "Joanie lifts her phone. The shutter clicks before Sara can stop her."
        ch "For someone who isn't [nome_compagno]?"
        menu:
            sp "She's grinning like it's her birthday."
            "Laugh.":
                s "Delete it. Then send it to me."
                ch "I'll do one of those things."
            "Shut her up.":
                s "Joanie. Don't."
                ch "Fine. Fine! It's deleted. It's mostly deleted."

    menu:
        sp "Everyone's going to look. They always look. For once I'd like to decide what they see."
        "The blue one.":
            $ abito_gala = "azzurro"
            s "The blue one. I want to be able to eat a canapé."
            ch "Coward. A beautiful coward."
            $ cg("At the boutique till: the shop assistant wraps a long gown in tissue paper and slides it into a tall bag; Sara holds her purse, looking at the bag; Joanie leans on the counter beside her", "images/cg/ep3/d34_b4_cassa.webp")
            n "Sara pays more than she has ever paid for anything she can't sit in a café in. She doesn't regret it once on the way to the till."
        "The black one.":
            $ abito_gala = "nero"
            $ corruption(1, "Sara chose the black dress.")
            s "The black one."
            n "Joanie doesn't say anything at all. That's how Sara knows it's the right one."
            $ cg("At the boutique till: the shop assistant wraps a long gown in tissue paper and slides it into a tall bag; Sara holds her purse, looking at the bag; Joanie leans on the counter beside her", "images/cg/ep3/d34_b4_cassa.webp")
            n "At the till she doesn't look at the number. She looks at the bag."
            sp "I've never bought anything just to be looked at. I think I just did."
    if not _d34_chiama_sara:
        n "Joanie buys nothing. She came out to buy nothing, and she says it's the best kind of shopping."
    $ via_cg()
    return


## --- Il pianerottolo · Howard ------------------------------------------------------------------------------------
## Come il 32: il prossimo gradino mancante. Dopo il pigiama (howard_visite == 7) lo step 8: l'abito nuovo.
## Con la Crocerossina o con Interest Howard > 45 Sara entra senza scelta.

label ep3_d34_howard:
    if not percorso("howard").incontrato or percorso("howard").chiuso or howard_visite >= 8:
        return
    $ vai("pianerottolo", "The landing — Saturday, 1 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard at his half-open door on the landing, looking out hopefully in his cardigan", "images/cg/ep3/d32_howard_porta.webp")
    n "Twenty steps, two bags with string handles, and Howard's door is open before she reaches the top."
    ho "You've been shopping. String handles. That's a proper shop."
    if howard_visite >= 7:
        call ep3_d34_howard_abito
        return
    if howard_visite <= 1:
        ho "The cups. The new ones. Nobody's had coffee out of them yet."
    elif howard_visite == 2:
        ho "The bulb in my bathroom. I stood on the edge of the bath and my knees told me not to be stupid."
    elif howard_visite == 3:
        ho "My mother's ragù. Half an hour, I'll show you the secret. You can take a jar to your [nome_compagno]."
    elif howard_visite == 4:
        ho "The curtains. You've got taste. I haven't. Never have."
    elif howard_visite == 5:
        ho "I found the old album. I'd rather not look at it by myself."
    else:
        ho "Sara. Something's come in the post, and I don't know what to do with it."
    menu:
        sp "I've got bags. It's only twenty steps."
        "Go in.":
            $ interest("howard", 2, "Sara came round on Saturday after shopping.")
            $ segna("ep3_d34_visita_howard")
            $ _passo = howard_visite
            $ howard_visite += 1
            $ via_cg()
            if _passo <= 1:
                call ep2_d18_howard_tazze
            elif _passo == 2:
                call ep2_d18_howard_lampadina
            elif _passo == 3:
                call ep2_d26_howard_ragu
            elif _passo == 4:
                call ep2_d26_howard_tende
            elif _passo == 5:
                call ep3_howard_album
            else:
                call howard_pigiama_regalo
        "«Not today, Howard.»" (rifiuto_howard=True):
            $ segna("ep3_d34_rifiuta_howard")
            s "Not today, Howard."
            ho "Another day, then. It'll keep. I keep."
    $ via_cg()
    $ ambiente(None)
    return


label ep3_d34_howard_abito:
    s "Joanie dragged me. It's for tomorrow. There's a party."
    ho "Show me."
    s "Howard, it's a dress. It's in a bag."
    ho "Then take it out of the bag. Go on. Come in and show me how it looks on you."
    ho "My mother had one good dress. I used to do the zip up for her, for weddings. Nobody's dressed up in that flat since."
    if howard_abito_senza_esitare():
        n "Sara doesn't even think about it. It's Howard. Of course she'll show him."
    else:
        menu:
            sp "[nome_compagno] hasn't even seen it yet."
            "Go in.":
                pass
            "«I'm tired, Howard.»":
                $ segna("ep3_d34_rifiuta_howard")
                s "I'm tired, Howard. You'll see it another time."
                ho "Another time. I'll hold you to it. I hold people to things."
                $ via_cg()
                return
    $ segna("ep3_d34_visita_howard")
    $ howard_visite += 1
    $ via_cg()
    call howard_abito_prova
    $ ambiente(None)
    return


## --- Casa · il segreto di Josh ----------------------------------------------------------------------------------

label ep3_d34_casa:
    $ vai("casa", "Home — Saturday, 1:30 p.m.")
    $ musica("casa")
    $ cg("The flat entrance on Saturday afternoon: Sara in her coat with a tall shop bag held behind her back; Josh in front of her, smiling, one hand patting the pocket of his jacket", "images/cg/ep3/d34_c1_tasca.webp")
    c "What did you get?"
    s "You'll see it tomorrow."
    c "Is it nice?"
    s "It's a dress, love. It's for tomorrow."
    n "He smiles as if she's said something lovely. He's got a secret too. He's terrible at secrets. He keeps checking his pocket."
    $ via_cg()
    return


## --- Pomeriggio · Darius ---------------------------------------------------------------------------------------------
## Daniel chiama Josh di sabato (I14). Da soli: aprirsi Darius +2, restare sul vago nessun effetto. Nessuna avance.

label ep3_d34_darius:
    $ vai("casa", "Home — Saturday, 4 p.m.")
    $ musica("darius_caffe")
    $ cg("The living room on a Saturday afternoon: Darius in streetwear on the sofa in his socks with a beer, a bag of crisps on the coffee table; Josh standing up straight with his phone to his ear; Sara curled in the armchair in a soft jumper", "images/cg/ep3/d34_d1_telefonata.webp")
    n "Darius brings beer and a bag of the expensive crisps, and kicks his trainers off in the hall as if he lived here at weekends."
    dr "Is it tonight? The thing?"
    c "Shh. What thing? There's no thing."
    n "[nome_compagno]'s phone rings on the coffee table. The screen says DANIEL."
    c "On a Saturday."
    n "He picks it up as if it might be hot. He's already standing up straight."
    c "Daniel. Yes. No, it's no trouble. Give me one second."
    n "He takes it into the bedroom and closes the door. The voice that comes through it isn't one Sara hears at home."
    $ via_cg()
    $ cg("The living room: Darius sitting cross-legged on the rug with his beer, looking up at Sara with interest; Sara in the armchair in a soft jumper, knees drawn up; the bedroom door closed behind them", "images/cg/ep3/d34_d2_soli.webp")
    dr "Half an hour. He'll come out apologising to the furniture."
    sp "Darius knows him better than anyone. It's a strange thing to be reminded of."
    if fatto("ep2_d24_darius_pagine"):
        dr "So. Two women, and one of them is her. Have you written her yet?"
        if fatto("ep3_d31_darius_ha_ragione"):
            s "You were right. That's the annoying part."
        elif fatto("ep3_d31_darius_sbaglia"):
            s "You were wrong. I keep writing to prove it."
        dr "And?"
    else:
        dr "[nome_compagno] says there's a door. He says it like it's a door in a house. Is it?"
        s "It's a door in a woman."
        dr "That's better than his version."
    menu:
        sp "Nobody asks about the book. Not like this. Not as if it's real."
        "Open up.":
            $ segna("ep3_d34_darius_aperta")
            $ interest("amico", 2, "Sara told Darius what the book is really doing.")
            s "I've started giving her things I want. I don't decide to. I just read it back and they're there."
            dr "That's not a problem. That's the book working."
            s "It feels like a problem."
            dr "Only if you've got something to hide from yourself. Have you?"
            n "Sara laughs, and doesn't answer, and he lets her not answer. That's the nicest thing he's done all day."
        "Keep it vague.":
            s "It's about a woman and a door. That's honestly all I know."
            dr "Liar. Fine. Keep it. I'll read it when it's a book."
    $ cg("The living room: Josh coming out of the bedroom with his phone in his hand, flustered; Darius on the sofa holding a beer out to him, eyes on Sara; Sara in the armchair in a soft jumper", "images/cg/ep3/d34_d3_birra.webp")
    n "The bedroom door opens."
    c "Sorry. Sorry. He needed a number. He needed it now."
    n "Darius looks at Sara for one second longer than he needs to. Then he hands [nome_compagno] a beer."
    $ via_cg()
    return


## --- Sera · il reading ------------------------------------------------------------------------------------------------
## Autrice, libro e libreria inventati (Imogen Vale, The Winter Lodger, Halloway & Daughters). Nessuna parte intima:
## «Go home» è tenerezza, Josh +2; la passeggiata Josh +1.

label ep3_d34_reading:
    $ vai("casa", "Home — Saturday, 6:30 p.m.")
    $ musica("casa")
    if fatto("ep3_d31_abito_blu"):
        $ cg("The flat entrance on Saturday evening: Josh in a light shirt and dark jumper holding up two tickets, proud and nervous; Sara in a navy dress slipping on flat black shoes", "images/cg/ep3/d34_e0_biglietti.webp")
    else:
        $ cg("The flat entrance on Saturday evening: Josh in a light shirt and dark jumper holding up two tickets, proud and nervous; Sara in a cream jumper and dark skirt slipping on flat black shoes", "images/cg/ep3/d34_e0_biglietti_maglionegonna.webp")
    c "Put something nice on. Not tomorrow's. Something for tonight."
    n "He's holding two tickets as though they're both his first."
    $ via_cg()
    $ vai("negozio", "Halloway & Daughters — 7:30 p.m.")
    $ cg("A crowded old bookshop in the evening: rows of folding chairs between the shelves, a small grey-haired woman author reading at a lectern under warm lamps; Sara and Josh side by side in the second row", "images/cg/ep3/d34_e1_reading.webp")
    n "{i}Imogen Vale reads from The Winter Lodger. Halloway & Daughters, 7:30.{/i}"
    s "You hate readings. You said they're church for people who own scarves."
    c "I do hate them. You don't."
    n "Imogen Vale is smaller than her photograph and reads the second chapter as if it were a letter she'd been meaning to send. Sara knows half of it by heart."
    n "She lent [nome_compagno] the first Imogen Vale when they were children. He never gave it back. He's still got it. He's brought it."
    $ via_cg()
    $ cg("The signing table in the bookshop: Josh holding out a battered old paperback to the small grey-haired author, who looks up at him; Sara just behind him with her hand over her mouth", "images/cg/ep3/d34_e2_firma.webp")
    c "Could you sign it to Sara? It's hers. I've had it a long time."
    n "Imogen Vale looks at the cover, then at [nome_compagno], then at Sara, and writes for longer than she's written for anyone else."
    n "{i}For Sara, whose turn it is next.{/i}"
    sp "He doesn't know I've stopped telling him about the book. He just knew I'd want this."
    $ via_cg()
    $ vai("ristorante", "A trattoria — 9 p.m.")
    $ musica("ristorante")
    $ cg("A small trattoria with paper tablecloths in the evening: Josh drawing a bookshop with a biro on the tablecloth, tongue between his teeth; Sara across the table laughing, two plates of carbonara between them", "images/cg/ep3/d34_e5_tovaglia.webp")
    n "Afterwards there's carbonara at the place with the paper tablecloths. [nome_compagno] draws the bookshop on his with a biro. It's a terrible drawing. She keeps it."
    menu:
        sp "It's still early. It feels like a long time since I had him to myself."
        "Go home.":
            $ segna("ep3_d34_sera", "casa")
            $ interest("josh", 2, "[nome_compagno] took Sara to a reading.")
            s "Take me home."
            $ vai("camera", "Home — Saturday night")
            $ musica("notte")
            $ cg("The bedroom under the bedside lamp: Sara and Josh lying in each other's arms on top of the covers, still half dressed, Sara's head on his shoulder; the signed battered paperback on the bedside table", "images/cg/ep3/d34_e3_abbracciati.webp")
            n "They don't do anything but lie there. He talks about the reading as if he'd liked it, which he didn't, and she lets him."
            n "Before she falls asleep, Sara checks her phone once without moving her head from his shoulder."
            call telefono_minuti_sessione(23 * 60 + 15, 23 * 60 + 45, "Go to sleep") from ep3_d34_telefono_casa
            n "She puts the phone away and falls asleep first, with her head on his shoulder. It's an old habit. She'd forgotten it was one."
        "Walk for a bit.":
            $ segna("ep3_d34_sera", "passeggiata")
            $ interest("josh", 1, "[nome_compagno] took Sara to a reading.")
            s "Let's walk. I'm not ready for it to end."
            $ vai("fiume", "The river — Saturday night")
            $ musica("notte")
            $ cg("The river path at night under the street lamps: Sara and Josh walking arm in arm, Sara mid-sentence and gesturing, Josh laughing", "images/cg/ep3/d34_e4_fiume.webp")
            n "They walk the long way, by the river, arguing about the ending of a book neither of them has finished. She wins. He lets her."
    $ via_cg()
    return


## --- Notte -----------------------------------------------------------------------------------------------------------
## Nessuna chat automatica con Josh: è stato con lei tutto il giorno.

label ep3_d34_notte:
    $ ambiente(None)
    $ musica("notte")
    if fatto("ep3_d34_sera") != "casa":
        $ vai("camera", "Home — Saturday night")
        call telefono_minuti_sessione(22 * 60 + 45, 23 * 60 + 30, "Go to sleep") from ep3_d34_telefono_passeggiata
    return
