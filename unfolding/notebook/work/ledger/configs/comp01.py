"""COMP-01: complementarity of NT books in the Septuagint fields they share. Sealed: SEAL-COMP-01.md."""
import sys; sys.argv = [sys.argv[0]]
import collections, json, math, re, itertools, statistics
import numpy as np
import cfg_multi as M
HERE = __import__('pathlib').Path(__file__).resolve().parent
DFMAX = 100; MINSH = int(__import__('os').environ.get('MINSH', 2)); DRAWS = 10000
def fam(b):
    if not b.startswith('LXX:'): return b
    n = b[4:]
    if n == 'The_Old_Testament_in_Greek': return 'LXX:Joshua'
    for k in ('Δανιήλ', 'Σουζάννα', 'Βὴλ'):
        if n.startswith(k): return 'LXX:' + k
    return b
units = []      # (book, family, chapter, verse, roots)
for b, v in M.books.items():
    if b == 'LXX:Ὠδαί': continue
    for ref, rs in v:
        m = re.match(r'(\d+):(\d+)', ref)
        c, vv = (int(m.group(1)), int(m.group(2))) if m else (None, None)
        units.append((b, fam(b), c, vv, set(rs)))
df = collections.Counter(r for u in units for r in u[4])
RARE = lambda r: df[r] <= DFMAX
occ = collections.defaultdict(list)
for i, u in enumerate(units):
    if u[0].startswith('LXX:') and u[2] is not None:
        for r in u[4]:
            if RARE(r): occ[r].append(i)
def attach(i):
    """Septuagint unit indices attached to unit i (>= MINSH shared rare roots)"""
    c = collections.Counter()
    for r in units[i][4]:
        if RARE(r):
            for j in occ[r]: c[j] += 1
    return [j for j, n in c.items() if n >= MINSH]
# salience: attachments from Philo, Josephus, other Septuagint families
sal = collections.Counter()
for i, u in enumerate(units):
    if u[0].startswith(('PHILO:', 'JOS:', 'LXX:')):
        for j in attach(i):
            if units[j][1] != u[1]: sal[j] += 1
# NT books: field -> set of verses (family, chapter, verse) taken
NT = [b for b in M.books if b.startswith('NT:')]
key = lambda j: (units[j][1], units[j][2], units[j][3])
take = {}
for b in NT:
    F = collections.defaultdict(set)
    for i, u in enumerate(units):
        if u[0] != b: continue
        for j in attach(i): F[(units[j][1], units[j][2])].add(units[j][3])
    take[b] = F
# field verse lists with salience (merged versions: salience summed over versions)
fv = collections.defaultdict(lambda: collections.Counter())
for j, u in enumerate(units):
    if u[0].startswith('LXX:') and u[2] is not None: fv[(u[1], u[2])][u[3]] += 1 + sal[j] - (1 if fv[(u[1], u[2])][u[3]] else 0)
rng = np.random.default_rng(20261205)
def test(A, B):
    shared = sorted(set(take[A]) & set(take[B]))
    obs = obs1 = 0; draws = np.zeros(DRAWS); rows = []
    for f in shared:
        V = sorted(fv[f]); w = np.array([fv[f][v] for v in V], float); p = w / w.sum()
        a, b = take[A][f], take[B][f]; o = len(a & b)
        o1 = sum(1 for x in a if any(abs(x - y) <= 1 for y in b))
        obs += o; obs1 += o1
        na, nb = min(len(a), len(V)), min(len(b), len(V))
        for d in range(DRAWS):
            sa = set(rng.choice(len(V), na, replace=False, p=p)); sb = set(rng.choice(len(V), nb, replace=False, p=p))
            draws[d] += len(sa & sb)
        sA = statistics.mean(fv[f][x] for x in a); sB = statistics.mean(fv[f][x] for x in b)
        rows.append(dict(field=f'{f[0][4:]} {f[1]}', A=sorted(a), B=sorted(b), both=o, salA=round(sA, 2), salB=round(sB, 2), size=len(V)))
    if not shared: return None
    sd = draws.std() or 1e-9
    return dict(A=A, B=B, fields=len(shared), obs=obs, obs1=obs1, mean=round(draws.mean(), 2), z=round((obs - draws.mean()) / sd, 2),
                p_low=round(float((draws <= obs).mean()), 4), rows=rows)
DRAWS_FAST = 2000
out = {}
main = test('NT:RE', 'NT:GA'); out['RE-GA'] = main
print('RE-GA', {k: main[k] for k in ('fields', 'obs', 'obs1', 'mean', 'z', 'p_low')}, flush=True)
DRAWS = DRAWS_FAST
allp = []
for A, B in itertools.combinations(NT, 2):
    if len(set(take[A]) & set(take[B])) < 3: continue
    r = test(A, B); allp.append({k: r[k] for k in ('A', 'B', 'fields', 'obs', 'mean', 'z', 'p_low')})
out['pairs'] = allp
rez = [r for r in allp if 'NT:RE' in (r['A'], r['B']) and 'NT:GA' not in (r['A'], r['B'])]
out['C2'] = dict(re_ga_z=main['z'], re_others_median_z=statistics.median(r['z'] for r in rez) if rez else None, n=len(rez))
diff = [(r['salA'], r['salB']) for r in main['rows'] if r['salA'] != r['salB']]
out['C3'] = dict(re_more_salient=sum(1 for a, b in diff if a > b), ga_more_salient=sum(1 for a, b in diff if b > a))
json.dump(out, open(HERE / f'comp01{"" if MINSH == 2 else "-min" + str(MINSH)}.json', 'w'), ensure_ascii=False, indent=1)
print('C2', out['C2']); print('C3', out['C3'])
for r in main['rows']: print(r)
print('RE pairs:', sorted(((r['z'], r['B'] if r['A'] == 'NT:RE' else r['A'], r['fields']) for r in rez)))
print('GA pairs:', sorted(((r['z'], r['B'] if r['A'] == 'NT:GA' else r['A'], r['fields']) for r in allp if 'NT:GA' in (r['A'], r['B']))))
zs = sorted(r['z'] for r in allp); print('all pairs', len(zs), 'median z', statistics.median(zs))
