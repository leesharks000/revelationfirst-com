#!/usr/bin/env python3
"""The instrument repaired, and the triangles searched for (DESIGN-TRI2.sealed.md). Output: tri2.json."""
import sys, json, hashlib, pathlib, collections, math
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-TRI2.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("ddcb5897167db2c9"), SEAL
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
VF = {v: {ROOT[l] for l in ls} for v, ls in V.items()}
NV = len(VF)
vff = collections.Counter(f for v in VF for f in VF[v])
MARK = lambda f: vff[f] <= 120
def books(b): return sorted(k for k in V if k[0] == b)
def windows(b):
    vs = books(b); return [(vs[i:i+3], set().union(*[VF[v] for v in vs[i:i+3]])) for i in range(len(vs) - 2)]
def lab(v): return "%s %d:%d" % (v[0], *v[1])
def rng(b, a, z): return [k for k in V if k[0] == b and a <= k[1] <= z]
K = ["JAS", "1PE", "2PE", "1JO", "2JO", "3JO", "JUDE"]
NINE = ["RO", "1CO", "2CO", "GA", "EPH", "PHP", "COL", "1TH", "2TH"]
KW = [(b, w) for b in K for w in windows(b)]
RW = windows("RE")
REV = set().union(*[VF[v] for v in books("RE")])
OUT = {"seal": SEAL}

# R. the twenty anchors again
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
def fams(vs): return set().union(*[VF[v] for v in vs]) if vs else set()
R = {}
for name, (rr, pp) in A.items():
    Rf = fams([v for s in rr for v in rng(*s)]); Pf = fams([v for s in pp for v in rng(*s)])
    S = {f for f in Rf & Pf if MARK(f)}
    if not S: R[name] = {"class": "none", "S": []}; continue
    best = max(range(len(KW)), key=lambda i: (len(S & KW[i][1][1]), -len(KW[i][1][1] - S), -i))
    b, (w, wf) = KW[best]; inw = S & wf
    if not inw:
        R[name] = {"class": "past", "S": sorted(S), "best_window": None, "in_window": [], "rev_only_past_window": sorted(S)}; continue
    R[name] = {"class": "through" if inw == S else "past", "S": sorted(S), "best_window": [lab(v) for v in w], "in_window": sorted(inw),
               "rev_only_past_window": sorted(S - inw), "window_adds_to_paul": sorted(f for f in (Pf & wf) - Rf if MARK(f))}
OUT["R"] = {"anchors": R, "classes": dict(collections.Counter(a["class"] for a in R.values())),
            "Q3_tally": dict(collections.Counter(a["best_window"][0].split()[0] for a in R.values() if a.get("best_window")))}

# T. the triangle search
def score(fs): return round(sum(math.log(NV / vff[f]) for f in fs), 2)
tri = []
for b in NINE:
    for p in books(b):
        P = {f for f in VF[p] if MARK(f)}
        if not P: continue
        perbook = {}
        for i, (kb, (w, wf)) in enumerate(KW):
            sh = P & wf
            piv = {f for f in sh if f in REV}; trn = sh - piv
            if not piv or not trn: continue
            key = (len(piv) + len(trn), -len(wf - sh), -i)
            if kb not in perbook or key > perbook[kb][0]: perbook[kb] = (key, w, piv, trn)
        for kb, (_, w, piv, trn) in perbook.items():
            j = max(range(len(RW)), key=lambda j: (len(piv & RW[j][1]), -len(RW[j][1] - piv), -j))
            rw, rf = RW[j]
            tri.append({"paul": lab(p), "k": [lab(v) for v in w], "pivots": sorted(piv), "turns": sorted(trn),
                        "rev": [lab(v) for v in rw], "rev_pivots": sorted(piv & rf), "score": score(piv | trn)})
tri.sort(key=lambda t: (-t["score"], t["paul"]))
def has(pl, kb, kv, piv=None, trn=None):
    for t in tri:
        if t["paul"] == pl and any(x == kv for x in t["k"]):
            return (piv is None or piv in t["pivots"]) and (trn is None or trn in t["turns"]), t
    return False, None
t1 = has("RO 2:4", "2PE", "2PE 3:9", "μετανο", "μακροθυμ")
t2 = has("GA 3:13", "1PE", "1PE 2:24")
t3 = has("RO 5:4", "JAS", "JAS 1:3", "υπομεν", "δοκιμ")
t4 = has("RO 2:13", "JAS", "JAS 1:22")
OUT["T"] = {"T1": t1[0], "T1_row": t1[1], "T2": t2[1] is None, "T2_row": t2[1], "T3": t3[0], "T3_row": t3[1], "T4": t4[1] is None, "T4_row": t4[1],
            "n": len(tri), "by_k": dict(collections.Counter(t["k"][0].split()[0] for t in tri)),
            "by_paul": dict(collections.Counter(t["paul"].split()[0] for t in tri)),
            "turn_roots": collections.Counter(f for t in tri for f in t["turns"]).most_common(25),
            "pivot_roots": collections.Counter(f for t in tri for f in t["pivots"]).most_common(25),
            "top30": tri[:30], "all": tri}
(H / "tri2.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
for n, a in R.items(): print(n, "|", a["class"], "|", a.get("S"), "|", (a.get("best_window") or [None])[0], "| in", a.get("in_window"), "| past", a.get("rev_only_past_window"))
print("R", OUT["R"]["classes"], OUT["R"]["Q3_tally"])
for k in ("T1", "T2", "T3", "T4"): print(k, OUT["T"][k], OUT["T"][k + "_row"])
print("n", len(tri), OUT["T"]["by_k"], OUT["T"]["by_paul"])
print("turns", OUT["T"]["turn_roots"]); print("pivots", OUT["T"]["pivot_roots"])
for t in tri[:30]: print(t["score"], t["paul"], t["k"][0], "piv", t["pivots"], "turn", t["turns"], "rev", t["rev"][0], t["rev_pivots"])
