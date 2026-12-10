"""LETTERS-02 (custody 5.19by; queue 53) — a form-slot instrument over the Septuagint's documents, Revelation's seven and frame,
and the New Testament letters: which carry the edict's slots, which the encyclical's.

Lee, 2026-12-10 09:18: "adopted. lets run it" (on LETTERS-01, 5.19bx, and its queue 53). Design fixed here, committed and pushed
before the run.

UNITS. The 44 Septuagint documents of LETTERS-01 (letters.py INV, same ranges); Revelation's seven (E-L1..7) and its frame
(1:1–8; 22:6–21); the 21 New Testament letters (Romans to Jude, MACULA Nestle 1904 surface text). One path for all: accents off,
lowercase, final sigma folded; surface regexes (they see inflected forms by their stems; declared, not lemma-based).
SLOTS. Positional (present or absent): OPEN_TADE (τάδε λέγει / τάδε γράφει / οὕτως εἶπεν in the first 30 words); OPEN_TITLED
(τάδε λέγει ὁ/ἡ + a word, first 30); OPEN_CHAIREIN (χαίρειν, first 40); OPEN_GRACE (χάρις with εἰρήνη, first 60); OPEN_PLETH
(πληθυνθ-, first 60); CLOSE_ERROSTHE (ἐρρωσ-, last 40); CLOSE_GRACE (χάρις, last 40). Body (rate per 100 words): OIDA (οἶδα),
CHARGE (ἀνθ' ὧν, ἔχω κατά), REPENT (μετανο-, ἐπιστρεψ-), THREAT (ἔρχομαι, ἥξω, παταξ-, ἀποκτεν-, πολεμ-, ὀλεθρ-), PROMISE
(δώσω, ζήσεσθε/ζήσετε, οὐ μὴ ἀποθάν-), HEAR (ἀκούσατε, ἀκουσάτω, ἀκούετε), SEAL (σφραγ-), COPY (ἀντιγραφ-), DECEIVE (ἀπατ-,
πλαν-), CONQUER (νικ-). Body slots are rates so that a long letter does not carry every slot by length alone.
CALIBRATION, first. Each feature z-scored over the 40 Septuagint documents of the three document kinds (PROPHETIC 5, EDICT 6,
HELLENIC 29; DISPATCH, 4 narrative reports, are scored but form no centroid). Nearest-centroid (cosine) leave-one-out over those
40: accuracy against chance by permutation of the kind labels (10,000, seed 53). The instrument is usable if p < 0.05.
CLASSIFICATION. Each Revelation unit and each New Testament letter is assigned its nearest kind, with the cosine to each
centroid. Test: are Revelation's seven nearer the τάδε λέγει kinds (EDICT or PROPHETIC) than the HELLENIC, beyond chance? The
statistic is the mean over the seven of (max(cos EDICT, cos PROPHETIC) − cos HELLENIC); null, the kind labels of the 40
permuted and the centroids rebuilt (10,000). The same statistic is reported for Revelation's frame and for each New Testament
letter, without a test.
READING, fixed now. A positive result says only that, by these slots, the seven sit with the Septuagint's τάδε λέγει
documents rather than its Greek letters; the conventional account (Aune's prophetic edicts) predicts the same. What is new is
where the New Testament letters and Revelation's frame fall on the same scale. Direction is not in question here.
Output letters2-results.json. Breaches recorded, never fatal.
"""
import json, re, unicodedata, pathlib, csv, collections, hashlib
import numpy as np
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
src = open(H / 'letters.py', encoding='utf-8').read()
g = {'__file__': str(H / 'letters.py'), '__name__': 'letters_defs'}
exec(compile(src[:src.index("out = {'design'")], str(H / 'letters.py'), 'exec'), g)   # letters.py's inventory and span(), unchanged
INV, span, n = g['INV'], g['span'], g['n']
rng = np.random.default_rng(53)
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': []}
POS = {'OPEN_TADE': (r'\bταδε (λεγει|γραφει)|\bουτωσ ειπεν', 'first', 30), 'OPEN_TITLED': (r'\bταδε λεγει (ο|η) \S+', 'first', 30),
       'OPEN_CHAIREIN': (r'\bχαιρειν\b', 'first', 40), 'OPEN_GRACE': (r'\bχαρισ\b.*\bειρην', 'first', 60),
       'OPEN_PLETH': (r'\bπληθυνθ', 'first', 60), 'CLOSE_ERROSTHE': (r'\bερρωσ', 'last', 40), 'CLOSE_GRACE': (r'\bχαρισ\b', 'last', 40)}
BODY = {'OIDA': r'\bοιδα\b', 'CHARGE': r'\bανθ ων\b|\bεχω κατα\b', 'REPENT': r'\bμετανο|\bεπιστρεψ', 'THREAT': r'\bερχομαι\b|\bηξω\b|\bπαταξ|\bαποκτεν|\bπολεμ|\bολεθρ',
        'PROMISE': r'\bδωσω\b|\bζησεσθε\b|\bζησετε\b|\bου μη αποθαν', 'HEAR': r'\bακουσατε\b|\bακουσατω\b|\bακουετε\b', 'SEAL': r'σφραγ',
        'COPY': r'\bαντιγραφ', 'DECEIVE': r'\bαπατ|\bπλαν', 'CONQUER': r'\bνικ'}
FEATS = list(POS) + list(BODY)
def vec(text):
    t = re.sub(r'[^\w\s]', ' ', n(text).replace('’', ' ').replace("'", ' ')); w = t.split(); s = ' '.join(w)
    v = []
    for k, (p, where, m) in POS.items():
        seg = ' '.join(w[:m] if where == 'first' else w[-m:]); v.append(1.0 if re.search(p, seg) else 0.0)
    for k, p in BODY.items(): v.append(100 * len(re.findall(p, s)) / max(1, len(w)))
    return np.array(v), len(w)
units = []
for lid, kind, bk, a, b, desc in INV:
    try:
        text = ' '.join(t for _, t in span(bk, a, b)); v, nw = vec(text); units.append(dict(id=lid, kind=kind, what=desc, words=nw, v=v))
    except Exception as e: res['breaches'].append(f'{lid}: {type(e).__name__}: {e}')
PK = H.parent / 'blind' / 'packets'
rows = [l.rstrip('\n').split('\t') for l in open(PK / 'REV-store.txt', encoding='utf-8') if '\t' in l]; keys = [r for r, _ in rows]
rsp = lambda a, b: ' '.join(t for _, t in rows[keys.index(a):keys.index(b) + 1])
for i, c in enumerate(['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea'], 1):
    text = ' '.join(l.rstrip('\n').split('\t')[1] for l in open(PK / f'E-L{i}.txt', encoding='utf-8') if '\t' in l)
    v, nw = vec(text); units.append(dict(id=f'R{i}', kind='REV7', what=f'to {c}', words=nw, v=v))
v1, nw1 = vec(rsp('REV 1:1', 'REV 1:8')); v2, nw2 = vec(rsp('REV 22:6', 'REV 22:21'))
vf = np.concatenate([v1[:5], v2[5:7], (v1[7:] * nw1 + v2[7:] * nw2) / (nw1 + nw2)])   # opening slots from 1:1–8, closing from 22:6–21
units.append(dict(id='RF', kind='REVFRAME', what='Revelation 1:1–8 + 22:6–21', words=nw1 + nw2, v=vf))
MAC = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv')
NTL = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD']
words = collections.defaultdict(list)
with open(MAC, encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        bk = r['ref'].split()[0]
        if bk in NTL: words[bk].append(r['text'])
for bk in NTL:
    v, nw = vec(' '.join(words[bk])); units.append(dict(id=bk, kind='NT', what=bk, words=nw, v=v))
L = [u for u in units if u['kind'] in ('PROPHETIC', 'EDICT', 'HELLENIC')]
X = np.array([u['v'] for u in L]); mu, sd = X.mean(0), X.std(0); sd[sd == 0] = 1
Z = lambda v: (v - mu) / sd
K = ['PROPHETIC', 'EDICT', 'HELLENIC']; lab = np.array([K.index(u['kind']) for u in L]); XZ = np.array([Z(u['v']) for u in L])
def cos(a, b): d = np.linalg.norm(a) * np.linalg.norm(b); return float(a @ b / d) if d else 0.0
def cents(XZ, lab): return [XZ[lab == k].mean(0) for k in range(3)]
def loo(lab):
    hit = 0
    for i in range(len(L)):
        m = np.ones(len(L), bool); m[i] = False; C = cents(XZ[m], lab[m]); hit += int(np.argmax([cos(XZ[i], c) for c in C])) == lab[i]
    return hit / len(L)
acc = loo(lab); k = sum(loo(rng.permutation(lab)) >= acc for _ in range(10000))
res['calibration'] = dict(n=len(L), loo_accuracy=round(acc, 4), p=round((k + 1) / 10001, 4), usable=bool((k + 1) / 10001 < 0.05),
                          majority_rate=round(float(np.bincount(lab).max() / len(lab)), 4), permutations=10000)
C = cents(XZ, lab)
def stat(vz, C): return max(cos(vz, C[0]), cos(vz, C[1])) - cos(vz, C[2])
out = []
for u in units:
    vz = Z(u['v']); cs = [cos(vz, c) for c in C]
    out.append(dict(id=u['id'], kind=u['kind'], what=u['what'], words=u['words'], nearest=K[int(np.argmax(cs))],
                    cos=dict(zip(K, [round(x, 3) for x in cs])), tade_minus_hellenic=round(stat(vz, C), 3),
                    slots={f: (round(float(x), 3)) for f, x in zip(FEATS, u['v'])}))
res['units'] = out
R7 = [Z(u['v']) for u in units if u['kind'] == 'REV7']; obs = float(np.mean([stat(v, C) for v in R7])); k = 0
for _ in range(10000):
    p = rng.permutation(lab); Cp = cents(XZ, p); k += np.mean([stat(v, Cp) for v in R7]) >= obs
res['test_rev7'] = dict(statistic=round(obs, 4), p=round((k + 1) / 10001, 4))
json.dump(res, open(H / 'letters2-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k not in ('units',)}, ensure_ascii=False, indent=1))
for u in out:
    if u['kind'] in ('REV7', 'REVFRAME', 'NT', 'DISPATCH'): print(f"{u['id']:4} {u['kind']:8} {u['words']:6} nearest {u['nearest']:9} {u['cos']} Δ {u['tade_minus_hellenic']}")
