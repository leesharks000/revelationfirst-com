"""RECURRING-01 (exploratory; custody 5.19bd). Lee, 2026-12-09 17:08: "whats our strongest paul to revs seven match? the one
that most strongly shows a match across the recurring sevens. and then that one we mao closely".
PHR-SEV-01's instrument. Every verse of each unit gives its top 10 Revelation verses (all 405); hits are counted into the seven
positions of each of four layers (letter i, seal i, trumpet i, bowl i). For each layer, a units x positions table over all NT
units (so a position that draws every book, a hub, is discounted), scored by Pearson residual. A match is weighed by its
residual in each of the four layers: how many layers are positive, and their sum."""
import csv, json, math, collections, itertools, pathlib
H = pathlib.Path(__file__).resolve().parent; csv.field_size_limit(10**8); key = lambda cv: tuple(map(int, cv.split(':')))
L = collections.defaultdict(set)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['type'] == 'proper': continue
    bk, cv = r['ref'].split('!')[0].split(); L[(bk, cv)].add(r['lemma'])
P = {k: {tuple(sorted(p)) for p in itertools.combinations(sorted(v), 2)} for k, v in L.items()}
NV = len(P); dfp = collections.Counter(p for s in P.values() for p in s); w = {p: math.log(NV / n) for p, n in dfp.items()}
REV = sorted([k[1] for k in P if k[0] == 'REV'], key=key)
inv = collections.defaultdict(list)
for cv in REV:
    for p in P[('REV', cv)]: inv[p].append(cv)
LAY = {'letter': [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))],
       'seal': [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
       'trumpet': [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
       'bowl': [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
def pos(lay, cv):
    for i, (lo, hi) in enumerate(LAY[lay]):
        if lo <= key(cv) <= hi: return i
UNITS = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM'],
         'Pastorals+Phm': ['1TI', '2TI', 'TIT', 'PHM'], 'James': ['JAS'], 'Peter': ['1PE', '2PE'], 'John-letters': ['1JN', '2JN', '3JN'], 'Jude': ['JUD'], 'Hebrews': ['HEB'],
         'Matthew': ['MAT'], 'Mark': ['MRK'], 'Luke': ['LUK'], 'GJohn': ['JHN'], 'Acts': ['ACT']}
hits = {u: [] for u in UNITS}
for u, bks in UNITS.items():
    for k in P:
        if k[0] not in bks: continue
        s = collections.Counter()
        for p in P[k]:
            for cv in inv.get(p, ()): s[cv] += w[p]
        for cv, _ in s.most_common(10): hits[u].append((f'{k[0]} {k[1]}', cv))
names = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
res = {}
for lay in LAY:
    T = {u: [0] * 7 for u in UNITS}
    for u in UNITS:
        for _, cv in hits[u]:
            i = pos(lay, cv)
            if i is not None: T[u][i] += 1
    G = sum(map(sum, T.values())); rt = {u: sum(T[u]) for u in UNITS}; ct = [sum(T[u][j] for u in UNITS) for j in range(7)]
    res[lay] = {u: [(T[u][j] - rt[u] * ct[j] / G) / math.sqrt(rt[u] * ct[j] / G) if rt[u] and ct[j] else 0.0 for j in range(7)] for u in UNITS}
    res[lay + '_counts'] = T
PAUL = ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome']
rows = []
for u in UNITS:
    for j in range(7):
        r = [res[l][u][j] for l in LAY]
        rows.append((sum(r), sum(x > 0 for x in r), u, names[j], [round(x, 2) for x in r]))
rows.sort(reverse=True)
print('Paul units, all four layers (letter, seal, trumpet, bowl), ranked by summed residual:')
for s, n, u, c, r in [x for x in rows if x[2] in PAUL][:12]: print(f'  {u:<13} -> {c:<13} sum {s:6.2f}  positive in {n}/4  {r}')
print('\nAll NT units, top 15 (for comparison):')
for s, n, u, c, r in rows[:15]: print(f'  {u:<13} -> {c:<13} sum {s:6.2f}  positive in {n}/4  {r}')
print('\nPaul units positive in all four layers:')
for s, n, u, c, r in rows:
    if u in PAUL and n == 4: print(f'  {u:<13} -> {c:<13} sum {s:6.2f}  {r}')
json.dump({'residuals': {l: res[l] for l in LAY}, 'counts': {l: res[l + '_counts'] for l in LAY},
           'ranked': [dict(unit=u, church=c, sum=round(s, 3), positive=n, by_layer=r) for s, n, u, c, r in rows],
           'hits': hits}, open(H / 'recurring-results.json', 'w', encoding='utf-8'), ensure_ascii=False)
