"""REV-01 follow-up (post hoc, not sealed): the Matthew–Revelation relations read collectively.
(1) order: rank correlation of the relations' positions in the two books against a permutation null;
(2) exclusivity: in how many NT books the relation's rarest shared root stands, against all MT–RE verse pairs sharing a rare root."""
import sys; sys.argv = [sys.argv[0]]
import json, random, collections, numpy as np
import rev01 as R, cfg as C
T = [t for t in R.TARGETS if t['grp'] == 'MR']
pos = {}
for b in ('MT', 'RE'):
    for p, k in enumerate(C.books[b]): pos[R.G[k]] = p
pairs = []
for t in T:
    ks = t['keys']; x = ks // R.N; y = ks % R.N
    # orient: x in MT, y in RE (MT precedes RE in canonical order)
    pairs.append((np.median([pos[v] for v in x]), np.median([pos[v] for v in y])))
a = np.array(pairs)
def spear(u, v):
    ru = np.argsort(np.argsort(u)); rv = np.argsort(np.argsort(v)); return float(np.corrcoef(ru, rv)[0, 1])
rho = spear(a[:, 0], a[:, 1]); rng = np.random.default_rng(20261205)
null = [spear(a[:, 0], rng.permutation(a[:, 1])) for _ in range(10000)]
print('MR relations', len(a), 'spearman', round(rho, 3), 'perm p (two-sided)', np.mean(np.abs(null) >= abs(rho)))
# exclusivity
bookset = collections.defaultdict(set)
for g, k in enumerate(C.order):
    for r in R.vroots[g]: bookset[r].add(k[0])
def shared(gx, gy): return {r for r in R.vroots[gx] & R.vroots[gy] if C.df[r] <= 200}
ex_t = []
for t in T:
    ks = t['keys']; best = None
    for key in ks:
        s = shared(key // R.N, key % R.N)
        if s:
            m = min(len(bookset[r]) for r in s); best = m if best is None else min(best, m)
    if best is not None: ex_t.append(best)
ex_all = []
MT = [R.G[k] for k in C.books['MT']]; RE = [R.G[k] for k in C.books['RE']]
for gx in MT:
    for gy in RE:
        s = shared(gx, gy)
        if s: ex_all.append(min(len(bookset[r]) for r in s))
c_t = collections.Counter(ex_t); c_a = collections.Counter(ex_all)
print('ledger MR: books holding the rarest shared root', sorted(c_t.items())[:8], 'n', len(ex_t))
print('all MT-RE verse pairs sharing a rare root', sorted(c_a.items())[:8], 'n', len(ex_all))
print('share in exactly 2 books: ledger', round(c_t[2] / len(ex_t), 3), 'all pairs', round(c_a[2] / len(ex_all), 3))
json.dump(dict(n=len(a), spearman=rho, perm_p=float(np.mean(np.abs(null) >= abs(rho))), excl_ledger=dict(c_t), excl_all=dict(c_a)),
          open('rev01-collective.json', 'w'))
