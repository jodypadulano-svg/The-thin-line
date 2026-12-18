## =============================================================================
## STATO DEL GIOCO — The Thin Line
## =============================================================================
## Tutto ciò che il gioco ricorda delle scelte del giocatore.
## Variabili decise con Jody (docs/decisioni.md, A5-A10):
##   Corruption  — sale con ogni scelta «sbagliata» a favore di un percorso;
##                 apre le scene oltre la soglia di ciascun percorso.
##   Interest    — 9 valori: uno per percorso + uno per Josh. Possono scendere.
##   Suspicion   — il sospetto di Josh: bugie, segreti, rischi con lui vicino.
##   Confidence  — la fiducia in sé di Sara: frasi coraggiose e abiti.
##
## Regole per non rompere i salvataggi tra un episodio e l'altro:
##  - ogni nuova variabile si dichiara con `default`, mai con `$` a inizio partita;
##  - un nuovo attributo di Percorso si aggiunge come attributo di CLASSE;
##  - non rinominare mai una chiave già usata in `fatti`, `percorsi`, `segreti`.

init -10 python:

    def _limita(valore, minimo=0, massimo=100):
        return max(minimo, min(massimo, valore))

    ## Soglie di Corruption per le scene «spinte» di ogni percorso (A7).
    SOGLIA_CORRUPTION = {
        "simon": 15, "ex": 25, "amico": 35, "daniel": 45,
        "amica": 55, "editore": 65, "howard": 75, "capa": 85,
        ## Paul (giorno 39, Jody 18/12): sopra questa soglia il ballo del 39 è la versione lunga, in cui Sara si lascia andare.
        "paul": 40,
    }

    ## Sotto questo Interest verso Josh, Sara non riesce più a fare gesti carini
    ## verso di lui (A6). Valore provvisorio.
    SOGLIA_GENTILE_CON_JOSH = 30

    ## Colori delle notifiche e dei nomi.
    COLORI = {
        "josh": "#8fb3e0", "simon": "#7fd1a8", "daniel": "#c9a0ff",
        "howard": "#b5a48a", "editore": "#d4b483", "amica": "#f0c674",
        "ex": "#e0a07f", "amico": "#9fd0e0", "capa": "#e07fb0", "paul": "#6fc3c9",
        "corruption": "#ff5c7a", "confidence": "#ffd36b", "suspicion": "#ff9f43",
    }

    class Percorso(object):
        """Un percorso relazionale opzionale (uno degli otto archetipi).

        interest: 0-100, interesse di Sara verso di lui/lei (Interest toward XXX).
        tappa:    contatore interno dello slow burn (0 = non iniziato).
        chiuso:   True se Sara ha chiuso la porta: niente più scene del percorso.
        """

        interest = 0
        tappa = 0
        chiuso = False
        incontrato = False

        def __init__(self, chiave, nome, ruolo):
            self.chiave = chiave
            self.nome = nome
            self.ruolo = ruolo
            self.sa_sara = []   # ciò che Sara pensa di lui (frasi brevi)
            self.sai_tu = []    # retroscena che solo il giocatore conosce

        @property
        def aperto(self):
            return self.incontrato and not self.chiuso

        @property
        def soglia(self):
            return SOGLIA_CORRUPTION.get(self.chiave, 0)

    # Testi delle tappe mostrati nel Diario.
    ## N-247: tappe per tutti i percorsi e per i giorni dopo il 20 (14/12/2026).
    TAPPE = {
        "simon":  ["Still a stranger.", "The personal trainer at the gym.", "A kind trainer who remembers her name.",
                   "He made her a plan. Going to the gym on her own feels a little easier now.",
                   "She trains with him now, not just for him.",
                   "He kissed her on his living-room rug. When she said stop, he'd already stopped."],
        "daniel": ["Still a stranger.", "Her partner's arrogant boss.", "Maybe it's not just arrogance.",
                   "She's kissed him. There's no taking that back."],
        "howard": ["Still a stranger.", "The slightly odd neighbour.", "A lonely man she feels sorry for.",
                   "He made her coffee and a cheese sandwich when she was locked out. She keeps picturing him eating alone."],
        "editore": ["Still a stranger.", "A publisher who listened to her dream.",
                    "He's read her fifty pages twice, and he wants the rest.",
                    "He showed her his gold pin. «I give one to friends who stay.»"],
        "capa":   ["Still a stranger.", "The paper's owner. She notices everything and says almost nothing.",
                   "Barbara's special intern. When Barbara calls, Sara goes."],
        "ex":     ["Still a stranger.", "Her first love, back after four years apart. He still makes her laugh.",
                   "She kissed him in the room upstairs. She was the one who stopped."],
        "amica":  ["Her best friend. Loud, loyal, impossible to lie to."],
        "amico":  ["[nome_compagno]'s best friend since school. Almost family."],
        ## Paul (giorno 39): testo provvisorio della prima tappa, da approvare con Jody.
        "paul":   ["Still a stranger.", "[nome_compagno]'s old friend from tennis. He knows track nine."],
    }

    NOMI_VARIABILI = {
        "corruption": "Corruption",
        "confidence": "Confidence",
        "suspicion": "Suspicion",
    }

    ## Le variabili nello store si chiamano sara_corruption, sara_confidence,
    ## josh_suspicion: i nomi brevi sono riservati alle funzioni.
    VARIABILE_STORE = {
        "corruption": "sara_corruption",
        "confidence": "sara_confidence",
        "suspicion": "josh_suspicion",
    }

    def percorso(chiave):
        return store.percorsi[chiave]

    ## Nomi e ruoli mostrati a schermo, per chiave: così anche i salvataggi
    ## fatti prima della traduzione mostrano l'inglese.
    NOMI_PERCORSI = {
        "daniel": "Daniel", "simon": "Simon", "howard": "Howard", "editore": "Magnus",
        "amica": "Joanie", "ex": "Jacob", "amico": "Darius", "capa": "Barbara",
        "paul": "Paul",
    }
    RUOLI_PERCORSI = {
        "daniel": "Your partner's boss", "simon": "The personal trainer",
        "howard": "The neighbour", "editore": "The publisher",
        "amica": "Your best friend", "ex": "Your ex-boyfriend",
        "amico": "Your partner's best friend", "capa": "The newspaper's owner",
        "paul": "Your partner's old friend",
    }

    def nome_percorso(p):
        return NOMI_PERCORSI.get(p.chiave, p.nome)

    def ruolo_percorso(p):
        return RUOLI_PERCORSI.get(p.chiave, p.ruolo)

    def nome_interest(chiave):
        if chiave == "josh":
            return store.nome_compagno
        return nome_percorso(percorso(chiave))

    ## --- Interest -----------------------------------------------------------

    def interest(chiave, delta, motivo=None):
        """Interest di Sara verso un percorso o verso Josh ("josh")."""
        if delta == 0:
            return
        if chiave == "josh":
            store.interest_josh = _limita(store.interest_josh + delta)
        else:
            p = percorso(chiave)
            if p.chiuso:
                return
            p.interest = _limita(p.interest + delta)
        _annuncia("Interest " + nome_interest(chiave), delta, COLORI.get(chiave, "#ffffff"), motivo)

    def valore_interest(chiave):
        if chiave == "josh":
            return store.interest_josh
        return percorso(chiave).interest

    def gentile_con_josh():
        """Sara riesce ancora a fare gesti carini verso Josh?"""
        return store.interest_josh >= SOGLIA_GENTILE_CON_JOSH

    ## --- Variabili di Sara ---------------------------------------------------

    def _variabile(nome, delta, motivo):
        if delta == 0:
            return
        campo = VARIABILE_STORE[nome]
        valore = getattr(store, campo) + delta
        setattr(store, campo, max(0, valore) if nome == "corruption" else _limita(valore))
        _annuncia(NOMI_VARIABILI[nome], delta, COLORI[nome], motivo)

    def corruption(delta, motivo=None):
        _variabile("corruption", delta, motivo)

    def confidence(delta, motivo=None):
        _variabile("confidence", delta, motivo)

    def suspicion(delta, motivo=None):
        _variabile("suspicion", delta, motivo)

    def oltre_soglia(chiave):
        """True se la Corruption di Sara basta per le scene «spinte» del percorso."""
        return store.sara_corruption >= SOGLIA_CORRUPTION[chiave]

    ## --- Requisiti delle frasi (A3) ------------------------------------------
    ## Nel menu:   "Testo della frase" (corruption=15):
    ##             "Testo" (confidence=25, simon=10):
    ## Chiavi: corruption, confidence, suspicion, josh, oppure la chiave di un
    ## percorso (= Interest verso di lui). Se il requisito non è soddisfatto la
    ## frase resta visibile in grigio con il requisito accanto (screen choice).

    def _valore_requisito(chiave):
        if chiave in NOMI_VARIABILI:
            return getattr(store, VARIABILE_STORE[chiave])
        return valore_interest(chiave)

    def _nome_requisito(chiave):
        if chiave in NOMI_VARIABILI:
            return NOMI_VARIABILI[chiave]
        return "Interest " + nome_interest(chiave)

    ## Argomenti delle scelte che NON sono requisiti (es. la scelta segreta).
    CHIAVI_SPECIALI = ("segreto", "rifiuto_howard", "acceleratore")

    ## Scelte che attivano un tratto kinky permanente (Jody, 24/11): Crocerossina,
    ## stagista, fantasia di Joanie. Nel menu: "Testo" (acceleratore=True). Anche
    ## con una condizione: (acceleratore=howard_abbraccio_prolungamenti >= 2).
    COLORE_ACCELERATORE = "#ffb347"
    COLORE_ACCELERATORE_HOVER = "#ffe3b0"
    AVVISO_ACCELERATORE = ("KINK ACCELERATOR: this choice fast-tracks kinky content.",
        "If you want the story to keep its normal pace, don't choose it.")

    ## (acceleratore="finale"): esce dalla storia e va a un finale forzato.
    AVVISO_FINALE = ("FORCED ENDING: this choice leaves the main story and goes straight to an ending.",
        "You can come back to this choice afterwards.")

    def avviso_acceleratore(kwargs):
        return AVVISO_FINALE if (kwargs or {}).get("acceleratore") == "finale" else AVVISO_ACCELERATORE

    def scelta_acceleratore(kwargs):
        return bool((kwargs or {}).get("acceleratore"))

    def requisiti_di(kwargs):
        """Solo i requisiti veri di una scelta, senza le chiavi speciali."""
        return {k: v for k, v in (kwargs or {}).items() if k not in CHIAVI_SPECIALI}

    def requisiti_ok(requisiti):
        """Minimi: corruption=15 (almeno 15). Tetti: corruption_max=20 (al massimo 20)."""
        for k, v in requisiti_di(requisiti).items():
            if k.endswith("_max"):
                if _valore_requisito(k[:-4]) > v:
                    return False
            elif _valore_requisito(k) < v:
                return False
        return True

    def testo_requisiti(requisiti):
        parti = []
        for k, v in requisiti_di(requisiti).items():
            if k.endswith("_max"):
                parti.append("{} {{font=DejaVuSans.ttf}}≤{{/font}} {}".format(_nome_requisito(k[:-4]), v))
            else:
                parti.append("{} {}".format(_nome_requisito(k), v))
        return " · ".join(parti)

    def rifiuto_howard_bloccato(kwargs):
        """Opzione di rifiuto disabilitata dal tratto Crocerossina (solo Howard)."""
        return bool((kwargs or {}).get("rifiuto_howard") and store.complesso_crocerossina)

    def segreto_trovato(descrizione):
        """Segreto dei dev trovato dal giocatore: notifica e riga nel Diario."""
        if descrizione not in store.segreti_trovati:
            store.segreti_trovati.append(descrizione)
            _annuncia_testo("You found a secret!")

    ## --- Percorsi, Diario, segreti, fatti ---------------------------------------

    def incontra(chiave):
        """Primo incontro: da qui il personaggio compare nel Diario."""
        p = percorso(chiave)
        if not p.incontrato:
            p.incontrato = True
            _annuncia_testo("Diary: new page — {}".format(nome_percorso(p)))

    def tappa(chiave, nuova):
        """Porta un percorso alla tappa indicata (mai indietro)."""
        p = percorso(chiave)
        if not p.chiuso and nuova > p.tappa:
            p.tappa = nuova

    def chiudi(chiave):
        p = percorso(chiave)
        if not p.chiuso:
            p.chiuso = True
            _annuncia_testo("Sara closed the door on {}.".format(nome_percorso(p)))

    def nota_sara(chiave, testo):
        """Ciò che Sara pensa o crede: pagina 'Cosa sa Sara' del Diario."""
        p = percorso(chiave)
        if testo not in p.sa_sara:
            p.sa_sara.append(testo)

    def retroscena(chiave, testo):
        """Ciò che il giocatore ha visto e Sara no: pagina 'Cosa sai tu'."""
        p = percorso(chiave)
        if testo not in p.sai_tu:
            p.sai_tu.append(testo)
            _annuncia_testo("Diary: behind the scenes — {}".format(nome_percorso(p)))

    def segreto(chiave, descrizione, sospetto=3):
        """Qualcosa che Sara tiene nascosto a Josh. Nasconderlo alza la Suspicion."""
        if chiave not in store.segreti:
            store.segreti[chiave] = descrizione
            _annuncia_testo("Sara has a secret.")
            suspicion(sospetto)

    def segna(chiave, valore=True):
        """Ricorda un fatto o una scelta (es. 'ep1_palestra_da_sola')."""
        store.fatti[chiave] = valore

    def fatto(chiave):
        return store.fatti.get(chiave, False)


## Preferenze del giocatore (valgono per tutte le partite). A2: tutto visibile
## di default; dalle Opzioni si può nascondere.
default persistent.effetti_visibili = True
default persistent.numeri_visibili = True

## Nome del compagno: lo sceglie il giocatore all'inizio.
default nome_compagno = "Josh"

## Sara.
default sara_corruption = 0
default sara_confidence = 20       # una sognatrice che non crede abbastanza in sé
default josh_suspicion = 0
default interest_josh = 80    # parte da una coppia felice

## Howard, giorno 9: ogni prolungamento dell'abbraccio vale Interest Howard +1.
## Dopo tre conferme Sara attiva permanentemente il Complesso della Crocerossina.
## Le scelte future di rifiuto marcate (rifiuto_howard=True) restano visibili ma grigie.
default howard_abbraccio_prolungamenti = 0
default complesso_crocerossina = False

## Howard, la scala delle visite (21/11): visite accettate a casa sua. Il giorno 9
## è lo step 1; ogni «sì» a un invito porta allo step successivo, ogni «no» non
## cambia niente. Vedi docs/narrative/howard-scala-visite.md.
default howard_visite = 0
default sara_cameriera = False

## Giorno 12: la pagina del primo pezzo di Sara («7» il cinema, «11» il parcheggio).
default pagina_articolo = ""

## Percorsi. I quattro senza scheda esistono già per non rompere i salvataggi.
default percorsi = {
    "daniel":  Percorso("daniel", "Daniel", "Your partner's boss"),
    "simon":   Percorso("simon", "Simon", "The personal trainer"),
    "howard":  Percorso("howard", "Howard", "The neighbour"),
    "editore": Percorso("editore", "Magnus", "The publisher"),
    ## Joanie: percorso 5, il lato sentimentale emerge molto più avanti.
    ## Non chiamare incontra("amica") finché il percorso non si apre.
    "amica":   Percorso("amica", "Joanie", "Your best friend"),
    "ex":      Percorso("ex", "Jacob", "Your ex-boyfriend"),
    "amico":   Percorso("amico", "Darius", "Your partner's best friend"),
    "capa":    Percorso("capa", "Barbara", "The newspaper's owner"),
    ## Paul (giorno 39, Jody 14 e 18/12): Interest visibile dal 39. I vecchi salvataggi lo ricevono al caricamento.
    "paul":    Percorso("paul", "Paul", "Your partner's old friend"),
}

init python:
    def _aggiungi_percorso_paul():
        if "paul" not in store.percorsi:
            store.percorsi["paul"] = Percorso("paul", "Paul", "Your partner's old friend")
    config.after_load_callbacks.append(_aggiungi_percorso_paul)

## Segreti di Sara: chiave -> descrizione.
default segreti = {}

## Fatti e scelte puntuali.
default fatti = {}

## Segreti dei dev trovati dal giocatore (es. la scelta segreta del giorno 2).
default segreti_trovati = []

## Calendario della storia (lineare, niente grind).
default giorno = 0
default episodio = 1
