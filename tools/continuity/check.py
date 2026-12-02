#!/usr/bin/env python3
"""Conservative continuity checks; no Ren'Py or third-party dependencies."""
import argparse
import collections
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True, encoding="utf-8")

def source(path):
    return (ROOT / path).read_text(encoding="utf-8")

def count_line(text, needle):
    return sum(line.strip() == needle for line in text.splitlines())

def facts(text):
    # Literal flags only. Computed keys and Python expressions need manual review.
    # Commenti e docstring esclusi (contengono esempi, non letture vere).
    text = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("#") and '"""' not in l)
    writes = set(re.findall(r"""\bsegna\(\s*['"]([^'"]+)['"]""", text))
    reads = set(re.findall(r"""\bfatto\(\s*['"]([^'"]+)['"]""", text))
    # Chiavi composte a runtime («bacio_» + chiave) e flag di fine chat scritti dal motore.
    reads = {f for f in reads if not f.endswith("_") and not f.startswith("chat_")}
    return writes, reads

def affected(changed, scenes):
    result = {s["id"] for s in scenes if set(s["files"]) & changed}
    while True:
        extra = {s["id"] for s in scenes if set(s.get("depends_on", [])) & result}
        if extra <= result:
            return result
        result |= extra

## --- Controlli statici aggiunti il 01/12/2026 (ex tools/controlli_coerenza.py) -------------
WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

def game_files():
    return [p for p in sorted((ROOT / "game").rglob("*.rpy"))
            if "test" not in p.relative_to(ROOT / "game").parts]

def hardcoded_partner(path, text):
    """«Josh» scritto a mano in una stringa che il giocatore vede (N-093, N-111)."""
    skip = ('"""', "cg(", "cg13(", "quadro(", "default nome_compagno", "nome_compagno = nome", "renpy.input")
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#") or any(k in line for k in skip):
            continue
        if re.search(r'"[^"]*\bJosh\b[^"]*"', line):
            out.append(f"{path}:{n}: hard-coded «Josh», use [nome_compagno]")
    return out

def session_windows(texts):
    """Finestre (inizio, fine) in minuti delle sessioni del telefono a orario."""
    found = []
    for text in texts:
        for a, b in re.findall(r"call telefono_minuti_sessione\(([^,]+),\s*([^,)]+)", text):
            try:
                found.append((eval(a, {}), eval(b, {})))
            except Exception:
                pass
    return found

def chat_outside_sessions(path, text, windows):
    """Chat con orario= che nessuna sessione copre: non si apre mai (T-033)."""
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        m = re.search(r'discorso\(\s*"(\w+)".*orario=\(([^,]+),\s*([^)]+)\)', line)
        if not m:
            continue
        start, end = eval(m.group(2), {}) % 1440, eval(m.group(3), {}) % 1440
        def inside(t):
            t %= 1440
            return start <= t < end if start < end else t >= start or t < end
        if not any(inside(t) for a, b in windows for t in range(a, b)):
            out.append(f"{path}:{n}: chat «{m.group(1)}» has an orario no phone session covers")
    return out

def wrong_weekday(path, text):
    """Intestazione vai() con un giorno della settimana diverso da quello del giorno (N-082, N-094)."""
    out, day = [], None
    for n, line in enumerate(text.splitlines(), 1):
        m = re.search(r"nuovo_giorno\((\d+)", line)
        if m:
            day = int(m.group(1))
        m = re.search(r'vai\(\s*"\w+",\s*"([^"]+)"', line)
        if day is None or not m:
            continue
        expected = WEEKDAYS[(day - 1) % 7]
        for name in WEEKDAYS:
            if name in m.group(1) and name != expected:
                out.append(f"{path}:{n}: header «{m.group(1)}» on day {day}, which is a {expected}")
    return out

def canon_rules():
    """Frasi vietate dal vademecum: tools/continuity/canone_vietato.txt (regex | motivo)."""
    rules = []
    for line in (HERE / "canone_vietato.txt").read_text(encoding="utf-8").splitlines():
        if line.strip() and not line.startswith("#") and "|" in line:
            pattern, reason = line.split("|", 1)
            rules.append((re.compile(pattern.strip(), re.I), reason.strip()))
    return rules

def against_canon(path, text, rules):
    out = []
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        for pattern, reason in rules:
            if pattern.search(line):
                out.append(f"{path}:{n}: against canon: {reason}")
    return out

def static_checks():
    files = [(str(p.relative_to(ROOT)), p.read_text(encoding="utf-8-sig")) for p in game_files()]
    windows = session_windows(t for _, t in files)
    rules = canon_rules()
    errors = []
    for path, text in files:
        errors += hardcoded_partner(path, text)
        errors += chat_outside_sessions(path, text, windows)
        errors += wrong_weekday(path, text)
        errors += against_canon(path, text, rules)
    return errors

def validate_ledger(data):
    errors = []
    scenes = data["scenes"]
    ids = [s["id"] for s in scenes]
    if len(ids) != len(set(ids)):
        errors.append("Duplicate scene IDs")
    for s in scenes:
        for dep in s.get("depends_on", []):
            if dep not in ids or dep == s["id"]:
                errors.append(f"{s['id']}: invalid dependency {dep}")
        for path in s["files"]:
            if not (ROOT / path).is_file():
                errors.append(f"{s['id']}: missing file {path}")
    return errors

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base", help="Git ref for incremental impact report")
    args = parser.parse_args()
    rules = json.loads((HERE / "regressions.json").read_text(encoding="utf-8"))
    ledger = json.loads((HERE / "ledger.json").read_text(encoding="utf-8"))
    errors = validate_ledger(ledger)
    errors += static_checks()
    baseline = rules["baseline"]
    old = {}
    new = {}
    for rule in rules["rules"]:
        path = rule["path"]
        if path not in old:
            old[path] = git("show", f"{baseline}:{path}")
            new[path] = source(path) if (ROOT / path).is_file() else ""
        if count_line(new[path], rule["forbid"]) > count_line(old[path], rule["forbid"]):
            errors.append(f"{rule['id']}: restored corrected line in {path}")
    writers, readers = set(), collections.defaultdict(set)
    for path in (ROOT / "game").rglob("*.rpy"):
        if "test" in path.relative_to(ROOT / "game").parts:
            continue
        w, r = facts(path.read_text(encoding="utf-8-sig"))
        writers |= w
        for flag in r:
            readers[flag].add(str(path.relative_to(ROOT)))
    # Warnings, not errors: other APIs or dynamic writes can produce flags.
    for flag in sorted(readers.keys() - writers):
        print(f"REVIEW flag without literal segna: {flag} ({', '.join(sorted(readers[flag]))})")
    if args.base:
        changed = set(git("diff", "--name-only", args.base, "--").splitlines())
        changed |= set(git("ls-files", "--others", "--exclude-standard").splitlines())
        print("Affected ledger entries:", ", ".join(sorted(affected(changed, ledger["scenes"]))) or "none")
        covered = {p for s in ledger["scenes"] for p in s["files"]}
        for path in sorted(changed):
            if path.startswith(("game/", "tools/telefono/")) and path.endswith((".rpy", ".txt")) and path not in covered:
                print(f"REVIEW unindexed narrative file: {path}")
    for error in errors:
        print("ERROR", error)
    print(f"{len(rules['rules'])} regression sentinels; {len(errors)} errors")
    # Il grafo e un report statico; gli avvisi non sono errori di continuita.
    from genera_grafo import generate
    generate(ROOT, ROOT / 'docs' / 'grafo_generato')
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
