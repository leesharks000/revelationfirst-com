"""PHR-ROOT-01 (custody 5.19bf): PHR-SEV-01's instrument (5.19ba) with the root transform: every content word is read as
its root ids (root2.rids: rel.py's ROOT with the second pass of root2.py, and compounds carrying the root of each part),
so verb and noun, adjective and adverb, privative and plain of one root are one item. Pairs of root ids in the same verse,
weighted ln(N / NT verses holding both). Proper nouns excluded, as before.
Lee, 2026-12-09 17:31: "how in the world are we still using the instrument that isnt sensitive to changes of part of speech
and form? do you know how many times weve addressed that?" / "root transform". The instrument of 5.19ba–be was lemma-bound;
rel.py (KIN/ROOT, 2026-12-02; How to Write Matthew XIII.1d) had already been built for this and was not used.

Written and committed BEFORE the run; the commit is the seal.

PART 1 — CALIBRATION, PHR-SEV-01's four tests unchanged (PT, PP, PD, PS; thresholds as there). CALIBRATED: all four pass.
PART 2 — RECURRING (run whether or not Part 1 passes, and reported with Part 1's standing): RECURRING-01's design
(5.19bd): each verse's top 10 Revelation verses; hits into positions 1-7 of letter, seal, trumpet, bowl; Pearson residuals
over the 18 NT units; four variants (as run; without the two most-hit verses; without the 20 most-hit; presence).
Reported: the Paul x church matches in the top 6 of all four variants. Expectation stated before the run, not a pass
condition: Thessalonica -> Laodicea is among them, as under the lemma instrument.
PART 3 — for 1-2 Thessalonians, the top 3 Revelation verses per verse under the root instrument, for the reading.
"""
import csv, json, math, pathlib, collections, itertools, hashlib, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import root2
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); csv.field_size_limit(10**8)
key = lambda cv: tuple(map(int, cv.split(":")))
L = collections.defaultdict(set); toks = collections.defaultdict(list); _rc = {}
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        bk, cv = r["ref"].split("!")[0].split()
        if bk in ("1TH", "2TH", "REV"): toks[(bk, cv)].append(r["text"] + (r["after"] or ""))
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        lm = r["lemma"]
        if lm not in _rc: _rc[lm] = root2.rids(lm)
        L[(bk, cv)] |= _rc[lm]
PAIRS = {k: {tuple(sorted(p)) for p in itertools.combinations(sorted(v), 2)} for k, v in L.items()}
NV = len(PAIRS); dfp = collections.Counter(p for s in PAIRS.values() for p in s)
w = {p: math.log(NV / n) for p, n in dfp.items()}
def score(A, B): return sum(w[p] for p in A & B)
REV = sorted([k[1] for k in PAIRS if k[0] == "REV"], key=key)
P = {cv: PAIRS[("REV", cv)] for cv in REV}
inl = lambda cv: (2, 1) <= key(cv) <= (3, 22)
OUT = [cv for cv in REV if not inl(cv)]
def ranking(cv, cands):
    s = {o: score(P[cv], P[o]) for o in cands}
    return {o: sum(1 for q in cands if s[q] >= s[o]) for o in cands}
names = ["Ephesus", "Smyrna", "Pergamum", "Thyatira", "Sardis", "Philadelphia", "Laodicea"]
TIT = {"Ephesus": (["2:1"], {"1:13", "1:16", "1:20"}), "Smyrna": (["2:8"], {"1:17", "1:18"}), "Pergamum": (["2:12"], {"1:16"}),
       "Thyatira": (["2:18"], {"1:14", "1:15"}), "Sardis": (["3:1"], {"1:4", "1:16", "1:20"}), "Philadelphia": (["3:7"], {"1:18"}),
       "Laodicea": (["3:14"], {"1:5"})}
PRO = {"Ephesus": (["2:7"], {"22:2", "22:14", "22:19"}), "Smyrna": (["2:10", "2:11"], {"20:6", "20:14", "21:8"}),
       "Pergamum": (["2:17"], {"19:12"}), "Thyatira": (["2:26", "2:27", "2:28"], {"12:5", "19:15", "20:4", "22:16"}),
       "Sardis": (["3:5"], {"7:9", "7:13", "7:14", "20:12", "20:15", "21:27"}), "Philadelphia": (["3:12"], {"14:1", "21:2", "21:10", "22:4"}),
       "Laodicea": (["3:21"], {"20:4", "22:1", "22:3"})}
RK = {}
def best(vs, tg):
    for v in vs:
        if v not in RK: RK[v] = ranking(v, OUT)
    return min(RK[v][t] for v in vs for t in tg)
pt = {c: best(*TIT[c]) for c in names}; pp = {c: best(*PRO[c]) for c in names}
M = {c: [best(PRO[c][0], PRO[d][1]) for d in names] for c in names}
pd = {c: all(M[c][i] < M[c][j] for j in range(7) if j != i) for i, c in enumerate(names)}
r1615 = ranking("16:15", [cv for cv in REV if cv != "16:15"])
sl = [cv for cv in REV if (3, 1) <= key(cv) <= (3, 6) or (3, 14) <= key(cv) <= (3, 22)]
ps_best = min(r1615[cv] for cv in sl)
top5 = sorted(r1615, key=lambda o: r1615[o])[:5]
part1 = {"PT": {"ranks": pt, "hits": sum(v <= 20 for v in pt.values()), "PASS": sum(v <= 20 for v in pt.values()) >= 6},
         "PP": {"ranks": pp, "hits": sum(v <= 20 for v in pp.values()), "PASS": sum(v <= 20 for v in pp.values()) >= 6},
         "PD": {"own_first": pd, "hits": sum(pd.values()), "PASS": sum(pd.values()) >= 5, "matrix": {c: dict(zip(names, M[c])) for c in names}},
         "PS": {"best_rank_sardis_or_laodicea": ps_best, "top5": top5, "PASS": ps_best <= 5}}
CAL = all(part1[k]["PASS"] for k in ("PT", "PP", "PD", "PS"))
for k in ("PT", "PP"): print(k, part1[k]["hits"], "/7", part1[k]["ranks"], "PASS" if part1[k]["PASS"] else "FAIL")
print("PD", part1["PD"]["hits"], "/7", "PASS" if part1["PD"]["PASS"] else "FAIL")
for c in names: print("   ", c.ljust(13), M[c])
print("PS 16:15 best Sardis/Laodicea rank", ps_best, "top5", top5, "PASS" if part1["PS"]["PASS"] else "FAIL")
print("CALIBRATED:", CAL)

inv = collections.defaultdict(list)
for cv in REV:
    for p in P[cv]: inv[p].append(cv)
def top(k, n):
    s = collections.Counter()
    for p in PAIRS[k]:
        for cv in inv.get(p, ()): s[cv] += w[p]
    return [cv for cv, _ in s.most_common(n)]
LAY = {"letter": [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))],
       "seal": [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
       "trumpet": [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
       "bowl": [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
def pos(l, cv):
    for i, (lo, hi) in enumerate(LAY[l]):
        if lo <= key(cv) <= hi: return i
UNITS = {"Corinth": ["1CO", "2CO"], "Ephesus": ["EPH"], "Philippi": ["PHP"], "Colossae": ["COL"], "Galatia": ["GAL"], "Thessalonica": ["1TH", "2TH"], "Rome": ["ROM"],
         "Pastorals+Phm": ["1TI", "2TI", "TIT", "PHM"], "James": ["JAS"], "Peter": ["1PE", "2PE"], "John-letters": ["1JN", "2JN", "3JN"], "Jude": ["JUD"], "Hebrews": ["HEB"],
         "Matthew": ["MAT"], "Mark": ["MRK"], "Luke": ["LUK"], "GJohn": ["JHN"], "Acts": ["ACT"]}
PAUL = ["Corinth", "Ephesus", "Philippi", "Colossae", "Galatia", "Thessalonica", "Rome"]
HITS = {u: [(f"{k[0]} {k[1]}", cv) for k in PAIRS if k[0] in b for cv in top(k, 10)] for u, b in UNITS.items()}
U = list(UNITS); tot = collections.Counter(cv for u in U for _, cv in HITS[u])
def run(drop=frozenset(), cap=None):
    res = {}
    for l in LAY:
        T = {u: [0] * 7 for u in U}
        for u in U:
            for cv, n in collections.Counter(cv for _, cv in HITS[u] if cv not in drop).items():
                i = pos(l, cv)
                if i is not None: T[u][i] += min(n, cap) if cap else n
        G = sum(map(sum, T.values())); rt = {u: sum(T[u]) for u in U}; ct = [sum(T[u][j] for u in U) for j in range(7)]
        res[l] = {u: [(T[u][j] - rt[u] * ct[j] / G) / math.sqrt(rt[u] * ct[j] / G) if rt[u] and ct[j] else 0 for j in range(7)] for u in U}
    return sorted(((round(sum(res[l][u][j] for l in LAY), 2), sum(res[l][u][j] > 0 for l in LAY), u, names[j], [round(res[l][u][j], 2) for l in LAY])
                   for u in PAUL for j in range(7)), reverse=True)
V = {"as run": run(), "without the 2 most-hit": run(frozenset(cv for cv, _ in tot.most_common(2))),
     "without the 20 most-hit": run(frozenset(cv for cv, _ in tot.most_common(20))), "presence": run(cap=1)}
rk = {n: {(u, c): i + 1 for i, (_, _, u, c, _) in enumerate(rows)} for n, rows in V.items()}
stable = {f"{u} -> {c}": [rk[n][(u, c)] for n in V] for (u, c) in rk["as run"] if max(rk[n][(u, c)] for n in V) <= 6}
print("\nPART 2"); print("two most-hit:", tot.most_common(2))
for n, rows in V.items():
    print(n); [print(f"  {u:<13} -> {c:<13} {s:6.2f}  {k}/4  {r}") for s, k, u, c, r in rows[:6]]
print("top 6 in all four variants:", stable)
cand = {f"{k[0]} {k[1]}": {"greek": "".join(toks[k]).strip(), "root": [{"rev": cv, "shared": sorted(L[k] & L[("REV", cv)])} for cv in top(k, 3)]}
        for k in sorted([k for k in PAIRS if k[0] in ("1TH", "2TH")], key=lambda k: (k[0], key(k[1])))}
json.dump({"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "part1": part1, "CALIBRATED": CAL,
           "part2": {"variants": {n: [dict(unit=u, church=c, sum=s, positive=k, by_layer=r) for s, k, u, c, r in rows] for n, rows in V.items()}, "stable": stable,
                     "most_hit": tot.most_common(20)},
           "part3_thessalonians": cand}, open(H / "phr_root01-results.json", "w", encoding="utf-8"), ensure_ascii=False)
