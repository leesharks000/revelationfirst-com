"""THO-01 (sealed: SEAL-THO-01.md, sha256 89d82e45…): the Greek Thomas (GTH-02) against every seated Greek text. Undirected."""
import sys, io, contextlib, re, json, random, collections, pathlib, hashlib
import numpy as np
from math import comb
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-THO-01.md').read_bytes()).hexdigest().startswith('89d82e45')
sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import cfg_multi as M
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
SEED = 20261205; NR = 200
RARE = lambda r: 2 <= M.df.get(r, 0) <= 200
G = []; occ = collections.defaultdict(list); AT = {}
for b, v in M.books.items():
    node = BW.node_seat(b)
    for i, (ref, rs) in enumerate(v):
        k = len(G); G.append((node, ref))
        mm = re.search(r'(\d+):(\d+)$', ref)
        if mm: AT[(node, int(mm.group(1)), int(mm.group(2)))] = k
        for r in set(rs):
            if RARE(r): occ[r].append(k)
TG = json.load(open(HERE / 'gth02-thomas-greek.json'))['sayings']
def units(drop_nt):
    U = {}
    for s, v in TG.items():
        R = {w['greek'] for w in v['coptic'] if w['greek'] and not (drop_nt and w['tier'] == 'T4-NT')} | {p['root'] for p in v['papyrus']}
        U[s] = sorted(r for r in R if RARE(r))
    return U
def links(U):
    out = {}
    for s, rs in U.items():
        c = collections.Counter(k for r in rs for k in occ[r])
        out[s] = {k for k, n in c.items() if n >= 3}
    return out
def per_text(L):
    t = collections.Counter(); x = collections.defaultdict(set)
    for s, ks in L.items():
        for node in {G[k][0] for k in ks}: t[node] += 1
        for k in ks: x[G[k][0]].add(k)
    return t, {n: len(v) for n, v in x.items()}
def redeal(U, rng):
    pool = [r for rs in U.values() for r in rs]; rng.shuffle(pool); out = {}; i = 0
    for s, rs in U.items(): out[s] = sorted(set(pool[i:i + len(rs)])); i += len(rs)
    return out
# calibration loci
comp = json.load(open(HERE.parents[1] / 'thomas' / 'composition.json'))
BK = {'Matt': 'Matthew', 'Mark': 'Mark', 'Luke': 'Luke'}
LOCI = collections.defaultdict(set)
for r in comp['rows']:
    if r['class'] != 'S' or not r['held']: continue
    for ref in r['refs']:
        m = re.match(r'(Matt|Mark|Luke) (\d+):(\d+)', ref)
        if not m: continue
        for dv in (-1, 0, 1):
            k = AT.get((BK[m.group(1)], int(m.group(2)), int(m.group(3)) + dv))
            if k is not None: LOCI[r['unit']].add(k)
S = sorted(LOCI, key=lambda x: int(x)); SYN = {'Matthew', 'Mark', 'Luke'}
def c1(L): return sum(1 for s in S if L.get(s, set()) & LOCI[s]) / len(S)
def fisher_one_sided(a, b, c, d):
    """P(X >= a) for the 2x2 table [[a, b], [c, d]] with fixed margins"""
    n1, n2, k = a + b, c + d, a + c; tot = comb(n1 + n2, k)
    return sum(comb(n1, x) * comb(n2, k - x) for x in range(a, min(n1, k) + 1)) / tot
out = {}
for run, drop in (('D', False), ('N', True)):
    U = units(drop); L = links(U); t, x = per_text(L)
    rng = random.Random(SEED); E = collections.Counter(); c1null = []
    for _ in range(NR):
        L0 = links(redeal(U, rng)); t0, _x = per_text(L0)
        for n, v in t0.items(): E[n] += v / NR
        c1null.append(c1(L0))
    rows = sorted(({'X': n, 'corpus': BW.corpus(n), 'obs': t[n], 'exp': round(E[n], 2), 'excess': round(t[n] - E[n], 2), 'x_units': x.get(n, 0)}
                   for n in set(t) | set(E)), key=lambda r: -r['excess'])
    obs1 = c1(L); m0 = float(np.mean(c1null)); p1 = float(np.mean([v >= obs1 for v in c1null]))
    Ssyn = sum(1 for s in S if {G[k][0] for k in L[s]} & SYN); nonS = [s for s in TG if s not in LOCI]
    Nsyn = sum(1 for s in nonS if {G[k][0] for k in L[s]} & SYN)
    pf = fisher_one_sided(Ssyn, len(S) - Ssyn, Nsyn, len(nonS) - Nsyn)
    res = dict(units=len(U), rare_tokens=sum(len(v) for v in U.values()), linked_sayings=sum(1 for v in L.values() if v),
               C1=dict(obs=round(obs1, 3), hits=round(obs1 * len(S)), of=len(S), null=round(m0, 3), p=round(p1, 4), holds=obs1 >= 3 * m0 and p1 <= 0.05),
               C2=dict(S=f'{Ssyn}/{len(S)}', other=f'{Nsyn}/{len(nonS)}', p=round(pf, 4), holds=pf <= 0.05), pairs=rows)
    best = {}
    for s, ks in L.items():
        c = collections.Counter(k for r in U[s] for k in occ[r])
        best[s] = [(G[k][0], G[k][1], n) for k, n in c.most_common() if n >= 3][:5]
    res['best_links'] = best
    out[run] = res
    print(f"\n== run {run}: units {res['units']}, rare tokens {res['rare_tokens']}, sayings linked {res['linked_sayings']}")
    print('C1', res['C1']); print('C2', res['C2'])
    for corp in ('NT', 'LXX', 'Philo', 'Josephus'):
        print(f'  {corp}:', [(r['X'], r['obs'], r['exp'], r['excess']) for r in rows if r['corpus'] == corp][:8])
json.dump(out, open(HERE / 'tho01.json', 'w'), ensure_ascii=False, indent=1)
