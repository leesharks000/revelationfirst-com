#!/usr/bin/env python3
"""Build MELCHIZEDEK-GREEK-v0.1.md (content v0.2): the surviving runs of NHC IX,1 in Greek, with the Coptic of the seat (quoted line for
line from alexanarch data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt, GPL-2.0 on that layer), a facing English and notes.
Stage 1 (custody 5.19gy): the runs, with the received restorations tested against the letters (melchizedek_runs.py).
Stage 2 (custody 5.19gz): the six open restorations decided, and the twenty short gaps filled in three joined stretches (melchizedek_stage2.py).
    python3 make_melchizedek_greek.py [alexanarch root]"""
import pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
ALEX = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "/home/claude/repos/alexanarch")
SEAT = (ALEX / "data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt").read_text(encoding="utf-8").split("\n")
def cop(a, b): return "\n".join(SEAT[i - 1] for i in range(a, b + 1) if SEAT[i - 1].strip())
SUP = str.maketrans("0123456789–", "⁰¹²³⁴⁵⁶⁷⁸⁹⁻")
def lines(s): return re.sub(r"\{([0-9–]+)\}", lambda m: m.group(1).translate(SUP), s)
sys.path.insert(0, str(H))
from melchizedek_runs import HEAD, RUNS
from melchizedek_stage2 import DECISIONS, GAPS_HEAD, REGIONS, TAIL
out = [HEAD.strip()]
for r in RUNS:
    out.append(f"### {r['n']} · ll. {r['lines'][0]}–{r['lines'][1]}")
    out.append("**Coptic.**\n\n```\n" + cop(*r["lines"]) + "\n```")
    out.append("**Greek.** " + r["g"].strip())
    out.append("**English.** " + r["e"].strip())
    if r.get("notes"): out.append("\n".join("- " + x.strip() for x in r["notes"]))
out.append(DECISIONS.strip())
out.append(GAPS_HEAD.strip())
nfill = 0
for g in REGIONS:
    nfill += lines(g["g"]).count("⟦")
    out.append(f"### {g['title']}")
    out.append("**Greek.**\n\n" + lines(g["g"]).strip())
    out.append("**English.**\n\n" + g["e"].strip())
    out.append("**The fills.**\n\n" + "\n".join("- " + x.strip() for x in g["notes"]))
out.append(TAIL.strip())
text = "\n\n".join(out) + "\n"
assert "{" not in "".join(lines(g["g"]) for g in REGIONS), "unconverted line mark"
for g in REGIONS:
    for s in (g["g"], g["e"]):
        assert s.count("⟦") == s.count("⟧"), (g["key"], "unbalanced fill marks")
(H / "MELCHIZEDEK-GREEK-v0.1.md").write_text(text, encoding="utf-8")
print("MELCHIZEDEK-GREEK-v0.1.md:", len(RUNS), "runs,", len(REGIONS), "joined stretches,", nfill, "fills in the Greek")
