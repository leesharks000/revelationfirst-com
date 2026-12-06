"""THO-03 (sealed: SEAL-THO-03.md): THO-02 with the speech frame removed (F): the Greek Thomas against every Greek text, by weighted score and rank. Undirected."""
import sys, io, contextlib, re, json, random, collections, pathlib, hashlib, math
import numpy as np
from scipy import sparse
HERE = pathlib.Path(__file__).resolve().parent
SH = hashlib.sha256((HERE / 'SEAL-THO-03.md').read_bytes()).hexdigest()
assert SH.startswith('09680064')
sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import cfg_multi as M
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
SEED = 20261205; NR = 200; TOP = 100
G = []; AT = {}; rows = []; cols = []
roots = sorted({r for v in M.books.values() for _, rs in v for r in rs}); RI = {r: i for i, r in enumerate(roots)}
for b, v in M.books.items():
    node = BW.node_seat(b)
    for ref, rs in v:
        k = len(G); G.append((node, ref))
        mm = re.search(r'(\d+):(\d+)$', ref)
        if mm: AT[(node, int(mm.group(1)), int(mm.group(2)))] = k
        for r in set(rs): rows.append(k); cols.append(RI[r])
N = len(G)
X = sparse.csr_matrix((np.ones(len(rows), np.float32), (rows, cols)), shape=(N, len(roots)))
df = np.asarray(X.sum(0)).ravel(); w = np.log(N / np.maximum(df, 1)).astype(np.float32)
norm = np.sqrt(np.asarray(X @ w).ravel()); norm[norm == 0] = 1
F = {'ιησο', 'λεγ', 'μαθ', 'θωμασ', 'διδυ', 'ιουδα', 'σιμων', 'πετρ', 'μαρ', 'ιακωβ', 'μαθθαι'}
TG = json.load(open(HERE / 'gth02-thomas-greek.json'))['sayings']
def units(drop_nt):
    U = {}
    for s, v in TG.items():
        R = {x['greek'] for x in v['coptic'] if x['greek'] and not (drop_nt and x['tier'] == 'T4-NT')} | {p['root'] for p in v['papyrus']}
        U[s] = sorted(r for r in R if r in RI and r not in F)
    return U
def scores(rs):
    q = np.zeros(len(roots), np.float32)
    for r in rs: q[RI[r]] = w[RI[r]]
    return np.asarray(X @ q).ravel() / norm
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
S = sorted(LOCI, key=int)
def evaluate(U):
    ranks = {}; top10 = {}
    for s, rs in U.items():
        sc = scores(rs)
        if s in LOCI:
            best = max(sc[k] for k in LOCI[s]); ranks[s] = int((sc > best).sum()) + 1
        idx = np.argpartition(-sc, 10)[:10]; top10[s] = [int(i) for i in idx[np.argsort(-sc[idx])]]
    return ranks, top10
def redeal(U, rng):
    pool = [r for rs in U.values() for r in rs]; rng.shuffle(pool); out = {}; i = 0
    for s, rs in U.items(): out[s] = sorted(set(pool[i:i + len(rs)])); i += len(rs)
    return out
def per_text(top10):
    c = collections.Counter()
    for s, ks in top10.items():
        for node in {G[k][0] for k in ks}: c[node] += 1
    return c
out = {'seal': SH}
for run, drop in (('D', False), ('N', True)):
    U = units(drop); ranks, top10 = evaluate(U)
    share = sum(ranks[s] <= TOP for s in S) / len(S); med = float(np.median([ranks[s] for s in S]))
    rng = random.Random(SEED); nshare = []; nmed = []; E = collections.Counter()
    for _ in range(NR):
        r0, t0 = evaluate(redeal(U, rng))
        nshare.append(sum(r0[s] <= TOP for s in S) / len(S)); nmed.append(float(np.median([r0[s] for s in S])))
        for n, v in per_text(t0).items(): E[n] += v / NR
    m0 = float(np.mean(nshare)); pa = float(np.mean([v >= share for v in nshare])); pb = float(np.mean([v <= med for v in nmed]))
    R1 = dict(top100_share=round(share, 3), hits=sum(ranks[s] <= TOP for s in S), of=len(S), null_share=round(m0, 4), p_a=pa,
              median_rank=med, null_median=float(np.median(nmed)), p_b=pb,
              holds=(share >= 3 * max(m0, 1e-9)) and pa <= 0.05 and pb <= 0.05)
    t = per_text(top10)
    rows_ = sorted(({'X': n, 'corpus': BW.corpus(n), 'obs': t[n], 'exp': round(E[n], 2), 'excess': round(t[n] - E[n], 2),
                     'ratio': round(t[n] / E[n], 2) if E[n] else None} for n in set(t) | set(E)), key=lambda r: -r['excess'])
    best5 = {s: [(G[k][0], G[k][1]) for k in ks[:5]] for s, ks in top10.items()}
    out[run] = dict(R1=R1, ranks=ranks, pairs=rows_, best5=best5,
                    tested=[r for r in rows_ if R1['holds'] and r['excess'] >= 3 and r['obs'] >= 3])
    print(f'== {run}', R1, flush=True)
    for corp in ('NT', 'LXX', 'Philo', 'Josephus'):
        print('  ', corp, [(r['X'], r['obs'], r['exp'], r['excess']) for r in rows_ if r['corpus'] == corp][:8], flush=True)
json.dump(out, open(HERE / 'tho03.json', 'w'), ensure_ascii=False, indent=1)
print('written tho03.json')
