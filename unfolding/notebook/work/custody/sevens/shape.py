"""SHAPE-01 — the shape of a writer's treatment of its sources, calibrated where the direction is not contested, then read on Paul
and Revelation (custody 5.19bo). Written and committed BEFORE the run; the commit is the seal.

Lee, 2026-12-09 19:07: "we cannot find a mapping that holds under instruments. and either way, first or last, there would be some
kind of mapping. conventional account: revelation is book made of synthesis. in a world where the epistles were first and formative.
writing decades afterwards. every other source it treats, it visibly compresses. containing seven letters. there would be a mapping
either way. and i cannot find a mapping that holds." 19:14: "yes..but revelation never draws on just one. it synthesized and
compresses". So a source's mark is not one stretch landing in one place: many sources converge, each compressed.

THE IDEA. Each writer has a way of handling sources whose priority nobody contests: the Greek scriptures (Revelation's and Paul's
both). Measure that way from both sides of the link: as the writer looks at its sources, and as the sources look at the writer.
Then read the contested pair, Revelation and Paul, against the two signatures:
  Revelation later:  Revelation looking at Paul  ~  Revelation looking at the scriptures   (C ~ A)
                     Paul looking at Revelation  ~  the scriptures looking at Revelation   (D ~ A')
  Paul later:        Paul looking at Revelation  ~  Paul looking at the scriptures         (D ~ B)
                     Revelation looking at Paul  ~  the scriptures looking at Paul         (C ~ B')
TEXTS. Revelation and Paul (Romans, 1-2 Corinthians, Galatians, Ephesians, Philippians, Colossians, 1-2 Thessalonians): MACULA
(Nestle 1904). The scriptures, one pool for both writers: Genesis, Exodus, Deuteronomy, Psalms, Isaiah, Jeremiah, Ezekiel, Daniel
(Theodotion), Zechariah, from the cleaned working copy of Swete (`ledger/frames/lxx-clean.json`, FIELD-TRANSFORM-01; the seat is
unchanged), lemmatized by MACULA's NT form table (form -> most frequent NT lemma); coverage reported. Every text is read the same
way: LEX kinds only (LEMMA, ROOT, FIELD, PAIR), rarity over the whole pool, each kind scaled to its typical link. (Coverage: no
frames, no opposition, no spans; stated, the same for every side.)
LINKS. For a looking side X and a looked-at side Y: each X verse's top 3 Y verses; X verses kept whose best link is in the top 10%
of best links for that pair (strong links only).
FEATURES of a direction X -> Y (means over kept X verses):
  F1 REGIONS  distinct Y chapters among the top 3 (synthesis of many places: 1 to 3)
  F2 BOOKS    distinct Y books among the top 3 (synthesis of many sources; for Y = Revelation always 1, and then not used)
  F3 SPREAD   for top-3 links in a shared Y chapter, mean distance in verses (compression into one place: small)
  F4 ORDER    for consecutive kept X verses whose best links fall in the same Y book, the share in which Y's order goes forward
              (a run of the source in its own order)
  Directions: A Rev->Scriptures; A' Scriptures->Rev; B Paul->Scriptures; B' Scriptures->Paul; C Rev->Paul; D Paul->Rev.
  Distance between two directions: Euclidean on F1, F3, F4 (F2 left out, since it is undefined where Y is Revelation), each feature
  divided by its pooled standard deviation over the four calibration directions' verse-level values.
CHECKS (fixed now), on 300 bootstrap resamples of the kept X verses:
  V1 DIRECTION VISIBLE  d(A, A') and d(B, B') each exceed the 95th percentile of the distance between two resamples of the same
                        direction (A against A, B against B). If not, the method cannot see direction and nothing is concluded.
  V2 WRITERS DISTINCT   d(A, B) exceeds the same noise level. If not, the two accounts predict the same shape: undecided.
  VERDICT (only if V1 and V2): fit(Rev later) = d(C, A) + d(D, A'); fit(Paul later) = d(D, B) + d(C, B'). Over the bootstrap,
                        the share of draws in which fit(Rev later) < fit(Paul later): >= 0.95 "Revelation later"; <= 0.05 "Paul later";
                        otherwise "undecided". Reported with both fits and every feature.
  Also reported, not a check: A's F2 (how many scriptural books a Revelation verse draws on at once), against B's F2."""
import sys, pathlib, json, collections, math, unicodedata, hashlib
import numpy as np, scipy.sparse as sp
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
sys.path.insert(0, str(W / 'instrument')); import items
rel = items.rel
rng = np.random.default_rng(11)
key = lambda cv: tuple(map(int, cv.split(':')))
def norm(t): t = unicodedata.normalize('NFD', t); return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')
# ---- NT verses (MACULA) and the form table
NTB = ['REV', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH']
lem = collections.defaultdict(list); f2l = collections.defaultdict(collections.Counter)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split()
    if r['class'] in ('noun', 'verb', 'adj', 'adv') and r['lemma'] not in items.NEGATORS:
        f2l[norm(r['text'])][r['lemma']] += 1
        if bk in NTB: lem[(bk, cv)].append(r['lemma'])
F2L = {f: c.most_common(1)[0][0] for f, c in f2l.items()}
# ---- scriptures
OT = {'Γένεσις': 'GEN', 'Ἔξοδος': 'EXO', 'Δευτερονόμιον': 'DEU', 'Ψαλμοί': 'PSA', 'Ἠσαΐας': 'ISA', 'Ἱερεμίας': 'JER', 'Ἰεζεκιήλ': 'EZK',
      'Δανιήλ_(Theodotionis_versio)': 'DAN', 'Ζαχαρίας': 'ZEC'}
LXX = json.load(open(W / 'ledger' / 'frames' / 'lxx-clean.json', encoding='utf-8'))
tok = hit = 0
for name, code in OT.items():
    for ref, text in LXX[name]:
        if not isinstance(ref, str) or ':' not in ref: continue
        k = (code, ref); ls = []
        for t in text.split():
            n = norm(''.join(ch for ch in t if ch.isalpha()))
            if len(n) < 2: continue
            tok += 1
            if n in F2L: hit += 1; ls.append(F2L[n])
        if ls: lem[k] = ls
COVER = round(hit / tok, 3)
# ---- features
def feats(ls):
    f = {'LEMMA': set(), 'ROOT': set(), 'FIELD': set()}
    for lm in ls:
        n = rel.norm(lm); f['LEMMA'].add(n); f['ROOT'] |= items.rids(lm); f['FIELD'] |= rel.sub(n)
    rs = sorted(f['ROOT']); f['PAIR'] = {(a, b) for i, a in enumerate(rs) for b in rs[i + 1:]}
    return f
FE = {k: feats(v) for k, v in lem.items()}
ALL = sorted(FE, key=lambda k: (k[0], key(k[1]) if k[1].count(':') == 1 and all(p.isdigit() for p in k[1].split(':')) else (0, 0)))
ALL = [k for k in ALL if k[1].count(':') == 1 and all(p.isdigit() for p in k[1].split(':'))]
N = len(ALL); IX = {k: i for i, k in enumerate(ALL)}
mats = {}
for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR'):
    df = collections.Counter(f for k in ALL for f in FE[k][kind]); fid = {f: i for i, f in enumerate(df)}
    rows, cols = [], []
    for i, k in enumerate(ALL):
        for f in FE[k][kind]: rows.append(i); cols.append(fid[f])
    A = sp.csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(N, len(fid)))
    idf = sp.diags(np.array([math.log(N / df[f]) for f in fid]))
    mats[kind] = (A @ idf, A)
def score(X, Y):
    xi = [IX[k] for k in X]; yi = [IX[k] for k in Y]; out = np.zeros((len(xi), len(yi)))
    for kind, (Aw, A) in mats.items():
        M = (Aw[xi] @ A[yi].T).toarray(); pos = M[M > 0]
        if pos.size: out += M / pos.mean()
    return out
REV = [k for k in ALL if k[0] == 'REV']; PAUL = [k for k in ALL if k[0] in NTB[1:]]; SCR = [k for k in ALL if k[0] in OT.values()]
def links(X, Y):
    S = score(X, Y); top = np.argsort(-S, axis=1)[:, :3]; best = S[np.arange(len(X)), top[:, 0]]
    keep = best >= np.percentile(best, 90)
    return [(X[i], [Y[j] for j in top[i]]) for i in range(len(X)) if keep[i]]
def verse_feats(L):
    """per kept X verse: F1 regions, F2 books, F3 spread; and the ORDER pairs."""
    rows = []
    for x, ys in L:
        regions = {(y[0], key(y[1])[0]) for y in ys}; books = {y[0] for y in ys}
        sp_ = [abs(key(a[1])[1] - key(b[1])[1]) for i, a in enumerate(ys) for b in ys[i + 1:] if a[0] == b[0] and key(a[1])[0] == key(b[1])[0]]
        rows.append((len(regions), len(books), float(np.mean(sp_)) if sp_ else np.nan))
    order = []
    Ls = sorted(L, key=lambda z: (z[0][0], key(z[0][1])))
    for (x1, y1), (x2, y2) in zip(Ls, Ls[1:]):
        if x1[0] == x2[0] and key(x2[1])[0] == key(x1[1])[0] and key(x2[1])[1] - key(x1[1])[1] == 1 and y1[0][0] == y2[0][0]:
            order.append(1.0 if key(y2[0][1]) >= key(y1[0][1]) else 0.0)
    return np.array(rows, dtype=float), np.array(order, dtype=float)
def summary(vf, od):
    return np.array([np.nanmean(vf[:, 0]), np.nanmean(vf[:, 1]), np.nanmean(vf[:, 2]) if np.any(~np.isnan(vf[:, 2])) else 0.0,
                     od.mean() if od.size else 0.5])
DIR = {'A': (REV, SCR), "A'": (SCR, REV), 'B': (PAUL, SCR), "B'": (SCR, PAUL), 'C': (REV, PAUL), 'D': (PAUL, REV)}
VF = {d: verse_feats(links(*xy)) for d, xy in DIR.items()}
SM = {d: summary(*VF[d]) for d in DIR}
cal = np.vstack([VF[d][0] for d in ('A', "A'", 'B', "B'")])
sd = np.array([np.nanstd(cal[:, 0]), np.nanstd(cal[:, 1]), np.nanstd(cal[:, 2]), 0.5])   # ORDER is a share: sd of a fair coin
USE = [0, 2, 3]
def dist(a, b): return float(np.sqrt(np.sum(((a[USE] - b[USE]) / sd[USE]) ** 2)))
def boot(d):
    vf, od = VF[d]; i = rng.integers(0, len(vf), len(vf)); j = rng.integers(0, max(1, len(od)), len(od)) if len(od) else []
    return summary(vf[i], od[j] if len(od) else od)
B = 300; draws = {d: [boot(d) for _ in range(B)] for d in DIR}
noise = {d: float(np.percentile([dist(draws[d][i], draws[d][(i + 1) % B]) for i in range(B)], 95)) for d in ('A', 'B')}
V1 = dist(SM['A'], SM["A'"]) > noise['A'] and dist(SM['B'], SM["B'"]) > noise['B']
V2 = dist(SM['A'], SM['B']) > max(noise['A'], noise['B'])
fitR = [dist(draws['C'][i], draws['A'][i]) + dist(draws['D'][i], draws["A'"][i]) for i in range(B)]
fitP = [dist(draws['D'][i], draws['B'][i]) + dist(draws['C'][i], draws["B'"][i]) for i in range(B)]
share = float(np.mean([r < p for r, p in zip(fitR, fitP)]))
verdict = ('Revelation later' if share >= 0.95 else 'Paul later' if share <= 0.05 else 'undecided') if (V1 and V2) else 'not concluded (V1 or V2 failed)'
out = {'sha256_of_this_file': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'scripture_lemmatization_coverage': COVER,
       'kept_verses': {d: int(len(VF[d][0])) for d in DIR}, 'order_pairs': {d: int(len(VF[d][1])) for d in DIR},
       'features': {d: dict(zip(('F1 regions', 'F2 books', 'F3 spread', 'F4 order'), map(lambda z: round(float(z), 3), SM[d]))) for d in DIR},
       'distances': {'A-A\'': round(dist(SM['A'], SM["A'"]), 3), 'B-B\'': round(dist(SM['B'], SM["B'"]), 3), 'A-B': round(dist(SM['A'], SM['B']), 3),
                     "C-A": round(dist(SM['C'], SM['A']), 3), "D-A'": round(dist(SM['D'], SM["A'"]), 3), 'D-B': round(dist(SM['D'], SM['B']), 3), "C-B'": round(dist(SM['C'], SM["B'"]), 3)},
       'noise95': noise, 'V1_direction_visible': V1, 'V2_writers_distinct': V2,
       'fit_rev_later_mean': round(float(np.mean(fitR)), 3), 'fit_paul_later_mean': round(float(np.mean(fitP)), 3),
       'share_rev_later_fits_better': round(share, 3), 'verdict': verdict}
json.dump(out, open(H / 'shape-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False, indent=1))
