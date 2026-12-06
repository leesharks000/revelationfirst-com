"""Score PHR-02 against SEAL-PHR-02 (sha256 7dd2db98…): recall of the relations ledger by mode of use, Q1–Q6."""
import json, re, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
LED = HERE.parent / 'relations.jsonl'

NT = {'Revelation': 'RE', 'Matthew': 'MT', 'Galatians': 'GA', 'Luke': 'LU', 'Mark': 'MR', 'John': 'JOH', 'Romans': 'RO',
      '1 Corinthians': '1CO', '2 Corinthians': '2CO', 'James': 'JAS', 'Hebrews': 'HEB', '1 Thessalonians': '1TH',
      '2 Thessalonians': '2TH', '1 Peter': '1PE', '2 Peter': '2PE', 'Colossians': 'COL', 'Ephesians': 'EPH',
      'Philippians': 'PHP', '1 John': '1JO', '1 Timothy': '1TI', '2 Timothy': '2TI', 'Acts': 'AC', 'Jude': 'JUDE',
      'Titus': 'TIT', 'Philemon': 'PHM'}
LXX = {'Isa': 'Ἠσαΐας', 'Mic': 'Μιχαίας', 'Micah': 'Μιχαίας', 'Hos': 'Ὡσηέ', 'Jer': 'Ἱερεμίας', 'Jeremiah': 'Ἱερεμίας',
       'Deut': 'Δευτερονόμιον', 'Deuteronomy': 'Δευτερονόμιον', 'Ps': 'Ψαλμοί', 'Psalms': 'Ψαλμοί', 'Exod': 'Ἔξοδος',
       'Exodus': 'Ἔξοδος', 'Lev': 'Λευϊτικόν', 'Mal': 'Μαλαχίας', 'Gen': 'Γένεσις', 'Genesis': 'Γένεσις',
       'Zech': 'Ζαχαρίας', 'Num': 'Ἀριθμοί', '4Kgdms': 'Βασιλειῶν_Δʹ', 'Sir': 'Ἐκκλησιαστικός', 'Wisdom': 'Σοφία_Σαλομῶντος',
       'Tobit': 'Τωβίτ', 'Baruch': 'Βαρούχ', 'Job': 'Ἰώβ', 'Proverbs': 'Παροιμίαι', 'Ezekiel': 'Ἰεζεκιήλ', 'Ezek': 'Ἰεζεκιήλ',
       '4': 'Μακκαβαίων_Δ΄', 'Hab': 'Ἀμβακούμ', 'Amos': 'Ἀμώς', 'Joel': 'Ἰωήλ', 'Josh': 'Joshua', 'Dan': 'DAN'}
PHILO = {'Leg.': 'Legum_allegoriarum_libri_i_iii', 'Her.': 'Quis_rerum_divinarum_heres_sit', 'Fug.': 'De_fuga_et_inventione',
         'Conf.': 'De_confusione_linguarum', 'Mut.': 'De_mutatione_nominum', 'Spec.': 'De_specialibus_legibus_lib_i_iv_',
         'Decal.': 'De_decalogo', 'Opif.': 'De_opificio_mundi'}
GREEK_LXX = set(LXX.values())
import glob
PHILO_ALL = [pathlib.Path(f).stem.split('-', 1)[1] for f in glob.glob('/home/claude/repos/alexanarch/data/corpora/philo/text/*.txt')]

def books_of(t):
    """ledger text name -> set of instrument book labels, or None (not in the instrument)"""
    if t in NT: return {'NT:' + NT[t]}
    if t.startswith('LXX:'):
        k = t[4:].strip()
        g = LXX.get(k, k.replace(' ', '_'))
        if g == 'DAN' or k.startswith('Δανιήλ'): return {'LXX:Δανιήλ_(translatio_Graeca)', 'LXX:Δανιήλ_(Theodotionis_versio)'}
        if g == 'Joshua': return {'LXX:Joshua'}
        return {'LXX:' + g}
    if t.startswith('Josephus:'): return {'JOS:' + t.split(':', 1)[1].split()[0]}
    if t.startswith('Philo'):
        k = t.split(':', 1)[1].strip() if ':' in t else ''
        for a, g in PHILO.items():
            if k.startswith(a): return {'PHILO:' + g}
        if k:
            n = re.sub(r'[\s_]+', '', k).lower()
            return {'PHILO:' + p for p in PHILO_ALL if re.sub(r'_', '', p).lower() == n} or {'PHILO:?' + k}
        return {'PHILO:*'}
    return None

def loci(s):
    """locus string -> list of (start tuple, end tuple)"""
    s = re.sub(r'\bwith\b.*', '', s or '')
    out = []
    for m in re.finditer(r'(\d+):(\d+)(?:-(\d+))?((?:,\s*\d+(?![:\d]))*)', s):
        c, v = int(m.group(1)), int(m.group(2)); e = int(m.group(3)) if m.group(3) else v
        out.append(((c, v), (c, e)))
        for w in re.findall(r'\d+', m.group(4) or ''): out.append(((c, int(w)), (c, int(w))))
    if not out:
        for m in re.finditer(r'(?<![\d:])(\d+)\.(\d+)(?:-(\d+))?', s):
            a, b = int(m.group(1)), int(m.group(2)); e = int(m.group(3)) if m.group(3) else b
            out.append(((b,), (e,)))      # Philo book.section: units are numbered by section; the book is ambiguous
    if not out:
        for m in re.finditer(r'(?<![\d.:])(\d+)(?:-(\d+))?(?![\d.:])', s):
            a = int(m.group(1)); e = int(m.group(2)) if m.group(2) else a
            out.append(((a,), (e,)))
    return out

def tup(r):
    r = str(r).split()[-1]
    return tuple(int(x) for x in re.split(r'[:.]', r) if x.isdigit())

def tol(t, d):
    return t[:-1] + (t[-1] + d,)

def hits(lrange, s, e):
    (a, b) = lrange; s, e = tup(s), tup(e)
    if len(a) != len(s):
        if len(s) == 2 and len(a) == 1: s, e = (s[1],), (e[1],)   # Josephus book.section vs section
        else: return False
    return not (tol(e, 2) < a or b < tol(s, -2))

import os
LINKS = os.environ.get('LINKS', str(HERE / 'phr02-links.jsonl')); TAG = os.environ.get('TAG', 'phr02')
L = [json.loads(l) for l in open(LINKS)]
byp = collections.defaultdict(list)
for x in L:
    byp[(x['X'], x['Y'])].append(x); byp[(x['Y'], x['X'])].append(dict(x, x=x['y'], x2=x['y2'], y=x['x'], y2=x['x2']))
PH = sorted({x['Y'] for x in L if x['Y'].startswith('PHILO:')})

def mode(op):
    o = (op or '').lower()
    if not o.strip(): return 'NONE'
    if re.search(r'invert|turn|revers|oppos|negat|contrar', o): return 'TURN'
    if re.search(r'keep|kept|cite|citation|verbatim|words', o): return 'KEEP'
    return 'RESTRUCTURE'

R = [json.loads(l) for l in open(LED)]
tab = collections.defaultdict(lambda: collections.Counter()); unloc = collections.Counter(); rec_rows = []
for r in R:
    if len(r['texts']) != 2: unloc['not two texts'] += 1; continue
    A, B = r['texts']; ba, bb = books_of(A), books_of(B)
    if ba is None or bb is None: unloc['text not in instrument: ' + (A if ba is None else B)] += 1; continue
    la, lb = loci(r['loci'].get(A)), loci(r['loci'].get(B))
    if not la or not lb: unloc['no locus'] += 1; continue
    if 'PHILO:*' in ba: ba = set('PHILO:' + p.split(':', 1)[1] for p in PH)
    if 'PHILO:*' in bb: bb = set(PH)
    found = None
    for X in ba:
        for Y in bb:
            for x in byp.get((X, Y), ()):
                if any(hits(q, x['x'], x['x2']) for q in la) and any(hits(q, x['y'], x['y2']) for q in lb):
                    found = x; break
            if found: break
        if found: break
    m = mode(r['operation']); small = len(r['members']) < 3
    key = (m, 'lt3' if small else 'ge3')
    tab[key]['located'] += 1; tab[('bucket', r['bucket'])]['located'] += 1; tab[('ALL', '')]['located'] += 1
    if found:
        tab[key]['rec'] += 1; tab[('bucket', r['bucket'])]['rec'] += 1; tab[('ALL', '')]['rec'] += 1
        if found['opp']: tab[key]['opp'] += 1
        rec_rows.append(dict(id=r['id'], mode=m, texts=r['texts'], loci=r['loci'], op=r['operation'][:90],
                             link=dict(x=found['x'], x2=found['x2'], y=found['y'], y2=found['y2'], opp=found['opp'],
                                       oppairs=found.get('oppairs'), roots=found['roots'])))

def agg(m):
    c = collections.Counter()
    for k, v in tab.items():
        if k[0] == m: c.update(v)
    return c

out = dict(table={f'{k[0]}|{k[1]}': dict(v) for k, v in sorted(tab.items())}, unlocated=dict(unloc))
for m in ('TURN', 'KEEP', 'RESTRUCTURE', 'NONE'):
    c = agg(m); out[m] = dict(c, recall=round(c['rec'] / c['located'], 3) if c['located'] else None,
                              opp_share=round(c['opp'] / c['rec'], 3) if c['rec'] else None)
if TAG != 'phr02':
    json.dump(out, open(HERE / f'{TAG}-score.json', 'w'), ensure_ascii=False, indent=1)
    print({m: out[m] for m in ('TURN', 'KEEP', 'RESTRUCTURE', 'NONE')}); print(dict(tab_all=dict(tab[('ALL', '')])), {k[1]: dict(v) for k, v in tab.items() if k[0] == 'bucket'})
    raise SystemExit
P = json.load(open(HERE / 'phr02.json')); P1 = json.load(open(HERE / 'phr01.json'))
out['Q1'] = dict(strict=P['opp'], plain=P['plain'], phr01_opp=P1['opp'])
out['Q2'] = dict(TURN=out['TURN']['opp_share'], KEEP=out['KEEP']['opp_share'])
out['Q3'] = dict(KEEP=out['KEEP']['recall'], RESTRUCTURE=out['RESTRUCTURE']['recall'])
bt = {k[1]: v for k, v in tab.items() if k[0] == 'bucket'}
out['Q4'] = {b: dict(v, recall=round(v['rec'] / v['located'], 3)) for b, v in bt.items()}
re5 = sorted([r for r in P['pairs'] if r['X'] == 'NT:RE' and r['Y'].startswith('LXX:')], key=lambda r: -(r['cov_x'] - r['cov_x_exp']))
out['Q5'] = [(r['Y'][4:], r['cov_x'], r['cov_x_exp'], r['obs']) for r in re5[:8]]
def mt(c, bk, lc):
    return [x for x in byp.get(('NT:MT', 'LXX:' + bk), ()) if hits(loci(c)[0], x['x'], x['x2']) and hits(loci(lc)[0], x['y'], x['y2'])]
out['Q6'] = dict(mic=mt('2:6', 'Μιχαίας', '5:1'), zech=mt('27:9-10', 'Ζαχαρίας', '11:13'))
C12 = [('1:23', 'Ἠσαΐας', '7:14'), ('2:6', 'Μιχαίας', '5:1'), ('2:15', 'Ὡσηέ', '11:1'), ('2:18', 'Ἱερεμίας', '38:15'),
       ('3:3', 'Ἠσαΐας', '40:3'), ('4:15-16', 'Ἠσαΐας', '8:23'), ('8:17', 'Ἠσαΐας', '53:4'), ('12:18-21', 'Ἠσαΐας', '42:1-4'),
       ('13:14-15', 'Ἠσαΐας', '6:9-10'), ('13:35', 'Ψαλμοί', '77:2'), ('21:5', 'Ζαχαρίας', '9:9'), ('27:9-10', 'Ζαχαρίας', '11:13')]
out['matthew12'] = sum(1 for c in C12 if mt(*c))
json.dump(out, open(HERE / 'phr02-score.json', 'w'), ensure_ascii=False, indent=1)
with open(HERE / 'phr02-recovered.jsonl', 'w', encoding='utf-8') as f:
    for r in rec_rows: f.write(json.dumps(r, ensure_ascii=False) + '\n')
for k in ('Q1', 'Q2', 'Q3', 'Q4', 'Q5', 'matthew12', 'unlocated'): print(k, out[k])
print({m: out[m] for m in ('TURN', 'KEEP', 'RESTRUCTURE', 'NONE')})
print('Q6', {k: len(v) for k, v in out['Q6'].items()})
