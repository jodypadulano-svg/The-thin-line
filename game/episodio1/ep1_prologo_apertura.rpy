## =============================================================================
## PROLOGO D'APERTURA (Jody, 05/12/2026)
## =============================================================================
## Prima del giorno 1, dopo la scelta del nome del compagno.
## 1. Flash-forward ALLEGORICO (Jody 05/12: niente porte, luoghi o persone reali, così il
##    giocatore non aspetta una scena precisa): la linea sottile, un tratto di matita
##    fra il mondo pastello di Sara e un colore più intenso senza forma. Non ha mai
##    tradito, ha sempre giudicato chi lo fa; con lui non va tutto come voleva; deve decidere.
## 2. Pausa, poi la voce maliziosa: «Oh, well...».
## 3. «Some weeks earlier»: Sara presenta la sua vita (casa, compagno, Joanie, lavoro,
##    scrittura). Per ora è tutto qui, ed è sinceramente felice (manifesto §1).
## 4. Invita il giocatore a seguirla.
## Voce: voce("prologo_NN") suona audio/voce/prologo_NN se esiste, altrimenti silenzio.
## CG: prologo_cg() mostra la CG nuova se esiste, altrimenti una CG dell'episodio 1
## (o il nero), così il gioco non mostra mai segnaposti.

define spm = Character(None, what_italic=True, what_color="#f0a8c8", what_prefix="(", what_suffix=")")

init python:
    def prologo_cg(nuova, riserva=None):
        for img in (nuova, riserva):
            if img and renpy.loadable(img):
                renpy.hide_screen("segnaposto_cg")
                renpy.show("cg_corrente", what=Transform(img, fit="cover", xysize=(config.screen_width, config.screen_height)))
                renpy.with_statement(dissolve)
                return
        via_cg()

label prologo_apertura:
    $ luogo_corrente = ""
    scene bg nero with fade
    ## Musica del flash-forward, a volume basso (Jody 05/12): sfuma nella pausa prima di «Oh, well...».
    $ renpy.music.set_volume(0.35, channel="music")
    $ musica("prologo_intro", dissolvenza=2.0)
    $ renpy.pause(1.0, hard=True)

    ## --- 1 · Il flash-forward (allegorico: nessun luogo, persona o momento reale) ---
    $ prologo_cg("images/cg/prologo/p01_linea.webp")
    $ voce("prologo_01")
    sp "There's a line. There always has been. Thin as a pencil stroke."
    $ voce("prologo_02")
    sp "I've lived my whole life on this side of it, and I have never once crossed it. I want that to be clear, if only to myself."

    $ prologo_cg("images/cg/prologo/p02_piedi.webp")
    $ voce("prologo_03")
    sp "On this side there's a man I love, and a life I chose."
    $ voce("prologo_04")
    sp "It isn't all turning out the way I hoped. I won't pretend it is."

    $ prologo_cg("images/cg/prologo/p03_colore.webp")
    $ voce("prologo_05")
    sp "But that was never a reason. Not for me."
    $ voce("prologo_06")
    sp "I've watched other people step over it, and I always wondered how. How do you love someone, and step over anyway?"
    $ voce("prologo_07")
    sp "I judged them. Quietly, every single time."

    $ prologo_cg("images/cg/prologo/p04_riflesso.webp")
    $ voce("prologo_08")
    sp "And now the line is right here, under my feet. Nobody ever told me the other side had colours."
    $ voce("prologo_09")
    sp "Stay the woman I've always been. Or become the one I swore I'd never be."
    $ voce("prologo_10")
    sp "It's one step. That's all it is. One step."

    ## --- 2 · La pausa e la voce maliziosa -----------------------------------------
    $ via_cg()
    $ musica(None, dissolvenza=2.5)
    scene bg nero with dissolve
    $ renpy.pause(2.5, hard=True)
    $ renpy.music.set_volume(1.0, channel="music")
    $ prologo_cg("images/cg/prologo/p05_sorriso.webp")
    $ voce("prologo_11")
    spm "Oh, well..."
    $ via_cg()
    scene bg nero with fade
    $ renpy.pause(1.0, hard=True)

    ## --- 3 · Qualche settimana prima ---------------------------------------------
    n "{size=+20}Some weeks earlier{/size}"
    $ musica("casa")

    $ prologo_cg("images/cg/prologo/p06_casa.webp", "images/cg/ep1/casa_cucina_base.webp")
    $ voce("prologo_12")
    sp "Hi. I'm Sara. Sara Collins, twenty-seven, and this is my life. From the outside it isn't much to look at. I like it anyway."
    $ voce("prologo_13")
    sp "This is our flat. Too many stairs, a radiator that sings at night, and a kitchen just big enough for two people who like each other."

    $ prologo_cg("images/cg/prologo/p07_compagno.webp", "images/cg/ep1/d4_13_divano_josh.webp")
    ## Doppiata con «my boyfriend» (Jody 05/12): vale per qualunque nome.
    $ voce("prologo_14")
    sp "And this is [nome_compagno]. He's kind, he's funny without trying, and he can't iron a shirt to save his life."
    $ voce("prologo_15")
    sp "He's mine. We fit."

    $ prologo_cg("images/cg/prologo/p08_joanie.webp", "images/cg/ep1/d2_15_joanie_sussurra.webp")
    $ voce("prologo_16")
    sp "This is Joanie, my best friend. Braver than me, louder than me, and convinced I need, quote, «a little more chaos»."
    $ voce("prologo_17")
    sp "I keep telling her I'm fine with the amount I've got."

    $ prologo_cg("images/cg/prologo/p09_lavoro.webp", "images/cg/ep1/d1_03_scrivania.webp")
    $ voce("prologo_18")
    sp "This is where I work. A newspaper, a desk by the window, and the culture page. Page twenty-six, on a good day. It pays the rent. Mostly."

    $ prologo_cg("images/cg/prologo/p10_scrittura.webp", "images/cg/ep1/d4_12_sara_scrive.webp")
    $ voce("prologo_19")
    sp "And this is what I actually want. A novel. Mine. It's been stuck on the same door for a month, but one day I'm going to find out what's on the other side."

    $ voce("prologo_20")
    sp "So that's me. A man I love, a friend who drags me places, a job that pays the bills, and a story I haven't finished yet."
    $ voce("prologo_21")
    sp "For now, that's all there is. And honestly? It's enough."

    ## --- 4 · L'invito ------------------------------------------------------------
    $ prologo_cg("images/cg/prologo/p11_invito.webp")
    $ voce("prologo_22")
    sp "But nothing stays the same for ever, does it?"
    $ voce("prologo_23")
    sp "Come with me. Let's find out where I end up."

    $ via_cg()
    $ musica(None)
    scene bg nero with fade
    return
