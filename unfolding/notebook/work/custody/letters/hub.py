"""HUB-01 (custody 5.19ce) — the rare items Revelation shares with single letters: which side carries them as its own?

Lee, 2026-12-10 09:49: "lets run it" (on 5.19cd: test the scattered-hub pattern for the epistle-to-epistle arrow).

THE PROBLEM WITH THE NAIVE TEST, stated first. "Load-bearing in Revelation, isolated in the letter" points from Revelation to the
letter only if receivers do not themselves develop what they borrow. A borrower often does. So the test is calibrated on pairs
whose direction is not in question: Septuagint → Revelation and Septuagint → a New Testament letter. Whatever receivers do to a
borrowed item in this corpus, those pairs show it; then the Revelation–letter pairs are read against them.

ITEMS. Adjacent content-lemma pairs (nouns, verbs, adjectives, adverbs; a short stoplist of light verbs), unordered, within a
verse. New Testament: MACULA Nestle 1904 lemmas. Septuagint: the seated cleaned text, each form mapped to its most frequent New
Testament lemma (forms the New Testament lacks are not seen; declared).
  A  REV–LETTER: in Revelation and in one or two of the 21 letters, in no Gospel or Acts, and not in the Septuagint (a shared
     Septuagint source would make it a common borrowing, not a link between the two).
  B  LXX→REV: in Revelation and the Septuagint, in no other New Testament book.
  C  LXX→LETTER: in exactly one letter and the Septuagint, in no other New Testament book.
INTEGRATION of an item in a text T (a New Testament book, or each Septuagint book that holds it, averaged): how far the item's two
lemmas keep company in T beyond chance, outside the item itself — log((C − k + 0.5) / (E + 0.5)), C the verses of T holding both
lemmas, k the verses where they stand adjacent (the item's own occurrences), E = verses(T) · p(a) · p(b). High: the item is
woven into T's own vocabulary; low: it stands alone.
DIFFERENCE D = integration(receiver) − integration(source) for B and C; for A, D = integration(Revelation) − integration(letter).
CALIBRATION, sealed rule. The receiver profile is usable only if B and C both differ from zero with the same sign at p < 0.05
(sign-flip test on the item means, 10,000, seed 55).
READING, fixed now. If usable with sign s: an A mean of sign s says Revelation looks like the receiver (the letters first); an A
mean of sign −s says Revelation looks like the source (Revelation first). A per-letter table is reported. If the calibration is not
usable, integration does not mark direction in this corpus, and A is reported without a reading.
Output hub-results.json. Breaches recorded, never fatal.
"""
import json, re, csv, math, collections, unicodedata, hashlib, pathlib
import numpy as np
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
rng = np.random.default_rng(55)
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': []}
def nz(t): return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower().replace('ς', 'σ')
STOP = {nz(x) for x in ['εἰμί', 'γίνομαι', 'ἔχω', 'λέγω', 'ποιέω', 'δίδωμι', 'ἔρχομαι', 'οὕτως', 'νῦν', 'ἰδού', 'πολύς', 'πᾶς']}
MAC = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv')
NTV = collections.OrderedDict(); f2l = collections.defaultdict(collections.Counter)
with open(MAC, encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        ref = r['ref'].split('!')[0]; lem = nz(r['lemma'])
        if r['class'] in ('noun', 'verb', 'adj', 'adv'):
            f2l[nz(r['text'])][lem] += 1
            if lem not in STOP: NTV.setdefault(ref, []).append(lem)
            else: NTV.setdefault(ref, [])
        else: NTV.setdefault(ref, [])
F2L = {f: c.most_common(1)[0][0] for f, c in f2l.items()}
LETTERS = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD']
OTHER = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT']
books = collections.defaultdict(list)
for ref, ls in NTV.items(): books[ref.split()[0]].append(ls)
LXX = json.load(open(W / 'ledger/frames/lxx-clean.json', encoding='utf-8'))
TOK = re.compile(r'[Ͱ-Ͽἀ-῿]+')
for bk, vs in LXX.items():
    for _, t in vs: books['LXX:' + bk].append([F2L[w] for w in (nz(x) for x in TOK.findall(t)) if w in F2L and F2L[w] not in STOP])
def pairs(ls): return {tuple(sorted((a, b))) for a, b in zip(ls, ls[1:]) if a != b}
where = collections.defaultdict(set)
for bk, vs in books.items():
    for ls in vs:
        for p in pairs(ls): where[p].add(bk)
stats = {}
def bstats(bk):
    if bk not in stats:
        vs = books[bk]; n = len(vs); df = collections.Counter(l for ls in vs for l in set(ls)); stats[bk] = (n, df, [set(ls) for ls in vs], [pairs(ls) for ls in vs])
    return stats[bk]
def integ(bk, p):
    n, df, sets, prs = bstats(bk); a, b = p
    C = sum(1 for s in sets if a in s and b in s); k = sum(1 for q in prs if p in q); E = n * (df[a] / n) * (df[b] / n)
    return math.log((C - k + 0.5) / (E + 0.5))
A, B, Cc = [], [], []
for p, bks in where.items():
    nt = {b for b in bks if not b.startswith('LXX:')}; lx = sorted(b for b in bks if b.startswith('LXX:'))
    if nt & set(OTHER): continue
    lets = nt & set(LETTERS)
    if 'REV' in nt and 1 <= len(lets) <= 2 and not lx and nt <= ({'REV'} | lets):
        for L in lets: A.append(dict(pair=p, letter=L, rev=integ('REV', p), other=integ(L, p)))
    elif nt == {'REV'} and lx:
        B.append(dict(pair=p, lxx=lx, rev=integ('REV', p), src=float(np.mean([integ(x, p) for x in lx]))))
    elif len(nt) == 1 and nt <= set(LETTERS) and lx:
        L = next(iter(nt)); Cc.append(dict(pair=p, letter=L, lxx=lx, rec=integ(L, p), src=float(np.mean([integ(x, p) for x in lx]))))
def signflip(d, n=10000):
    d = np.array(d); obs = d.mean(); k = sum(abs((d * rng.choice([-1, 1], len(d))).mean()) >= abs(obs) for _ in range(n)); return round(float(obs), 4), round((k + 1) / (n + 1), 4)
dB = [x['rev'] - x['src'] for x in B]; dC = [x['rec'] - x['src'] for x in Cc]; dA = [x['rev'] - x['other'] for x in A]
mB, pB = signflip(dB); mC, pC = signflip(dC); mA, pA = signflip(dA)
usable = bool(pB < 0.05 and pC < 0.05 and np.sign(mB) == np.sign(mC))
res['calibration'] = dict(LXX_to_REV=dict(n=len(dB), mean_receiver_minus_source=mB, p=pB), LXX_to_LETTER=dict(n=len(dC), mean_receiver_minus_source=mC, p=pC), usable=usable)
res['A'] = dict(n=len(dA), mean_rev_minus_letter=mA, p=pA)
if usable:
    s = np.sign(mB); res['A']['reading'] = ('Revelation looks like the receiver (the letters first)' if np.sign(mA) == s else 'Revelation looks like the source (Revelation first)') + (' — not significant' if pA >= 0.05 else '')
else: res['A']['reading'] = 'no reading: integration does not mark direction in this corpus'
per = collections.defaultdict(list)
for x in A: per[x['letter']].append(x['rev'] - x['other'])
res['per_letter'] = {L: dict(n=len(v), mean=round(float(np.mean(v)), 3)) for L, v in sorted(per.items(), key=lambda kv: -len(kv[1]))}
res['A_items'] = [dict(pair=list(x['pair']), letter=x['letter'], rev=round(x['rev'], 3), letter_integ=round(x['other'], 3)) for x in sorted(A, key=lambda x: x['letter'])]
json.dump(res, open(H / 'hub-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'A_items'}, ensure_ascii=False, indent=1))
