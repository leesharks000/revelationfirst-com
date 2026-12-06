"""REL-02 named-frame layer RELn (post hoc, not sealed; Lee's rulings 2026-12-06 11:00 and 11:01).
RELr let no proper name carry the rarity condition. That applied the received two-Johns distinction as a cleaning rule
and dropped structured relations in which a name fills a role (REL-02-RESULTS 4.3). RELn keeps (b), distinct relations,
and replaces (a): a proper name may carry the rarity condition when it fills the agent or patient slot of a matched frame
whose act is a predicate; a name carried only by the copula (ειμι, γιν) is the bare name and does not count. A name relation
counts once per (name, slot, act) in the pair, however many counterpart frames it meets. RELr's name list also took 56 roots
that collide with common words (αρνι, νυμφ, στεφαν, καρπ...); here a root counts as a name only where name uses outnumber common uses.
Same frames, same match rules, same null, same seed. Output rel02-named.json."""
import sys; sys.argv = [sys.argv[0]]
import json, random, collections, itertools
import rel02 as M, rel
R = lambda r: rel.ROOT.get(rel.norm(r['lemma']), rel.norm(r['lemma']))
_p = collections.Counter(R(r) for r in M.rows if r['type'] == 'proper'); _c = collections.Counter(R(r) for r in M.rows if r['type'] != 'proper')
# RELr took every root that is ever a name as a name; 56 roots collide with common words (αρνι, νυμφ, στεφαν, καρπ, καιν, ιουδα...).
# Here a root is a name only where its name uses outnumber its common uses.
PROPER = {k for k in _p if _p[k] > _c[k]}
COLLIDE = sorted(k for k in _p if _c[k] > 0)
COPULA = {'ειμι', 'γιν'}
base_rare = M.rare                                   # rel02's own rule, names allowed
def kept_of(t, w, FY, j, ag, v, pt):
    k = [x for x in (ag, v, pt) if x is not None]
    if t == 'EXCHANGE': k = [v, pt if w[-1] == FY[j][1] else ag]
    if t == 'TURN': k = [w[1], w[3]] + ([w[2]] if w[4] == 'pt' else [w[0]] if w[4] == 'ag' else [v])
    return k
def named_matches(FX, FY, IY):
    for t, i, j, w in M.matches(FX, FY, IY):        # rel02 rule: some kept root rare, names included
        ag, v, pt = FX[i][1], FX[i][2], FX[i][3]
        k = kept_of(t, w, FY, j, ag, v, pt)
        if any(base_rare(x) and x not in PROPER for x in k): yield t, i, j, w, False; continue
        acts = {v} | ({w[3]} if t == 'TURN' and w[4] != 'v' else set())
        if acts & COPULA: continue                    # the bare name: carried only by being
        yield t, i, j, w, True                        # a structured name relation
def sig(t, w): return (t,) + tuple(x for x in w if x not in ('pt', 'ag', 'v'))
def nsig(t, FX, i):                                   # once per rare name, slot and act
    ag, v, pt = FX[i][1], FX[i][2], FX[i][3]
    return ('NAMED',) + tuple((x, slot, v) for slot, x in (('agent', ag), ('patient', pt)) if x in PROPER and base_rare(x))
def run(F, loci=False):
    I = {b: M.index(F[b]) for b in M.BOOKS}; D = collections.defaultdict(dict)
    for X, Y in itertools.combinations(M.BOOKS, 2):
        for t, i, j, w, nm in named_matches(F[X], F[Y], I[Y]):
            s = nsig(t, F[X], i) if nm else sig(t, w); d = D[(X, Y)].setdefault(s, [nm, []])
            if loci: d[1].append(('%d:%d' % F[X][i][0], '%d:%d' % F[Y][j][0]))
    return D
obs = run(M.FR, loci=True); rng = random.Random(M.SEED); nul = collections.Counter()
for s in range(M.NULLS):
    F = {b: M.shuffled(M.FR[b], rng) for b in M.BOOKS}
    for k, v in run(F).items():
        for x, (nm, _) in v.items():
            if not nm: nul[(k, x[0])] += 1 / M.NULLS
            if nm: nul[(k, 'NAMED')] += 1 / M.NULLS
    print('null', s, flush=True)
types = ('KEEP', 'EXCHANGE', 'TURN', 'INVERT'); pairs = []; named = {}
for X, Y in itertools.combinations(M.BOOKS, 2):
    v = obs.get((X, Y), {}); o = collections.Counter(x[0] for x, (nm, _) in v.items() if not nm)
    nmd = [(x, l) for x, (nm, l) in v.items() if nm]
    pairs.append(dict(pair=f'{X}-{Y}', **{t: o[t] for t in types}, **{t + '_exp': round(nul[((X, Y), t)], 2) for t in types},
                      NAMED=len(nmd), NAMED_exp=round(nul[((X, Y), 'NAMED')], 2)))
    if nmd: named[f'{X}-{Y}'] = [dict(rel=' '.join(' '.join(r) for r in x[1:]), loci=l[:8], n=len(l)) for x, l in sorted(nmd)]
json.dump(dict(rule=__doc__, name_roots=sorted(PROPER), collisions=COLLIDE, pairs=pairs, named=named), open('rel02-named.json', 'w'), ensure_ascii=False, indent=0)
by = {p['pair']: p for p in pairs}
for k in ('JOH-RE', 'MT-RE', 'LU-RE', 'MR-RE', 'AC-RE', 'MT-JOH', 'LU-JOH', 'MR-JOH', 'MT-MR', 'GA-RE'):
    p = by[k]; print(k, 'all', sum(p[t] for t in types), round(sum(p[t + '_exp'] for t in types), 1), 'named', p['NAMED'], p['NAMED_exp'], 'total', sum(p[t] for t in types) + p['NAMED'], round(sum(p[t + '_exp'] for t in types) + p['NAMED_exp'], 1))
