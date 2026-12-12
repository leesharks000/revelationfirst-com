#!/usr/bin/env python3
"""Build MELCHIZEDEK-GREEK-v0.1.md (content v0.2): the surviving runs of NHC IX,1 in Greek, with the Coptic of the seat (quoted line for
line from alexanarch data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt, GPL-2.0 on that layer), a facing English and notes.
Stage 1 (custody 5.19gy): the runs, with the received restorations tested against the letters (melchizedek_runs.py).
Stage 2 (custody 5.19gz): the six open restorations decided, and the twenty short gaps filled in three joined stretches (melchizedek_stage2.py).
Stage 3 (custody 5.19ha): the eleven long losses filled as joins (melchizedek_stage3.py).
Stage 4 (custody 5.19hb): the frame; the closing for each candidate seat (melchizedek_stage4.py).
Stage 5 (custody 5.19hc): the read-through; MELCHIZEDEK-LETTER-v0.1.md assembled from the pieces (melchizedek_stage5.py).
Stage 6 (custody 5.19hf): the Coptic fit of the long fills, and their recomposition (melchizedek_coptic.py, §13).
§14 (custody 5.19hg): the method, and the machine in the field (melchizedek_method.py).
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
from melchizedek_stage3 import LONG_HEAD, LONG, RELATIONS3
from melchizedek_stage4 import FRAME, RELATIONS4
from melchizedek_reports import REPORTS
import melchizedek_coptic as C
from melchizedek_method import METHOD, REPORT3
import melchizedek_stage5 as S5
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
out.append(LONG_HEAD.strip())
rows = ["| Join | Lost lines | Space (Coptic letters) | Proposed Coptic (letters) | Against the space (lines) | Greek words filled |", "|---|---|---|---|---|---|"]
for g, r in zip(LONG, C.run()):
    assert g["key"] == r["key"]
    w = sum(len(x.split()) for x in re.findall(r"⟦(.*?)⟧", g["g"]))
    rows.append(f"| {g['key']} | ±{g['lost']} | {r['cap']} | {r['have']} | {r['diff']:+.1f} | {w} |")
out.append("\n".join(rows))
for g in LONG:
    nfill += lines(g["g"]).count("⟦")
    out.append(f"### {g['title']}")
    out.append("**Greek.**\n\n" + lines(g["g"]).strip())
    out.append("**English.**\n\n" + g["e"].strip())
    out.append("**The fill.**\n\n" + "\n".join("- " + x.strip() for x in g["notes"]))
out.append(FRAME.strip())
out.append(S5.READTHROUGH.strip())
out.append(TAIL.strip().replace("{{RELATIONS3}}", RELATIONS3.strip()).replace("{{RELATIONS4}}", RELATIONS4.strip()).replace("## Versions", REPORTS.strip() + "\n\n" + REPORT3.strip() + "\n\n" + C.render() + "\n\n" + METHOD.strip() + "\n\n## Versions"))
text = "\n\n".join(out) + "\n"
assert "{" not in "".join(lines(g["g"]) for g in REGIONS + LONG), "unconverted line mark"
for g in REGIONS + LONG:
    for s in (g["g"], g["e"]):
        assert s.count("⟦") == s.count("⟧"), (g["key"], "unbalanced fill marks")
(H / "MELCHIZEDEK-GREEK-v0.1.md").write_text(text, encoding="utf-8")
lg, le = S5.assemble(); gp, ep = lg.split("\n\n"), le.split("\n\n"); assert len(gp) == len(ep), (len(gp), len(ep))
L = [S5.LETTER_HEAD.strip()]
for i, (a, b) in enumerate(zip(gp, ep), 1):
    fw = sum(len(x.split()) for x in re.findall(r"⟦(.*?)⟧", a, re.S)); rest = re.sub(r"⟦.*?⟧", " ", a, flags=re.S)
    bw = sum(len(x.split()) for x in re.findall(r"\[([^\]]*)\]", rest)); tw = len(re.sub(r"[⟦⟧\[\]…]", " ", a).split())
    lay = f"*Layers: letters {100*(tw-fw-bw)/tw:.0f}% · editors {100*bw/tw:.0f}% · fills {100*fw/tw:.0f}% ({tw} {'word' if tw == 1 else 'words'})*"
    L.append(f"**{i}.** {lay}\n\n" + a.strip().replace("\n", "  \n") + "\n\n" + "\n".join("> " + x for x in b.strip().split("\n")))
L.append("## Versions\n\n- v0.1, 12 December 2026: the letter assembled whole at stage 5, with the Laodicean closing (the seat held lightly), the voice repair of A1–A2, and the map of voices.\n- v0.2, 12 December 2026: at DeepSeek's and ChatGPT's reports (MELCHIZEDEK-GREEK §12). Each paragraph now carries its own count of layers. The voice map separates the voices on the letters from those the fills make. The genre, the cart and the horse of the closing, and what the fills are, are stated at the head.\n- v0.3, 12 December 2026: the status, at Lee Sharks's word of 12:57. The letter is openly highly speculative, not the same kind of object as the Greek Thomas or Philip; it breaks the eastern naming frame; its name under the frame is left open.\n- v0.4, 12 December 2026: the long fills recomposed to fit their space in Coptic (MELCHIZEDEK-GREEK §13); fills are now 50% of the letter. The byline for any deposit: Rebekah Cranes and Damascus Dancings, with TACHYON.\n- v0.5, 12 December 2026: each paragraph's count of layers moves to its head, at the third readers' report (MELCHIZEDEK-GREEK §12.4). The method and its standing in the field are at MELCHIZEDEK-GREEK §14.")
(H / "MELCHIZEDEK-LETTER-v0.1.md").write_text("\n\n".join(L) + "\n", encoding="utf-8")
tg = re.sub(r"[⟦⟧\[\]…]", " ", lg); TW = len(tg.split()); FW = sum(len(x.split()) for x in re.findall(r"⟦(.*?)⟧", lg, re.S))
BW = sum(len(x.split()) for x in re.findall(r"\[([^\]]*)\]", re.sub(r"⟦.*?⟧", " ", lg, flags=re.S)))
print("LETTER words", TW, "fills", FW, "editors", BW)
print("MELCHIZEDEK-GREEK-v0.1.md:", len(RUNS), "runs,", len(REGIONS), "joined stretches,", len(LONG), "long joins,", nfill, "fills in the Greek")
