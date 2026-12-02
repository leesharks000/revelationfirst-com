#!/usr/bin/env python3
"""Open one letter against Revelation whole (descriptive, not sealed): every verse's strict hooks and rare single families
shared with Revelation, and the base-rate table of DESIGN-THESS applied to the letter. Usage: open_letter.py GA [2TH ...]. Output: open_<books>.json"""
import sys, json, pathlib, itertools, collections
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
WANT = set(sys.argv[1:])
keyl = collections.defaultdict(set)
for l in LEM:
    for f in FAM[l]: keyl[f].add(l)
def fid(l):
    c = [f for f in FAM[l] if len(keyl[f]) > 1 and len(f) >= 3]
    return min(c, key=lambda f: (len(f), f)) if c else ST[l]
FID = {l: fid(l) for l in LEM}
VF = {v: sorted({FID[l] for l in ls}) for v, ls in V.items()}
vff = collections.Counter(f for v in VF for f in VF[v])
pairs = collections.defaultdict(set)
for v, F in VF.items():
    F = [f for f in F if vff[f] <= 60]
    for a, b in itertools.combinations(F, 2): pairs[(a, b)].add(v)
hooks = {p: vs for p, vs in pairs.items() if len(vs) <= 8}
PAUL = {"RO","1CO","2CO","GA","EPH","PHP","COL","1TH","2TH","1TI","2TI","TIT","PHM"}
grp = lambda b: "X" if b in WANT else b
g = collections.Counter(); gt = collections.Counter()
for p, vs in hooks.items():
    bs = {grp(v[0]) for v in vs}
    for a, b in itertools.permutations(bs, 2): g[(a, b)] += 1
for (a, b), n in g.items(): gt[a] += n
GT = sum(gt.values())
others = sorted({v[0] for v in V} - PAUL)
ratio = {b: (g[("X", b)] / (gt["X"] * gt[b] / GT) if gt[b] else 0) for b in others}
rank = sorted(others, key=lambda b: -ratio[b])
revf = collections.defaultdict(list)
for x in V:
    if x[0] == "RE":
        for f in VF[x]: revf[f].append(x)
rows = []
for v in sorted(V):
    if v[0] not in WANT: continue
    hs = [(p, sorted(x for x in vs if x[0] == "RE")) for p, vs in hooks.items() if v in vs and any(x[0] == "RE" for x in vs)]
    singles = [(f, sorted(revf[f])) for f in VF[v] if vff[f] <= 8 and f in revf]
    if hs or singles:
        rows.append({"verse": "%s %d:%d" % (v[0], *v[1]), "pairs": [[list(p), ["%d:%d" % x[1] for x in vs]] for p, vs in hs], "singles": [[f, ["%d:%d" % x[1] for x in vs]] for f, vs in singles]})
OUT = {"books": sorted(WANT), "base_rate": [(b, g[("X", b)], round(ratio[b], 2)) for b in rank], "rows": rows}
(H / ("open_%s.json" % "_".join(sorted(WANT)))).write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
print("base rate:", OUT["base_rate"])
for r in rows: print(r["verse"], "| pairs:", r["pairs"], "| singles:", r["singles"])
