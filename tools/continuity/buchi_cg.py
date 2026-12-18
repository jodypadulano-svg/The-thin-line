"""Trova le battute mostrate senza CG (testo su sfondo scuro) nei file Ren'Py di gioco.

Analisi statica e approssimata, riga per riga dentro ogni label:
- una CG è attiva dopo cg(...) o zoom_cg(...) con un file esistente;
- si spegne con via_cg(), vai(...), `scene`, nuovo_giorno, filmato() non conta;
- cg(...) con un file che non esiste ancora è un segnaposto: conta a parte («CG mancante»);
- all'inizio di una label lo stato è ignoto: le battute prima del primo comando di CG
  sono marcate «ereditate» (dipendono da chi chiama la label).
Rami: all'inizio di ogni voce di menu e di ogni `elif`/`else` lo stato torna quello di prima
del menu o dell'`if`; dopo il blocco resta lo stato dell'ultimo ramo letto.
Label «ereditate»: se tutti i `call`/`jump` verso la label partono con una CG attiva, il buco cade.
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
## Chiamata con argomenti calcolati (es. d35_img("r1_viale")): il file si suppone presente.
CG_CALCOLATA = re.compile(r'^\s*\$\s*(?:cg|zoom_cg|barbara_cg_turno|cg_ricordo|quadro|vc_quadro|prologo_cg)\((?!\s*"(?:[^"\\]|\\.)*"\s*\))')
CG_SENZA_FILE = re.compile(r'\bcg\(\s*"(?:[^"\\]|\\.)*"\s*\)')
SPEGNE = re.compile(r'\bvia_cg\(\)|\bvai\(|^\s*scene\s|nuovo_giorno')
LABEL = re.compile(r'^label\s+([A-Za-z0-9_\.]+)')
MENU_VOCE = re.compile(r'^\s*"(?:[^"\\]|\\.)*"\s*(?:\([^)]*\)\s*)?(?:if\s.*)?:\s*$')
APRE_IF = re.compile(r'^\s*if\s.*:\s*$')
RAMO_IF = re.compile(r'^\s*(?:elif\s.*|else\s*):\s*$')
APRE_MENU = re.compile(r'^\s*menu(?:\s+\w+)?\s*:\s*$')
SALTO = re.compile(r'^\s*(?:jump|return)\b')
PEGGIORE = ["cg", "mancante", "ignoto", "nero"]
## call scena_nsfw("id") apre la label nsfw_id.
NSFW = re.compile(r'^\s*call\s+scena_nsfw\(\s*"(?P<x>[^"]+)"')
CHIAMA = re.compile(r'^\s*(?:call|jump)\s+([A-Za-z0-9_\.]+)\s*$')


def giorno_di(percorso):
    m = re.search(r'giorno0*(\d+)', percorso) or re.search(r'/d(\d+)_', percorso)
    return int(m.group(1)) if m else None


def rientro(r):
    return len(r) - len(r.lstrip(" "))


def analizza(path, minimo, chiamate=None, uscite=None, note=None):
    buchi = []
    pila = []  # [rientro, tipo, stato all'apertura, stati in uscita dai rami, else visto]
    salto = False  # l'ultima istruzione era un jump o un return: il ramo non prosegue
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
            label, stato, ereditata, pila, salto = m.group(1), "ignoto", False, [], False
            continue
        if label is None or not r.strip() or r.strip().startswith("#"):
            continue
        ind = rientro(r)
        while pila and ind <= pila[-1][0] and not (pila[-1][1] == "if" and ind == pila[-1][0] and RAMO_IF.match(r)):
            e = pila.pop()
            if not salto:
                e[3].append(stato)
            if e[1] == "if" and not e[4]:
                e[3].append(e[2])
            if e[3]:
                chiudi(i - 1)
                stato = max(e[3], key=PEGGIORE.index)
                salto = False
        if RAMO_IF.match(r) and pila and pila[-1][1] == "if" and ind == pila[-1][0]:
            chiudi(i - 1)
            if not salto:
                pila[-1][3].append(stato)
            if r.strip().startswith("else"):
                pila[-1][4] = True
            stato, salto = pila[-1][2], False
            continue
        if pila and pila[-1][1] == "menu" and MENU_VOCE.match(r):
            chiudi(i - 1)
            if not salto and pila[-1][5]:
                pila[-1][3].append(stato)
            pila[-1][5] = True
            stato, salto = pila[-1][2], False
            continue
        salto = bool(SALTO.match(r))
        if uscite is not None and re.match(r'^\s*return\b', r):
            uscite.setdefault(label, []).append(stato)
        if APRE_IF.match(r):
            pila.append([ind, "if", stato, [], False, False])
            continue
        if APRE_MENU.match(r):
            pila.append([ind, "menu", stato, [], True, False])
            continue
        k = CHIAMA.match(r) or NSFW.match(r)
        if k and chiamate is not None:
            chiamate.setdefault(("nsfw_" if k.re is NSFW else "") + k.group(1), []).append(stato if stato != "ignoto" else "ignoto:" + label)
        ## Dopo una call lo stato è quello con cui la label chiamata esce (se tutte le sue uscite concordano).
        if k and note and k.re is CHIAMA and r.strip().startswith("call"):
            fine = set(note.get(k.group(1), [])) - {"ignoto"}
            if len(fine) == 1:
                chiudi(i - 1)
                stato = fine.pop()
                continue
        c = CG.search(r) or CG_PROLOGO.search(r)
        if c:
            chiudi(i - 1)
            stato = "cg" if os.path.exists(os.path.join(GAME, c.group(1))) else "mancante"
            continue
        if CG_CALCOLATA.match(r) and not CG_SENZA_FILE.search(r):
            chiudi(i - 1)
            stato = "cg"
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
    file_rpy = []
    for base, _, files in os.walk(GAME):
        if "/test" in base or "/tl" in base:
            continue
        file_rpy += [os.path.join(base, n) for n in files if n.endswith(".rpy") and n != "debug.rpy"]
    ## Prima passata: con che stato escono le label. Seconda: i buchi, sapendo cosa lascia a schermo ogni call.
    note = None
    for _ in range(2):
        risultati, chiamate, uscite = [], {}, {}
        for p in sorted(file_rpy):
            for b in analizza(p, a.min, chiamate, uscite, note):
                risultati.append((os.path.relpath(p, ROOT),) + b)
        note = uscite
    ## Punto fisso: una chiamata fatta a stato ignoto vale come coperta se lo è la label che chiama.
    coperte, cambiato = set(), True
    while cambiato:
        cambiato = False
        for l, st in chiamate.items():
            if l not in coperte and st and all(x in ("cg", "mancante") or (x.startswith("ignoto:") and x[7:] in coperte) for x in st):
                coperte.add(l)
                cambiato = True
    risultati = [x for x in risultati if not (x[5] and x[1] in coperte)]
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
