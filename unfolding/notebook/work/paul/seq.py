#!/usr/bin/env python3
"""Order and relation; B' on ROOT; A' with the field bar and runs (DESIGN-SEQ.sealed.md). Output: seq.json.
The instrument and the fields are taken from anc.py (DESIGN-ANC), executed up to its section A, unchanged."""
import sys, json, hashlib, pathlib, random, statistics
H = pathlib.Path(__file__).resolve().parent
SEAL2 = hashlib.sha256((H / "DESIGN-SEQ.sealed.md").read_bytes()).hexdigest()
assert SEAL2.startswith("bdf5c6416c455bc2"), SEAL2
src = (H / "anc.py").read_text(encoding="utf-8"); exec(src[:src.index("READ = {")])
sys.path.insert(0, str(H.parents[1] / "scripts")); import rel
OUT = {"seal": SEAL2, "S": {}, "B": {}, "A": {}}
GREF = [r.split(" ", 1)[1] for r, _ in nt("Gal")]; GT = [GAL[g] for g in GREF]
# ---------- S
def placed(units):
    ix = Ix(units, 2, True); return [ix.best(t)[1] for t in GT]
LOC = [(a, b) for a in range(149) for b in range(a + 2, min(a + 11, 149))]
def stats(P, seed=1):
    idx = [i for i, p in enumerate(P) if p is not None]; vals = [P[i] for i in idx]
    def O(Q): return sum(1 for a, b in LOC if Q[a] is not None and Q[b] is not None and abs(Q[a] - Q[b]) <= 3)
    def Ord(Q):
        xs = [Q[b] > Q[a] for a, b in LOC if Q[a] is not None and Q[b] is not None and 0 < abs(Q[a] - Q[b]) <= 20]
        return (sum(xs) / len(xs)) if xs else None
    o, od = O(P), Ord(P); rnd = random.Random(seed); nulls, nord = [], []
    for _ in range(2000):
        vv = vals[:]; rnd.shuffle(vv); Q = [None] * 149
        for i, v in zip(idx, vv): Q[i] = v
        nulls.append(O(Q)); x = Ord(Q); nord.append(x if x is not None else 0.5)
    E = statistics.mean(nulls); sd = statistics.pstdev(nulls)
    return {"placed": len(idx), "O": o, "E": round(E, 2), "OE": round(o / E, 3) if E else None, "z": round((o - E) / sd, 2) if sd else None,
            "order": round(od, 3) if od is not None else None, "order_null": round(statistics.mean(nord), 3)}
def blocks(U): return [U[i:i + 405] for i in range(0, len(U) - 404, 405)]
REVU = nt("Rev"); PR = placed(REVU); OUT["S"]["Revelation"] = stats(PR)
PL = placed(LXXU); OUT["S"]["Septuagint whole"] = stats(PL)
for nm in ["Heb", "1Pet", "Matt"]: OUT["S"][nm] = stats(placed(nt(nm)))
print({k: v for k, v in OUT["S"].items()}, flush=True)
BL = {}
for nm, U in [("Septuagint", LXXU), ("Philo", PHILO), ("Josephus", JOS), ("Epictetus", EPI20)]:
    BL[nm] = []
    for bi, B_ in enumerate(blocks(U)):
        st = stats(placed(B_)); st["first"] = B_[0][0]; BL[nm].append(st)
    print(nm, len(BL[nm]), max(b["OE"] or 0 for b in BL[nm]), flush=True)
OUT["S"]["blocks"] = BL
rv = OUT["S"]["Revelation"]
lxx_max = max([b["OE"] or 0 for b in BL["Septuagint"]] + [OUT["S"]["Septuagint whole"]["OE"] or 0])
oth_max = max(b["OE"] or 0 for nm in ["Philo", "Josephus", "Epictetus"] for b in BL[nm])
joins = [(a, b) for a in range(149) for b in range(a + 2, 149) if PR[a] is not None and PR[b] is not None and abs(PR[a] - PR[b]) <= 3]
def lxxjoin(a, b):
    if PL[a] is None or PL[b] is None: return False
    return abs(PL[a] - PL[b]) <= 3 and LXXU[PL[a]][0].rsplit(" ", 1)[0] == LXXU[PL[b]][0].rsplit(" ", 1)[0]
both = [j for j in joins if lxxjoin(*j)]
ljoins = [(a, b) for a in range(149) for b in range(a + 2, 149) if lxxjoin(a, b)]
OUT["S"]["joins"] = {"revelation": [[GREF[a], GREF[b], REVU[PR[a]][0], REVU[PR[b]][0]] for a, b in joins],
                     "also_lxx": [[GREF[a], GREF[b]] for a, b in both],
                     "lxx_joins": [[GREF[a], GREF[b], LXXU[PL[a]][0], LXXU[PL[b]][0]] for a, b in ljoins],
                     "lxx_joins_also_rev": sum(1 for j in ljoins if j in joins)}
OUT["S"]["forecasts"] = {"S1": [rv["OE"], lxx_max, rv["OE"] > lxx_max], "S2": [rv["OE"], oth_max, rv["OE"] > oth_max],
    "S3": [rv["z"], rv["z"] is not None and rv["z"] >= 3], "S4": [rv["order"], rv["order_null"], rv["order"] is not None and rv["order"] - rv["order_null"] >= 0.10],
    "S5": [len(both), len(joins), bool(joins) and 3 * len(both) < len(joins)]}
print("S", OUT["S"]["forecasts"], flush=True)
# ---------- B' on ROOT
NTK = sorted(rel.V); RD = {k: {rel.ROOT.get(l, l) for l in rel.V[k]} for k in NTK}
DF = collections.Counter(f for S in RD.values() for f in S); NN = len(NTK)
W = lambda f: math.log(NN / DF[f])
REVK = sorted(k for k in NTK if k[0] == "RE"); GAK = {f"{c}:{v}": ("GA", (c, v)) for (b, (c, v)) in NTK if b == "GA"}
def rsc(A, Bk):
    sh = A & RD[Bk]
    return (sum(W(f) for f in sh) / math.sqrt(len(RD[Bk])), sh) if len(sh) >= 2 else (0.0, sh)
def rbest(A):
    b = (0.0, None)
    for k in REVK:
        s, _ = rsc(A, k)
        if s > b[0]: b = (s, k)
    return b
ctl = sorted(rbest(RD[k])[0] for k in NTK if k[0] not in ("RE", "GA")); RBAR = ctl[int(0.95 * len(ctl)) - 1]
ANC = json.load(open(H / "anc.json", encoding="utf-8"))["verses"]
def rk(p): c, v = map(int, p.split(" ")[1].split(":")); return ("RE", (c, v))
VB = {}
for g, x in ANC.items():
    A = RD.get(GAK.get(g), set()); s, k = rbest(A); reach = s > RBAR
    pl = [rk(p) for p in x["places"] if rk(p) in RD]
    agree = bool(k and any(k[1][0] == p[1][0] and abs(k[1][1] - p[1][1]) <= 2 for p in pl))
    lex = any(len({f for f in (A & RD[p]) if DF[f] <= 0.02 * NN}) >= 2 for p in pl)
    VB[g] = {"standing": x["standing"], "reach": reach, "best": f"Rev {k[1][0]}:{k[1][1]}" if k else None, "agree": agree, "lexical": lex,
             "shared_at_named": sorted(set().union(*[A & RD[p] for p in pl])) if pl else []}
def rt(st, key): xs = [v for v in VB.values() if v["standing"] == st]; return [sum(v[key] for v in xs), len(xs)]
fr = {s: rt(s, "reach") for s in ["sourced", "candidate", "residue"]}; q = {s: a / b for s, (a, b) in fr.items()}
sr = [v for v in VB.values() if v["standing"] == "sourced" and v["reach"]]
OUT["B"] = {"bar": round(RBAR, 3), "verses": VB, "dims": {s: {k: rt(s, k) for k in ["reach", "agree", "lexical"]} for s in fr},
            "forecasts": {"B1'": [fr, q["sourced"] > q["candidate"] > q["residue"]], "B2'": [sum(v["agree"] for v in sr), len(sr), 2 * sum(v["agree"] for v in sr) >= len(sr)],
                          "B3'": [rt("sourced", "lexical"), rt("sourced", "lexical")[0] >= 0.4 * rt("sourced", "lexical")[1]], "B5'": [VB["6:17"]["shared_at_named"], VB["6:17"]["lexical"]]}}
print("B'", json.dumps(OUT["B"]["forecasts"], ensure_ascii=False), OUT["B"]["dims"], flush=True)
# ---------- A'
INTER = {"Revelation": ("RE", nt("Rev")), "Hebrews": ("HEB", nt("Heb")), "1 Peter": ("1PE", nt("1Pet")), "Philo": (None, PHILO)}
def key_of(code, ref):
    c, v = map(int, ref.rsplit(" ", 1)[1].split(":")); return (code, (c, v))
GPOS = {g: i for i, g in enumerate(GREF)}
LEMS_OF = collections.defaultdict(set)
for l, r in rel.ROOT.items(): LEMS_OF[r].add(l)
for X, (code, U) in INTER.items():
    OUT["A"][X] = {}
    for fk, (anchors, gv) in FIELDS.items():
        idx = field_idx(anchors); FF = set().union(*(LX.F[j] for j in idx))
        ctl = sorted(max([Ix_score(LX, fams(t), j)[0] for j in idx] or [0]) for _, t in EPI20); FB = ctl[int(0.95 * len(ctl)) - 1]
        places, reachu = {}, set()
        for ui, (ref, txt) in enumerate(U):
            Q = fams(txt)
            for j in idx:
                sc, sh = Ix_score(LX, Q, j)
                if sc > FB: places.setdefault(LXXU[j][0], []).append([ref, round(sc, 2), sh]); reachu.add(ui)
        s0 = bool(places); ppos = [POS[p] for p in places]
        grun = sorted({GREF[i] for g in gv for i in range(GPOS[g] - 3, GPOS[g] + 4) if 0 <= i < 149})
        irun = sorted({i for u in reachu for i in range(u - 10, u + 11) if 0 <= i < len(U)})
        kept = []
        for g in grun:
            for i in irun:
                if code:
                    k = key_of(code, U[i][0]); A = RD.get(GAK[g], set()); sh = A & RD.get(k, set())
                    nf = [r for r in sh if not any(gkey(l) in FF for l in LEMS_OF.get(r, {r}))]
                else:
                    sh = fams(GAL[g]) & fams(U[i][1]); nf = [f for f in sh if f not in FF]
                if len(sh) >= 2 and nf: kept.append([g, U[i][0], sorted(sh), sorted(nf)])
        reop = []
        for g in gv:
            sc, j, sh = best_in(fams(GAL[g]), idx)
            if j is not None and s0 and all(abs(j - p) >= 2 for p in ppos): reop.append([g, LXXU[j][0], round(sc, 2), sh])
        a, b = bool(kept), bool(reop)
        rd = "Galatians alone" if not s0 else ("mediated" if a and b else "mediated, not reopened" if a else "either")
        OUT["A"][X][fk] = {"field_bar": round(FB, 2), "shared": s0, "places": {k: v[:3] for k, v in places.items()}, "n_kept": len(kept), "kept": kept[:8], "reopened": reop, "reading": rd}
    print(X, {k: v["reading"] for k, v in OUT["A"][X].items()}, flush=True)
RA = OUT["A"]; test = [f for f in FIELDS if f.startswith("N")]
shr = [f for f in test if RA["Revelation"][f]["shared"]]; med = {X: sum(RA[X][f]["reading"] == "mediated" for f in test) for X in RA}
OUT["A"]["forecasts"] = {"A1'": [RA["Revelation"]["C1"]["reading"], RA["Revelation"]["C2"]["reading"], RA["Revelation"]["C1"]["reading"] == RA["Revelation"]["C2"]["reading"] == "mediated"],
    "A2'": [len(shr), len(shr) >= 5], "A3'": [med["Revelation"], len(shr), bool(shr) and 3 * med["Revelation"] >= len(shr)],
    "A4'": [med, all(med["Revelation"] > med[X] for X in med if X != "Revelation")]}
print("A'", OUT["A"]["forecasts"], flush=True)
(H / "seq.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
