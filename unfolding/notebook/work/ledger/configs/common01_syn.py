"""COMMON-01, post-seal and exploratory: the sealed statistic (salience weights) with Matthew, Mark and Luke merged into one taker (SYN),
so that a Synoptic parallel counts once."""
import runpy, io, contextlib, json, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('common01.py')
X0, NB0, EPIS, W = g['X'], g['NB'], g['EPIS'], g['W']
syn = [NB0.index(b) for b in ('MT', 'MR', 'LU')]
NB = ['SYN'] + [b for b in NB0 if b not in ('MT', 'MR', 'LU')]
X = np.vstack([X0[syn].max(0)] + [X0[NB0.index(b)] for b in NB[1:]])
n_e = X.sum(0); p = W['salience (decisive)'] / W['salience (decisive)'].sum(); rows = []
for i, b in enumerate(NB):
    E = np.flatnonzero(X[i]); m = len(E)
    if m < 10: continue
    others = n_e - X[i]; H = float(others[E].mean()); rng = np.random.default_rng(20261205)
    D = np.array([others[rng.choice(len(EPIS), m, replace=False, p=p)].mean() for _ in range(10000)])
    rows.append(dict(book=b, m=m, H=round(H, 3), null=round(float(D.mean()), 3), z=round(float((H - D.mean()) / D.std()), 2), p_high=round(float((D >= H).mean()), 4)))
rows.sort(key=lambda r: -r['z'])
for r in rows: print(f"{r['book']:5} m {r['m']:4}  H {r['H']:6}  null {r['null']:6}  z {r['z']:6}  p {r['p_high']}")
json.dump(rows, open('common01-syn.json', 'w'), indent=1)
