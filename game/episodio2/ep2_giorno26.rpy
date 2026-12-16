## Giorno 26 · venerdì · «Old Pictures». Scheda: docs/narrative/giorno26-scheda-2026-12-02.md (approvata da Jody il 02/12).
## Colazione, redazione (busta minatoria per chi ha accettato l'inchiesta, Barbara, sessione con la casella 4
## di Dawn), rientro con Howard (conseguenza del 24 e un solo invito sul gradino della scala), sera da Joanie
## (dialogo sull'uscita del 24, nuovo invito per mercoledì 31, vecchie fotografie), messaggio di Hugo, telefono.
## Effetti approvati (02/12): busta mostrata a Barbara, Barbara +1. Howard tace sul 24, Howard +2 (la Suspicion
## del ramo «parla» è già data il 24: niente doppio +3). Invito di Howard accettato Howard +2 e gradino
## (tende: massaggio Howard +2 e Corr +1 / andare Howard +1; ragù breve: Howard +2 / —). Invito per il 31:
## sì +2, indecisa —, no −1. Fotografie: Jacob +1 / Confidence +1. Hugo: «I'm glad.» Hugo +1.

default ep2_d31_appuntamento = None

label ep2_d26:
    call nuovo_giorno(26, "Old Pictures")
    $ fascia_corrente = FASCE.index("mattina")
    call ep2_d26_colazione

    $ fascia_corrente = FASCE.index("lavoro")
    call ep2_d26_redazione
    if fatto("ep2_d22_inchiesta_accettata") and not fatto("inchiesta_abbandonata"):
        call ep2_d26_busta
    if inchiesta_attiva():
        call inchiesta_sessione
    else:
        call ep2_d26_lavoro_ordinario
        call redazione_evento_ordinario
        $ via_cg()
    call barbara_convocazione
    call barbara_fine_turno from ep2_d26_dopo_fine_turno_barbara

    $ fascia_corrente = FASCE.index("sera")
    call ep2_d26_rientro
    call ep2_d26_esce
    call ep2_d26_joanie

    $ fascia_corrente = FASCE.index("notte")
    call ep2_d26_notte
    $ via_cg()
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    scene bg nero with fade
    return


## --- Mattina · colazione (raccordo, senza scelte) ---------------------------------------------

label ep2_d26_colazione:
    $ vai("casa", "Home — Friday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Josh at the kitchen counter in the morning knotting his tie badly, a mug of coffee by Sara's hand", "images/cg/ep2/d26_a1_colazione.webp")
    if fatto("ep2_d24_howard_dice"):
        n "[nome_compagno] says good morning to the kettle before he says it to her. Two days, and Howard's sentence on the landing is still somewhere in the kitchen with them."
    c "Dad's actually nervous about tonight. Mum told me. I didn't know he could be."
    s "He'll be fine. The man in the speech hums when the queue gets long. People will laugh."
    c "Dad's never made anybody laugh on purpose in his life."
    n "He gets the knot right on the third try, and kisses her on the way past."
    $ via_cg()
    return


## --- Redazione · mattina ----------------------------------------------------------------------

label ep2_d26_redazione:
    $ vai("redazione", "The newsroom — Friday, 9 a.m.")
    $ musica("redazione")
    $ ambiente("redazione")
    $ cg("Sara arriving at her newsroom desk on Friday morning, coat still on, the weekend edition proofs stacked by the phone", "images/cg/ep2/d26_b1_redazione.webp")
    n "Friday is the day the paper stops being fixable. Whatever is wrong in it now will be wrong on every doormat in town by Saturday."
    $ via_cg()
    return

## La busta (registro, Inchiesta 28/11): evento fisso per chi ha accettato l'inchiesta il 22.
## Confidarsi con Barbara: Barbara +1 (Jody, 02/12). Ramo cassetto: Sara decide da sola, nessun effetto.
label ep2_d26_busta:
    $ musica("inchiesta")
    $ cg("A plain white envelope lying squarely on Sara's keyboard, no stamp, no name, Sara's hand stopped just above it", "images/cg/ep2/d26_b2_busta.webp")
    n "There's an envelope on her keyboard. Not in the tray. On the keys, squarely, where she'd have to move it to start work."
    n "No stamp. No name. Someone walked it in."
    $ cg("Close-up of a folded sheet of paper with a single typed line in the middle of it, held in Sara's fingers", "images/cg/ep2/d26_b3_minaccia.webp")
    n "One sheet, folded in three. One typed line, in the middle of the page, as if somebody had measured it."
    n "{i}Four lines were more than enough.{/i}"
    sp "Four lines. Nadia's four lines. Somebody read them, and then somebody read me reading them."
    menu:
        sp "My hands are cold. That's all. It's a piece of paper."
        "Take it to Barbara.":
            $ segna("ep2_d26_busta_detta_barbara")
            call ep2_d26_busta_barbara
        "Put it in the drawer.":
            $ cg("Sara sliding the envelope into her desk drawer and closing it slowly, looking round the newsroom to see if anyone noticed", "images/cg/ep2/d26_b5_cassetto.webp")
            n "Sara puts the envelope in her drawer and closes it the way you close a door on a sleeping baby."
            n "Roberta is on the phone. The sports desk is arguing about a referee. Nobody is looking at her. Somebody, somewhere, was."
            menu:
                sp "Nobody has to know. Nobody has to decide but me."
                "Let the story go.":
                    $ segna("inchiesta_abbandonata")
                    sp "Nadia deserved more than four lines. She doesn't need mine to be the fifth."
                    n "She takes her notes on the case out of her bag and puts them in the drawer too, on top of the envelope."
                "Keep going.":
                    sp "If four lines were enough, then there's something in the fifth."
                    n "She takes her notebook out and opens it at the next clean page."
    $ via_cg()
    return

label ep2_d26_busta_barbara:
    $ vai("redazione", "Barbara's office — Friday morning")
    $ cg("Barbara behind her big desk holding the threatening note at arm's length, all her usual theatre gone, looking up at Sara with real worry", "images/cg/ep2/d26_b4_barbara.webp")
    $ interest("capa", 1, "Sara brought her the threat.")
    n "Barbara reads it once. She doesn't put on her glasses, and she doesn't make a speech. For Barbara, both are alarming."
    ba "Sit down, darling."
    ba "Listen to me. No article is worth your life. Not this one, not a better one, not one that wins prizes."
    ba "If you want to drop it, you drop it, and you don't owe me or anyone a word of explanation. You've nothing to prove. Not here."
    s "And if I don't want to drop it?"
    ba "Then you tell me where you're going before you go. Every time."
    menu:
        sp "She means it. Both halves."
        "Let the story go.":
            $ segna("inchiesta_abbandonata")
            s "I'll let it go."
            ba "Good. Good girl. I'll sleep tonight."
            n "Barbara keeps the envelope. She locks it in her drawer, which Sara has never seen her lock."
        "Keep going.":
            s "I want to keep going."
            ba "Of course you do. I'd have hired someone else otherwise."
            n "Her voice is fine. Her hand stays flat on the envelope for a long time after."
    return

label ep2_d26_lavoro_ordinario:
    $ vai("redazione", "The newsroom — Friday morning")
    $ musica("redazione")
    $ ambiente("redazione")
    $ cg("Sara at her desk reading the weekend listings page with a ruler under each line, pencil in her teeth", "images/cg/ep2/d26_b6_lavoro.webp")
    n "The weekend listings. A jumble sale, two choirs, and a lecture on moths that has been advertised for the wrong Saturday three weeks running."
    ro "Are you fixing the moths?"
    s "Somebody has to."
    $ via_cg()
    return


## --- Rientro · Howard sul pianerottolo ------------------------------------------------------------
## Registro 28/11: conseguenza del 24 (tace → Howard +2; «parla» già pagato il 24) e un solo invito,
## sul prossimo gradino della scala secondo howard_visite. Nessuna seconda visita la sera.
## La torta (calendario, nuovo 5) apre qualunque gradino (Jody, 02/12).

label ep2_d26_rientro:
    $ _tace = fatto("ep2_d24_howard_tace")
    $ _invito = percorso("howard").incontrato and not percorso("howard").chiuso
    if not _tace and not _invito:
        return
    $ vai("pianerottolo", "The landing — Friday, 5:40 p.m.")
    $ musica("casa")
    $ cg("Howard at his open door on the landing in his cardigan, holding a homemade cake on a plate with both hands, as Sara comes up the stairs", "images/cg/ep2/d26_c1_torta.webp")
    n "Howard's door is open before she reaches the top step. He's holding a cake in both hands, like something that might go off."
    if _tace:
        $ interest("howard", 2, "Howard kept Wednesday to himself.")
        ## N-224: con Simon il 24 Sara aveva maglia crema e gonna, non un vestito (Jody 10/12).
        if ep2_d24_appuntamento == "simon":
            ho "Nice skirt on Wednesday."
        else:
            ho "Nice dress on Wednesday."
        n "Sara's key stops halfway to the lock."
        ho "I didn't see a thing."
        n "He smiles at the cake, not at her. The two of them have a secret now, and he's letting her know he's keeping it."
    if not _invito:
        $ via_cg()
        return
    ho "Lemon. For you. For all the times you've been kind to an old man."
    s "Howard, you didn't have to."
    ho "Of course I didn't. That's what makes it a present."
    if howard_visite <= 1:
        ho "And the cups. The new ones. Nobody's had cake out of them yet."
    elif howard_visite == 2:
        ho "And while you're here... the bulb in my bathroom. I stood on the edge of the bath and my knees told me not to be stupid."
    elif howard_visite == 3:
        ho "And while you're here. My mother's ragù. Half an hour, I'll show you the secret. You can take a jar to your [nome_compagno]."
    else:
        ho "And while you're here. The curtains. You've got taste. I haven't. Never have."
    menu:
        sp "Joanie's at eight. I've got time."
        "Go in.":
            $ interest("howard", 2, "Sara came round on Friday after work.")
            $ segna("ep2_d26_visita_howard")
            $ _passo = howard_visite
            $ howard_visite += 1
            $ via_cg()
            if _passo <= 1:
                call ep2_d18_howard_tazze
            elif _passo == 2:
                call ep2_d18_howard_lampadina
            elif _passo == 3:
                call ep2_d26_howard_ragu
            else:
                call ep2_d26_howard_tende
        "«Not tonight, Howard.»" (rifiuto_howard=True):
            $ segna("ep2_d26_rifiuta_howard")
            s "Not tonight, Howard. I'm going out. But thank you. Really."
            ho "Take the cake anyway. Cake doesn't hold grudges."
            n "He puts the plate into her hands and closes the door very gently."
    $ via_cg()
    $ ambiente(None)
    return

## Step 4 della scala in forma breve (Jody, 02/12): niente cena, Sara va da Joanie col barattolo.
label ep2_d26_howard_ragu:
    ## N-232/N-236: le 5:50 valgono solo il 26; riusata negli altri giorni (anche all'una, il 34) resta senza ora.
    $ vai("casa_howard", "Howard's kitchen — 5:50 p.m." if giorno == 26 else "Howard's kitchen")
    $ ambiente("tv_howard")
    $ cg("Howard's small kitchen: Sara at the stove with a wooden spoon, Howard behind her, his hands over hers on the spoon", "images/cg/ep2/d18_13_ragu.webp")
    n "The pot is already on. Howard's kitchen smells of onions and red wine and of a man who started cooking before he knew if she'd come."
    ho "Slowly. Always the same way. You stir it like you're telling it a secret."
    n "He stands behind her and puts his hands over hers on the spoon. His chin is close to her shoulder, and his eyes are a good deal lower than that."
    ho "My mother had a figure like yours. Well. Nobody has a figure quite like yours. I've looked."
    menu:
        sp "His hands are still on hers."
        "Let him guide the spoon.":
            $ segna("ep2_d26_ragu_mani")
            $ interest("howard", 2, "Sara let him guide her hands at the stove.")
            n "She lets him. Round and round. He tells her the whole story of the recipe, and none of it is about the recipe, and most of it is about her blouse."
            s "Howard. The sauce."
            ho "The sauce is fine. The sauce has never been better looked after."
        "Step aside and hand him the spoon.":
            s "Show me. I'll watch."
            ho "Of course. Watching is how I learned."
    if giorno == 26:
        n "At half past six she's at his door with a jar wrapped in a tea towel."
    else:
        n "An hour later she's at his door with a jar wrapped in a tea towel."
    ho "For [nome_compagno]. Tell him the neighbour made it."
    if giorno == 26:
        $ nota_sara("howard", "His mother's ragù, on a Friday before Joanie's. A jar for [nome_compagno], wrapped in a tea towel.")
    else:
        $ nota_sara("howard", "His mother's ragù. A jar for [nome_compagno], wrapped in a tea towel.")
    return

## Step 5 della scala (howard-scala-visite.md): le tende. Massaggio Howard +2, Corr +1 / andare Howard +1.
## Richiamata anche dal giorno 30 (ep3_d30_da_howard): le righe legate al venerdì dipendono da giorno.
label ep2_d26_howard_tende:
    $ vai("casa_howard", "Howard's flat — 5:50 p.m." if giorno == 26 else "Howard's flat")
    $ ambiente("tv_howard")
    $ cg("Sara on a chair in Howard's living room hanging new pale curtains at the window, a potted plant on the sill, Howard below holding the fabric up to her", "images/cg/ep3/d32_howard_tende.webp" if giorno >= 32 else "images/cg/ep2/d26_c2_tende.webp")
    n "The curtains are new and still creased from the packet. There's a plant on the sill that wasn't there last time, and a shelf leaning against the wall, waiting for someone to decide where it goes."
    ho "You choose. I'd only get it wrong. I've been getting it wrong for thirty years."
    n "So she chooses. The curtains go up. The plant moves twice. The shelf goes over the armchair, where the afternoon light will be."
    sp "It looks like somebody lives here. Somebody who likes it."
    $ cg("Howard holding out a folded apron with small embroidered flowers to Sara in his living room, shy and pleased, the new curtains behind them", "images/cg/ep2/d26_c3_grembiule.webp")
    ho "For you. For when you come. So you don't spoil your clothes on my flat."
    n "It's an apron with small blue flowers along the hem. He must have chosen it. The thought of Howard choosing it does something to her she wasn't expecting."
    $ nota_sara("howard", "The curtains, a plant, a shelf over the armchair. An apron with blue flowers, «for when you come».")
    ho "You've been at work all day and now at mine. Sit. Your shoulders are up by your ears."
    menu:
        sp "He's standing behind the armchair. Waiting to be told yes."
        "Let him.":
            $ cg("Sara sitting in Howard's armchair with her eyes closed and a small smile, Howard behind her kneading her shoulders, the new curtains glowing in the evening light", "images/cg/ep2/d26_c4_massaggio.webp")
            $ interest("howard", 2, "Sara let him rub her shoulders.")
            $ corruption(1, "Sara let Howard rub her shoulders after work.")
            n "His hands are warmer than she expected, and stronger. They find the knot she's carried since Monday as if he'd been told where it was."
            n "Sara closes her eyes. She laughs once, for no reason, and he laughs with her."
            ho "There. That's what a home is for."
        "Thank him and go.":
            $ interest("howard", 1, "Sara hung his curtains.")
            if giorno == 26:
                s "Thank you, Howard. I really have to get ready."
            elif giorno == 38:
                s "Thank you, Howard. It's been a long day."
            else:
                s "Thank you, Howard. [nome_compagno]'s waiting for me."
            ho "Of course. Of course. The apron stays here. It's yours."
    return


## --- Sera · Sara esce, Josh resta a casa ------------------------------------------------------------
## Il discorso di Hugo è un evento di lavoro con Samantha (Jody, 02/12): Josh a casa, Sara da Joanie.

label ep2_d26_esce:
    $ vai("casa", "Home — Friday, 7:40 p.m.")
    $ musica("casa")
    $ cg("Josh on the sofa with a takeaway menu and the TV remote, waving Sara off as she puts her coat on by the door", "images/cg/ep2/d26_d1_esce.webp")
    c "Say hi to Joanie. I'll be here, with a pizza and Dad's speech going round my head."
    s "Text me if he does the humming bit."
    c "Mum says he's practised it. In the car. Out loud."
    n "Sara laughs all the way down the stairs."
    $ via_cg()
    return


## --- Sera · da Joanie -------------------------------------------------------------------------------
## Registro 28/11: dialogo esteso solo se il 24 Sara è uscita con Daniel, Simon o Jacob (confermare /
## incerta / negare, nessun numero). Nuovo invito per mercoledì 31 se l'uscita è andata bene
## (Jody, 02/12: Jacob rivalutato, «Deal» con Simon, Daniel con la testa sulla spalla o al gioco nello sfottò).
## Poi le vecchie fotografie del periodo con Jacob (calendario, nuovo 6).

init python:
    def ep2_d26_uscita_bene():
        """La chiave del contatto del 24 se l'uscita è andata bene, altrimenti None."""
        k = store.ep2_d24_appuntamento
        if k == "ex" and fatto("jacob_1_rivalutato"):
            return k
        if k == "simon" and fatto("simon_palestra_frequente"):
            return k
        if k == "daniel" and (fatto("ep2_d24_spalla") or fatto("ep2_d24_gioco_daniel")):
            return k
        return None

label ep2_d26_joanie:
    $ vai("casa_joanie", "Joanie's flat — Friday, 8 p.m.")
    $ musica("casa")
    $ cg("Joanie's flat in the evening: Joanie barefoot on the rug with two glasses of wine, patting the cushion next to her, Sara taking off her coat", "images/cg/ep2/d26_e1_joanie.webp")
    ch "Wine. Rug. Talk. In that order, and nobody leaves until I know everything."
    n "Joanie's flat smells of candles and something burnt that she swears was on purpose."
    if ep2_d24_appuntamento in ("daniel", "simon", "ex"):
        call expression ("ep2_d26_joanie_" + ep2_d24_appuntamento)
        $ _k = ep2_d26_uscita_bene()
        if _k and _k in contatti():
            call ep2_d26_invito(_k)
    call ep2_d26_fotografie
    return

label ep2_d26_joanie_daniel:
    $ cg("Joanie on the rug leaning towards Sara, eyes huge, wine glass forgotten in her hand; Sara laughing and hiding her face", "images/cg/ep2/d26_e2_racconto.webp")
    ch "[nome_compagno]'s BOSS. A jazz club. Sara Collins, who are you?"
    if fatto("ep2_d24_spalla"):
        s "I put my head on his shoulder. During the music. That's all."
        ch "That's all, she says. That's the whole film, that is."
    else:
        s "It was a jazz club. We listened to jazz. In a club."
        ch "You're blushing at the word jazz."
    s "And yesterday I saw him in the street, holding a car door for a woman in a camel coat."
    ch "Then make him choose."
    n "Joanie says it the way she'd order a coffee. Like Sara were one of the options, and the best one."
    menu:
        ch "So. Do you like him? Like-like?"
        "«Yes. I think I do.»":
            $ segna("ep2_d26_interesse_detto", "si")
            ch "Oh, this is the best day of my life. Don't tell Mark I said that."
        "«I don't know what I feel.»":
            $ segna("ep2_d26_interesse_detto", "forse")
            ch "That's a yes wearing a coat. A camel coat."
        "«No. It was just a night out.»":
            $ segna("ep2_d26_interesse_detto", "no")
            ch "Sure. Just a night out. Just jazz."
            n "She lets it go. Her eyes don't."
    return

label ep2_d26_joanie_simon:
    $ cg("Joanie on the rug with her knees pulled up, listening to Sara with an odd, crooked little smile, wine glass at her lips", "images/cg/ep2/d26_e3_simon.webp")
    ch "Simon. The gym Simon. Arms Simon."
    s "We had burgers on a wall. He told me why he became a trainer. It was nice."
    ch "Nice. Nice is how you describe a cardigan."
    if fatto("ep2_d25_visto_joanie_simon") or fatto("ep2_d17_ha_guardato_joanie_simon"):
        sp "She's smiling at me like she knows something. She does. So do I."
    else:
        n "Joanie's smile has something crooked in it, just for a second. Then it's straight again."
    menu:
        ch "So. Do you like him? Like-like?"
        "«Yes. I think I do.»":
            $ segna("ep2_d26_interesse_detto", "si")
            ch "Good. He's a good one. Mostly. Annoyingly."
        "«I don't know what I feel.»":
            $ segna("ep2_d26_interesse_detto", "forse")
            ch "Then go to the gym more and find out. For science."
        "«No. He's my trainer.»":
            $ segna("ep2_d26_interesse_detto", "no")
            ch "Your trainer. Right. With the arms."
    return

label ep2_d26_joanie_ex:
    $ cg("Joanie on the rug hugging a cushion, delighted, while Sara tells her about the empty bar and the jukebox", "images/cg/ep2/d26_e4_jacob.webp")
    ch "Jacob. Jacob Trevor. You went out with Jacob Trevor and you didn't ring me from the toilet?"
    s "There wasn't a toilet. There was a jukebox and an empty bar he says is his."
    ch "Of course it's his. Everything near Jacob ends up being his."
    if fatto("jacob_1_rivalutato"):
        s "He only remembers the good bits. And for a while, so did I."
        ch "The good bits were very good. I was there for some of them. Mostly in the next room."
    menu:
        ch "So. Is it back? The thing?"
        "«Maybe it never went away.»":
            $ segna("ep2_d26_interesse_detto", "si")
            ch "I KNEW it. I've been so patient. You have no idea how patient."
        "«I don't know what I feel.»":
            $ segna("ep2_d26_interesse_detto", "forse")
            ch "That's allowed. That's very allowed. Have more wine and know later."
        "«No. That's done.»":
            $ segna("ep2_d26_interesse_detto", "no")
            ch "Done. Okay. Done is a word."
            n "Joanie nods too many times, and changes the subject to something she'll change back."
    return

## Nuovo invito per mercoledì 31 (registro 28/11; effetti Jody 02/12): sì +2, indecisa —, no −1.
## Un appuntamento alla volta: un sì fissa ep2_d31_appuntamento.
label ep2_d26_invito(k):
    $ suono("telefono_vibra")
    n "Sara's phone buzzes on the rug between them. Joanie sees the name before she does."
    ## T-068: l'invito per il 31 ha l'ora della scena; la risposta di Sara due minuti dopo.
    $ renpy.dynamic(telefono_minuti_ora=giorno * 1440 + D26_ORA_INVITO)
    $ chat_aperta = k
    show screen telefono_chat(k)
    if k == "daniel":
        $ msg("daniel", "Are you free on Wednesday? The 31st. I'll choose the place. You choose the dress.", premia_avvio=False)
    elif k == "simon":
        $ msg("simon", "Wednesday the 31st? After training. Burgers are on me. Again.", premia_avvio=False)
    else:
        $ msg("ex", "Free on Wednesday? The 31st. I'll have the jukebox fixed by then.", premia_avvio=False)
    hide screen telefono_chat
    $ chat_aperta = None
    ch "See? It's fate!"
    if valore_interest(k) >= 25:
        n "Sara smiles at the screen before she's decided whether to. Joanie watches the smile happen and looks like she's won something."
    else:
        n "Sara reads it twice, as if it might say something different the second time. Joanie watches her face and says nothing, which for Joanie is a speech."
    $ telefono_minuti_ora = giorno * 1440 + D26_ORA_INVITO + 2
    menu:
        sp "Wednesday. [nome_compagno]'s dice night again."
        "Say yes.":
            $ ep2_d31_appuntamento = k
            $ interest(k, 2, "Sara said yes to Wednesday the 31st.")
            $ chat_aperta = k
            show screen telefono_chat(k)
            $ msg("sara", "Yes. Wednesday.", premia_avvio=False)
            hide screen telefono_chat
            $ chat_aperta = None
            ch "Fate. I said fate. Nobody ever listens to me about fate."
        "Tell him you'll think about it.":
            $ chat_aperta = k
            show screen telefono_chat(k)
            $ msg("sara", "Let me think about it.", premia_avvio=False)
            hide screen telefono_chat
            $ chat_aperta = None
            ch "Thinking. Okay. Think quickly."
        "Say no.":
            $ interest(k, -1, "Sara turned down Wednesday the 31st.")
            $ chat_aperta = k
            show screen telefono_chat(k)
            $ msg("sara", "I can't on Wednesday. Sorry.", premia_avvio=False)
            hide screen telefono_chat
            $ chat_aperta = None
            ch "Fate's going to be furious."
    return

## Vecchie fotografie (calendario, nuovo 6; Jody 02/12): look rock. Jacob +1 / Confidence +1.
label ep2_d26_fotografie:
    $ cg("Joanie pulling an old photo album out from under the sofa and dropping it open on the rug between them, grinning", "images/cg/ep2/d26_f1_album.webp")
    ch "Okay. I've been saving this. Don't kill me."
    n "It's an album. A real one, with plastic pages that crackle. Joanie opens it at a page she's obviously found before."
    $ cg("An old photograph in the album: a younger Sara with shorter straight hair, heavy dark eye make-up and a black leather jacket, laughing with a beer bottle at a crowded gig, Jacob's arm around her shoulders, his face half cut off by the frame", "images/cg/ep2/d26_f2_foto_rock.webp")
    n "A girl at a gig, with short straight hair and black round her eyes, in a leather jacket two sizes too confident. She's laughing with her whole head thrown back. There's an arm round her shoulders. Jacob's."
    s "Oh my God."
    ch "Right? You looked like you'd bite. You looked like you'd bite and enjoy it."
    sp "I don't remember being her. I remember the jacket. I don't remember being the girl in it."
    $ cg("Sara on Joanie's rug holding the open album on her knees, looking at the old photo with a complicated expression, Joanie watching her over her wine glass", "images/cg/ep2/d26_f3_reazione.webp")
    menu:
        ch "Well? Say something."
        "«I miss her a little.»":
            $ segna("ep2_d26_foto_reazione", "nostalgia")
            $ interest("ex", 1, "Sara missed the girl in the photos a little.")
            s "I miss her a little. She didn't apologise for anything."
            ch "She didn't. She was a nightmare. I loved her."
        "«I like who I am now.»":
            $ segna("ep2_d26_foto_reazione", "presente")
            $ confidence(1, "Sara liked who she is now.")
            s "She was fun. But I like who I am now. I chose this one."
            ch "You did. Annoyingly, it suits you."
    n "Joanie closes the album slowly, and doesn't put it back under the sofa. She leaves it on the rug, where it can be found again."
    $ via_cg()
    return


## --- Notte · messaggio di Hugo e telefono ---------------------------------------------------------
## Hugo non è un contatto del telefono: il messaggio arriva come SMS da un numero non salvato.
## «I'm glad.» Hugo +1; se il 25 ha obbedito, «You listen. Good.» (Jody, 02/12). Nessun appuntamento.

label ep2_d26_notte:
    $ vai("camera", "Home — Friday night")
    $ musica("notte")
    $ cg("Sara in bed in the dark, her face lit by her phone showing a short text from an unsaved number", "images/cg/ep2/d26_g1_hugo.webp")
    n "Half past ten. [nome_compagno] is asleep with the pizza box still on the floor. Her phone lights up with a number she's never saved."
    hugo "They stood up. Your words."
    if fatto("ep2_d25_hugo_obbedito"):
        hugo "You listen. Good."
    n "No name at the bottom. He didn't think he needed one. He was right."
    menu:
        sp "Hugo, texting. At half past ten. About my words."
        "Reply: «I'm glad.»":
            $ interest_hugo += 1
            n "She types {i}I'm glad.{/i} and deletes the exclamation mark before she sends it. It seems like something he'd notice."
        "Leave it unanswered.":
            n "She reads it three times and puts the phone face down. It stays bright under the duvet for a long time."
    $ via_cg()
    call telefono_minuti_sessione(22 * 60 + 30, 23 * 60, "Go to bed")
    return
