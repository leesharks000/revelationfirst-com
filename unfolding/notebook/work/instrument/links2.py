"""LINKS v0.3 (5.19bk; v0.2 was 5.19bj) — the exploratory map as an evidence graph whose edges keep their witnesses (custody 5.19bj).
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
  span/scale   address: the verse. Lexical and PAIR within one verse; FRAME arguments may lie in another verse (referents);
               SPAN (v0.3): two roots with one in the verse and the other in the verse before or after (same book), matched to a
               pair held in one verse or spread the same way on the other side: a relation distributed in one text and fused in
               the other, or distributed in both. RECIP (v0.3): reciprocity, X done as X was done (a root repeated in the verse
               with ὡς, καθώς, καθάπερ, ὥσπερ or ἀντί), matched on the verse's verbs, labelled same or negated (repay as repaid,
               commanded at Rev 18:6; evil for evil, forbidden at 1 Thess 5:15).
  not seen     spans wider than three verses, sequence and order, discontinuous anchors
DEPENDENCY GROUPS: LEX = {LEMMA, ROOT, OPP, FIELD, PAIR, SPAN} (one lexical base); FRM = {F_*} (frames); REC = {RECIP}.
GLOBAL TERM (v0.3): kept only if it carries signal: its lift against Revelation's chapters rolled by 3, 7 and 11 must exceed
1.05; otherwise lam_G = 0. Decided before the run.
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
VERSION = 'links2 v0.4 (2026-12-14)'
key = lambda cv: tuple(map(int, cv.split(':')))
ORDER = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM',
         'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'REV']
LEVEL = {'LEMMA': 'lexical', 'ROOT': 'lexical', 'OPP': 'lexical/transform', 'FIELD': 'lexical', 'PAIR': 'relational', 'SPAN': 'relational (distributed/fused)', 'RECIP': 'relational (reciprocity)',
         'F_SAME': 'relational', 'F_NEGATE': 'transform', 'NEGV': 'relational (the act negated in both)', 'F_FIELD': 'transform (verb by subdomain)', 'F_EXCHANGE': 'transform', 'F_VOICE': 'transform', 'F_OPPOSE': 'transform'}
GROUP = {k: ('LEX' if k in ('LEMMA', 'ROOT', 'OPP', 'FIELD', 'PAIR', 'SPAN') else 'REC' if k == 'RECIP' else 'FRM') for k in LEVEL}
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
# SPAN: cross-verse pairs; RECIP: reciprocal verses' verbs with polarity
XP = {}
for i, k in enumerate(NT):
    nb = [NT[j] for j in (i - 1, i + 1) if 0 <= j < N and NT[j][0] == k[0]]
    a = lex['ROOT'].get(k, set()); b = set().union(*[lex['ROOT'].get(x, set()) for x in nb]) if nb else set()
    XP[k] = {tuple(sorted((x, y))) for x in a for y in b - a}
RECIP = collections.defaultdict(set); EXCH = {'ὡς', 'καθώς', 'καθάπερ', 'ὥσπερ', 'ἀντί'}
_seq = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); _seq[(bk, cv)].append(r)
for k, ws in _seq.items():
    cnt = collections.Counter(x for w_ in ws if w_['class'] in ('noun', 'verb', 'adj', 'adv') for x in items.rids(w_['lemma']))
    if not (any(c >= 2 for c in cnt.values()) and any(w_['lemma'] in EXCH for w_ in ws)): continue
    for i, w_ in enumerate(ws):
        if w_['class'] == 'verb':
            RECIP[k].add((min(items.rids(w_['lemma'])), any(z['lemma'] in items.NEGATORS for z in ws[max(0, i - 4):i])))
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
pdf = collections.Counter(p for k in NT for p in lex['PAIR'].get(k, set()) | XP.get(k, set()))
pidf = lambda p: math.log(N / max(1, pdf[p]))
vdf = collections.Counter(v for k in NT for (v, _) in RECIP.get(k, ()))
# v0.4: NEGV, the same act under negation in both (refused or forbidden: 2 John 12, 3 John 13 / Rev 10:4), with the
# infinitive taking its clause's negation (relations.polarity); F_FIELD, a frame held with the verb replaced by one of its
# Louw-Nida subdomain, the role and the argument kept (synonymy carried by a relation, not by a word alone).
ndf = collections.Counter(v for k in NT for v in R.NEGACTS.get(k, ()))
def ffield_keys(k):
    out = set()
    for (v, role, a, pol, voice) in R.FRAMES.get(k, ()):
        for d in R.SUBS.get(v, ()): out.add((d, role, a, pol))
    return out
FFK = {k: ffield_keys(k) for k in NT}
ffdf = collections.Counter(f for k in NT for f in FFK[k])
def _mm(fa, fb, idf_of):
    allf = {f for _, fs in fa for f in fs} | {f for _, fs in fb for f in fs}
    fid = {f: i for i, f in enumerate(allf)}; wv = np.array([idf_of(f) for f in fid])
    return (sparse(fa, fid) @ sp.diags(wv) @ sparse(fb, fid).T).toarray()
def raw(cols):
    """v0.4: unnormalized direct evidence of every kind, every NT verse (rows) against the verse keys in cols (columns).
    links2 to v0.3.1 had Revelation's 405 verses as the only column set; any set may now stand there (symmetry)."""
    jc = {k: j for j, k in enumerate(cols)}; out = {}
    for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR'):
        df = collections.Counter(f for k in NT for f in lex[kind].get(k, ()))
        fid = {f: i for i, f in enumerate(df)}; idf = np.array([math.log(N / df[f]) for f in fid])
        A = sparse([(i, lex[kind].get(k, ())) for i, k in enumerate(NT)], fid); Bm = A[[ix[k] for k in cols]]
        out[kind] = (A @ sp.diags(idf) @ Bm.T).toarray()
        if kind == 'ROOT':
            oi, oj = [], []
            for a, ps in PART.items():
                for b in ps:
                    if a in fid and b in fid: oi.append(fid[a]); oj.append(fid[b])
            O = sp.csr_matrix((np.ones(len(oi)), (oi, oj)), shape=(len(fid), len(fid)))
            out['OPP'] = (A @ sp.diags(idf) @ O @ Bm.T).toarray()
    for kind in ('F_SAME', 'F_NEGATE', 'F_EXCHANGE', 'F_VOICE', 'F_OPPOSE'):
        feats_a = [(i, frame_keys(k, kind, 'A')) for i, k in enumerate(NT)]
        feats_b = [(j, frame_keys(k, kind, 'B')) for j, k in enumerate(cols)]
        allf = {f for _, fs in feats_a for f in fs} | {f for _, fs in feats_b for f in fs}
        fid = {f: i for i, f in enumerate(allf)}
        wv = np.array([math.log(N / max(1, fdf[tuple(sorted((f[0], f[2])))])) for f in fid])
        out[kind] = (sparse(feats_a, fid) @ sp.diags(wv) @ sparse(feats_b, fid).T).toarray()
    out['SPAN'] = (_mm([(i, XP.get(k, set())) for i, k in enumerate(NT)], [(j, lex['PAIR'].get(k, set()) | XP.get(k, set())) for j, k in enumerate(cols)], pidf)
                   + _mm([(i, lex['PAIR'].get(k, set())) for i, k in enumerate(NT)], [(j, XP.get(k, set())) for j, k in enumerate(cols)], pidf))
    out['RECIP'] = _mm([(i, {v for v, _ in RECIP.get(k, ())}) for i, k in enumerate(NT)], [(j, {v for v, _ in RECIP.get(k, ())}) for j, k in enumerate(cols)],
                       lambda v: math.log(N / max(1, vdf[v])))
    out['NEGV'] = _mm([(i, R.NEGACTS.get(k, set())) for i, k in enumerate(NT)], [(j, R.NEGACTS.get(k, set())) for j, k in enumerate(cols)],
                      lambda v: math.log(N / max(1, ndf[v])))
    out['F_FIELD'] = _mm([(i, FFK[k]) for i, k in enumerate(NT)], [(j, FFK[k]) for j, k in enumerate(cols)], lambda f: math.log(N / max(1, ffdf[f])))
    for kind in out:
        for k in cols: out[kind][ix[k], jc[k]] = 0   # no verse links to itself
    return out
KINDS = list(LEVEL)
B = raw(RV)
NORM = {kind: float(B[kind][B[kind] > 0].mean()) for kind in KINDS}   # the Revelation run's typical link of each kind; kept fixed for any column set
for kind in KINDS:
    B[kind] = B[kind] / NORM[kind]   # a typical link of each kind = 1 (v0.3.1: v0.3 scaled each kind to equal TOTAL mass,
                                     # which made a single link of a sparse kind (F_NEGATE, F_EXCHANGE) worth thousands)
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
    for g in ('LEX', 'FRM', 'REC'):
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
LAM_L = 0.5
CL, CG = local(D), globl(D)
def glift(M):
    obs = float((M * CG).sum())
    bg = []
    for s_ in (3, 7, 11):
        chs = (ch_of - 1 + s_) % 22
        Chs = sp.csr_matrix((np.ones(len(RV)), (np.arange(len(RV)), chs)), shape=(len(RV), 22))
        bg.append(float((M * bound(Bk.T @ (Bk @ D @ Chs) @ Chs.T)).sum()))
    return obs / np.mean(bg)
GLIFT = {g: round(glift(sum(B[k] for k in KINDS if GROUP[k] == g)), 3) for g in ('LEX', 'FRM', 'REC')}
GLIFT['all'] = round(glift(D), 3)
LAM_G = 0.5 if GLIFT['all'] > 1.05 else 0.0
S = D + LAM_L * scale * CL + LAM_G * scale * CG
def witness(x, y):
    """x a NT verse key, y a Revelation verse key: what links them, kind by kind, with the Greek as printed."""
    out = {}
    for kind in ('LEMMA', 'ROOT', 'FIELD'):
        sh = lex[kind].get(x, set()) & lex[kind].get(y, set())
        if sh: out[kind] = [{'item': str(f), 'x': form[x][(kind, f)], 'y': form[y][(kind, f)], 'rarity': round(math.log(N / sum(1 for k in NT if f in lex[kind].get(k, ()))), 2)} for f in sorted(sh, key=str)]
    sh = lex['PAIR'].get(x, set()) & lex['PAIR'].get(y, set())
    if sh: out['PAIR'] = [list(p) for p in sorted(sh)]
    xs = XP.get(x, set()) & (lex['PAIR'].get(y, set()) | XP.get(y, set())); ys = lex['PAIR'].get(x, set()) & XP.get(y, set())
    if xs or ys: out['SPAN'] = {'spread_in_x': [list(p) for p in sorted(xs)], 'spread_in_y': [list(p) for p in sorted(ys)]}
    rc = [(v1, p1, p2) for (v1, p1) in RECIP.get(x, ()) for (v2, p2) in RECIP.get(y, ()) if v1 == v2]
    if rc: out['RECIP'] = [{'verb': v, 'label': 'same' if p1 == p2 else 'negated', 'x_negated': p1, 'y_negated': p2} for v, p1, p2 in rc]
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
    print(VERSION); print('kind weights, last round (lift against block-shifted Revelation, from the other groups):', history[-1]['w'])
    checks = {}
    for a, b, label in [(('EPH', '1:1'), ('REV', '2:1'), 'Ephesus in Ephesus'), (('EPH', '1:1'), ('REV', '1:11'), 'Ephesus in the list'),
                        (('COL', '4:16'), ('REV', '3:14'), 'Laodicea named'), (('COL', '4:16'), ('REV', '1:11'), 'Laodicea in the list'),
                        (('LUK', '13:16'), ('REV', '20:3'), 'bound/loosed'), (('MAT', '22:6'), ('REV', '19:21'), 'the rest killed, voice turned'),
                        (('JHN', '5:35'), ('REV', '18:23'), 'the lamp'), (('1TH', '5:2'), ('REV', '3:3'), 'the thief'), (('1TH', '4:3'), ('REV', '2:21'), 'πορνεία'),
                        (('1TH', '5:15'), ('REV', '18:6'), 'repaying in kind')]:
        checks[label] = {'pair': [' '.join(a), ' '.join(b)], 'rank_direct': rank(D, a, b), 'rank_S': rank(S, a, b),
                         'contributions': contributions(a, b), 'witness': witness(a, b)}
        c = checks[label]; print(f"{label:<30} direct rank {c['rank_direct']:>3}  S rank {c['rank_S']:>3}  kinds {sorted(c['contributions']['direct'])}")
    print('global term lift (chapters rolled 3, 7, 11):', GLIFT, '-> lam_G', LAM_G)
    # TRANSFER: REL-CAL-01's 23 transforms, read before and not used to set any weight here
    import statistics
    span_ = lambda a_, b_: [k for k in RV if key(a_) <= key(k[1]) <= key(b_)]
    T = [('JHN', '3:29', ['18:23']), ('JHN', '5:35', ['18:23']), ('JHN', '11:41', ['18:21']), ('JHN', '6:53', ['19:18']), ('JHN', '7:34', ['9:6']),
         ('JHN', '2:9', ['16:3', '16:4']), ('JHN', '11:43', ['16:17']), ('JHN', '6:35', ['7:16']),
         ('LUK', '13:16', ['20:2', '20:3']), ('LUK', '8:31', ['20:3']), ('LUK', '19:17', ['17:12']), ('LUK', '22:69', ['14:14']), ('LUK', '22:36', ['13:17']),
         ('LUK', '10:19', ['9:3', '9:4', '9:5']), ('MAT', '28:2', ['20:3']), ('MAT', '22:6', ['19:21']),
         ('1TH', '1:8', ['3:17']), ('1TH', '1:9', ['9:20']), ('1TH', '4:3', ['2:21']), ('1TH', '4:12', ['16:15']), ('1TH', '5:2', ['3:3']),
         ('1TH', '5:4', ['3:3']), ('1TH', '5:15', ['18:6'])]
    transfer = {}
    for lab, M in (('direct', D), ('S', S)):
        rk = {f'{b} {c}': min(rank(M, (b, c), ('REV', t)) for t in tg) for b, c, tg in T}
        transfer[lab] = {'ranks': rk, 'top10': sum(v <= 10 for v in rk.values()), 'top3': sum(v <= 3 for v in rk.values()), 'median': statistics.median(rk.values())}
        print('transfer', lab, transfer[lab]['top10'], 'in top 10;', transfer[lab]['top3'], 'in top 3; median', transfer[lab]['median'])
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
    LISTS = {'Muratorian (ordo, by position)': ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome'],
             'Victorinus (seven, by position)': ['Rome', 'Corinth', 'Galatia', 'Ephesus', 'Thessalonica', 'Philippi', 'Colossae'],
             'Tertullian Adv. Marc. 4.5 (six, by position)': ['Corinth', 'Galatia', 'Philippi', 'Thessalonica', 'Ephesus', 'Rome', None],
             'working (5.19bf)': None}
    WORK = {'Corinth': 'Smyrna', 'Ephesus': 'Ephesus', 'Philippi': 'Sardis', 'Colossae': 'Laodicea', 'Galatia': 'Philadelphia', 'Thessalonica': 'Thyatira', 'Rome': 'Pergamum'}
    lists = {n: ({u: names[i] for i, u in enumerate(L) if u} if L else WORK) for n, L in LISTS.items()}
    print('\n' + 'Paul'.ljust(13) + ''.join(c.split(' (')[0][:13].ljust(14) for c in list(lists) + ['links v0.3 letters', 'links v0.3 four']))
    for u in U:
        row = [lists[n].get(u, '—') for n in lists] + [bench['letters']['assignment'][u], bench['four sevens']['assignment'][u]]
        print(u.ljust(13) + ''.join(x.ljust(14) for x in row))
    agree = {n: {lab: sum(bench[lab]['assignment'][u] == lists[n].get(u) for u in U) for lab in bench} for n in lists}
    print('agreements (of 7):', agree)
    json.dump({'version': VERSION, 'global_lift': GLIFT, 'lam_G': LAM_G, 'transfer_rel_cal01_set': transfer, 'ancient_lists': lists, 'agreements': agree,
               'development_benchmark_not_acceptance': bench, 'coverage': __doc__.split('COVERAGE')[1].split('DEPENDENCY')[0].strip(), 'weights_by_round': history,
               'lambda': {'local': LAM_L, 'global': LAM_G}, 'median_direct': scale, 'checks': checks},
              open(H / 'links2-summary.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
