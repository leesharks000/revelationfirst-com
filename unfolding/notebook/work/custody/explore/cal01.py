"""UNIT-CAL-01 — calibration of a unit-level relational instrument, sealed before it is run (custody 5.19ap).

Written and committed BEFORE the run; the commit is the seal. Nothing here tests the frame: it asks whether an instrument
can find, at the size of a church letter, relations that are already known. Only an instrument that passes is used on the
churches (E6-CH-02, to be sealed after this result, with this file's statistic unchanged).

Why (from the methods record): E6-CH-01 (custody 5.19an) failed with its rows dominated by its columns; MAP-TS-03 calibrated
only when the expectation became the contingency expectation (row total x column total / grand total) scored by Pearson
residual, which compares a pair with each text's general rate; REV-01 found the relation "lives in single words".

TEXT: MACULA Greek (Nestle 1904); content lemmas (noun, verb, adj, adv), proper nouns excluded, as in E6-CH-01.
RARE: a lemma in at most 6 of the 27 NT books.
PROBE WINDOWS: consecutive verses of a probe passage, grouped until the window holds at least L content tokens, where L is
    the median content-token count of Revelation's seven church letters (computed below); a short final remainder joins the
    window before it.
CANDIDATES: the 26 other NT books (the probe's own book excluded).
STATISTIC (primary, A): for window w and candidate b, obs = number of rare lemma types of w present in b;
    exp = R_w * R_b / R_all, where R_w = rare types of w, R_b = rare types of b, R_all = sum of R_b over the candidates;
    score = (obs - exp) / sqrt(exp). Rank candidates by score.
DIAGNOSTIC (reported, not a pass criterion): E6-CH-01's S1 (idf-weighted cosine of content-lemma sets) on the same windows.

KNOWN RELATIONS (families), each window's expected partner fixed here:
    F1  2 Pet 2:1–3:3            -> Jude
    F2  Jude 1:3–1:19            -> 2 Peter
    F3  Col 3:5–4:9              -> Ephesians      (the household code and the sending of Tychicus)
    F4  Eph 5:15–6:22            -> Colossians
    F5  Mark 1:1–3:35            -> Matthew or Luke (either counts)
PASS (per family): at least 70% of its windows rank the expected partner first.
CALIBRATED: F1–F4 all pass. F5 is reported as a check of scale. If not calibrated, the instrument is not used on the churches.
"""
import csv, json, math, pathlib, collections, statistics, hashlib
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
idf = lambda x: math.log(27 / df[x])
rare = lambda S: {x for x in S if df[x] <= 6}
bookset = {b: {l for l, _ in tok[b]} for b in BOOKS}
bookrare = {b: rare(bookset[b]) for b in BOOKS}

def vk(ref): c, v = ref.split()[1].split(":"); return (int(c), int(v))
def span(book, lo, hi): return [x for x in tok[book] if lo <= vk(x[1]) <= hi]
CH = [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))]
L = int(statistics.median(len(span("REV", lo, hi)) for lo, hi in CH))

def windows(book, lo, hi):
    seq = span(book, lo, hi); byv = collections.OrderedDict()
    for x in seq: byv.setdefault(vk(x[1]), []).append(x)
    out, cur, curv = [], [], []
    for v, xs in byv.items():
        cur += xs; curv.append(v)
        if len(cur) >= L: out.append((curv[0], curv[-1], cur)); cur, curv = [], []
    if cur:
        if out: a, b, c = out.pop(); out.append((a, curv[-1], c + cur))
        else: out.append((curv[0], curv[-1], cur))
    return out

def scoreA(wset, cands):
    Rw = rare(wset); Rall = sum(len(bookrare[b]) for b in cands)
    res = {}
    for b in cands:
        obs = len(Rw & bookrare[b]); exp = len(Rw) * len(bookrare[b]) / Rall
        res[b] = (obs - exp) / math.sqrt(exp) if exp else 0.0
    return res
def scoreS1(wset, cands):
    w = lambda S: sum(idf(x) ** 2 for x in S)
    return {b: sum(idf(x) ** 2 for x in wset & bookset[b]) / math.sqrt(w(wset) * w(bookset[b])) for b in cands}

FAM = [("F1", "2PE", (2, 1), (3, 3), {"JUD"}), ("F2", "JUD", (1, 3), (1, 19), {"2PE"}),
       ("F3", "COL", (3, 5), (4, 9), {"EPH"}), ("F4", "EPH", (5, 15), (6, 22), {"COL"}),
       ("F5", "MRK", (1, 1), (3, 35), {"MAT", "LUK"})]
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "L_median_church_tokens": L, "families": {}}
for name, book, lo, hi, exp_set in FAM:
    cands = [b for b in BOOKS if b != book]
    rows = []
    for a, b, seq in windows(book, lo, hi):
        ws = {l for l, _ in seq}
        A = scoreA(ws, cands); S = scoreS1(ws, cands)
        rA = sorted(cands, key=lambda c: -A[c]); rS = sorted(cands, key=lambda c: -S[c])
        rows.append({"window": f"{book} {a[0]}:{a[1]}–{b[0]}:{b[1]}", "tokens": len(seq), "rare_types": len(rare(ws)),
                     "A_top3": [(c, round(A[c], 2)) for c in rA[:3]], "A_first_is_expected": rA[0] in exp_set,
                     "A_rank_expected": 1 + min(rA.index(e) for e in exp_set),
                     "S1_top3": [c for c in rS[:3]], "S1_first_is_expected": rS[0] in exp_set})
    hitA = sum(r["A_first_is_expected"] for r in rows); hitS = sum(r["S1_first_is_expected"] for r in rows)
    out["families"][name] = {"probe": f"{book} {lo}–{hi}", "expected": sorted(exp_set), "windows": len(rows),
                             "A_hits": hitA, "A_rate": round(hitA / len(rows), 3), "PASS_A": hitA / len(rows) >= 0.70,
                             "S1_hits_diagnostic": hitS, "rows": rows}
out["CALIBRATED"] = all(out["families"][f]["PASS_A"] for f in ("F1", "F2", "F3", "F4"))
json.dump(out, open(H / "cal01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("L =", L, "| CALIBRATED:", out["CALIBRATED"])
for f, v in out["families"].items():
    print(f, v["probe"], "->", v["expected"], f"A {v['A_hits']}/{v['windows']}", "PASS" if v["PASS_A"] else "FAIL",
          f"| S1 {v['S1_hits_diagnostic']}/{v['windows']}")
    for r in v["rows"]: print("    ", r["window"], r["tokens"], r["A_top3"], "rank", r["A_rank_expected"])
