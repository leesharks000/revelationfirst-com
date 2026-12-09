"""CORINTH-MAP-01 (exploratory; custody 5.19bc). Lee, 2026-12-09 16:59: "lets now do a solid mapping of corinth against all
of revelation. thats our strongest match, with philadelphia - if we can now see the relationship between the church mapping,
and the whole book mapping, that may tell us what the algorithm is, all us to confirm it elsewhere".
Instrument: PHR-SEV-01's pair score (calibrated, 5.19ba). First run (z >= 4 over the row) was degenerate: a single shared pair
of near-function words (εἰμί with καί) reached the ceiling z of a sparse row; recorded and replaced. LINK, second run: the
lemmas in more than 4% of NT verses are set aside as too common to carry a link; a Pauline verse is linked to its best
Revelation verse (all 405) when the two share at least MINL of the remaining content lemmas (MINL = 2; the run at 3 gave Corinth 14 links, kept in the record). Each church's map: the top 20 verses
outside 2:1–3:22 of each verse of its letter (refrains standing alone excluded). Enrichment of a unit's outside links in a
church map = share of links in the map / share of outside verses in the map."""
import csv, json, math, collections, itertools, pathlib, statistics
H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8); key = lambda cv: tuple(map(int, cv.split(":")))
L = collections.defaultdict(set)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    if r['class'] not in ('noun', 'verb', 'adj', 'adv') or r['type'] == 'proper': continue
    bk, cv = r['ref'].split('!')[0].split(); L[(bk, cv)].add(r['lemma'])
vdf = collections.Counter(x for v in L.values() for x in v); COMMON = {x for x, n in vdf.items() if n > 0.04 * len(L)}
P = {k: {tuple(sorted(p)) for p in itertools.combinations(sorted(v), 2)} for k, v in L.items()}
LR = {k: v - COMMON for k, v in L.items()}
NV = len(P); dfp = collections.Counter(p for s in P.values() for p in s); w = {p: math.log(NV / n) for p, n in dfp.items()}
MINL = 2
REV = sorted([k[1] for k in P if k[0] == 'REV'], key=key)
inl = lambda cv: (2, 1) <= key(cv) <= (3, 22)
OUT = [cv for cv in REV if not inl(cv)]
inv = collections.defaultdict(list)
for cv in REV:
    for p in P[('REV', cv)]: inv[p].append(cv)
def row(pairs):
    s = collections.Counter()
    for p in pairs:
        for cv in inv.get(p, ()): s[cv] += w[p]
    return s
CH = {'Ephesus': ((2, 1), (2, 7)), 'Smyrna': ((2, 8), (2, 11)), 'Pergamum': ((2, 12), (2, 17)), 'Thyatira': ((2, 18), (2, 29)),
      'Sardis': ((3, 1), (3, 6)), 'Philadelphia': ((3, 7), (3, 13)), 'Laodicea': ((3, 14), (3, 22))}
REFR = {'2:29', '3:6', '3:13', '3:22'}
def church_of(cv):
    for c, (lo, hi) in CH.items():
        if lo <= key(cv) <= hi: return c
SECT = [('1 prologue, vision', (1, 1), (1, 20)), ('2–3 letters', (2, 1), (3, 22)), ('4–5 throne, scroll', (4, 1), (5, 14)), ('6–8:5 seals', (6, 1), (8, 5)),
        ('8:6–11 trumpets', (8, 6), (11, 19)), ('12–14 woman, beasts, Lamb', (12, 1), (14, 20)), ('15–16 bowls', (15, 1), (16, 21)),
        ('17–19:10 Babylon', (17, 1), (19, 10)), ('19:11–20 rider, thousand years, judgment', (19, 11), (20, 15)), ('21–22:5 new Jerusalem', (21, 1), (22, 5)), ('22:6–21 close', (22, 6), (22, 21))]
def sect(cv):
    for n, lo, hi in SECT:
        if lo <= key(cv) <= hi: return n
cmap = {}
for c, (lo, hi) in CH.items():
    m = set()
    for cv in REV:
        if lo <= key(cv) <= hi and cv not in REFR:
            s = row(P[('REV', cv)]); m |= set(sorted([o for o in OUT], key=lambda o: (-s[o], key(o)))[:20])
    cmap[c] = m
def links(bks):
    out = []
    for k in sorted([k for k in P if k[0] in bks], key=lambda k: (bks.index(k[0]), key(k[1]))):
        s = row(P[k])
        cands = [cv for cv in REV if len(LR[k] & LR[('REV', cv)]) >= MINL]
        if not cands: continue
        b = max(cands, key=lambda cv: (s[cv], -key(cv)[0])); z = len(LR[k] & LR[('REV', b)])
        if True:
            shared = sorted(LR[k] & LR[('REV', b)])
            out.append({'src': f'{k[0]} {k[1]}', 'rev': b, 'shared_lemmas': z, 'score': round(s[b], 1), 'lemmas': shared})
    return out
UNITS = [('Corinth', ['1CO', '2CO']), ('Ephesus', ['EPH']), ('Philippi', ['PHP']), ('Colossae', ['COL']), ('Galatia', ['GAL']), ('Thessalonica', ['1TH', '2TH']), ('Rome', ['ROM'])]
res = {}
for u, bks in UNITS:
    lk = links(bks); outl = [l for l in lk if not inl(l['rev'])]; inn = [l for l in lk if inl(l['rev'])]
    enr = {c: round((sum(1 for l in outl if l['rev'] in cmap[c]) / max(1, len(outl))) / (len(cmap[c]) / len(OUT)), 2) for c in CH}
    sec = collections.Counter(sect(l['rev']) for l in lk)
    secsize = {n: sum(1 for cv in REV if lo <= key(cv) <= hi) for n, lo, hi in SECT}
    secenr = {n: round((sec[n] / len(lk)) / (secsize[n] / len(REV)), 2) for n, _, _ in SECT} if lk else {}
    res[u] = {'links': len(lk), 'into_letters': dict(collections.Counter(church_of(l['rev']) for l in inn)), 'enrichment_in_church_maps': enr,
              'section_counts': dict(sec), 'section_enrichment': secenr, 'all_links': lk}
    print(f"\n== {u}: {len(lk)} links (>=MINL shared lemmas); into the letters: {res[u]['into_letters']}")
    print('   enrichment in church maps:', enr)
    if u == 'Corinth':
        print('   by section (count, enrichment):'); [print(f'     {n:<42} {sec[n]:>3}  {secenr[n]}') for n, _, _ in SECT]
json.dump(res, open(H / 'corinth-map-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('\nCorinth links, strongest 40:')
for l in sorted(res['Corinth']['all_links'], key=lambda l: -l['shared_lemmas'])[:40]: print('  ', l['src'], '->', l['rev'], l['shared_lemmas'], l['lemmas'])
