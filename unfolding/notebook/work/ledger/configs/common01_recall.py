"""COMMON-01, post-seal and exploratory (written after the sealed result was seen): coverage of the common ground.
For book B and threshold t: C_B = episodes entered by >= t OTHER books; obs = how many of them B enters.
Null: B's m_B episodes redrawn (salience weights, without replacement, 10,000 draws, seed 20261205), others fixed."""
import runpy, io, contextlib, json, numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    g = runpy.run_path('common01.py')
X, NB, ENT, EPIS, W, n_e = g['X'], g['NB'], g['ENT'], g['EPIS'], g['W'], g['n_e']
out = {}
for t in (3, 4, 5):
    rows = []
    for i, b in enumerate(NB):
        m = len(ENT[b])
        if m < 10: continue
        others = n_e - X[i]; common = others >= t
        obs = int(common[ENT[b]].sum()); tot = int(common.sum())
        rng = np.random.default_rng(20261205); p = W['salience (decisive)'] / W['salience (decisive)'].sum()
        D = np.array([common[rng.choice(len(EPIS), m, replace=False, p=p)].sum() for _ in range(10000)])
        rows.append(dict(book=b, m=m, common=tot, entered=obs, recall=round(obs / tot, 3), null=round(float(D.mean()), 2),
                         z=round(float((obs - D.mean()) / (D.std() or 1e-9)), 2), p_high=round(float((D >= obs).mean()), 4)))
    rows.sort(key=lambda r: -r['recall']); out[f't={t}'] = rows
    print(f'\n== common = entered by >= {t} other books')
    for r in rows: print(f"{r['book']:5} m {r['m']:4}  enters {r['entered']:3}/{r['common']:3}  recall {r['recall']:5}  null {r['null']:6}  z {r['z']:6}  p {r['p_high']}")
json.dump(out, open('common01-recall.json', 'w'), indent=1)
