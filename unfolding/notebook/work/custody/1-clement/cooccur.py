#!/usr/bin/env python3
"""Second instrument: for each 1 Clement unit x Revelation verse, the content stems they share, weighted by rarity
(document frequency across NT + LXX verses). Pairs with >=3 shared stems or >=2 rare ones (df<=60) are listed, ranked by summed idf.
Then each such pair is checked: does any single LXX or non-Revelation NT verse share as many of those stems with the 1 Clement unit?"""
import math, json, collections
exec(open("contacts.py").read().split("def grams")[0])  # reuse loaders and stems
C = clem_units(); NT = nt_units(); LXX = lxx_units()
REV = [(r, t) for r, t in NT if r.startswith("Rev ")]; OTHER = [(r, t) for r, t in NT if not r.startswith("Rev ")]
DOCS = [set(stems(t)) for _, t in NT + LXX]
df = collections.Counter(s for d in DOCS for s in d); N = len(DOCS)
idf = lambda s: math.log(N / (1 + df[s]))
REVS = [(r, set(stems(t))) for r, t in REV]
OTH = [(r, set(stems(t))) for r, t in OTHER + LXX]
inv = collections.defaultdict(list)
for i, (r, s) in enumerate(OTH):
    for x in s: inv[x].append(i)
out = []
for ref, raw, clean in C:
    cs = set(stems(clean))
    for rr, rs in REVS:
        sh = cs & rs
        rare = [x for x in sh if df[x] <= 60]
        if len(sh) >= 4 or len(rare) >= 2:
            score = sum(idf(x) for x in sh)
            # best competitor: a non-Rev verse sharing the most of these stems with the Clement unit
            cnt = collections.Counter(i for x in sh for i in inv.get(x, ()))
            best = cnt.most_common(1)
            bref, bn = (OTH[best[0][0]][0], best[0][1]) if best else ("", 0)
            out.append({"clem": ref, "rev": rr, "shared": sorted(sh), "rare": sorted(rare), "score": round(score, 1), "best_other": bref, "best_other_n": bn})
out.sort(key=lambda h: -h["score"])
json.dump(out, open("cooccur.json", "w"), ensure_ascii=False, indent=0)
with open("cooccur.txt", "w", encoding="utf-8") as F:
    for h in out[:150]:
        F.write(f'{h["score"]:5} {h["clem"]:<13} {h["rev"]:<10} shared {len(h["shared"])} rare {" ".join(h["rare"])} | all {" ".join(h["shared"])} | best other {h["best_other"]} ({h["best_other_n"]})\n')
print(len(out))
