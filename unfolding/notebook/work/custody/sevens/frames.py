"""FRAME-01 (exploratory; custody 5.19bl). Lee, 2026-12-09 18:27: "where they tend to match it tends of be in the opening and
closing framing strongly. i would almost back off to that as a working model until i understand the composition better".
links2 v0.3.1 S. Each Pauline letter: OPEN = its first 7 verses, CLOSE = its last 7, BODY = the rest. Revelation: the church
letters' FRAME = address and title (first verse) with refrain and promise (the verses from the refrain to the end); their BODY =
the rest; the book's own FRAME = 1:1-8 and 22:6-21. Mean link strength per verse pair, each against shuffled pairing of Paul's
verses within the letter (the frame/body labels permuted 200 times), and the 7x7 assignment from frames alone."""
import sys, pathlib, json, itertools
import numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument'))
import links2 as L
key = lambda cv: tuple(map(int, cv.split(':')))
def rv(lo, hi): return [L.jx[k] for k in L.RV if key(lo) <= key(k[1]) <= key(hi)]
CH = [('Ephesus', '2:1', '2:7', '2:7'), ('Smyrna', '2:8', '2:11', '2:11'), ('Pergamum', '2:12', '2:17', '2:17'), ('Thyatira', '2:18', '2:29', '2:26'),
      ('Sardis', '3:1', '3:6', '3:5'), ('Philadelphia', '3:7', '3:13', '3:12'), ('Laodicea', '3:14', '3:22', '3:21')]
CFR = {c: rv(a, a) + rv(p, z) for c, a, z, p in CH}; CBO = {c: [j for j in rv(a, z) if j not in CFR[c]] for c, a, z, p in CH}
BFR = rv('1:1', '1:8') + rv('22:6', '22:21')
BOOKS = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH']
rng = np.random.default_rng(0); res = {}
allfr = sum(CFR.values(), []); allbo = sum(CBO.values(), [])
for b in BOOKS:
    vs = [L.ix[k] for k in L.NT if k[0] == b]; n = len(vs)
    lab = np.array(['O'] * 7 + ['B'] * (n - 14) + ['C'] * 7)
    def stat(lab_):
        o = [vs[i] for i in range(n) if lab_[i] in 'OC']; bo = [vs[i] for i in range(n) if lab_[i] == 'B']
        return {t: float(L.S[np.ix_(o, J)].mean() / L.S[np.ix_(bo, J)].mean()) for t, J in (('church frames', allfr), ('church bodies', allbo), ('book frame', BFR))}
    obs = stat(lab); null = [stat(rng.permutation(lab)) for _ in range(200)]
    res[b] = {t: {'ratio_open_close_over_body': round(obs[t], 3), 'p': round(float(np.mean([z[t] >= obs[t] for z in null])), 3)} for t in obs}
    print(b, {t: (v['ratio_open_close_over_body'], v['p']) for t, v in res[b].items()})
U = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}
names = [c for c, *_ in CH]
def edges(b):
    vs = [L.ix[k] for k in L.NT if k[0] == b]; return vs[:7] + vs[-7:]
T = np.array([[L.S[np.ix_(sum((edges(b) for b in bks), []), CFR[c])].sum() for c in names] for u, bks in U.items()])
Lr = np.log(T / (T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()))
best = max(itertools.permutations(range(7)), key=lambda p: sum(Lr[i, p[i]] for i in range(7)))
assign = {u: names[best[i]] for i, u in enumerate(U)}
print('frames-only assignment:', assign)
for i, u in enumerate(U): print('  ', u.ljust(13), ' '.join(f'{x:6.2f}' for x in Lr[i]))
json.dump({'version': L.VERSION, 'open_close_vs_body': res, 'frames_only_assignment': assign,
           'log_obs_over_exp': {u: dict(zip(names, map(lambda z: round(float(z), 3), Lr[i]))) for i, u in enumerate(U)}},
          open(H / 'frames-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
