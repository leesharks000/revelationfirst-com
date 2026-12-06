"""COMP-04 (sealed: SEAL-COMP-04.md): clause grain. Loader, salience and attachments from COMP-03 (itself built on COMP-02): complementarity on received fields (Westcott–Hort decisive; the received union beside it). Sealed: SEAL-COMP-02.md.
Loader, salience, field verse lists and test() are COMP-01's (comp01.py), unchanged; only the attachment of NT books is replaced."""
import sys; sys.argv = [sys.argv[0]]
import collections, json, math, re, itertools, statistics
import numpy as np
import cfg_multi as M
HERE = __import__('pathlib').Path(__file__).resolve().parent
DFMAX = 100; MINSH = int(__import__('os').environ.get('MINSH', 2)); DRAWS = 10000
MAP = HERE.parent / 'map'
def fam(b):
    if not b.startswith('LXX:'): return b
    n = b[4:]
    if n == 'The_Old_Testament_in_Greek': return 'LXX:Joshua'
    for k in ('Δανιήλ', 'Σουζάννα', 'Βὴλ'):
        if n.startswith(k): return 'LXX:' + k
    return b
units = []      # (book, family, chapter, verse, roots)
for b, v in M.books.items():
    if b == 'LXX:Ὠδαί': continue
    for ref, rs in v:
        m = re.match(r'(\d+):(\d+)', ref)
        c, vv = (int(m.group(1)), int(m.group(2))) if m else (None, None)
        units.append((b, fam(b), c, vv, set(rs)))
df = collections.Counter(r for u in units for r in u[4])
RARE = lambda r: df[r] <= DFMAX
occ = collections.defaultdict(list)
for i, u in enumerate(units):
    if u[0].startswith('LXX:') and u[2] is not None:
        for r in u[4]:
            if RARE(r): occ[r].append(i)
def attach(i):
    """Septuagint unit indices attached to unit i (>= MINSH shared rare roots)"""
    c = collections.Counter()
    for r in units[i][4]:
        if RARE(r):
            for j in occ[r]: c[j] += 1
    return [j for j, n in c.items() if n >= MINSH]
# salience: attachments from Philo, Josephus, other Septuagint families
sal = collections.Counter()
for i, u in enumerate(units):
    if u[0].startswith(('PHILO:', 'JOS:', 'LXX:')):
        for j in attach(i):
            if units[j][1] != u[1]: sal[j] += 1

# ---- attachment from the received map (SEAL-COMP-02 2.1, 2.2)
WHC = {'MT': 'NT:MT', 'MR': 'NT:MR', 'LU': 'NT:LU', 'JOH': 'NT:JOH', 'AC': 'NT:AC', 'RO': 'NT:RO', '1CO': 'NT:1CO', '2CO': 'NT:2CO', 'GAL': 'NT:GA',
       'EPH': 'NT:EPH', 'PHP': 'NT:PHP', 'COL': 'NT:COL', '1TH': 'NT:1TH', '2TH': 'NT:2TH', '1TI': 'NT:1TI', '2TI': 'NT:2TI', 'TIT': 'NT:TIT',
       'HEB': 'NT:HEB', 'JAS': 'NT:JAS', '1PE': 'NT:1PE', '2PE': 'NT:2PE', 'JUDE': 'NT:JUDE', 'REV': 'NT:RE'}
seatbooks = {u[0] for u in units if u[0].startswith('LXX:')}
FIELDS = {(u[1], u[2]) for u in units if u[0].startswith('LXX:') and u[2] is not None}
def loc(lxx):
    b, cv = lxx.rsplit(' ', 1)
    if not re.fullmatch(r'\d+:\d+', cv): return None                # a WH reference with no verse ("Deut xxxiii f.") gives no verse to take
    c, v = map(int, cv.split(':')); full = 'LXX:' + b
    if full not in seatbooks: return None
    return (fam(full), c, v)
PRINTED = {'Is': 'Ἠσαΐας', 'Jer': 'Ἱερεμίας', 'Deut': 'Δευτερονόμιον', 'Gen': 'Γένεσις', 'Ex': 'Ἔξοδος', 'Zech': 'Ζαχαρίας', 'Zeph': 'Σοφονίας',
           'Ez': 'Ἰεζεκιήλ', 'Ps': 'Ψαλμοί', 'Lev': 'Λευϊτικόν', 'Num': 'Ἀριθμοί', 'Hos': 'Ὡσηέ', 'Mic': 'Μιχαίας'}
def printed_loc(r):
    """a WH row unresolved in the seat: its printed locus, when the chapter is in the seat (SEAL-COMP-02 2.1)"""
    m = re.match(r'(\w+)\s+([ivxlc]+)\s*(?:\(([ivxlc]+)\))?\s*(\d+)', r['ot_printed'])
    if not m or m.group(1) not in PRINTED: return None
    R = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100}
    def rom(s):
        t = 0
        for a, b in zip(s, s[1:] + ' '): v = R[a]; t += -v if b in R and R[b] > v else v
        return t
    ch = rom(m.group(3) or m.group(2)); full = 'LXX:' + PRINTED[m.group(1)]
    return (fam(full), ch, int(m.group(4))) if (fam(full), ch) in FIELDS else None
def add(T, src, nt, l):
    if l and (l[0], l[1]) in FIELDS: T[nt][(l[0], l[1])].add(l[2]); SRC[(nt, l)].add(src)
SRC = collections.defaultdict(set)
WH = json.load(open(MAP / 'map-WH.json', encoding='utf-8'))
take_wh = collections.defaultdict(lambda: collections.defaultdict(set))
for r in WH:
    nt = WHC[r['nt'].split()[0]]
    add(take_wh, 'WH', nt, loc(r['lxx']) if r.get('lxx') and r.get('nt_resolved') else printed_loc(r))
take_un = collections.defaultdict(lambda: collections.defaultdict(set))
for nt, F in take_wh.items():
    for f, vs in F.items(): take_un[nt][f] |= vs
for fn, lab, ntf in [('map-Swete1906.json', 'Swete 1906', lambda r: 'NT:RE'), ('map-Charles1920.json', 'Charles 1920', lambda r: 'NT:RE'),
                     ('map-GalCommentators.json', 'Burton/Lightfoot', lambda r: 'NT:GA'),
                     ('map-Swete1900.json', 'Swete 1900', lambda r: WHC[r['nt'].split()[0]])]:
    for r in json.load(open(MAP / fn, encoding='utf-8'))['rows']:
        if r.get('lxx'): add(take_un, lab, ntf(r), loc(r['lxx']))
# field verse lists with salience (merged versions: salience summed over versions)
fv = collections.defaultdict(lambda: collections.Counter())
for j, u in enumerate(units):
    if u[0].startswith('LXX:') and u[2] is not None: fv[(u[1], u[2])][u[3]] += 1 + sal[j] - (1 if fv[(u[1], u[2])][u[3]] else 0)
rng = np.random.default_rng(20261205)
def test(A, B):
    shared = sorted(set(take[A]) & set(take[B]))
    obs = obs1 = 0; draws = np.zeros(DRAWS); rows = []
    for f in shared:
        V = sorted(fv[f]); w = np.array([fv[f][v] for v in V], float); p = w / w.sum()
        a, b = take[A][f], take[B][f]; o = len(a & b)
        o1 = sum(1 for x in a if any(abs(x - y) <= 1 for y in b))
        obs += o; obs1 += o1
        na, nb = min(len(a), len(V)), min(len(b), len(V))
        for d in range(DRAWS):
            sa = set(rng.choice(len(V), na, replace=False, p=p)); sb = set(rng.choice(len(V), nb, replace=False, p=p))
            draws[d] += len(sa & sb)
        sA = statistics.mean(fv[f][x] for x in a); sB = statistics.mean(fv[f][x] for x in b)
        rows.append(dict(field=f'{f[0][4:]} {f[1]}', A=sorted(a), B=sorted(b), both=o, salA=round(sA, 2), salB=round(sB, 2), size=len(V)))
    if not shared: return None
    sd = draws.std() or 1e-9
    return dict(A=A, B=B, fields=len(shared), obs=obs, obs1=obs1, mean=round(draws.mean(), 2), z=round((obs - draws.mean()) / sd, 2),
                p_low=round(float((draws <= obs).mean()), 4), rows=rows)
rng = np.random.default_rng(20261205)
def test(A, B):
    shared = sorted(set(take[A]) & set(take[B]))
    obs = obs1 = 0; draws = np.zeros(DRAWS); rows = []
    for f in shared:
        V = sorted(fv[f]); w = np.array([fv[f][v] for v in V], float); p = w / w.sum()
        a, b = take[A][f], take[B][f]; o = len(a & b)
        o1 = sum(1 for x in a if any(abs(x - y) <= 1 for y in b))
        obs += o; obs1 += o1
        na, nb = min(len(a), len(V)), min(len(b), len(V))
        for d in range(DRAWS):
            sa = set(rng.choice(len(V), na, replace=False, p=p)); sb = set(rng.choice(len(V), nb, replace=False, p=p))
            draws[d] += len(sa & sb)
        sA = statistics.mean(fv[f][x] for x in a); sB = statistics.mean(fv[f][x] for x in b)
        rows.append(dict(field=f'{f[0][4:]} {f[1]}', A=sorted(a), B=sorted(b), both=o, salA=round(sA, 2), salB=round(sB, 2), size=len(V)))
    if not shared: return None
    sd = draws.std() or 1e-9
    return dict(A=A, B=B, fields=len(shared), obs=obs, obs1=obs1, mean=round(draws.mean(), 2), z=round((obs - draws.mean()) / sd, 2),
                p_low=round(float((draws <= obs).mean()), 4), rows=rows)


# ---- our reading (SEAL-COMP-03 2.1): map/reading/audit.json
OURS = json.load(open(MAP / 'reading' / 'audit.json', encoding='utf-8'))
def ours_take(levels):
    T = collections.defaultdict(lambda: collections.defaultdict(set))
    for r in OURS:
        if r['confidence'] not in levels: continue
        b, cv = r['lxx'].rsplit(' ', 1)
        if not re.fullmatch(r'\d+:\d+', cv): continue
        c, v = map(int, cv.split(':')); full = 'LXX:' + b
        if full not in seatbooks: continue
        nt = 'NT:GA' if r['nt'].startswith('GAL') else 'NT:RE'
        l = (fam(full), c, v)
        if (l[0], l[1]) in FIELDS: T[nt][(l[0], l[1])].add(v); SRC[(nt, l)].add('ours (' + r['reader'][7:-4] + ', ' + r['confidence'] + ')')
    return T
def merge(*Ts):
    M_ = collections.defaultdict(lambda: collections.defaultdict(set))
    for T in Ts:
        for nt, F in T.items():
            for f, vs in F.items(): M_[nt][f] |= vs
    return M_
ours_pc = ours_take({'certain', 'probable'}); ours_all = ours_take({'certain', 'probable', 'possible'})
ATT = [('decisive: received + ours (probable, certain)', merge(take_un, ours_pc)), ('received + ours (all confidences)', merge(take_un, ours_all)),
       ('ours alone (probable, certain)', ours_pc), ('received alone', take_un)]

# ======== COMP-04: clause grain (SEAL-COMP-04 §2) ========
import unicodedata, csv
def plain(x): return ''.join(ch for ch in unicodedata.normalize('NFD', x.lower()) if unicodedata.category(ch) != 'Mn').replace('ς', 'σ')
GREEK = re.compile(r'[α-ω]+')
SEATTXT = {}
import glob as _g
for fn in sorted(_g.glob('/home/claude/repos/alexanarch/data/corpora/lxx-swete/text/*.txt')):
    for line in open(fn, encoding='utf-8'):
        if '\t' in line:
            ref, t = line.rstrip('\n').split('\t', 1); b, cv = ref.rsplit(' ', 1)
            if re.fullmatch(r'\d+:\d+', cv): SEATTXT[('LXX:' + b.replace(' ', '_'), *map(int, cv.split(':')))] = t
def clauses(t):
    out = []
    for seg in re.split(r'[.,·;:?·;]', t):
        w = GREEK.findall(plain(seg))
        if w: out.append(w)
    return out
CL = {k: clauses(t) for k, t in SEATTXT.items()}
stem = lambda w: w[:4]
dfs = collections.Counter(st for ws in CL.values() for st in {stem(w) for c in ws for w in c if len(w) >= 4})
NV = len(CL); STOPST = {k for k, n in dfs.items() if n >= 0.03 * NV}
NTTXT = {}
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
    if m: NTTXT.setdefault((m.group(1), int(m.group(2)), int(m.group(3))), []).append(r['text'])
MAC = {'MT': 'MAT', 'MR': 'MRK', 'LU': 'LUK', 'JOH': 'JHN', 'AC': 'ACT', 'RO': 'ROM', '1CO': '1CO', '2CO': '2CO', 'GAL': 'GAL', 'EPH': 'EPH', 'PHP': 'PHP',
       'COL': 'COL', '1TH': '1TH', '2TH': '2TH', '1TI': '1TI', '2TI': '2TI', 'TIT': 'TIT', 'HEB': 'HEB', 'JAS': 'JAS', '1PE': '1PE', '2PE': '2PE', 'JUDE': 'JUD', 'REV': 'REV'}
def ntstems(code, c, v):
    ws = NTTXT.get((MAC[code], c, v), [])
    return {stem(w) for w in GREEK.findall(plain(' '.join(ws))) if len(w) >= 4 and stem(w) not in STOPST}
def assign_received(code, c, v, key):
    cl = CL.get(key)
    if not cl: return None
    ns = ntstems(code, c, v); sc = [len(ns & {stem(w) for w in ws if len(w) >= 4}) for ws in cl]
    if max(sc) == 0: return None
    return {i for i, x in enumerate(sc) if x == max(sc)}
def assign_ours(words, key):
    cl = CL.get(key)
    if not cl: return None
    q = {w for w in GREEK.findall(plain(words)) if len(w) >= 3}
    hit = {i for i, ws in enumerate(cl) if q & set(ws)}
    return hit or None
def key_of(lxx):
    b, cv = lxx.rsplit(' ', 1)
    if not re.fullmatch(r'\d+:\d+', cv): return None
    c, v = map(int, cv.split(':')); return ('LXX:' + b.replace(' ', '_'), c, v)
# rows: (nt book, nt ch, nt v, seat key, clause set, source)
ROWS = []; NOCL = collections.Counter()
def add_row(code, c, v, key, cls, src):
    if key is None or key[0] not in seatbooks: return
    if cls is None: NOCL[src] += 1; return
    ROWS.append((code, c, v, key, frozenset(cls), src))
for r in WH:
    if not (r.get('nt_resolved') and r.get('lxx')): NOCL['WH (unresolved in the seat)'] += 1; continue
    code, ncv = r['nt_resolved'].split(' '); c, v = map(int, ncv.split(':')); k = key_of(r['lxx'])
    add_row(code, c, v, k, assign_received(code, c, v, k) if k else None, 'WH')
for fn, lab, code in [('map-Swete1906.json', 'Swete 1906', 'REV'), ('map-Charles1920.json', 'Charles 1920', 'REV')]:
    for r in json.load(open(MAP / fn, encoding='utf-8'))['rows']:
        if r.get('lxx') and r.get('rev_resolved'):
            c, v = map(int, r['rev_resolved'].split(':')); k = key_of(r['lxx']); add_row(code, c, v, k, assign_received(code, c, v, k) if k else None, lab)
for r in json.load(open(MAP / 'map-GalCommentators.json', encoding='utf-8'))['rows']:
    if r.get('lxx'):
        c, v = map(int, r['gal'].split(':')); k = key_of(r['lxx']); add_row('GAL', c, v, k, assign_received('GAL', c, v, k) if k else None, 'Burton/Lightfoot')
for r in json.load(open(MAP / 'map-Swete1900.json', encoding='utf-8'))['rows']:
    if r.get('lxx') and r.get('nt_resolved'):
        code, ncv = r['nt_resolved'].split(' '); c, v = map(int, ncv.split(':')); k = key_of(r['lxx']); add_row(code, c, v, k, assign_received(code, c, v, k) if k else None, 'Swete 1900')
for r in OURS:
    k = key_of(r['lxx'])
    if k is None: continue
    code = r['nt'][:3]; c, v = map(int, r['nt'][4:].split(':'))
    add_row(code, c, v, k, assign_ours(r['lxx_words'], k), 'ours/' + r['confidence'])
FAMV = lambda key: (fam(key[0]), key[1])
def takes(sources, exclude=frozenset()):
    """text -> field -> set of clause units (version, verse, clause)"""
    T = {'RE': collections.defaultdict(set), 'GA': collections.defaultdict(set), 'OTHERS': collections.defaultdict(set)}
    for (code, c, v, key, cls, src) in ROWS:
        base = src.split('/')[0]; conf = src.split('/')[1] if '/' in src else None
        # (fixed 21:50: the first run let 'possible' rows of ours through whenever 'ours' was a key; the seal admits only the listed confidences)
        if base == 'ours':
            if conf not in sources.get('ours', ()): continue
        elif base not in sources: continue
        t = 'RE' if code == 'REV' else 'GA' if code == 'GAL' else ('OTHERS' if base == 'WH' else None)
        if t is None: continue
        if (t, fam(key[0]), key[1], key[2]) in exclude: continue
        for i in cls: T[t][FAMV(key)].add((key[0], key[2], i))
    return T
def field_units(f):
    return sorted((k[0], k[2], i) for k in CL if (fam(k[0]), k[1]) == f for i in range(len(CL[k])))
def unit_w(f, u):
    return fv[f].get(u[1], 1)
rng = np.random.default_rng(20261205)
def ctest(T, A, B, fields=None, draws=10000):
    shared = sorted(set(T[A]) & set(T[B])) if fields is None else sorted(f for f in fields if T[A].get(f) and T[B].get(f))
    obs = 0; D = np.zeros(draws); rows = []
    for f in shared:
        U = field_units(f); idx = {u: i for i, u in enumerate(U)}
        w = np.array([unit_w(f, u) for u in U], float); p = w / w.sum()
        a = {u for u in T[A][f] if u in idx}; b = {u for u in T[B][f] if u in idx}
        o = len(a & b); obs += o
        na, nb = len(a), len(b)
        for d in range(draws):
            sa = set(rng.choice(len(U), na, replace=False, p=p)); sb = set(rng.choice(len(U), nb, replace=False, p=p)); D[d] += len(sa & sb)
        rows.append(dict(field=f'{f[0][4:]} {f[1]}', units=len(U), A=len(a), B=len(b), both=sorted(a & b)))
    if not shared: return None
    sd = D.std() or 1e-9
    return dict(fields=len(shared), obs=obs, mean=round(float(D.mean()), 2), z=round(float((obs - D.mean()) / sd), 2), p_low=round(float((D <= obs).mean()), 4), rows=rows), shared
PC = {'certain', 'probable'}; ALL = {'certain', 'probable', 'possible'}
REC = {'WH': 1, 'Swete 1906': 1, 'Charles 1920': 1, 'Swete 1900': 1, 'Burton/Lightfoot': 1}
CONF = [('decisive: received + ours (probable, certain)', dict(REC, ours=PC)), ('received + ours (all confidences)', dict(REC, ours=ALL)),
        ('ours alone (probable, certain)', dict(ours=PC, WH=0) ), ('received alone', dict(REC))]
INSPECTED = {('LXX:Γένεσις', 12, 3), ('LXX:Δευτερονόμιον', 10, 17), ('LXX:Δευτερονόμιον', 13, 1), ('LXX:Δευτερονόμιον', 29, 20), ('LXX:Ἠσαΐας', 65, 17)}
EXCL = {(t, fam(k[0]), k[1], k[2]) for t in ('RE', 'GA') for k in INSPECTED}
out = {'no_clause_assigned': dict(NOCL), 'rows_assigned': collections.Counter(r[5].split('/')[0] for r in ROWS)}
for label, src in CONF:
    srcs = {k: v for k, v in src.items() if v}
    if label.startswith('ours alone'):
        T = takes({'ours': PC}); TO = takes({'WH': 1}); T['OTHERS'] = TO['OTHERS']
    else:
        T = takes(srcs)
    for sub, X in (('all verses', frozenset()), ('five inspected verses removed', EXCL)):
        TT = T if not X else {k: collections.defaultdict(set, {f: {u for u in us if (k, fam(u[0]), f[1], u[1]) not in X} for f, us in v.items()}) for k, v in T.items()}
        r = ctest(TT, 'RE', 'GA')
        if r is None: print(label, sub, 'no shared fields'); continue
        main, shared = r
        o = ctest(TT, 'RE', 'OTHERS', fields=shared)
        other = o[0] if o else None
        out[f'{label} | {sub}'] = dict(main=main, others=({k: other[k] for k in ('fields', 'obs', 'mean', 'z', 'p_low')} if other else None),
                                     C1=main['p_low'] <= 0.05, C2=bool(other) and main['z'] < other['z'])
        print(label, '|', sub, '| fields', main['fields'], 'clauses both', main['obs'], 'null', main['mean'], 'z', main['z'], 'p', main['p_low'],
              '| others z', other and other['z'], 'fields', other and other['fields'], flush=True)
# shared clauses, decisive, with text and sources
T = takes(dict(REC, ours=PC)); shared_txt = []
for f in sorted(set(T['RE']) & set(T['GA'])):
    for u in sorted(T['RE'][f] & T['GA'][f]):
        k = (u[0], f[1], u[1]); seg = [x for x in re.split(r'[.,·;:?·;]', SEATTXT[k]) if GREEK.findall(plain(x))][u[2]].strip()
        srcs = sorted({(r[0], f'{r[1]}:{r[2]}', r[5]) for r in ROWS if r[3] == k and u[2] in r[4] and r[0] in ('REV', 'GAL') and r[5] != 'ours/possible'})
        shared_txt.append(dict(verse=f'{u[0][4:]} {f[1]}:{u[1]}', clause=u[2], text=seg, rows=srcs))
out['shared_clauses_decisive'] = shared_txt
json.dump(out, open(HERE / 'comp04.json', 'w'), ensure_ascii=False, indent=1, default=str)
print('no clause assigned:', dict(NOCL)); print('assigned:', dict(out['rows_assigned']))
for x in shared_txt: print(x['verse'], x['clause'], '|', x['text'][:70], '|', [(a, b, c) for a, b, c in x['rows']])
