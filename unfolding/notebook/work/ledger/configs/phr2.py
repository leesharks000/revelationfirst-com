"""PHR-02: the phrase-grain finder, repaired. Sealed beforehand: SEAL-PHR-02.md (sha256 7dd2db98…).
Changes from PHR-01 (phr.py): strict OPP (SEAL-PHR-02 §2.1); coverage in distinct units (§2.2); Swete tlg006 read as Joshua (§2.3).
The New Testament's books against every book of the NT, Swete's Septuagint, Philo and Josephus.
Content words in order (common words kept); slots SAME or OPP; undirected."""
import sys, pathlib, math, random, collections, json, re
HERE = pathlib.Path(__file__).resolve().parent
sys.argv = [sys.argv[0]]
import cfg_multi as M          # loads units (roots in order) for all four corpora; re-used, not re-run
import cfg as C1               # the opposition between roots (rel.py's list and the privative rule)

SPAN = 8; MINSLOT = 3; S = 16.0; RAREMAX = 200; BIGMAX = 300; NULLS = 6
books = M.books; N = M.N
# token streams: book -> list of (unit index, root)
tok = {b: [(i, r) for i, (_, rs) in enumerate(v) for r in rs] for b, v in books.items()}
dfu = collections.Counter(r for v in books.values() for _, rs in v for r in set(rs))
idf = lambda r: math.log(N / dfu[r])
bdf = collections.Counter()
for b, T in tok.items():
    seen = collections.defaultdict(set)
    for k in range(len(T)):
        for d in (1, 2, 3):
            if k + d < len(T): seen[(T[k][1], T[k + d][1])].add(T[k][0])
    for bg, us in seen.items(): bdf[bg] += len(us)
OPP = C1.opp
NT = [b for b in books if b.startswith('NT:')]
rank = {b: n for n, b in enumerate(books)}

ALLR = sorted(dfu)
BINS = collections.defaultdict(list)
for r in ALLR: BINS[min(12, int(math.log2(dfu[r])))].append(r)
def relabel_map(rng):
    out = {}
    for b in books:
        m = {}
        for k, L in BINS.items():
            P = L[:]; rng.shuffle(P); m.update(zip(L, P))
        out[b] = m
    return out

def stream(b, relab):
    """(unit, label, original root): the seed filter always reads the original bigram's frequency."""
    T = tok[b]
    return [(i, r, r) for i, r in T] if relab is None else [(i, relab[b][r], r) for i, r in T]

def index_nt(relab):
    """NT book -> {bigram: [k]} with OPP variants (key carries 'O')."""
    IX = {}
    for b in NT:
        T = stream(b, relab); ix = collections.defaultdict(list)
        for k in range(len(T)):
            for d in (1, 2, 3):
                if k + d >= len(T): break
                a, c = T[k][1], T[k + d][1]
                if bdf[(T[k][2], T[k + d][2])] > BIGMAX: continue
                ix[(a, c, '')].append((k, k + d))
                for o in OPP.get(a, ()): ix[(o, c, 'O')].append((k, k + d))
                for o in OPP.get(c, ()): ix[(a, o, 'O')].append((k, k + d))
        IX[b] = ix
    return IX

def find(relab=None, keep=False):
    IX = index_nt(relab)
    out = {}
    for X in NT:
        TX = stream(X, relab); ix = IX[X]
        for Y in books:
            if Y == X or (Y.startswith('NT:') and rank[Y] < rank[X]): continue
            TY = stream(Y, relab); hits = []
            for k in range(len(TY)):
                for d in (1, 2, 3):
                    if k + d >= len(TY): break
                    a, c = TY[k][1], TY[k + d][1]
                    for tag in ('', 'O'):
                        for (p, q) in ix.get((a, c, tag), ()):
                            hits.append((p, q, k, k + d, tag))
            if not hits: continue
            hits.sort(); boxes = []; active = []
            for h in hits:
                active = [bx for bx in active if h[0] - bx[0] < SPAN]
                for bx in active:
                    if max(bx[3], h[3]) - min(bx[2], h[2]) < SPAN and h[1] - bx[0] < SPAN:
                        bx[4].append(h); bx[2] = min(bx[2], h[2]); bx[3] = max(bx[3], h[3]); break
                else:
                    nb = [h[0], h[1], h[2], h[3], [h]]; boxes.append(nb); active.append(nb)
            res = []
            for bx in boxes:
                hx = max(h[1] for h in bx[4])
                Xset = {TX[p][1] for p in range(bx[0], hx + 1)}
                Yset = {TY[k][1] for k in range(bx[2], bx[3] + 1)}
                same_s, opp_s, pairs_o = set(), set(), []
                for (p, q, k1, k2, tag) in bx[4]:
                    if not tag:
                        same_s.update((p, q)); continue
                    # which side is opposed: the side whose labels differ
                    if TX[p][1] == TY[k1][1]: eq, op, yo = p, q, k2
                    else: eq, op, yo = q, p, k1
                    a, o = TX[op][1], TY[yo][1]
                    if a in Yset or o in Xset: continue          # strict rule, SEAL-PHR-02 §2.1
                    same_s.add(eq); opp_s.add(op); pairs_o.append((TX[op][2], TY[yo][2]))
                opp_s -= same_s
                slots = sorted(same_s | opp_s)
                if len(slots) < MINSLOT or len(same_s) < 2: continue
                orig = [TX[p][2] for p in slots]
                if min(dfu[r] for r in orig) > RAREMAX: continue
                sc = sum(idf(r) for r in set(orig))
                if sc < S: continue
                xu = sorted({TX[p][0] for p in slots}); yk = sorted({h[2] for h in bx[4]} | {h[3] for h in bx[4]})
                yu = sorted({TY[k][0] for k in yk})
                d = dict(opp=bool(opp_s), xu=xu, yu=yu)
                if keep:
                    d.update(x=books[X][xu[0]][0], x2=books[X][xu[-1]][0], y=books[Y][yu[0]][0], y2=books[Y][yu[-1]][0],
                             roots=orig, oppairs=pairs_o if opp_s else [], score=round(sc, 1))
                res.append(d)
            if res: out[(X, Y)] = res
    return out

LAB = lambda b: 'LXX:Joshua' if b == 'LXX:The_Old_Testament_in_Greek' else b

if __name__ == '__main__':
    obs = find(keep=True)
    print('observed links', sum(len(v) for v in obs.values()), flush=True)
    random.seed(20261205)
    nul = collections.defaultdict(lambda: [0.0, 0.0, 0.0]); nul_opp = 0.0; nul_plain = 0.0
    for s_ in range(NULLS):
        L = find(relabel_map(random))
        for p, v in L.items():
            nul[p][0] += len(v) / NULLS
            nul[p][1] += len({u for x in v for u in x['xu']}) / NULLS
            nul[p][2] += len({u for x in v for u in x['yu']}) / NULLS
            nul_opp += sum(1 for x in v if x['opp']) / NULLS; nul_plain += sum(1 for x in v if not x['opp']) / NULLS
        print('null', s_, flush=True)
    obs_opp = sum(1 for v in obs.values() for x in v if x['opp']); obs_plain = sum(1 for v in obs.values() for x in v if not x['opp'])
    rows = []
    for p in set(obs) | set(nul):
        v = obs.get(p, []); e = nul[p] if p in nul else [0.0, 0.0, 0.0]
        cx = len({u for x in v for u in x['xu']}); cy = len({u for x in v for u in x['yu']})
        rows.append(dict(X=LAB(p[0]), Y=LAB(p[1]), nx=len(books[p[0]]), ny=len(books[p[1]]), obs=len(v), exp=round(e[0], 2),
                         cov_x=cx, cov_x_exp=round(e[1], 2), cov_y=cy, cov_y_exp=round(e[2], 2),
                         opp=sum(1 for x in v if x['opp']), ratio=round((len(v) + 0.5) / (e[0] + 0.5), 2)))
    rows.sort(key=lambda r: -r['ratio'])
    json.dump(dict(params=dict(SPAN=SPAN, MINSLOT=MINSLOT, S=S, RAREMAX=RAREMAX, BIGMAX=BIGMAX, NULLS=NULLS, OPP='strict'),
                   opp=dict(obs=obs_opp, exp=round(nul_opp, 1)), plain=dict(obs=obs_plain, exp=round(nul_plain, 1)), pairs=rows),
              open(HERE / 'phr02.json', 'w'), ensure_ascii=False, indent=0)
    with open(HERE / 'phr02-links.jsonl', 'w', encoding='utf-8') as f:
        for p, v in obs.items():
            for x in v:
                x = {k: x[k] for k in x if k not in ('xu', 'yu')}
                f.write(json.dumps(dict(X=LAB(p[0]), Y=LAB(p[1]), **x), ensure_ascii=False) + '\n')
    print('done', obs_opp, round(nul_opp, 1), obs_plain, round(nul_plain, 1))
