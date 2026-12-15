## Compiti della stagista definiti nel catalogo di Barbara.
## Le CG sono parte dei rami approvati. Nessun bonus o penalità al sorteggio.

label barbara_missione_01:
    $ cg("Barbara makes her proposal while Sara stands by the desk", "images/cg/barbara/m01_proposta.webp")
    ba "I'd like you to lick my shoe. Just once."
    n "Barbara tips the toe of one leopard-print pump into the light. Then she waits."
    menu:
        "Walk around the desk.":
            $ cg("Sara has walked around the desk to Barbara's chair", "images/cg/barbara/m01_accetta.webp")
            s "All right. Just once."
            ba "Just once."
            $ cg("Sara beside Barbara's chair after choosing to take part", "images/cg/barbara/m01_scarpe.webp")
            n "When Sara gets to her feet, they look at each other for a moment and both laugh."
            sp "It was the way she waited that made me want to say yes."
            $ barbara_completa(1)
        "Leave it there.":
            s "I think I'll keep standing."
            ba "Then keep standing. I had a question about your copy anyway."
    $ via_cg()
    return


label barbara_missione_04:
    $ cg("Barbara shows Sara a brush and red, black and white paint", "images/cg/barbara/m04_proposta.webp")
    ba "I'd like to paint your breasts. You can pick the colour, if you want to try it."
    n "She lays the brush down where Sara can reach it. Red, black and white, with a little space between them."
    menu:
        "Choose red.":
            $ barbara_colore_body_painting = "rosso"
            s "Red. That one."
            $ cg("Sara shows the finished red body painting", "images/cg/barbara/m04_rosso.webp")
        "Choose black.":
            $ barbara_colore_body_painting = "nero"
            s "Let's do black."
            $ cg("Sara shows the finished black body painting", "images/cg/barbara/m04_nero.webp")
        "Choose white.":
            $ barbara_colore_body_painting = "bianco"
            s "I'd like to see it in white."
            $ cg("Sara shows the finished white body painting", "images/cg/barbara/m04_bianco.webp")
        "Leave the paints on the desk.":
            s "I'd rather keep my jacket on today."
            ba "Of course."
            $ via_cg()
            return
    ba "Well?"
    n "Sara looks at herself in the dark glass and turns a little to see what the brush did at the edges."
    s "I thought I'd want to wash it off straight away. Can I have another minute?"
    ba "Take your time."
    n "Before Sara puts her blouse back on, Barbara shows her where she's left a clean cloth."
    $ barbara_completa(4)
    $ via_cg()
    return


label barbara_missione_05:
    $ cg("Barbara waits as Sara reaches for her hand", "images/cg/barbara/m05_attesa.webp")
    ## N-243: se la missione 18 è già fatta, non è il primo bacio.
    if 18 in barbara_missioni_completate:
        ba "May I kiss you again, Sara? Slowly, this time. I'd like to take my time."
    else:
        ba "May I kiss you, Sara? I'd like to take my time."
    n "Sara takes Barbara's hand. Barbara gives her fingers a little squeeze and waits."
    menu:
        "Lean in and kiss her.":
            $ cg("Sara leans towards Barbara and returns her kiss", "images/cg/barbara/m05_bacio.webp")
            n "They draw apart just long enough to look at each other. Sara smiles and goes back for another kiss."
            $ nota_sara("capa", "Barbara asked if she could kiss me. I kissed her back.")
            if 18 in barbara_missioni_completate:
                s "I was wondering when you'd ask again."
            else:
                s "I was wondering if you'd ask."
            $ segna("bacio_capa")  ## N-258
            $ barbara_completa(5)
        "Stop at holding hands.":
            s "I like this. I'd rather stop here."
            ba "All right, darling."
    $ via_cg()
    return


label barbara_missione_06:
    $ cg("Barbara sets the collar and lead on her desk", "images/cg/barbara/m06_proposta.webp")
    ba "Would you try this for me? I can hold the lead. You decide when it comes off."
    n "The brass clip rocks to one side as Barbara takes her hand away."
    menu:
        "Try the collar and lead.":
            s "Yes. But leave it loose."
            ba "I will."
            $ cg("Sara tries the collar as Barbara holds the loose lead", "images/cg/barbara/m06_guinzaglio.webp")
            n "On the carpet, Sara looks up to find Barbara smiling. There's still a loop of leather between them."
            menu:
                "Stay a little longer.":
                    s "A minute. I like it like this."
                    n "Barbara leaves the lead loose until Sara reaches for the clip."
                    $ barbara_completa(6)
                "Ask to stop here.":
                    s "That's enough for me."
                    n "Barbara puts the handle down. Sara unclips the collar and stands up."
        "Decline the collar.":
            s "I don't want to try it today."
            n "Barbara puts the collar and the lead back in her drawer."
    $ via_cg()
    return


label barbara_missione_10:
    $ cg("Barbara shows Sara a roll of plaster gauze", "images/cg/barbara/m10_proposta.webp")
    ba "I want to make a plaster cast of you. Just your bust, if you'd let me keep it."
    n "Sara turns the dry roll over in her hand."
    menu:
        "Let Barbara make the cast.":
            s "Yes. I'd like to see what it looks like when you're done."
            $ cg("Barbara smooths a strip over the plaster cast", "images/cg/barbara/m10_garza.webp")
            ba "There. Leave that edge to me."
            n "Sara looks down at all the little overlapping strips and smiles."
            menu:
                "Wait until the cast is finished.":
                    $ cg("Barbara holds the finished cast as Sara smiles in her uniform", "images/cg/barbara/m10_calco_finito.webp")
                    ba "Look at that. I think I'll keep it somewhere safe."
                    s "I still can't quite believe that's me."
                    $ barbara_ha_calco = True
                    $ barbara_completa(10)
                "Ask Barbara to stop.":
                    s "Can we stop here?"
                    ba "Yes. We'll leave it unfinished."
        "Decline the cast.":
            s "I'd rather you didn't."
            ba "Then put the roll back for me, would you?"
    $ via_cg()
    return


label barbara_missione_11:
    $ cg("Barbara invites Sara closer to the armchair", "images/cg/barbara/m11_invito.webp")
    ba "Come and sit astride me, if you like. Tell me one thing you want."
    n "Sara remembers how easily she went back for that second kiss. It's harder to find a sentence for it."
    menu:
        "Sit with Barbara and tell her.":
            $ cg("Sara sits astride Barbara and tells her what she wants", "images/cg/barbara/m11_desiderio.webp")
            s "I want to be able to ask you first sometimes."
            ba "What would you ask for now?"
            s "To sit here a little longer."
            n "Barbara smiles and makes room for Sara's hands."
            $ barbara_completa(11)
        "Stay where she is.":
            s "I'd rather keep that to myself today."
            ba "You can."
    $ via_cg()
    return


label barbara_missione_12:
    $ cg("Barbara shows Sara her lipstick", "images/cg/barbara/m12_rossetto.webp")
    ba "I'd like to write something just below your collarbone. Will you keep it under your uniform until the end of the shift?"
    menu:
        "Let Barbara write it.":
            s "All right. Let me see it before I button up."
            $ cg("The word Mine written in lipstick below Sara's collarbone", "images/cg/barbara/m12_mine.webp")
            n "Barbara caps the lipstick. Sara tilts Barbara's mirror and reads {i}Mine{/i}, just below her collarbone."
            s "No one else needs to see that."
            n "She buttons her blouse and smooths the collar flat."
            $ barbara_impegno_turno = (giorno, 12)
        "Decline the lipstick.":
            s "Not on my skin today."
            ba "All right."
    $ via_cg()
    return


label barbara_missione_14:
    $ cg("Barbara asks Sara for a secret", "images/cg/barbara/m14_richiesta.webp")
    ba "Tell me something about yourself that you've never put into words for anyone else."
    n "Sara has a few answers. The difficult part is deciding which one she'll be glad to have said once she leaves the room."
    menu:
        "Talk about her writing.":
            $ barbara_confidenza = "scrittura"
            $ cg("Sara tells Barbara a confidence in her office", "images/cg/barbara/m14_confidenza.webp")
            s "There's a woman I want to write who gets exactly what she wants. I keep trying to give her a punishment at the end. I think that's me, not her."
        "Talk about being noticed.":
            $ barbara_confidenza = "sguardi"
            $ cg("Sara tells Barbara a confidence in her office", "images/cg/barbara/m14_confidenza.webp")
            s "Sometimes I enjoy being noticed. What I find hard to admit is that I'd rather be able to choose when."
        "Talk about being alone.":
            $ barbara_confidenza = "solitudine"
            $ cg("Sara tells Barbara a confidence in her office", "images/cg/barbara/m14_confidenza.webp")
            s "Sometimes the nicest part of getting home is realising I've got ten minutes before anyone wants to talk to me."
        "Keep her confidence to herself.":
            s "I think I'd like to keep those things to myself for now."
            ba "Fair enough."
            $ via_cg()
            return
    ba "Thank you for telling me."
    n "Barbara leaves the silence there for Sara to fill, if she wants. For once, Sara doesn't feel the need to."
    $ barbara_completa(14)
    $ via_cg()
    return


label barbara_missione_16:
    $ cg("Barbara makes her request and gives Sara time to answer", "images/cg/barbara/m16_richiesta.webp")
    ba "I'd like you to say 'I love you.' Just those words. Only if you want to."
    menu:
        "Say it and mean it.":
            $ barbara_dichiarazione_sincera = True
            sp "I can say it aloud. I know what I mean by it."
        "Say the words for Barbara.":
            $ barbara_dichiarazione_sincera = False
            sp "I can give her the words. I don't have to decide what I feel today."
        "Decline to say it.":
            s "I'd rather not say it."
            ba "All right."
            $ via_cg()
            return
    $ cg("Sara tells Barbara she loves her", "images/cg/barbara/m16_risposta.webp")
    s "I love you."
    n "Barbara's lips part as if she had an answer ready. Then she simply takes Sara's hand."
    $ barbara_completa(16)
    $ via_cg()
    return


label barbara_missione_17:
    if 17 in barbara_abiti_ricevuti:
        ba "Would you wear the leopard-print dress I gave you for the rest of this shift?"
    else:
        $ cg("Barbara offers Sara a dress in the same leopard print as her own", "images/cg/barbara/m17_regalo.webp")
        ba "I got you a dress like mine. Will you wear it for the rest of the shift?"
    call barbara_abito_regalato(17)
    return


label barbara_missione_18:
    ba "I'd like to kiss you. You can tell me if you want me to stop."
    menu:
        "Kiss Barbara.":
            $ cg("Barbara and Sara share a kiss", "images/cg/barbara/m18_bacio.webp")
            n "Sara leans in smiling. When she pulls back, Barbara studies her mouth with a pleased little look."
            $ nota_sara("capa", "Barbara asked if she could kiss me. I kissed her back.")
            $ cg("Sara sees Barbara's lipstick on her lips in a hand mirror", "images/cg/barbara/m18_rossetto.webp")
            ba "Look at your lips."
            menu:
                "Tidy it up.":
                    $ barbara_tiene_rossetto = False
                    n "Sara blots her mouth with a tissue."
                "Leave with Barbara's colour.":
                    $ barbara_tiene_rossetto = True
                    s "I think I'll keep it."
                    n "She closes the mirror and slips it back across the desk."
            $ segna("bacio_capa")  ## N-258
            $ barbara_completa(18)
        "Decline the kiss.":
            s "Not today, Barbara."
            ba "All right. Would you hand me my mirror?"
    $ via_cg()
    return


label barbara_missione_19:
    if 19 in barbara_abiti_ricevuti:
        ba "Would you wear the black dress I gave you in the newsroom until the end of the shift?"
    else:
        n "Barbara opens a garment bag and holds it up by the hanger. The black fabric catches the light all the way down the sleeve."
        ba "It's latex. It's yours if you'd like it. Would you wear it in the newsroom until the end of the shift?"
    call barbara_abito_regalato(19)
    return


label barbara_abito_regalato(missione):
    menu:
        "Change into the dress.":
            if missione not in barbara_abiti_ricevuti:
                $ barbara_abiti_ricevuti.append(missione)
            $ barbara_impegno_turno = (giorno, missione)
        "Decline the dress.":
            s "I'd rather wear my own clothes today."
            ba "Then do."
            $ via_cg()
            return
    $ vai("redazione", "The newsroom")
    $ musica("redazione")
    if missione == 17:
        $ cg("Sara and Barbara wear matching leopard-print dresses in the newsroom", "images/cg/barbara/m17_redazione.webp")
        n "Sara and Barbara step into the newsroom together. At the end of the row, two heads lift at exactly the same time."
        $ cg("Sara talks to Jessica at her desk in the leopard-print dress", "images/cg/barbara/m17_jessica.webp")
        je "Same print. I had to look twice."
        s "You can still give me my own proofs."
        $ cg("Sara talks to Roberta by the coffee machine in the leopard-print dress", "images/cg/barbara/m17_roberta.webp")
        ro "Are you two doing this on purpose?"
        s "Today, yes."
    else:
        $ cg("Sara wears the black latex dress in the newsroom", "images/cg/barbara/m19_redazione.webp")
        n "Sara walks the length of the newsroom in the black dress to collect her proofs. She puts them down before she starts counting who looked."
        $ cg("Jessica talks to Sara at her desk while Sara wears the black dress", "images/cg/barbara/m19_jessica.webp")
        je "You dressed for a different office this morning."
        s "Same office. Same deadline, too."
        $ cg("Sara wears the black dress while talking to Roberta at the coffee machine", "images/cg/barbara/m19_roberta.webp")
        ro "How long are you planning to keep that on?"
        s "Till we finish. You'll see me at my desk."
    $ via_cg()
    return


label barbara_fine_turno:
    if barbara_compito_in_turno() is None:
        return
    $ vai("redazione", "The newsroom — End of the shift")
    if barbara_compito_in_turno() == 12:
        menu:
            "Keep the mark until the shift ends.":
                n "Sara finishes her last correction with the lipstick still under her collar. She leaves it there until she closes her desk drawer."
                $ barbara_completa(12)
            "Wash it off before leaving.":
                n "While there are still pages coming off the printer, Sara goes to the bathroom and wipes the lipstick away."
    else:
        menu:
            "Keep the dress on until the shift ends.":
                n "The last proof goes back downstairs. Sara has worn the dress right through to the end of her shift. She changes before she leaves."
                $ barbara_completa(barbara_compito_in_turno())
            "Change before the end of the shift.":
                n "There are still pages to finish. Sara changes back into her own clothes and goes back to her desk."
    $ barbara_impegno_turno = None
    return
