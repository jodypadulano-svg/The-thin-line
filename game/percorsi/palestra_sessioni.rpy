## Palestra · contatore delle sessioni (Jody, 28/11/2026; soglie 01/12/2026).
## Variabile autonoma: conta le sessioni davvero svolte da Sara e rappresenta il suo livello di
## allenamento, separata da Corruption e Interest Simon. Prima del 25 non esisteva: si ricostruisce
## dai fatti dei giorni 2 (sempre), 8 (facoltativa), 13 (facoltativa), 15, 17 (sempre), 20 (facoltativa), 23 (sempre).
## Progressi (complimenti di Simon) a 8 sessioni; primo allenamento in coppia a 8 sessioni e Interest Simon 25,
## con il montaggio una sola volta (simon_coppia_fatto).

default palestra_sessioni = 0
default palestra_ultimo_giorno = 0
default palestra_generici_svolti = 0
default simon_rifiuti_coppia = 0
default simon_allenamento_livello = 0

define PALESTRA_SOGLIA_PROGRESSI = 8
define PALESTRA_SOGLIA_COPPIA = 8
define SIMON_SOGLIA_COPPIA = 25

init python:
    def palestra_sessioni_passate():
        """Le sessioni fino al giorno 23, ricostruite dai flag (le sessioni obbligatorie sono 4)."""
        facoltative = ("ep1_palestra_da_sola", "ep1_d13_palestra", "ep2_d20_palestra")
        return 4 + sum(1 for f in facoltative if fatto(f))

    def palestra_allinea():
        """Porta il contatore almeno al valore ricostruito (una volta sola, prima della prima sessione contata)."""
        if store.palestra_ultimo_giorno == 0:
            store.palestra_sessioni = max(store.palestra_sessioni, palestra_sessioni_passate())

    def palestra_sessione():
        """Una sessione svolta oggi: +1, al massimo una volta al giorno."""
        palestra_allinea()
        if store.palestra_ultimo_giorno != store.giorno:
            store.palestra_ultimo_giorno = store.giorno
            store.palestra_sessioni += 1

    def palestra_progressi_pronti():
        return store.palestra_sessioni >= PALESTRA_SOGLIA_PROGRESSI and not fatto("simon_progressi_fatto")

    def palestra_coppia_pronta():
        return (store.palestra_sessioni >= PALESTRA_SOGLIA_COPPIA
                and valore_interest("simon") >= SIMON_SOGLIA_COPPIA
                and not percorso("simon").chiuso
                and store.simon_rifiuti_coppia < 3
                and not fatto("simon_coppia_fatto"))


    def simon_registra_primo_allenamento():
        segna("simon_coppia_fatto")
        store.simon_rifiuti_coppia = 0
        interest("simon", 2, "Sara trained with Simon as his partner.")


label palestra_invito_coppia:
    si "I'm doing my own session now. Want to do it with me?"
    menu:
        "Train with him.":
            return True
        "Another time.":
            if simon_rifiuti_coppia == 2:
                n "If you turn Simon down again, training together will no longer be available for the rest of this playthrough."
                menu:
                    "Train with him.":
                        return True
                    "Confirm the refusal.":
                        pass
            $ simon_rifiuti_coppia += 1
            s "I'll do my own session today."
            return False


label palestra_lat_machine:
    $ cg("Evening at the gym. Medium two-shot in training clothes, Simon beside the lat pulldown pointing out the thigh pad while Sara sits at the machine", "images/cg/ep3/d29_g3_lat_regolazione.webp")
    si "Bring the pad down a notch. Sit steady and pull your elbows towards your sides. The bar comes down to your upper chest."
    n "On the first pull Sara leans back far enough to see the light directly above her."
    si "Stay there. Let your elbows do the moving."
    $ via_cg()
    $ cg("Side angle of the same lat pulldown: Sara draws the bar toward her upper chest, torso steady; Simon watches from one step away", "images/cg/ep3/d29_g4_lat_correzione.webp")
    n "She tries again. This time she feels it between her shoulder blades."
    si "That's it. Keep that one."
    $ simon_allenamento_livello = 1
    $ interest("simon", 1, "Sara trained with Simon on the lat pulldown.")
    $ via_cg()
    return


label palestra_allenamento_generico:
    if palestra_generici_svolti % 2 == 0:
        $ cg("Wide view of the mats at the gym in the evening, Sara in training clothes taking a free spot at the end of the row after her warm-up", "images/cg/ep3/d29_g3_sola_tappetini.webp")
        n "Sara finishes warming up, then takes a free spot by the mats. By the time she's done, there's barely anyone left in that corner of the gym."
    else:
        $ cg("Medium profile of Sara in training clothes working through a set at the cable machine on her own, evening gym floor behind her", "images/cg/ep3/d29_g3_sola_cavi.webp")
        n "Sara works through her sets on the cable machine. On the way out she stops by the mats to stretch."
    $ palestra_generici_svolti += 1
    $ via_cg()
    return
