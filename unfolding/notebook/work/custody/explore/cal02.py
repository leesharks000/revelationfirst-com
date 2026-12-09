"""UNIT-CAL-02 and E6-CH-02 — sealed together, before either is run (custody 5.19aq; queue 26).

Written and committed BEFORE the run; the commit is the seal. Part 1 calibrates; Part 2 runs only if Part 1 calibrates,
with the statistic unchanged. Both parts' criteria are fixed here.

COMMON: MACULA Greek (Nestle 1904); content lemmas (noun, verb, adj, adv), proper nouns excluded. RARE: in at most 6 of the
27 NT books. L = median content-token count of Revelation's seven church letters (74 in UNIT-CAL-01).
STATISTIC A2 (UNIT-CAL-01's A with a floor for small books): obs = rare lemma types of the window present in the candidate;
    exp = R_w * R_c / R_all (contingency expectation over the candidate set); score = (obs - exp) / sqrt(exp + 1).

PART 1 — UNIT-CAL-02. Families never examined in this programme's calibrations:
    G1  2 Thess 1:1–3:18   -> 1 Thessalonians
    G2  Titus 1:1–3:15     -> 1 Timothy or 2 Timothy
    G3  1 Tim 1:1–6:21     -> Titus or 2 Timothy
    G4  Luke's double-tradition passages without a Markan parallel -> Matthew:
        Luke 6:20–49; 7:1–10; 7:18–35; 11:1–13; 12:22–34; 17:22–37
    Windows: consecutive verses grouped until >= L content tokens (a short remainder joins the window before it), within each
    passage. Candidates: the 26 other NT books.
    PASS per family: >= 60% of its windows place an expected partner first.
    CALIBRATED: pooled >= 70% of all windows AND at least 3 of the 4 families pass.

PART 2 — E6-CH-02 (only if CALIBRATED). Each church letter whole is one window (Rev 2:1–7 … 3:14–22).
    Candidates: 21 units, one per branch where the frame names one: West Corinth (1–2 Cor), Ephesus, Philippi, Colossae,
    Galatia, Thessalonica (1–2 Thess), Rome; 1 Tim, 2 Tim, Titus, Philemon; East James, Peter (1–2 Pet), John (1–3 John),
    Jude, Hebrews; Matthew, Mark, Luke, John's Gospel, Acts.
    PREDICTION (E6, closed-canon core): Ephesus–John, Smyrna–James, Pergamum–Peter, Thyatira–Hebrews, Sardis–Jude.
    STATISTIC: the 5 x 7 matrix of A2 scores (names x churches, each computed against all 21 candidates); the prediction's
    total ranked among all 2,520 injective assignments of five names to seven churches. PASS: rank <= 126 (top 5%).
    Reported: each church's top three of the 21 units; each predicted name's rank among the 21 for its church.
"""
import csv, json, math, pathlib, collections, statistics, itertools, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)

tok = collections.defaultdict(list)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        tok[r["ref"].split()[0]].append((r["lemma"], r["ref"].split("!")[0]))
BOOKS = sorted(tok); assert len(BOOKS) == 27
df = collections.Counter()
for b in BOOKS:
    for x in {l for l, _ in tok[b]}: df[x] += 1
rare = lambda S: {x for x in S if df[x] <= 6}
def vk(ref): c, v = ref.split()[1].split(":"); return (int(c), int(v))
def span(book, lo, hi): return [x for x in tok[book] if lo <= vk(x[1]) <= hi]
CH = [("Ephesus", (2, 1), (2, 7)), ("Smyrna", (2, 8), (2, 11)), ("Pergamum", (2, 12), (2, 17)), ("Thyatira", (2, 18), (2, 29)),
      ("Sardis", (3, 1), (3, 6)), ("Philadelphia", (3, 7), (3, 13)), ("Laodicea", (3, 14), (3, 22))]
L = int(statistics.median(len(span("REV", lo, hi)) for _, lo, hi in CH))

def windows(book, lo, hi):
    byv = collections.OrderedDict()
    for x in span(book, lo, hi): byv.setdefault(vk(x[1]), []).append(x)
    out, cur, curv = [], [], []
    for v, xs in byv.items():
        cur += xs; curv.append(v)
        if len(cur) >= L: out.append((curv[0], curv[-1], cur)); cur, curv = [], []
    if cur:
        if out: a, b, c = out.pop(); out.append((a, curv[-1], c + cur))
        else: out.append((curv[0], curv[-1], cur))
    return out

def A2(wrare, cand_rare):
    Rall = sum(len(v) for v in cand_rare.values())
    return {c: (len(wrare & v) - len(wrare) * len(v) / Rall) / math.sqrt(len(wrare) * len(v) / Rall + 1) for c, v in cand_rare.items()}

out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "L": L, "part1": {}, "part2": None}
FAM = [("G1", "2TH", [((1, 1), (3, 18))], {"1TH"}), ("G2", "TIT", [((1, 1), (3, 15))], {"1TI", "2TI"}),
       ("G3", "1TI", [((1, 1), (6, 21))], {"TIT", "2TI"}),
       ("G4", "LUK", [((6, 20), (6, 49)), ((7, 1), (7, 10)), ((7, 18), (7, 35)), ((11, 1), (11, 13)), ((12, 22), (12, 34)), ((17, 22), (17, 37))], {"MAT"})]
allw = allh = 0; fam_pass = 0
for name, book, spans, exp_set in FAM:
    cr = {b: rare({l for l, _ in tok[b]}) for b in BOOKS if b != book}
    rows = []
    for lo, hi in spans:
        for a, b, seq in windows(book, lo, hi):
            s = A2(rare({l for l, _ in seq}), cr); rk = sorted(s, key=lambda c: -s[c])
            rows.append({"window": f"{book} {a[0]}:{a[1]}–{b[0]}:{b[1]}", "tokens": len(seq), "top3": [(c, round(s[c], 2)) for c in rk[:3]],
                         "hit": rk[0] in exp_set, "rank_expected": 1 + min(rk.index(e) for e in exp_set)})
    h = sum(r["hit"] for r in rows); allw += len(rows); allh += h; ok = h / len(rows) >= 0.60; fam_pass += ok
    out["part1"][name] = {"probe": book, "expected": sorted(exp_set), "windows": len(rows), "hits": h, "PASS": ok, "rows": rows}
out["pooled"] = {"windows": allw, "hits": allh, "rate": round(allh / allw, 3)}
out["CALIBRATED"] = allh / allw >= 0.70 and fam_pass >= 3
print("L =", L, "| pooled", allh, "/", allw, "| families passed", fam_pass, "| CALIBRATED:", out["CALIBRATED"])
for k, v in out["part1"].items():
    print(k, v["probe"], "->", v["expected"], f"{v['hits']}/{v['windows']}", "PASS" if v["PASS"] else "FAIL")
    for r in v["rows"]: print("    ", r["window"], r["tokens"], r["top3"], "rank", r["rank_expected"])

if out["CALIBRATED"]:
    U = {"W:Corinth": ["1CO", "2CO"], "W:Ephesus": ["EPH"], "W:Philippi": ["PHP"], "W:Colossae": ["COL"], "W:Galatia": ["GAL"],
         "W:Thessalonica": ["1TH", "2TH"], "W:Rome": ["ROM"], "1Tim": ["1TI"], "2Tim": ["2TI"], "Titus": ["TIT"], "Philemon": ["PHM"],
         "James": ["JAS"], "Peter": ["1PE", "2PE"], "John": ["1JN", "2JN", "3JN"], "Jude": ["JUD"], "Hebrews": ["HEB"],
         "Matthew": ["MAT"], "Mark": ["MRK"], "Luke": ["LUK"], "GJohn": ["JHN"], "Acts": ["ACT"]}
    ur = {u: rare({l for b in bs for l, _ in tok[b]}) for u, bs in U.items()}
    PRED = {"John": "Ephesus", "James": "Smyrna", "Peter": "Pergamum", "Hebrews": "Thyatira", "Jude": "Sardis"}
    names = list(PRED); churches = [c for c, _, _ in CH]
    S = {}; tops = {}
    for c, lo, hi in CH:
        s = A2(rare({l for l, _ in span("REV", lo, hi)}), ur); rk = sorted(s, key=lambda u: -s[u])
        tops[c] = {"top3": [(u, round(s[u], 2)) for u in rk[:3]], "ranks_of_names": {n: 1 + rk.index(n) for n in names}}
        for n in names: S[(n, c)] = s[n]
    tot = lambda asg: sum(S[(n, asg[n])] for n in names)
    vals = sorted((tot(dict(zip(names, p))) for p in itertools.permutations(churches, 5)), reverse=True)
    pv = tot(PRED); rank = sum(1 for v in vals if v >= pv - 1e-12)
    best = max((dict(zip(names, p)) for p in itertools.permutations(churches, 5)), key=tot)
    out["part2"] = {"prediction": PRED, "total": round(pv, 3), "rank_of_2520": rank, "p": round(rank / 2520, 4), "PASS": rank <= 126,
                    "best": best, "best_matches": sum(best[n] == PRED[n] for n in names), "churches": tops,
                    "matrix": {n: {c: round(S[(n, c)], 3) for c in churches} for n in names}}
    p2 = out["part2"]
    print("E6-CH-02: rank", rank, "/2520 p", p2["p"], "PASS" if p2["PASS"] else "FAIL", "| best", best, "matches", p2["best_matches"])
    for c in churches: print("   ", c, tops[c]["top3"], tops[c]["ranks_of_names"])
else:
    print("E6-CH-02 not run: instrument not calibrated.")
json.dump(out, open(H / "cal02-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
