"""SEV-01 — the churches as the first of the book's sevens, by a second instrument. Sealed before the run (custody 5.19az;
queue 34(a)).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:31: "do the churches not map onto the seven seals? find one thread and pull"; 16:35: "lets proceed".

WHY A SECOND INSTRUMENT: the look at 5.19ay (verse grain, SENSE, unsealed) put the straight pairing of churches with seals at
rank 104 of 5,040, trumpets 346, bowls 607. This test uses a different instrument that did not make that look.

INSTRUMENT: shared RARE LEMMAS. MACULA Greek (Nestle 1904), content classes (noun, verb, adj, adv), proper nouns excluded;
a lemma is rare when it occurs in at most 3 of the 27 NT books. S[i][j] = number of rare lemma types the i-th church letter
and the j-th unit of a seven both contain.
CHURCH LETTERS: 2:1–7, 2:8–11, 2:12–17, 2:18–29, 3:1–6, 3:7–13, 3:14–22, whole.
UNITS, fixed here:
    seals    6:1–2 · 6:3–4 · 6:5–6 · 6:7–8 · 6:9–11 · 6:12–7:17 · 8:1–5
    trumpets 8:7 · 8:8–9 · 8:10–11 · 8:12–13 · 9:1–12 · 9:13–11:14 · 11:15–19
    bowls    16:2 · 16:3 · 16:4–7 · 16:8–9 · 16:10–11 · 16:12–16 · 16:17–21
STATISTIC: the diagonal sum (first with first … seventh with seventh), ranked among all 5,040 pairings (rank counts every
pairing scoring >= the diagonal; row and column totals cancel in every pairing). p = rank / 5,040.
COMBINED: Fisher over the three sevens, chi-square with 6 degrees of freedom.
PASS: combined p < 0.05. Each seven's p and the pairs that carry it reported.
"""
import csv, json, math, pathlib, collections, itertools, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)
key = lambda cv: tuple(map(int, cv.split(":")))
lem = collections.defaultdict(set); books = collections.defaultdict(set)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split()
        books[r["lemma"]].add(bk)
        if bk == "REV": lem[cv].add(r["lemma"])
rare = {l for l, b in books.items() if len(b) <= 3}
def span(lo, hi): return set().union(*[lem[cv] for cv in lem if lo <= key(cv) <= hi]) & rare
CH = [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))]
SEV = {"seals": [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
       "trumpets": [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
       "bowls": [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
chs = [span(*c) for c in CH]
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "sevens": {}}
ps = []
for name, units in SEV.items():
    us = [span(*u) for u in units]
    S = [[len(chs[i] & us[j]) for j in range(7)] for i in range(7)]
    diag = sum(S[i][i] for i in range(7))
    vals = [sum(S[i][p[i]] for i in range(7)) for p in itertools.permutations(range(7))]
    rank = sum(1 for v in vals if v >= diag); p = rank / len(vals); ps.append(p)
    out["sevens"][name] = {"matrix": S, "diagonal": diag, "rank_of_5040": rank, "p": round(p, 4),
                           "diagonal_shared": {f"{i+1}": sorted(chs[i] & us[i]) for i in range(7)}}
    print(f"{name}: diagonal {diag}, rank {rank}/5040, p {p:.4f}")
    for i in range(7): print("   ", S[i], "| diag:", sorted(chs[i] & us[i]))
x = -2 * sum(math.log(p) for p in ps)
pc = math.exp(-x / 2) * sum((x / 2) ** i / math.factorial(i) for i in range(3))
out["fisher_chi2"] = round(x, 3); out["combined_p"] = round(pc, 4); out["PASS"] = pc < 0.05
json.dump(out, open(H / "sev01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("Fisher chi2", round(x, 3), "combined p", round(pc, 4), "PASS" if pc < 0.05 else "FAIL")
