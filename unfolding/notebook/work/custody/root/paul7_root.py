"""PAUL7-ROOT (exploratory, not sealed; custody 5.19bf). PHR-ROOT-01's Part 2 took residuals over all 18 NT units, so a
position is weighed Paul against the Gospels and Acts; Sardis's row then draws every Pauline unit (5.19bf). Here the table is
Paul's seven units x the seven positions only, residuals within Paul, the same four variants, plus a best one-to-one
assignment (Hungarian) of the seven units to the seven churches on the summed residual. Hits saved for reuse."""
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
names = ["Ephesus", "Smyrna", "Pergamum", "Thyatira", "Sardis", "Philadelphia", "Laodicea"]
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

U = PAUL; HP = {u: HITS[u] for u in U}; tot = collections.Counter(cv for u in U for _, cv in HP[u])
def tab(drop=frozenset(), cap=None):
    res = {}
    for l in LAY:
        T = {u: [0] * 7 for u in U}
        for u in U:
            for cv, n in collections.Counter(cv for _, cv in HP[u] if cv not in drop).items():
                i = pos(l, cv)
                if i is not None: T[u][i] += min(n, cap) if cap else n
        G = sum(map(sum, T.values())); rt = {u: sum(T[u]) for u in U}; ct = [sum(T[u][j] for u in U) for j in range(7)]
        res[l] = {u: [(T[u][j] - rt[u] * ct[j] / G) / math.sqrt(rt[u] * ct[j] / G) if rt[u] and ct[j] else 0 for j in range(7)] for u in U}
    return {u: [sum(res[l][u][j] for l in LAY) for j in range(7)] for u in U}, {u: [sum(res[l][u][j] > 0 for l in LAY) for j in range(7)] for u in U}
V = {"as run": tab(), "without the 2 most-hit": tab(frozenset(cv for cv, _ in tot.most_common(2))),
     "without the 20 most-hit": tab(frozenset(cv for cv, _ in tot.most_common(20))), "presence": tab(cap=1)}
for n, (S, K) in V.items():
    rows = sorted(((S[u][j], K[u][j], u, names[j]) for u in U for j in range(7)), reverse=True)[:7]
    best = max(itertools.permutations(range(7)), key=lambda p: sum(S[U[i]][p[i]] for i in range(7)))
    print(n); [print(f"  {u:<13} -> {c:<13} {s:6.2f} {k}/4") for s, k, u, c in rows]
    print("  assignment:", {U[i]: names[best[i]] for i in range(7)}, round(sum(S[U[i]][best[i]] for i in range(7)), 2))
rk = {n: {(u, names[j]): r + 1 for r, (_, u, j) in enumerate(sorted(((S[u][j], u, j) for u in U for j in range(7)), reverse=True))} for n, (S, K) in V.items()}
print("top 7 in all four:", {f"{u} -> {c}": [rk[n][(u, c)] for n in V] for (u, c) in rk["as run"] if max(rk[n][(u, c)] for n in V) <= 7})
json.dump({"hits": HITS}, open(H / "phr_root01-hits.json", "w", encoding="utf-8"), ensure_ascii=False)
