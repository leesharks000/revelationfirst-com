#!/usr/bin/env python3
"""1-2 Thessalonians against Revelation whole (DESIGN-THESS.sealed.md, sha256 d26fa16c…). Output: thess.json."""
import sys, json, hashlib, pathlib, itertools, collections
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-THESS.sealed.md").read_bytes()).hexdigest().startswith("d26fa16c942b241d")
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *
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
TH = {"1TH","2TH"}
books = sorted({v[0] for v in V})
# book-pair hook counts
cnt = collections.Counter(); tot = collections.Counter()
for p, vs in hooks.items():
    bs = {v[0] for v in vs}
    for a, b in itertools.permutations(bs, 2): cnt[(a, b)] += 1
for (a, b), n in cnt.items(): tot[a] += n
T = sum(tot.values())
def thgroup(b): return "TH" if b in TH else b
g = collections.Counter(); gt = collections.Counter()
for p, vs in hooks.items():
    bs = {thgroup(v[0]) for v in vs}
    for a, b in itertools.permutations(bs, 2): g[(a, b)] += 1
for (a, b), n in g.items(): gt[a] += n
GT = sum(gt.values())
others = [b for b in books if b not in PAUL]
ratio = {b: (g[("TH", b)] / (gt["TH"] * gt[b] / GT) if gt[b] else 0) for b in others}
rank = sorted(others, key=lambda b: -ratio[b])
# verse list
rows = []
for v in sorted(V):
    if v[0] not in TH: continue
    hs = [(p, sorted(x for x in vs if x[0] == "RE")) for p, vs in hooks.items() if v in vs and any(x[0] == "RE" for x in vs)]
    fs = sorted({f for f in VF[v] if vff[f] <= 8} & {f for x in V if x[0] == "RE" for f in VF[x]})
    singles = [(f, sorted(x for x in V if x[0] == "RE" and f in VF[x])) for f in fs]
    if hs or singles:
        rows.append({"verse": "%s %d:%d" % (v[0], *v[1]), "pairs": [[list(p), ["%d:%d" % x[1] for x in vs]] for p, vs in hs], "singles": [[f, ["%d:%d" % x[1] for x in vs]] for f, vs in singles]})
OUT = {"ratio": {b: round(ratio[b], 2) for b in rank}, "counts": {b: g[("TH", b)] for b in rank}, "T1": rank[0] == "RE", "T2": ratio["RE"] > 1.0, "rows": rows}
(H / "thess.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
print("ratio by book (non-Pauline):", [(b, OUT["counts"][b], OUT["ratio"][b]) for b in rank]); print("T1", OUT["T1"], "T2", OUT["T2"])
for r in rows: print(r["verse"], "| pairs:", r["pairs"], "| singles:", r["singles"])
