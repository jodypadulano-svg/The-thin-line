## Giorno 27 · sabato · «Double Exposure». Scheda: docs/narrative/giorno27-scheda-2026-12-02.md (approvata da Jody il 02/12).
## Mattina: manoscritto e bilancio del mese (un pensiero per persona, scelta «troppo vicina» −10 / +1 con Interest ≥ 20
## o uscita del 24 / appuntamento del 31; Josh per ultimo, «I love him.» +10; specchio con due Sare, Corruption +1 / −10),
## poi telefonata di Hugo per il testo del discorso. Pomeriggio: Tess al mercatino (correggerla Confidence +1; argomento
## telefonico con Jacob). Sera: uscita a quattro al bowling (Mark rassicura Josh, Susp −3 solo con Suspicion > 0; bagno
## con Joanie: Tess e Jacob Joanie +2, Corr +1). Notte: telefono 23:30–00:00.

define tess = Character("Tess", color="#c9a98f")

label ep2_d27:
    call nuovo_giorno(27, "Double Exposure")
    $ fascia_corrente = FASCE.index("mattina")
    call ep2_d27_manoscritto
    call ep2_d27_hugo

    $ fascia_corrente = FASCE.index("lavoro")   ## fascia diurna: il sabato non si lavora
    call ep2_d27_tess

    $ fascia_corrente = FASCE.index("sera")
    call ep2_d27_bowling

    $ fascia_corrente = FASCE.index("notte")
    call ep2_d27_notte
    $ via_cg()
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    scene bg nero with fade
    return


## --- Mattina · manoscritto e bilancio ------------------------------------------------------------
## Piano del 28/11: flash condizionali su CG già esistenti (esclusi Hugo e Paul). Jody 02/12: CG nuova di Sara
## pensierosa, una CG per persona; scelta per ognuno degli otto percorsi solo con Interest ≥ 20 o uscita del 24 /
## appuntamento del 31; Howard col Complesso: il −10 è grigio. Roberta e Jessica: solo pensiero.

## Riepilogo del bilancio (Jody, 02/12): quante persone Sara ha dovuto valutare e come ha scelto.
default ep2_d27_indietro = 0
default ep2_d27_avanti = 0

init python:
    def ep2_d27_scelta_bilancio(k):
        """Sara ha abbastanza a che fare con questa persona per chiedersi se si sta avvicinando troppo?"""
        p = percorso(k)
        if not p.aperto:
            return False
        if k == "capa" and not store.sara_stagista:
            return False
        return (p.interest >= 20 or store.ep2_d24_appuntamento == k
                or store.ep2_d31_appuntamento == k)

label ep2_d27_manoscritto:
    $ vai("casa", "Home — Saturday, 9:30 a.m.")
    $ musica("casa")
    $ cg("Sara at her desk by the window on Saturday morning in a soft jumper, laptop open on the manuscript, chin on her hand, staring past the screen, lost in thought, a cold cup of tea by the keyboard", "images/cg/ep2/d27_a1_pensierosa.webp")
    n "Saturday. [nome_compagno] is still asleep, and the flat is so quiet she can hear the fridge thinking."
    n "Sara has written one sentence in forty minutes. She's deleted it twice. It keeps coming back slightly worse."
    sp "A month. It's been a month, give or take. It doesn't feel like a month. It feels like I've been somewhere."
    $ via_cg()
    $ ep2_d27_indietro = 0
    $ ep2_d27_avanti = 0

    if percorso("daniel").aperto:
        call ep2_d27_pensa_daniel
    if percorso("ex").aperto:
        call ep2_d27_pensa_jacob
    if percorso("simon").aperto:
        call ep2_d27_pensa_simon
    if percorso("amico").aperto:
        call ep2_d27_pensa_darius
    if percorso("editore").aperto:
        call ep2_d27_pensa_magnus
    if sara_stagista and percorso("capa").aperto:
        call ep2_d27_pensa_barbara
    call ep2_d27_pensa_redazione
    if percorso("howard").aperto:
        call ep2_d27_pensa_howard
    if percorso("amica").aperto:
        call ep2_d27_pensa_joanie
    call ep2_d27_resoconto
    if fatto("ep2_d22_inchiesta_accettata"):
        call ep2_d27_pensa_inchiesta
    call ep2_d27_pensa_josh
    call ep2_d27_specchio
    return

## Scelta comune (Jody, 02/12): «troppo vicina» Interest −10 · lasciarsi avvicinare +1.
label ep2_d27_troppo_vicina(k, lui=True):
    if not ep2_d27_scelta_bilancio(k):
        $ via_cg()
        return
    $ _nome = nome_interest(k)
    menu:
        sp "[_nome]. Where am I going with this?"
        "«Maybe I'm getting too close to him.»" if lui and k != "howard":
            call ep2_d27_troppo_vicina_si(k)
        "«Maybe I'm getting too close to her.»" if not lui:
            call ep2_d27_troppo_vicina_si(k)
        "«Maybe I'm getting too close to him.»" (rifiuto_howard=True) if k == "howard":
            call ep2_d27_troppo_vicina_si(k)
        "«Let it come closer. I want to see.»":
            $ ep2_d27_avanti += 1
            $ segna("ep2_d27_lascia_" + k)
            $ interest(k, 1, "Sara let the thought stay.")
            sp "I don't have to know where it goes. I just have to want to look."
    $ via_cg()
    return

label ep2_d27_troppo_vicina_si(k):
    $ ep2_d27_indietro += 1
    $ segna("ep2_d27_troppo_vicina_" + k)
    $ interest(k, -10, "Sara decided she was getting too close.")
    sp "A step back. Not a door shut. Just a step, while I can still see where I'm standing."
    return

## Volto di Sara secondo quante persone ha dovuto valutare (2, 3, 4, 5 o più; con 0–1 nessun riepilogo),
## poi la riflessione: se si è tirata indietro più spesso, si pente di essere stata un po' troppo disponibile;
## se si è lasciata avvicinare, le piace la nuova sé; a metà, un po' tutte e due. Nessun effetto numerico.
label ep2_d27_resoconto:
    $ _n = ep2_d27_indietro + ep2_d27_avanti
    $ segna("ep2_d27_valutati", _n)
    if _n < 2:
        return
    if _n == 2:
        $ cg("Close-up of Sara at her desk, eyebrows raised in mild surprise, lips pressed together as if counting on her fingers, a faint blush", "images/cg/ep2/d27_a5_facce_2.webp")
        sp "Two. Two people I had to stop and think about. Two is... two is a lot, for me. Two is one more than I was supposed to have."
    elif _n == 3:
        $ cg("Close-up of Sara at her desk, eyes wide, one hand over her mouth, cheeks pink, half shocked and half trying not to laugh", "images/cg/ep2/d27_a5_facce_3.webp")
        sp "Three. Three people. When did that happen? I was looking the other way, and it happened three times."
    elif _n == 4:
        $ cg("Close-up of Sara at her desk with both hands pressed to her burning cheeks, eyes squeezed shut, mouth open in a silent 'oh no', very flustered", "images/cg/ep2/d27_a5_facce_4.webp")
        sp "Four. Four. I've got four people in my head and one boyfriend in the next room. Who even is this woman?"
    else:
        $ cg("Sara slumped forward on the desk, her head resting sideways on her folded arms, eyes squeezed shut, cheeks flushed, laughing helplessly with embarrassment", "images/cg/ep2/d27_a5_facce_5.webp")
        sp "Five. Five, at least. I've stopped counting because counting makes it worse."
        sp "A month ago I'd have said I was the most boring woman in this city. Apparently the city disagrees."

    if ep2_d27_indietro > ep2_d27_avanti:
        $ segna("ep2_d27_resoconto", "pentita")
        sp "I've been... available. That's the word. A bit too available. Smiling at everyone, saying yes before I'd heard the question."
        sp "I don't want to be the girl who lets everything happen to her. I want to choose. So I'm choosing to slow down."
    elif ep2_d27_avanti > ep2_d27_indietro:
        $ segna("ep2_d27_resoconto", "felice")
        sp "And the strange thing is... I'm not sorry. I keep waiting to feel sorry, and instead I feel awake."
        sp "This new me says yes and sees what happens. I like her. I like her a lot more than I expected."
    else:
        $ segna("ep2_d27_resoconto", "a_meta")
        sp "Some doors I've closed a little. Some I've left wide open. I'm not sure I'd make the same choices tomorrow."
        sp "Maybe I've been a bit too available. Maybe I just like being wanted. Maybe it's both, and that's allowed."
    $ via_cg()
    return

label ep2_d27_pensa_daniel:
    if ep2_d24_appuntamento == "daniel" and fatto("ep2_d24_spalla"):
        $ cg("Daniel kissing Sara's hair at the jazz club", "images/cg/ep2/d24_n6_capelli.webp")
        sp "Daniel. The jazz club. His mouth in my hair, and a whole room that stopped existing."
        sp "He could have any woman in this city. He keeps choosing me, out loud, in front of people. I like being chosen like that more than I should say."
    elif ep2_d24_appuntamento == "daniel":
        $ cg("Sara and Daniel at the jazz club", "images/cg/ep2/d24_n5_spettacolo.webp")
        sp "Daniel. The jazz club. The way he waited while I chose to stay beside him, and how easily I kept wanting another song."
        sp "He could have any woman in this city. He keeps choosing me, out loud, in front of people. I like being chosen like that more than I should say."
    else:
        $ cg("Daniel raising his glass at his own table while Josh is laughed at", "images/cg/ep1/d3_11_daniel_brinda.webp")
        sp "Daniel. His house, his wine, his jokes, and [nome_compagno] laughing at them because he had to."
        sp "Arrogant. I keep saying it. I keep thinking about him while I say it, which is annoying."
    call ep2_d27_troppo_vicina("daniel")
    return

label ep2_d27_pensa_jacob:
    if fatto("jacob_1_rivalutato"):
        $ cg("Jacob at the jukebox in his empty bar", "images/cg/ep2/jacob1_04_jukebox.webp")
        sp "Jacob. The empty bar, the jukebox, the good memories he chose for me and the bad ones I brought myself."
        sp "Four years, and a lighthouse, and I let him tell it nicely. I'm not sure what that says about me."
    else:
        $ cg("Jacob arriving at the bar the night they met again", "images/cg/ep2/d19_22_jacob_arriva.webp")
        sp "Jacob. Shaved head, same grin. Four years of my life walking back into a bar as if it had stepped out for cigarettes."
    if fatto("ep2_d26_foto_reazione") == "nostalgia":
        sp "And the girl in Joanie's album. I said I missed her. I wasn't lying."
    elif fatto("ep2_d26_foto_reazione") == "presente":
        sp "And the girl in Joanie's album. I said I liked who I am now. I still do. Mostly."
    call ep2_d27_troppo_vicina("ex")
    return

label ep2_d27_pensa_simon:
    if fatto("simon_coppia_fatto"):
        $ cg("Sara and Simon training in sync at the gym", "images/cg/ep2/d25_h4_sincronia.webp")
        sp "Simon. Training next to him like an equal, the music up, the two of us on the same count."
    else:
        $ cg("Simon spotting Sara on her last rep", "images/cg/ep2/d23_e3_ultima_ripetizione.webp")
        sp "Simon. One more rep. Always one more, and somehow I've always got it."
    sp "My arms are different. The way I walk up the stairs is different. He did that, and he never once made it about him."
    call ep2_d27_troppo_vicina("simon")
    return

label ep2_d27_pensa_darius:
    if ep2_d24_appuntamento == "amico":
        $ cg("Sara and Darius walking the long way by the river", "images/cg/ep2/d24_r2_via_lunga.webp")
        ## N-226: l'abbraccio sull'angolo è una scelta del 24, e lui le batte la schiena «like a brother».
        if fatto("ep2_d24_abbraccia_darius"):
            sp "Darius. The long way by the river, and a hug on the corner. Two pats on the back, like a brother. I keep wondering why I counted them."
        else:
            sp "Darius. The long way by the river, and a salute on the corner, very serious, until he ruined it by laughing."
    else:
        $ cg("Darius reading at the café table", "images/cg/ep2/d24_b1_darius_libro.webp")
        sp "Darius. A book open at the café, and a game about what people don't say. He's good at that game. Too good."
    sp "[nome_compagno]'s best friend. He's always been there, like a piece of furniture. Since when do I notice furniture?"
    call ep2_d27_troppo_vicina("amico")
    return

label ep2_d27_pensa_magnus:
    $ cg("Magnus delivering his verdict on her fifty pages", "images/cg/ep2/d23_c1_magnus.webp")
    sp "Magnus. He read my fifty pages and talked about them as if they were going to exist. In shops. With my name on them."
    sp "A whole world I've only seen through the window of that office. He keeps leaving the door open a crack."
    call ep2_d27_troppo_vicina("editore")
    return

label ep2_d27_pensa_barbara:
    $ cg("Barbara and Sara the moment the intern contract is signed", "images/cg/ep2/d17_barbara_firma_04_firmato.webp")
    sp "Barbara. Not the owner of the paper. Barbara, the person. The theatre, the 'darling', and underneath it, someone who notices everything."
    sp "I signed. I'm one of her girls now. I still don't know exactly what that means, and I still want to find out."
    call ep2_d27_troppo_vicina("capa", False)
    return

## Roberta e Jessica: sempre, indipendentemente dallo stage (piano del 28/11); nessun percorso, solo pensiero.
label ep2_d27_pensa_redazione:
    ## N-227: la CG del giorno 19 mostrava il cuore di Roberta; qui serve quello di Jessica, uguale a quello di Roberta.
    $ cg("Jessica in her new red dress with the little gold heart pendant at her throat", "images/cg/ep1/d4_03_jessica_vestito.webp")
    sp "Roberta, with her cappuccino and her questions. And Jessica."
    sp "Jessica, who walked into Barbara's office one girl and came out another, and seems happier than anyone I know. And that little gold heart round her neck, the same as Roberta's."
    sp "Everybody at the paper pretends not to see it. I can't stop seeing it."
    $ via_cg()
    return

label ep2_d27_pensa_howard:
    ## In divisa solo se Sara ha fatto davvero almeno una faccenda da cameriera (Jody 06/12).
    if sara_cameriera:
        $ cg("Sara helping Howard with the housework in her uniform", "images/cg/ep2/howard_faccenda_01_classica.webp")
        sp "Howard. The apron, the little jobs, the way he says 'thank you' as if nobody had said it to him in years."
        sp "Somebody has to look after him. And I like being the one he waits for. I like it more every time."
    else:
        $ cg("Howard putting the shopping away with Sara", "images/cg/ep2/howard_aiuto_normale.webp")
        sp "Howard. The neighbour with the cups, the bulbs and the stories. Lonely, and a bit much, and kind in his odd way."
        sp "Poor man. I keep saying poor man. I keep going back."
    call ep2_d27_troppo_vicina("howard")
    return

label ep2_d27_pensa_joanie:
    if sara_bad_girl:
        $ cg("Sara and Joanie as partners in crime, the bad girl night", "images/cg/ep2/d19_24_bad_girl.webp")
        sp "Joanie. My bad influence. The one who hands me the lipstick and the excuse and the courage, all at once."
        sp "With her I'm the girl who says yes first and thinks about it later. I didn't know I had that girl in me."
    else:
        $ cg("Joanie laughing on her rug with a glass of wine", "images/cg/ep2/d26_e1_joanie.webp")
        sp "Joanie. My oldest friend. She knows me better than I do, and she enjoys it far too much."
    call ep2_d27_troppo_vicina("amica", False)
    return

label ep2_d27_pensa_inchiesta:
    if fatto("inchiesta_abbandonata"):
        $ cg("The threatening envelope on Sara's keyboard", "images/cg/ep2/d26_b2_busta.webp")
        sp "Nadia. I let her go. Four lines, and then an envelope, and I let her go."
        sp "It was the right choice. It's allowed to be the right choice and still feel like a door I didn't open."
    elif fatto("inchiesta_dawn_cliente"):
        $ cg("Dawn afraid on the bench by the river", "images/cg/ep2/d26_h3_dawn_paura.webp")
        sp "Nadia. And the woman before her, and a rich client nobody can name. Dawn was frightened. I was frightened for her."
        sp "Somebody with money and a nice car. That's not much. It's more than I had on Monday."
    else:
        $ cg("Sara's notebook open on the investigation", "images/cg/ep2/d23_b1_taccuino.webp")
        sp "Nadia. Twenty-six, four lines in the paper. I said I'd look into it, and I'm still looking."
    $ via_cg()
    return

## Josh per ultimo (Jody, 02/12): testo secondo l'Interest; «I love him.» Josh +10 · «not like it used to be» nessun effetto.
label ep2_d27_pensa_josh:
    $ cg("Josh at home, glasses pushed up, smiling at her", "images/cg/ep2/d23_g2_josh.webp")
    if interest_josh >= 60:
        sp "And [nome_compagno]. Asleep in the next room with one sock on. After all this time, he's still the easiest thing in my life."
    elif interest_josh >= SOGLIA_GENTILE_CON_JOSH:
        sp "And [nome_compagno]. Asleep in the next room. I love him. I'm sure I do. I just have to say it to myself a little more often than I used to."
    else:
        sp "And [nome_compagno]. Asleep in the next room. I lie next to him at night and think about other rooms. When did that start?"
    menu:
        sp "[nome_compagno]."
        "«I love him.»":
            $ interest("josh", 10, "Sara told herself she loves him, and meant it.")
            sp "I love him. Whatever else is going on in my head, that's still true. It's still mine."
        "«It's not like it used to be.»":
            $ segna("ep2_d27_josh_non_come_prima")
            sp "It's not like it used to be. Nobody did anything. It just wore thin."
    $ via_cg()
    return

## Chiusura allegorica (Jody, 02/12): due Sare allo specchio. Sorridere Corruption +1 · «the good girl» Corruption −10.
label ep2_d27_specchio:
    $ cg("Allegorical watercolour: Sara in her cream jumper facing the bathroom mirror; her reflection is another Sara in black, hair loose, confident, smiling back at her with a knowing half-smile; soft morning light", "images/cg/ep2/d27_a2_specchio.webp")
    n "She goes to the bathroom to splash her face, and for a second the girl in the mirror doesn't look like she's just woken up."
    n "She looks like she's been up for hours. Like she's been waiting."
    sp "Hello, you."
    menu:
        sp "She's smiling. She knows something I don't. Or something I won't."
        "Smile back.":
            $ corruption(1, "Sara smiled back at the girl in the mirror.")
            $ cg("Sara in the bathroom mirror smiling back at her darker reflection, both of them smiling the same smile", "images/cg/ep2/d27_a3_sorride.webp")
            n "Sara smiles back. For a moment it's the same smile, on both of them."
        "Turn off the light. «From now on, I'm the good girl.»":
            $ segna("ep2_d27_brava_ragazza")
            $ corruption(-10, "Sara promised herself she'd be the good girl from now on.")
            $ cg("Sara's hand on the bathroom light switch, the mirror going dark, her own face calm and decided", "images/cg/ep2/d27_a4_luce.webp")
            n "She turns the light off. In the dark the mirror is just a mirror."
            sp "From now on, I'm the good girl. I've done enough looking."
    $ via_cg()
    return


## --- Mattina · il favore di Hugo (calendario, nuovo 7; Jody 02/12) -------------------------------------
## Tono ordinario, nessuna scelta, nessun numero, nessun accenno all'SMS della notte.

label ep2_d27_hugo:
    $ vai("casa", "Home — Saturday, 11 a.m.")
    $ cg("Sara at her desk on the phone, laptop open, attaching a file to an email, a faint smile", "images/cg/ep2/d27_b1_hugo_telefono.webp")
    n "At eleven the phone rings. A number she knows now, even if she still hasn't saved it."
    hugo "Sara. Samantha wants the speech for the bank's newsletter. Somebody took photographs, apparently. It's to be an article."
    ## N-225: se il 25 Sara gli ha mandato il discorso da casa, Hugo l'ha stampato e ha cancellato la mail.
    if fatto("ep2_d25_hugo_discorso_inviato"):
        hugo "I printed what you sent me, wrote on it, and deleted the email. I don't keep things I've read."
        hugo "Send it again."
    else:
        hugo "I haven't got the file. You have."
    s "I can send it now."
    hugo "Send it to me. Not to [nome_compagno]. He'll lose it."
    n "He hangs up before she can say goodbye. She sends the file anyway, with a goodbye in it."
    $ via_cg()
    return


## --- Pomeriggio · Tess al mercatino (Jody, 02/12) ----------------------------------------------------
## Conoscenza comune che crede Sara e Jacob ancora insieme. Correggerla Confidence +1. Sblocca l'argomento
## telefonico ex_t5 con Jacob fino al 28 (tools/telefono/ex.txt).

label ep2_d27_tess:
    $ vai("strada", "The Saturday market — 3 p.m.")
    $ ambiente(None)
    $ cg("Saturday street market in the afternoon: Sara at a stall choosing a bottle of wine, a woman in her thirties with tattooed forearms and a bleached crop calling her name from the next stall, delighted", "images/cg/ep2/d27_c1_tess.webp")
    n "Sara is choosing between two bottles of wine she can't tell apart when somebody shouts her name across the market as if it's still 2 a.m. somewhere."
    tess "Sara? Sara Collins! Oh my God. It is you. You've done something to your hair."
    n "Tess. The bar at the gigs, the one with the sticky floor and the jukebox that only took coins from one country. Tess, who used to give her free shots for the leather jacket."
    s "Tess! I haven't seen you in..."
    tess "Years! How's Jacob? You two still at it? I always said you'd end up married or in prison."
    $ segna("ep2_d27_tess")
    menu:
        sp "She thinks we're still together. She thinks the girl in the album is standing in front of her."
        "«We broke up. Years ago.»":
            $ segna("ep2_d27_tess_corretta")
            $ confidence(1, "Sara put Tess straight about Jacob.")
            s "We broke up. Years ago. I'm with someone else now. Someone good."
            tess "No! Oh, love. Well. His loss. It was always going to be his loss."
        "Let it go with a smile.":
            s "Oh, you know Jacob."
            tess "God, do I."
            if fatto("jacob_1_rivalutato"):
                tess "Tell him he still owes me for a jukebox."
    if fatto("ep2_d26_foto_reazione") == "nostalgia":
        sp "For a second I wanted to be the girl she remembers. Just for a second. Just to see if she still fits."
    n "Tess hugs her, smelling of incense and fried onions, and is gone into the crowd. Sara buys the wrong bottle and doesn't mind."
    $ via_cg()
    return


## --- Sera · uscita a quattro al bowling (I13; Jody, 02/12) ------------------------------------------------
## Mark rassicura Josh in buona fede, Mark non sa niente: Susp −3 solo con Suspicion > 0; scuse di Mark se il 24
## aveva parlato. Bagno con Joanie: Tess e Jacob Joanie +2, Corr +1. Simon e Joanie: solo un pensiero.

label ep2_d27_bowling:
    $ vai("locale", "The bowling alley — Saturday, 8:30 p.m.")
    $ musica("locale")
    $ cg("Bowling alley with a small pub at the back on Saturday night: Josh and Mark at the lane in borrowed shoes high-fiving, Sara and Joanie at the table behind them with drinks, laughing", "images/cg/ep2/d27_d1_bowling.webp")
    n "Mark picked the bowling alley. Mark is very proud of having picked the bowling alley."
    mark "Rented shoes. Cheap beer. Neon. This is what Saturday night was invented for."
    ch "He's been practising. In the hallway. With an orange."
    n "[nome_compagno] gets a strike on his second frame and turns round with both arms up, and for a moment he looks about twelve. Sara claps before she knows she's doing it."
    $ via_cg()

    if josh_suspicion > 0:
        $ cg("Mark and Josh at the ball return, Mark's hand on Josh's shoulder, talking seriously, seen from the table by Sara", "images/cg/ep2/d27_d2_mark_josh.webp")
        n "Later, waiting for the balls to come back, Mark and [nome_compagno] stand close together, and their voices drop. Sara catches it in pieces over the music."
        if fatto("ep2_d24_mark_parla"):
            mark "And that thing I said on Wednesday. About seeing her in town. Mate, I'd had three beers. It could've been anyone."
        c "...I know. I know. It's just... sometimes I feel like I'm the last to know things."
        mark "Trust her, man. Look at her. She's here. She's laughing at your terrible shoes. That's a woman who's here."
        $ suspicion(-3, "Mark told him to trust her.")
        n "[nome_compagno] looks over at her. Sara waves. He waves back, and something in his shoulders lets go."
        if fatto("ep2_d17_ha_guardato_joanie_simon") or fatto("ep2_d25_visto_joanie_simon"):
            sp "Trust her. Mark says it as if it's simple. Mark, whose girlfriend I've seen in the gym office with Simon."
            n "Joanie, next to her, is laughing at something on her phone. Sara looks at her and says nothing."
    else:
        n "Later, Mark and [nome_compagno] argue happily about the scoring, which neither of them understands."
    $ via_cg()

    call ep2_d27_bagno
    $ cg("The four of them leaving the bowling alley at night, Josh with his arm round Sara, Mark carrying Joanie's shoes, everyone laughing", "images/cg/ep2/d27_d4_uscita.webp")
    n "Joanie wins, somehow, with a score that Mark says is mathematically impossible. They leave arguing about it on the pavement."
    $ via_cg()
    return

label ep2_d27_bagno:
    $ cg("The bowling alley ladies' room: Joanie redoing her lipstick at the mirror, Sara leaning against the sink next to her, both grinning in the reflection", "images/cg/ep2/d27_d3_bagno.webp")
    ch "Right. Two minutes, no men. Report."
    if ep2_d31_appuntamento:
        ch "And don't think I've forgotten Wednesday. Fate. Wednesday. I'm just saying."
    menu:
        sp "She's looking at me in the mirror like she already knows there's something."
        "Talk about something else.":
            s "There's nothing to report. Mark's going to pull a muscle, that's the news."
            ch "Liar. Fine. I'll get it out of you on Wednesday."
        "Tell her about Tess, and Jacob.":
            $ segna("ep2_d27_bagno_racconta")
            $ interest("amica", 2, "Sara told her about Tess and Jacob.")
            $ corruption(1, "Sara told Joanie someone still thinks she's with Jacob.")
            s "I ran into Tess today. From the gigs. She thinks I'm still with Jacob."
            ch "Stop. Stop it. And did you tell her you weren't?"
            if fatto("ep2_d27_tess_corretta"):
                s "Of course I did."
                ch "Of course you did. Shame."
            else:
                s "I... didn't, actually."
                ch "Oh, Sara. Oh, that's delicious."
            n "Joanie's eyes in the mirror are shining. She caps the lipstick very slowly, as if she's saving the moment."
    return


## --- Notte · telefono (Jody, 02/12: 23:30–00:00) -----------------------------------------------------

label ep2_d27_notte:
    $ vai("camera", "Home — Saturday night")
    $ musica("notte")
    $ cg("Sara in bed late at night, Josh asleep beside her with one arm over her, her phone lighting her face", "images/cg/ep2/d27_e1_notte.webp")
    n "[nome_compagno] falls asleep in the time it takes her to take her earrings off, one arm across her, heavy and warm."
    n "Half past eleven. Her feet still smell faintly of rented shoes."
    $ via_cg()
    call telefono_minuti_sessione(23 * 60 + 30, 24 * 60, "Go to sleep")
    return
