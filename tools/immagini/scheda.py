"""Lettura delle schede d'inquadrature (docs/prompt-immagini/inquadrature-giorno-NN.md).

Formato seguito: quello dal giorno 20 in poi.
  - «## Frase da mettere prima di ogni prompt» con la frase in un blocco «> ...»
  - tabella dei personaggi: | Chi | Riferimento | Frase fissa |
  - tabella delle CG: | Fatto | File | Cosa mostra | Allega |
  - prompt: «### A1 · `file.webp`» seguito dal blocco «> ...»
Le schede più vecchie sono lette in parte: quello che manca viene segnalato, non inventato.
Usato da stato_giorno.py e allegati.py.
"""
import os, re

RADICE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SCHEDE = os.path.join(RADICE, "docs", "prompt-immagini")
CARTELLE_FILE = (os.path.join(RADICE, "game", "images"), os.path.join(RADICE, "riferimenti"))
ESTENSIONI = (".webp", ".png", ".jpg", ".jpeg", ".webm", ".mp4")

_indice = None


def indice():
    """nome del file -> percorsi su disco (immagini del gioco e riferimenti; escluse le cartelle corrette/)."""
    global _indice
    if _indice is None:
        _indice = {}
        for base in CARTELLE_FILE:
            for cartella, sotto, files in os.walk(base):
                sotto[:] = [s for s in sotto if s != "corrette"]
                for f in files:
                    if f.lower().endswith(ESTENSIONI):
                        _indice.setdefault(f.lower(), []).append(os.path.join(cartella, f))
    return _indice


def trova(nome):
    """Percorso su disco di un nome come compare nelle schede (`x.webp`, `ep2/x.webp`, `Sara_ufficiale/x.jpg`)."""
    nome = nome.strip().replace("\\", "/")
    candidati = indice().get(os.path.basename(nome).lower(), [])
    if "/" in nome:
        candidati = [c for c in candidati if c.replace("\\", "/").lower().endswith(nome.lower())] or candidati
    return candidati[0] if candidati else None


def percorso_scheda(giorno):
    p = os.path.join(SCHEDE, "inquadrature-giorno-%02d.md" % int(giorno))
    return p if os.path.exists(p) else None


def celle(riga):
    return [c.strip() for c in riga.strip().strip("|").split("|")]


def senza_parentesi(testo):
    return re.sub(r"\([^()]*\)", " ", testo)


def nomi_in(testo):
    """I nomi di file fra apici inversi, con le abbreviazioni espanse: `a_b_sobrio.webp`, `_14` -> a_b_14.webp.
    Salta le parentesi: lì dentro ci sono note, non file."""
    testo = senza_parentesi(testo)
    nomi = []
    for t in re.findall(r"`([^`]+)`", testo):
        t = t.strip()
        if t.startswith("_") and nomi:
            radice = os.path.splitext(nomi[0])[0].rsplit("_", 1)[0]
            t = radice + (t if os.path.splitext(t)[1] else t + os.path.splitext(nomi[0])[1])
        if os.path.splitext(t)[1].lower() in ESTENSIONI:
            nomi.append(t)
    return nomi


def leggi(giorno):
    """Dizionario con frase, personaggi, righe della tabella CG e prompt della scheda del giorno."""
    p = percorso_scheda(giorno)
    if not p:
        return None
    righe = open(p, encoding="utf-8").read().splitlines()
    scheda = {"percorso": p, "frase": None, "personaggi": {}, "cg": [], "prompt": []}
    sezione = ""
    tabella = None
    for i, r in enumerate(righe):
        if r.startswith("## "):
            sezione = r[3:].lower()
            tabella = None
            continue
        if r.startswith("### "):
            m = re.match(r"###\s+([A-Za-z]+\d+[a-z]?)\s*·\s*(.*)", r)
            if m:
                testo = []
                for s in righe[i + 1:]:
                    if s.startswith("#"):
                        break
                    if s.startswith(">"):
                        testo.append(s.lstrip("> ").rstrip())
                scheda["prompt"].append({"codice": m.group(1), "file": nomi_in(m.group(2)), "testo": " ".join(testo).strip()})
            continue
        if sezione.startswith("frase da mettere") and r.startswith(">") and not scheda["frase"]:
            scheda["frase"] = r.lstrip("> ").strip()
        if r.startswith("|"):
            c = celle(r)
            if set("".join(c)) <= set("-: "):
                continue
            intestazione = [x.lower() for x in c]
            if intestazione and intestazione[0] in ("chi", "personaggio"):
                tabella = "personaggi"
                continue
            if intestazione and intestazione[0] == "fatto":
                tabella = "cg"
                continue
            if tabella == "personaggi" and len(c) >= 2:
                nome = re.sub(r"[*`]", "", c[0]).split()[0] if c[0].strip("* ") else ""
                if nome:
                    scheda["personaggi"][nome.lower()] = {
                        "nome": nome,
                        "file": [t.strip() for t in re.findall(r"`([^`]+)`", senza_parentesi(c[1]))],
                        "frase": c[2].strip() if len(c) > 2 else "",
                    }
            elif tabella == "cg" and len(c) >= 2:
                scheda["cg"].append({
                    "fatto": "✅" in c[0],
                    "file": nomi_in(c[1]),
                    "cosa": c[2] if len(c) > 2 else "",
                    "allega": c[3] if len(c) > 3 else "",
                    "cella_file": c[1],
                })
    return scheda
