"""REL-02: the relational grain. Units are relations, not words: MACULA's frames (agent A0, verb, patient A1, second
patient A2), pronouns resolved through MACULA's referent column. Two frames in two books are related by the relation
they hold, wherever they stand (no sequence):
  KEEP      the same agent, verb and patient (all filled slots equal; at least two filled)
  EXCHANGE  the same verb and one argument kept, the other argument filled differently (the bearer or the object exchanged)
  TURN      one slot opposed (opp-curated.tsv) and one other slot equal (the act turned with its patient or agent kept;
            or the agent or patient turned with the act kept)
  INVERT    the same verb, agent and patient swapped
Null: within each book, agents permuted among the book's frames and patients among its frames (verbs fixed). Each book
keeps its vocabulary, its verbs and its role counts; who does what to whom becomes chance.
Sealed beforehand: SEAL-REL-02.md."""
import sys, csv, re, json, math, random, hashlib, collections, itertools, pathlib
sys.argv = [sys.argv[0]]
HERE = pathlib.Path(__file__).resolve().parent
import cfg as C, rel
TSV = C.TSV
RAREMAX = 300; NULLS = 10; SEED = 20261205

tok = {}; rows = []
for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'):
    tok[r['xml:id']] = r; rows.append(r)
def root_of(i, depth=0):
    r = tok.get(i)
    if r is None: return None
    if r['referent'] and depth < 4 and r['class'] in ('pron', 'det', ''):
        x = root_of(r['referent'].split()[0], depth + 1)
        if x: return x
    l = rel.norm(r['lemma']); return rel.ROOT.get(l, l)
def ref(r):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref']); return rel.BK[m.group(1)], (int(m.group(2)), int(m.group(3)))

FR = collections.defaultdict(list)       # book -> [(verse, ag, v, pt)]
for r in rows:
    if not r['frame'] or r['class'] != 'verb': continue
    slots = dict(x.split(':', 1) for x in r['frame'].split() if ':' in x)
    ag = slots.get('A0'); pt = slots.get('A1') or slots.get('A2')
    ag = root_of(re.split('[;,]', ag)[0]) if ag else (root_of(r['subjref'].split()[0]) if r['subjref'] else None)
    pt = root_of(re.split('[;,]', pt)[0]) if pt else None
    v = rel.ROOT.get(rel.norm(r['lemma']), rel.norm(r['lemma']))
    if ag is None and pt is None: continue
    b, cv = ref(r); FR[b].append((cv, ag, v, pt))
BOOKS = list(C.books)
dfr = C.df
OPP = collections.defaultdict(set)
for line in open(HERE / 'opp-curated.tsv', encoding='utf-8'):
    if line.startswith('#') or not line.strip(): continue
    a, b, _ = line.split('\t'); OPP[a].add(b); OPP[b].add(a)
rare = lambda x: x is not None and dfr.get(x, 10**9) <= RAREMAX

def index(F):
    """keys for matching: (v, ag, pt) full; (v, ag, *) ; (v, *, pt); opposed variants"""
    I = collections.defaultdict(list)
    for n, (cv, ag, v, pt) in enumerate(F):
        if ag: I[('VA', v, ag)].append(n)
        if pt: I[('VP', v, pt)].append(n)
        I[('VAP', v, ag, pt)].append(n)
        if ag and pt: I[('INV', v, pt, ag)].append(n)
    return I

def matches(FX, FY, IY):
    """yield (type, i, j) for frames i in X, j in Y; each pair once, strongest type first"""
    seen = set()
    for i, (cv, ag, v, pt) in enumerate(FX):
        cand = []
        if ag and pt:
            for j in IY.get(('VAP', v, ag, pt), ()): cand.append(('KEEP', j, (ag, v, pt)))
            for j in IY.get(('INV', v, ag, pt), ()):
                if ag != pt: cand.append(('INVERT', j, (ag, v, pt)))
        for o in OPP.get(v, ()):                       # the act turned, an argument kept
            if pt:
                for j in IY.get(('VP', o, pt), ()): cand.append(('TURN', j, (ag, v, pt, o, 'pt')))
            if ag:
                for j in IY.get(('VA', o, ag), ()): cand.append(('TURN', j, (ag, v, pt, o, 'ag')))
        for o in OPP.get(ag, ()) if ag else ():        # the agent turned, the act kept
            for j in IY.get(('VA', v, o), ()): cand.append(('TURN', j, (ag, v, pt, o, 'v')))
        for o in OPP.get(pt, ()) if pt else ():        # the patient turned, the act kept
            for j in IY.get(('VP', v, o), ()): cand.append(('TURN', j, (ag, v, pt, o, 'v')))
        if ag:
            for j in IY.get(('VA', v, ag), ()):
                pj = FY[j][3]
                if pt and pj and pj != pt: cand.append(('EXCHANGE', j, (ag, v, pt, pj)))
        if pt:
            for j in IY.get(('VP', v, pt), ()):
                aj = FY[j][1]
                if ag and aj and aj != ag: cand.append(('EXCHANGE', j, (ag, v, pt, aj)))
        for t, j, w in cand:
            if (i, j) in seen: continue
            # informative: at least one of the kept roots rare
            kept = [x for x in (ag, v, pt) if x is not None]
            if t == 'EXCHANGE':
                kept = [v, pt if w[-1] == FY[j][1] else ag]
            if t == 'TURN':
                kept = [w[1], w[3]] + ([w[2]] if w[4] == 'pt' else [w[0]] if w[4] == 'ag' else [v])
            if not any(rare(x) for x in kept): continue
            seen.add((i, j)); yield t, i, j, w

def shuffled(F, rng):
    ags = [x[1] for x in F if x[1] is not None]; pts = [x[3] for x in F if x[3] is not None]
    rng.shuffle(ags); rng.shuffle(pts); ia = iter(ags); ip = iter(pts)
    return [(cv, next(ia) if ag is not None else None, v, next(ip) if pt is not None else None) for cv, ag, v, pt in F]

# ---- targets (REV-01's, same split)
import rev01 as R
TG = []
for t in R.TARGETS:
    ga = set(); gb = set()
    for key in t['keys']:
        ga.add(C.order[key // R.N]); gb.add(C.order[key % R.N])
    TG.append(dict(id=t['id'], grp=t['grp'], half=t['half'], A=ga, B=gb))

def run(F):
    I = {b: index(F[b]) for b in BOOKS}
    cnt = collections.Counter(); hits = collections.defaultdict(list)
    loc = {}
    for X, Y in itertools.combinations(BOOKS, 2):
        for t, i, j, w in matches(F[X], F[Y], I[Y]):
            cnt[(X, Y, t)] += 1
            hits[(X, Y)].append((t, F[X][i][0], F[Y][j][0], w))
    rec = []
    for tg in TG:
        ok = set()
        books_a = {k[0] for k in tg['A']}; books_b = {k[0] for k in tg['B']}
        for X in books_a:
            for Y in books_b:
                key, flip = ((X, Y), False) if BOOKS.index(X) < BOOKS.index(Y) else ((Y, X), True)
                for t, cx, cy, w in hits.get(key, ()):
                    a, b = (cy, cx) if flip else (cx, cy)
                    if (X, a) in tg['A'] and (Y, b) in tg['B']: ok.add(t)
        rec.append(sorted(ok))
    return cnt, hits, rec

if __name__ == '__main__':
    print('frames', sum(len(v) for v in FR.values()), flush=True)
    cnt, hits, rec = run(FR)
    print('observed matches', sum(cnt.values()), flush=True)
    rng = random.Random(SEED); ncnt = collections.Counter(); nrec = []
    for s in range(NULLS):
        F = {b: shuffled(FR[b], rng) for b in BOOKS}
        c, _, r_ = run(F)
        for k, v in c.items(): ncnt[k] += v / NULLS
        nrec.append(r_); print('null', s, flush=True)
    types = ('KEEP', 'EXCHANGE', 'TURN', 'INVERT')
    tot = {t: dict(obs=sum(v for k, v in cnt.items() if k[2] == t), exp=round(sum(v for k, v in ncnt.items() if k[2] == t), 1)) for t in types}
    pairs = []
    for X, Y in itertools.combinations(BOOKS, 2):
        row = dict(pair=f'{X}-{Y}', nx=len(FR[X]), ny=len(FR[Y]))
        for t in types: row[t] = cnt[(X, Y, t)]; row[t + '_exp'] = round(ncnt[(X, Y, t)], 2)
        o = sum(cnt[(X, Y, t)] for t in types); e = sum(ncnt[(X, Y, t)] for t in types)
        row.update(obs=o, exp=round(e, 2), excess=round(o - e, 1), ratio=round((o + .5) / (e + .5), 2))
        pairs.append(row)
    pairs.sort(key=lambda r: -r['excess'])
    out = dict(totals=tot, recall={}, pairs=pairs)
    for g in ('MR', 'GRg', 'GRr'):
        for h in ('tune', 'test', 'all'):
            sel = [i for i, t in enumerate(TG) if t['grp'] == g and (h == 'all' or t['half'] == h)]
            if not sel: continue
            r_any = sum(1 for i in sel if rec[i]) / len(sel)
            n_any = sum(sum(1 for i in sel if nr[i]) / len(sel) for nr in nrec) / NULLS
            by = {t: sum(1 for i in sel if t in rec[i]) / len(sel) for t in types}
            nby = {t: round(sum(sum(1 for i in sel if t in nr[i]) / len(sel) for nr in nrec) / NULLS, 3) for t in types}
            out['recall'][f'{g}|{h}'] = dict(n=len(sel), recall=round(r_any, 3), null=round(n_any, 3), by_type={t: round(by[t], 3) for t in types}, null_by_type=nby)
    json.dump(out, open(HERE / 'rel02.json', 'w'), ensure_ascii=False, indent=1)
    with open(HERE / 'rel02-matches.jsonl', 'w', encoding='utf-8') as f:
        for (X, Y), L in hits.items():
            for t, cx, cy, w in L:
                f.write(json.dumps(dict(X=X, Y=Y, type=t, x=f'{cx[0]}:{cx[1]}', y=f'{cy[0]}:{cy[1]}', w=w), ensure_ascii=False) + '\n')
    json.dump([dict(id=t['id'], grp=t['grp'], half=t['half'], types=rec[i]) for i, t in enumerate(TG)], open(HERE / 'rel02-targets.json', 'w'))
    print(json.dumps(tot)); print(json.dumps(out['recall'], indent=0)[:3000])
