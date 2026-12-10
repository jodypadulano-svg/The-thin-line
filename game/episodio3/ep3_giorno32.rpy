## Giovedì 32 · IN LAVORAZIONE. Solo le due scene obbligatorie della checklist (Jody, 10/12/2026):
## il confronto con Josh sulle bugie (Darius, 24 e 31) e la confidenza a Joanie sul bacio a Daniel.
## La giornata non esiste ancora: ep3_inizio si ferma al 31. Dalla console: jump debug_d32

init python:
    def darius_bugie():
        """I mercoledì in cui Sara era con Darius e ha detto a Josh di essere da Joanie.
        Nei salvataggi vecchi la bugia del 24 o del 31 è la scusa di allora."""
        giorni = []
        if store.ep2_d24_appuntamento == "amico" and (fatto("ep2_d24_darius_bugia") or fatto("ep2_d24_scusa_joanie")):
            giorni.append(24)
        if store.ep2_d31_appuntamento == "amico" and (fatto("ep3_d31_darius_bugia") or fatto("ep3_d31_scusa_joanie")):
            giorni.append(31)
        return giorni


## --- Mattina · Josh ha parlato con Darius -------------------------------------------------------
## Solo se c'è almeno una bugia. Suspicion +2 per bugia, e basta: le tre risposte non spostano altro.

label ep3_d32_darius_confronto:
    $ _bugie = darius_bugie()
    if not _bugie or fatto("ep3_d32_darius_confronto"):
        return
    $ segna("ep3_d32_darius_confronto")
    $ vai("casa", "Home — Thursday, 7:45 a.m.")
    $ musica("casa")
    $ cg("Josh at the kitchen counter in the morning, sliding a mug of coffee across to Sara, who is still in her dressing gown", "images/cg/ep2/d25_a1_colazione.webp")
    n "[nome_compagno] puts the mug by her hand, handle turned her way. Then he doesn't let go of it."
    c "Darius texted this morning. He wanted to know how the dwarf got on."
    if len(_bugie) == 2:
        c "He said you two have had a lovely time, both Wednesdays. He said it like I already knew."
        c "You told me you were at Joanie's. Twice."
    elif _bugie == [31]:
        c "He said you two had a lovely time last night. He said it like I already knew."
        if ep2_d24_appuntamento == "amico":
            c "Last week you told me. Last night you were at Joanie's."
        else:
            c "You told me you were at Joanie's."
    else:
        if ep2_d31_appuntamento == "amico":
            c "He said you two have had a lovely time, both Wednesdays. Last night I knew about. The one before, you told me you were at Joanie's."
        else:
            c "He said you two had a lovely time last Wednesday. He said it like I already knew."
            c "Last Wednesday you told me you were at Joanie's."
    $ suspicion(2 * len(_bugie), "Darius mentioned the evenings Sara had lied about." if len(_bugie) == 2 else "Darius mentioned the evening Sara had lied about.")
    sp "Darius. He wasn't telling on me. He didn't know there was anything to tell."
    s "We're friends, [nome_compagno]. You know we're friends."
    c "I do know. That's the bit I can't work out. It's only Darius. Why would you need to lie about Darius?"
    n "He isn't angry. She could do something with angry."
    menu:
        sp "He's waiting. He actually wants to know."
        "Play it down.":
            $ segna("ep3_d32_darius_risposta", "minimizza")
            s "It was nothing. It didn't seem worth a whole conversation."
            c "Then it would've been a short one."
        "Admit it and say sorry.":
            $ segna("ep3_d32_darius_risposta", "scusa")
            s "You're right. I should have told you. I'm sorry."
            c "Okay."
            n "He nods, and goes on nodding a bit longer than the word needs."
            c "Next time just say it's Darius. I'd have told you to say hi."
        "Get defensive.":
            $ segna("ep3_d32_darius_risposta", "difesa")
            s "Do I have to sign out now, every time I leave the flat?"
            c "No. I never asked you to."
            n "He hadn't. That's what makes it a stupid thing to have said."
    n "He lets go of the mug. He kisses the top of her head on his way to the door, because he always does. It's a little quicker than usual."
    $ via_cg()
    return


## --- Pausa pranzo · Joanie e il bacio ------------------------------------------------------------
## Scena approvata da Jody il 10/12: trama obbligatoria, solo se il 31 Sara ha baciato Daniel.
## «I don't know.» Joanie +1 · «Yes.» Joanie +1, Daniel +1, Corruption +1.

label ep3_d32_joanie_bacio:
    if not fatto("ep3_d31_bacio_daniel") or fatto("ep3_d32_joanie_bacio"):
        return
    $ segna("ep3_d32_joanie_bacio")
    $ vai("strada", "The café opposite the newsroom — Thursday, lunch")
    $ ambiente("caffe")
    $ musica("casa")
    $ cg("The café opposite the newsroom at lunchtime: Joanie leaning far across the small window table towards Sara, eyes shining, her sandwich forgotten; Sara looking down at her cup with a smile she's trying to hide")
    ch "I got you the cheese one. Why have you got a face on?"
    s "I haven't got a face on."
    ch "You've got Daniel's face on. How was it?"
    s "It was nothing."
    n "She nearly manages it. Then the smile gets out, the same one that came up the stairs with her last night, and she has to look at the sandwich."
    n "Joanie puts hers down."
    ch "He kissed you?"
    s "...I kissed him."
    n "Sara waits for the joke. Joanie always has a joke. This time there isn't one."
    ch "Where?"
    s "Outside my building. I'd already got out of the car. I'd said goodnight."
    ch "And you went back."
    s "I called him back. I could've just gone in, Joanie. The door was right there."
    ch "No, slower. Who was standing where? What did he do with his hands? Did he shut his eyes? Did you?"
    s "Joanie."
    ch "I'm serious. Don't leave anything out."
    n "So Sara tells her. All of it, quietly, with her hands round the cup. It takes longer to tell than it took to do."
    s "I keep waiting to feel terrible. And I don't. I'm not ashamed of it."
    s "It's how much I liked it. That's what frightens me."
    n "Joanie has come so far across the table that her sleeve is in the pickle. There's colour all the way down her neck."
    sp "Look at her. Her eyes are shining. She's that happy for me."
    menu:
        ch "Will you do it again?"
        "«I don't know.»":
            $ segna("ep3_d32_joanie_ancora", "non_so")
            $ interest("amica", 1, "Sara told Joanie about the kiss.")
            s "I don't know."
            ch "You don't have to know. You only have to tell me."
        "«Yes.»":
            $ segna("ep3_d32_joanie_ancora", "si")
            $ interest("amica", 1, "Sara told Joanie about the kiss.")
            $ interest("daniel", 1, "Sara wants to kiss Daniel again.")
            $ corruption(1, "Sara said she'd do it again.")
            s "Yes."
            n "It comes out before she's decided to say it. Joanie lets out a breath, as if she'd been the one holding it."
    ch "Right. Then you're at mine. Any night you like. If [nome_compagno] asks, you've been on my sofa since seven and we've cried at a film."
    s "You don't have to do that."
    ch "I want to."
    n "She squeezes Sara's wrist, and doesn't let go until the coffee comes."
    $ via_cg()
    $ ambiente(None)
    return
