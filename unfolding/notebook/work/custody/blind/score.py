"""BLIND-01 — blind writers compress Paul into letters of the length of Revelation's seven, and expand Revelation's seven into
letters of Paul's length (custody 5.19bp). Design and scoring written and committed BEFORE any writer runs; the commit is the seal.
Lee, 2026-12-09 19:21: "id like to have blind readers compress and transfor. the pauline epistles into letters of about the length of
revs seven but i dont know what rules should govern"; 19:24: "agreed..and simultaneously, different blind readers to expand one or
more of revs seven to letters of aboit pauls lengths by the reverse rules." / "writers, rather".

THE TWO ARMS, each under the other writer's own known way with sources (rules never taken from the texts under test):
  Compression (the conventional account run forward: a late visionary compressing Paul as Revelation compresses scripture):
    CP  each of the Fragment's seven Pauline units -> one letter (95-230 Greek words)            card CARD-COMPRESS.md
    CW  the nine letters whole -> seven letters, the writer dividing the material
    CI  control: Ignatius's seven letters (middle recension) -> one letter each, same card
  Expansion (the generative account run forward: a letter-writer unfolding Revelation's seven as Paul unfolds scripture):
    EL  each church letter alone -> one letter of 1,200-2,000 Greek words                         card CARD-EXPAND.md
    ER  each church letter, with the whole of Revelation as a store to draw on
    EC  control: seven passages of Revelation outside the letters, of letter length (4:1-8, 5:1-7, 7:9-14, 10:1-7, 12:1-6, 14:1-7, 19:11-16)
  Writers: Claude Haiku, Sonnet and Opus, one blind writer per model per condition, told nothing of the purpose. Place-names masked
  in every source. Outputs: out/<condition>/<model>/<job>.json.
SCORING (fixed now). Output Greek is lemmatized by MACULA's NT form table; texts compared by cosine on idf-weighted lemma and root
vectors (idf over the NT). Rare items: church-letter rare lemmas R = lemmas of Rev 2:1-3:22 in at most 15 NT verses (names out);
Pauline rare lemmas P = lemmas of the nine letters in at most 15 NT verses and absent from Revelation.
  Compression
    S1 MAPPING     each CP letter's nearest church letter; per unit, do at least two of three writers agree? Count of units (of 7)
                   against the binomial with p = 1 - (7*6*5)/7^3 = 0.388; p < 0.05 = convergence.
    S2 RECOVERY    R per 1,000 lemmatized tokens, CP+CW against CI; one-sided permutation over letters (5,000); p < 0.05.
    S3 LIKENESS    each letter's best cosine to any church letter, CP+CW against CI; one-sided permutation; p < 0.05.
    S4 LEAKAGE     share of the letter's 4-grams (normalized word forms) found in Rev 2-3, and in the rest of Revelation; reported.
  Expansion
    S1 MAPPING     each EL and ER letter's nearest Pauline unit; per church, at least two of three writers agree; binomial as above.
    S2 RECOVERY    P per 1,000 tokens, EL+ER against EC; one-sided; p < 0.05.
    S3 LIKENESS    best cosine to any Pauline unit, EL+ER against EC; one-sided; p < 0.05.
    S4 LEAKAGE     share of 4-grams found in the nine letters; reported.
  Cross      for each unit u and church c: compression of u lands on c (modal writer choice) and expansion of c lands on u (modal):
             count of mutual pairs, against 10,000 random pairs of assignments; reported.
  Lists      the modal assignments set against the Muratorian, Victorinus and Tertullian lists by position and the working
             assignment (5.19bf); agreements reported (one is expected by chance).
  A writer's missing or malformed file is recorded as such in the results and left out; it never stops the scoring."""
import sys, pathlib, json, re, math, collections, unicodedata, itertools, hashlib
import numpy as np
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument')); import items
rel = items.rel; rng = np.random.default_rng(5)
key = lambda cv: tuple(map(int, cv.split(':')))
def norm(t): t = unicodedata.normalize('NFD', t); return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')
f2l = collections.defaultdict(collections.Counter); vl = collections.defaultdict(list); vf = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); vf[(bk, cv)].append(norm(r['text']))
    if r['class'] in ('noun', 'verb', 'adj', 'adv') and r['lemma'] not in items.NEGATORS:
        f2l[norm(r['text'])][r['lemma']] += 1; vl[(bk, cv)].append(r['lemma'])
F2L = {f: c.most_common(1)[0][0] for f, c in f2l.items()}
NV = len(vl); df = collections.Counter(l for ls in vl.values() for l in set(ls))
rdf = collections.Counter(x for ls in vl.values() for x in {y for l in ls for y in items.rids(l)})
def vec(lemmas):
    v = collections.Counter()
    for l in lemmas:
        v['L:' + l] += math.log(NV / max(1, df[l]))
        for x in items.rids(l): v['R:' + x] += math.log(NV / max(1, rdf[x]))
    return v
def cos(a, b):
    num = sum(a[k] * b[k] for k in a if k in b); return num / (math.sqrt(sum(x * x for x in a.values())) * math.sqrt(sum(x * x for x in b.values())) + 1e-12)
def text_lemmas(t): return [F2L[n] for n in (norm(w) for w in re.findall(r'[Ͱ-Ͽἀ-῿]+', t)) if n in F2L]
def ngrams(t, n=4):
    w = [norm(x) for x in re.findall(r'[Ͱ-Ͽἀ-῿]+', t)]; return {tuple(w[i:i + n]) for i in range(len(w) - n + 1)}
def span(bks, lo=None, hi=None): return [k for k in vl if k[0] in bks and (lo is None or key(lo) <= key(k[1]) <= key(hi))]
CH = {'Ephesus': ('2:1', '2:7'), 'Smyrna': ('2:8', '2:11'), 'Pergamum': ('2:12', '2:17'), 'Thyatira': ('2:18', '2:29'), 'Sardis': ('3:1', '3:6'), 'Philadelphia': ('3:7', '3:13'), 'Laodicea': ('3:14', '3:22')}
UNITS = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}
UID = dict(zip(['U1', 'U2', 'U3', 'U4', 'U5', 'U6', 'U7'], UNITS)); LID = dict(zip(['L1', 'L2', 'L3', 'L4', 'L5', 'L6', 'L7'], CH))
CHV = {c: vec([l for k in span(['REV'], a, b) for l in vl[k]]) for c, (a, b) in CH.items()}
UNV = {u: vec([l for k in span(b) for l in vl[k]]) for u, b in UNITS.items()}
LET = set().union(*[set(span(['REV'], a, b)) for a, b in CH.values()])
R = {l for k in LET for l in vl[k] if df[l] <= 15}
PAULB = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH']
revlem = {l for k in span(['REV']) for l in vl[k]}
P = {l for k in span(PAULB) for l in vl[k] if df[l] <= 15 and l not in revlem}
NG_LET = set().union(*[ngrams(' '.join(vf[k])) for k in LET]); NG_REVREST = set().union(*[ngrams(' '.join(vf[k])) for k in span(['REV']) if k not in LET])
NG_PAUL = set().union(*[ngrams(' '.join(vf[k])) for k in span(PAULB)])
MODELS = ['haiku', 'sonnet', 'opus']; breaches = []
def load(cond):
    out = {}
    for m in MODELS:
        d = H / 'out' / cond / m
        for f in sorted(d.glob('*.json')) if d.exists() else []:
            try:
                j = json.load(open(f, encoding='utf-8'))
                for i, L in enumerate(j['letters']):
                    out[(m, f.stem, i)] = ' '.join(s['greek'] for s in L['sentences'])
            except Exception as e: breaches.append(f'{cond}/{m}/{f.name}: {type(e).__name__}')
        if not d.exists(): breaches.append(f'{cond}/{m}: no outputs')
    return out
def rate(t, S):
    ls = text_lemmas(t); return 1000 * sum(l in S for l in ls) / max(1, len(ls))
def perm_greater(a, b, n=5000):
    a, b = np.array(a), np.array(b)
    if not len(a) or not len(b): return None
    obs = a.mean() - b.mean(); allv = np.concatenate([a, b]); c = 0
    for _ in range(n):
        p = rng.permutation(allv); c += (p[:len(a)].mean() - p[len(a):].mean()) >= obs
    return round(float(c / n), 4)
def binom_p(k, n=7, p=0.388): return round(float(sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))), 4)
res = {}
# ---- compression
CP, CW, CI = load('CP'), load('CW'), load('CI')
near_c = {k: max(CHV, key=lambda c: cos(vec(text_lemmas(t)), CHV[c])) for k, t in CP.items()}
votes = collections.defaultdict(list)
for (m, job, i), c in near_c.items(): votes[UID.get(job.split('-')[1], job)].append(c)
agree = {u: collections.Counter(v).most_common(1)[0] for u, v in votes.items()}
k_agree = sum(1 for u, (c, n) in agree.items() if n >= 2)
res['compression'] = {
    'S1_mapping': {'modal': {u: {'church': c, 'writers': n} for u, (c, n) in agree.items()}, 'units_with_2plus_agreeing': k_agree, 'p_binomial': binom_p(k_agree)},
    'S2_recovery_R_per_1000': {'paul': round(float(np.mean([rate(t, R) for t in list(CP.values()) + list(CW.values())] or [0])), 2),
                               'ignatius': round(float(np.mean([rate(t, R) for t in CI.values()] or [0])), 2),
                               'p': perm_greater([rate(t, R) for t in list(CP.values()) + list(CW.values())], [rate(t, R) for t in CI.values()])},
    'S3_likeness': {'paul': round(float(np.mean([max(cos(vec(text_lemmas(t)), v) for v in CHV.values()) for t in list(CP.values()) + list(CW.values())] or [0])), 3),
                    'ignatius': round(float(np.mean([max(cos(vec(text_lemmas(t)), v) for v in CHV.values()) for t in CI.values()] or [0])), 3),
                    'p': perm_greater([max(cos(vec(text_lemmas(t)), v) for v in CHV.values()) for t in list(CP.values()) + list(CW.values())],
                                      [max(cos(vec(text_lemmas(t)), v) for v in CHV.values()) for t in CI.values()])},
    'S4_leakage': {lab: {'in_Rev2_3': round(float(np.mean([len(ngrams(t) & NG_LET) / max(1, len(ngrams(t))) for t in D.values()] or [0])), 4),
                         'in_rest_of_Rev': round(float(np.mean([len(ngrams(t) & NG_REVREST) / max(1, len(ngrams(t))) for t in D.values()] or [0])), 4)}
                   for lab, D in (('paul', {**CP, **CW}), ('ignatius', CI))},
    'CW_letters_nearest_church': {f'{m}:{i}': max(CHV, key=lambda c: cos(vec(text_lemmas(t)), CHV[c])) for (m, j, i), t in CW.items()}}
# ---- expansion
EL, ER, EC = load('EL'), load('ER'), load('EC')
near_u = {('EL',) + k: max(UNV, key=lambda u: cos(vec(text_lemmas(t)), UNV[u])) for k, t in EL.items()}
near_u.update({('ER',) + k: max(UNV, key=lambda u: cos(vec(text_lemmas(t)), UNV[u])) for k, t in ER.items()})
ev = collections.defaultdict(list)
for (cond, m, job, i), u in near_u.items(): ev[LID.get(job.split('-')[1], job)].append(u)
eagree = {c: collections.Counter(v).most_common(1)[0] for c, v in ev.items()}
ek = sum(1 for c, (u, n) in eagree.items() if n >= 2)
res['expansion'] = {
    'S1_mapping': {'modal': {c: {'unit': u, 'writers': n} for c, (u, n) in eagree.items()}, 'churches_with_2plus_agreeing_of_6': ek,
                   'p_binomial_n6_per_church': 'reported; six writers per church (EL and ER) make the binomial threshold differ: p computed at n=7 churches with p_agree for 6 writers',
                   'p': binom_p(ek, 7, 1 - math.perm(7, 6) / 7 ** 6) if ek else 1.0},
    'S2_recovery_P_per_1000': {'expansions': round(float(np.mean([rate(t, P) for t in list(EL.values()) + list(ER.values())] or [0])), 2),
                               'control': round(float(np.mean([rate(t, P) for t in EC.values()] or [0])), 2),
                               'p': perm_greater([rate(t, P) for t in list(EL.values()) + list(ER.values())], [rate(t, P) for t in EC.values()])},
    'S3_likeness': {'expansions': round(float(np.mean([max(cos(vec(text_lemmas(t)), v) for v in UNV.values()) for t in list(EL.values()) + list(ER.values())] or [0])), 3),
                    'control': round(float(np.mean([max(cos(vec(text_lemmas(t)), v) for v in UNV.values()) for t in EC.values()] or [0])), 3),
                    'p': perm_greater([max(cos(vec(text_lemmas(t)), v) for v in UNV.values()) for t in list(EL.values()) + list(ER.values())],
                                      [max(cos(vec(text_lemmas(t)), v) for v in UNV.values()) for t in EC.values()])},
    'S4_leakage_in_Paul': {lab: round(float(np.mean([len(ngrams(t) & NG_PAUL) / max(1, len(ngrams(t))) for t in D.values()] or [0])), 4)
                           for lab, D in (('EL', EL), ('ER', ER), ('EC', EC))}}
# ---- cross and lists
cmap = {u: c for u, (c, n) in agree.items()}; emap = {c: u for c, (u, n) in eagree.items()}
mutual = sum(1 for u, c in cmap.items() if emap.get(c) == u)
null = []
for _ in range(10000):
    a = dict(zip(UNITS, rng.choice(list(CH), 7))); b = dict(zip(CH, rng.choice(list(UNITS), 7))); null.append(sum(1 for u, c in a.items() if b[c] == u))
res['cross'] = {'mutual_pairs': mutual, 'p': round(float(np.mean([x >= mutual for x in null])), 4), 'compression_modal': cmap, 'expansion_modal': emap}
names = list(CH)
LISTS = {'Muratorian': ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome'], 'Victorinus': ['Rome', 'Corinth', 'Galatia', 'Ephesus', 'Thessalonica', 'Philippi', 'Colossae'],
         'Tertullian': ['Corinth', 'Galatia', 'Philippi', 'Thessalonica', 'Ephesus', 'Rome', None]}
WORK = {'Corinth': 'Smyrna', 'Ephesus': 'Ephesus', 'Philippi': 'Sardis', 'Colossae': 'Laodicea', 'Galatia': 'Philadelphia', 'Thessalonica': 'Thyatira', 'Rome': 'Pergamum'}
L2 = {n: {u: names[i] for i, u in enumerate(L) if u} for n, L in LISTS.items()}; L2['working'] = WORK
res['lists'] = {n: {'compression_agrees': sum(cmap.get(u) == c for u, c in d.items()), 'expansion_agrees': sum(emap.get(c) == u for u, c in d.items())} for n, d in L2.items()}
res['breaches'] = breaches; res['counts'] = {c: len(d) for c, d in (('CP', CP), ('CW', CW), ('CI', CI), ('EL', EL), ('ER', ER), ('EC', EC))}
res['sha256_of_this_file'] = hashlib.sha256(open(__file__, 'rb').read()).hexdigest()
json.dump(res, open(H / 'blind-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
