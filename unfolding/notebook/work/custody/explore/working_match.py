"""WORKING-MATCH-01 (exploratory, unsealed; custody 5.19bb). Lee, 2026-12-09 16:53: "we are trying to establish the
muratorian relationship, not necessarily its matched pairs, get a working match on seven paul & seven revelation, then see
if it plays out, but differently, in the catholic. if we find matches that best weight, the rest will build around it."
Instrument: PHR-SEV-01's, unchanged (calibrated, 5.19ba). Each Revelation church is taken with its ordinal row in the book:
letter i + seal i + trumpet i + bowl i (the order PHR-SEV-01 found the sevens keep). Row and column totals cancel in any
one-to-one assignment, so the best assignment reads only the pairing."""
import csv, json, math, collections, itertools, pathlib
H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8); key = lambda cv: tuple(map(int, cv.split(":")))
L = collections.defaultdict(set)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['type'] == 'proper': continue
    bk, cv = r['ref'].split('!')[0].split(); L[(bk, cv)].add(r['lemma'])
PAIRS = {k: {tuple(sorted(p)) for p in itertools.combinations(sorted(v), 2)} for k, v in L.items()}
NV = len(PAIRS); dfp = collections.Counter(p for s in PAIRS.values() for p in s); w = {p: math.log(NV / n) for p, n in dfp.items()}
def book(*bks): return set().union(*[PAIRS[k] for k in PAIRS if k[0] in bks])
def rev(lo, hi, excl=()): return set().union(*[PAIRS[k] for k in PAIRS if k[0] == 'REV' and lo <= key(k[1]) <= hi and k[1] not in excl])
REFR = {'2:29', '3:6', '3:13', '3:22'}
CH = [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))]
SE = [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))]
TR = [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))]
BO = [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]
churches = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
LAY = {'letter': [rev(*c, REFR) for c in CH], 'seal': [rev(*u) for u in SE], 'trumpet': [rev(*u) for u in TR], 'bowl': [rev(*u) for u in BO]}
LAY['row'] = [LAY['letter'][i] | LAY['seal'][i] | LAY['trumpet'][i] | LAY['bowl'][i] for i in range(7)]
GROUPS = {
 'Paul (the Fragment, in its order)': [('Corinth', ['1CO', '2CO']), ('Ephesus', ['EPH']), ('Philippi', ['PHP']), ('Colossae', ['COL']), ('Galatia', ['GAL']), ('Thessalonica', ['1TH', '2TH']), ('Rome', ['ROM'])],
 'Catholic letters (received order)': [('James', ['JAS']), ('1 Peter', ['1PE']), ('2 Peter', ['2PE']), ('1 John', ['1JN']), ('2 John', ['2JN']), ('3 John', ['3JN']), ('Jude', ['JUD'])],
 'Catholic names + Hebrews (one name, one branch)': [('James', ['JAS']), ('Peter', ['1PE', '2PE']), ('John', ['1JN', '2JN', '3JN']), ('Jude', ['JUD']), ('Hebrews', ['HEB'])]}
out = {}
for gname, units in GROUPS.items():
    U = [(n, book(*b)) for n, b in units]; k = len(U)
    out[gname] = {}
    print(f'\n######## {gname}')
    for lay in ('row', 'letter', 'seal', 'trumpet', 'bowl'):
        S = [[sum(w[p] for p in u & c) for c in LAY[lay]] for _, u in U]
        G = sum(map(sum, S)); rt = [sum(r) for r in S]; ct = [sum(S[i][j] for i in range(k)) for j in range(7)]
        R = [[(S[i][j] - rt[i] * ct[j] / G) / math.sqrt(rt[i] * ct[j] / G) if rt[i] and ct[j] else 0 for j in range(7)] for i in range(k)]
        perms = list(itertools.permutations(range(7), k)); tot = lambda p: sum(S[i][p[i]] for i in range(k))
        vals = sorted((tot(p) for p in perms), reverse=True); best = max(perms, key=tot)
        res = {'best': {U[i][0]: churches[best[i]] for i in range(k)}, 'best_total_rank': 1,
               'residuals': {U[i][0]: {churches[j]: round(R[i][j], 2) for j in range(7)} for i in range(k)}}
        if k == 7:
            rk = lambda p: sum(1 for v in vals if v >= tot(p) - 1e-9)
            res['fragment_order_rank'] = rk(tuple(range(7))); res['reversed_rank'] = rk(tuple(range(6, -1, -1)))
        out[gname][lay] = res
        if lay == 'row' or True:
            line = f"  [{lay}] best: " + ', '.join(f"{a}->{b}" for a, b in res['best'].items())
            if k == 7: line += f" | in-order rank {res['fragment_order_rank']}/5040, reversed {res['reversed_rank']}/5040"
            print(line)
    print('  residuals [row]:'); print('   ' + ' '.join(f'{c[:4]:>6}' for c in churches))
    for n, r in out[gname]['row']['residuals'].items(): print(f'   {n[:12]:<12}' + ' '.join(f'{r[c]:6.1f}' for c in churches))
json.dump(out, open(H / 'working-match-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
