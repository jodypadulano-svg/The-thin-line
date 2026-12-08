## Ordine delle giornate dell'Episodio 2 (docs/mese-1.md).

label ep2_inizio:
    $ episodio = 2
    $ luogo_corrente = ""
    scene bg nero with fade
    n "{size=+20}Episode 2{/size}"
    call ep2_d14
    call ep2_d15
    call ep2_d16
    call ep2_d17
    call ep2_d18
    call ep2_d19
    call ep2_d20
    call ep2_d21
    call ep2_d22
    call ep2_d23
    call ep2_d24
    call ep2_d25
    call ep2_d26
    call ep2_d27
    call ep2_d28
    call ep2_d28_montaggio
    call ep2_teaser
    jump ep2_fine


## Fine dell'Episodio 2 (giorno 28): dopo il taglio a nero del monitor, il teaser dell'Episodio 3
## (Jody 06/12, cambia la decisione del 03/12 senza teaser). Il salvataggio porta le scelte nell'Episodio 3.
label ep2_fine:
    $ musica(None, dissolvenza=0)
    $ luogo_corrente = ""
    scene bg nero with fade
    n "{size=+20}End of Episode 2{/size}"
    n "Thank you for playing. Keep your save to carry your choices into Episode 3."
    ## La dist esclude l'Episodio 3 finché non è pronto (Jody 08/12): senza la label si torna al menu.
    if not renpy.has_label("ep3_inizio"):
        return
    menu:
        "Continue to Episode 3.":
            jump expression "ep3_inizio"
        "Return to the main menu.":
            return
