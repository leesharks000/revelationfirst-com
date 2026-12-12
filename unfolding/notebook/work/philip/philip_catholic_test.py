#!/usr/bin/env python3
"""CATH-01: where Philip's language and themes stand between the Catholic and the Pauline letters (custody 5.19gt).

Lee Sharks, 2026-12-12 03:41: "okay. but none of them really strongly match their letter. what we need is a comparison
establishing its difference vs the catholic and pauline epistles, by language and theme. does it belong with the catholic epistles
more than its been conceived or given credit for?" Sealed before it runs; results to CATH-01-results.json and CATH-01-RESULTS.md.

THE TWO CORPORA. Catholic: James, 1 and 2 Peter, 1, 2 and 3 John, Jude. Pauline: the thirteen letters under Paul's name.
Hebrews, which the canon lists set now with one and now with the other, is placed, not trained on.
TWO MEASURES, each a log-odds of the Catholic corpus against the Pauline (Monroe, Colaresi and Quinn's z with an informative
Dirichlet prior, the whole New Testament as the prior, alpha_0 = 1000):
  LANGUAGE  content roots (ROOT2 through instrument/items.py; nouns, verbs, adjectives, adverbs; negators and names out)
  THEME     Louw–Nida domains of the content words (MACULA's ln column, the top-level domain of each lemma's commonest sense),
            the function domains 89 (relations), 92 (discourse referentials) and 93 (names) out
A text's INDEX is the mean z of its tokens: above zero leans Catholic, below zero leans Pauline.
CALIBRATION, so that the scale is read before Philip is placed on it: each of the twenty training letters is placed with its own
book left out of the training (leave-one-out). The scale separates if the Catholic letters stand above the Pauline.
PHILIP (PHILIP-GREEK v0.3.1 layers; the frame and the fills excluded from all):
  C   the witnessed and read Greek, without the rule-R words (rule R chose words from the eastern letters and Revelation, so
      its words would lean the measure Catholic by construction; C is the main reading)
  D   the witnessed layer alone: the Greek words the Coptic itself carries, which no choice of this edition made
  A0  C with the rule-R words, for comparison only
  Each with a bootstrap interval: the 97 units resampled 2,000 times (seeded).
THE TEXTS PLACED BESIDE IT: Hebrews; the Gospels, Acts and Revelation; and, read through the same lemmatizer, Barnabas, 1 Clement,
Ignatius's seven, Polycarp to the Philippians (Greek chapters), the Martyrdom of Polycarp, the Didache and the Shepherd of Hermas.
Every text is lemmatized the same way, by its forms' lemmas in MACULA (the share read is reported).
COVERAGE: lexical (ROOT2 frequencies) and thematic (Louw–Nida domain frequencies). Not seen: syntax, relations of role, order,
form. A Greek composed from Coptic carries its composer's word choices under rule 1; D is the check on that.
"""
import collections, json, math, pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_relations_test as T
import frame_ops_test as F
items = T.items
SEED, BOOT, A0 = 20261212, 2000, 1000.0
CATH = ['JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD']
PAUL = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM']
PLACED_NT = ['HEB', 'MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'REV']
FUNC = {'89', '92', '93'}
# lemma -> top-level LN domain of its commonest sense
_lnc = collections.defaultdict(collections.Counter)
for r in items._read():
    if r['ln']: _lnc[r['lemma']][r['ln'].split()[0].split('.')[0]] += 1
LN = {l: c.most_common(1)[0][0] for l, c in _lnc.items()}

def toks_of_words(ws):
    """-> (roots list, domains list, read, seen) for a list of Greek words."""
    R, D, seen, read = [], [], 0, 0
    for w in ws:
        if w == '.': continue
        lem = T.lemma_of(w); seen += 1
        if lem is None: continue
        read += 1
        if lem in T.PROPER or lem in T.NEG or T.CLASS.get(lem) not in T.CONTENT: continue
        R += sorted(T.roots(lem))
        d = LN.get(lem)
        if d and d not in FUNC: D.append(d)
    return R, D, read, seen

def nt_words(bk): return [w for w in F.words_nt(bk) if w != '.']

def logodds(ca, cb, prior):
    n_a, n_b = sum(ca.values()), sum(cb.values()); tot = sum(prior.values())
    z = {}
    for w in set(ca) | set(cb):
        a = A0 * prior.get(w, 0) / tot
        if a <= 0: continue
        ya, yb = ca.get(w, 0), cb.get(w, 0)
        d = math.log((ya + a) / (n_a + A0 - ya - a)) - math.log((yb + a) / (n_b + A0 - yb - a))
        z[w] = d / math.sqrt(1 / (ya + a) + 1 / (yb + a))
    return z
def index(tokens, z):
    xs = [z[t] for t in tokens if t in z]
    return (sum(xs) / len(xs) if xs else float('nan')), len(xs)

def main():
    rng = random.Random(SEED)
    BOOKS = {bk: toks_of_words(nt_words(bk)) for bk in CATH + PAUL + PLACED_NT}
    prior_R = collections.Counter(); prior_D = collections.Counter()
    for bk in BOOKS: prior_R.update(BOOKS[bk][0]); prior_D.update(BOOKS[bk][1])
    def train(leave=None):
        cR, pR, cD, pD = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
        for bk in CATH:
            if bk != leave: cR.update(BOOKS[bk][0]); cD.update(BOOKS[bk][1])
        for bk in PAUL:
            if bk != leave: pR.update(BOOKS[bk][0]); pD.update(BOOKS[bk][1])
        return logodds(cR, pR, prior_R), logodds(cD, pD, prior_D)
    zR, zD = train()
    out = {'coverage': 'ROOT2 frequencies (language); Louw-Nida top-level domains of content words (theme); not syntax, roles, order',
           'calibration': {}, 'placed': {}, 'philip': {}}
    for bk in CATH + PAUL:
        lR, lD = train(leave=bk)
        out['calibration'][bk] = {'group': 'Catholic' if bk in CATH else 'Pauline', 'language': round(index(BOOKS[bk][0], lR)[0], 3),
                                  'theme': round(index(BOOKS[bk][1], lD)[0], 3), 'read': BOOKS[bk][2], 'words': BOOKS[bk][3]}
    def auc(key):
        c = [v[key] for v in out['calibration'].values() if v['group'] == 'Catholic']
        p = [v[key] for v in out['calibration'].values() if v['group'] == 'Pauline']
        return round(sum((x > y) + .5 * (x == y) for x in c for y in p) / (len(c) * len(p)), 3)
    out['calibration_auc'] = {'language': auc('language'), 'theme': auc('theme')}
    for bk in PLACED_NT:
        out['placed'][bk] = {'language': round(index(BOOKS[bk][0], zR)[0], 3), 'theme': round(index(BOOKS[bk][1], zD)[0], 3)}
    AF = F.af()
    for name, folder in (('Didache', 'didache'), ('Hermas', 'hermas-pastor')):
        fs = sorted((F.C / folder / 'text').glob('*.txt'))
        if fs: AF[name] = F.words_text(' '.join(f.read_text(encoding='utf-8') for f in fs))
    for k, ws in AF.items():
        R, D, rd, sn = toks_of_words(ws)
        out['placed'][k] = {'language': round(index(R, zR)[0], 3), 'theme': round(index(D, zD)[0], 3), 'read': rd, 'words': sn}
    # Philip
    keep = {'C': {'witnessed', 'read'}, 'D': {'witnessed'}, 'A0': {'witnessed', 'read', 'R'}}
    for name, lays in keep.items():
        per_unit = collections.defaultdict(list)
        for (n, si, wd, lay) in T.TOK:
            if lay in lays: per_unit[n].append(wd)
        U = {n: toks_of_words(ws) for n, ws in per_unit.items()}
        allR = [t for n in sorted(U) for t in U[n][0]]; allD = [t for n in sorted(U) for t in U[n][1]]
        iR, nR = index(allR, zR); iD, nD = index(allD, zD)
        units = sorted(U); bR, bD = [], []
        for _ in range(BOOT):
            s = [units[rng.randrange(len(units))] for _ in units]
            bR.append(index([t for n in s for t in U[n][0]], zR)[0]); bD.append(index([t for n in s for t in U[n][1]], zD)[0])
        q = lambda xs: [round(sorted(xs)[int(.025 * len(xs))], 3), round(sorted(xs)[int(.975 * len(xs)) - 1], 3)]
        out['philip'][name] = {'language': round(iR, 3), 'language_95': q(bR), 'language_tokens': nR,
                               'theme': round(iD, 3), 'theme_95': q(bD), 'theme_tokens': nD,
                               'read': sum(U[n][2] for n in U), 'words': sum(U[n][3] for n in U)}
    # what carries Philip's lean: the roots and domains contributing most, each way (rendering C)
    perC = collections.Counter(t for (n, si, wd, lay) in T.TOK if lay in keep['C'] for t in toks_of_words([wd])[0])
    perCD = collections.Counter(t for (n, si, wd, lay) in T.TOK if lay in keep['C'] for t in toks_of_words([wd])[1])
    contrib = lambda cnt, z: sorted(((w, c, round(z[w], 2), round(c * z[w], 1)) for w, c in cnt.items() if w in z), key=lambda x: x[3])
    cR = contrib(perC, zR); cD = contrib(perCD, zD)
    out['philip_carriers'] = {'language_pauline': cR[:15], 'language_catholic': cR[::-1][:15], 'theme_pauline': cD[:10], 'theme_catholic': cD[::-1][:10]}
    (H / 'CATH-01-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    print('AUC', out['calibration_auc'])
    for k, v in sorted(out['calibration'].items(), key=lambda kv: -kv[1]['language']): print(' ', k, v['group'], v['language'], v['theme'])
    print('placed:', {k: (v['language'], v['theme']) for k, v in out['placed'].items()})
    print('philip:', out['philip'])

if __name__ == '__main__':
    main()
