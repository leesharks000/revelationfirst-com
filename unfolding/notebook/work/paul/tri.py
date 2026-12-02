#!/usr/bin/env python3
"""The catholic letters as intermediaries (DESIGN-TRI.sealed.md). Output: tri.json."""
import sys, json, hashlib, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-TRI.sealed.md").read_bytes()).hexdigest().startswith("7265a8aeb8b00ed3")
SEAL = hashlib.sha256((H / "DESIGN-TRI.sealed.md").read_bytes()).hexdigest()
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
keyl = collections.defaultdict(set)
for l in LEM:
    for f in FAM[l]: keyl[f].add(l)
def fid(l):
    c = [f for f in FAM[l] if len(keyl[f]) > 1 and len(f) >= 3]
    return min(c, key=lambda f: (len(f), f)) if c else ST[l]
FID = {l: fid(l) for l in LEM}
VF = {v: {FID[l] for l in ls} for v, ls in V.items()}
vff = collections.Counter(f for v in VF for f in VF[v])
def rng(b, a, z):
    c1, v1 = a; c2, v2 = z
    return [k for k in V if k[0] == b and (c1, v1) <= k[1] <= (c2, v2)]
def fams(vs, marked=True): return set().union(*[VF[v] for v in vs]) if vs else set()
A = {
 "A1 greeting": ([("RE",(1,4),(1,4))], [("GA",(1,3),(1,3))]),
 "A2 deed for sins": ([("RE",(1,5),(1,5))], [("GA",(1,4),(1,4))]),
 "A3 doxology": ([("RE",(1,6),(1,6))], [("GA",(1,5),(1,5))]),
 "A4 firstborn of the dead": ([("RE",(1,5),(1,5))], [("COL",(1,18),(1,18))]),
 "A5 the works": ([("RE",(2,2),(2,2)),("RE",(2,19),(2,19))], [("1TH",(1,3),(1,3))]),
 "A6 the searcher": ([("RE",(2,23),(2,23))], [("RO",(8,27),(8,27))]),
 "A7 the recompense": ([("RE",(2,23),(2,23))], [("RO",(2,6),(2,6))]),
 "A8 time to repent": ([("RE",(2,21),(2,21))], [("RO",(2,4),(2,4))]),
 "A9 thief and watch": ([("RE",(3,2),(3,3)),("RE",(16,15),(16,15))], [("1TH",(5,2),(5,6))]),
 "A10 trumpet, cloud, caught up": ([("RE",(4,1),(4,1)),("RE",(11,12),(11,12)),("RE",(12,5),(12,5))], [("1TH",(4,16),(4,17))]),
 "A11 woman in labour": ([("RE",(12,2),(12,2))], [("1TH",(5,3),(5,3))]),
 "A12 perdition, signs of the lie": ([("RE",(13,13),(13,14)),("RE",(17,8),(17,8))], [("2TH",(2,3),(2,9))]),
 "A13 pillar": ([("RE",(3,12),(3,12))], [("GA",(2,9),(2,9))]),
 "A14 tree, curse, nations": ([("RE",(22,2),(22,3))], [("GA",(3,13),(3,14))]),
 "A15 excluded, inheritance": ([("RE",(21,7),(21,8))], [("GA",(5,19),(5,21))]),
 "A16 labour, birth, persecution": ([("RE",(12,2),(12,13))], [("GA",(4,19),(4,29))]),
 "A17 teaching, stumbling block": ([("RE",(2,14),(2,14))], [("RO",(16,17),(16,17))]),
 "A18 tribulation, poverty": ([("RE",(2,9),(2,9))], [("2CO",(8,2),(8,2))]),
 "A19 deceiving, fornication": ([("RE",(2,20),(2,20))], [("1CO",(6,9),(6,9))]),
 "A20 the curse on altering": ([("RE",(22,16),(22,19))], [("GA",(1,8),(1,9))]),
}
K = ["JAS","1PE","2PE","1JO","2JO","3JO","JUDE"]
wins = []
for b in K:
    vs = sorted(k for k in V if k[0] == b)
    for i in range(len(vs)):
        w = vs[i:i+3]; wins.append((w, set().union(*[VF[v] for v in w])))
OUT = {"seal": SEAL, "anchors": {}}
for name, (rr, pp) in A.items():
    R = fams([v for s in rr for v in rng(*s)]); P = fams([v for s in pp for v in rng(*s)])
    S = {f for f in R & P if vff[f] <= 120}
    if not S:
        OUT["anchors"][name] = {"class": "none", "S": []}; continue
    best = max(wins, key=lambda w: (len(S & w[1]), -len(w[1] - S), -wins.index(w)))
    inw = S & best[1]
    cls = "through" if inw == S else "past"
    add = sorted({f for f in (P & best[1]) - R if vff[f] <= 120})
    OUT["anchors"][name] = {"class": cls, "S": sorted(S), "best_window": ["%s %d:%d" % (v[0], *v[1]) for v in best[0]],
                            "in_window": sorted(inw), "rev_only_past_window": sorted(S - inw), "window_adds_to_paul": add}
cl = collections.Counter(a["class"] for a in OUT["anchors"].values())
nonnone = [a for a in OUT["anchors"].values() if a["class"] != "none"]
OUT["Q1"] = cl["through"] >= 5
OUT["Q2"] = (sum(a["class"] == "past" for a in nonnone) >= len(nonnone) / 2) if nonnone else None
OUT["classes"] = dict(cl)
OUT["best_book"] = collections.Counter(a["best_window"][0].split()[0] for a in nonnone)
(H / "tri.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
for n, a in OUT["anchors"].items():
    print(n, "|", a["class"], "| S:", a.get("S"), "| win:", a.get("best_window", [""])[0] if a.get("best_window") else "", "| in:", a.get("in_window"), "| past:", a.get("rev_only_past_window"), "| adds:", a.get("window_adds_to_paul"))
print(OUT["classes"], "Q1", OUT["Q1"], "Q2", OUT["Q2"], OUT["best_book"])
