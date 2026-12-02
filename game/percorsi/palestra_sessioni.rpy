## Palestra · contatore delle sessioni (Jody, 28/11/2026; soglie 01/12/2026).
## Variabile autonoma: conta le sessioni davvero svolte da Sara e rappresenta il suo livello di
## allenamento, separata da Corruption e Interest Simon. Prima del 25 non esisteva: si ricostruisce
## dai fatti dei giorni 2 (sempre), 8 (facoltativa), 13 (facoltativa), 15, 17 (sempre), 20 (facoltativa), 23 (sempre).
## Progressi (complimenti di Simon) a 8 sessioni; primo allenamento in coppia a 8 sessioni e Interest Simon 25,
## con il montaggio una sola volta (simon_coppia_fatto).

default palestra_sessioni = 0
default palestra_ultimo_giorno = 0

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
                and not fatto("simon_coppia_fatto"))
