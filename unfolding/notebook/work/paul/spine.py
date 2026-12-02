#!/usr/bin/env python3
"""Each church of Paul against each letter of Revelation (DESIGN-SPINE.sealed.md, sha256 5e9571c1…). Output: spine.json."""
import sys, json, hashlib, pathlib, itertools, collections, math
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-SPINE.sealed.md").read_bytes()).hexdigest().startswith("5e9571c13b73fb19")
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import *  # V, LEM, FAM, ST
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
REV = {'Ephesus': (2,1,2,7), 'Smyrna': (2,8,2,11), 'Pergamum': (2,12,2,17), 'Thyatira': (2,18,2,29), 'Sardis': (3,1,3,6), 'Philadelphia': (3,7,3,13), 'Laodicea': (3,14,3,22)}
COLS = {'Corinthians': ['1CO','2CO'], 'Ephesians': ['EPH'], 'Philippians': ['PHP'], 'Colossians': ['COL'], 'Galatians': ['GA'], 'Thessalonians': ['1TH','2TH'], 'Romans': ['RO']}
READ = {'Ephesus':'Ephesians','Smyrna':'Philippians','Pergamum':'Corinthians','Thyatira':'Romans','Sardis':'Thessalonians','Philadelphia':'Galatians','Laodicea':'Colossians'}
def inrev(v, r): return v[0] == 'RE' and (r[0], r[1]) <= v[1] <= (r[2], r[3])
def A(r, c):
    out = []
    for p, vs in pairs.items():
        if len(vs) <= 8 and any(inrev(v, REV[r]) for v in vs) and any(v[0] in COLS[c] for v in vs): out.append((p, sorted(vs)))
    return out
def B(r, c):
    fr = {f for v in VF if inrev(v, REV[r]) for f in VF[v] if vff[f] <= 8}
    fc = {f for v in VF if v[0] in COLS[c] for f in VF[v] if vff[f] <= 8}
    return sorted(fr & fc)
def run(fn):
    M = {(r, c): fn(r, c) for r in REV for c in COLS}
    N = {k: len(v) + 0.5 for k, v in M.items()}
    Rt = {r: sum(N[r, c] for c in COLS) for r in REV}; Ct = {c: sum(N[r, c] for r in REV) for c in COLS}; T = sum(Rt.values())
    ratio = {(r, c): N[r, c] / (Rt[r] * Ct[c] / T) for r in REV for c in COLS}
    rank = {r: sorted(COLS, key=lambda c: -ratio[r, c]) for r in REV}
    rs, cs = list(REV), list(COLS)
    scores = sorted((sum(math.log(ratio[r, c]) for r, c in zip(rs, perm)), perm) for perm in itertools.permutations(cs))
    readscore = sum(math.log(ratio[r, READ[r]]) for r in rs)
    pct = sum(s > readscore + 1e-12 for s, _ in scores) / len(scores)
    best = dict(zip(rs, scores[-1][1]))
    near = {c: max(REV, key=lambda r: ratio[r, c]) for c in COLS}
    return M, ratio, rank, readscore, pct, best, near
OUT = {}
for name, fn in (("A", A), ("B", B)):
    M, ratio, rank, rsc, pct, best, near = run(fn)
    OUT[name] = {"counts": {f"{r}|{c}": len(M[r, c]) for r, c in M}, "ratio": {f"{r}|{c}": round(ratio[r, c], 2) for r, c in ratio},
                 "rank_of_read_church": {r: rank[r].index(READ[r]) + 1 for r in REV}, "read_assignment_share_above": round(pct, 4),
                 "best_assignment": best, "best_matches_read": sum(best[r] == READ[r] for r in REV), "nearest_letter_by_church": near,
                 "hooks": {f"{r}|{c}": [[list(p) if isinstance(p, tuple) else p, ["%s %d:%d" % (v[0], *v[1]) for v in vs] if isinstance(vs, list) else vs] for p, vs in (M[r, c] if name == "A" else [(x, None) for x in M[r, c]])] for r, c in M if M[r, c]}}
a, b = OUT["A"], OUT["B"]
OUT["S1"] = sum(v <= 2 for v in a["rank_of_read_church"].values()) >= 3
OUT["S2"] = a["read_assignment_share_above"] <= 0.10
OUT["S3"] = a["best_matches_read"] >= 4
OUT["S4"] = b["read_assignment_share_above"] <= 0.10
(H / "spine.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
for name in ("A", "B"):
    o = OUT[name]; print("==", name)
    print("%-13s" % "" + "".join("%13s" % c for c in COLS))
    for r in REV: print("%-13s" % r + "".join("%7d %5.2f" % (o["counts"][f"{r}|{c}"], o["ratio"][f"{r}|{c}"]) for c in COLS))
    print("rank of 4.7.2 church:", o["rank_of_read_church"]); print("share of assignments above 4.7.2:", o["read_assignment_share_above"])
    print("best:", o["best_assignment"], "matches", o["best_matches_read"]); print("nearest by church:", o["nearest_letter_by_church"])
print({k: OUT[k] for k in ("S1", "S2", "S3", "S4")})
