"""PHR-SEV-01 — a phrase-grain instrument, calibrated inside Revelation first; then the churches against the sevens.
Both parts sealed together before the run (custody 5.19ba; queue 35). Part 2 runs only if Part 1 calibrates, unchanged.

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:47: "yes, lets".

WHY: SEV-01 (5.19az) had no power: the thread of 5.19ay runs on common words in a rare conjunction (ἀποκτείνω with θάνατος;
στολή with λευκός; μέλλω with dying), which a count of rare words cannot see.

INSTRUMENT: PAIRS of content lemmas that stand in the same verse (unordered: Greek word order is free), any frequency, each
pair weighted by its own rarity: idf_pair = ln(N / number of NT verses holding both lemmas). MACULA Greek (Nestle 1904),
content classes noun, verb, adj, adv; proper nouns excluded. The score of two verses (or two passages): the sum of idf_pair
over the pairs both hold.

PART 1 — CALIBRATION on links given by the text (PART-CAL-01's sets, unchanged), candidates the 365 Revelation verses
outside 2:1–3:22:
    PT  each title finds its chapter-1 source in its top 20: PASS at >= 6 of 7.
    PP  each church's promise verses find their own end-of-book set in the top 20: PASS at >= 6 of 7.
    PD  promises told apart: own set ranked best against the six others (ties against): PASS at >= 5 of 7.
    PS  16:15 (the thief, the watching, the garments, not walking naked) against all other 404 verses of Revelation:
        a verse of Sardis (3:1–6) or of Laodicea (3:14–22) in its top 5: PASS.
    CALIBRATED: PT, PP, PD and PS all pass.
PART 2 — the churches as the first of the sevens (only if CALIBRATED): church letters whole (the four refrains standing alone,
2:29, 3:6, 3:13, 3:22, excluded); units of the seals, trumpets and bowls as in SEV-01; S[i][j] the pair score of church i
and unit j; the diagonal ranked among all 5,040 pairings; Fisher across the three sevens. PASS: combined p < 0.05.
"""
import csv, json, math, pathlib, collections, itertools, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)
key = lambda cv: tuple(map(int, cv.split(":")))
L = collections.defaultdict(set)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split(); L[(bk, cv)].add(r["lemma"])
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
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "part1": part1, "CALIBRATED": CAL, "part2": None}
for k in ("PT", "PP"): print(k, part1[k]["hits"], "/7", part1[k]["ranks"], "PASS" if part1[k]["PASS"] else "FAIL")
print("PD", part1["PD"]["hits"], "/7", "PASS" if part1["PD"]["PASS"] else "FAIL")
for c in names: print("   ", c.ljust(13), M[c])
print("PS 16:15 best Sardis/Laodicea rank", ps_best, "top5", top5, "PASS" if part1["PS"]["PASS"] else "FAIL")
print("CALIBRATED:", CAL)
if CAL:
    CH = [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))]
    REFR = {"2:29", "3:6", "3:13", "3:22"}
    SEV = {"seals": [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
           "trumpets": [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
           "bowls": [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
    def span(lo, hi, excl=set()): return set().union(*[P[cv] for cv in REV if lo <= key(cv) <= hi and cv not in excl])
    chs = [span(*c, REFR) for c in CH]; ps = []; out["part2"] = {}
    for nm, units in SEV.items():
        us = [span(*u) for u in units]
        S = [[score(chs[i], us[j]) for j in range(7)] for i in range(7)]
        diag = sum(S[i][i] for i in range(7))
        vals = [sum(S[i][p[i]] for i in range(7)) for p in itertools.permutations(range(7))]
        rank = sum(1 for v in vals if v >= diag - 1e-9); p = rank / len(vals); ps.append(p)
        dpairs = {str(i + 1): sorted(chs[i] & us[i], key=lambda q: -w[q])[:6] for i in range(7)}
        out["part2"][nm] = {"rank_of_5040": rank, "p": round(p, 4), "matrix": [[round(x, 1) for x in r] for r in S], "diagonal_top_pairs": dpairs}
        print(f"{nm}: diagonal rank {rank}/5040 p {p:.4f}")
        for i in range(7): print("   ", [round(x, 1) for x in S[i]], "| diag top pairs:", [" ".join(q) for q in dpairs[str(i + 1)][:3]])
    x = -2 * sum(math.log(p) for p in ps); pc = math.exp(-x / 2) * sum((x / 2) ** i / math.factorial(i) for i in range(3))
    out["part2"].update({"fisher_chi2": round(x, 3), "combined_p": round(pc, 4), "PASS": pc < 0.05})
    print("Fisher chi2", round(x, 3), "combined p", round(pc, 4), "PASS" if pc < 0.05 else "FAIL")
else:
    print("Part 2 not run: not calibrated.")
json.dump(out, open(H / "phr01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=list)
