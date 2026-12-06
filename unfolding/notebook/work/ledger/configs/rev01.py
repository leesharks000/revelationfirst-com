"""REV-01: a verse-grain relation finder calibrated to recover the ledger's Revelation relations.
Sealed beforehand: SEAL-REV-01.md (sha256 a7fed9ec…). Opposition table: opp-curated.tsv (sha256 e73e0c9c…).
NT internal (MACULA roots via cfg.py). Undirected: every book against every other; nothing here knows which book is Revelation."""
import sys, json, math, random, hashlib, collections, re, pathlib
sys.argv = [sys.argv[0]]
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent
import cfg as C

N = len(C.order)
BOOKS = list(C.books)                              # canonical order
bidx = {b: i for i, b in enumerate(BOOKS)}
G = {k: g for g, k in enumerate(C.order)}          # (book,(c,v)) -> global index
gbook = np.array([bidx[k[0]] for k in C.order])
local = {}                                          # global -> (book, position in book)
for b, ks in C.books.items():
    for p, k in enumerate(ks): local[G[k]] = (b, p)
vroots = [{w[0] for w in C.words[k]} for k in C.order]
df = C.df
DMAX = 200
idf = lambda r: math.log(N / df[r])

OPP = []
for line in open(HERE / 'opp-curated.tsv', encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    a, b, _ = line.rstrip('\n').split('\t'); OPP.append((a, b))
OPPR = {r for p in OPP for r in p}

RARE = sorted(r for r, n in df.items() if n <= DMAX)
BINS = collections.defaultdict(list)
for r in RARE: BINS[min(7, int(math.log2(df[r])))].append(r)

def relabel(rng):
    M = {}
    for b in BOOKS:
        m = {}
        for L in BINS.values():
            P = L[:]; rng.shuffle(P); m.update(zip(L, P))
        M[b] = m
    return M

def windows(w, R=None):
    """global index -> set of labels in the verse window (same book), rare roots (relabelled if R) and opposition roots"""
    out = [None] * N
    for b, ks in C.books.items():
        base = [vroots[G[k]] for k in ks]
        if R is not None: base = [{R[b].get(r, r) for r in s} for s in base]
        base = [{r for r in s if df.get(r, 10**9) <= DMAX or r in OPPR} for s in base]
        for p, k in enumerate(ks):
            s = set()
            for q in range(max(0, p - w), min(len(ks), p + w + 1)): s |= base[q]
            out[G[k]] = s
    return out

def increments(w, R=None, use_opp=True):
    """rows: key = g1*N+g2 (book(g1) < book(g2)), weight, df of the root (for D cut; OPP rows carry the max df of the pair), is_opp"""
    win = windows(w, R)
    occ = collections.defaultdict(list)
    for g, s in enumerate(win):
        for r in s: occ[r].append(g)
    K, Wt, Dc, O = [], [], [], []
    for r, gs in occ.items():
        if df.get(r, 10**9) > DMAX: continue
        gs = np.array(gs); bk = gbook[gs]
        for i in range(len(gs)):
            m = bk > bk[i]
            if not m.any(): continue
            o = gs[m]
            K.append(gs[i] * N + o); Wt.append(np.full(len(o), idf(r), np.float32)); Dc.append(np.full(len(o), df[r], np.int16)); O.append(np.zeros(len(o), np.int8))
    if use_opp:
        for a, b in OPP:
            for s, t in ((a, b), (b, a)):
                A, B = np.array(occ.get(s, []), dtype=np.int64), np.array(occ.get(t, []), dtype=np.int64)
                if not len(A) or not len(B): continue
                wgt = (idf(s) + idf(t)) / 2 if s in df and t in df else 0.0
                dd = min(max(df.get(s, 10**4), df.get(t, 10**4)), 32000)
                inS = np.array([s in win[g] for g in B]); inT = np.array([t in win[g] for g in A])
                m = (gbook[A][:, None] != gbook[B][None, :]) & ~inS[None, :] & ~inT[:, None]
                ia, ib = np.nonzero(m)
                x, y = A[ia], B[ib]
                lo, hi = np.where(gbook[x] < gbook[y], x, y), np.where(gbook[x] < gbook[y], y, x)
                K.append(lo * N + hi); Wt.append(np.full(len(lo), wgt, np.float32)); Dc.append(np.full(len(lo), dd, np.int16)); O.append(np.ones(len(lo), np.int8))
    return np.concatenate(K), np.concatenate(Wt), np.concatenate(Dc), np.concatenate(O)

def aggregate(inc, D, use_opp):
    K, Wt, Dc, O = inc
    m = (Dc <= D) | (O == 1) if use_opp else (Dc <= D) & (O == 0)
    k, inv = np.unique(K[m], return_inverse=True)
    s = np.bincount(inv, weights=Wt[m]); c = np.bincount(inv)
    return k, s, c

# ---- targets
def lc(s):
    s = re.sub(r'\bwith\b.*', '', s or '').replace('–', '-').replace('—', '-')
    out = []
    for m in re.finditer(r'(\d+):(\d+)(?:-(\d+)(?::(\d+))?)?((?:,\s*\d+(?![:\d]))*)', s):
        c, v = int(m.group(1)), int(m.group(2))
        if m.group(4): out.append(((c, v), (int(m.group(3)), int(m.group(4)))))
        else:
            e = int(m.group(3)) if m.group(3) else v; out.append(((c, v), (c, e)))
        for x in re.findall(r'\d+', m.group(5) or ''): out.append(((c, int(x)), (c, int(x))))
    return out
NAME = {'Revelation': 'RE', 'Matthew': 'MT', 'Galatians': 'GA'}
def gset(book, ranges, tol=2):
    ks = C.books[book]; pos = set()
    for a, e in ranges:
        for p, k in enumerate(ks):
            if a <= k[1] <= e: pos.update(range(max(0, p - tol), min(len(ks), p + tol + 1)))
    return {G[ks[p]] for p in pos}
TARGETS = []
for l in open(HERE.parent / 'relations.jsonl'):
    r = json.loads(l)
    if len(r['texts']) != 2 or not all(t in NAME for t in r['texts']) or 'Revelation' not in r['texts']: continue
    A, B = r['texts']
    if {A, B} == {'Revelation'}: continue
    la, lb = lc(r['loci'].get(A)), lc(r['loci'].get(B))
    if not la or not lb: continue
    ga, gb = gset(NAME[A], la), gset(NAME[B], lb)
    if not ga or not gb: continue
    other = A if B == 'Revelation' else B
    grp = 'MR' if other == 'Matthew' else ('GRg' if r['bucket'] == 'generated' else 'GRr')
    half = 'tune' if int(hashlib.sha1(r['id'].encode()).hexdigest(), 16) % 2 == 0 else 'test'
    keys = {min(x, y) * N + max(x, y) for x in ga for y in gb}
    hasopp = r['id']
    TARGETS.append(dict(id=r['id'], grp=grp, half=half, keys=np.array(sorted(keys))))

TGRID = np.arange(4, 31, 1)
def evaluate(agg, k_min):
    k, s, c = agg
    ok = c >= k_min
    ks, ss = k[ok], s[ok]
    hist = np.array([(ss >= T).sum() for T in TGRID])
    best = []
    for t in TARGETS:
        hit = np.isin(t['keys'], ks)
        if hit.any():
            j = np.searchsorted(ks, t['keys'][hit]); best.append(float(ss[j].max()))
        else: best.append(0.0)
    return hist, np.array(best)

if __name__ == '__main__':
    rng = random.Random(20261205)
    NULLS = 10
    Rs = [relabel(rng) for _ in range(NULLS)]
    res = {}
    for w in (0, 1):
        for src in range(NULLS + 1):
            inc = increments(w, None if src == 0 else Rs[src - 1])
            if src == 0: print('w', w, 'increments', len(inc[0]), flush=True)
            for D in (60, 120, 200):
                for use_opp in (True, False):
                    a = aggregate(inc, D, use_opp)
                    for k_min in (1, 2):
                        h, b = evaluate(a, k_min)
                        v = res.setdefault((w, D, use_opp, k_min), dict(ho=None, hn=[], bo=None, bn_all=[]))
                        if src == 0: v['ho'], v['bo'] = h.tolist(), b.tolist()
                        else: v['hn'].append(h); v['bn_all'].append(b.tolist())
            del inc
            print('w', w, 'src', src, flush=True)
        for key, v in res.items():
            if key[0] == w and isinstance(v['hn'], list): v['hn'] = np.mean(v['hn'], 0).tolist()
    # selection on the tuning half (MR + GRg), sealed rule 4.5
    idx = {g: [i for i, t in enumerate(TARGETS) if t['half'] == h and t['grp'] in g] for g, h in ()}
    def rec(best, T, sel): return float(np.mean([best[i] >= T for i in sel])) if sel else None
    def nrec(bn_all, T, sel): return float(np.mean([np.mean([b[i] >= T for i in sel]) for b in bn_all])) if sel else None
    tune = [i for i, t in enumerate(TARGETS) if t['half'] == 'tune' and t['grp'] in ('MR', 'GRg')]
    cands = []
    for key, v in res.items():
        for j, T in enumerate(TGRID):
            fdr = v['hn'][j] / max(v['ho'][j], 1)
            r_ = rec(v['bo'], T, tune); nr = nrec(v['bn_all'], T, tune)
            if fdr <= 0.10 and nr <= 0.15: cands.append((r_, T, key, fdr, nr))
    cands.sort(key=lambda x: (x[0], x[1]), reverse=True)
    sel = cands[0] if cands else None
    report = dict(n_targets=collections.Counter((t['grp'], t['half']) for t in TARGETS).most_common(), selected=None)
    report['n_targets'] = [[list(k), n] for k, n in report['n_targets']]
    if sel:
        r_, T, key, fdr, nr = sel; v = res[key]; j = list(TGRID).index(T)
        report['selected'] = dict(w=key[0], D=key[1], opp=key[2], k=key[3], T=int(T), tune_recall=r_, tune_null_recall=nr, fdr=fdr,
                                  links_obs=v['ho'][j], links_null=v['hn'][j])
        out = {}
        for g in ('MR', 'GRg', 'GRr'):
            for h in ('tune', 'test'):
                s_ = [i for i, t in enumerate(TARGETS) if t['half'] == h and t['grp'] == g]
                out[f'{g}|{h}'] = dict(n=len(s_), recall=rec(v['bo'], T, s_), null_recall=nrec(v['bn_all'], T, s_))
        report['held_out'] = out
        # V4: OPP on vs off at the selected setting, MR targets holding an opposed pair in their loci
        alt = res[(key[0], key[1], not key[2], key[3])]
        report['opp_on_off'] = dict(on=key[2], recall_sel=rec(v['bo'], T, [i for i, t in enumerate(TARGETS) if t['grp'] == 'MR']),
                                    recall_alt=rec(alt['bo'], T, [i for i, t in enumerate(TARGETS) if t['grp'] == 'MR']))
    report['frontier'] = [dict(recall=c[0], T=int(c[1]), setting=list(c[2]), fdr=round(c[3], 3), null_recall=round(c[4], 3)) for c in cands[:15]]
    json.dump(report, open(HERE / 'rev01.json', 'w'), ensure_ascii=False, indent=1, default=str)
    json.dump({'|'.join(map(str, k)): {kk: vv for kk, vv in v.items() if kk != 'bn_all'} for k, v in res.items()}, open(HERE / 'rev01-grid.json', 'w'))
    json.dump([dict(id=t['id'], grp=t['grp'], half=t['half']) for t in TARGETS], open(HERE / 'rev01-targets.json', 'w'))
    print(json.dumps(report, indent=1, default=str)[:4000])
