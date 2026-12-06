## =============================================================================
## AUDIO — musiche, ambienti ed effetti
## =============================================================================
## Prompt per generarli: docs/prompt-audio.md (musica con Mureka).
## I file vanno in:
##   audio/musica/<nome>.ogg|.mp3   — musiche in loop
##   audio/ambienti/<nome>.ogg|.mp3 — rumori di fondo in loop (redazione, palestra)
##   audio/suoni/<nome>.ogg|.mp3|.wav — effetti singoli
## Come per le CG: se il file manca il gioco va avanti in silenzio, senza errori.
##
## Uso nelle scene:
##   $ musica("casa")          cambia musica con dissolvenza (stessa musica: non riparte)
##   $ musica(None)            sfuma la musica
##   $ ambiente("redazione")   rumore di fondo in loop;  $ ambiente(None) lo ferma
##   $ suono("sveglia")        effetto singolo

init python:
    renpy.music.register_channel("ambiente", mixer="sfx", loop=True)

    def _file_audio(cartella, nome):
        for est in (".ogg", ".mp3", ".wav", ".opus"):
            percorso = "audio/%s/%s%s" % (cartella, nome, est)
            if renpy.loadable(percorso):
                return percorso
        return None

    def musica(nome, dissolvenza=1.5, loop=True, da=None):
        """loop=False per le canzoni di chiusura; da=secondi per partire a metà brano."""
        if nome is None:
            renpy.music.stop(channel="music", fadeout=dissolvenza)
            return
        f = _file_audio("musica", nome)
        if f:
            if da is not None:
                f = "<from %.2f>%s" % (da, f)
            renpy.music.play(f, channel="music", loop=loop, fadeout=dissolvenza,
                             fadein=dissolvenza, if_changed=(da is None))

    def ambiente(nome, dissolvenza=1.0):
        if nome is None:
            renpy.music.stop(channel="ambiente", fadeout=dissolvenza)
            return
        f = _file_audio("ambienti", nome)
        if f:
            renpy.music.play(f, channel="ambiente", loop=True, fadeout=dissolvenza,
                             fadein=dissolvenza, if_changed=True)

    def suono(nome):
        f = _file_audio("suoni", nome)
        if f:
            renpy.sound.play(f, channel="sound")

    def voce(nome):
        """Battuta doppiata: audio/voce/<nome>, se esiste (Jody 05/12, prologo)."""
        ## voice() (common/00voice.rpy) la lega alla battuta che segue: suonare direttamente sul canale
        ## «voice» non basta, perché Ren'Py lo ferma all'inizio di ogni battuta.
        f = _file_audio("voce", nome)
        if f:
            voice(f)

## Il prologo abbassa la musica (renpy.music.set_volume): se il giocatore esce al menu o
## carica un salvataggio a metà, il volume torna pieno.
init python:
    def _musica_volume_pieno(*args):
        renpy.music.set_volume(1.0, channel="music")
    config.after_load_callbacks.append(_musica_volume_pieno)

label before_main_menu:
    $ _musica_volume_pieno()
    return

## Musica del menu iniziale (se il file esiste).
init 1 python:
    _tema = _file_audio("musica", "tema_principale")
    if _tema:
        config.main_menu_music = _tema
