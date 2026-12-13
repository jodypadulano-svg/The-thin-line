## =============================================================================
## EPISODE 1 — DAY 10 (Wednesday)
## =============================================================================
## Calendar: docs/mese-1.md, day 10. After the Wednesday meeting Barbara gives
## Sara the horoscopes (accept in silence / object, Conf +1). Lunch: Jessica
## puts her old books in a box; Sara recognises the novel they argued about on her
## first week (decision 18/11: ask what happened / let it go, no stats, enigmatic,
## no link to Barbara). After lunch: horoscopes due by four. Evening: still no keys;
## tell [nome_compagno] about Howard (Josh +1) or play it down (—).
## Decisions with Jody:
## - 19/11 Q&A: no locksmith, the keys turn up on day 11 (Howard, I20).
## - 20/11: Howard lives next door, a shared wall with the bedroom.
## Reviewed with Jody on 21/11/2026: horoscopes, Madame Celeste and Sara a Scorpio (N-077: nata l'11 novembre, vademecum A1)
## confirmed; Jessica arrived after Sara; margin note kept; bedspring ending kept.
## Game text in English; comments in Italian.
## CG: docs/prompt-immagini/inquadrature-giorno-10.md. Finché mancano,
## compare la didascalia [CG].

label ep1_d10:
    call nuovo_giorno(10, "Wednesday")
    call ep1_d10_barbara
    call ep1_d10_jessica
    call ep1_d10_oroscopi
    call ep1_d10_sera
    return


## --- Lavoro: il pezzo fuori mansione ----------------------------------------------------

label ep1_d10_barbara:
    $ vai("redazione", "The newsroom — 9:30 a.m.")
    $ musica("redazione")
    $ ambiente("redazione")
    $ cg("Wednesday's editorial meeting, Barbara at the head of the crowded table with her list", "images/cg/ep1/d3_01_riunione.webp", crop=(0.24, 0.07, 0.52, 0.52))
    n "Wednesday. [nome_compagno] locked the door behind them again this morning, and made a little bow. «Your doorman, madam.»"
    n "At half past nine Sara squeezes into her usual seat at the editorial meeting. Barbara runs a red nail down the list."
    ba "Sara, the council minutes. Give me the short version, darling."
    if not fatto("ep1_d3_proposta_cinema"):
        n "Under her thumb, in last Wednesday's notes, two words in a box. Riverside cinema."
        sp "«I'll say it next week.»"
        n "She looks up. Barbara's already three names further down the list."
        sp "Next week was today."

    $ luogo_corrente = "The newsroom — 9:50 a.m."
    $ cg("The newsroom after the editorial meeting", "images/cg/ep1/redazione_base.webp")
    n "Sara has barely sat down at her desk when the glass door at the end of the room swings open."
    $ suono("porta_sbattuta")
    $ musica("barbara")
    $ cg("The newsroom: Barbara in a leopard-print blouse drops a thick folder on Sara's desk, leaning over her; Sara looks up from her coffee, caught off guard", "images/cg/ep1/d10_01_barbara_cartella.webp")
    ba "Darling. One more thing."
    n "A folder lands on the desk, between the coffee and the keyboard. It's fat with printouts and smells faintly of incense."
    ba "Madame Celeste has the flu. Or a new boyfriend. Either way, no horoscopes."
    ba "Twelve signs, eighty words each, on my desk by four. Love, money, health. Be mysterious."
    s "The horoscopes? Barbara, I'm... I write news."
    ba "You write words, sweetheart. These are words. With stars on them."

    ## All'aperitivo del giorno 4 Barbara le aveva già posato la mano sulla spalla.
    ## Nessun Interest per il gesto. La scelta di dopo è solo di Sara (Corr +1).
    $ cg("Close-up: Barbara's hand with long red nails at the collar of Sara's cream blouse, two fingers slipping the top button open, a nail grazing her collarbone; Sara frozen, lips parted", "images/cg/ep1/d10_01b_bottone.webp")
    n "Then, before Sara can answer, Barbara leans over the desk and reaches for her collar."
    n "Two fingers. The top button of the blouse slips open. A long red nail grazes her collarbone on the way out, slow, as if by accident."
    $ cg("Barbara has drawn her hand away and is looking down at Sara", "images/cg/ep1/d10_01_barbara_cartella.webp", crop=(0.39, 0.0, 0.61, 0.61))
    ba "There. Now you can breathe, darling. Horoscopes need air."
    n "Sara doesn't move. For one second too long, she doesn't move at all."
    if fatto("ep1_aperitivo_accettato"):
        sp "Thursday night. Her hand on my shoulder while I decided about the drink."
        sp "I remember wondering how long she'd leave it there."
    else:
        sp "A week ago on Monday she told me to show a little more neckline."
        sp "Today she did it herself."

    menu:
        sp "Twelve horoscopes. By four."
        "Accept without a word.":
            n "Sara nods and pulls the folder towards her."
            ba "Good girl. See? That wasn't so hard."
            n "Barbara taps the folder twice with a long red nail, the way you'd pat a dog that came when called, and sweeps away."
            $ cg("Sara's face as Barbara walks away", "images/cg/ep1/d10_01_barbara_cartella.webp", crop=(0.08, 0.207, 0.403, 0.403))
            sp "«Good girl.» I'm a grown woman."
            sp "And I've just agreed to write horoscopes."
        "Point out it isn't her job.":
            $ confidence(1, "Sara tells Barbara the horoscopes aren't her job.")
            $ segna("ep1_d10_non_mio_compito")
            s "With respect, it isn't really my job. I've got the council piece, and..."
            n "Barbara looks at her for a long second. Then she smiles, slow and delighted, as if Sara had done a trick."
            ba "Everything in this building is your job, darling. My name is on the door."
            ba "But I like it when you bite. Do it more often."
            ba "Four o'clock."
            n "She sweeps away. The folder stays where it is."
            $ cg("Sara's face as Barbara walks away", "images/cg/ep1/d10_01_barbara_cartella.webp", crop=(0.08, 0.207, 0.403, 0.403))
            sp "I said no. And I still have twelve horoscopes."
            sp "But I said no."

    menu:
        sp "The button."
        "Do it up again the moment Barbara turns away.":
            n "As soon as the leopard print disappears behind the glass door, Sara buttons the blouse back up to the collarbone. Her fingers are not quite steady."
            sp "Unbelievable. You can't just... do that to people."
        "Leave it open. All day.":
            $ corruption(1, "Sara leaves her blouse the way Barbara wanted it.")
            $ segna("ep1_d10_bottone_aperto")
            $ cg("At her desk, Sara looks down with a small smile, her own fingers paused at the open collar of her cream blouse", "images/cg/ep1/d10_01c_sara_bottone.webp")
            n "Her hand goes up to the collar. And stops there. And comes back down."
            n "She feels it all morning: a little more air at her throat, a little more skin than she usually shows at work."
            $ luogo_corrente = "The newsroom — 12:45 p.m."
            n "When Barbara passes again, she glances at the button she undid. A small, pleased smile, and she keeps walking."
            sp "I could have done it up the minute she walked away."
            sp "I had all morning."

    $ musica("redazione")
    return


## --- Pausa pranzo: Jessica e il libro abbandonato (decisione 18/11) -------------------

label ep1_d10_jessica:
    $ vai("redazione", "The newsroom — 1:10 p.m.")
    if fatto("ep1_d10_bottone_aperto"):
        $ cg("Lunch break in the half-empty newsroom: Jessica kneeling by a cardboard box, a battered copy of a thick Russian novel in her hand; Sara, blouse open at the collar, bending over to look", "images/cg/ep1/d10_03_jessica_libri_aperto.webp")
    else:
        $ cg("Lunch break in the half-empty newsroom: Jessica kneeling by a cardboard box, a battered copy of a thick Russian novel in her hand; Sara, blouse buttoned up, bending over to look", "images/cg/ep1/d10_03_jessica_libri.webp")
    n "At lunch the newsroom empties out. Only Jessica stays, kneeling on the carpet next to a cardboard box, emptying the bottom drawer of her desk."
    n "Paperbacks. Dozens of them. Thick ones, with cracked spines and coffee rings, going into the box one after another without a second look."
    n "The next one is already in her hand, on its way to the box. Sara recognises the cover. She'd know it anywhere."
    s "Jess... is that your Anna Karenina?"
    je "Hm? Oh, that. Yes! It's going to the charity shop. All of them."
    s "You lent it to me your first week here. You made me promise I'd read it in a month. You {i}fought{/i} me over that book."
    s "It was your favourite."
    n "Jessica smiles up at her. A bright, calm, completely happy smile."
    je "It was. Before."
    je "That was the old Jessica, Sara. She was always so... heavy. Always thinking, thinking, thinking. Always sad about something."
    je "I'm different now. I'm so much better. I don't need them any more."
    n "Two fingers rise to the little gold heart at her throat. She doesn't seem to notice she's doing it."

    menu:
        sp "Before {i}what{/i}?"
        "Ask her what happened.":
            $ segna("ep1_d10_jessica_chiesto")
            s "Jess. What happened to you? Seriously. Three months ago you were..."
            s "You were the cleverest person in this room."
            je "Nothing {i}happened{/i} to me, silly."
            n "She giggles, and for a moment, just a moment, something flickers behind her eyes. Like someone hearing their old name called from very far away."
            je "Something wonderful. I told you. I can't explain it, you have to feel it."
            je "But you will, I think. Maybe soon."
            je "And then you'll put your books in a box too, and you'll feel so {i}light{/i}."
            n "She pats Sara's hand, closes the box and carries it off towards the lift, humming."
            sp "Maybe soon. What does that even mean?"
        "Let it go.":
            s "Well. If you're happy."
            je "I am. So, so happy."
            n "Jessica closes the drawer with her hip and skips off to the kitchen to microwave her lunch."
            n "The box stays on the carpet. Sara hesitates. Then she picks up the novel."
            $ cg("Close-up of an old, battered novel open in Sara's hands: the margins crowded with small, neat pencil notes and underlinings", "images/cg/ep1/d10_04_note_margine.webp")
            n "The margins are full of tiny, neat pencil notes. Jessica's old handwriting, before the pink pens and the little hearts."
            n "Next to the last chapter, underlined twice: {i}She isn't destroyed. She chooses. That's the whole point.{/i}"
            sp "She chooses."
            n "Sara puts the book back on top of the pile, very gently, as if it might wake up."

    $ nota_sara("capa", "Jessica is giving away all her books, even Anna Karenina. «That was the old Jessica. I'm so much better now.»")
    return


## --- Pomeriggio: gli oroscopi -------------------------------------------------------------

label ep1_d10_oroscopi:
    $ luogo_corrente = "The newsroom — 2:05 p.m."
    if fatto("ep1_d10_bottone_aperto"):
        $ cg("Sara at her desk in the afternoon, blouse open at the collar, chin in her hand, writing horoscopes with a half-guilty, half-amused smile, the open folder beside her", "images/cg/ep1/d10_02_oroscopi_aperto.webp")
    else:
        $ cg("Sara at her desk in the afternoon, blouse buttoned to the collarbone, chin in her hand, writing horoscopes with a half-guilty, half-amused smile, the open folder beside her", "images/cg/ep1/d10_02_oroscopi.webp")
    n "After lunch Sara saves the council piece and opens Madame Celeste's folder."
    sp "Twelve signs. Eighty words each. I can do that."
    n "Aries gets a promotion. Gemini gets an unexpected phone call. Leo, for no reason at all, should beware of pigeons."
    n "By the time she reaches Scorpio, her own sign, she's almost enjoying herself."
    n "{i}Scorpio. Something you thought you had lost is closer than you think. It will come back to you sooner than you expect, and it will not come alone.{/i}"
    sp "Very mysterious. Madame Celeste would be proud."
    sp "If only it worked for keys."
    n "Pisces comes in at eighty-one words. Sara crosses out «very»."
    $ luogo_corrente = "The newsroom — 3:56 p.m."
    $ cg("The newsroom just before four", "images/cg/ep1/redazione_base.webp")
    n "With four minutes to spare, she puts all twelve horoscopes on Barbara's desk."
    return


## --- Sera: ancora senza chiavi -----------------------------------------------------------

label ep1_d10_sera:
    $ vai("casa", "Home — 7:30 p.m.")
    $ ambiente(None)
    $ musica("casa")
    $ cg("The landing at dusk, with light under Sara and Josh's brown door", "images/cg/ep1/d8_rientro_citofono.webp")
    n "She climbs the stairs, glances at the green door without meaning to, and rings at her own."
    $ suono("citofono_sara")
    c "It's open! Your doorman is on duty!"
    if not fatto("ep1_d10_bottone_aperto"):
        n "Inside, Sara kicks off her shoes and undoes the top button of her blouse."
        sp "There. Now I can breathe."
    $ cg("The kitchen in the evening: Sara and Josh at the little table over plates of pasta, Josh leaning in with a curious, teasing smile, Sara laughing", "images/cg/ep1/d10_05_cena.webp")
    n "Dinner is pasta with whatever was left in the fridge. [nome_compagno] has turned the gym bag inside out and checked every coat pocket. No keys."
    c "One more day. If they're not out by Friday I'll call someone. Promise."
    c "Anyway. I've been waiting all day. The famous evening at Howard's."
    c "Tell me everything. Did he show you his stamp collection? Does he sleep in a coffin?"

    menu:
        sp "The evening at Howard's."
        "Tell him everything about Howard.":
            $ interest("josh", 1, "Sara tells [nome_compagno] everything about her evening at Howard's.")
            $ segna("ep1_d10_racconta_howard")
            s "No coffin. But oh, love, the flat. Newspapers everywhere. On the radiator. On the {i}radiator{/i}."
            if fatto("ep1_d9_aiuto_pulire"):
                s "I offered to go round and help him tidy up. I told him we could do it in two hours."
                c "Two hours? How many radiators has he got?"
                s "I may have been a bit optimistic."
            s "He made coffee and told me about the factory. Thirty-one years he worked there. He looked after his mother until she died."
            s "And then he cried. Really cried, [nome_compagno]. He said he always thought there'd be someone, and there never was."
            if fatto("ep1_d9_abbraccio"):
                s "So I hugged him. He was shaking like a little boy."
                c "You hugged Howard."
                n "He looks at her as if she'd told him she'd adopted a stray cat."
                c "My saint. Patron saint of lonely neighbours."
                if complesso_crocerossina:
                    sp "And his hand. No. There's nothing to tell about his hand."
                    sp "He didn't know where it was. I'm not going to make it into something ugly over dinner."
            else:
                s "I told him he could knock on our door any time. I hope that's all right."
                c "Of course it is."
                c "God. Poor guy. I always thought he was just... weird."
            s "Later he showed me some photos of his mum. And he made me a cheese sandwich."
            if fatto("ep1_howard_caffe") == "si":
                s "He asked if we could have a coffee now and then. I said yes."
                c "Of course you did."
                n "He says it fondly, and reaches across the table to steal her last piece of pasta."
            elif fatto("ep1_howard_caffe") == "forse":
                s "On my way out he asked about coffee. I said, «When it happens, gladly.»"
                c "On that landing? Give it till tomorrow."
            elif fatto("ep1_howard_caffe") == "no":
                s "He asked if we could have coffee now and then. I told him I really hadn't got the time."
                c "You did spend three hours with him, love."
                s "I know. I still felt awful saying it."
            n "He listens to all of it. He asks questions. Daniel's name never comes up."
            c "You're a good person, you know that? Too good for this building."
        "Play it down.":
            $ segna("ep1_d10_minimizza_howard")
            s "He made me coffee. We watched television. He talked about his mother. The end."
            c "That's it? Three hours?"
            s "Three very long hours. The flat is a disaster."
            c "Poor you. Next time I'll take an afternoon off and you can wait at Joanie's."
            n "He laughs, and moves on to Daniel, and Sara lets him."
            sp "Why didn't I tell him about the crying?"
            sp "It felt... private. Like it was Howard's, not mine to give away."
            if complesso_crocerossina:
                sp "And the hand. There's nothing to say about the hand. There's nothing."

    $ vai("camera", "The bedroom — 11:50 p.m.")
    $ musica("notte")
    $ cg("The dark bedroom at night: Josh asleep on his side, Sara awake on her back, eyes open, looking at the wall beside the bed", "images/cg/ep1/d10_06_letto_muro.webp")
    n "[nome_compagno] falls asleep the moment his head touches the pillow. Sara doesn't."
    n "Through the wall, very faintly, a television. A quiz show. Canned laughter."
    n "Then the television goes quiet. Somewhere very close, on the other side of the plaster, a bedspring creaks under a heavy body."
    if not fatto("ep1_d9_abbraccio"):
        sp "«Just the other side of the wall.» That's what I told him."
    sp "I had no idea his bed was so close to ours."
    sp "Goodnight, Howard."
    n "She says it in her head, kindly, the way you'd say it to a lonely child. Then she turns towards [nome_compagno] and closes her eyes."
    return
