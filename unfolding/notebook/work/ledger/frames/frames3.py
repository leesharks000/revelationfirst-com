"""FRAME-03 (sealed: SEAL-FRAME-03.md, sha256 93004e4f…): a learned relation tagger, measured on held-out NT books
against MACULA's frames (truth, measure and acceptance of SEAL-FRAME-01)."""
import sys, re, json, collections, pathlib, hashlib
import numpy as np
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-FRAME-03.md').read_bytes()).hexdigest().startswith('93004e4f')
sys.path.insert(0, str(HERE)); import frames as F

VERSES = collections.OrderedDict()
for w in F.W: VERSES.setdefault((w['book'], w['vref']), []).append(w)
GOLD_ARGS = {}                                          # verb id -> {arg id: 'A0'|'A1'}
for w in F.W:
    if w['class'] == 'verb' and w['mood'] in F.FINITE and w['frame']:
        d = {}
        for a in w['frame'].split():
            if ':' in a:
                k, ids = a.split(':', 1)
                if k in ('A0', 'A1'):
                    for i in ids.split(';'): d.setdefault(i, k)
        GOLD_ARGS[w['xml:id']] = d

def bucket(d):
    s = '+' if d > 0 else '-'; a = abs(d)
    return s + ('1' if a == 1 else '2' if a == 2 else '3-4' if a <= 4 else '5-8' if a <= 8 else '9+')
def candidates(ws, FT):
    """yield (verb index, candidate index, features) for one verse"""
    an = [FT.get(F.nform(w['text'])) for w in ws]
    punct = [bool(re.search(r'[.·;,:]', w['after'] or '')) for w in ws]
    for i, a in enumerate(an):
        if not a or a[0] != 'verb' or a[4] not in F.FINITE: continue
        noms = [j for j, b in enumerate(an) if b and b[0] in ('noun', 'pron') and b[1] == 'nominative' and j != i]
        accs = [j for j, b in enumerate(an) if b and b[0] in ('noun', 'pron') and b[1] == 'accusative' and j != i]
        nn = min(noms, key=lambda j: abs(j - i)) if noms else None; na = min(accs, key=lambda j: abs(j - i)) if accs else None
        for j, b in enumerate(an):
            if j == i or not b or b[0] not in ('noun', 'pron'): continue
            lo, hi = sorted((i, j)); k = j - 1
            if k >= 0 and an[k] and an[k][0] == 'det': k -= 1
            f = {'case=' + b[1]: 1, 'num=' + b[2]: 1, 'cls=' + b[0]: 1, 'dist=' + bucket(j - i): 1,
                 'voice=' + a[5]: 1, 'mood=' + a[4]: 1, 'vperson=' + a[3]: 1, 'vnum=' + a[2]: 1,
                 'prep_before': int(k >= 0 and bool(an[k]) and an[k][0] == 'prep'),
                 'punct_between': int(any(punct[lo:hi])),
                 'verb_between': int(any(x and x[0] == 'verb' and x[4] in F.FINITE for x in an[lo + 1:hi])),
                 'agree': int(bool(b[2]) and b[2] == a[2]), 'nearest_nom': int(j == nn), 'nearest_acc': int(j == na)}
            f['case=%s|voice=%s' % (b[1], a[5])] = 1
            yield i, j, f
def label(ws, i, j):
    return GOLD_ARGS.get(ws[i]['xml:id'], {}).get(ws[j]['xml:id'], 'NONE')

out = {}; agg = collections.Counter(); per = {}
for held in F.BOOKS:
    FT = F.form_table(held); X, y = [], []
    for (b, v), ws in VERSES.items():
        if b == held: continue
        for i, j, f in candidates(ws, FT): X.append(f); y.append(label(ws, i, j))
    dv = DictVectorizer(); Xm = dv.fit_transform(X)
    m = LogisticRegression(C=1.0, max_iter=1000, class_weight='balanced').fit(Xm, y)
    cls = list(m.classes_); T = F.truth(held); c = collections.Counter(); recent = []
    for (b, v), ws in VERSES.items():
        if b != held: continue
        an = [FT.get(F.nform(w['text'])) for w in ws]
        rows = list(candidates(ws, FT)); P = set()
        if rows:
            pr = m.predict_proba(dv.transform([f for _, _, f in rows]))
            byverb = collections.defaultdict(list)
            for (i, j, _), p in zip(rows, pr): byverb[i].append((j, p))
            for i, L in byverb.items():
                relr = an[i][6]; used = set()
                for k in ('A0', 'A1'):
                    best = max(((p[cls.index(k)], j) for j, p in L if j not in used), default=(0, None))
                    if best[1] is not None and best[0] >= 0.5:
                        j = best[1]; used.add(j); b2 = an[j]; r = b2[6]
                        if b2[0] == 'pron' and b2[3] in ('third', ''):
                            for nb, nr in reversed(recent):
                                if nb == b2[2]: r = nr; break
                        P.add((k, relr, r))
        recent = (recent + [(x[2], x[6]) for x in an if x and x[0] == 'noun'])[-60:]
        G = T.get(v, set())
        for k in ('A0', 'A1'):
            p = {x for x in P if x[0] == k}; g = {x for x in G if x[0] == k}
            c[k + '_pred'] += len(p); c[k + '_true'] += len(g); c[k + '_hit'] += len(p & g)
    per[held] = {k: (round(c[k + '_hit'] / max(1, c[k + '_pred']), 3), round(c[k + '_hit'] / max(1, c[k + '_true']), 3)) for k in ('A0', 'A1')}
    agg.update(c); print(held, per[held], flush=True)
res = {k: dict(precision=round(agg[k + '_hit'] / agg[k + '_pred'], 3), recall=round(agg[k + '_hit'] / agg[k + '_true'], 3),
               counts=[agg[k + '_hit'], agg[k + '_pred'], agg[k + '_true']]) for k in ('A0', 'A1')}
res['F1'] = all(res[k]['precision'] >= 0.60 for k in ('A0', 'A1')); res['F2'] = all(res[k]['recall'] >= 0.40 for k in ('A0', 'A1'))
res['by_book'] = per
print(json.dumps({k: v for k, v in res.items() if k != 'by_book'}))
json.dump(res, open(HERE / 'frame03.json', 'w'), indent=1)
