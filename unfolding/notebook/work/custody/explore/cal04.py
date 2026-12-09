"""UNIT-CAL-04 — an instrument at the grain of sense, calibrated on the given relation. Sealed before it is run (custody 5.19ar).

Written and committed BEFORE the run; the commit is the seal.
Why: UNIT-CAL-03 found the unit instrument blind to the given relation (Galatians–Revelation: median rank 20 of 26 both
ways, no better than unmapped 1 Thessalonians). The generation's own record says why: its operations (TURN 34, INVERT 33,
WORDS 27, TRANSFER 17, POSITION 16, INTERIORIZE 16 …) change the words, and lexical retention held at 13 of 109 sourced
verses (DESIGN-ANC part B). And (Lee, 15:10): "we already know its not a straight mapping and that compositional material
does not respect the boindary of the revelation epistle." So the candidates are the whole of Revelation, and the grain is
sense (Louw–Nida), which keeps a meaning across a change of word.

GIVEN: unfolding/galatians/generation.json, the sourced Galatians verses and their Revelation places ("rev"; ranges expanded).
TEXT: MACULA Greek (Nestle 1904); content classes noun, verb, adj, adv; proper nouns excluded.
SCORES (each Galatians verse against every Revelation verse; idf over all NT verses for that code):
    LEM    shared lemmas, idf-weighted (the lexical baseline)
    SUB    shared Louw–Nida subdomains (MACULA "domain", e.g. 053009), idf-weighted
    SENSE  shared Louw–Nida entries (MACULA "ln", e.g. 53.74; several codes split on spaces), idf-weighted
STATISTIC: for each sourced verse, the best rank of any of its mapped Revelation verses among all Revelation verses (ties
    broken against the mapping: a mapped verse tied with others takes the worst of the tied ranks). recall@20 = share of
    sourced verses with a mapped verse in the top 20. MRR reported.
NULL: the mapping shuffled: each sourced verse given another sourced verse's Revelation places (random derangement,
    seed 0..199), 200 shuffles.
SEES (per score): observed recall@20 above the 95th percentile of its shuffle null AND observed recall@20 >= 0.30.
"""
import csv, json, math, pathlib, collections, random, hashlib, re
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent; R = H.parents[4]
csv.field_size_limit(10**8)
V = collections.defaultdict(lambda: {"LEM": set(), "SUB": set(), "SENSE": set()})
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split()
        key = (bk, cv); V[key]["LEM"].add(r["lemma"])
        for d in r["domain"].split(): V[key]["SUB"].add(d)
        for d in r["ln"].split(): V[key]["SENSE"].add(d)
NV = len(V); df = {k: collections.Counter() for k in ("LEM", "SUB", "SENSE")}
for v in V.values():
    for k in df:
        for x in v[k]: df[k][x] += 1
idf = {k: {x: math.log(NV / n) for x, n in df[k].items()} for k in df}
REV = sorted([k for k in V if k[0] == "REV"], key=lambda k: tuple(map(int, k[1].split(":"))))
gen = json.load(open(R / "unfolding/galatians/generation.json"))
def expand(s):
    s = s.strip().replace("—", "–")
    m = re.match(r"^(\d+):(\d+)[a-c]?(?:–(?:(\d+):)?(\d+)[a-c]?)?$", s)
    if not m: return []
    c, v1, c2, v2 = int(m.group(1)), int(m.group(2)), m.group(3), m.group(4)
    if v2 is None: return [f"{c}:{v1}"]
    if c2: return [f"{c}:{v1}"] + [f"{int(c2)}:{x}" for x in range(1, int(v2) + 1)]
    return [f"{c}:{x}" for x in range(v1, int(v2) + 1)]
edges = {}
for v in gen["verses"]:
    if v.get("standing") != "sourced": continue
    g = ("GAL", v["ref"].split("–")[0])
    tgt = {("REV", x) for r in v.get("rev", []) for x in expand(r)} & set(REV)
    if g in V and tgt: edges[g] = tgt
def score(k, g, r): return sum(idf[k][x] for x in V[g][k] & V[r][k])
def best_rank(k, g, tgt, cache):
    if g not in cache: cache[g] = {r: score(k, g, r) for r in REV}
    s = cache[g]; best = None
    for t in tgt:
        rank = sum(1 for r in REV if s[r] > s[t]) + sum(1 for r in REV if s[r] == s[t])  # ties against the mapping
        best = rank if best is None else min(best, rank)
    return best
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "sourced_with_edges": len(edges),
       "rev_verses": len(REV), "scores": {}}
gs = sorted(edges)
for k in ("LEM", "SUB", "SENSE"):
    cache = {}
    ranks = {g: best_rank(k, g, edges[g], cache) for g in gs}
    rec = sum(r <= 20 for r in ranks.values()) / len(gs); mrr = sum(1 / r for r in ranks.values()) / len(gs)
    null = []
    for seed in range(200):
        rnd = random.Random(seed); perm = gs[:]
        while True:
            rnd.shuffle(perm)
            if all(a != b for a, b in zip(gs, perm)): break
        null.append(sum(best_rank(k, g, edges[p], cache) <= 20 for g, p in zip(gs, perm)) / len(gs))
    null.sort(); q95 = null[int(0.95 * len(null)) - 1]
    out["scores"][k] = {"recall@20": round(rec, 3), "MRR": round(mrr, 3), "null_mean": round(sum(null) / len(null), 3),
                        "null_q95": round(q95, 3), "SEES": rec > q95 and rec >= 0.30,
                        "ranks": {g[1]: ranks[g] for g in gs}}
    print(k, "recall@20", round(rec, 3), "MRR", round(mrr, 3), "| null mean", out["scores"][k]["null_mean"], "q95", round(q95, 3),
          "SEES" if out["scores"][k]["SEES"] else "BLIND")
print("sourced verses with edges:", len(edges), "| Revelation verses:", len(REV))
json.dump(out, open(H / "cal04-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
