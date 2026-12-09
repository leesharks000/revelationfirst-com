"""UNIT-CAL-03 — can the unit instrument see the given relation? Sealed before it is run (custody 5.19ar).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 15:08: "1 Timothy to 2 Timothy is a very different kind of relation, on any model, than thyatira corinth.
here is what we know: we know there is relation between the organization and composition of pauls epistles and revelations
seven, without deciding direction. this is given. so we calibrate the instruments there..we find out what the relationships
look like. if the instruments cant see that, they cant see."

THE GIVEN RELATION: the Galatians Generation (unfolding/galatians/generation.json): 149 verses of Galatians, 109 sourced in
Revelation, 389 verse edges; blind readers with the operation key recover the mapped counterpart first in 0.68–0.90 of
queries (RA-GR-01/02). Direction is not asked.

INSTRUMENT: A2 of UNIT-CAL-02, unchanged: MACULA content lemmas, proper nouns excluded; rare = in at most 6 NT books;
score (obs - exp)/sqrt(exp + 1) on the contingency expectation. Windows of L = 74 content tokens.

C1  Galatians windows (the whole letter) against the 26 other NT books: rank of Revelation.
C2  The Revelation verses the mapping names (the generation's "rev" places), grouped into windows of L tokens in
    Revelation's order, against the 26 other NT books: rank of Galatians.
SEES (per arm): Revelation (Galatians) in the top 3 for at least 50% of windows AND median rank <= 3.
Reported for comparison: the same ranks for 1 Thessalonians windows (C1) — a western letter not mapped — as a baseline.
"""
import csv, json, math, pathlib, collections, statistics, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
R = H.parents[4]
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
CH = [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))]
L = int(statistics.median(len([x for x in tok["REV"] if lo <= vk(x[1]) <= hi]) for lo, hi in CH))
def win(seq):
    byv = collections.OrderedDict()
    for x in seq: byv.setdefault(vk(x[1]), []).append(x)
    out, cur, cv = [], [], []
    for v, xs in byv.items():
        cur += xs; cv.append(v)
        if len(cur) >= L: out.append((cv[0], cv[-1], cur)); cur, cv = [], []
    if cur:
        if out: a, b, c = out.pop(); out.append((a, cv[-1], c + cur))
        else: out.append((cv[0], cv[-1], cur))
    return out
def A2(wr, cr):
    Rall = sum(len(v) for v in cr.values())
    return {c: (len(wr & v) - len(wr) * len(v) / Rall) / math.sqrt(len(wr) * len(v) / Rall + 1) for c, v in cr.items()}
def arm(book, seq, target):
    cr = {b: rare({l for l, _ in tok[b]}) for b in BOOKS if b != book}
    rows = []
    for a, b, s in win(seq):
        sc = A2(rare({l for l, _ in s}), cr); rk = sorted(sc, key=lambda c: -sc[c])
        rows.append({"window": f"{book} {a[0]}:{a[1]}–{b[0]}:{b[1]}", "rank": 1 + rk.index(target), "top3": [(c, round(sc[c], 2)) for c in rk[:3]]})
    ranks = [r["rank"] for r in rows]; top3 = sum(r <= 3 for r in ranks)
    return {"windows": len(rows), "top3": top3, "median_rank": statistics.median(ranks), "SEES": top3 / len(rows) >= 0.5 and statistics.median(ranks) <= 3, "rows": rows}
gen = json.load(open(R / "unfolding/galatians/generation.json"))
revset = set()
for v in gen["verses"]:
    for r in v.get("rev", []):
        r = r.split("–")[0].strip()
        if ":" in r:
            try: revset.add((int(r.split(":")[0]), int(r.split(":")[1].rstrip("abc"))))
            except ValueError: pass
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "L": L, "rev_verses_mapped": len(revset)}
out["C1"] = arm("GAL", tok["GAL"], "REV")
out["C2"] = arm("REV", [x for x in tok["REV"] if vk(x[1]) in revset], "GAL")
out["baseline_1TH_to_REV"] = arm("1TH", tok["1TH"], "REV")
json.dump(out, open(H / "cal03-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k in ("C1", "C2", "baseline_1TH_to_REV"):
    v = out[k]; print(k, "windows", v["windows"], "top3", v["top3"], "median rank", v["median_rank"], "SEES" if v["SEES"] else "BLIND")
    for r in v["rows"]: print("    ", r["window"], "rank", r["rank"], r["top3"])
