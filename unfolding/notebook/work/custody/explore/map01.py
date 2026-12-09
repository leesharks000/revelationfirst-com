"""MAP-CAL-01 — can Revelation's seven letters be mapped reliably against Revelation's own structure and verses? Sealed before
the run (custody 5.19aw).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:17: "what we should first is find out if we can reliably map revelation's seven epistles as against its
own internal structure and verses. conditional prediction: if that holds, the promise related paul letter will have a strong
relationship to the related revelation letters mapping".

THE CONDITIONAL PREDICTION, recorded here before any Pauline letter is run against any map: IF the seven letters' maps are
reliable (this file's PASS), THEN a Pauline letter whose promise verses fit a church's promise (queue 32, PART-CAL-01's sets)
will relate strongly to that church's whole map. That second part is sealed and run separately, only after this one passes.

INSTRUMENT unchanged (SENSE, Louw–Nida entries; MACULA content classes; proper nouns excluded; idf over all NT verses).
For a verse, its top 20 Revelation verses OUTSIDE 2:1–3:22 (365 candidates).
VERSES MAPPED: every verse of the seven letters except the four refrains standing alone (2:29, 3:6, 3:13, 3:22), identical in
all seven; 2:7, 2:11, 2:17 carry refrain and promise together and are kept.
EACH CHURCH'S MAP: the hits (with multiplicity) of its verses. LEAVE ONE OUT: a verse is scored against its own church's map
built without it, and against the other six maps whole.
GRAINS: VERSE (the hit itself) and SECTION (the hit binned into Revelation's sections, fixed here: 1:1–1:20 · 4:1–5:14 ·
6:1–8:5 seals · 8:6–11:19 trumpets · 12:1–14:20 · 15:1–16:21 bowls · 17:1–19:10 Babylon · 19:11–20:15 · 21:1–22:5 ·
22:6–22:21).
SCORE of verse v against map M: sum over v's 20 hits of M's share at that hit (count in M / total of M), at the grain.
ASSIGNMENT: v goes to the map with the highest score (ties: to no church, counted as a miss).
STATISTIC: accuracy = share of mapped verses assigned to their own church.
NULL: church labels shuffled among the mapped verses (counts per church kept), the whole leave-one-out procedure redone;
1,000 shuffles, seeds 0..999.
PASS (primary, SECTION): accuracy above the null's 95th percentile. VERSE reported with its own null.
"""
import csv, json, math, pathlib, collections, random, hashlib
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
SECT = [((1, 1), (1, 20)), ((4, 1), (5, 14)), ((6, 1), (8, 5)), ((8, 6), (11, 19)), ((12, 1), (14, 20)), ((15, 1), (16, 21)),
        ((17, 1), (19, 10)), ((19, 11), (20, 15)), ((21, 1), (22, 5)), ((22, 6), (22, 21))]
def sect(cv):
    for i, (lo, hi) in enumerate(SECT):
        if lo <= key(cv) <= hi: return i
    raise ValueError(cv)
def top(cv):
    s = {o: sum(idf[x] for x in V[("REV", cv)] & V[("REV", o)]) for o in OUT}
    return sorted(OUT, key=lambda o: (-s[o], key(o)))[:20]
CH = {"Ephesus": ((2, 1), (2, 7)), "Smyrna": ((2, 8), (2, 11)), "Pergamum": ((2, 12), (2, 17)), "Thyatira": ((2, 18), (2, 29)),
      "Sardis": ((3, 1), (3, 6)), "Philadelphia": ((3, 7), (3, 13)), "Laodicea": ((3, 14), (3, 22))}
REFR = {"2:29", "3:6", "3:13", "3:22"}
names = list(CH)
items = [(cv, c) for c, (lo, hi) in CH.items() for cv in REV if lo <= key(cv) <= hi and cv not in REFR]
HITS = {cv: top(cv) for cv, _ in items}
def run(labels, grain):
    g = (lambda o: o) if grain == "VERSE" else sect
    maps = {c: collections.Counter() for c in names}
    for (cv, _), c in zip(items, labels):
        for o in HITS[cv]: maps[c][g(o)] += 1
    ok = 0
    for (cv, _), c in zip(items, labels):
        own = maps[c].copy()
        for o in HITS[cv]: own[g(o)] -= 1
        sc = {}
        for d in names:
            M = own if d == c else maps[d]; tot = sum(M.values())
            sc[d] = sum(M[g(o)] / tot for o in HITS[cv]) if tot else 0.0
        b = max(sc.values()); winners = [d for d in names if sc[d] == b]
        ok += (winners == [c])
    return ok / len(items)
labels = [c for _, c in items]
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "verses_mapped": len(items), "grains": {}}
for grain in ("SECTION", "VERSE"):
    acc = run(labels, grain); null = []
    for seed in range(1000):
        lab = labels[:]; random.Random(seed).shuffle(lab); null.append(run(lab, grain))
    null.sort(); q95 = null[949]
    out["grains"][grain] = {"accuracy": round(acc, 3), "null_mean": round(sum(null) / len(null), 3), "null_q95": round(q95, 3),
                            "p": round(sum(1 for x in null if x >= acc) / len(null), 4), "PASS": acc > q95}
    print(grain, "accuracy", round(acc, 3), "| null mean", out["grains"][grain]["null_mean"], "q95", round(q95, 3), "p", out["grains"][grain]["p"],
          "PASS" if acc > q95 else "FAIL")
out["PASS"] = out["grains"]["SECTION"]["PASS"]
json.dump(out, open(H / "map01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("verses mapped", len(items), "| PRIMARY (SECTION):", "PASS" if out["PASS"] else "FAIL")
