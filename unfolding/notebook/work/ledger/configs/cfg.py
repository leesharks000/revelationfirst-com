"""Configuration finder v0.1 (CFG-01): relations among New Testament books, undirected, at the level of configurations.

The author, 5 Dec 2026, 15:24: "id like to map relations more substantially across epistles, gospels, Septuagint,
scrolls, etc, prior to attempting direction. and our tools have to be flexible enough to detect ordered transforms:
curse + bless is just as informative as curse + curse".

A member match is SAME (one root), OPP (opposed roots) or LNN (different roots whose Louw-Nida entries are neighbours).
A configuration link is two or more member matches between two books, within W consecutive verses on each side,
with distinct roots, at or above a rarity score T. No direction is computed. Sealed beforehand: SEAL-CFG-01.md.
"""
import sys, pathlib, csv, re, math, random, collections, json, itertools
HERE = pathlib.Path(__file__).resolve().parent
NB = HERE.parents[2]                      # unfolding/notebook
sys.path.insert(0, str(NB / 'scripts')); sys.path.insert(0, str(NB / 'work'))
import rel, paths

W = 3          # verses per side
DFMAX = 60     # a member root must stand in at most this many verses
T = 14.0       # minimum summed rarity, log(N/df)
NULLS = 20
WITH_LNN = '--lnn' in sys.argv
TAG = 'cfg03' + ('-lnn' if WITH_LNN else '')

# ---- verses with ordered content members
TSV = pathlib.Path(paths.CORPORA) / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
order = []                     # (book, (c,v)) in canonical order
words = collections.defaultdict(list)   # verse -> [(root, lemma, ln)]
LNE = {}
for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
    if not m or r['class'] not in ('noun', 'verb', 'adj', 'adv'): continue
    b = rel.BK[m.group(1)]; key = (b, (int(m.group(2)), int(m.group(3))))
    if not words[key]: order.append(key)
    l = rel.norm(r['lemma'])
    words[key].append((rel.ROOT.get(l, l), l, r['ln']))
    LNE.setdefault(l, set()).update(x for x in r['ln'].split() if x)
books = collections.OrderedDict()
for k in order: books.setdefault(k[0], []).append(k)
N = len(order)
df = collections.Counter(r for k in order for r in {w[0] for w in words[k]})

# ---- opposition between roots: rel.py's privative rule (NEG) and hand pairs (OPPS), lifted to ROOT ids
opp = collections.defaultdict(set)
for l in rel.LEM:
    for f in rel.FAM[l]:
        for g in rel.OPPS.get(f, ()):
            for l2 in rel._keyl.get(g, ()):
                a, b = rel.ROOT.get(l, l), rel.ROOT.get(l2, l2)
                if a != b: opp[a].add(b); opp[b].add(a)
    if rel.NEG.get(l):   # privative: ανελεος against ελεος
        for f in rel.FAM[l]:
            for l2 in rel._keyl.get(f, ()):
                if not rel.NEG.get(l2):
                    a, b = rel.ROOT.get(l, l), rel.ROOT.get(l2, l2)
                    if a != b: opp[a].add(b); opp[b].add(a)

# ---- Louw-Nida neighbours: same section (domain.subdomain integer part) and entry number within 2
def lnkey(x):
    m = re.match(r'(\d+)\.(\d+)', x); return (int(m.group(1)), int(m.group(2))) if m else None
root_ln = collections.defaultdict(set)
for l, s in LNE.items():
    for x in s:
        k = lnkey(x)
        if k: root_ln[rel.ROOT.get(l, l)].add(k)
by_dom = collections.defaultdict(list)
for r_, ks in root_ln.items():
    for d, e in ks: by_dom[d].append((e, r_))
lnn = collections.defaultdict(set)
for d, lst in by_dom.items():
    lst.sort()
    for i, (e, r_) in enumerate(lst):
        for e2, r2 in lst[i + 1:]:
            if e2 - e > 2: break
            if r2 != r_: lnn[r_].add(r2); lnn[r2].add(r_)

rare = {r for r, n in df.items() if n <= DFMAX}
occ = collections.defaultdict(list)          # root -> [(book, idx)]
for b, ks in books.items():
    for i, k in enumerate(ks):
        for r_ in {w[0] for w in words[k]} & rare:
            occ[r_].append((b, i))
w8 = lambda r_: math.log(N / df[r_])

def bins():
    B = collections.defaultdict(list)
    for r_ in rare: B[min(6, int(math.log2(df[r_])))].append(r_)
    return B
BINS = bins()

def relabel_map(rng):
    """v0.2 null: for each book separately, a permutation of the rare roots within bins of like frequency.
    Each book keeps its own internal structure (a root recurs where it recurred); what it shares with another
    book becomes chance. (v0.1's null shifted verse indices, which moves a parallel passage without breaking it.)"""
    M = {}
    for b in books:
        m = {}
        for k, L in BINS.items():
            P = L[:]; rng.shuffle(P); m.update(zip(L, P))
        M[b] = m
    return M

def member_hits(relabel=None):
    """hits[(X,Y)] -> list of (iX, jY, rX, rY, type), X before Y in canonical order, each hit once."""
    rank = {b: n for n, b in enumerate(books)}
    if relabel:
        oc = collections.defaultdict(list)
        for r_, L in occ.items():
            for (b, i) in L: oc[relabel[b][r_]].append((b, i))
    else:
        oc = occ
    hits = collections.defaultdict(list)
    for r_, L in oc.items():
        partners = [(r_, 'SAME')] + [(o, 'OPP') for o in opp.get(r_, ()) if o in rare and o > r_]
        if WITH_LNN:
            partners += [(o, 'LNN') for o in lnn.get(r_, ()) if o in rare and o > r_ and o not in opp.get(r_, ())]
        for r2, ty in partners:
            L2 = oc.get(r2, [])
            for (b1, i1) in L:
                for (b2, i2) in L2:
                    if b1 == b2: continue
                    if ty == 'SAME' and rank[b1] > rank[b2]: continue      # each SAME hit once
                    if rank[b1] < rank[b2]: hits[(b1, b2)].append((i1, i2, r_, r2, ty))
                    else: hits[(b2, b1)].append((i2, i1, r2, r_, ty))
    return hits

def links(hits):
    """cluster member hits into configuration links per book pair."""
    out = collections.defaultdict(list)
    for pair, H in hits.items():
        H.sort()
        # v0.2: greedy boxes. A hit joins a configuration only if the configuration still fits inside W verses on
        # both sides (v0.1 chained hits by union-find with no span limit, and dense pairs became one giant component).
        boxes = []          # [xmin,xmax,ymin,ymax,[hits]]
        active = []
        for h in H:
            active = [b for b in active if h[0] - b[0] <= W - 1]
            placed = False
            for b in active:
                if max(b[3], h[1]) - min(b[2], h[1]) <= W - 1 and all(h[2] != g[2] and h[3] != g[3] for g in b[4]):
                    b[1] = max(b[1], h[0]); b[2] = min(b[2], h[1]); b[3] = max(b[3], h[1]); b[4].append(h); placed = True; break
            if not placed:
                nb = [h[0], h[0], h[1], h[1], [h]]; boxes.append(nb); active.append(nb)
        comp = {i: b[4] for i, b in enumerate(boxes)}
        for c in comp.values():
            rootsX = {h[2] for h in c}; rootsY = {h[3] for h in c}
            if len(rootsX) < 2 or len(rootsY) < 2: continue
            sc = sum(w8(r_) for r_ in rootsX)
            if sc < T: continue
            types = collections.Counter(h[4] for h in c)
            # order of members: Kendall-like sign over member pairs (by verse index)
            kept = rev = 0
            for a, b in itertools.combinations(c, 2):
                dx, dy = a[0] - b[0], a[1] - b[1]
                if dx * dy > 0: kept += 1
                elif dx * dy < 0: rev += 1
            out[pair].append(dict(x=(min(h[0] for h in c), max(h[0] for h in c)), y=(min(h[1] for h in c), max(h[1] for h in c)),
                                  members=sorted({(h[2], h[3], h[4]) for h in c}), score=round(sc, 1), types=dict(types),
                                  order='kept' if kept > rev else 'reversed' if rev > kept else 'flat'))
    return out

def cls(L):
    t = L['types']
    if t.get('OPP'): return 'with OPP'
    if not t.get('SAME'): return 'LNN only'
    if t.get('LNN'): return 'SAME+LNN'
    return 'SAME only'

if __name__ == '__main__':
    random.seed(20261205)
    obs = links(member_hits())
    nul = collections.defaultdict(float); nul_cls = collections.Counter(); nul_ord = collections.Counter()
    for s in range(NULLS):
        L = links(member_hits(relabel_map(random)))
        for p, v in L.items():
            nul[p] += len(v) / NULLS
            for x in v: nul_cls[cls(x)] += 1 / NULLS; nul_ord[x['order']] += 1 / NULLS
    obs_cls = collections.Counter(cls(x) for v in obs.values() for x in v)
    obs_ord = collections.Counter(x['order'] for v in obs.values() for x in v)
    rows = []
    for p in set(obs) | set(nul):
        o = len(obs.get(p, [])); e = nul.get(p, 0.0)
        rows.append(dict(pair=' – '.join(p), nx=len(books[p[0]]), ny=len(books[p[1]]), obs=o, exp=round(e, 2), ratio=round((o + 0.5) / (e + 0.5), 2)))
    rows.sort(key=lambda r: -r['ratio'])
    res = dict(params=dict(W=W, DFMAX=DFMAX, T=T, NULLS=NULLS, N=N, opp_roots=sum(map(len, opp.values())) // 2, lnn_pairs=sum(map(len, lnn.values())) // 2),
               total_obs=sum(len(v) for v in obs.values()), total_exp=round(sum(nul.values()), 1),
               by_class={k: dict(obs=obs_cls[k], exp=round(nul_cls[k], 1)) for k in set(obs_cls) | set(nul_cls)},
               by_order={k: dict(obs=obs_ord[k], exp=round(nul_ord[k], 1)) for k in set(obs_ord) | set(nul_ord)},
               pairs=rows)
    json.dump(res, open(HERE / f'{TAG}.json', 'w'), ensure_ascii=False, indent=1)
    with open(HERE / f'{TAG}-links.jsonl', 'w', encoding='utf-8') as f:
        for p, v in obs.items():
            for x in v:
                kx = books[p[0]]; ky = books[p[1]]
                f.write(json.dumps(dict(X=p[0], Y=p[1], x=f'{kx[x["x"][0]][1][0]}:{kx[x["x"][0]][1][1]}-{kx[x["x"][1]][1][0]}:{kx[x["x"][1]][1][1]}',
                                        y=f'{ky[x["y"][0]][1][0]}:{ky[x["y"][0]][1][1]}-{ky[x["y"][1]][1][0]}:{ky[x["y"][1]][1][1]}',
                                        members=x['members'], score=x['score'], cls=cls(x), order=x['order']), ensure_ascii=False) + '\n')
    print(json.dumps({k: res[k] for k in ('params', 'total_obs', 'total_exp', 'by_class', 'by_order')}, ensure_ascii=False))
    for r_ in rows[:25]: print(r_)
