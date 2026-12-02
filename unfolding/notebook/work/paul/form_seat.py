#!/usr/bin/env python3
"""Read at the seat after the sealed run (not sealed): the two key defects of DESIGN-FORM corrected and re-counted, marked as post-seal."""
import re, json, pathlib, importlib.util, sys
H = pathlib.Path(__file__).resolve().parent
src = (H / "form.py").read_text(encoding="utf-8").split("R = {}")[0]
ns = {"__file__": str(H / "form.py")}; exec(compile(src, "form_head", "exec"), ns)
NT, OUT, find, outside, ntfind = ns["NT"], ns["OUT"], ns["find"], ns["outside"], ns["ntfind"]
R = {}
G1 = r"χαρισ υμιν και ειρηνη"; DOX = r"δοξα .{0,40}εισ τουσ αιωνασ των αιωνων[,·.;]? αμην"
three = [b for b, u in NT.items() if (lambda t: re.search(G1, t) and re.search(r"αμαρτι", t) and re.search(DOX, t))(" ".join(x for _, x in u[:6]))]
R["F3_seat"] = {"books_all_three_in_first_six": three, "dox_nt": ntfind(DOX), "dox_outside": {k: v for k, v in outside(DOX).items() if v}}
def v6(units): return [r for r, t in units if re.search(r"ερ[αε]υν", t) and re.search(r"καρδι", t)]
R["F6_seat"] = {"nt": {b: v6(u) for b, u in NT.items() if v6(u)}, "lxx": v6(OUT["LXX"][0]), "philo": v6(OUT["Philo"][0]), "josephus": v6(OUT["Josephus"][0])}
for ref in ["Ἰουδίθ 8:14", "Ψαλμοί 108:16", "Παροιμίαι 21:4", "Σοφονίας 1:12"]:
    R.setdefault("F6_lxx_text", {})[ref] = dict(OUT["LXX"][0]).get(ref)
G2b = r"η χαρισ του κυριου (ημων )?ιησου"
R["F2_seat_lord_jesus"] = {"nt": ntfind(G2b), "outside": {k: v for k, v in outside(G2b).items() if v}}
(H / "form_seat.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(R, ensure_ascii=False, indent=1)[:4000])
