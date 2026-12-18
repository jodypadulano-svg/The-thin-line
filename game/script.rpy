## =============================================================================
## THE THIN LINE — ingresso del gioco
## =============================================================================

## Logo «Laura Fatal» a ogni avvio (Jody 06/12), si salta con un clic.
## Poi l'avviso sui contenuti, fino alla conferma del testo aggiornato.
label splashscreen:
    if not renpy.is_in_test():
        scene bg nero
        $ filmato("images/video/logo_laura_fatal.webm")
        call avviso_contenuti from avviso_contenuti_dopo_logo
        if not _return:
            $ renpy.quit()
    return

default persistent.avviso_contenuti_accettato = False


label avviso_contenuti:
    if persistent.avviso_contenuti_accettato:
        return True

    scene bg nero
    call screen schermata_avviso_contenuti
    if _return:
        $ persistent.avviso_contenuti_accettato = True
        $ renpy.save_persistent()
        return True
    return False


screen schermata_avviso_contenuti():
    modal True
    zorder 150

    add Solid("#171016")

    vbox:
        align (0.5, 0.5)
        xsize 1180
        spacing 36

        text _("Content Notice · 18+") style "avviso_contenuti_testo":
            size 68
            color "#f3e2e5"
            bold True

        text _("{b}The Thin Line{/b} is for players aged 18 and over. All characters are adults. The game contains mature content, including NTR (infidelity), BDSM, and psychological manipulation.") style "avviso_contenuti_testo"

        text _("Are you 18 or older, and do you agree to continue?") style "avviso_contenuti_testo":
            bold True

        hbox:
            xalign 0.5
            spacing 36

            for etichetta, accetta in ((_("Yes"), True), (_("No"), False)):
                textbutton etichetta:
                    xminimum 250
                    yminimum 84
                    padding (28, 12)
                    background Solid("#673249")
                    hover_background Solid("#87455f")
                    text_font gui.interface_text_font
                    text_size 40
                    text_color "#fff1f4"
                    text_xalign 0.5
                    text_yalign 0.5
                    action Return(accetta)


style avviso_contenuti_testo is nota_autrice_testo:
    size 40
    xalign 0.5
    text_align 0.5


label start:
    scene bg nero
    $ luogo_corrente = ""

    ## BRANCH DI TEST: il gioco parte direttamente dal giorno 38 (menu di debug_d38).
    ## Non va unito a main: su main `start` resta quello originale.
    $ nome = renpy.input("What is his name? (Press Enter for «Josh»)", default="Josh", length=20).strip()
    $ nome_compagno = nome if nome else "Josh"
    jump debug_d38


label nota_autrice:
    call screen schermata_nota_autrice
    return


screen schermata_nota_autrice():
    modal True
    zorder 150

    add Solid("#171016")

    vbox:
        align (0.5, 0.5)
        xsize 1120
        spacing 26

        text "A note from the creator":
            font gui.interface_text_font
            size 56
            color "#f3e2e5"
            bold True

        text "I'm Laura Fatal, the woman behind {i}The Thin Line{/i}. After playing so many visual novels, I wanted to make one of my own, with a rhythm and choices that felt different from the games I'd played. Sara's story is a slow burn. I hope you enjoy spending time in her world." style "nota_autrice_testo"

        text "The phone is one of the parts I'm most excited about. You'll see it in story scenes from the start. From Episode 2, you'll be able to choose who Sara texts and when. Those conversations can deepen specific relationships and open scenes along the routes you choose to follow." style "nota_autrice_testo"

        text "I'd love to hear what you think as the story grows. Tell me which moments stayed with you, which choices you wished you'd had, and what you'd like to try. Your feedback could help shape parts of the story and give me ideas for new ways to make it interactive. Thanks for giving my game a try." style "nota_autrice_testo"

        text "— Laura Fatal" style "nota_autrice_testo":
            color "#e8a3b8"
            italic True

        textbutton "Continue":
            xalign 1.0
            xminimum 220
            padding (28, 12)
            background Solid("#673249")
            hover_background Solid("#87455f")
            text_xalign 0.5
            text_size 34
            text_color "#fff1f4"
            default_focus True
            action Return()


style nota_autrice_testo:
    font gui.interface_text_font
    size 34
    color "#eee2e6"
    line_spacing 4


label istruzioni:
    n "In {b}The Thin Line{/b} you follow Sara, and her choices are yours."
    n "Along the way Sara meets different people. With each of them a path can slowly grow, or be ignored. You can follow one, several, or none."
    n "When you see the {color=#ff9fb0}BEHIND THE SCENES{/color} banner, you are watching something Sara doesn't know. She won't remember it; you will."
    n "In the {b}Diary{/b} (quick menu at the bottom) you'll find, for each character, what Sara thinks of them and what you know."
    n "In the Options you can show or hide the effects of your choices, and the numbers."
    return
