"""Prompt completo e riferimenti da allegare per una CG, presi dalla scheda d'inquadrature del giorno.

Uso, dalla cartella del gioco:
    python tools/immagini/allegati.py 28 A1               la prima CG col codice A1
    python tools/immagini/allegati.py 28 abito_14         la CG il cui file contiene «abito_14»
    python tools/immagini/allegati.py 28 B1 --variante 14 per le righe con più file (_sobrio, _14, _deciso)
    python tools/immagini/allegati.py 28 A1 --txt prompt.txt   scrive anche il prompt in un file

Stampa:
  - il prompt: frase fissa della scheda + prompt della CG, con la frase fissa intera di ogni personaggio
    alla sua prima menzione, e in fondo l'elenco dei riferimenti con i percorsi completi;
  - i riferimenti in ordine, un percorso per riga (da allegare su Mage o da passare a comfy_genera.py);
  - un avviso per ogni riferimento che non trova.
I riferimenti vengono dalla colonna «Allega» della tabella: personaggi (dalla tabella dei personaggi),
file fra apici inversi (luoghi, CG) e codici di altre CG della scheda (L1, A1 sobrio, E2a...).
"""
import os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import scheda as sk

sys.stdout.reconfigure(encoding="utf-8")
## Riferimenti ufficiali dal 01/12/2026 (Jody): le schede più vecchie citano ancora i file superati.
SOSTITUZIONI = {
    "sara_character_sheet_ufficiale.jpg": "Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg",
    "josh_acquerello_candidato.webp": "Josh_ufficiale/Josh_character_sheet_ufficiale.webp",
}
SARA_FILE = ["Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg", "sara_acquerello_riferimento_v2_capelli_mossi.webp"]
SARA_FRASE = ("Sara, 27, softly wavy shoulder-length chestnut-brown hair with warm copper highlights exactly as in "
              "the character sheet, not curly, freckles, brown eyes, slim, large breasts, same large bust size as "
              "in the reference images")
VARIANTI = ("sobrio", "14", "deciso", "gentile", "audace", "verde")


def variante_di(nome):
    stem = os.path.splitext(os.path.basename(nome))[0]
    coda = stem.rsplit("_", 1)[-1]
    return coda if coda in VARIANTI else None


def scegli_file(s, codice, variante, avvisi):
    """Il file di un'altra CG indicata col suo codice (es. «A1 sobrio», «E2a», «L1»)."""
    parti = codice.split()
    cod, parola = parti[0], (parti[1] if len(parti) > 1 else None)
    nomi = [f for p in s["prompt"] if p["codice"].lower() == cod.lower() for f in p["file"]]
    if not nomi:  # codici scritti solo nella tabella, es. «(L1, in `riferimenti/luoghi/`)»
        nomi = [f for r in s["cg"] if re.search(r"\b%s\b" % re.escape(cod), r["cella_file"]) for f in r["file"]]
    if not nomi:
        return None
    for chiave in (parola, variante):
        if chiave:
            adatti = [n for n in nomi if chiave.lower() in os.path.splitext(n)[0].lower()]
            if adatti:
                return adatti[0]
    if len(nomi) > 1:
        avvisi.append("%s ha più file (%s): uso %s" % (cod, ", ".join(nomi), nomi[0]))
    return nomi[0]


def ufficiali(s, avvisi):
    """Sara e Josh sempre coi riferimenti e la frase ufficiali, anche nelle schede vecchie."""
    sara = s["personaggi"].get("sara")
    if sara:
        if [os.path.basename(f).lower() for f in sara["file"]] != [os.path.basename(f).lower() for f in SARA_FILE]:
            avvisi.append("Sara: la scheda cita %s, uso i riferimenti ufficiali" % ", ".join(sara["file"]))
            sara["file"] = list(SARA_FILE)
        if sara["frase"].rstrip(". ") != SARA_FRASE:
            avvisi.append("Sara: frase fissa della scheda diversa, uso quella ufficiale")
            sara["frase"] = SARA_FRASE
    for p in s["personaggi"].values():
        nuovi = [SOSTITUZIONI.get(os.path.basename(f).lower(), f) for f in p["file"]]
        if nuovi != p["file"] and p["nome"].lower() != "sara":
            avvisi.append("%s: riferimento superato sostituito con %s" % (p["nome"], ", ".join(nuovi)))
        p["file"] = list(dict.fromkeys(nuovi))


def riferimenti(s, allega, variante, avvisi):
    """Lista di (etichetta, percorso o None) nell'ordine della colonna «Allega»."""
    risultato = []
    # Separa sulle virgole fuori dagli apici inversi.
    voci = [v.strip() for v in re.split(r",(?=(?:[^`]*`[^`]*`)*[^`]*$)", allega) if v.strip()]
    for voce in voci:
        voce_pulita = re.sub(r"\*", "", voce).strip()
        if voce_pulita in ("—", "-", ""):
            continue
        file_in_voce = re.findall(r"`([^`]+)`", voce_pulita)
        if file_in_voce:
            for f in file_in_voce:
                if os.path.basename(f).lower() in SOSTITUZIONI:
                    avvisi.append("%s superato: uso %s" % (f, SOSTITUZIONI[os.path.basename(f).lower()]))
                    f = SOSTITUZIONI[os.path.basename(f).lower()]
                risultato.append((f, sk.trova(f)))
            continue
        nome = voce_pulita.split()[0].lower()
        if nome in s["personaggi"]:
            for f in s["personaggi"][nome]["file"]:
                risultato.append(("%s: %s" % (s["personaggi"][nome]["nome"], f), sk.trova(f)))
            continue
        if re.match(r"^[A-Za-z]+\d+[a-z]?\b", voce_pulita):
            f = scegli_file(s, voce_pulita, variante, avvisi)
            if f:
                risultato.append(("%s: %s" % (voce_pulita, f), sk.trova(f)))
                continue
        risultato.append((voce_pulita, None))
    return risultato


def componi(s, testo, rif):
    """Frase della scheda + prompt con le frasi fisse dei personaggi alla prima menzione + riferimenti."""
    for chiave, p in s["personaggi"].items():
        if p["frase"]:
            testo = re.sub(r"\b%s\b(?!['’]s\b),?" % re.escape(p["nome"]), lambda m, f=p["frase"].rstrip(". "): f + ",", testo, count=1)
    righe = [s["frase"] or "", testo, ""]
    trovati = [p for _, p in rif if p]
    if trovati:
        righe.append("References, in order:")
        righe += ["%d. %s" % (i, p) for i, p in enumerate(trovati, 1)]
    return "\n".join(r for r in righe if r is not None).strip()


def main():
    argomenti, opzioni = [], {}
    a = sys.argv[1:]
    while a:
        x = a.pop(0)
        if x in ("--variante", "--txt"):
            opzioni[x] = a.pop(0) if a else ""
        else:
            argomenti.append(x)
    if len(argomenti) < 2 or not argomenti[0].isdigit():
        raise SystemExit(__doc__)
    giorno, cerca = int(argomenti[0]), " ".join(argomenti[1:])
    s = sk.leggi(giorno)
    if not s or not s["cg"]:
        raise SystemExit("Il giorno %d non ha una scheda d'inquadrature con la tabella delle CG." % giorno)

    # La riga della tabella: per codice (dal prompt «### A1 · `file`») o per parte del nome del file.
    variante = opzioni.get("--variante")
    candidati = [f for p in s["prompt"] if p["codice"].lower() == cerca.lower() for f in p["file"]]
    if not candidati:
        candidati = [f for r in s["cg"] for f in r["file"] if cerca.lower() in f.lower()]
    if variante:
        candidati = [f for f in candidati if variante.lower() in f.lower()] or candidati
    if not candidati:
        raise SystemExit("Nessuna CG «%s» nella scheda del giorno %d." % (cerca, giorno))
    bersaglio = candidati[0]
    variante = variante or variante_di(bersaglio)
    riga = next(r for r in s["cg"] if bersaglio in r["file"]) if any(bersaglio in r["file"] for r in s["cg"]) else None
    prompt = next((p for p in s["prompt"] if bersaglio in p["file"]), None)

    avvisi = []
    ufficiali(s, avvisi)
    if len(candidati) > 1:
        avvisi.append("più CG corrispondono (%s): uso %s" % (", ".join(candidati), bersaglio))
    if not riga:
        avvisi.append("%s non è nella tabella delle CG: nessun riferimento" % bersaglio)
    if not prompt or not prompt["testo"]:
        avvisi.append("%s non ha un prompt «### codice · `file`» nella scheda" % bersaglio)
    rif = riferimenti(s, riga["allega"], variante, avvisi) if riga else []

    print("=== %s%s" % (bersaglio, "  (già fatta ✅)" if riga and riga["fatto"] else ""))
    if riga and riga["cosa"]:
        print("Cosa mostra: %s" % re.sub(r"\*", "", riga["cosa"]))
    testo = componi(s, prompt["testo"] if prompt else "", rif)
    print("\n--- prompt\n%s\n" % testo)
    print("--- riferimenti da allegare, in ordine")
    for etichetta, p in rif:
        print(p if p else "NON TROVATO: %s" % etichetta)
    for x in avvisi:
        print("AVVISO: %s" % x)
    if opzioni.get("--txt"):
        open(opzioni["--txt"], "w", encoding="utf-8").write(testo + "\n")
        print("Prompt scritto in %s" % os.path.abspath(opzioni["--txt"]))


if __name__ == "__main__":
    main()
