## Inchiesta · progressione a caselle (Jody, 28/11/2026). Scene riusabili, senza data.
## Ogni sessione di lavoro offre tre azioni: una risolutiva (avanza di una casella), una parziale,
## una infruttuosa. Se non avanza, la casella resta. Confidence +1 per qualunque pista seguita.
## Il 23 resta in ep2_giorno23.rpy con le sue scene; i flag sono gli stessi, quindi i progressi valgono.
##
## Caselle: 1 indirizzo del ritrovamento (archivio) → 2 altra vittima (lampione, mendicante ascoltato)
##          → 3 vecchio caso (archivio, dal 25, da scrivere) → 4 Dawn e il cliente facoltoso (dal 26).
## Azioni secondarie, in ordine: commissariato (parziale), supermercato (infruttuosa, serve lo scontrino),
## cronista al telefono (parziale). Si propongono le prime due non ancora fatte.

define mendicante = Character("Old man", color="#a89f8c")
define cronista = Character("Reporter", color="#9fb0a8")

init python:
    def inchiesta_risolutiva():
        """La label dell'azione che fa avanzare di una casella, oppure None."""
        if not fatto("ep2_d23_nadia_luogo_ritrovamento"):
            return "inchiesta_archivio"
        if not fatto("inchiesta_altra_vittima"):
            return "inchiesta_lampione"
        return None

    def inchiesta_secondarie():
        """Le prime due azioni secondarie non ancora fatte (supermercato solo con lo scontrino)."""
        pool = []
        if not fatto("ep2_d23_nadia_versione_ufficiale"):
            pool.append("inchiesta_commissariato")
        if not fatto("ep2_d23_nadia_supermercato") and fatto("ep2_d22_targa"):
            pool.append("inchiesta_supermercato")
        if not fatto("inchiesta_cronista"):
            pool.append("inchiesta_cronista")
        return pool[:2]


## La sessione di una giornata lavorativa: tre azioni, poi Confidence +1.
label inchiesta_sessione:
    $ _inchiesta_azioni = [a for a in [inchiesta_risolutiva()] + inchiesta_secondarie() if a]
    if not _inchiesta_azioni:
        return
    menu:
        sp "I've got time for one thing today. What can I actually check?"
        "Trace the newspaper brief in the archive." if "inchiesta_archivio" in _inchiesta_azioni:
            call inchiesta_archivio
        "Go to the place where she was found." if "inchiesta_lampione" in _inchiesta_azioni:
            call inchiesta_lampione
        "Ask at the police station." if "inchiesta_commissariato" in _inchiesta_azioni:
            call inchiesta_commissariato
        "Try the supermarket on the receipt." if "inchiesta_supermercato" in _inchiesta_azioni:
            call inchiesta_supermercato
        "Call the reporter who wrote the brief." if "inchiesta_cronista" in _inchiesta_azioni:
            call inchiesta_cronista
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
    $ cg("Sara sitting on a low wall beside the old man, scratching the little dog's ears while he talks with big gestures; the lamppost with the flowers behind them", "images/cg/ep2/inchiesta_mendicante_02.webp")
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
    $ cg("Close view of Sara asking about Nadia at the press counter, with the clerk's hands and the sheet visible below the glass", "images/cg/ep2/d23_b3b_commissariato_vicino.webp")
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
    $ cg("Sara at her newsroom desk with the phone to her ear, the old newspaper brief open in front of her, pencil poised over her notebook", "images/cg/ep2/inchiesta_cronista.webp")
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
