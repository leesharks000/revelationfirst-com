"""PART-CAL-01 — the parts of the church letters find their own places in the whole of Revelation. Sealed before the run
(custody 5.19av; queue 31 step 1).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:13: "yes, we might be getting somewhere. let do it".

INSTRUMENT unchanged (UNIT-CAL-04/05, FOOT-CAL-01): SENSE (Louw–Nida entries), MACULA content classes, proper nouns
excluded, idf over all NT verses; for a verse, its ranking of the Revelation verses OUTSIDE 2:1–3:22 (365).

GIVEN, fixed here from the text:
 TITLES (verse -> chapter-1 source):
    Ephesus 2:1 -> {1:13, 1:16, 1:20}; Smyrna 2:8 -> {1:17, 1:18}; Pergamum 2:12 -> {1:16}; Thyatira 2:18 -> {1:14, 1:15};
    Sardis 3:1 -> {1:4, 1:16, 1:20}; Philadelphia 3:7 -> {1:18}; Laodicea 3:14 -> {1:5}
 PROMISES (verses -> their places at or near the end of the book):
    Ephesus 2:7 -> {22:2, 22:14, 22:19} (the tree of life)
    Smyrna 2:10, 2:11 -> {20:6, 20:14, 21:8} (the second death)
    Pergamum 2:17 -> {19:12} (the name no one knows)
    Thyatira 2:26, 2:27, 2:28 -> {12:5, 19:15, 20:4, 22:16} (the rod of iron, authority, the morning star)
    Sardis 3:5 -> {7:9, 7:13, 7:14, 20:12, 20:15, 21:27} (the white robes, the book of life)
    Philadelphia 3:12 -> {14:1, 21:2, 21:10, 22:4} (the name, the new Jerusalem coming down)
    Laodicea 3:21 -> {20:4, 22:1, 22:3} (the throne)

P1 (promises find their places): for each church, some promise verse ranks some verse of its own set in its top 20.
    PASS: at least 6 of 7.
P2 (promises discriminate): for each church, the best rank its promise verses give its own set, against the best rank they
    give each other church's set; recovered when its own set is best (ties count against). PASS: at least 5 of 7;
    permutation p of the summed ranks along the diagonal, all 5,040 assignments, reported.
T2 (titles discriminate): the same for the titles against the seven chapter-1 sets. PASS: at least 5 of 7.
    (Sources overlap: 1:16 is Ephesus's, Pergamum's and Sardis's; a shared source counts for each church that holds it.)
CALIBRATED (by part): P1, P2 and T2 all pass. Only then are a letter's parts fitted (step 2, sealed separately).
"""
import csv, json, math, pathlib, collections, itertools, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)
V = collections.defaultdict(set)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split()
        for d in r["ln"].split(): V[(bk, cv)].add(d)
NV = len(V); df = collections.Counter(x for s in V.values() for x in s); idf = {x: math.log(NV / n) for x, n in df.items()}
key = lambda cv: tuple(map(int, cv.split(":")))
REV = sorted([k[1] for k in V if k[0] == "REV"], key=key)
OUT = [cv for cv in REV if not ((2, 1) <= key(cv) <= (3, 22))]
def ranking(cv):
    s = {o: sum(idf[x] for x in V[("REV", cv)] & V[("REV", o)]) for o in OUT}
    return {o: sum(1 for p in OUT if s[p] >= s[o]) for o in OUT}  # ties against
names = ["Ephesus", "Smyrna", "Pergamum", "Thyatira", "Sardis", "Philadelphia", "Laodicea"]
TIT = {"Ephesus": (["2:1"], {"1:13", "1:16", "1:20"}), "Smyrna": (["2:8"], {"1:17", "1:18"}), "Pergamum": (["2:12"], {"1:16"}),
       "Thyatira": (["2:18"], {"1:14", "1:15"}), "Sardis": (["3:1"], {"1:4", "1:16", "1:20"}), "Philadelphia": (["3:7"], {"1:18"}),
       "Laodicea": (["3:14"], {"1:5"})}
PRO = {"Ephesus": (["2:7"], {"22:2", "22:14", "22:19"}), "Smyrna": (["2:10", "2:11"], {"20:6", "20:14", "21:8"}),
       "Pergamum": (["2:17"], {"19:12"}), "Thyatira": (["2:26", "2:27", "2:28"], {"12:5", "19:15", "20:4", "22:16"}),
       "Sardis": (["3:5"], {"7:9", "7:13", "7:14", "20:12", "20:15", "21:27"}), "Philadelphia": (["3:12"], {"14:1", "21:2", "21:10", "22:4"}),
       "Laodicea": (["3:21"], {"20:4", "22:1", "22:3"})}
for d in (TIT, PRO):
    for c, (vs, tg) in d.items(): assert set(vs) <= set(REV) and tg <= set(OUT), (c, vs, tg)
RK = {}
def best(vs, tg):
    for v in vs:
        if v not in RK: RK[v] = ranking(v)
    return min(RK[v][t] for v in vs for t in tg)
def discrim(D):
    M = {c: [best(D[c][0], D[d][1]) for d in names] for c in names}
    own = {c: all(M[c][i] < M[c][j] for j in range(7) if j != i) for i, c in enumerate(names)}
    diag = sum(M[c][i] for i, c in enumerate(names))
    vals = [sum(M[c][p[i]] for i, c in enumerate(names)) for p in itertools.permutations(range(7))]
    p = sum(1 for v in vals if v <= diag) / len(vals)
    return M, own, p
p1 = {c: best(*PRO[c]) <= 20 for c in names}
MP, ownP, pP = discrim(PRO); MT, ownT, pT = discrim(TIT)
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
       "P1": {"found": p1, "hits": sum(p1.values()), "PASS": sum(p1.values()) >= 6, "own_best_rank": {c: best(*PRO[c]) for c in names}},
       "P2": {"own_first": ownP, "recovered": sum(ownP.values()), "p": round(pP, 4), "PASS": sum(ownP.values()) >= 5, "ranks": {c: dict(zip(names, MP[c])) for c in names}},
       "T2": {"own_first": ownT, "recovered": sum(ownT.values()), "p": round(pT, 4), "PASS": sum(ownT.values()) >= 5, "ranks": {c: dict(zip(names, MT[c])) for c in names}}}
out["CALIBRATED"] = out["P1"]["PASS"] and out["P2"]["PASS"] and out["T2"]["PASS"]
json.dump(out, open(H / "part01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("P1", sum(p1.values()), "/7", out["P1"]["own_best_rank"], "PASS" if out["P1"]["PASS"] else "FAIL")
for lab, M, own, p in (("P2 promises", MP, ownP, pP), ("T2 titles", MT, ownT, pT)):
    print(lab, "own first", sum(own.values()), "/7 p", round(p, 4))
    print("   verse \\ set".ljust(16), " ".join(n[:4].rjust(5) for n in names))
    for c in names: print("  ", c.ljust(13), " ".join(f"{x:5d}" for x in M[c]))
print("CALIBRATED:", out["CALIBRATED"])
