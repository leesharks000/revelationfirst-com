"""CONSTRAIN-01 (exploratory; custody 5.19bn). Lee, 2026-12-09 18:53: "so the catholic epistles do tend to match the seven... and
are more constrained to it. pauls sometimes match their frame but blend all of them, and more of the book". Three measures per unit,
links2 v0.3.1 S (FULL view, NT only): (1) SEVEN SHARE: the share of the unit's link mass that falls in the seven letters (2:1-3:22),
divided by the same share for all NT units together; (2) FOCUS among the seven: KL divergence of the unit's distribution over the
seven letters from the all-NT distribution (higher = more concentrated on particular churches); (3) SPREAD over the book: entropy of
the unit's mass over Revelation's 22 chapters, relative to the all-NT distribution (KL; lower KL = closer to the book's whole spread).
Each unit's verses resampled 200 times for intervals. Groups compared by a permutation of the unit labels (Paul's seven against the
catholic seven; and with Hebrews)."""
import sys, pathlib, json, itertools
import numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument'))
import links2 as L
key = lambda cv: tuple(map(int, cv.split(':')))
S = L.S; rng = np.random.default_rng(3)
CH = [('2:1', '2:7'), ('2:8', '2:11'), ('2:12', '2:17'), ('2:18', '2:29'), ('3:1', '3:6'), ('3:7', '3:13'), ('3:14', '3:22')]
cols7 = [[L.jx[y] for y in L.RV if key(a) <= key(y[1]) <= key(b)] for a, b in CH]; all7 = sum(cols7, [])
chap = np.array([key(y[1])[0] - 1 for y in L.RV])
NTrows = [L.ix[k] for k in L.NT if k[0] != 'REV']
def prof(rows):
    m = S[rows].sum(0); tot = m.sum()
    seven = m[all7].sum() / tot
    p7 = np.array([m[c].sum() for c in cols7]); p7 = p7 / p7.sum()
    pc = np.bincount(chap, weights=m, minlength=22); pc = pc / pc.sum()
    return seven, p7, pc
s0, p70, pc0 = prof(NTrows)
kl = lambda p, q: float(np.sum(p * np.log((p + 1e-12) / (q + 1e-12))))
U = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM'],
     'James': ['JAS'], '1 Peter': ['1PE'], '2 Peter': ['2PE'], '1 John': ['1JN'], '2 John': ['2JN'], '3 John': ['3JN'], 'Jude': ['JUD'], 'Hebrews': ['HEB']}
res = {}
for u, bks in U.items():
    rows = [L.ix[k] for k in L.NT if k[0] in bks]
    def m(rs):
        s, p7, pc = prof(rs); return s / s0, kl(p7, p70), kl(pc, pc0)
    obs = m(rows); boot = np.array([m(list(rng.choice(rows, len(rows)))) for _ in range(200)])
    res[u] = {k: {'value': round(obs[i], 3), 'ci90': [round(float(np.percentile(boot[:, i], 5)), 3), round(float(np.percentile(boot[:, i], 95)), 3)]}
              for i, k in enumerate(('seven_share_ratio', 'focus_KL', 'book_spread_KL'))}
    res[u]['verses'] = len(rows)
    print(f"{u:12} n={len(rows):4} seven {obs[0]:.2f} [{res[u]['seven_share_ratio']['ci90'][0]:.2f},{res[u]['seven_share_ratio']['ci90'][1]:.2f}]  focus {obs[1]:.3f} [{res[u]['focus_KL']['ci90'][0]:.3f},{res[u]['focus_KL']['ci90'][1]:.3f}]  spread {obs[2]:.3f}")
PAUL = ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome']; CATH = ['James', '1 Peter', '2 Peter', '1 John', '2 John', '3 John', 'Jude']
cmp = {}
for lab, east in (('catholic seven', CATH), ('catholic seven + Hebrews', CATH + ['Hebrews'])):
    for k in ('seven_share_ratio', 'focus_KL', 'book_spread_KL'):
        v = {u: res[u][k]['value'] for u in PAUL + east}
        d = np.mean([v[u] for u in east]) - np.mean([v[u] for u in PAUL])
        allu = PAUL + east; null = []
        for _ in range(5000):
            perm = rng.permutation(allu); null.append(np.mean([v[u] for u in perm[len(PAUL):]]) - np.mean([v[u] for u in perm[:len(PAUL)]]))
        cmp[f'{lab}|{k}'] = {'east_minus_paul': round(float(d), 3), 'p_one_sided': round(float(np.mean([x >= d for x in null]) if d >= 0 else np.mean([x <= d for x in null])), 4)}
        print(lab, k, cmp[f'{lab}|{k}'])
json.dump({'version': L.VERSION + ' / CONSTRAIN-01', 'units': res, 'comparison': cmp}, open(H / 'constrain-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
# SIZE CONTROL: KL is biased upward for short texts. For each unit, random samples of the same number of verses from Paul's pooled
# verses (200 draws): the unit's spread and focus as a percentile of what a Pauline sample of that size gives.
pool = [L.ix[k] for k in L.NT if k[0] in sum((U[u] for u in PAUL), [])]
size = {}
for u, bks in U.items():
    rows = [L.ix[k] for k in L.NT if k[0] in bks]; n = len(rows)
    _, p7, pc = prof(rows); f_obs, s_obs = kl(p7, p70), kl(pc, pc0)
    draws = [prof(list(rng.choice(pool, n, replace=False))) for _ in range(200)]
    fq = float(np.mean([kl(d[1], p70) < f_obs for d in draws])); sq = float(np.mean([kl(d[2], pc0) < s_obs for d in draws]))
    sh = float(np.mean([d[0] / s0 < res[u]['seven_share_ratio']['value'] for d in draws]))
    size[u] = {'seven_share_pct_vs_paul_samples': round(sh, 2), 'focus_pct_vs_paul_samples': round(fq, 2), 'spread_pct_vs_paul_samples': round(sq, 2)}
    print(f'{u:12} n={n:4} seven-share pct {sh:.2f}  focus pct {fq:.2f}  spread pct {sq:.2f}')
d = json.load(open(H / 'constrain-results.json', encoding='utf-8')); d['size_control'] = size
json.dump(d, open(H / 'constrain-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
