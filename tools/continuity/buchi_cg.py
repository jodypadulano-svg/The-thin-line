"""Trova le battute mostrate senza CG (testo su sfondo scuro) nei file Ren'Py di gioco.

Analisi statica e approssimata, riga per riga dentro ogni label:
- una CG è attiva dopo cg(...) o zoom_cg(...) con un file esistente;
- si spegne con via_cg(), vai(...), `scene`, nuovo_giorno, filmato() non conta;
- cg(...) con un file che non esiste ancora è un segnaposto: conta a parte («CG mancante»);
- all'inizio di una label lo stato è ignoto: le battute prima del primo comando di CG
  sono marcate «ereditate» (dipendono da chi chiama la label).
Non segue i salti né i rami: un `if` con una CG e un `else` senza viene letto in sequenza.
Uso dalla root:  python3 tools/continuity/buchi_cg.py [--min 3] [--output docs/buchi-cg.md]
"""
import argparse
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GAME = os.path.join(ROOT, "game")
DIALOGO = re.compile(r'^\s*(?:[A-Za-z_][A-Za-z0-9_]*\s+)?"(?:[^"\\]|\\.)*"\s*(?:with\s+\w+)?\s*$')
NOME_TRA_VIRGOLETTE = re.compile(r'^\s*"(?:[^"\\]|\\.)*"\s+"(?:[^"\\]|\\.)*"\s*$')
CG = re.compile(r'\b(?:cg|zoom_cg|barbara_cg_turno|cg_ricordo|quadro|vc_quadro)\(\s*"(?:[^"\\]|\\.)*"\s*,\s*"([^"]+)"')
## prologo_cg(nuova, riserva): il primo argomento è già il file.
CG_PROLOGO = re.compile(r'\bprologo_cg\(\s*"([^"]+)"')
CG_SENZA_FILE = re.compile(r'\bcg\(\s*"(?:[^"\\]|\\.)*"\s*\)')
SPEGNE = re.compile(r'\bvia_cg\(\)|\bvai\(|^\s*scene\s|nuovo_giorno')
LABEL = re.compile(r'^label\s+([A-Za-z0-9_\.]+)')
MENU_VOCE = re.compile(r'^\s*"(?:[^"\\]|\\.)*"\s*(?:if\s.*)?:\s*$')


def giorno_di(percorso):
    m = re.search(r'giorno0*(\d+)', percorso) or re.search(r'/d(\d+)_', percorso)
    return int(m.group(1)) if m else None


def analizza(path, minimo):
    buchi = []
    with open(path, encoding="utf-8") as f:
        righe = f.read().split("\n")
    label, stato, corsa, inizio, ereditata = None, "ignoto", 0, None, False

    def chiudi(fine):
        nonlocal corsa, inizio
        if corsa >= minimo:
            buchi.append((label, inizio, fine, corsa, ereditata))
        corsa, inizio = 0, None

    for i, r in enumerate(righe, 1):
        m = LABEL.match(r)
        if m:
            chiudi(i - 1)
            label, stato, ereditata = m.group(1), "ignoto", False
            continue
        if label is None or r.strip().startswith("#"):
            continue
        c = CG.search(r) or CG_PROLOGO.search(r)
        if c:
            chiudi(i - 1)
            stato = "cg" if os.path.exists(os.path.join(GAME, c.group(1))) else "mancante"
            continue
        if CG_SENZA_FILE.search(r):
            chiudi(i - 1)
            stato = "mancante"
            continue
        if SPEGNE.search(r):
            chiudi(i - 1)
            stato = "nero"
            continue
        if MENU_VOCE.match(r):
            continue
        if DIALOGO.match(r) or NOME_TRA_VIRGOLETTE.match(r):
            if stato in ("nero", "ignoto"):
                if corsa == 0:
                    inizio, ereditata = i, stato == "ignoto"
                corsa += 1
            else:
                chiudi(i - 1)
    chiudi(len(righe))
    return buchi


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min", type=int, default=3, help="battute consecutive senza CG per segnalare un buco")
    ap.add_argument("--output", default=None)
    a = ap.parse_args()
    risultati = []
    for base, _, files in os.walk(GAME):
        if "/test" in base or "/tl" in base:
            continue
        for nome in files:
            if nome.endswith(".rpy") and nome not in ("debug.rpy",):
                p = os.path.join(base, nome)
                for b in analizza(p, a.min):
                    risultati.append((os.path.relpath(p, ROOT),) + b)
    risultati.sort(key=lambda x: (giorno_di(x[0]) or 999, x[0], x[2]))
    tot = sum(x[4] for x in risultati)
    out = ["# Buchi di CG: battute su sfondo scuro", "",
           "Generato da `tools/continuity/buchi_cg.py --min %d`. Analisi statica e approssimata (vedi il docstring)." % a.min,
           "«ereditata» = la label parte senza comando di CG: se il chiamante ha una CG attiva, il buco non c'è.", "",
           "**%d buchi, %d battute.**" % (len(risultati), tot), "",
           "| File | Label | Righe | Battute | Nota |", "|---|---|---|---|---|"]
    for f, label, ini, fin, n, ered in risultati:
        out.append("| %s | %s | %d–%d | %d | %s |" % (f, label, ini, fin, n, "ereditata" if ered else ""))
    testo = "\n".join(out) + "\n"
    if a.output:
        with open(os.path.join(ROOT, a.output), "w", encoding="utf-8") as f:
            f.write(testo)
    print("%d buchi, %d battute" % (len(risultati), tot))


if __name__ == "__main__":
    main()
