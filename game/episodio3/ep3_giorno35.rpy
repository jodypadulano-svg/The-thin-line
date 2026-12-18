## Domenica 35 · «Friends Who Stay». Scheda: docs/narrative/giorno35-scheda-2026-12-12.md (Q&A e battute, Jody 12/12/2026).
## Pranzo da Hugo e Samantha (Greene, i tre ordini di Hugo con «Yes, Hugo.», la carezza con interest_hugo >= 12),
## l'abito del gala (abito_gala del 34), il ricevimento per Richard Greene nella villa di Magnus: arrivo, Greene,
## Lily e il flashback di Sara e Josh, il momento in giardino con Daniel (solo B e C), il brindisi, gli sfottò
## dell'alleanza, Greene al buffet, il ballo, il capannello, la spilla di Magnus. Taxi e letto. Niente telefono.
## Stati di Daniel sui fatti (nodi dell'11/12): A nessuna uscita serale, B uscita senza bacio, C bacio_daniel.
## Le CG nuove sono segnaposti con la didascalia finché non arrivano le immagini. Dalla console: jump debug_d35

define lily = Character("Lily", color="#f3d6e4")
define greene = Character("Richard Greene", color="#c8c2a8")

init python:
    def ep3_d35_stato_daniel():
        """A: nessuna uscita serale con Daniel; B: almeno un'uscita, nessun bacio; C: primo bacio già avvenuto."""
        if fatto("bacio_daniel"):
            return "C"
        if (store.ep2_d24_appuntamento == "daniel" or fatto("ep3_d31_primo") == "daniel"
                or fatto("ep3_d31_secondo") == "daniel" or fatto("daniel_appuntamento_2")):
            return "B"
        return "A"

    def d35_nero():
        return store.abito_gala == "nero"

    def d35_abito():
        """L'abito del gala per le didascalie (regola del 12/12 per il nero: side boob e nipple contour)."""
        if d35_nero():
            return ("a long body-hugging black jersey gown with a high halter neck, bare shoulders and bare back, "
                    "two side slits up to the hip, a hint of side boob at the low armholes and the faint contour of "
                    "her nipples under the clinging jersey")
        return "a long flowing powder-blue crêpe gown with a modest square neckline and long sleeves with ruffled cuffs"

    def d35_img(nome):
        """CG con doppia variante d'abito: d35_<nome>_azzurro / d35_<nome>_nero."""
        if nome == "r5_calice" and not d35_nero():
            return "images/cg/ep3/d35_r5_calice_azzurro_v2.webp"
        return "images/cg/ep3/d35_%s_%s.webp" % (nome, "nero" if d35_nero() else "azzurro")

    def d35_sfotto():
        return fatto("ep3_d35_sfotto") or 0


label ep3_d35:
    $ episodio = 3
    call nuovo_giorno(35, "Friends Who Stay")
    $ _d35_stato = ep3_d35_stato_daniel()
    $ segna("ep3_d35_stato_daniel", _d35_stato)

    $ fascia_corrente = FASCE.index("mattina")
    call ep3_d35_mattina

    $ fascia_corrente = FASCE.index("pranzo")
    call ep3_d35_pranzo

    $ fascia_corrente = FASCE.index("lavoro")   ## fascia diurna: la domenica non si lavora
    call ep3_d35_abito

    $ fascia_corrente = FASCE.index("sera")
    call ep3_d35_arrivo
    call ep3_d35_greene
    call ep3_d35_lily
    if _d35_stato != "A":
        call ep3_d35_giardino
    call ep3_d35_brindisi
    call ep3_d35_buffet
    call ep3_d35_ballo
    call ep3_d35_capannello
    call ep3_d35_magnus

    $ fascia_corrente = FASCE.index("notte")
    call ep3_d35_rientro
    call ep3_d35_letto
    $ ambiente(None)
    $ musica(None)
    $ luogo_corrente = ""
    return


## --- Mattina · l'abito nella velina --------------------------------------------------------------------------------

label ep3_d35_mattina:
    $ vai("camera", "Home — Sunday, 10 a.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The bedroom on Sunday morning: a long gown hanging on the wardrobe door, wrapped in white tissue paper; Josh in a T-shirt reaching a curious hand towards the tissue; Sara in a soft jumper and jeans, smiling, about to stop him", "images/cg/ep3/d35_a1_velina.webp")
    n "Sunday. The dress hangs on the wardrobe door in its tissue paper, like something that hasn't decided yet whether to be worn."
    c "Can I look?"
    s "After lunch."
    c "Mum's going to ask what you're wearing tonight. What do I say?"
    s "Say «a dress»."
    c "She'll know I don't know."
    s "Then she'll know you're telling the truth."
    n "He goes off to iron his good shirt. He irons it for twenty minutes. It was fine before he started."
    $ via_cg()
    return


## --- Pranzo · casa di Hugo e Samantha ------------------------------------------------------------------------------
## Solo loro quattro (nessun segnale I7). Greene: dare ragione a Hugo +2 nascosto, dire la sua Confidence +1.
## Poi tre ordini di Hugo (A6: esegue e dice «Yes, Hugo.»); a ogni passo si può smettere: chiusura fredda.

label ep3_d35_pranzo:
    $ vai("casa_barnett", "The Barnetts' house — Sunday lunch, 12:30")
    $ musica("casa")
    $ cg("The Barnetts' dining room at Sunday lunch: a tall pendulum clock against the wall, a roast leg of lamb on the table; Hugo at the head carving, Samantha at his right, Sara in a soft jumper and jeans and Josh in his good shirt opposite", "images/cg/ep3/d35_p1_tavola.webp")
    ## N-238: l'orologio avanti di quattro minuti è quello dei genitori di Sara (giorno 28).
    n "The Barnetts' dining room has a tall clock that Hugo winds himself every Sunday, before anyone else is up. Nobody else is allowed to touch it."
    samantha "Just the four of us today. I've done the lamb the way you like it, Sara. [nome_compagno] says you never get it at home."
    c "I do it! I do it sometimes."
    samantha "He burns it sometimes."
    hugo "And tonight. This party of yours."
    c "Richard Greene's. Magnus invited Sara. And me. Both of us."
    n "Hugo cuts his lamb into very even pieces before he answers."
    hugo "Greene banks with us. Has done for twenty years. I've had lunch with him four times."
    sp "Four times. He's counted. And he hasn't been asked tonight."
    hugo "Now there's a man nobody handed anything to. One room, five people. Built it with his hands."
    hugo "That's the whole secret, and nobody wants to hear it. A man who's born with nothing and stays with nothing hasn't tried hard enough."
    samantha "Hugo. Some people try all their lives and the rain still comes in."
    hugo "Then they should have built a roof."
    samantha "With what, darling? Their hands?"
    n "She says it warmly, the way you'd straighten someone's collar. [nome_compagno] opens his mouth. Then he puts a potato in it."
    sp "He agrees with her. He's always agreed with her. He's never once said so at this table."
    hugo "Sara. You're the journalist. Tell my wife."
    if inchiesta_attiva():
        sp "The whole paper's been talking about him all week. Everybody tells it the same way."
    else:
        sp "Eleven profiles. Eleven times the same staircase."
    menu:
        sp "Everyone's looking at me. Even the lamb."
        "Agree with Hugo.":
            $ segna("ep3_d35_hugo_greene", "ragione")
            $ interest_hugo += 2
            s "He did start with one room. Everyone who's written about him says so."
            hugo "There. From the press."
            n "Hugo lifts his glass an inch towards her. It's a very small thing. It goes through her like something warm."
            samantha "Well. I'm outvoted. More lamb, anyone?"
            n "[nome_compagno] looks at his plate as if there were something written on it."
        "Say what you think.":
            $ segna("ep3_d35_hugo_greene", "sua")
            $ confidence(1, "Sara said what she thought at the Barnetts' table.")
            s "I think he worked very hard. I think a lot of people work very hard, and nobody writes eight pages about them."
            samantha "Thank you, Sara."
            hugo "Hm. They teach you that at the newspaper."
            n "He says it pleasantly. He doesn't look at her again until the pudding."
    $ via_cg()
    call ep3_d35_hugo
    return


label ep3_d35_hugo:
    $ segna("ep3_d35_hugo_ordini", 0)
    samantha "[nome_compagno], come and help me with the dishes. Your father doesn't wash, he supervises."
    c "Coming."
    $ cg("The Barnetts' dining room after lunch: Hugo alone at the head of the table with his wine glass, looking down the table; Sara in a soft jumper and jeans alone at her place, half an empty table between them; the kitchen door closed", "images/cg/ep3/d35_p2_soli.webp")
    n "The kitchen door swings shut behind them. The water starts. The clock goes on ticking, loud enough to count by."
    hugo "Not there. Come and sit by me."
    menu:
        sp "It's only a chair."
        "Do as he says.":
            $ interest_hugo += 2
            $ segna("ep3_d35_hugo_ordini", 1)
            s "Yes, Hugo."
            n "She moves. Samantha's chair is still warm."
        "Stay where you are.":
            hugo "Suit yourself."
            n "He picks up the Sunday paper and opens it between them. The conversation is over, and it was never a conversation."
            $ via_cg()
            jump ep3_d35_hugo_chiusura
    $ via_cg()
    $ cg("Sara in a soft jumper and jeans sitting right beside Hugo at the corner of the dining table, their knees close under the tablecloth; Hugo turned towards her, calm and assured", "images/cg/ep3/d35_p3_accanto.webp")
    hugo "Tonight, you'll keep an eye on my son."
    s "On [nome_compagno]?"
    hugo "He gets nervous in good rooms. He talks when he's nervous, and he drinks so he'll stop talking. It's a big evening. I won't have that clot of a boy of mine knock over anything that matters."
    sp "He means the glasses. He doesn't only mean the glasses."
    menu:
        "Do as he says.":
            $ interest_hugo += 1
            $ segna("ep3_d35_hugo_ordini", 2)
            s "Yes, Hugo."
        "«He's not a clot.»":
            s "He's not a clot. He'll be fine."
            hugo "Then you won't need to watch him, will you."
            n "He reaches for the paper. Sara has never been dismissed so politely in her life."
            $ via_cg()
            jump ep3_d35_hugo_chiusura
    hugo "And Daniel Blake will be there."
    s "He's giving the toast."
    hugo "If he talks to you, you listen. Properly. Men like Blake don't talk to be polite. If he takes the trouble, there's something in it."
    menu:
        "Do as he says.":
            $ interest_hugo += 1
            $ segna("ep3_d35_hugo_ordini", 3)
            s "Yes, Hugo."
        "«I'll talk to whoever I like.»":
            s "I'll talk to whoever I like, Hugo."
            hugo "Of course you will."
            n "He says it the way you'd agree with a child about the weather, and turns back to his wine."
            $ via_cg()
            jump ep3_d35_hugo_chiusura
    $ via_cg()
    if interest_hugo >= 12:
        call ep3_d35_carezza
    jump ep3_d35_hugo_chiusura


## La carezza: solo dopo tre «Yes, Hugo.» e con interest_hugo >= 12. Ogni volta che resta ferma: Hugo +2 nascosto,
## Corruption +1. Alla terza il pollice arriva sul labbro. Scostarsi chiude la scena senza effetti.
label ep3_d35_carezza:
    $ segna("ep3_d35_hugo_carezza", 0)
    n "Hugo looks at her for a long moment. Then he lifts his hand, slowly enough that she could move away, and lays it against her cheek."
    $ cg("Close shot: Hugo's broad hand resting against Sara's cheek at the dining table; Sara very still in her soft jumper, eyes lowered, lips slightly parted", "images/cg/ep3/d35_p4_carezza.webp")
    $ suono("battito")
    hugo "Good girl. You understand things. You're the best thing that boy has ever brought into this house."
    n "She can hear her own heart. She's sure he can hear it too."
    menu:
        sp "Move. Or don't."
        "Stay still.":
            call ep3_d35_carezza_ferma
            n "His thumb moves once along her cheekbone, the way you'd test a piece of good cloth."
        "Pull away.":
            jump ep3_d35_carezza_via
    $ suono("battito")
    menu:
        sp "He isn't holding me. I could just turn my head."
        "Stay still.":
            call ep3_d35_carezza_ferma
            n "The thumb comes down, slowly, to the corner of her mouth, and stops there."
        "Pull away.":
            jump ep3_d35_carezza_via
    $ suono("battito")
    menu:
        sp "The water's still running in the kitchen. Still running."
        "Stay still.":
            call ep3_d35_carezza_ferma
            $ via_cg()
            ## Video A (13/12): la carezza arriva alle labbra chiuse e Hugo dice «Open.»; si ferma sulla P5 v2.
            $ filmato("images/video/ep3/d35_hugo_a.webm")
            $ cg("Extreme close-up: Hugo's thumb resting on Sara's closed lips, not pressing, his hand cradling her cheek; her eyes lowered", "images/cg/ep3/d35_p5_pollice_v2.webp")
            n "His thumb rests on her lips. It doesn't press. It just rests there, as if it had asked a question and was prepared to wait for the answer."
            call ep3_d35_pollice
        "Pull away.":
            jump ep3_d35_carezza_via
    $ via_cg()
    return


## Il pollice (Jody, 13/12): dopo la terza volta ferma, tre scelte. Aprire le labbra: Hugo +3, Corruption +1, video B
## («Suck it.»). Succhiare (scelta AMBRA): Hugo +5, Corruption +2, flag ep3_d35_hugo_disponibile (Sara ha fatto capire
## che è disponibile a giocare con Hugo), video C («Good girl.») e D (lei succhia; «We'll have a lot of fun together,
## girl.» / «Yes, Hugo.»). Tenere le labbra chiuse o scostarsi chiude la scena.
label ep3_d35_pollice:
    $ suono("battito")
    menu:
        sp "He asked. He didn't order. I could keep my lips shut and he'd smile all the same."
        "Part your lips.":
            $ segna("ep3_d35_hugo_aperto")
            $ interest_hugo += 3
            $ corruption(1, "Sara parted her lips for Hugo.")
            $ filmato("images/video/ep3/d35_hugo_b.webm")
            $ cg("Close-up: Sara's mouth open, Hugo's thumb at her lower lip, his hand cradling her cheek, her eyes closed", "images/cg/ep3/d35_p5b_pollice_dentro_v2.webp")
            n "His thumb waits at her lower lip. Hugo's voice comes very low, almost kind."
            hugo "Suck it."
            $ suono("battito")
            menu:
                sp "The water's still running in the kitchen. Nobody's coming."
                "Suck." (acceleratore=True):
                    $ segna("ep3_d35_hugo_disponibile")
                    $ interest_hugo += 5
                    $ corruption(2, "Sara sucked Hugo's thumb at the table.")
                    $ via_cg()
                    $ filmato("images/video/ep3/d35_hugo_c.webm")
                    $ cg("Close-up: Sara's lips closed around the tip of Hugo's thumb, her eyes closed, a deep blush, his hand cradling her cheek", "images/cg/ep3/d35_p5c_succhia_v2.webp")
                    ## Scelta unica (Jody, 13/12): non si può rifiutare, ma è il giocatore a premere il tasto.
                    menu:
                        sp "His thumb is still in my mouth. He's watching, and he's waiting to see what kind of girl I am."
                        "Behave like daddy's girl.":
                            pass
                    $ via_cg()
                    $ filmato("images/video/ep3/d35_hugo_d.webm")
                    $ cg("Last frame of the video d35_hugo_d", "images/cg/ep3/d35_hugo_d_fine.webp")
                    n "Her hair is a mess. Her cheeks are burning. She's smiling anyway, and he knows exactly what that smile means."
                "Pull away.":
                    n "She turns her head. His thumb leaves her lips, and Hugo only nods, as if she'd answered a question he'd asked a long time ago."
        "Keep them closed.":
            n "Her lips stay closed. His thumb waits a moment longer. Then Hugo lowers his hand, calm as ever, as if he had asked for nothing at all."
    $ via_cg()
    return

label ep3_d35_carezza_ferma:
    $ segna("ep3_d35_hugo_carezza", fatto("ep3_d35_hugo_carezza") + 1)
    $ interest_hugo += 2
    $ corruption(1, "Sara stayed still under Hugo's hand.")
    return

label ep3_d35_carezza_via:
    s "Hugo."
    n "She turns her face away. His hand stays in the air a moment, then goes back to the tablecloth, as if it had only been reaching for the salt."
    $ via_cg()
    return


label ep3_d35_hugo_chiusura:
    if fatto("ep3_d35_hugo_aperto"):
        $ musica("casa")    ## i filmati del pollice fermano la musica del pranzo
    $ cg("Samantha in the kitchen doorway with a tray of coffee cups, smiling; Sara and Hugo sitting at the dining table, composed", "images/cg/ep3/d35_p6_samantha.webp")
    samantha "Who wants coffee? [nome_compagno]'s broken one of the good cups. Don't tell him I told you."
    if fatto("ep3_d35_hugo_carezza"):
        n "Samantha hasn't seen anything. There wasn't anything to see. Sara's heart doesn't believe a word of it."
    else:
        n "Sara takes a cup she doesn't want, so that her hands have something to do."
    $ via_cg()
    return


## --- Casa · l'abito -----------------------------------------------------------------------------------------------

label ep3_d35_abito:
    $ vai("camera", "Home — Sunday, 4:30 p.m.")
    $ musica("casa")
    $ cg("The bedroom in the late afternoon: Sara in front of the wardrobe mirror wearing " + d35_abito() + "; Josh in the doorway in his good shirt with his tie hanging undone, staring", d35_img("c1_abito"))
    if d35_nero():
        c "Oh."
        n "He sits down on the edge of the bed. He doesn't seem to know he's done it."
        c "Is that... Are you allowed to wear that? To a thing?"
        s "Joanie says people will have to sit down."
        c "I've sat down."
        sp "He looks at the slits, and then higher, and then at the carpet, as if the carpet had said something rude."
    else:
        c "Oh."
        s "Oh good, or oh bad?"
        c "Oh, I'm going to have to be very nice to everybody all night, so they don't think you came with the wrong man."
        sp "He looks at me the way he did at the school disco, when I had a dress on for the first time and he didn't know where to put his hands."
    n "She does his tie for him. She always does his tie for him."
    if fatto("ep3_d35_hugo_ordini") >= 2:
        sp "Keep an eye on him. Yes, Hugo. I've got my eye on him. He's let me do his tie twice."
    if fatto("ep3_d35_hugo_carezza"):
        n "In the mirror she touches her lower lip with her thumb, and takes it away again quickly, as if it were hot."
    $ via_cg()
    return


## --- La villa di Magnus · l'arrivo -------------------------------------------------------------------------------------
## Magnus fa un complimento all'abito; Daniel per stato A/B/C e per abito. Nessuna scelta, nessun punto.

label ep3_d35_arrivo:
    $ vai("villa_magnus", "Magnus's house — Sunday, 5:40 p.m.")
    $ musica("magnus")
    $ ambiente("ristorante")
    $ cg("A long gravel drive at sunset leading to a large old villa with every window lit; a taxi pulling away; Sara in " + d35_abito() + " and Josh in a dark suit on the front steps", d35_img("r1_viale"))
    n "Magnus's house is at the end of a drive long enough to change your mind on. The party started without them. It sounds like money being polite."
    c "How many people do you think are in there?"
    s "All of them."
    $ via_cg()
    $ cg("A grand salon full of guests in evening dress, chandeliers, waiters with trays; Magnus, 71, silver and upright, leaving a group to come towards Sara, who wears " + d35_abito() + ", and Josh in his dark suit", d35_img("r2_magnus"))
    n "Magnus is in the middle of somebody else's sentence. He leaves it there and comes to them."
    ed "Sara. You came."
    if d35_nero():
        ed "Ah. I told you to wear something you couldn't possibly write in. I didn't expect you to take it so personally."
        n "His eyes don't move from her face. It's the most expensive kind of compliment: he lets everyone else do the looking."
    else:
        ed "Blue. Very few women know that a winter sky is something you can wear. You've made the whole room look overdressed."
    ed "[nome_compagno]. Good of you to bring her."
    c "She brought me, really."
    ed "Then she has excellent manners."
    $ via_cg()
    $ cg("In the grand salon Daniel, in an impeccable dinner jacket with a champagne glass, joining Magnus, Josh and Sara, who wears " + d35_abito() + "; Josh straightening up", d35_img("r3_daniel"))
    n "Daniel arrives the way weather arrives: you don't see him cross the room, and then he's there."
    if _d35_stato == "A":
        da "Barnett. You've done very well for yourself tonight. Don't let it go to your head, I'll need it on Monday."
        c "Ha. Yes. Monday."
        sp "[nome_compagno] laughs before Daniel's even finished. He always does."
        if d35_nero():
            n "Daniel's eyes go down and come back up without hurrying. He doesn't pretend they didn't."
            da "Barnett, you didn't tell me she'd be coming armed."
            c "I didn't know! I've only just seen it."
        else:
            da "Sara. Very elegant. You'll make the rest of us look like we're trying."
    elif _d35_stato == "B":
        if fatto("daniel_appuntamento_2"):
            da "Barnett. Sara."
            da "Sensible shoes tonight?"
            c "Are they new?"
            s "They're very sensible."
            sp "He remembers the cobbles. He wants me to know he remembers."
        else:
            da "Barnett. Sara. No saxophones tonight, I checked. I didn't want you comparing."
            c "Comparing what?"
            s "Nothing. A work thing."
            sp "It isn't a work thing. He knows it isn't."
        if d35_nero():
            n "This time he doesn't look away at all. He lets her watch him look."
        else:
            da "Blue. I wouldn't have guessed blue. I'd have been wrong."
    else:
        da "Barnett. Sara. Magnus has been telling everyone about you. I've had to pretend I'd heard of you."
        n "Magnus takes [nome_compagno] by the elbow to introduce him to a man who owns three newspapers and reads none of them. For four seconds, Sara and Daniel are alone in a room of two hundred people."
        da "I hoped I'd see you tonight."
        n "That's all. By the time [nome_compagno] turns round, Daniel is talking about interest rates."
        if d35_nero():
            sp "He hasn't looked below my chin once. That's how I know he's thinking about nothing else."
        else:
            sp "Four seconds. I've been counting them since."
    n "Magnus watches all of this with the face of a man reading a menu in a language he speaks perfectly."
    $ via_cg()
    return


## --- Richard Greene ------------------------------------------------------------------------------------------------------
## Prima apparizione. Il cerchio nero sul polso sinistro si vede nella CG, senza commento (canone The Circle).

label ep3_d35_greene:
    $ cg("By a great marble fireplace Magnus introduces Sara, in " + d35_abito() + ", and Josh to Richard Greene, 56, silver-haired, shorter than expected, with an easy unpretentious smile", d35_img("r4_greene"))
    ed "Come. Richard is pretending not to be the reason we're all here. Let's ruin it for him."
    n "Richard Greene is shorter than his photograph and laughs more. He shakes [nome_compagno]'s hand first, which nobody ever does."
    ed "Richard, Sara Collins. She writes for Barbara Dupont's paper, and one day she'll write a book I'll be very cross to have read in someone else's catalogue."
    greene "A journalist and a novelist. That's two separate ways of not believing a word I say."
    s "Our paper's doing eight pages on you this week."
    greene "I know. Barbara rang to tell me, which is how I know they'll be kind."
    $ via_cg()
    $ cg("Richard Greene by the fireplace raising his champagne glass towards Sara with a warm smile; on the inside of his left wrist, half hidden by the cuff, a small black circle tattoo, not emphasised", d35_img("r5_calice"))
    greene "I hope you won't only write nice things. It would be terribly boring."
    s "I'd have to find something that isn't nice first."
    greene "Look hard. Everyone's got something. Mine's mostly golf."
    greene "And what do you do, [nome_compagno]?"
    c "I work for Daniel. Daniel Blake. Contracts."
    greene "Then you're the one who actually reads them. God bless you."
    n "[nome_compagno] goes pink to the ears."
    sp "Nobody ever says that to him. He'll be telling his mother for a week."
    $ via_cg()
    return


## --- Lily, la gag e il flashback -----------------------------------------------------------------------------------------
## Lily: giovane donna di Magnus, ruolo ambiguo, età adulta non dichiarata. A4: Josh dice che Sara vince.
## Flashback per tutti: amici d'infanzia, dopo Jacob, la notte di pioggia (Jody, 12/12). Nessun punto.

label ep3_d35_lily:
    $ cg("Magnus in the salon with a young woman beside him: Lily, very slim, with a very large bust, in a tight white dress, smiling with a glass in her hand; Magnus's hand resting low on her hip with easy familiarity", "images/cg/ep3/d35_r6_lily.webp")
    ed "Lily. A glass for Richard, would you. The one he likes, not the one he asks for."
    lily "Of course."
    n "She's young, and very slim, and her dress is doing a great deal of work across the front. Several men have noticed. Lily has noticed them noticing, and doesn't seem to mind at all."
    n "She's back in under a minute with the right glass. Magnus doesn't thank her. She doesn't seem to expect it. If anything, she looks pleased."
    $ via_cg()
    $ cg("Sara, in " + d35_abito() + ", and Josh alone by the canapé table, Josh with a canapé halfway to his mouth, both glancing sideways across the salon at Magnus and Lily", d35_img("r7_tartine"))
    c "She's too pretty for him."
    s "Who is?"
    c "Magnus's girlfriend."
    s "Girlfriend? She's his assistant. He sends her for drinks."
    c "Assistants don't get a hand there."
    s "Some assistants do."
    c "Assistant, eh?"
    s "A very familiar assistant."
    n "Magnus says something. Lily goes and fetches Richard's coat, and then his wife, and then takes the coat back."
    s "Girlfriend, eh?"
    c "A very obedient girlfriend."
    n "[nome_compagno] looks at Lily, then at Sara, then very quickly at his canapé."
    c "For the record. She's very... I mean, she's got a lot of... But you're... Nobody's... I'd just like that noted."
    s "Noted."
    c "I'm saying you win. By miles. I'm saying it badly."
    n "She laughs, the proper laugh, the one that comes out of her nose first. He laughs at her laughing. And for a second the room isn't there."
    $ via_cg()
    call ep3_d35_flashback
    $ musica("magnus")
    $ ambiente("ristorante")
    $ cg("Sara, in " + d35_abito() + ", and Josh alone by the canapé table, Josh with a canapé halfway to his mouth, both glancing sideways across the salon at Magnus and Lily", d35_img("r7_tartine"))
    n "The party comes back: the noise, the glasses, [nome_compagno] still laughing with a canapé in his hand."
    sp "Funny, what a laugh can bring back with it."
    $ via_cg()
    return


label ep3_d35_flashback:
    $ ambiente(None)
    $ musica("tema_principale")
    $ vai("casa", "Before")
    $ cg("Watercolour memory in warm faded tones: two children sitting on a low garden wall, the boy with a plaster on one knee and glasses, holding a girl's book under his arm; the girl with coppery brown wavy hair and freckles, laughing", "images/cg/ep3/d35_f1_muretto.webp")
    n "She's known him since he was a boy with a plaster on one knee and her book under his arm. He was just always there. Like the corner shop. Like weather."
    $ via_cg()
    $ cg("Watercolour memory in warm faded tones: a small untidy flat with half-open moving boxes; young Josh in the doorway holding a saucepan, a light bulb and a DVD; young Sara on the floor among the boxes in an old jumper, red-eyed, starting to smile", "images/cg/ep3/d35_f2_minestra.webp")
    n "After Jacob, Sara stopped answering the phone. [nome_compagno] stopped ringing and just came round instead."
    c "I've brought soup, a light bulb and the worst film ever made. You only have to accept one."
    s "Which one's the joke?"
    c "The soup. I made it."
    n "He never asked what had happened. She told him anyway, a little at a time, over about a month. He listened to all of it as if it were the first time, even the bits that were the third."
    c "Read me something. Not the sad one. The one about the woman who steals the lighthouse."
    s "It isn't finished."
    c "Then read me the bit that is."
    sp "He never tried anything. Not once. I remember thinking it was a strange kind of kindness. I remember it was the only kind I trusted."
    $ via_cg()
    $ cg("Watercolour memory in warm faded tones: a rainy night, young Josh soaked to the knees standing on Sara's doorstep, a DVD protected inside his jacket; young Sara in the open doorway in pyjamas, astonished", "images/cg/ep3/d35_f3_pioggia.webp")
    n "Then came the night it rained sideways. She sent him two words, {i}bad day{/i}, and nothing else."
    n "Forty minutes later he was at her door, soaked to the knees. He'd crossed the whole city. The buses had stopped."
    c "You said bad day."
    s "I didn't say come."
    c "You didn't have to. I've got the film. Move up."
    $ via_cg()
    $ cg("Watercolour memory in warm faded tones: a dark living room lit by the blue glow of a television, rain streaking the window; young Sara asleep with her head on young Josh's shoulder under one shared blanket, Josh awake and very still so as not to wake her", "images/cg/ep3/d35_f4_spalla.webp")
    n "They watched it under one blanket. He didn't put his arm round her. He just let her lean."
    n "Somewhere in the second half she fell asleep on his shoulder. She woke at three with the credits rolling and his jumper still damp under her cheek. He hadn't moved. He didn't want to wake her."
    sp "Oh. Oh no. It's him. It's been him the whole time."
    n "Nothing happened that night. That was the night."
    $ via_cg()
    $ vai("villa_magnus", "Magnus's house — The salon")
    return


## --- Il giardino con Daniel (solo B e C) -------------------------------------------------------------------------------
## In giardino, di nascosto (Q&A 12/12). B azzurro: tensione, nessuna scelta. B nero: flirtare = primo bacio (+3/+2).
## C nero: bacio lungo (+4/+3). C azzurro: bacio (+3/+2). Canzone di Daniel solo nei video; li interrompe una
## voce dalla terrazza. Dopo il bacio, l'alleanza contro Josh (accettare o rifiutare, nessun punto).

label ep3_d35_giardino:
    $ vai("villa_magnus", "Magnus's garden — 6:45 p.m.")
    $ ambiente(None)
    $ musica("daniel_notte")
    n "[nome_compagno] is carried off by Richard Greene, who wants to know what a contract actually says. Sara slips out through the French windows for a minute of air that doesn't smell of perfume."
    $ cg("The villa garden at dusk: a hidden corner behind a tall clipped hedge under an unlit pergola, the lit villa and its terrace far away up the steps; Sara in " + d35_abito() + " turning as Daniel in his dinner jacket steps round the hedge", d35_img("d1_giardino"))
    n "The garden goes down in steps. At the bottom there's a hedge taller than a man, and behind the hedge a pergola nobody has lit. From there the house is just windows, and the party is just a noise."
    da "Hiding?"
    s "Breathing."
    da "In this house it's the same thing."
    if fatto("ep3_d35_hugo_ordini") >= 3:
        sp "If he talks to you, you listen. Yes, Hugo."
    if _d35_stato == "B" and not d35_nero():
        call ep3_d35_giardino_tensione
        return
    if _d35_stato == "B":
        da "I've been trying not to look at you for half an hour. I've been very bad at it."
        menu:
            sp "Nobody can see us here. Nobody at all."
            "Flirt.":
                s "You could stop trying."
            "Don't.":
                s "Then you should practise. You've got a toast to give."
                da "Eleven seconds. I could do it in my sleep."
                call ep3_d35_giardino_dovere
                return
    else:
        da "I keep thinking about that kiss. In meetings. On the phone. It's very bad for business."
        if d35_nero():
            da "And then you walk in wearing that."
            n "His eyes go where everyone's eyes have gone all evening, and stay there, and don't apologise."
            da "Every man in that room has looked at your breasts tonight. I'm the only one who isn't pretending he hasn't."
            $ _d35_dubbio = "He says it as if it were a fact about the weather. My whole skin heard it."
        else:
            da "And you came in blue. As if you'd decided to be good tonight."
            $ _d35_dubbio = "Have I? Decided?"
        menu:
            sp "[_d35_dubbio]"
            "Flirt.":
                s "Then stop thinking about it."
            "Not here.":
                s "Not here, Daniel."
                da "Not here. All right. I can wait. I'm good at it."
                $ via_cg()
                return
    call ep3_d35_bacio
    call ep3_d35_alleanza
    $ via_cg()
    return


label ep3_d35_giardino_tensione:
    da "Blue suits you. It's a colour for women who don't need to be looked at."
    s "Is that a compliment?"
    da "It's an observation. The compliment is that I looked anyway."
    n "He's standing close enough that she can smell his cologne over the wet grass. Neither of them steps back. Neither of them steps forward."
    call ep3_d35_giardino_dovere
    return

label ep3_d35_giardino_dovere:
    n "Up on the terrace, somebody calls his name."
    da "Duty."
    n "He goes back up the steps without hurrying. She stays behind the hedge a little longer."
    sp "Nothing happened. I'd like to know why my hands are shaking, then."
    $ via_cg()
    return


label ep3_d35_bacio:
    $ segna("ep3_d35_flirt_daniel")
    $ _d35_primo = _d35_stato == "B"
    n "The house goes quiet behind the hedge, or she stops hearing it. She can't tell which."
    $ via_cg()
    if _d35_primo:
        $ filmato("images/video/ep3/d35_bacio_daniel_primo.webm")
        $ segna("bacio_daniel")
        $ interest("daniel", 3, "Sara kissed Daniel in Magnus's garden.")
        $ corruption(2, "Sara kissed Daniel for the first time.")
    elif d35_nero():
        $ filmato("images/video/ep3/d35_bacio_daniel_lungo.webm")
        $ interest("daniel", 4, "Sara kissed Daniel again, for a long time.")
        $ corruption(3, "Sara kissed Daniel at the party.")
    else:
        $ filmato("images/video/ep3/d35_bacio_daniel.webm")
        $ interest("daniel", 3, "Sara kissed Daniel again.")
        $ corruption(2, "Sara kissed Daniel at the party.")
    $ segna("ep3_d35_bacio_daniel")
    $ _d35_lungo = (not _d35_primo) and d35_nero()
    if _d35_lungo:
        ## Bacio lungo (C nero, 13/12): il filmato contiene già la voce dalla terrazza e finisce sull'interruzione,
        ## con la mano di lui a un passo dal seno. Qui niente D2, niente rossore, niente seconda voce.
        $ cg("Behind the tall hedge: Sara in " + d35_abito() + " with her back against the ivy, her lips parted, her head turned sharply towards the terrace, one hand gripping Daniel's lapel; Daniel pressed close, one hand braced on the hedge beside her head, the other stopped in the air at her ribs a thumb's width below her bust, his head turned towards the terrace, his jaw tight", "images/cg/ep3/d35_d4_interrotti_nero.webp")
    else:
        $ musica("daniel_notte")
        $ cg("Behind the tall hedge under the dark pergola: Sara in " + d35_abito() + " and Daniel just apart after a kiss, her eyes still closed, his hand straightening his cuff; far away the lit terrace of the villa", d35_img("d2_dopo"))
        n "She forgets the house. She forgets the two hundred people in it. She forgets her own name for a while, and doesn't miss it."
        ## Extra del 13/12 (Jody): dopo il bacio, Sara arrossita vista dagli occhi di Daniel (azzurro e nero).
        $ cg("Close-up of Sara in " + d35_abito() + " seen through Daniel's eyes: flushed freckled cheeks, a shy smile, looking up at him from under her lashes, the lit villa and its terrace blurred behind her", d35_img("d3_rossore"))
        da "You're blushing."
        s "It's dark. You can't possibly see that."
        da "I don't need to see. I know what you look like when you're about to say something you shouldn't."
        n "She opens her mouth. Nothing comes out. The smile comes out instead, and it gives her away."
        $ musica(None, dissolvenza=0.3)
        "Voice" "Daniel? Blake! They're ready for you!"
    n "A voice from the terrace, cheerful and far away. Nobody's coming down. Nobody can see past the hedge."
    n "They come apart anyway. Daniel is straightening his cuffs before she's found her breath."
    if _d35_lungo:
        da "Another two seconds and I'd have finally had my hand on your breast. Remarkable timing. I shall be having a word with whoever that was."
        n "Sara laughs, breathless, and presses a finger to his chest to keep him exactly where he is."
        s "That's enough for today, Mr. Blake."
        da "For today."
    da "My toast."
    s "Stay."
    da "Four minutes, Sara. Then they'll come looking."
    n "He touches the corner of her mouth with one finger, as if to tidy it, and goes back up the steps at his usual pace."
    if _d35_primo:
        $ nota_sara("daniel", "Behind a hedge in Magnus's garden, I kissed him. Two hundred people on the other side.")
    else:
        $ nota_sara("daniel", "Magnus's garden. The second kiss was mine as much as his.")
    $ tappa("daniel", 3)
    if _d35_primo:
        sp "I did that. I'd do it again. I'd have done it again just now, if nobody had called."
    else:
        sp "Twice now. This time I didn't even pretend to decide."
    return


label ep3_d35_alleanza:
    n "At the top of the steps he turns round, as if he'd forgotten something."
    da "Do something for me tonight."
    s "That depends what it is."
    da "Be on my side. Just for tonight. Barnett's going to be very pleased with himself after the toast. Help me take the shine off it."
    s "You want me to make fun of him."
    da "I want you to make fun of him for me. You'll know how. You know him better than anyone."
    menu:
        sp "It's a game. He's asking me to play it with him."
        "«Just for tonight.»":
            $ segna("ep3_d35_alleanza")
            s "Just for tonight."
            da "That's all I ever ask."
        "«No. Not him.»":
            s "No. Not him. Not tonight."
            da "Fair. I'll manage on my own. I usually do."
    return


## --- Il brindisi -----------------------------------------------------------------------------------------------------------
## Sguardo per A/B/C. Con ep3_d32_daniel_brindisi Daniel riconosce il merito a Sara: Daniel +3, una volta sola.
## 1° sfottò solo con l'alleanza: leggero, Daniel +1, Corruption +1; fermarsi chiude l'alleanza.

label ep3_d35_brindisi:
    $ vai("villa_magnus", "Magnus's house — 7 p.m.")
    $ musica(None)
    $ ambiente("ristorante")
    $ suono("calici")
    $ cg("The grand salon: Daniel standing two steps up on the staircase in his dinner jacket, champagne glass raised; two hundred guests turned towards him; Richard Greene laughing; Sara in " + d35_abito() + " and Josh in the second row", d35_img("r8_brindisi"))
    n "Somebody taps a glass with a knife, and two hundred people turn the same way."
    da "Thirty years ago, Richard Greene had an idea and an empty pocket."
    n "He lets it sit there. Somebody laughs, uncertain whether they're meant to."
    da "I could tell you what he's built. You're standing in rather a lot of it. Instead, I'll tell you one thing I've seen him do."
    da "He knows the name of every waiter in this room. Every one. And he asks after their mothers."
    da "To Richard. Who remembers."
    n "The applause starts at the back, where the waiters are, and rolls forward."
    if _d35_stato == "A":
        n "His eyes pass over the room and touch Sara's for exactly as long as they touch everyone else's."
    elif _d35_stato == "B" and not fatto("ep3_d35_bacio_daniel"):
        n "When his eyes reach Sara they smile, for a moment, before his mouth does."
    else:
        n "His eyes find her at once, as if he'd known where she'd be standing, and stay a beat too long."
    if fatto("ep3_d32_daniel_brindisi") and not fatto("ep3_d35_brindisi_merito"):
        $ segna("ep3_d35_brindisi_merito")
        da "One more thing. That wasn't my idea. My first draft was a plaque. Sara Collins told me so, on the phone, and gave me those eleven seconds. Sara. Thank you."
        $ interest("daniel", 3, "Daniel thanked Sara for the toast in front of everyone.")
        $ nota_sara("daniel", "He thanked me for his toast, in front of everyone. Not for the dress. For me.")
        n "Two hundred people turn round to look at her. Not at the dress. At her."
        n "[nome_compagno] claps a beat too late, and then very hard."
        c "You helped him? With the toast?"
        s "On the phone. Only a little."
        c "That's brilliant. That's... You never said."
        sp "I didn't write it. He wanted my eleven seconds, and he said so in front of everyone. In front of all of them."
    $ via_cg()
    if fatto("ep3_d35_alleanza"):
        call ep3_d35_sfotto1
    return


label ep3_d35_sfotto1:
    $ cg("The salon after the toast: Josh beaming with a glass in his hand, talking; Daniel beside him with his hands in his pockets, looking at Sara in " + d35_abito() + "", d35_img("r8b_dopo_brindisi"))
    c "Great toast. Great toast. I told him on Friday, keep it short, nobody listens after a minute—"
    da "Did you, Barnett?"
    n "Daniel isn't looking at [nome_compagno]. He's looking at Sara, and waiting."
    menu:
        sp "Something small. He wants something small."
        "Tease him.":
            $ segna("ep3_d35_sfotto", 1)
            $ interest("daniel", 1, "Sara teased her boyfriend for Daniel.")
            $ corruption(1, "Sara made fun of her boyfriend in front of Daniel.")
            s "He did. He said it in the lift. To the lift."
            n "Daniel laughs, a real laugh, short. [nome_compagno] laughs too, a beat later, louder."
            c "I did say it to the lift. It's a very good listener."
        "Leave it.":
            n "Sara takes a sip of champagne and says nothing. Daniel's eyes rest on her a second longer, then move on."
    $ via_cg()
    return


## --- Greene al buffet -------------------------------------------------------------------------------------------------------
## Chiama un cameriere per nome (l'aneddoto del brindisi). Pochi scambi affabili, nessun indizio dell'inchiesta.

label ep3_d35_buffet:
    $ cg("The buffet table under the chandeliers: Richard Greene with a friendly hand on the arm of a young waiter; Sara in " + d35_abito() + " beside them holding a small plate", d35_img("r9_buffet"))
    greene "Thank you, Tomasz. How's your mother's hip?"
    "Waiter" "Much better, Mr Greene. She's walking to church."
    greene "Tell her she's to walk back as well. Church is the easy half."
    n "The waiter goes off grinning. Greene turns and finds Sara at his elbow with a plate of things too small to eat."
    if fatto("ep3_d35_brindisi_merito"):
        greene "So it was you. Thirty years, and the nicest thing anyone's ever said about me was about waiters."
    else:
        greene "Your Mr Blake had a good line tonight. Somebody must have told him. He's not usually that kind."
    s "Did you really know all their names?"
    greene "I've been a waiter, Miss Collins. You never forget who knew yours."
    s "Can I put that in the paper?"
    greene "You can put anything you like in the paper. Except my golf handicap. That's between me and God."
    $ via_cg()
    return


## --- Il ballo -----------------------------------------------------------------------------------------------------------------
## Sara balla sempre (Q&A 12/12): Josh +2; Daniel +2 e Corruption +1 (ep3_d35_ballo_daniel, sblocca Joanie al 36);
## Magnus +2, Lily guarda. 2° sfottò solo dopo il 1°: Daniel +2, Corruption +2.

label ep3_d35_ballo:
    $ vai("villa_magnus", "Magnus's house — 8:30 p.m.")
    $ ambiente(None)
    $ musica("valzer_ballo")    ## il valzer dell'ensemble sotto tutti e tre i balli (Jody, 13/12)
    $ cg("The grand salon cleared for dancing: a small string ensemble and a grand piano at the far end, the first couples on the floor under the chandeliers", "images/cg/ep3/d35_r10_salone.webp")
    n "They push the tables back. The pianist cracks his knuckles, which seems to be a signal."
    n "Three men are suddenly very close to Sara at once."
    $ via_cg()
    menu:
        sp "One dance. Who gets it?"
        "[nome_compagno].":
            $ segna("ep3_d35_ballo", "josh")
            $ interest("josh", 2, "Sara danced with [nome_compagno].")
            $ cg("Sara in " + d35_abito() + " dancing with Josh in his dark suit, awkward and happy, her head on his shoulder", d35_img("r11a_josh"))
            c "I've been practising. In the kitchen."
            s "With who?"
            c "The mop. The mop led."
            n "He treads on her foot twice and apologises to her shoe. She puts her head on his shoulder anyway. It's an old habit."
            if fatto("ep3_d35_hugo_ordini") >= 2:
                sp "Keep an eye on him. I've got both eyes on him. He's had three glasses and he's still the best man in the room at saying sorry."
        "Daniel.":
            $ segna("ep3_d35_ballo", "daniel")
            $ segna("ep3_d35_ballo_daniel")
            ## Video del ballo (12/12): solo con l'abito nero e solo se l'interesse per Daniel, letto prima dei +2 del ballo,
            ## raggiunge la soglia 60 (scelta di Jody il 13/12, prima 65; senza chat il massimo teorico al ballo è 67, da control_solo_storia.ods).
            $ _d35_ballo_video = d35_nero() and valore_interest("daniel") >= 60
            $ interest("daniel", 2, "Sara danced with Daniel.")
            $ corruption(1, "Sara chose Daniel for the dance.")
            $ cg("Sara in " + d35_abito() + " dancing with Daniel, his palm flat on the small of her back, her hand on his shoulder, their faces close; Josh at the edge of the floor " + ("standing apart with his eyes lowered" if d35_nero() else "giving a thumbs up"), d35_img("r11b_daniel"))
            if _d35_ballo_video:
                $ filmato("images/video/ep3/d35_ballo_daniel.webm", stop_music=False)    ## clip senza audio: continua il valzer
            if _d35_stato == "A":
                da "You dance the way you write, I expect. Carefully, until you forget to."
                n "He leads as if the floor belonged to him. Sara discovers she doesn't mind being led."
            elif _d35_stato == "B" and not fatto("ep3_d35_bacio_daniel"):
                da "You've stopped counting the steps."
                s "Was I counting?"
                da "Out loud. Twice."
                n "She laughs into his shoulder, and his hand moves an inch lower on her back, and stops."
            else:
                n "They don't say anything. They don't need to. His hand on her back is saying it, and her hand on his shoulder is answering."
                sp "Everyone can see us. All anyone can see is a dance."
            if d35_nero():
                n "His palm is flat on her bare back. It's warm. She's very aware of exactly where it is."
            else:
                n "His hand rests on the crêpe at the small of her back. Through the fabric, it feels like no fabric at all."
            if d35_nero():
                n "From the edge of the floor [nome_compagno] watches them and tries very hard not to. He pushes up his glasses, tugs at his tie, looks at the ceiling, looks back. He's far too nervous to pretend otherwise."
            else:
                n "From the edge of the floor [nome_compagno] gives her a thumbs up. He means it kindly."
        "Magnus.":
            $ segna("ep3_d35_ballo", "magnus")
            $ interest("editore", 2, "Sara danced with Magnus.")
            $ cg("Sara in " + d35_abito() + " dancing an old-fashioned slow waltz with Magnus, upright and precise; at the edge of the floor Lily in her tight white dress watching them over her glass, smiling", d35_img("r11c_magnus"))
            ed "I'm seventy-one. I learned to do this when it still meant something."
            s "What did it mean?"
            ed "That you'd let someone decide where you were going for three minutes. Most people can't bear it."
            ed "You dance as if you were being watched. You are. It suits you."
            n "Over his shoulder Sara sees Lily at the edge of the floor, watching them. She isn't jealous. She looks like someone watching a friend open a present."
    $ via_cg()
    if d35_sfotto() == 1:
        call ep3_d35_sfotto2
    return


label ep3_d35_sfotto2:
    $ cg("The edge of the dance floor: Josh red-faced and sweating, loosening his tie; Daniel beside him with his hands in his pockets; Sara in " + d35_abito() + " between them", d35_img("r12_bordo_pista"))
    c "That was... I think I'm getting the hang of it."
    da "Barnett dances the way he reads contracts. Every clause. Out loud."
    menu:
        sp "He's passing it to me."
        "Tease him.":
            $ segna("ep3_d35_sfotto", 2)
            $ interest("daniel", 2, "Sara teased her boyfriend for Daniel again.")
            $ corruption(2, "Sara made fun of her boyfriend at the party.")
            if fatto("ep3_d35_ballo") == "josh":
                s "He trod on me four times. That's a personal best. Usually it's seven, and he apologises to each foot separately."
            else:
                s "He practises in the kitchen. With the mop. The mop leads, and frankly the mop's better at it."
            n "Daniel laughs. [nome_compagno] laughs, and wipes his forehead, and laughs some more."
            c "The mop is very good. I've always said so."
        "Leave it.":
            s "He's getting the hang of it."
            n "Daniel looks at her for a moment with an expression she can't read. Then he goes to find a drink."
    $ via_cg()
    return


## --- Il capannello --------------------------------------------------------------------------------------------------------
## Per tutti. Con il 2° sfottò il confronto esplicito (3°): Daniel +3, Corruption +3; a Josh si spegne il sorriso.

label ep3_d35_capannello:
    $ vai("villa_magnus", "Magnus's house — 9:30 p.m.")
    $ musica("magnus")
    $ ambiente("ristorante")
    $ cg("A knot of guests in dinner jackets laughing around Daniel and Josh; Sara in " + d35_abito() + " at the centre of the circle with a champagne glass", d35_img("r13_capannello"))
    "Guest" "Blake! Is this your man? The one who reads things?"
    da "This is Barnett. He reads things so I don't have to."
    "Guest" "Every firm needs one."
    if d35_sfotto() == 2:
        da "Sara knows us both. Sara, settle it. What's the difference between him and me?"
        n "The circle goes quiet in the pleasant way circles go quiet, waiting for a joke."
        menu:
            sp "Everyone's waiting. Daniel's waiting. [nome_compagno]'s already smiling."
            "Say it.":
                $ segna("ep3_d35_sfotto", 3)
                $ interest("daniel", 3, "Sara took Daniel's side in front of everyone.")
                $ corruption(3, "Sara compared her boyfriend to Daniel, out loud.")
                s "[nome_compagno] reads the contract. Daniel's the reason there's a contract to read."
                n "The circle roars. Someone claps Daniel on the back as if he'd said it himself."
                n "[nome_compagno] laughs with everyone else. Then the laugh goes out of his face, the way a light goes off in a room you aren't in."
                c "That's... Yeah. That's fair. That's fair."
                sp "It was a joke. Everyone laughed. He laughed."
            "Don't.":
                s "The difference? [nome_compagno] laughs at your jokes. I don't."
                n "They laugh anyway. Daniel raises his glass to her, half a toast, half a bow. The game's over, and he knows it."
    else:
        da "Barnett once read a forty-page contract on a Friday night and found the comma that saved us a million. He's been talking about that comma ever since."
        c "It was a semicolon."
        n "Everybody laughs. [nome_compagno] laughs loudest of all."
        sp "He doesn't mind. Or he's decided not to mind. I've never been able to tell which."
    $ via_cg()
    return


## --- Magnus prende Sara da parte -------------------------------------------------------------------------------------------
## La spilla d'oro col sigillo (una chiave): «I give one to friends who stay.». Solo mostrata. Si passa davanti alla
## stanza chiusa della parete delle foto, senza rivelazione. Nessun indizio dell'inchiesta (Q&A 12/12).
## Chiedere chi sono quelle donne Magnus +1, Corruption +1; cambiare discorso nessun effetto.

label ep3_d35_magnus:
    $ vai("villa_magnus", "Magnus's house — 10:15 p.m.")
    $ ambiente(None)
    $ cg("A long corridor of the villa hung with paintings, a closed panelled door on one side; Magnus opening a small leather case in front of Sara in " + d35_abito() + "", d35_img("r14_corridoio"))
    ed "Walk with me. I'd like to show you something, and I'd rather not show the room."
    n "They go down a corridor hung with paintings nobody is looking at. They pass a closed door. Magnus doesn't look at it. Sara doesn't either; there's no reason to."
    n "He takes a small leather case out of his pocket and opens it."
    $ via_cg()
    $ cg("Extreme close-up: inside a small open leather case lined with velvet, a gold pin no bigger than a fingernail shaped like a little key with a crown-shaped bow", "images/cg/ep3/d35_r15_spilla.webp")
    n "A gold pin, no bigger than a fingernail. A little key, with a bow like a crown."
    ed "My seal. I have them made one at a time. I give one to friends who stay."
    s "Lily has one."
    ed "Lily stayed."
    n "He closes the case and puts it back in his pocket. He hasn't offered it. He hasn't not offered it."
    ed "Not tonight. I only wanted you to know they exist."
    $ nota_sara("editore", "His gold pin, a little key. «I give one to friends who stay.» Lily has one.")
    $ tappa("editore", 3)
    $ via_cg()
    $ cg("A long corridor of the villa hung with paintings, a closed panelled door on one side; Magnus opening a small leather case in front of Sara in " + d35_abito() + "", d35_img("r14_corridoio"))
    menu:
        sp "Friends who stay. Who are they?"
        "Ask who these women are.":
            $ segna("ep3_d35_spilla_domanda")
            $ interest("editore", 1, "Sara asked Magnus about his friends who stay.")
            $ corruption(1, "Sara wanted to know about Magnus's circle.")
            s "Who are they? Your friends who stay."
            ed "A cellist. Two writers, one of them good. A woman who restores ceilings and has never once looked down. Lily."
            ed "They come to dinner, and they don't leave early, and nobody asks them to explain themselves. You'd like them. They'd like you more."
            sp "He said it as if there were already a chair with my name on it."
        "Change the subject.":
            s "Your house is beautiful."
            ed "It's a house. The people make it beautiful. When they stay."
    $ via_cg()
    return


## --- Rientro · il taxi -------------------------------------------------------------------------------------------------------
## Josh felice e un po' brillo; dopo il 3° sfottò è silenzioso. Nessuna Suspicion.

label ep3_d35_rientro:
    $ vai("strada", "A taxi — Sunday, 11 p.m.")
    $ musica("notte")
    $ ambiente(None)
    if d35_sfotto() == 3:
        $ cg("The back seat of a taxi at night, city lights sliding across the windows: Josh looking out of his window, silent, still holding Sara's hand on the seat between them; Sara in " + d35_abito() + " looking at him", d35_img("r17b_taxi_silenzio"))
        n "[nome_compagno] looks out of the window the whole way home. He's still holding her hand. He just isn't saying anything with it."
        c "Good party."
        s "Good party."
        n "That's all, for eleven streets."
    else:
        $ cg("The back seat of a taxi at night, city lights sliding across the windows: Josh happy and a little drunk, asleep with his head on Sara's shoulder, his tie loose; Sara in " + d35_abito() + " smiling down at him", d35_img("r17_taxi"))
        n "[nome_compagno] is happy, and a little drunk, and holding her hand on the seat between them as if it were a ticket he'd been told not to lose."
        c "Assistant."
        s "Girlfriend."
        c "Very obedient."
        s "Very familiar."
        c "Greene said God bless me. Richard Greene. God bless me."
        n "Halfway home he falls asleep on her shoulder. It's the other way round, for once."
        if fatto("ep3_d35_hugo_ordini") >= 2:
            sp "I kept an eye on him. He knocked over one glass all night, and it was empty."
    $ via_cg()
    return


## --- A letto · i pensieri ------------------------------------------------------------------------------------------------------
## Solo per i fatti avvenuti. Nessuna scelta, nessun telefono (Q&A 12/12).

label ep3_d35_letto:
    $ vai("camera", "Home — Sunday night")
    $ cg("The dark bedroom: Josh asleep on his back with his glasses still on; Sara awake beside him with her eyes open, the gala gown draped over the chair", d35_img("r18_letto"))
    ## N-239: gli orecchini sono già la notte del 27.
    n "[nome_compagno] gets as far as the pillow, still in his shirt, and is gone. She takes his glasses off for him, folds them, and lies down in the dark with her eyes open."
    sp "Rain. A damp jumper. Three in the morning. I'd forgotten how sure I was."
    if fatto("ep3_d35_hugo_carezza"):
        sp "Hugo's thumb. I keep putting my own there, to see if it feels the same. It doesn't."
    if fatto("ep3_d35_brindisi_merito"):
        sp "Two hundred people turned round to look at me. Not at the dress. At me."
    if fatto("ep3_d35_bacio_daniel"):
        if _d35_stato == "B":
            sp "I kissed him. Two hundred people on the other side of a hedge, and I didn't think about one of them."
        else:
            sp "Twice. And the second time was mine as much as his."
    elif fatto("ep3_d35_ballo") == "daniel":
        sp "His hand on my back. I could still find the exact place in the dark."
    if fatto("ep3_d35_ballo") == "magnus":
        sp "Three minutes of letting someone else decide. It was the most restful thing I've done all year."
    if d35_sfotto() == 3:
        sp "I made a room full of people laugh at him. He laughed too. Then he stopped."
    sp "Friends who stay."
    n "Somewhere outside it's started to rain. Not sideways. Just rain."
    $ via_cg()
    return
