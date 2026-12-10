"""LETTERS-03 (custody 5.19ca; queue 54) — the form-slot instrument rebuilt: prescript-bounded windows, slots from the seven's own
structure, the oracles against the nations as the prophetic class, calibration judged against the majority rate.

Lee, 2026-12-10 09:23: "lets run it" (on LETTERS-02's results and queue 54). Design fixed here, committed and pushed before the run.

UNITS.
  ORACLE   the oracles against the nations, each oracle a unit: Amos 1:3–2:16 (8: Damascus, Gaza, Tyre, Edom, Ammon, Moab, Judah,
           Israel); Ezekiel 25–32 (16); Isaiah 13–23 (15). Jeremiah's oracles are left out: the Septuagint moves them
           (25:14–31:44) and their bounds would be a further judgment. 39 units.
  EDICT    the six of LETTERS-01 (Cyrus ×3, Rabshakeh, Sennacherib's letter, Jdt 2:5–13).
  GREEK    the 29 HELLENIC of LETTERS-01.
  scored, no centroid: the five written prophetic letters (P1–P5) and four dispatches (D1–D4); Revelation's seven; Revelation's
  frame (1:1–8 for the opening, 22:6–21 for the close and body); the 21 New Testament letters (MACULA Nestle 1904).
WINDOWS (verse-bounded, one rule for all). Opening: from the first verse through the first verse, within the first eight,
  that holds a greeting or formula (χαίρειν, χάρις, εἰρήνη, πληθυνθ-, τάδε λέγει, τάδε γράφει, οὕτως εἶπεν, λέγει κύριος); if
  none, the first verse. Closing: the last three verses. This catches Rom 1:7 and Rev 1:4, which LETTERS-02's word window missed.
SLOTS (from the seven's own order: messenger formula and title; "I know"; charge; call to repent; threat; hearing formula;
  promise to the one who conquers; with the Greek letter's and the greetings' marks beside them).
  Opening, present or absent: OPEN_TADE; OPEN_TITLED (τάδε λέγει ὁ/ἡ + a word); OPEN_CHAIREIN; OPEN_GRACE (χάρις with εἰρήνη);
  OPEN_PEACE (εἰρήνη without χάρις); OPEN_PLETH. Closing, present or absent: CLOSE_ERROSTHE; CLOSE_GRACE; CLOSE_HEAR (ἀκουσάτω,
  ἀκούσατε, ὁ ἔχων οὖς); CLOSE_CONQUER (νικ-). Body, rate per 100 words: OIDA; CHARGE (ἀνθ' ὧν, ἔχω κατά, ἕνεκεν); REPENT
  (μετανο-, ἐπιστρεψ-); THREAT (ἔρχομαι, ἥξω, κινήσω, πολεμήσω, ἀποκτεν-, βάλλω, παταξ-, ὀλεθρ-, ἐξαποστελῶ πῦρ, καταφάγεται);
  HEAR; PROMISE (δώσω); CONQUER; DECEIVE (ἀπατ-, πλαν-); COPY (ἀντιγραφ-); SEAL (σφραγ-). Surface regexes, accents off.
CALIBRATION. Features z-scored over the 74 reference units (a feature with no variance there keeps its raw value and pulls toward
  no centroid). Nearest-centroid (cosine), leave-one-out. Usable only if accuracy exceeds the majority rate (39/74) AND beats
  permuted labels (10,000, seed 54, p < 0.05). Balanced accuracy reported too.
TESTS (run whether or not usable; read only if usable).
  T1 the seven nearer the τάδε λέγει kinds than the Greek letter: mean over the seven of max(cos ORACLE, cos EDICT) − cos GREEK,
     against permuted labels (10,000).
  T2 which τάδε λέγει kind: mean over the seven of cos EDICT − cos ORACLE, two-sided against permuted labels (10,000).
  Placement of each New Testament letter, the frame, the prophetic letters and the dispatches: nearest kind and the cosines,
  reported, not tested.
READING, fixed now. Aune's prophetic edicts predicts T1 positive and is indifferent to T2; T2 says which of the two Septuagint
  forms the seven are nearer by these slots. Direction is not in question.
Output letters3-results.json. Breaches recorded, never fatal.
"""
import json, re, unicodedata, pathlib, csv, collections, hashlib
import numpy as np
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
src = open(H / 'letters.py', encoding='utf-8').read(); g = {'__file__': str(H / 'letters.py'), '__name__': 'letters_defs'}
exec(compile(src[:src.index("out = {'design'")], str(H / 'letters.py'), 'exec'), g)   # letters.py's inventory and span(), unchanged
INV, span, n, LXX = g['INV'], g['span'], g['n'], g['LXX']
rng = np.random.default_rng(54)
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': []}
ORACLES = [('Ἀμώς', a, b, w) for a, b, w in [('1:3', '1:5', 'Damascus'), ('1:6', '1:8', 'Gaza'), ('1:9', '1:10', 'Tyre'), ('1:11', '1:12', 'Edom'),
            ('1:13', '1:15', 'Ammon'), ('2:1', '2:3', 'Moab'), ('2:4', '2:5', 'Judah'), ('2:6', '2:16', 'Israel')]] + \
          [('Ἰεζεκιήλ', a, b, w) for a, b, w in [('25:1', '25:7', 'Ammon'), ('25:8', '25:11', 'Moab'), ('25:12', '25:14', 'Edom'), ('25:15', '25:17', 'Philistia'),
            ('26:1', '26:21', 'Tyre'), ('27:1', '27:36', 'Tyre lament'), ('28:1', '28:10', 'prince of Tyre'), ('28:11', '28:19', 'king of Tyre'),
            ('28:20', '28:26', 'Sidon'), ('29:1', '29:16', 'Egypt'), ('29:17', '29:21', 'Egypt for Nebuchadnezzar'), ('30:1', '30:19', 'day of Egypt'),
            ('30:20', '30:26', "Pharaoh's arm"), ('31:1', '31:18', 'the cedar'), ('32:1', '32:16', 'lament for Pharaoh'), ('32:17', '32:32', 'Egypt in Sheol')]] + \
          [('Ἠσαΐας', a, b, w) for a, b, w in [('13:1', '13:22', 'Babylon'), ('14:1', '14:23', 'king of Babylon'), ('14:24', '14:27', 'Assyria'),
            ('14:28', '14:32', 'Philistia'), ('15:1', '16:14', 'Moab'), ('17:1', '17:14', 'Damascus'), ('18:1', '18:7', 'Ethiopia'), ('19:1', '19:25', 'Egypt'),
            ('20:1', '20:6', 'Egypt and Ethiopia'), ('21:1', '21:10', 'the desert by the sea'), ('21:11', '21:12', 'Dumah'), ('21:13', '21:17', 'Arabia'),
            ('22:1', '22:14', 'valley of vision'), ('22:15', '22:23', 'Shebna'), ('23:1', '23:18', 'Tyre')]]
GREETING = r'\bχαιρειν\b|\bχαρισ\b|\bειρην|\bπληθυνθ|\bταδε (λεγει|γραφει)|\bουτωσ ειπεν|\bλεγει κυριοσ'
POS_O = {'OPEN_TADE': r'\bταδε (λεγει|γραφει)|\bουτωσ ειπεν', 'OPEN_TITLED': r'\bταδε λεγει (ο|η) \S+', 'OPEN_CHAIREIN': r'\bχαιρειν\b',
         'OPEN_GRACE': None, 'OPEN_PEACE': None, 'OPEN_PLETH': r'\bπληθυνθ'}
POS_C = {'CLOSE_ERROSTHE': r'\bερρωσ', 'CLOSE_GRACE': r'\bχαρισ\b', 'CLOSE_HEAR': r'\bακουσατω\b|\bακουσατε\b|\bο εχων ουσ', 'CLOSE_CONQUER': r'\bνικ'}
BODY = {'OIDA': r'\bοιδα\b', 'CHARGE': r'\bανθ ων\b|\bεχω κατα\b|\bενεκεν\b', 'REPENT': r'\bμετανο|\bεπιστρεψ',
        'THREAT': r'\bερχομαι\b|\bηξω\b|\bκινησω\b|\bπολεμησω\b|\bαποκτεν|\bβαλλω\b|\bπαταξ|\bολεθρ|\bεξαποστελω πυρ|\bκαταφαγεται\b',
        'HEAR': r'\bακουσατε\b|\bακουσατω\b|\bακουετε\b', 'PROMISE': r'\bδωσω\b', 'CONQUER': r'\bνικ', 'DECEIVE': r'\bαπατ|\bπλαν',
        'COPY': r'\bαντιγραφ', 'SEAL': r'σφραγ'}
FEATS = list(POS_O) + list(POS_C) + list(BODY)
def clean(t): return ' '.join(re.sub(r'[^\w\s]', ' ', n(t).replace('’', ' ').replace("'", ' ')).split())
def vec(verses):
    vs = [clean(t) for t in verses if t.strip()]
    k = next((i for i, t in enumerate(vs[:8]) if re.search(GREETING, t)), 0); op = ' '.join(vs[:k + 1]); cl = ' '.join(vs[-3:]); body = ' '.join(vs)
    v = []
    for f, p in POS_O.items():
        if f == 'OPEN_GRACE': v.append(1.0 if (re.search(r'\bχαρισ\b', op) and re.search(r'\bειρην', op)) else 0.0)
        elif f == 'OPEN_PEACE': v.append(1.0 if (re.search(r'\bειρην', op) and not re.search(r'\bχαρισ\b', op)) else 0.0)
        else: v.append(1.0 if re.search(p, op) else 0.0)
    for f, p in POS_C.items(): v.append(1.0 if re.search(p, cl) else 0.0)
    nw = max(1, len(body.split()))
    for f, p in BODY.items(): v.append(100 * len(re.findall(p, body)) / nw)
    return np.array(v), nw, k + 1
units = []
def add(uid, kind, what, verses):
    v, nw, ow = vec(verses); units.append(dict(id=uid, kind=kind, what=what, words=nw, opening_verses=ow, v=v))
for i, (bk, a, b, w) in enumerate(ORACLES, 1):
    try: add(f'O{i}', 'ORACLE', f'{bk} {a}–{b} {w}', [t for _, t in span(bk, a, b)])
    except Exception as e: res['breaches'].append(f'O{i} {bk} {a}–{b}: {type(e).__name__}: {e}')
for lid, kind, bk, a, b, desc in INV:
    k2 = {'HELLENIC': 'GREEK'}.get(kind, kind)
    try: add(lid, k2, desc, [t for _, t in span(bk, a, b)])
    except Exception as e: res['breaches'].append(f'{lid}: {type(e).__name__}: {e}')
PK = H.parent / 'blind' / 'packets'
rows = [l.rstrip('\n').split('\t') for l in open(PK / 'REV-store.txt', encoding='utf-8') if '\t' in l]; keys = [r for r, _ in rows]
rsp = lambda a, b: [t for _, t in rows[keys.index(a):keys.index(b) + 1]]
for i, c in enumerate(['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea'], 1):
    add(f'R{i}', 'REV7', f'to {c}', [l.rstrip('\n').split('\t')[1] for l in open(PK / f'E-L{i}.txt', encoding='utf-8') if '\t' in l])
vo, nwo, owo = vec(rsp('REV 1:1', 'REV 1:8')); vc, nwc, _ = vec(rsp('REV 22:6', 'REV 22:21'))
nO, nC = len(POS_O), len(POS_C)
units.append(dict(id='RF', kind='REVFRAME', what='Revelation 1:1–8 (opening) + 22:6–21 (close and body)', words=nwc, opening_verses=owo,
                  v=np.concatenate([vo[:nO], vc[nO:nO + nC], vc[nO + nC:]])))
MAC = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv')
NTL = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD']
vt = collections.defaultdict(lambda: collections.OrderedDict())
with open(MAC, encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        ref = r['ref'].split('!')[0]; bk = ref.split()[0]
        if bk in NTL: vt[bk].setdefault(ref, []).append(r['text'])
for bk in NTL: add(bk, 'NT', bk, [' '.join(w) for w in vt[bk].values()])
REFK = ['ORACLE', 'EDICT', 'GREEK']
L = [u for u in units if u['kind'] in REFK]
X = np.array([u['v'] for u in L]); mu, sd = X.mean(0), X.std(0); zero = sd == 0; mu[zero] = 0; sd[zero] = 1
Z = lambda v: (v - mu) / sd
lab = np.array([REFK.index(u['kind']) for u in L]); XZ = np.array([Z(u['v']) for u in L])
def cos(a, b): d = np.linalg.norm(a) * np.linalg.norm(b); return float(a @ b / d) if d else 0.0
def cents(XZ, lab): return [XZ[lab == k].mean(0) if (lab == k).any() else np.zeros(XZ.shape[1]) for k in range(3)]
def loo(lab):
    pred = []
    for i in range(len(L)):
        m = np.ones(len(L), bool); m[i] = False; C = cents(XZ[m], lab[m]); pred.append(int(np.argmax([cos(XZ[i], c) for c in C])))
    pred = np.array(pred); return (pred == lab).mean(), np.mean([(pred[lab == k] == k).mean() for k in range(3)])
acc, bal = loo(lab); k = sum(loo(rng.permutation(lab))[0] >= acc for _ in range(10000)); maj = np.bincount(lab).max() / len(lab)
res['calibration'] = dict(n=len(L), by_kind=dict(zip(REFK, np.bincount(lab).tolist())), loo_accuracy=round(float(acc), 4), balanced=round(float(bal), 4),
                          majority_rate=round(float(maj), 4), p=round((k + 1) / 10001, 4), usable=bool(acc > maj and (k + 1) / 10001 < 0.05),
                          zero_variance_features=[f for f, z in zip(FEATS, zero) if z])
C = cents(XZ, lab)
t1 = lambda v, C: max(cos(v, C[0]), cos(v, C[1])) - cos(v, C[2]); t2 = lambda v, C: cos(v, C[1]) - cos(v, C[0])
R7 = [Z(u['v']) for u in units if u['kind'] == 'REV7']
o1, o2 = np.mean([t1(v, C) for v in R7]), np.mean([t2(v, C) for v in R7]); k1 = k2 = 0
for _ in range(10000):
    Cp = cents(XZ, rng.permutation(lab)); k1 += np.mean([t1(v, Cp) for v in R7]) >= o1; k2 += abs(np.mean([t2(v, Cp) for v in R7])) >= abs(o2)
res['T1'] = dict(statistic=round(float(o1), 4), p=round((k1 + 1) / 10001, 4))
res['T2'] = dict(statistic_edict_minus_oracle=round(float(o2), 4), p_two_sided=round((k2 + 1) / 10001, 4))
res['units'] = [dict(id=u['id'], kind=u['kind'], what=u['what'], words=u['words'], opening_verses=u['opening_verses'],
                     nearest=REFK[int(np.argmax([cos(Z(u['v']), c) for c in C]))], cos=dict(zip(REFK, [round(cos(Z(u['v']), c), 3) for c in C])),
                     slots={f: round(float(x), 3) for f, x in zip(FEATS, u['v'])}) for u in units]
json.dump(res, open(H / 'letters3-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'units'}, ensure_ascii=False, indent=1))
for u in res['units']:
    if u['kind'] not in REFK: print(f"{u['id']:4} {u['kind']:9} {u['words']:6} ov {u['opening_verses']} nearest {u['nearest']:7} {u['cos']}")
