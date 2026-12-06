"""Symmetric book-level count (post hoc, not sealed): roots standing in exactly two NT books ('the pairing the rest lacks', 2Z),
per book pair, against an expectation proportional to the two books' counts of roots that stand in one or two books."""
import sys; sys.argv = [sys.argv[0]]
import collections, itertools, json, numpy as np
import cfg as C
bs = collections.defaultdict(set)
for k in C.order:
    for w in C.words[k]: bs[w[0]].add(k[0])
two = collections.Counter(tuple(sorted(s, key=list(C.books).index)) for r, s in bs.items() if len(s) == 2)
# propensity: each book's number of roots in the lowest two book-counts
prop = collections.Counter(b for r, s in bs.items() if len(s) <= 2 for b in s)
B = list(C.books); tot2 = sum(two.values())
Z = sum(prop[a] * prop[b] for a, b in itertools.combinations(B, 2))
rows = []
for a, b in itertools.combinations(B, 2):
    e = tot2 * prop[a] * prop[b] / Z; o = two[(a, b)]
    rows.append(dict(pair=f'{a}-{b}', obs=o, exp=round(e, 1), ratio=round((o + .5) / (e + .5), 2)))
rows.sort(key=lambda r: -r['ratio'])
for r in rows[:15]: print(r)
re_rows = [r for r in rows if 'RE' in r['pair'].split('-')]
print('Revelation pairs by ratio:', [(r['pair'], r['obs'], r['exp'], r['ratio']) for r in sorted(re_rows, key=lambda r: -r['ratio'])[:8]])
print('rank of MT-RE among', len(rows), ':', [i for i, r in enumerate(rows) if r['pair'] == 'MT-RE'][0] + 1)
json.dump(rows, open('pairlack-nt.json', 'w'))
