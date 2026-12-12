#!/usr/bin/env python3
"""Build MELCHIZEDEK-GREEK-v0.1.md: the surviving runs of NHC IX,1 in Greek, with the Coptic of the seat (quoted line for line from
alexanarch data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt, GPL-2.0 on that layer), a facing English and notes. Stage 1 of the
reconstruction (MELCHIZEDEK-WORKING §6): the runs, with the received restorations tested against the letters. No gap is filled here except
the messenger's name, at Lee Sharks's ruling of 2026-12-12 10:27. Custody 5.19gy.
    python3 make_melchizedek_greek.py [alexanarch root]"""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent
ALEX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/repos/alexanarch")
SEAT = (ALEX / "data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt").read_text(encoding="utf-8").split("\n")
def cop(a, b): return "\n".join(SEAT[i - 1] for i in range(a, b + 1) if SEAT[i - 1].strip())
from melchizedek_runs import HEAD, RUNS, TAIL
out = [HEAD.strip()]
for r in RUNS:
    out.append(f"### {r['n']} · ll. {r['lines'][0]}–{r['lines'][1]}")
    out.append("**Coptic.**\n\n```\n" + cop(*r["lines"]) + "\n```")
    out.append("**Greek.** " + r["g"].strip())
    out.append("**English.** " + r["e"].strip())
    if r.get("notes"): out.append("\n".join("- " + x.strip() for x in r["notes"]))
out.append(TAIL.strip())
(H / "MELCHIZEDEK-GREEK-v0.1.md").write_text("\n\n".join(out) + "\n", encoding="utf-8")
print("MELCHIZEDEK-GREEK-v0.1.md", len(RUNS), "runs")
