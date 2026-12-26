#!/usr/bin/env python3
"""Stage 0's tests: the canon is as imported, the estate obeys the naming standard, the branch book rebuilds.

    python3 tools/check_estate.py

1. canon/ is byte for byte what was imported (canon/CHECKSUMS.sha256): the 2025 canon is never edited here; a
   change to it is a new decision (docs/adr/0001, 0002).
2. Every schema name in estate/estate.json is unique across all databases, compared without case, and every
   database is named KM<two to four letters>01 (LARCH01 keeps its programme's name) (docs/adr/0003).
3. Every (server, schema) of the 2025 registry is in the estate: kept under its name, or renamed (renamed_from),
   on a database of the same name or one that replaced a retired one.
4. The Netherlands branch's book rebuilds byte for byte from its generator (docs/adr/0006).
5. The life company's model holds together and life/out is what it writes (tools/life_model.py --check;
   docs/adr/0009, 0010).
"""
import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
problems = []


def canon_unchanged():
    for line in (ROOT / "canon" / "CHECKSUMS.sha256").read_text().splitlines():
        digest, name = line.split(maxsplit=1)
        path = ROOT / "canon" / name
        if not path.is_file():
            problems.append(f"canon/{name}: missing")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            problems.append(f"canon/{name}: changed since it was imported")


def estate_named():
    import re
    estate = json.loads((ROOT / "estate" / "estate.json").read_text())
    seen = {}
    for db in estate["databases"]:
        if not re.fullmatch(r"KM[A-Z]{2,4}01|LARCH01", db["database"]):
            problems.append(f"{db['database']}: not a KM<code>01 name")
        for s in db["schemas"]:
            key = s["schema"].upper()
            if key in seen:
                problems.append(f"schema {s['schema']} is in both {seen[key]} and {db['database']}")
            seen[key] = db["database"]
            if s["status"] not in ("canon", "renamed", "acquired", "planned"):
                problems.append(f"{db['database']}.{s['schema']}: unknown status {s['status']}")
    return estate, seen


def registry_mapped(estate):
    replaced = {r["database"]: r["replaced_by"] for r in estate["retired"]}
    names = {}
    for db in estate["databases"]:
        for s in db["schemas"]:
            for n in [s["schema"]] + ([s["renamed_from"]] if s.get("renamed_from") else []):
                names.setdefault(n.upper(), []).append(db["database"])
    pairs = set()
    with open(ROOT / "canon" / "registry" / "schema-syscat.csv", encoding="utf-8") as f:
        next(f)
        for line in f:
            server, schema = line.split(",")[:2]
            pairs.add((server, schema))
    for server, schema in sorted(pairs):
        homes = names.get(schema.upper(), [])
        if server not in homes and not set(replaced.get(server, [])) & set(homes):
            problems.append(f"registry {server}.{schema}: not in the estate")
    return len(pairs)


def branch_rebuilds():
    out = ROOT / "branches" / "netherlands" / "out"
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable, str(ROOT / "branches" / "netherlands" / "generate" / "seed.py"), "--out", tmp],
                       check=True, capture_output=True)
        for path in sorted(out.iterdir()):
            if (Path(tmp) / path.name).read_bytes() != path.read_bytes():
                problems.append(f"branches/netherlands/out/{path.name}: differs from what the generator writes")


def life_rebuilds():
    run = subprocess.run([sys.executable, str(ROOT / "tools" / "life_model.py"), "--check"],
                         capture_output=True, text=True)
    if run.returncode:
        problems.extend(line for line in run.stderr.splitlines() if line)
    return run.stdout.strip()


canon_unchanged()
estate, seen = estate_named()
pairs = registry_mapped(estate)
branch_rebuilds()
life = life_rebuilds()
for p in problems:
    print("estate:", p, file=sys.stderr)
print(f"estate: {len(estate['databases'])} databases, {len(seen)} schemas, each name unique; "
      f"{pairs} registry schemas mapped; canon as imported; branch book rebuilt\n{life}"
      if not problems else f"estate: {len(problems)} problem(s)")
sys.exit(1 if problems else 0)
