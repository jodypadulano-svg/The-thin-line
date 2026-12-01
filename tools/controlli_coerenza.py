#!/usr/bin/env python3
"""Controlli automatici di coerenza per The Thin Line.

Nati dalla revisione del 01/12/2026: cercano in automatico le classi di errore
trovate a mano nei registri N-xxx e T-xxx, così non serve rifare tutto il passaggio.

Uso:  python3 tools/controlli_coerenza.py
Esce con codice 1 se trova problemi. Da lanciare insieme al lint.

Controlli:
  1. Flag letti (fatto(...)) ma mai impostati (segna(...)): chat e rami morti (T-024, T-029, T-034).
  2. Nome del compagno scritto a mano («Josh») nel testo invece di [nome_compagno] (N-093).
  3. Chat con una finestra oraria che nessuna sessione del telefono copre (T-033).
  4. Giorno della settimana nelle intestazioni dei luoghi diverso da quello del giorno (N-082, N-094).
  5. Frasi che contraddicono il canone del vademecum (tools/canone_vietato.txt).
"""
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
GIOCO = RADICE / "game"
CANONE = RADICE / "tools" / "canone_vietato.txt"
GIORNI = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

problemi = []


def file_gioco():
    return [p for p in sorted(GIOCO.rglob("*.rpy")) if "/test/" not in p.as_posix()]


def segnala(percorso, riga, testo):
    problemi.append(f"{percorso.relative_to(RADICE)}:{riga}: {testo}")


def righe(percorso):
    return percorso.read_text(encoding="utf-8").splitlines()


def controlla_flag(files):
    impostati, letti = set(), {}
    for p in files:
        for n, r in enumerate(righe(p), 1):
            if r.lstrip().startswith("#") or '"""' in r:
                continue
            impostati.update(re.findall(r"segna\(\s*[\"']([\w]+)[\"']", r))
            for nome in re.findall(r"fatto\(\s*\\?[\"']([\w]+)\\?[\"']", r):
                letti.setdefault(nome, (p, n))
    ## Flag impostati dal motore e non da segna(): si aggiungono qui se servono.
    impliciti = {n for n in letti if n.startswith("chat_") or n.endswith("_")}
    for nome, (p, n) in sorted(letti.items()):
        if nome not in impostati and nome not in impliciti:
            segnala(p, n, f"il flag «{nome}» è letto ma nessuna scena lo imposta")


def controlla_nome_compagno(files):
    ## Qualunque stringa mostrata al giocatore: battute, messaggi, anteprime.
    battuta = re.compile(r'"[^"]*\bJosh\b[^"]*"')
    for p in files:
        for n, r in enumerate(righe(p), 1):
            ## Esclusi: commenti, docstring, il nome predefinito e le didascalie delle CG (prompt).
            if (r.lstrip().startswith("#") or '"""' in r or "cg(" in r or "cg13(" in r
                    or "quadro(" in r or "default nome_compagno" in r or "nome_compagno = nome" in r
                    or "renpy.input" in r):
                continue
            if battuta.search(r):
                segnala(p, n, "«Josh» scritto a mano: usare [nome_compagno]")


def controlla_orari(files):
    sessioni = []
    for p in files:
        for r in righe(p):
            m = re.search(r"telefono_minuti_sessione\(([^,]+),\s*([^,)]+)", r)
            if m and "label" not in r:
                try:
                    sessioni.append((eval(m.group(1)), eval(m.group(2))))
                except Exception:
                    pass
    for p in files:
        for n, r in enumerate(righe(p), 1):
            m = re.search(r"discorso\(\s*\"(\w+)\".*orario=\(([^,]+),\s*([^)]+)\)", r)
            if not m:
                continue
            inizio, fine = eval(m.group(2)) % 1440, eval(m.group(3)) % 1440
            def dentro(minuto):
                minuto %= 1440
                return inizio <= minuto < fine if inizio < fine else minuto >= inizio or minuto < fine
            if not any(dentro(t) for a, b in sessioni for t in range(a, b)):
                segnala(p, n, f"la chat «{m.group(1)}» ha un orario che nessuna sessione del telefono copre")


def controlla_settimana(files):
    for p in files:
        testo = righe(p)
        giorno = None
        for n, r in enumerate(testo, 1):
            m = re.search(r"nuovo_giorno\((\d+)", r)
            if m:
                giorno = int(m.group(1))
            if giorno is None:
                continue
            m = re.search(r"vai\(\s*\"\w+\",\s*\"([^\"]+)\"", r)
            if not m:
                continue
            atteso = GIORNI[(giorno - 1) % 7]
            for nome in GIORNI:
                if nome in m.group(1) and nome != atteso:
                    segnala(p, n, f"intestazione «{m.group(1)}» nel giorno {giorno}, che è {atteso}")


def controlla_canone(files):
    if not CANONE.exists():
        return
    regole = []
    for r in CANONE.read_text(encoding="utf-8").splitlines():
        if r.strip() and not r.startswith("#") and "|" in r:
            schema, motivo = r.split("|", 1)
            regole.append((re.compile(schema.strip(), re.I), motivo.strip()))
    for p in files:
        for n, r in enumerate(righe(p), 1):
            if r.lstrip().startswith("#"):
                continue
            for schema, motivo in regole:
                if schema.search(r):
                    segnala(p, n, f"contro il canone: {motivo}")


def main():
    files = file_gioco()
    controlla_flag(files)
    controlla_nome_compagno(files)
    controlla_orari(files)
    controlla_settimana(files)
    controlla_canone(files)
    for riga in problemi:
        print(riga)
    print(f"\n{len(problemi)} problemi trovati." if problemi else "Nessun problema trovato.")
    return 1 if problemi else 0


if __name__ == "__main__":
    sys.exit(main())
