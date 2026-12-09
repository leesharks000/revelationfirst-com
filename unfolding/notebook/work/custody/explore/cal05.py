"""UNIT-CAL-05 — does the verse-grain instrument see a second given relation it was not tuned on? Sealed before the run
(custody 5.19at; queue 29(c)).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 15:12: "build instruments that can see it. then test them until they can see it elsewhere"; 15:18 "lets proceed".

INSTRUMENT: UNIT-CAL-04's, unchanged: MACULA content classes, proper nouns excluded; idf over all NT verses; candidates the
whole of Revelation (405 verses). PRIMARY score SENSE (Louw–Nida entries), fixed now because it had the lowest null and the
largest lift on Galatians; LEM and SUB reported.
GIVEN (not used in UNIT-CAL-04): the ledger's Matthew–Revelation relations (unfolding/notebook/work/ledger/relations.jsonl,
texts exactly Matthew and Revelation), buckets "tested" and "read"; bucket "failed" excluded (its own record says the relation
failed). Loci parsed as "c:v" or "c:v-v2" (or "c:v-c2:v2"); a relation whose loci do not parse is dropped and counted.
STATISTIC: a relation is recovered when some verse of its Matthew locus has some verse of its Revelation locus in its top 20
of 405 Revelation verses (ties against the mapping). recall@20 over relations.
NULL: Revelation loci shuffled among the relations (random derangement, seeds 0..199); the Matthew loci keep their sizes.
SEES: recall@20 (SENSE) above the null's 95th percentile AND >= 0.30.
LIMIT declared: the relations were recorded with shared "members" (words), so the lexical cue partly returns the recorder's.
"""
import csv, json, math, pathlib, collections, random, hashlib, re
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent; R = H.parents[4]
csv.field_size_limit(10**8)
V = collections.defaultdict(lambda: {"LEM": set(), "SUB": set(), "SENSE": set()})
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split(); key = (bk, cv)
        V[key]["LEM"].add(r["lemma"])
        for d in r["domain"].split(): V[key]["SUB"].add(d)
        for d in r["ln"].split(): V[key]["SENSE"].add(d)
NV = len(V); df = {k: collections.Counter() for k in ("LEM", "SUB", "SENSE")}
for v in V.values():
    for k in df:
        for x in v[k]: df[k][x] += 1
idf = {k: {x: math.log(NV / n) for x, n in df[k].items()} for k in df}
REV = sorted([k for k in V if k[0] == "REV"], key=lambda k: tuple(map(int, k[1].split(":"))))
def parse(s):
    s = s.strip(); m = re.match(r"^(\d+):(\d+)(?:-(?:(\d+):)?(\d+))?$", s)
    if not m: return None
    c, v1 = int(m.group(1)), int(m.group(2))
    if m.group(4) is None: return [(c, v1)]
    if m.group(3): return [(c, v1)] + [(int(m.group(3)), x) for x in range(1, int(m.group(4)) + 1)]
    return [(c, x) for x in range(v1, int(m.group(4)) + 1)]
rels, dropped = [], 0
for l in open(R / "unfolding/notebook/work/ledger/relations.jsonl", encoding="utf-8"):
    r = json.loads(l)
    if sorted(r["texts"]) != ["Matthew", "Revelation"] or r.get("bucket") == "failed": continue
    m, v = parse(r["loci"].get("Matthew", "")), parse(r["loci"].get("Revelation", ""))
    mq = [("MAT", f"{c}:{x}") for c, x in (m or []) if ("MAT", f"{c}:{x}") in V]
    rv = {("REV", f"{c}:{x}") for c, x in (v or [])} & set(REV)
    if not mq or not rv: dropped += 1; continue
    rels.append((r["id"], mq, rv))
cache = {k: {} for k in ("LEM", "SUB", "SENSE")}
def top_rank(k, q, tgt):
    if q not in cache[k]: cache[k][q] = {r: sum(idf[k][x] for x in V[q][k] & V[r][k]) for r in REV}
    s = cache[k][q]; return min(sum(1 for r in REV if s[r] >= s[t]) for t in tgt)
def recovered(k, mq, rv): return min(top_rank(k, q, rv) for q in mq) <= 20
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "relations": len(rels), "dropped_unparsed": dropped, "scores": {}}
for k in ("SENSE", "LEM", "SUB"):
    obs = sum(recovered(k, mq, rv) for _, mq, rv in rels) / len(rels)
    null = []
    for seed in range(200):
        rnd = random.Random(seed); idx = list(range(len(rels)))
        while True:
            rnd.shuffle(idx)
            if all(i != j for i, j in enumerate(idx)): break
        null.append(sum(recovered(k, rels[i][1], rels[j][2]) for i, j in enumerate(idx)) / len(rels))
    null.sort(); q95 = null[int(0.95 * len(null)) - 1]
    out["scores"][k] = {"recall@20": round(obs, 3), "null_mean": round(sum(null) / len(null), 3), "null_q95": round(q95, 3),
                        "SEES": obs > q95 and obs >= 0.30}
    print(k, "recall@20", round(obs, 3), "| null mean", out["scores"][k]["null_mean"], "q95", round(q95, 3), "SEES" if out["scores"][k]["SEES"] else "BLIND")
print("relations", len(rels), "dropped", dropped, "| PRIMARY (SENSE):", "SEES" if out["scores"]["SENSE"]["SEES"] else "BLIND")
json.dump(out, open(H / "cal05-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
