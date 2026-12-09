"""RECURRING-01, robustness (exploratory; custody 5.19bd). recurring.py ranks Paul unit x church position by summed Pearson
residual over four layers (letter, seal, trumpet, bowl). Its top match, Rome -> Sardis, draws half its weight from two Revelation
verses that every unit hits heavily (3:1, 9:4). This reruns the ranking from recurring-results.json four ways: as run; without
3:1 and 9:4; without the 20 most-hit Revelation verses; and counting each Revelation verse at most once per unit (presence,
not volume). A match that leads in every variant is the one to map."""
import json, collections, math, pathlib
H = pathlib.Path(__file__).resolve().parent; d = json.load(open(H / 'recurring-results.json', encoding='utf-8'))
k = lambda cv: tuple(map(int, cv.split(':'))); HITS = d['hits']; U = list(HITS)
tot = collections.Counter(cv for u in U for _, cv in HITS[u])
LAY = {'letter': [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))],
       'seal': [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
       'trumpet': [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
       'bowl': [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
def pos(l, cv):
    for i, (lo, hi) in enumerate(LAY[l]):
        if lo <= k(cv) <= hi: return i
names = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
PAUL = ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome']
def run(drop=frozenset(), cap=None):
    res = {}
    for l in LAY:
        T = {u: [0] * 7 for u in U}
        for u in U:
            for cv, n in collections.Counter(cv for _, cv in HITS[u] if cv not in drop).items():
                i = pos(l, cv)
                if i is not None: T[u][i] += min(n, cap) if cap else n
        G = sum(map(sum, T.values())); rt = {u: sum(T[u]) for u in U}; ct = [sum(T[u][j] for u in U) for j in range(7)]
        res[l] = {u: [(T[u][j] - rt[u] * ct[j] / G) / math.sqrt(rt[u] * ct[j] / G) if rt[u] and ct[j] else 0 for j in range(7)] for u in U}
    return sorted(((sum(res[l][u][j] for l in LAY), sum(res[l][u][j] > 0 for l in LAY), u, names[j], [round(res[l][u][j], 2) for l in LAY])
                   for u in PAUL for j in range(7)), reverse=True)
V = {'as run': run(), 'without 3:1, 9:4': run(frozenset({'3:1', '9:4'})),
     'without the 20 most-hit': run(frozenset(cv for cv, _ in tot.most_common(20))), 'presence': run(cap=1)}
for name, rows in V.items():
    print(name); [print(f'  {u:<13} -> {c:<13} {s:6.2f}  {n}/4  {r}') for s, n, u, c, r in rows[:6]]
print('\nrank of each match in each variant (top 6 in all four):')
rk = {name: {(u, c): i + 1 for i, (_, _, u, c, _) in enumerate(rows)} for name, rows in V.items()}
for key_ in rk['as run']:
    r = [rk[n][key_] for n in V]
    if max(r) <= 6: print(f'  {key_[0]} -> {key_[1]}: {r}')
