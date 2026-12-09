"""Candidate Revelation partners for every verse of 1–2 Thessalonians, to guide the reading (custody 5.19bd; the Corinth script, 5.19bc, with the books changed). Not a result:
the reading decides. Two calibrated instruments: PAIR (PHR-SEV-01, 5.19ba) and SENSE (UNIT-CAL-04/05). Top 3 of each,
all 405 verses of Revelation as candidates, with the lemmas shared."""
import csv, json, math, collections, itertools, pathlib
H = pathlib.Path(__file__).resolve().parent; csv.field_size_limit(10**8); key = lambda cv: tuple(map(int, cv.split(":")))
L = collections.defaultdict(set); S = collections.defaultdict(set); G = {}
toks = collections.defaultdict(list)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    bk, cv = r['ref'].split('!')[0].split(); k = (bk, cv)
    if bk in ('1TH', '2TH', 'REV'): toks[k].append(r['text'] + (r['after'] or ''))
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['type'] == 'proper': continue
    L[k].add(r['lemma'])
    for d in r['ln'].split(): S[k].add(d)
P = {k: {tuple(sorted(p)) for p in itertools.combinations(sorted(v), 2)} for k, v in L.items()}
NV = len(P); dfp = collections.Counter(p for s in P.values() for p in s); wp = {p: math.log(NV / n) for p, n in dfp.items()}
dfs = collections.Counter(x for s in S.values() for x in s); ws = {x: math.log(len(S) / n) for x, n in dfs.items()}
REV = sorted([k for k in L if k[0] == 'REV'], key=lambda k: key(k[1]))
out = {}
for k in sorted([k for k in L if k[0] in ('1TH', '2TH')], key=lambda k: (k[0], key(k[1]))):
    pa = sorted(REV, key=lambda r: -sum(wp[p] for p in P[k] & P[r]))[:3]
    se = sorted(REV, key=lambda r: -sum(ws[x] for x in S[k] & S[r]))[:3]
    out[f'{k[0]} {k[1]}'] = {'greek': ''.join(toks[k]).strip(),
        'pair': [{'rev': r[1], 'shared': sorted(L[k] & L[r])} for r in pa],
        'sense': [{'rev': r[1], 'shared': sorted(L[k] & L[r])} for r in se]}
revtext = {r[1]: ''.join(toks[r]).strip() for r in REV}
json.dump({'verses': out, 'revelation': revtext}, open(H / 'candidates.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out), 'verses')
