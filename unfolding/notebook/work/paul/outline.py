#!/usr/bin/env python3
"""The letters provisionally outlined: arcs and seams (DESIGN-OUTLINE.sealed.md). Output: outline.json."""
import sys, json, hashlib, pathlib, collections, math, statistics as st
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-OUTLINE.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("d59cb882eab2f1a8"), SEAL
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
VF = {v: {ROOT[l] for l in ls} for v, ls in V.items()}
vff = collections.Counter(f for v in VF for f in VF[v])
MK = lambda s: {f for f in s if vff[f] <= 120}
def books(b): return sorted(k for k in V if k[0] == b)
def run(b, a, z): return [k for k in V if k[0] == b and a <= k[1] <= z]
def roots(vs): return MK(set().union(*[VF[v] for v in vs])) if vs else set()
CH = {c: roots(run("RE", (c, 1), (c, 99))) for c in range(1, 23)}
def jac(a, b): return len(a & b) / len(a | b) if a | b else 0.0
def prof(vs): R = roots(vs); return [jac(R, CH[c]) for c in range(1, 23)]
def arc(vs):
    p = prof(vs); m = max(p); return p.index(m) + 1, round(m, 4)
def cos(a, b):
    na = math.sqrt(sum(x*x for x in a)); nb = math.sqrt(sum(x*x for x in b))
    return sum(x*y for x, y in zip(a, b)) / (na * nb) if na and nb else 0.0
OUT = {"seal": SEAL}
A = {}
A["A1"] = arc(run("RO", (13, 1), (13, 7)))
SEV = {"Ephesus": ((2,1),(2,7)), "Smyrna": ((2,8),(2,11)), "Pergamum": ((2,12),(2,17)), "Thyatira": ((2,18),(2,29)),
       "Sardis": ((3,1),(3,6)), "Philadelphia": ((3,7),(3,13)), "Laodicea": ((3,14),(3,22))}
COL = roots(books("COL"))
A["A2_sims"] = {c: round(jac(COL, roots(run("RE", a, z))), 4) for c, (a, z) in SEV.items()}
A["A2"] = max(A["A2_sims"], key=A["A2_sims"].get)
A["A3"] = arc(run("EPH", (2, 19), (2, 22)))
A["A4"] = arc(run("1CO", (15, 50), (15, 57)))
A["A5"] = arc(run("2CO", (12, 1), (12, 10)))
A["A6"] = arc(run("PHP", (3, 2), (3, 21)))
A["held"] = {"A1": A["A1"][0] == 13, "A2": A["A2"] == "Laodicea", "A3": A["A3"][0] == 21, "A4": A["A4"][0] in (20, 21),
             "A5": A["A5"][0] in (4, 10, 12), "A6": A["A6"][0] in (21, 22)}
A["profiles"] = {k: [round(x, 4) for x in prof(vs)] for k, vs in {"A1": run("RO", (13, 1), (13, 7)), "A3": run("EPH", (2, 19), (2, 22)),
                 "A4": run("1CO", (15, 50), (15, 57)), "A5": run("2CO", (12, 1), (12, 10)), "A6": run("PHP", (3, 2), (3, 21))}.items()}
OUT["A"] = A
SEAMS = [("2CO",(2,14)),("2CO",(6,14)),("2CO",(7,2)),("2CO",(7,5)),("2CO",(9,1)),("2CO",(10,1)),("PHP",(3,2)),("PHP",(4,10)),
         ("RO",(16,1)),("1TH",(2,13)),("1TH",(2,17)),("1CO",(14,34)),("1CO",(14,36))]
def at(b, v):
    vs = books(b); i = vs.index((b, v))
    if i < 8 or i + 8 > len(vs): return None
    bef, aft = vs[i-8:i], vs[i:i+8]
    pb, pa = prof(bef), prof(aft)
    return {"before": arc(bef)[0], "after": arc(aft)[0], "change": arc(bef)[0] != arc(aft)[0], "dist": round(1 - cos(pb, pa), 4)}
SR = {"%s %d:%d" % (b, *v): at(b, v) for b, v in SEAMS}
ctrl = []
for b in ["RO", "1CO", "2CO", "PHP", "1TH"]:
    vs = books(b)
    for i in range(8, len(vs) - 7):
        v = vs[i]
        if any(sb == b and abs(vs.index((sb, sv)) - i) <= 3 for sb, sv in SEAMS): continue
        r = at(b, v[1])
        if r: ctrl.append(r)
sv = [r for r in SR.values() if r]
s_change = sum(r["change"] for r in sv) / len(sv); c_change = sum(r["change"] for r in ctrl) / len(ctrl)
s_med = st.median(r["dist"] for r in sv); c_med = st.median(r["dist"] for r in ctrl)
cd = sorted(r["dist"] for r in ctrl)
for k, r in SR.items():
    if r: r["dist_pct_of_control"] = round(sum(1 for x in cd if x < r["dist"]) / len(cd), 3)
s3 = arc(run("2CO", (6, 14), (7, 1)))
OUT["S"] = {"seams": SR, "n_seams": len(sv), "n_control": len(ctrl), "seam_change_rate": round(s_change, 3), "control_change_rate": round(c_change, 3),
            "S1": s_change > c_change, "seam_median_dist": s_med, "control_median_dist": c_med, "S2": s_med > c_med,
            "S3_arc": s3, "S3": s3[0] in (18, 21)}
(H / "outline.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(A["held"]), A["A1"], A["A2"], A["A2_sims"], A["A3"], A["A4"], A["A5"], A["A6"])
for k, r in SR.items(): print(k, r)
print({k: v for k, v in OUT["S"].items() if k != "seams"})
