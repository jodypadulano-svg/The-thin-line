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
    writes = set(re.findall(r"""\bsegna\(\s*['"]([^'"]+)['"]""", text))
    reads = set(re.findall(r"""\bfatto\(\s*['"]([^'"]+)['"]""", text))
    return writes, reads

def affected(changed, scenes):
    result = {s["id"] for s in scenes if set(s["files"]) & changed}
    while True:
        extra = {s["id"] for s in scenes if set(s.get("depends_on", [])) & result}
        if extra <= result:
            return result
        result |= extra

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
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
