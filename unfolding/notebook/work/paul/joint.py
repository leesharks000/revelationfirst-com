#!/usr/bin/env python3
"""The joint transforms sealed as a set, with a blind check (DESIGN-JOINT.sealed.md). Output: joint.json."""
import sys, json, hashlib, pathlib, collections, glob, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-JOINT.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("5e2d117c7b5e4356"), SEAL
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)

def ng(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower(); return s.replace("ς", "σ")
LXX = {}
for p in glob.glob(paths.CORPORA + "/lxx-swete/text/*.txt"):
    for line in open(p, encoding="utf-8"):
        if "\t" in line:
            r, t = line.rstrip("\n").split("\t", 1); LXX[r] = ng(t.split("  ")[0])
def lx(*pats): return sorted(r for r, t in LXX.items() if all(re.search(p, t) for p in pats))
OUT = {"seal": SEAL, "lxx_verses": len(LXX)}
DOK = r"\bδοκιμ|\bεδοκιμ"
L = {}
L["L1_dokim_pyr"] = lx(DOK, r"\bπυρ")
z = [r for r in LXX if r.endswith(" 13:9") and "ζαχαρ" in ng(r)]
L["L1_zech_13_9"] = {r: LXX[r] for r in z}
L["L1"] = len(L["L1_dokim_pyr"]) >= 2 and any(re.search(r"πυρω|πυρουται", LXX[r]) and re.search(DOK, LXX[r]) and "χρυσ" in LXX[r] for r in z)
L["L2_makrothym"] = lx(r"μακροθυμ"); L["L2_with_metano"] = lx(r"μακροθυμ", r"μετανο")
L["L2"] = len(L["L2_makrothym"]) >= 5 and not L["L2_with_metano"]
L["L3_pathema"] = lx(r"\bπαθημα"); L["L3"] = not L["L3_pathema"]
L["L4_eritheia"] = lx(r"\bεριθει"); L["L4_erith_any"] = lx(r"\bεριθ"); L["L4"] = not L["L4_eritheia"]
L["L5_hypomon_dokim"] = lx(r"υπομον|υπομεν", DOK); L["L5"] = not L["L5_hypomon_dokim"]
OUT["L"] = L
# B. the blind check
VF = {v: {ROOT[l] for l in ls} for v, ls in V.items()}
vff = collections.Counter(f for v in VF for f in VF[v])
MK = lambda s: {f for f in s if vff[f] <= 120}
def books(b): return sorted(k for k in V if k[0] == b)
K = ["JAS", "1PE", "2PE", "1JO", "2JO", "3JO", "JUDE"]
NINE = ["RO", "1CO", "2CO", "GA", "EPH", "PHP", "COL", "1TH", "2TH"]
REVV = books("RE"); REV = set().union(*[VF[v] for v in REVV])
KW = []
for b in K:
    vs = books(b)
    for i in range(len(vs) - 2): KW.append((b, MK(set().union(*[VF[v] for v in vs[i:i+3]]))))
CAND = collections.defaultdict(set); PM = {}
for b in NINE:
    for p in books(b):
        P = MK(VF[p]); PM[p] = P
        if not P: continue
        for kb, wf in KW:
            sh = P & wf
            if sh - REV and sh & REV: CAND[(p, kb)] |= (sh & REV)
def stat(R):
    RS = MK(set().union(*[VF[v] for v in R]))
    a = sum(1 for c in CAND.values() if c & RS); pp = sum(1 for P in PM.values() if P & RS)
    return a, pp, (a / pp if pp else 0.0)
R7 = [v for v in REVV if (2, 1) <= v[1] <= (3, 22)]
n = len(R7); a7, p7, r7 = stat(R7)
pool = [v for v in REVV if v[1] >= (4, 1)]
blocks = [pool[i:i+n] for i in range(len(pool) - n + 1)]
BS = [(("%d:%d" % blk[0][1]), *stat(blk)) for blk in blocks]
pa = sum(1 for b in BS if a7 > b[1]) / len(BS); pr = sum(1 for b in BS if r7 > b[3]) / len(BS)
CH = {"Ephesus": ((2,1),(2,7)), "Smyrna": ((2,8),(2,11)), "Pergamum": ((2,12),(2,17)), "Thyatira": ((2,18),(2,29)),
      "Sardis": ((3,1),(3,6)), "Philadelphia": ((3,7),(3,13)), "Laodicea": ((3,14),(3,22))}
B3 = {c: dict(zip(("joints", "paul_verses", "ratio"), stat([v for v in REVV if a <= v[1] <= z])), verses=sum(1 for v in REVV if a <= v[1] <= z)) for c, (a, z) in CH.items()}
OUT["B"] = {"n_verses": n, "R7": {"joints": a7, "paul_verses": p7, "ratio": round(r7, 4)}, "blocks": len(BS),
            "B1_share_below": round(pa, 4), "B1": pa >= 0.95, "B2_share_below": round(pr, 4), "B2": pr >= 0.95,
            "block_max_joints": max(BS, key=lambda b: b[1]), "block_max_ratio": max(BS, key=lambda b: b[3]),
            "block_joints_quartiles": [sorted(b[1] for b in BS)[int(q * (len(BS) - 1))] for q in (0, .25, .5, .75, 1)],
            "block_ratio_quartiles": [round(sorted(b[3] for b in BS)[int(q * (len(BS) - 1))], 4) for q in (0, .25, .5, .75, 1)],
            "top_blocks_by_joints": sorted(BS, key=lambda b: -b[1])[:6], "top_blocks_by_ratio": sorted(BS, key=lambda b: -b[3])[:6], "B3": B3}
(H / "joint.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
for k in ("L1", "L2", "L3", "L4", "L5"): print(k, L[k])
print("L1 verses", L["L1_dokim_pyr"]); print("Zech", L["L1_zech_13_9"])
print("L2", len(L["L2_makrothym"]), L["L2_with_metano"]); print("L3", L["L3_pathema"]); print("L4", L["L4_eritheia"], L["L4_erith_any"]); print("L5", L["L5_hypomon_dokim"])
print(json.dumps({k: v for k, v in OUT["B"].items() if k != "B3"}, ensure_ascii=False)); print(json.dumps(B3, ensure_ascii=False))
