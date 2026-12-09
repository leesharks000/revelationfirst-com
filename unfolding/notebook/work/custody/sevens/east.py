"""EAST-01 (exploratory; custody 5.19bm). Lee, 2026-12-09 18:36: "do the Catholic epistles with or without their extended groupings
so any better? include Hebrews and jude, shuffle with and without Philip and barnabas".

COVERAGE. Two views. FULL: links2 v0.3.1's score S (lexical, relational, frame transforms; NT only, since frames and roots come from
MACULA). LEX: lexical kinds only (LEMMA, ROOT, FIELD, OPP, PAIR), the same for every text, so that Barnabas can stand beside the NT:
Barnabas (Lake 1912, First1KGreek, seated EA-CORPORA-46/08) is lemmatized by MACULA's own form-to-lemma table (normalized form ->
most frequent NT lemma); forms the NT does not have are kept as themselves (they match nothing in Revelation unless Revelation has
the form); coverage reported. Philip is seated only in Coptic (Nag Hammadi, Marcion transcription); no Greek text exists, so it
cannot stand in a Greek instrument: every configuration with Philip is reported as not runnable, never silently dropped.
CONFIGURATIONS (east), each against the seven positions (letter, seal, trumpet, bowl; and letters alone):
  C7    the seven catholic letters, each its own unit: James, 1 Pet, 2 Pet, 1 John, 2 John, 3 John, Jude (Eusebius's seven)
  C7H   C7 and Hebrews (eight units into seven places: the best seven of eight)
  G5    grouped by name: James, Peter (1-2), John (1-3), Jude, Hebrews
  G5B   G5 and Barnabas                       (LEX only)
  G5BP  G5, Barnabas, Philip (E6's seven)      not runnable (Philip)
  G5P   G5 and Philip                          not runnable (Philip)
  PAUL  the Muratorian seven, for comparison
STATISTICS. Per configuration: table of link mass, units x positions; log(observed/expected); best one-to-one assignment (units <= 7:
each unit a different position). STRENGTH: the assignment's total against 40 circular shifts of Revelation's verse order (the shift
keeps every unit's and every position's own texture and breaks their alignment): p = share of shifts at or above. STABILITY: 200
bootstrap resamples of each unit's verses; for each unit, how often its assigned position is chosen. FRAME: for every letter, its
first and last fifth (at least two verses each) against the rest, to Revelation's own frame (1:1-8, 22:6-21), 200 permutations."""
import sys, pathlib, json, itertools, re, collections, math, unicodedata
import numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument'))
import links2 as L
items, rel = L.items, L.rel
key = lambda cv: tuple(map(int, cv.split(':')))
rng = np.random.default_rng(7)
# ---------- LEX view for NT and Barnabas
def norm(t): t = unicodedata.normalize('NFD', t); return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')
form2lem = collections.defaultdict(collections.Counter)
for r in items._read():
    if r['class'] in ('noun', 'verb', 'adj', 'adv') and r['lemma'] not in items.NEGATORS: form2lem[norm(r['text'])][r['lemma']] += 1
F2L = {f: c.most_common(1)[0][0] for f, c in form2lem.items()}
def feats_from_lemmas(lems):
    f = {'LEMMA': set(), 'ROOT': set(), 'FIELD': set()}
    for lm in lems:
        n = rel.norm(lm); f['LEMMA'].add(n); r = items.rids(lm); f['ROOT'] |= r; f['FIELD'] |= rel.sub(n)
    rs = sorted(f['ROOT']); f['PAIR'] = {(a, b) for i, a in enumerate(rs) for b in rs[i + 1:]}
    return f
LEXF = {k: {kind: L.lex[kind].get(k, set()) for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR')} for k in L.NT}
barn = collections.OrderedDict(); ch = None; sec = None; tok_total = tok_hit = 0
for line in open('/home/claude/repos/alexanarch/data/corpora/barnabas/text/barnabas.txt', encoding='utf-8'):
    m = re.match(r'=== chapter (\d+) ===', line); s = re.match(r'=== section (\d+) ===', line)
    if m: ch = int(m.group(1)); continue
    if s: sec = int(s.group(1)); barn[('BAR', f'{ch}:{sec}')] = []; continue
    if ch and sec and not line.startswith('#'):
        for t in re.findall(r'[Ͱ-Ͽἀ-῿]+', line):
            n = norm(t)
            if len(n) < 2: continue
            tok_total += 1
            if n in F2L: tok_hit += 1; barn[('BAR', f'{ch}:{sec}')].append(F2L[n])
for k, lems in barn.items(): LEXF[k] = feats_from_lemmas(lems)
COVER = round(tok_hit / max(1, tok_total), 3)
ROWS = list(L.NT) + list(barn)
rix = {k: i for i, k in enumerate(ROWS)}
NV = len(L.NT)
dfs = {kind: collections.Counter(f for k in L.NT for f in LEXF[k][kind]) for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR')}
def lexscore():
    out = np.zeros((len(ROWS), len(L.RV)))
    for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR'):
        inv = collections.defaultdict(list)
        for j, y in enumerate(L.RV):
            for f in LEXF[y][kind]: inv[f].append(j)
        M = np.zeros_like(out)
        for i, k in enumerate(ROWS):
            for f in LEXF[k][kind]:
                if f in inv:
                    w = math.log(NV / max(1, dfs[kind][f]))
                    for j in inv[f]: M[i, j] += w
        for y in L.RV: M[rix[y], L.jx[y]] = 0
        out += M / M[:NV][M[:NV] > 0].mean()
    # OPP
    M = np.zeros_like(out)
    for i, k in enumerate(ROWS):
        for a in LEXF[k]['ROOT']:
            for b in L.PART.get(a, ()):
                for j, y in enumerate(L.RV):
                    if b in LEXF[y]['ROOT']: M[i, j] += math.log(NV / max(1, dfs['ROOT'][a]))
    for y in L.RV: M[rix[y], L.jx[y]] = 0
    out += M / M[:NV][M[:NV] > 0].mean()
    return out
SLEX = lexscore()
SFULL = np.vstack([L.S, np.zeros((len(barn), len(L.RV)))])
# ---------- positions
LAY = {'letter': [('2:1', '2:7'), ('2:8', '2:11'), ('2:12', '2:17'), ('2:18', '2:29'), ('3:1', '3:6'), ('3:7', '3:13'), ('3:14', '3:22')],
       'seal': [('6:1', '6:2'), ('6:3', '6:4'), ('6:5', '6:6'), ('6:7', '6:8'), ('6:9', '6:11'), ('6:12', '7:17'), ('8:1', '8:5')],
       'trumpet': [('8:7', '8:7'), ('8:8', '8:9'), ('8:10', '8:11'), ('8:12', '8:13'), ('9:1', '9:12'), ('9:13', '11:14'), ('11:15', '11:19')],
       'bowl': [('16:2', '16:2'), ('16:3', '16:3'), ('16:4', '16:7'), ('16:8', '16:9'), ('16:10', '16:11'), ('16:12', '16:16'), ('16:17', '16:21')]}
names = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
POS = {l: [[L.jx[y] for y in L.RV if key(a) <= key(y[1]) <= key(b)] for a, b in spans] for l, spans in LAY.items()}
def unit_rows(bks): return [rix[k] for k in ROWS if k[0] in bks]
CONF = {'C7': {'James': ['JAS'], '1 Pet': ['1PE'], '2 Pet': ['2PE'], '1 John': ['1JN'], '2 John': ['2JN'], '3 John': ['3JN'], 'Jude': ['JUD']},
        'C7H': {'James': ['JAS'], '1 Pet': ['1PE'], '2 Pet': ['2PE'], '1 John': ['1JN'], '2 John': ['2JN'], '3 John': ['3JN'], 'Jude': ['JUD'], 'Hebrews': ['HEB']},
        'G5': {'James': ['JAS'], 'Peter': ['1PE', '2PE'], 'John': ['1JN', '2JN', '3JN'], 'Jude': ['JUD'], 'Hebrews': ['HEB']},
        'G5B': {'James': ['JAS'], 'Peter': ['1PE', '2PE'], 'John': ['1JN', '2JN', '3JN'], 'Jude': ['JUD'], 'Hebrews': ['HEB'], 'Barnabas': ['BAR']},
        'PAUL': {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}}
NOTRUN = {'G5BP': 'Philip has no Greek text (Coptic only, Nag Hammadi); cannot stand in a Greek instrument', 'G5P': 'as G5BP'}
def table(S, units, lays, colshift=0, rowsets=None):
    T = np.zeros((len(units), 7))
    Sx = np.roll(S, colshift, axis=1) if colshift else S
    for a, rows in enumerate(rowsets):
        sub = Sx[rows]
        for l in lays:
            for j, cols in enumerate(POS[l]): T[a, j] += sub[:, cols].sum()
    T = T + 1e-9
    return np.log(T / (T.sum(1, keepdims=True) * T.sum(0, keepdims=True) / T.sum()))
def best(Lr):
    n = Lr.shape[0]
    if n <= 7: return max(itertools.permutations(range(7), n), key=lambda p: sum(Lr[i, p[i]] for i in range(n)))
    q = max(itertools.permutations(range(n), 7), key=lambda q: sum(Lr[q[j], j] for j in range(7)))   # position j gets unit q[j]
    p = [-1] * n
    for j, u in enumerate(q): p[u] = j
    return tuple(p)
def total(Lr, p): return float(sum(Lr[i, p[i]] for i in range(len(p)) if p[i] >= 0))
res = {}
for cname, units in CONF.items():
    for view, S in (('FULL', SFULL), ('LEX', SLEX)):
        if view == 'FULL' and 'Barnabas' in units: continue
        rowsets = [unit_rows(b) for b in units.values()]
        for lab, lays in (('four sevens', list(LAY)), ('letters', ['letter'])):
            Lr = table(S, units, lays, rowsets=rowsets); p = best(Lr); obs = total(Lr, p)
            null = [total(Lt, best(Lt)) for Lt in (table(S, units, lays, colshift=s, rowsets=rowsets) for s in range(10, 400, 10)) ]
            pval = round(float(np.mean([x >= obs for x in null])), 3)
            stab = collections.Counter()
            for _ in range(200):
                rs = [list(rng.choice(r, size=len(r), replace=True)) for r in rowsets]
                q = best(table(S, units, lays, rowsets=rs))
                for i, u in enumerate(units):
                    if q[i] == p[i]: stab[u] += 1
            res[f'{cname}|{view}|{lab}'] = {'assignment': {u: (names[p[i]] if p[i] >= 0 else 'left out') for i, u in enumerate(units)}, 'total': round(obs, 3), 'p_vs_shifts': pval,
                                            'stability': {u: round(stab[u] / 200, 2) for u in units},
                                            'mean_stability': round(float(np.mean([stab[u] / 200 for u in units])), 2)}
            print(f"{cname:5} {view:4} {lab:11} p={pval:<5} stab={res[f'{cname}|{view}|{lab}']['mean_stability']:<5} {res[f'{cname}|{view}|{lab}']['assignment']}")
# ---------- FRAME for every east letter (and Barnabas in LEX)
BFR = [L.jx[y] for y in L.RV if key('1:1') <= key(y[1]) <= key('1:8') or key('22:6') <= key(y[1]) <= key('22:21')]
frame = {}
for b, view, S in [(b, 'FULL', SFULL) for b in ('JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'HEB')] + [(b, 'LEX', SLEX) for b in ('JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'HEB', 'BAR')]:
    vs = unit_rows([b]); n = len(vs); e = max(2, round(n / 5))
    lab = np.array(['E'] * e + ['B'] * (n - 2 * e) + ['E'] * e)
    def st(lb):
        E_ = [vs[i] for i in range(n) if lb[i] == 'E']; B_ = [vs[i] for i in range(n) if lb[i] == 'B']
        return float(S[np.ix_(E_, BFR)].mean() / max(1e-12, S[np.ix_(B_, BFR)].mean()))
    o = st(lab); nl = [st(rng.permutation(lab)) for _ in range(200)]
    frame[f'{b}|{view}'] = {'ratio': round(o, 3), 'p': round(float(np.mean([z >= o for z in nl])), 3), 'edge_verses_each_end': e, 'verses': n}
    print('frame', b, view, frame[f'{b}|{view}'])
json.dump({'version': L.VERSION + ' / EAST-01', 'barnabas_lemmatization_coverage': COVER, 'not_runnable': NOTRUN, 'results': res, 'frame': frame},
          open(H / 'east-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('Barnabas tokens lemmatized by NT forms:', COVER)
