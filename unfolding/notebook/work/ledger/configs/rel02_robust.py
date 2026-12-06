"""REL-02 robustness (post hoc, not sealed): (a) proper names cannot carry the rarity condition; (b) matches collapsed to
distinct relations (type + kept roots), so one formula matched forty times counts once. Same null, same seed."""
import sys; sys.argv = [sys.argv[0]]
import json, random, collections, itertools
import rel02 as M, rel
PROPER = {rel.ROOT.get(rel.norm(r['lemma']), rel.norm(r['lemma'])) for r in M.rows if r['type'] == 'proper'}
M.rare = lambda x: x is not None and x not in PROPER and M.dfr.get(x, 10**9) <= M.RAREMAX
def sig(t, w): return (t,) + tuple(x for x in w if x not in ('pt', 'ag', 'v'))
def run(F):
    I = {b: M.index(F[b]) for b in M.BOOKS}; D = collections.defaultdict(set)
    for X, Y in itertools.combinations(M.BOOKS, 2):
        for t, i, j, w in M.matches(F[X], F[Y], I[Y]): D[(X, Y)].add(sig(t, w))
    return D
obs = run(M.FR); rng = random.Random(M.SEED); nul = collections.Counter()
for s in range(M.NULLS):
    F = {b: M.shuffled(M.FR[b], rng) for b in M.BOOKS}
    for k, v in run(F).items():
        for x in v: nul[(k, x[0])] += 1 / M.NULLS
    print('null', s, flush=True)
per = collections.defaultdict(lambda: [0, 0.0]); pairs = []
for (X, Y), v in obs.items():
    pass
types = ('KEEP', 'EXCHANGE', 'TURN', 'INVERT')
for X, Y in itertools.combinations(M.BOOKS, 2):
    o = collections.Counter(x[0] for x in obs.get((X, Y), ()))
    row = dict(pair=f'{X}-{Y}', **{t: o[t] for t in types}, **{t + '_exp': round(nul[((X, Y), t)], 2) for t in types})
    pairs.append(row)
    if {X, Y} <= {'MT', 'MR', 'LU', 'JOH'}: continue
    for b in (X, Y):
        per[b][0] += o['EXCHANGE'] + o['TURN']; per[b][1] += nul[((X, Y), 'EXCHANGE')] + nul[((X, Y), 'TURN')]
rank = sorted(((round(o / e, 2), b, o, round(e, 1)) for b, (o, e) in per.items() if e > 10), reverse=True)
by = {p['pair']: p for p in pairs}
json.dump(dict(per_book=rank, pairs=pairs), open('rel02-robust.json', 'w'), ensure_ascii=False, indent=0)
print('per book, distinct EXCHANGE+TURN relations, no proper names, Gospel-Gospel pairs excluded:', rank)
for k in ('MT-MR', 'MT-LU', 'EPH-COL', 'MT-RE', 'JOH-RE', 'LU-RE', 'MR-RE', 'GA-RE'):
    print(k, {t: (by[k][t], by[k][t + '_exp']) for t in types})
