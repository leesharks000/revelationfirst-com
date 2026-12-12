#!/usr/bin/env python3
"""CATH-02: Philip's nearest group, among the Catholic letters, the Pauline, the Synoptics, John, Acts, Revelation, Hebrews and the
Apostolic Fathers (custody 5.19gt).

Added after CATH-01 ran, and sealed before it runs. CATH-01's axis (Catholic against Pauline) set Philip beyond every Pauline letter,
on the Catholic side, but the Gospels and Revelation also fell on that side: a two-way axis cannot tell "Catholic" from "not Paul".
This test asks the question with every group in view at once.
MEASURE. For each group, 200 seeded samples of its verses (sections, for the Apostolic Fathers) are drawn until they hold S = 2000
content tokens (Hebrews and the Catholic corpus, too small for wide variety, are drawn the same way, with replacement across draws).
A text's similarity to a group is the mean, over the samples, of the cosine between the text's vector and the sample's:
  LANGUAGE  ROOT2 counts weighted by idf over New Testament verses
  THEME     Louw–Nida top-level domain proportions (function domains 89, 92, 93 out)
The text's nearest group is the group of highest mean similarity; the margin to the next is reported with the samples' spread.
CALIBRATION: each Catholic and Pauline letter, and each Synoptic Gospel, is placed with its own book removed from its group's samples (leave-one-out);
the share placed in its own group is the instrument's accuracy. Philip as C, D and A0 (CATH-01's renderings).
COVERAGE: as CATH-01; lemmatized through MACULA's forms; not syntax, roles, order or form.
"""
import collections, json, math, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_relations_test as T, frame_ops_test as F, philip_catholic_test as K
SEED, DRAWS, S = 20261212, 200, 2000
GROUPS = {'Catholic': K.CATH, 'Pauline': K.PAUL, 'Synoptics': ['MAT', 'MRK', 'LUK'], 'John': ['JHN'], 'Acts': ['ACT'],
          'Revelation': ['REV'], 'Hebrews': ['HEB']}
IDF = {r: math.log(T.N / T.DF[r]) for r in T.DF if T.DF[r]}
def vecR(tokens):
    c = collections.Counter(tokens); return {w: n * IDF.get(w, 0) for w, n in c.items()}
def vecD(tokens):
    c = collections.Counter(tokens); t = sum(c.values()) or 1; return {w: n / t for w, n in c.items()}
def cos(a, b):
    num = sum(v * b.get(k, 0) for k, v in a.items()); da = math.sqrt(sum(v * v for v in a.values())); db = math.sqrt(sum(v * v for v in b.values()))
    return num / (da * db) if da and db else 0.0
def units_nt(books):
    """verse-level token units: [(book, (roots, domains))]"""
    out = []
    cur, key = [], None
    for r in T.items._read():
        bk, cv = r['ref'].split('!')[0].split()
        if bk not in books: continue
        if (bk, cv) != key:
            if cur: out.append((key[0], K.toks_of_words(cur)[:2]))
            cur, key = [], (bk, cv)
        cur.append(r['text'])
    if cur: out.append((key[0], K.toks_of_words(cur)[:2]))
    return out
def units_af():
    out = []
    for name, ws in F.af().items():
        if name == 'Barnabas': continue
        chunk = []
        for w in ws:
            chunk.append(w)
            if w == '.' and len(chunk) > 25: out.append((name, K.toks_of_words(chunk)[:2])); chunk = []
        if chunk: out.append((name, K.toks_of_words(chunk)[:2]))
    return out
def sample(units, rng, leave=None):
    pool = [u for u in units if u[0] != leave]; R, D = [], []
    while len(R) < S:
        b, (r, d) = pool[rng.randrange(len(pool))]; R += r; D += d
    return vecR(R), vecD(D)
def main():
    rng = random.Random(SEED)
    U = {g: units_nt(set(bks)) for g, bks in GROUPS.items()}; U['Apostolic Fathers'] = units_af()
    SAMP = {g: [sample(U[g], rng) for _ in range(DRAWS)] for g in U}
    def place(R, D, leave_group=None, leave_book=None):
        res = {}
        for g in U:
            sm = SAMP[g] if g != leave_group else [sample(U[g], rng, leave_book) for _ in range(DRAWS)]
            vr, vd = vecR(R), vecD(D)
            xr = [cos(vr, a) for a, _ in sm]; xd = [cos(vd, b) for _, b in sm]
            res[g] = {'language': sum(xr) / len(xr), 'language_sd': (sum((x - sum(xr) / len(xr)) ** 2 for x in xr) / len(xr)) ** .5,
                      'theme': sum(xd) / len(xd), 'theme_sd': (sum((x - sum(xd) / len(xd)) ** 2 for x in xd) / len(xd)) ** .5}
        rank = lambda key: [g for g, _ in sorted(res.items(), key=lambda kv: -kv[1][key])]
        return {'language_order': rank('language'), 'theme_order': rank('theme'),
                'scores': {g: {k: round(v, 4) for k, v in d.items()} for g, d in res.items()}}
    out = {'coverage': K.__doc__.split('COVERAGE:')[1].strip().split('\n')[0], 'calibration': {}, 'philip': {}}
    for g, bks in GROUPS.items():
        if g in ('John', 'Acts', 'Revelation', 'Hebrews'): continue   # one-book groups cannot leave their own book out
        for bk in bks:
            R, D = [], []
            for b, (r, d) in U[g]:
                if b == bk: R += r; D += d
            p = place(R, D, g if len(bks) > 1 else None, bk)
            out['calibration'][bk] = {'group': g, 'language_first': p['language_order'][0], 'theme_first': p['theme_order'][0],
                                      'language_order': p['language_order'][:4], 'theme_order': p['theme_order'][:4]}
    for key in ('language', 'theme'):
        cal = out['calibration']
        out[f'accuracy_{key}'] = round(sum(v[f'{key}_first'] == v['group'] for v in cal.values()) / len(cal), 3)
    keep = {'C': {'witnessed', 'read'}, 'D': {'witnessed'}, 'A0': {'witnessed', 'read', 'R'}}
    for name, lays in keep.items():
        ws = [wd for (n, si, wd, lay) in T.TOK if lay in lays]
        R, D, rd, sn = K.toks_of_words(ws)
        out['philip'][name] = place(R, D)
    (H / 'CATH-02-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print('accuracy', out['accuracy_language'], out['accuracy_theme'])
    for bk, v in out['calibration'].items(): print(' ', bk, v['group'], v['language_order'][:3], v['theme_order'][:3])
    for name, p in out['philip'].items():
        print('philip', name, p['language_order'][:4], p['theme_order'][:4])
        print('   ', {g: (s['language'], s['theme']) for g, s in p['scores'].items()})
if __name__ == '__main__':
    main()
