#!/usr/bin/env python3
"""The order test on the generation's own places (DESIGN-ORD.sealed.md, P27). Output: ord.json.
The seats and the machine places are taken from anc.py (DESIGN-ANC), executed up to its section A, unchanged, as seq.py does."""
import sys, json, hashlib, pathlib, random, statistics, re
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-ORD.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("f64be491c878e51a"), SEAL
src = (H / "anc.py").read_text(encoding="utf-8"); exec(src[:src.index("READ = {")])
OUT = {"seal": SEAL, "audit": {}, "reader_R": {}, "reader_LXX": {}, "machine_R": {}, "forecasts": {}}
GREF = [r.split(" ", 1)[1] for r, _ in nt("Gal")]; GT = [GAL[g] for g in GREF]
REVU = nt("Rev"); RIX = {r.split(" ", 1)[1]: i for i, (r, _) in enumerate(REVU)}
# ---------- extraction (the sealed rule)
T = (H / "GALATIANS-GENERATION.md").read_text(encoding="utf-8").split("\n"); ent = []; cur = None
for L in T:
    m = re.match(r"\*\*(\d+:\d+)\*\*", L)
    if m: cur = {"v": m.group(1), "src": "", "open": False}; ent.append(cur); continue
    if cur and L.startswith("- Source:") and not cur["src"]: cur["src"] = L[9:].strip(); cur["open"] = True; continue
    if cur and cur["open"]:
        if L.startswith("  "): cur["src"] += " " + L.strip(); continue
        cur["open"] = False
SEGR = re.compile(r"(?:(?<=^)|(?<=[\s(;.,]))(Rev|R|LXX|K)\s+")
PLR = re.compile(r"(?:^|(?<=R )|(?<=, )|(?<=; )|(?<= and )|(?<= or )|(?<=\())(\d+):(\d+)(?:[–-](\d+)(?::(\d+))?)?")
LXR = re.compile(r"((?:[1-4] )?[A-Z][a-z]+)\.? (\d+):(\d+)(?:[–-](\d+))?")
def segs(s):
    ms = list(SEGR.finditer(s)); return [(m.group(1), s[m.end():ms[i + 1].start() if i + 1 < len(ms) else len(s)]) for i, m in enumerate(ms)]
def expand(a, b, c, d):
    a, b = int(a), int(b)
    if c is None: return [f"{a}:{b}"]
    if d is None: return [f"{a}:{x}" for x in range(b, int(c) + 1)]
    i, j = RIX.get(f"{a}:{b}"), RIX.get(f"{c}:{d}"); return [REVU[k][0].split(" ", 1)[1] for k in range(i, j + 1)] if i is not None and j is not None else []
# audit resolutions, each reported (DESIGN-ORD, Audit)
GAL_REFS = {("3:12", "3:13"), ("3:16", "3:29"), ("4:25", "1:17"), ("5:8", "1:6"), ("5:19", "5:21"), ("5:24", "6:14"), ("6:14", "5:24")}
EXTRA_R = {"2:3": ["7:3", "7:4", "14:1"], "3:6": ["22:2", "22:3"],
           "3:2": ["2:7", "2:11", "2:17", "2:29", "3:6", "3:13", "3:22"]}
AS = {"3:25": "3:24", "5:23": "5:22", "6:13": "6:12"}
RP, XP, invalid = {}, {}, []
for e in ent:
    R, X = [], []
    for tag, sg in segs(e["src"]):
        if tag in ("R", "Rev"):
            for m in PLR.finditer(sg):
                ref = f"{m.group(1)}:{m.group(2)}"
                if (e["v"], ref) in GAL_REFS: continue
                for r in expand(*m.groups()):
                    (R if r in RIX else invalid).append(r if r in RIX else (e["v"], r))
        elif tag == "LXX":
            for m in LXR.finditer(sg): X.append(m.groups())
    R += EXTRA_R.get(e["v"], []); RP[e["v"]] = sorted(set(R), key=lambda r: RIX[r]); XP[e["v"]] = X
for v, w in AS.items(): RP[v] = RP[w][:]
XP["4:22"] = [("Gen", "16", "1", None), ("Gen", "21", "1", None)]
BK = dict(B); BK.update({"4 Macc": B["4Macc"], "Job": "Ἰώβ", "Hos": "Ὡσηέ"})
BOOKS = sorted({r.rsplit(" ", 1)[0] for r, _ in LXXU})
def xidx(bk, c, v, e):
    code = BK.get(bk)
    if code not in BOOKS:
        cand = [b for b in BOOKS if bk[:3].lower() in b.lower()]; code = cand[0] if cand else code
    for vv in [int(v)] + ([int(e)] if e else []):
        k = POS.get(f"{code} {c}:{vv}")
        if k is not None: return k
    if (bk, c, v) == ("Deut", "21", "22") or (bk, c, v) == ("Deut", "21", "23"): return POS.get(f"{code} 21:21")
    return None
XI, xmiss = {}, []
for v, X in XP.items():
    ks = sorted({k for k in (xidx(*x) for x in X) if k is not None}); XI[v] = ks
    xmiss += [(v, x) for x in X if xidx(*x) is None]
RI = {v: [RIX[r] for r in RP[v]] for v in GREF}
OUT["audit"] = {"revelation_named": sum(1 for v in GREF if RI[v]), "septuagint_named": sum(1 for v in GREF if XI.get(v)),
                "invalid_revelation_refs_dropped": invalid, "septuagint_unresolved": xmiss,
                "galatians_refs_excluded": sorted(GAL_REFS), "added_by_reading": EXTRA_R, "as_entries": AS,
                "chapter_only": {"4:22": "Gen 16; 21 -> 16:1, 21:1"}, "seat_gap": "Deut 21:22-23 -> Deut 21:21"}
print(json.dumps(OUT["audit"], ensure_ascii=False), flush=True)
assert OUT["audit"]["revelation_named"] == 139, OUT["audit"]["revelation_named"]
assert OUT["audit"]["septuagint_named"] == 28, OUT["audit"]["septuagint_named"]
OUT["places"] = {v: {"R": RP[v], "LXX": [LXXU[k][0] for k in XI.get(v, [])]} for v in GREF}
# ---------- statistics
N = 10000
def med(xs): xs = sorted(xs); return xs[(len(xs) - 1) // 2]
def tau(pairs):
    c = d = 0
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            s = (pairs[j][0] - pairs[i][0]) * (pairs[j][1] - pairs[i][1]); c += s > 0; d += s < 0
    n = len(pairs); return (c - d) / (n * (n - 1) / 2) if n > 1 else None
def t_global(S, keep=lambda i: True, seed=1):
    idx = [i for i in range(149) if S[i] and keep(i)]; ys = [med(S[i]) for i in idx]
    t0 = tau(list(zip(idx, ys))); rnd = random.Random(seed); ge = 0
    for _ in range(N):
        yy = ys[:]; rnd.shuffle(yy); ge += tau(list(zip(idx, yy))) >= t0
    return {"n": len(idx), "tau": round(t0, 4), "p": round(ge / N, 4)}
LOC3 = [(a, b) for a in range(149) for b in range(a + 1, min(a + 4, 149))]
def near(A, B_): return min(abs(x - y) for x in A for y in B_)
def t_local(S, seed=1):
    idx = [i for i in range(149) if S[i]]; sets = [S[i] for i in idx]
    def O(Q): return sum(1 for a, b in LOC3 if Q[a] and Q[b] and near(Q[a], Q[b]) <= 3)
    def Ord(Q):
        xs = []
        for a, b in LOC3:
            if Q[a] and Q[b]:
                pa, pb = min(((x, y) for x in Q[a] for y in Q[b]), key=lambda t: abs(t[0] - t[1]))
                if 0 < abs(pa - pb) <= 20: xs.append(pb > pa)
        return (sum(xs) / len(xs), len(xs)) if xs else (None, 0)
    o = O(S); od, nod = Ord(S); rnd = random.Random(seed); nl, no = [], []
    for _ in range(N):
        ss = sets[:]; rnd.shuffle(ss); Q = [None] * 149
        for i, s_ in zip(idx, ss): Q[i] = s_
        nl.append(O(Q)); x, _n = Ord(Q); no.append(x if x is not None else 0.5)
    E = statistics.mean(nl); sd = statistics.pstdev(nl)
    npairs = sum(1 for a, b in LOC3 if S[a] and S[b])
    return {"placed": len(idx), "local_pairs": npairs, "O": o, "E": round(E, 2), "OE": round(o / E, 3) if E else None,
            "z": round((o - E) / sd, 2) if sd else None, "order": round(od, 3) if od is not None else None, "order_pairs": nod,
            "order_null": round(statistics.mean(no), 3)}
SR = [RI[v] or None for v in GREF]; SX = [XI.get(v) or None for v in GREF]
frame = lambda i: not (GREF[i] in {f"1:{k}" for k in range(1, 6)} or GREF[i] in {f"6:{k}" for k in range(11, 19)})
OUT["reader_R"] = {"global": t_global(SR), "interior": t_global(SR, frame), **t_local(SR)}; print("reader R", OUT["reader_R"], flush=True)
OUT["reader_LXX"] = {"global": t_global(SX), **t_local(SX)}; print("reader LXX", OUT["reader_LXX"], flush=True)
ix = Ix(REVU, 2, True); PM = [ix.best(t)[1] for t in GT]; SM = [[p] if p is not None else None for p in PM]
OUT["machine_R"] = {"global": t_global(SM), "interior": t_global(SM, frame), **t_local(SM)}; print("machine R", OUT["machine_R"], flush=True)
r, x, mR = OUT["reader_R"], OUT["reader_LXX"], OUT["machine_R"]
F = OUT["forecasts"]
F["O1"] = r["global"]["tau"] > 0 and r["global"]["p"] < 0.01
F["O2"] = r["interior"]["tau"] > 0 and r["interior"]["p"] < 0.05
F["O3"] = (r["OE"] or 0) >= 2 and (r["z"] or 0) >= 3
F["O4"] = r["order"] is not None and r["order"] - r["order_null"] >= 0.10
F["O5"] = "not testable" if x["local_pairs"] < 5 else ((r["OE"] or 0) > (x["OE"] or 0))
F["O6"] = mR["global"]["tau"] < r["global"]["tau"] and mR["global"]["p"] >= 0.05
print("forecasts", F, flush=True)
(H / "ord.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
