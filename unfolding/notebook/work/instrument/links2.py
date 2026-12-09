"""LINKS v0.2 — the exploratory map as an evidence graph whose edges keep their witnesses (custody 5.19bj).
Lee, 2026-12-09 17:47–17:48 (all links gathered, weighted by the emergent whole; nothing excluded; never take an exact-match
result for a mapping), and the review he brought at 17:55 (ChatGPT, checked against the code before this was written: the kinds
of v0.1 mixed levels; v0.1 fixed units; leaving out one kind left its dependent evidence in; FRAMEX threw away which transform;
multiplying by context drowned isolated direct links; a shuffle inside chapters cannot test the book-to-chapter term).

COVERAGE (what this instrument can see; every result carries it):
  lexical      LEMMA (the same word, names included), ROOT (one root across part of speech and form, ROOT2), OPP (opposed
               families, rel.py's table on root ids), FIELD (a shared Louw-Nida subdomain)
  relational   PAIR (two roots held together), FRAME (a verb with doer A0 or receiver A1, MACULA frames; pronouns through referents)
  transform    on FRAME, each labelled: F_SAME, F_NEGATE (polarity turned), F_EXCHANGE (A0 and A1 exchanged, with or without the voice turned: the rest killed / the rest kill), F_VOICE (voice
               turned), F_OPPOSE (the verb replaced by its opposite); on lexical items, OPP
  span/scale   address: the verse. Lexical and PAIR are detected within one verse; FRAME arguments may lie in another verse
               (referents). Not yet seen: relations spanning verses as one unit, distributed or fused correspondences, sequence.
  not seen     reciprocity (X done as X was done), sequence and order, discontinuous anchors
DEPENDENCY GROUPS: LEX = {LEMMA, ROOT, OPP, FIELD, PAIR} (one lexical evidence base); FRM = {F_*} (one frame base).
SCORE (inspectable, additive): S(x,y) = sum_k w_k B_k(x,y) + lam_L C_L(x,y) + lam_G C_G(x,y).
  B_k   direct evidence of kind k: the rarity (ln N/df) of each matched item, summed; kept for every pair, whatever S does.
  w_k   a kind's weight: its LIFT, how much more of its evidence lies where the OTHER group's local context is strong than it
        does when Revelation's verse order is block-shifted (circular shifts of 37, 101 and 173 verses: local density and
        repetition kept, the alignment broken), normalized to mean 1.
  C_L   local context: the verses around x (two either side, same book) to the verses around y, from sum_k w_k B_k, bounded to
        [0, 1) as c/(c + median of positive c). C_G: x's book to y's chapter, bounded the same way.
  lam_L = lam_G = 0.5 of the median positive direct score: context can lift a link by at most that much; it cannot remove one.
WITNESS: witness(x, y) gives, kind by kind, the matched items with the Greek as printed, and for frames the transform with what is
kept and what changes. The matrices are rebuilt deterministically from MACULA and this file; they are not stored."""
import collections, math, pathlib, sys, json
import numpy as np, scipy.sparse as sp
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import items, relations as R
rel = items.rel
VERSION = 'links2 v0.2 (5.19bj)'
key = lambda cv: tuple(map(int, cv.split(':')))
ORDER = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM',
         'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'REV']
LEVEL = {'LEMMA': 'lexical', 'ROOT': 'lexical', 'OPP': 'lexical/transform', 'FIELD': 'lexical', 'PAIR': 'relational',
         'F_SAME': 'relational', 'F_NEGATE': 'transform', 'F_EXCHANGE': 'transform', 'F_VOICE': 'transform', 'F_OPPOSE': 'transform'}
GROUP = {k: ('LEX' if k in ('LEMMA', 'ROOT', 'OPP', 'FIELD', 'PAIR') else 'FRM') for k in LEVEL}
# ---- features
lex = {k: collections.defaultdict(set) for k in ('LEMMA', 'ROOT', 'FIELD', 'PAIR')}
form = collections.defaultdict(lambda: collections.defaultdict(list))   # verse -> item -> Greek forms, for witnesses
verses = set()
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); k = (bk, cv)
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['lemma'] in items.NEGATORS: continue
    verses.add(k); n = rel.norm(r['lemma'])
    lex['LEMMA'][k].add(n); form[k][('LEMMA', n)].append(r['text'])
    for x in items.rids(r['lemma']): lex['ROOT'][k].add(x); form[k][('ROOT', x)].append(r['text'])
    for d in rel.sub(n): lex['FIELD'][k].add(d); form[k][('FIELD', d)].append(r['text'])
for k in verses:
    rs = sorted(lex['ROOT'][k]); lex['PAIR'][k] = {(a, b) for i, a in enumerate(rs) for b in rs[i + 1:]}
NT = sorted(verses | set(R.FRAMES), key=lambda k: (ORDER.index(k[0]), key(k[1])))
RV = [k for k in NT if k[0] == 'REV']; N = len(NT)
ix = {k: i for i, k in enumerate(NT)}; jx = {k: j for j, k in enumerate(RV)}
# opposition partners on root ids
roots_with_side = [x for x in items._side]
PART = collections.defaultdict(set)
for a in roots_with_side:
    for b in roots_with_side:
        if a != b and items.opposed(a, b): PART[a].add(b)
SW = {'A0': 'A1', 'A1': 'A0'}
def frame_keys(k, kind, side):
    out = set()
    for (v, role, a, pol, voice) in R.FRAMES.get(k, ()):
        if side == 'A' or kind == 'F_SAME': out.add((v, role, a, pol, voice))
        elif kind == 'F_NEGATE': out.add((v, role, a, not pol, voice))
        elif kind == 'F_EXCHANGE': out.add((v, SW[role], a, pol, voice)); out.add((v, SW[role], a, pol, 'P' if voice == 'A' else 'A'))
        elif kind == 'F_VOICE': out.add((v, role, a, pol, 'P' if voice == 'A' else 'A'))
        elif kind == 'F_OPPOSE':
            for u in PART.get(v, ()): out.add((u, role, a, pol, voice))
    return out
fdf = collections.Counter(tuple(sorted((f[0], f[2]))) for k in NT for f in R.FRAMES.get(k, ()))
def sparse(rows_feats, fid):
    rows, cols = [], []
    for i, fs in rows_feats:
        for f in fs:
            if f in fid: rows.append(i); cols.append(fid[f])
    return sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(rows_feats), len(fid)))
B = {}
for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR'):
    df = collections.Counter(f for k in NT for f in lex[kind].get(k, ()))
    fid = {f: i for i, f in enumerate(df)}; idf = np.array([math.log(N / df[f]) for f in fid])
    A = sparse([(i, lex[kind].get(k, ())) for i, k in enumerate(NT)], fid); Bm = A[[ix[k] for k in RV]]
    B[kind] = (A @ sp.diags(idf) @ Bm.T).toarray()
    if kind == 'ROOT':
        oi, oj = [], []
        for a, ps in PART.items():
            for b in ps:
                if a in fid and b in fid: oi.append(fid[a]); oj.append(fid[b])
        O = sp.csr_matrix((np.ones(len(oi)), (oi, oj)), shape=(len(fid), len(fid)))
        B['OPP'] = (A @ sp.diags(idf) @ O @ Bm.T).toarray()
for kind in ('F_SAME', 'F_NEGATE', 'F_EXCHANGE', 'F_VOICE', 'F_OPPOSE'):
    feats_a = [(i, frame_keys(k, kind, 'A')) for i, k in enumerate(NT)]
    feats_b = [(j, frame_keys(k, kind, 'B')) for j, k in enumerate(RV)]
    allf = {f for _, fs in feats_a for f in fs} | {f for _, fs in feats_b for f in fs}
    fid = {f: i for i, f in enumerate(allf)}
    w = np.array([math.log(N / max(1, fdf[tuple(sorted((f[0], f[2])))])) for f in fid])
    B[kind] = (sparse(feats_a, fid) @ sp.diags(w) @ sparse(feats_b, fid).T).toarray()
KINDS = list(LEVEL)
for kind in KINDS:
    for k in RV: B[kind][ix[k], jx[k]] = 0   # no verse links to itself
    B[kind] = B[kind] / B[kind].sum()          # equal mass to begin (comparability), raw rarities kept in witnesses
# ---- context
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
def bound(c):
    pos = c[c > 0]
    return c / (c + (np.median(pos) if pos.size else 1.0))
def local(D): return bound(KN @ D @ KR.T)
def globl(D): return bound(Bk.T @ (Bk @ D @ Ch) @ Ch.T)
def shift(M, s): return np.roll(M, s, axis=1)
SHIFTS = (37, 101, 173)
w = {k: 1.0 for k in KINDS}; history = []
for rnd in range(5):
    lift = {}
    for g in ('LEX', 'FRM'):
        other = sum(w[k] * B[k] for k in KINDS if GROUP[k] != g)
        CL = local(other)
        for k in [k for k in KINDS if GROUP[k] == g]:
            obs = float((B[k] * CL).sum())
            bg = np.mean([float((shift(B[k], s) * CL).sum()) for s in SHIFTS])
            lift[k] = obs / bg if bg > 0 else 1.0
    m = sum(lift.values()) / len(lift)
    w = {k: lift[k] / m for k in KINDS}
    history.append({'lift': {k: round(v, 3) for k, v in lift.items()}, 'w': {k: round(v, 3) for k, v in w.items()}})
D = sum(w[k] * B[k] for k in KINDS)
scale = float(np.median(D[D > 0]))
LAM_L = LAM_G = 0.5
CL, CG = local(D), globl(D)
S = D + LAM_L * scale * CL + LAM_G * scale * CG
def witness(x, y):
    """x a NT verse key, y a Revelation verse key: what links them, kind by kind, with the Greek as printed."""
    out = {}
    for kind in ('LEMMA', 'ROOT', 'FIELD'):
        sh = lex[kind].get(x, set()) & lex[kind].get(y, set())
        if sh: out[kind] = [{'item': str(f), 'x': form[x][(kind, f)], 'y': form[y][(kind, f)], 'rarity': round(math.log(N / sum(1 for k in NT if f in lex[kind].get(k, ()))), 2)} for f in sorted(sh, key=str)]
    sh = lex['PAIR'].get(x, set()) & lex['PAIR'].get(y, set())
    if sh: out['PAIR'] = [list(p) for p in sorted(sh)]
    op = [(a, b) for a in lex['ROOT'].get(x, ()) for b in lex['ROOT'].get(y, ()) if b in PART.get(a, ())]
    if op: out['OPP'] = [{'x': form[x][('ROOT', a)], 'y': form[y][('ROOT', b)], 'roots': [a, b]} for a, b in op]
    fr = []
    for f in R.FRAMES.get(x, ()):
        for g in R.FRAMES.get(y, ()):
            v1, r1, a1, p1, x1 = f; v2, r2, a2, p2, x2 = g
            if a1 != a2: continue
            t = None; kept, changed = [], []
            if v1 == v2 and r1 == r2 and p1 == p2 and x1 == x2: t = 'F_SAME'
            elif v1 == v2 and r1 == r2 and x1 == x2 and p1 != p2: t, changed = 'F_NEGATE', ['polarity']
            elif v1 == v2 and r1 != r2 and p1 == p2: t, changed = 'F_EXCHANGE', (['role'] if x1 == x2 else ['role', 'voice'])
            elif v1 == v2 and r1 == r2 and p1 == p2 and x1 != x2: t, changed = 'F_VOICE', ['voice']
            elif v2 in PART.get(v1, ()) and r1 == r2: t, changed = 'F_OPPOSE', ['verb to its opposite']
            if t:
                kept = [n for n, a, b in (('verb', v1, v2), ('role', r1, r2), ('argument', a1, a2), ('polarity', p1, p2), ('voice', x1, x2)) if a == b]
                fr.append({'transform': t, 'x': f, 'y': g, 'kept': kept, 'changed': changed})
    if fr: out['FRAME'] = fr
    return out
def contributions(x, y):
    i, j = ix[x], jx[y]
    return {'direct': {k: round(float(w[k] * B[k][i, j] / scale), 3) for k in KINDS if B[k][i, j] > 0},
            'local_context': round(float(LAM_L * CL[i, j]), 3), 'global_context': round(float(LAM_G * CG[i, j]), 3),
            'S_over_median_direct': round(float(S[i, j] / scale), 3)}
def rank(M, x, y):
    r = M[ix[x]]; return int((r > r[jx[y]]).sum() + 1)
if __name__ == '__main__':
    print(VERSION); print('kind weights by round (lift against block-shifted Revelation, from the other group):')
    for h in history: print('  ', h['w'])
    checks = {}
    for a, b, label in [(('EPH', '1:1'), ('REV', '2:1'), 'Ephesus in Ephesus'), (('EPH', '1:1'), ('REV', '1:11'), 'Ephesus in the list'),
                        (('COL', '4:16'), ('REV', '3:14'), 'Laodicea named'), (('COL', '4:16'), ('REV', '1:11'), 'Laodicea in the list'),
                        (('LUK', '13:16'), ('REV', '20:3'), 'bound/loosed'), (('MAT', '22:6'), ('REV', '19:21'), 'the rest killed, voice turned'),
                        (('JHN', '5:35'), ('REV', '18:23'), 'the lamp'), (('1TH', '5:2'), ('REV', '3:3'), 'the thief'), (('1TH', '4:3'), ('REV', '2:21'), 'πορνεία')]:
        checks[label] = {'pair': [' '.join(a), ' '.join(b)], 'rank_direct': rank(D, a, b), 'rank_S': rank(S, a, b),
                         'contributions': contributions(a, b), 'witness': witness(a, b)}
        c = checks[label]; print(f"{label:<30} direct rank {c['rank_direct']:>3}  S rank {c['rank_S']:>3}  kinds {sorted(c['contributions']['direct'])}")
    import itertools
    LAY = {'letter': [((2, 1), (2, 7)), ((2, 8), (2, 11)), ((2, 12), (2, 17)), ((2, 18), (2, 29)), ((3, 1), (3, 6)), ((3, 7), (3, 13)), ((3, 14), (3, 22))],
           'seal': [((6, 1), (6, 2)), ((6, 3), (6, 4)), ((6, 5), (6, 6)), ((6, 7), (6, 8)), ((6, 9), (6, 11)), ((6, 12), (7, 17)), ((8, 1), (8, 5))],
           'trumpet': [((8, 7), (8, 7)), ((8, 8), (8, 9)), ((8, 10), (8, 11)), ((8, 12), (8, 13)), ((9, 1), (9, 12)), ((9, 13), (11, 14)), ((11, 15), (11, 19))],
           'bowl': [((16, 2), (16, 2)), ((16, 3), (16, 3)), ((16, 4), (16, 7)), ((16, 8), (16, 9)), ((16, 10), (16, 11)), ((16, 12), (16, 16)), ((16, 17), (16, 21))]}
    U = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}
    names = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
    bench = {}
    for lab, lays in (('letters', ['letter']), ('four sevens', list(LAY))):
        T = np.zeros((7, 7))
        for a_, (u, bks) in enumerate(U.items()):
            rows = [i for i, k in enumerate(NT) if k[0] in bks]
            for l in lays:
                for j, (lo, hi) in enumerate(LAY[l]):
                    cols = [jx[k] for k in RV if lo <= key(k[1]) <= hi]
                    T[a_, j] += S[np.ix_(rows, cols)].sum()
        Lr = np.log(T / (T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()))
        best = max(itertools.permutations(range(7)), key=lambda p: sum(Lr[i, p[i]] for i in range(7)))
        bench[lab] = {'assignment': {u: names[best[i]] for i, u in enumerate(U)}, 'log_obs_over_exp': {u: dict(zip(names, map(lambda z: round(float(z), 3), Lr[i]))) for i, u in enumerate(U)}}
        print(lab, bench[lab]['assignment'])
    json.dump({'version': VERSION, 'development_benchmark_not_acceptance': bench, 'coverage': __doc__.split('COVERAGE')[1].split('DEPENDENCY')[0].strip(), 'weights_by_round': history,
               'lambda': {'local': LAM_L, 'global': LAM_G}, 'median_direct': scale, 'checks': checks},
              open(H / 'links2-summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
