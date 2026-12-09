"""LINKS v0.1 — SUPERSEDED by links2.py (5.19bj): it fixed units, let dependent evidence support itself, flattened
frame transforms and multiplied direct links by context. Kept as record.
exploratory mapping by all links, weighted by the emergent whole (custody 5.19bi).
Lee, 2026-12-09 17:47: "that would exclude Ephesus in Ephesus. that is not preserving relations - it is fixing a specific unit
within which something counts as a relation, like the amish with technology. for exploratory mapping, we gather all links, and
weight them differently. and the weight depends on the total emergent relations."

So: no unit is fixed within which a link counts, and no kind of link is excluded. Every link between a NT verse and a verse of
Revelation is gathered, by kind:
  LEMMA   the same word (proper nouns included: Ephesus in Ephesus)
  ROOT    the same root across part of speech and form (ROOT2)
  OPP     opposed roots (rel.py's table on root ids)
  FIELD   a shared Louw-Nida subdomain
  PAIR    two roots held together in both verses
  FRAME   a verb with its doer or receiver, identical (role, polarity, voice equal)
  FRAMEX  the same verb and argument under any transform (negated, roles exchanged, voice turned) or identical
Each link carries its item's rarity, ln(N / NT verses holding it). Each kind is scaled to equal mass to begin.
Then the weights are set by the emergent whole, in rounds:
  local support   how strongly the verses around x (two either side, same book) link to the verses around y
  global support  how strongly x's book links to y's chapter, all kinds together
  W = E * sqrt(local * global), each support normalized to mean 1 over the linked cells.
  a kind's weight = how much of its mass lies where the support made by the OTHER kinds is (leave-one-out, so that a kind whose
  links merely cluster near one another does not raise itself), normalized to mean 1;
  the next round's E is the kinds' masses times those weights.
Nothing is sealed: this is the exploratory map. Confirmation stays with sealed tests."""
import collections, math, pathlib, sys, json
import numpy as np, scipy.sparse as sp
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import items, relations as R
rel = items.rel
key = lambda cv: tuple(map(int, cv.split(':')))
ORDER = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM',
         'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'REV']
feat = {k: collections.defaultdict(set) for k in ('LEMMA', 'ROOT', 'FIELD', 'PAIR', 'FRAME', 'FRAMEX')}
verses = set()
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split()
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['lemma'] in items.NEGATORS: continue
    k = (bk, cv); verses.add(k); n = rel.norm(r['lemma'])
    feat['LEMMA'][k].add(n)
    rs = items.rids(r['lemma']); feat['ROOT'][k] |= rs
    feat['FIELD'][k] |= rel.sub(n)
for k in verses:
    rs = sorted(feat['ROOT'][k]); feat['PAIR'][k] = {(a, b) for i, a in enumerate(rs) for b in rs[i + 1:]}
for k, fs in R.FRAMES.items():
    feat['FRAME'][k] = set(fs); feat['FRAMEX'][k] = {(f[0], f[2]) for f in fs}
NT = sorted(verses, key=lambda k: (ORDER.index(k[0]), key(k[1])))
RV = [k for k in NT if k[0] == 'REV']
ix = {k: i for i, k in enumerate(NT)}; jx = {k: j for j, k in enumerate(RV)}
N = len(NT)
def mats(kind):
    df = collections.Counter(f for k in NT for f in feat[kind].get(k, ()))
    fid = {f: i for i, f in enumerate(df)}
    idf = np.array([math.log(N / df[f]) for f in fid])
    rows, cols = [], []
    for k in NT:
        for f in feat[kind].get(k, ()): rows.append(ix[k]); cols.append(fid[f])
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, len(fid)))
    B = A[[ix[k] for k in RV]]
    return A, B, idf, fid
E = {}
for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR', 'FRAME', 'FRAMEX'):
    A, B, idf, fid = mats(kind)
    E[kind] = (A @ sp.diags(idf) @ B.T).toarray()
    if kind == 'ROOT':
        # OPP: the root vectors through the opposition matrix
        inv = {f: i for f, i in fid.items()}; side = collections.defaultdict(list)
        for f in fid:
            for o in items._side.get(f, ()): side[o].append(fid[f])
        oi, oj = [], []
        for x in items.rel.OPPS:
            for y in items.rel.OPPS[x]:
                for a in side.get(x, ()):
                    for b in side.get(y, ()): oi.append(a); oj.append(b)
        O = sp.csr_matrix((np.ones(len(oi)), (oi, oj)), shape=(len(fid), len(fid)))
        O.data[:] = 1
        E['OPP'] = (A @ sp.diags(idf) @ O @ B.T).toarray()
for kind in E:   # no verse links to itself
    for k in RV: E[kind][ix[k], jx[k]] = 0
KINDS = list(E)
for kind in KINDS: E[kind] = E[kind] / E[kind].sum()   # equal mass to begin
def band(keys, width=2):
    rows, cols = [], []
    for i, k in enumerate(keys):
        for d in range(-width, width + 1):
            j = i + d
            if d and 0 <= j < len(keys) and keys[j][0] == k[0]: rows.append(i); cols.append(j)
    return sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(keys), len(keys)))
KN, KR = band(NT), band(RV)
bk_of = np.array([ORDER.index(k[0]) for k in NT]); ch_of = np.array([key(k[1])[0] for k in RV])
Bk = sp.csr_matrix((np.ones(N), (bk_of, np.arange(N))), shape=(len(ORDER), N))
Ch = sp.csr_matrix((np.ones(len(RV)), (np.arange(len(RV)), ch_of - 1)), shape=(len(RV), 22))
theta = {k: 1.0 for k in KINDS}; history = []
def support(Et):
    loc = KN @ Et @ KR.T
    glob = (Bk.T @ (Bk @ Et @ Ch) @ Ch.T)
    m = Et > 0
    return np.sqrt((loc / loc[m].mean()) * (glob / glob[m].mean()))
for rnd in range(6):
    Et = sum(theta[k] * E[k] for k in KINDS)
    W = Et * support(Et)
    # a kind's weight: how far the map made by the OTHER kinds agrees with it (leave-one-out), so no kind supports itself
    coh = {}
    for k in KINDS:
        Sk = support(Et - theta[k] * E[k])
        coh[k] = float((E[k] * Sk).sum() / E[k].sum())
    mc = sum(coh.values()) / len(coh)
    theta = {k: coh[k] / mc for k in KINDS}
    history.append({k: round(v, 3) for k, v in theta.items()})
if __name__ == '__main__':
    print('kinds, weight by round:'); [print('  ', h) for h in history]
    def tops(k, n=5):
        i = ix[k]; o = np.argsort(-W[i])[:n]
        return [(RV[j][1], round(float(W[i, j] / W[i].max()), 2), sorted((kk for kk in KINDS if E[kk][i, j] > 0), key=lambda kk: -theta[kk] * E[kk][i, j])) for j in o]
    for k in [('EPH', '1:1'), ('COL', '4:16'), ('COL', '1:18'), ('1TH', '5:2'), ('1TH', '1:9'), ('1TH', '5:15'), ('LUK', '8:31'), ('MAT', '28:2')]:
        print(k, tops(k, 4))
    np.save(H / 'links_W.npy', W.astype(np.float32))
    json.dump({'NT': [' '.join(k) for k in NT], 'REV': [k[1] for k in RV], 'theta_by_round': history},
              open(H / 'links_index.json', 'w', encoding='utf-8'))
