## =============================================================================
## TEASER DELL'EPISODIO 3 (Jody, 06/12/2026)
## =============================================================================
## Dopo il montaggio e il video del monitor, prima di «End of Episode 2». Cambia la decisione
## del 03/12 (fine senza teaser). Stile dei teaser dell'Episodio 1: schizzi a matita con poco
## acquerello, solo oggetti e luoghi, nessun volto (generati in locale con ComfyUI).
## Fonti: docs/narrative/calendario-giorni22-35-2026-11-25.md (giorni 29-35) e decisioni
## «Giorno 31 · Secondi appuntamenti». Hugo resta fuori: il suo percorso è segreto.
## Struttura: una scena per tutti (il pianerottolo, giorno 30), fino a due anteprime secondo la
## partita, Josh per chi non ne ha nessuna, una frase di chiusura.

init python:
    ## Percorsi con un'anteprima propria: (chiave del percorso, immagine, descrizione, frase).
    EP3_TEASER_PERCORSI = (
        ("ex", "images/cg/ep3/teaser_jacob.webp",
         "Episode 3 preview: a sketch of a pool table under a green lamp, a pink-umbrella soft drink on the rail",
         "A pool table, a bet, and a man who still plays to win."),
        ("amico", "images/cg/ep3/teaser_darius.webp",
         "Episode 3 preview: a sketch of manuscript pages covered in pencil notes, a pop-art poster behind",
         "He read every page with a pencil. And he found something in her heroine that she never meant to put there."),
        ("amica", "images/cg/ep3/teaser_joanie.webp",
         "Episode 3 preview: a sketch of a tiny stage with a microphone, two glasses of red wine on a little table",
         "A small stage, two glasses, and a friend who knows exactly which song Sara loves."),
        ("simon", "images/cg/ep3/teaser_simon.webp",
         "Episode 3 preview: a sketch of an evening market under strings of warm lights, two paper cups steaming",
         "Fairy lights, old records, and a side of Simon that has nothing to do with the gym."),
    )

    def ep3_teaser_anteprime():
        """Fino a due anteprime secondo la partita; Josh se non ce n'è nessuna."""
        anteprime = []
        ## Il percorso più forte fra quelli aperti (Darius solo se ha letto le pagine).
        candidati = []
        for chiave, img, descr, frase in EP3_TEASER_PERCORSI:
            p = percorso(chiave)
            if not p.incontrato or p.chiuso or valore_interest(chiave) < 10:
                continue
            if chiave == "amico" and not fatto("ep2_d24_darius_pagine"):
                continue
            candidati.append((valore_interest(chiave), (descr, frase, img)))
        if candidati:
            candidati.sort(key=lambda c: -c[0])
            anteprime.append(candidati[0][1])
        if inchiesta_attiva():
            anteprime.append((
                "Episode 3 preview: a sketch of a marble hotel reception desk, a brass bell and an old photograph",
                "The same luxury hotel, every time. And a man who never once signed the register.",
                "images/cg/ep3/teaser_albergo.webp"))
        if not sara_stagista and percorso("capa").incontrato and not percorso("capa").chiuso:
            anteprime.append((
                "Episode 3 preview: a sketch of a contract on a desk, a gold fountain pen and red-nailed fingers on the signature line",
                "«A special internship, darling. Read every line before you sign.»",
                "images/cg/ep3/teaser_barbara.webp"))
        if not anteprime:
            anteprime.append((
                "Episode 3 preview: a sketch of candles, a stack of novels with ribbon bookmarks and two armchairs",
                "[nome_compagno] has planned an evening. For once, it's all about her.",
                "images/cg/ep3/teaser_josh.webp"))
        return anteprime[:2]

label ep2_teaser:
    $ luogo_corrente = ""
    scene bg nero with fade
    $ musica("casa")
    n "{size=+12}Next time, on The Thin Line...{/size}"
    $ cg("Episode 3 preview: a sketch of taped cardboard boxes on a landing, between a green door and a brown door", "images/cg/ep3/teaser_pianerottolo.webp")
    n "A landing, a few cardboard boxes, and two open doors. Sooner or later, Sara will have to choose a side."
    python:
        for _descr, _frase, _img in ep3_teaser_anteprime():
            cg(_descr, _img)
            renpy.say(n, _frase)
    $ via_cg()
    scene bg nero with fade
    n "{i}«The line is still there. It's just a little closer now.»{/i}"
    $ musica(None, dissolvenza=2.0)
    return
