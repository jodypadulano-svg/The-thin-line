################################################################################
## Inizializzazione
################################################################################

init offset = -1


################################################################################
## Stili
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## Schermate interne al gioco
################################################################################


## Schermata dei dialoghi ######################################################
##
## La schermata dei dialoghi (say) è usata per mostrare dialoghi al giocatore.
## Richiede due parametri, who e what, che sono il nome del personaggio che
## parla e il testo da mostrare. (Il parametro who può essere None se non si
## intende fornire un nome)
##
## Questa schermata crea un displayable di testo con id "what", che Ren'Py usa
## per gestire la visualizzazione del testo. Può creare anche displayable con id
## "who" e id "window" per applicarvi proprietà di stile.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what":
            if chat_aperta is not None:
                ## Lascia il testo a sinistra del pannello della chat.
                xsize min(gui.dialogue_width, 1290 - gui.dialogue_xpos)


    ## Se c'è una side image, mostrala sopra al testo. Non mostrarla nella
    ## variante 'phone' - non c'è posto.
    if not renpy.variant("small"):
        add SideImage() xalign 0.0 yalign 1.0


## Rendi la casella dei nomi disponibile per lo styling attraverso l'oggetto
## Character.
init python:
    config.character_id_prefixes.append('namebox')

style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False

## Schermata di inserimento ####################################################
##
## Questa schermata si usa per mostrare renpy.input. Il parametro prompt è usato
## per fornire un prompt testuale.
##
## Questa schermata deve creare un displayable input con id "input" per
## accettare i vari parametri dell'input.
##
## https://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Schermata di scelta #########################################################
##
## Questa schermata è usata per mostrare le scelte nel gioco, offerte dal
## comando 'menu'. Il solo parametro, 'items', è una lista di oggetti, ciascuna
## coi campi 'caption' e 'action'.
##
## https://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    ## Il segnaposto [CG] coprirebbe le scelte: lo nascondiamo.
    ## Con una scelta ambra: battito, bianco e nero, musica in pausa (core/effetti_ambra.rpy).
    $ _ambra_menu = any(scelta_acceleratore(i.kwargs) for i in items if i.kwargs)
    on "show" action [Hide("segnaposto_cg"), If(_ambra_menu, Function(ambra_inizio))]
    on "hide" action Function(ambra_fine)
    on "replaced" action Function(ambra_fine)

    ## Scelta segreta: "..." (segreto=(x, y, larghezza, altezza)):
    ## un'area invisibile sull'immagine, senza effetti al passaggio del mouse
    ## e irraggiungibile da tastiera. Non compare nella lista.
    for i in items:
        if i.kwargs and i.kwargs.get("segreto"):
            button:
                area i.kwargs["segreto"]
                background None
                hover_background None
                keyboard_focus False
                action i.action

    vbox:
        for i in items:
            if i.kwargs and i.kwargs.get("segreto"):
                pass
            ## Frasi con requisito (A3): es.  "Testo" (corruption=15), oppure
            ## un tetto (corruption_max=20). Se manca, la frase resta in grigio.
            elif rifiuto_howard_bloccato(i.kwargs):
                button:
                    action None
                    xalign 0.5
                    vbox:
                        xalign 0.5 ypos 0 yanchor 0.0
                        text i.caption xalign 0.5 color "#ffffff55"
                        text "Locked: Savior complex (Howard)" xalign 0.5 size 22 color "#ff5c7a"
            elif requisiti_di(i.kwargs) and not requisiti_ok(i.kwargs):
                button:
                    action None
                    xalign 0.5
                    vbox:
                        ## annulla la posizione di choice_vbox (style_prefix)
                        xalign 0.5 ypos 0 yanchor 0.0
                        text i.caption xalign 0.5 color "#ffffff55"
                        text "Requires " + testo_requisiti(i.kwargs) xalign 0.5 size 22 color "#ff5c7a"
            ## Acceleratori (Jody, 24/11): altro colore, !!! e avviso sotto.
            elif scelta_acceleratore(i.kwargs):
                button:
                    action [SetVariable("_ambra_scelta", True), i.action]
                    xalign 0.5
                    vbox:
                        xalign 0.5 ypos 0 yanchor 0.0 spacing 2
                        text "!!! " + i.caption + " !!!" xalign 0.5 textalign 0.5 color COLORE_ACCELERATORE hover_color COLORE_ACCELERATORE_HOVER
                        for riga in avviso_acceleratore(i.kwargs):
                            text riga xalign 0.5 textalign 0.5 size 26 color COLORE_ACCELERATORE
            else:
                textbutton i.caption action i.action


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 405
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")


## Schermata del Menu Rapido ###################################################
##
## Il menu rapido è mostrato durante il gioco per fornire accesso facile ai menu
## esterni.

screen quick_menu():

    ## Assicura che compaia in cima ad altri screen.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("Back") action Rollback()
            textbutton _("Diary") action ShowMenu('diario')
            textbutton _("History") action ShowMenu('history')
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Save") action ShowMenu('save')
            textbutton _("Q.Save") action QuickSave()
            textbutton _("Q.Load") action QuickLoad()
            textbutton _("Preferences") action ShowMenu('preferences')


## Questo codice assicura che il quick menu sia mostrato nel gioco, a meno che
## il giocatore non nasconda esplicitamente l'interfaccia.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_menu is hbox
style quick_button is default
style quick_button_text is button_text

style quick_menu:
    xalign 0.5
    yalign 1.0

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Main Menu e Game Menu
################################################################################

## Schermata di navigazione ####################################################
##
## Questa schermata è inclusa nei menu principale e di gioco, e consente di
## navigare verso altri menu o di iniziare il gioco.

screen navigation(principale=False):

    vbox:
        ## Nel menu iniziale i pulsanti sono scritti sulle righe del taccuino
        ## (vedi main_menu); nei menu di gioco stanno a sinistra.
        if principale:
            style_prefix "mm_navigation"
        else:
            style_prefix "navigation"
            xpos gui.navigation_xpos
            yalign 0.5
            spacing gui.navigation_spacing

        if main_menu:

            textbutton _("Start") action Start()

        else:

            textbutton _("Diary") action ShowMenu("diario")

            textbutton _("History") action ShowMenu("history")

            textbutton _("Save") action ShowMenu("save")

        textbutton _("Load") action ShowMenu("load")

        textbutton _("Preferences") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("End Replay") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("Main Menu") action MainMenu()

        textbutton _("About") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## L'Aiuto non è necessario o rilevante sui dispositivi mobili.
            textbutton _("Help") action ShowMenu("help")

        if renpy.variant("pc"):

            ## Il pulsante esci è vietato su iOS e inutile su Android e sul Web.
            textbutton _("Quit") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Schermata del menu principale ###############################################
##
## Usato per mostrare il menu principale quando si avvia Ren'Py.
##
## https://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## Questo assicura che ogni altro menu sia rimpiazzato.
    tag menu

    add gui.main_menu_background

    ## Le voci sono scritte a mano su un taccuino appoggiato nella nebbia a destra.
    ## La pagina (gui/taccuino.png) si ridisegna con tools/interfaccia/taccuino.py:
    ## righe e margine di quello script e gli stili mm_navigation vanno tenuti allineati.
    fixed:
        style "mm_taccuino"
        at taccuino_inclinato

        add "gui/taccuino.png"

        ## Il comando 'use' include un'altra schermata all'interno della corrente.
        ## I contenuti effettivi del menu principale sono nella schermata di
        ## navigazione.
        use navigation(principale=True)

    if gui.show_name:

        vbox:
            style "main_menu_vbox"

            text "[config.name!t]":
                style "main_menu_title"

            text "[config.version]":
                style "main_menu_version"


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_frame:
    xsize 420
    yfill True

    background "gui/overlay/main_menu.png"

style main_menu_vbox:
    xalign 0.95
    xmaximum 1200
    ypos 0.56

## Taccuino del menu iniziale: pagina 440x520 dentro un'immagine 520x600
## (40 px di bordo per ombra e spirale), righe ogni 60 px dalla y 132 della pagina,
## margine rosso alla x 74. Le voci sono scritte in Caveat sulle prime sei righe.
style mm_taccuino is empty
style mm_taccuino:
    xysize (520, 600)
    xpos 1355
    ypos 425

transform taccuino_inclinato:
    rotate -1.5
    rotate_pad False
    transform_anchor True

style mm_navigation_vbox is vbox
style mm_navigation_button is button
style mm_navigation_button_text is button_text
style mm_navigation_vbox:
    xpos 40 + 92
    ypos 40 + 132 - 60
    spacing 0
style mm_navigation_button:
    xminimum 330
    ysize 60
    padding (0, 0)
    background None
    ## La freccetta rossa a matita compare nel margine accanto alla voce in hover.
    hover_foreground Transform("gui/taccuino_freccia.png", xpos=-58, yalign=0.78)
    selected_foreground Transform("gui/taccuino_freccia.png", xpos=-58, yalign=0.78)
style mm_navigation_button_text:
    font "fonts/Caveat-Regular.ttf"
    size 52
    xalign 0.0
    yalign 1.0
    yoffset 19
    outlines []
    ## Inchiostro blu-nero; in hover rosso e ripassato (grassetto); disattivata a matita.
    idle_color "#2a2440"
    hover_color "#b3243f"
    selected_color "#b3243f"
    insensitive_color "#2a24405c"
    hover_font "fonts/Caveat-Bold.ttf"
    selected_font "fonts/Caveat-Bold.ttf"

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")
    color "#c8385a"
    xalign 1.0
    outlines [(3, "#ffffffcc", 0, 0)]

style main_menu_version:
    properties gui.text_properties("version")
    color "#3b1830aa"
    xalign 1.0


## Schermata del Menu di Gioco #################################################
##
## Costituisce la struttura comune di qualunque schermata del menu di gioco.
## Viene avviato nella schermata del titolo, e mostra lo sfondo, il titolo e la
## navigazione.
##
## Il parametro 'scroll' può essere None, oppure uno fra "viewport" o "vpgrid".
## Questa schermata è progettata per essere usata con uno o più figli, che sono
## trasclusi (piazzati) dentro di esso.

screen game_menu(title, scroll=None, yinitial=0.0, spacing=0):

    style_prefix "game_menu"

    ## Lo stesso sfondo (acquerello color vino) sia dal menu iniziale sia in gioco.
    add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Riserva spazio per la sezione di navigazione.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        yinitial yinitial
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            spacing spacing

                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial yinitial

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        spacing spacing

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("Back"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 45
    top_padding 180

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 420
    yfill True

style game_menu_content_frame:
    left_margin 60
    right_margin 30
    top_margin 15

style game_menu_viewport:
    xsize 1380

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 15

style game_menu_label:
    xpos 75
    ysize 180

style game_menu_label_text:
    size 75
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -45


## Schermata delle informazioni ################################################
##
## Questa schermata visualizza i crediti e le informazioni di copyright sul
## gioco e su Ren'Py.
##
## Non c'è niente di speciale in questa schermata, pertanto può servire come
## esempio su come si crea una schermata personalizzata.

screen about():

    tag menu

    ## Questo comando 'use' include la schermata game_menu all'interno della
    ## corrente. Il figlio di vbox è quindi incluso nel viewport all'interno
    ## dello screen game_menu. 
    use game_menu(_("About"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            text _("Version [config.version!t]\n")

            ## gui.about viene di solito impostato in options.rpy.
            if gui.about:
                text "[gui.about!t]\n"

            text _("Made with {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only].\n\n[renpy.license!t]")


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size


## Schermate di Caricamento e Salvataggio ######################################
##
## Questi screen sono responsabili per la possibilità di salvare il gioco e
## caricarlo di nuovo. Dato che condividono praticamente tutto, entrambi sono
## implementati in relazione a un terzo screen, file_slot.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("Save"))


screen load():

    tag menu

    use file_slots(_("Load"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("Page {}"), auto=_("Automatic saves"), quick=_("Quick saves"))
    ## Salvataggi automatici sfogliabili (Jody 05/12): Ren'Py ne mostra solo una pagina,
    ## qui si va indietro fino a config.autosave_slots. 0 = i più recenti.
    default pagina_auto = 0
    $ _per_pagina = gui.file_slot_cols * gui.file_slot_rows
    $ _pagine_auto = max(1, (config.autosave_slots + _per_pagina - 1) // _per_pagina)
    $ _scarto_auto = pagina_auto * _per_pagina if persistent._file_page == "auto" else 0

    use game_menu(title):

        fixed:

            ## Questo garantisce che l'input riceva un'eventuale pressione di
            ## Invio prima che accada ad altri pulsanti.
            order_reverse True

            ## Il nome della pagina, che può essere cambiato cliccando su un
            ## pulsante.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## La griglia di slot.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1 + _scarto_auto

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%A, %B %d %Y, %H:%M"), empty=_("empty slot")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Pulsanti per accedere ad altre pagine.
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                if persistent._file_page == "auto" and _pagine_auto > 1:
                    hbox:
                        xalign 0.5
                        spacing gui.page_spacing
                        textbutton _("« Newer") action SetScreenVariable("pagina_auto", max(0, pagina_auto - 1)) sensitive pagina_auto > 0
                        text "[pagina_auto + 1] / [_pagine_auto]" style "page_button_text" yalign 0.5
                        textbutton _("Older »") action SetScreenVariable("pagina_auto", min(_pagine_auto - 1, pagina_auto + 1)) sensitive pagina_auto < _pagine_auto - 1

                hbox:
                    xalign 0.5

                    spacing gui.page_spacing

                    textbutton _("<") action FilePagePrevious()
                    key "save_page_prev" action FilePagePrevious()

                    if config.has_autosave:
                        textbutton _("{#auto_page}A") action FilePage("auto")

                    if config.has_quicksave:
                        textbutton _("{#quick_page}R") action FilePage("quick")

                    ## range(1, 10) fornisce i numeri da 1 a 9.
                    for page in range(1, 10):
                        textbutton "[page]" action FilePage(page)

                    textbutton _(">") action FilePageNext()
                    key "save_page_next" action FilePageNext()

                if config.has_sync:
                    if CurrentScreenName() == "save":
                        textbutton _("Upload Sync"):
                            action UploadSync()
                            xalign 0.5
                    else:
                        textbutton _("Download Sync"):
                            action DownloadSync()
                            xalign 0.5


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 75
    ypadding 5
    xalign 0.5

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Schermata delle preferenze ##################################################
##
## Lo screen preferences (Opzioni) consente al giocatore di configurare il gioco
## per un'esperienza più affine ai suoi gusti.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    use game_menu(_("Preferences"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("Display")
                        textbutton _("Window") action Preference("display", "window")
                        textbutton _("Fullscreen") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("Skip")
                    textbutton _("Unseen Text") action Preference("skip", "toggle")
                    textbutton _("After Choices") action Preference("after choices", "toggle")
                    textbutton _("Transitions") action InvertSelected(Preference("transitions", "toggle"))

                vbox:
                    style_prefix "check"
                    label _("Choices")
                    textbutton _("Show effects") action ToggleField(persistent, "effetti_visibili")
                    textbutton _("Show numbers") action ToggleField(persistent, "numeri_visibili")
                    textbutton _("Show chat type") action ToggleField(persistent, "mostra_tipo_chat")

                ## Vbox addizionali del tipo "radio_pref" o "check_pref" possono
                ## venire aggiunti qui, per offrire ulteriori opzioni al
                ## giocatore.

            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("Text Speed")

                    bar value Preference("text speed")

                    label _("Auto-Forward Time")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("Music Volume")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("Sound Volume")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("Test") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("Voice Volume")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("Test") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("Mute All"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 3

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 338

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 525

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 15

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 675


## Schermata della cronologia ##################################################
##
## Questo è uno screen che mostra una cronologia dei dialoghi al giocatore.
## Benché non vi sia niente di speciale in questo screen, deve accedere alla
## cronologia contenuta in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Evita di predirre questo screen, perché può essere molto grande.
    predict False

    use game_menu(_("History"), scroll=("vpgrid" if gui.history_height else "viewport"), yinitial=1.0, spacing=gui.history_spacing):

        style_prefix "history"

        for h in _history_list:

            window:

                ## Questo dispone le cose appropriatamente, se history_height è
                ## None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Prende il colore dal nome del personaggio, se
                        ## impostato.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("The dialogue history is empty.")


## Determina quali tag possono essere visualizzati nella schermata della
## cronologia.

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }


style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Schermata di aiuto ##########################################################
##
## Uno screen che offre informazioni sulle impostazioni di tastiera e mouse.
## Usa altri screen (keyboard_help, mouse_help, e gamepad_help) per mostrare
## l'effettivo contenuto.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("Help"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 23

            hbox:

                textbutton _("Keyboard") action SetScreenVariable("device", "keyboard")
                textbutton _("Mouse") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("Gamepad") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("Enter")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Space")
        text _("Advances dialogue without selecting choices.")

    hbox:
        label _("Arrow Keys")
        text _("Navigate the interface.")

    hbox:
        label _("Esc")
        text _("Access the game menu.")

    hbox:
        label _("Ctrl")
        text _("Skips dialogue while held down.")

    hbox:
        label _("Tab")
        text _("Toggles dialogue skipping.")

    hbox:
        label _("Page Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Page Down")
        text _("Skips to the last read dialogue.")

    hbox:
        label "H"
        text _("Hides the user interface.")

    hbox:
        label "S"
        text _("Takes a screenshot.")

    hbox:
        label "V"
        text _("Toggles assistive {a=https://www.renpy.org/l/voicing}self-voicing{/a}.")

    hbox:
        label "Shift+A"
        text _("Open the accessibility menu.")


screen mouse_help():

    hbox:
        label _("Left Click")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Middle Click")
        text _("Hides the user interface.")

    hbox:
        label _("Right Click")
        text _("Access the game menu.")

    hbox:
        label _("Mouse Wheel Up")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Mouse Wheel Down")
        text _("Skips to the last read dialogue.")


screen gamepad_help():

    hbox:
        label _("Right Trigger\nA/Bottom Button")
        text _("Advances dialogue and activates the interface.")

    hbox:
        label _("Left Trigger\nLeft Shoulder")
        text _("Rolls back to earlier dialogue.")

    hbox:
        label _("Right Shoulder")
        text _("Skips to the last read dialogue.")

    hbox:
        label _("D-Pad, Sticks")
        text _("Navigate the interface.")

    hbox:
        label _("Start, Guide, B/Right Button")
        text _("Access the game menu.")

    hbox:
        label _("Y/Top Button")
        text _("Hides the user interface.")

    textbutton _("Calibrate") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Schermate addizionali
################################################################################


## Schermata di conferma #######################################################
##
## La schermata di conferma (confirm) è usata quando Ren'Py vuole porre una
## domanda 'sì o no?' al giocatore.
##
## https://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Garantisce che gli altri screen non ricevano input fino a che questo
    ## screen è attivo.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 45

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 150

                textbutton _("Yes") action yes_action
                textbutton _("No") action no_action

    ## Click destro ed ESC rispondono "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Schermata dell'indicatore di salto ##########################################
##
## La schermata skip_indicator è visualizzata per indicare che è in corso la
## modalità salto.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 9

            text _("Skip")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## Questa transform è usata per far lampeggiare le freccie una dopo l'altra.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## Bisogna usare un carattere che contenga il glifo BLACK RIGHT-POINTING
    ## SMALL TRIANGLE.
    font "DejaVuSans.ttf"


## Schermata di notifica #######################################################
##
## La schermata di notifica (notify) è usata per mostrare una notifica al
## giocatore (per esempio, quando si salva rapidamente o si cattura una
## schermata).
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## Schermata NVL ###############################################################
##
## Questa schermata è usata per dialoghi e menu in modalità NVL.
##
## https://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Mostra il dialogo in una vpgrid o in una vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Mostra il menu, se fornito. Il menu può apparire distorto se
        ## config.narrator_menu è impostato a True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## Questo controlla il numero massimo di elementi NVL che possono venire
## mostrati all'unisono.
define config.nvl_list_length = gui.nvl_list_length

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")


## Schermata a bolle ###########################################################
##
## La schermata a bolle (bubble) è usata per visualizzare il dialogo al
## giocatore quando si usano le bolle di dialogo. La schermata a bolle prende
## gli stessi parametri della schermata say, deve creare un visualizzabile
## con l'id "what" e può creare visualizzabili con gli id "namebox", "who" e
## "window".
##
## https://www.renpy.org/doc/html/bubble.html#bubble-screen

screen bubble(who, what):
    style_prefix "bubble"

    window:
        id "window"

        if who is not None:

            window:
                id "namebox"
                style "bubble_namebox"

                text who:
                    id "who"

        text what:
            id "what"

        default ctc = None
        showif ctc:
            add ctc

style bubble_window is empty
style bubble_namebox is empty
style bubble_who is default
style bubble_what is default

style bubble_window:
    xpadding 30
    top_padding 5
    bottom_padding 5

style bubble_namebox:
    xalign 0.5

style bubble_who:
    xalign 0.5
    textalign 0.5
    color "#000"

style bubble_what:
    align (0.5, 0.5)
    text_align 0.5
    layout "subtitle"
    color "#000"

define bubble.frame = Frame("gui/bubble.png", 55, 55, 55, 95)
define bubble.thoughtframe = Frame("gui/thoughtbubble.png", 55, 55, 55, 55)

define bubble.properties = {
    "bottom_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "bottom_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=1),
        "window_bottom_padding" : 27,
    },

    "top_left" : {
        "window_background" : Transform(bubble.frame, xzoom=1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "top_right" : {
        "window_background" : Transform(bubble.frame, xzoom=-1, yzoom=-1),
        "window_top_padding" : 27,
    },

    "thought" : {
        "window_background" : bubble.thoughtframe,
    }
}

define bubble.expand_area = {
    "bottom_left" : (0, 0, 0, 22),
    "bottom_right" : (0, 0, 0, 22),
    "top_left" : (0, 22, 0, 0),
    "top_right" : (0, 22, 0, 0),
    "thought" : (0, 0, 0, 0),
}



################################################################################
## Varianti Mobili
################################################################################

style pref_vbox:
    variant "medium"
    xsize 675

## Dato che un mouse non è presente, rimpiazziamo il quick menu con una versione
## che usa meno pulsanti e più grandi, più facili da toccare.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style "quick_menu"
            style_prefix "quick"

            textbutton _("Back") action Rollback()
            textbutton _("Skip") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("Auto") action Preference("auto-forward", "toggle")
            textbutton _("Menu") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style radio_button:
    variant "small"
    foreground "gui/phone/button/radio_[prefix_]foreground.png"

style check_button:
    variant "small"
    foreground "gui/phone/button/check_[prefix_]foreground.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 510

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 1305

style pref_vbox:
    variant "small"
    xsize 600

style bar:
    variant "small"
    ysize gui.bar_size
    left_bar Frame("gui/phone/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/phone/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    variant "small"
    xsize gui.bar_size
    top_bar Frame("gui/phone/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/phone/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    variant "small"
    ysize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    variant "small"
    xsize gui.scrollbar_size
    base_bar Frame("gui/phone/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/phone/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    variant "small"
    ysize gui.slider_size
    base_bar Frame("gui/phone/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/horizontal_[prefix_]thumb.png"

style vslider:
    variant "small"
    xsize gui.slider_size
    base_bar Frame("gui/phone/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/phone/slider/vertical_[prefix_]thumb.png"

style slider_vbox:
    variant "small"
    xsize None

style slider_slider:
    variant "small"
    xsize 900
