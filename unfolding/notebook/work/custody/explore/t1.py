"""T1 — sealed test of E6's closed-canon core against Revelation's seven churches (custody §5.19ae, queue 17/19).

Written and committed BEFORE it is run. The commit that adds this file is the seal; its sha256 is recorded in the notebook.

PREDICTION (E6, the five names inside the closed canon, 5.19ac):
    Ephesus–John, Smyrna–James, Pergamum–Peter, Thyatira–Hebrews, Sardis–Jude.
    Philadelphia and Laodicea are left to the names outside the canon (Philip, Barnabas), which are not in this test:
    there is no Greek Philip, and Barnabas's forms map to NT lemmas only in part.

UNITS (one branch per name): James = JAS; Peter = 1PE+2PE; John = 1JN+2JN+3JN; Jude = JUD; Hebrews = HEB.
CHURCHES: Rev 2:1–7, 2:8–11, 2:12–17, 2:18–29, 3:1–6, 3:7–13, 3:14–22.
TEXT: MACULA Greek (Nestle 1904). Content lemmas only: class noun, verb, adj, adv; proper nouns (type "proper") EXCLUDED
    (so place and person names cannot make a match; this costs Pergamum–Peter its Balaam and Thyatira its Jezebel).
IDF over the 27 NT books: idf(x) = ln(27 / df(x)).

SCORES, fixed before the run; no other score is reported as a result:
    S1  lexical: idf-weighted cosine of the two content-lemma sets: sum_{shared} idf^2 / sqrt(sum_A idf^2 * sum_B idf^2).
    S2  phrasal: content-lemma bigrams (consecutive content lemmas within a verse, function words dropped), kept only if
        df <= 6 NT books; score = sum_{shared} idf / sqrt(|bigrams A| * |bigrams B|).

STATISTIC: for each score, the total over the five predicted pairs, ranked among all 7*6*5*4*3 = 2520 injective
    assignments of the five names to the seven churches (rank counts every assignment scoring >= the prediction).
PASS (per score): rank <= 126 (top 5%). Reported also, not as pass/fail: the best assignment and how many predicted
    pairs it reproduces; each predicted pair's rank in its name's row (of 7) and its church's column (of 5).

DECLARED LIMITS: (1) not blind: several pairs were chosen in reading partly from shared rare words (Smyrna–James,
    Sardis–Jude, Ephesus–John), so a pass there is partly consistency; Thyatira–Hebrews was read mostly from common words
    and from Tertullian, and is the most independent pair under these scores. (2) Church letters are short (100–200 words).
    (3) Formulae shared by all seven letters add equally to every column and do not discriminate.
"""
import csv, json, math, pathlib, itertools, collections, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)

tok = collections.defaultdict(list)       # book -> [(lemma, ref)]
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk = r["ref"].split()[0]
        tok[bk].append((r["lemma"], r["ref"].split("!")[0]))
BOOKS = sorted(tok); assert len(BOOKS) == 27, len(BOOKS)

def bigrams(seq):
    out, prev = set(), None
    for lem, ref in seq:
        v = ref.split()[1]
        if prev and prev[1] == v: out.add((prev[0], lem))
        prev = (lem, v)
    return out
lem_df, bg_df = collections.Counter(), collections.Counter()
for b in BOOKS:
    for x in {l for l, _ in tok[b]}: lem_df[x] += 1
    for x in bigrams(tok[b]): bg_df[x] += 1
idf = lambda d, x: math.log(27 / d[x])

UNITS = {"James": ["JAS"], "Peter": ["1PE", "2PE"], "John": ["1JN", "2JN", "3JN"], "Jude": ["JUD"], "Hebrews": ["HEB"]}
CH = [("Ephesus", (2, 1), (2, 7)), ("Smyrna", (2, 8), (2, 11)), ("Pergamum", (2, 12), (2, 17)), ("Thyatira", (2, 18), (2, 29)),
      ("Sardis", (3, 1), (3, 6)), ("Philadelphia", (3, 7), (3, 13)), ("Laodicea", (3, 14), (3, 22))]
PRED = {"John": "Ephesus", "James": "Smyrna", "Peter": "Pergamum", "Hebrews": "Thyatira", "Jude": "Sardis"}

def vk(ref): c, v = ref.split()[1].split(":"); return (int(c), int(v))
useq = {u: [x for b in bs for x in tok[b]] for u, bs in UNITS.items()}
cseq = {c: [x for x in tok["REV"] if lo <= vk(x[1]) <= hi] for c, lo, hi in CH}

def s1(a, b):
    A, B = {l for l, _ in a}, {l for l, _ in b}
    w = lambda S: sum(idf(lem_df, x) ** 2 for x in S)
    return sum(idf(lem_df, x) ** 2 for x in A & B) / math.sqrt(w(A) * w(B))
def s2(a, b):
    A = {g for g in bigrams(a) if bg_df[g] <= 6}; B = {g for g in bigrams(b) if bg_df[g] <= 6}
    sh = A & B
    return (sum(idf(bg_df, g) for g in sh) / math.sqrt(len(A) * len(B)) if A and B else 0.0), sorted(sh)
def shared_lem(a, b):
    sh = {l for l, _ in a} & {l for l, _ in b}
    return sorted(sh, key=lambda x: -idf(lem_df, x))[:12]

names, churches = list(UNITS), [c for c, _, _ in CH]
M = {"S1": {}, "S2": {}}; EVID = {}
for u in names:
    for c in churches:
        M["S1"][(u, c)] = s1(useq[u], cseq[c])
        v, sh = s2(useq[u], cseq[c]); M["S2"][(u, c)] = v
        EVID[(u, c)] = {"S1_top_shared": shared_lem(useq[u], cseq[c]), "S2_shared_bigrams": [" ".join(g) for g in sh]}

res = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "prediction": PRED, "scores": {}}
for S in ("S1", "S2"):
    tot = lambda asg: sum(M[S][(u, asg[u])] for u in names)
    allas = [dict(zip(names, p)) for p in itertools.permutations(churches, 5)]
    vals = sorted((tot(a) for a in allas), reverse=True)
    pv = tot(PRED); rank = sum(1 for v in vals if v >= pv - 1e-12)
    best = max(allas, key=tot)
    per = {u: {"church": PRED[u],
               "rank_in_row_of_7": 1 + sum(1 for c in churches if M[S][(u, c)] > M[S][(u, PRED[u])]),
               "rank_in_column_of_5": 1 + sum(1 for n in names if M[S][(n, PRED[u])] > M[S][(u, PRED[u])])} for u in names}
    res["scores"][S] = {"prediction_total": round(pv, 5), "rank_of_2520": rank, "p": round(rank / 2520, 4), "PASS": rank <= 126,
                        "null_max": round(vals[0], 5), "null_median": round(vals[len(vals) // 2], 5),
                        "best_assignment": best, "best_matches_prediction": sum(best[u] == PRED[u] for u in names),
                        "per_pair": per,
                        "matrix": {u: {c: round(M[S][(u, c)], 5) for c in churches} for u in names}}
res["evidence"] = {f"{u}|{c}": EVID[(u, c)] for u in names for c in churches}
json.dump(res, open(H / "t1-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for S in ("S1", "S2"):
    r = res["scores"][S]
    print(S, "total", r["prediction_total"], "rank", r["rank_of_2520"], "/2520 p", r["p"], "PASS" if r["PASS"] else "FAIL",
          "| best", r["best_assignment"], "matches", r["best_matches_prediction"])
    for u in names: print("   ", u, "->", PRED[u], r["per_pair"][u])
