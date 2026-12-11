#!/usr/bin/env python3
"""Count the standing codes of COMMENTARY entries, section by section; write the table into §T."""
import re, sys, os
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), sys.argv[1] if len(sys.argv) > 1 else "COMMENTARY-v0.2.md")
s = open(P, encoding="utf-8").read()
CODES = ["T", "V", "C", "I-s", "I-x", "R", "L", "M", "D", "F", "O", "H", "N"]
rx = re.compile(r"(?<![\w-])(I-s|I-x|T|V|M|D|C|R|L|F|O|H|N)(?![\w-])")
body = s.split("## §T.")[0].split("## Headnote")[1]
sec = None; rows = []; cur = None
for line in body.split("\n"):
    m = re.match(r"^## (.+)", line)
    if m and not line.startswith("## Headnote"):
        cur = {"name": m.group(1).strip(), "n": 0, **{c: 0 for c in CODES}}; rows.append(cur); continue
    if cur is None: continue
    mr = re.match(r"^\| R\d+ \|", line)
    if mr:
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        found = set(rx.findall(cells[4]))
        cur["n"] += 1
        for c in found: cur[c] += 1
        continue
    if line.startswith("*Standing:*"):
        full = line[len("*Standing:*"):].strip()
        parts = re.split(r"\.\s", full, maxsplit=1)
        head = parts[0]
        if len(parts) > 1 and re.search(r"\bis O\b", parts[1]): head += " · O"
        head = re.sub(r"\([^)]*\)", "", head)
        found = set(rx.findall(head))
        cur["n"] += 1
        for c in found: cur[c] += 1
vis = [r for r in rows if not r["name"].startswith("§R")]
rec = [r for r in rows if r["name"].startswith("§R")]
tot = {"name": "**The vision, all sections**", "n": sum(r["n"] for r in vis), **{c: sum(r[c] for r in vis) for c in CODES}}
hdr = "| Section | entries | " + " | ".join(CODES) + " |\n|---|---|" + "---|" * len(CODES) + "\n"
lines = [f"| {r['name']} | {r['n']} | " + " | ".join(str(r[c]) if r[c] else "·" for c in CODES) + " |" for r in vis + [tot] + [dict(r, name="**" + r["name"] + "**") for r in rec]]
table = hdr + "\n".join(lines)
s2 = re.sub(r"<!-- TABLE -->.*?<!-- /TABLE -->|<!-- TABLE -->", "<!-- TABLE -->\n" + table + "\n<!-- /TABLE -->", s, count=1, flags=re.S)
open(P, "w", encoding="utf-8").write(s2)
print(table)
