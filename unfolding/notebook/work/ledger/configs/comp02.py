"""COMP-02: complementarity on received fields (Westcott–Hort decisive; the received union beside it). Sealed: SEAL-COMP-02.md.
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

NT = [b for b in M.books if b.startswith('NT:')]
WHF = json.load(open(MAP / 'map-Swete1900.json', encoding='utf-8'))['wh_marks']
formal_share = {}
for code, nt in WHC.items():
    xs = [m for m in WHF if m['nt'].split()[0] == code]
    if xs: formal_share[nt] = round(sum(m['formal'] for m in xs) / len(xs), 2)
out = {}
for label, T in (('WH', take_wh), ('union', take_un)):
    take = T; DRAWS = 10000
    main = test('NT:RE', 'NT:GA')
    if main is None or main['fields'] < 3:
        out[label] = dict(status='not testable: fewer than three shared fields', fields=0 if main is None else main['fields'], rows=(main or {}).get('rows'))
        print(label, out[label]['status'], out[label]['fields']); continue
    print(label, 'RE-GA', {k: main[k] for k in ('fields', 'obs', 'obs1', 'mean', 'z', 'p_low')}, flush=True)
    DRAWS = 2000; allp = []
    for A, B in itertools.combinations(NT, 2):
        if len(set(take[A]) & set(take[B])) < 3: continue
        r = test(A, B); allp.append({k: r[k] for k in ('A', 'B', 'fields', 'obs', 'mean', 'z', 'p_low')})
    rez = [r for r in allp if 'NT:RE' in (r['A'], r['B']) and 'NT:GA' not in (r['A'], r['B'])]
    diff = [(r['salA'], r['salB']) for r in main['rows'] if r['salA'] != r['salB']]
    for r in main['rows']:
        f = r['field'].rsplit(' ', 1); fk = ('LXX:' + f[0], int(f[1]))
        r['from_RE'] = {v: sorted(SRC[('NT:RE', (fk[0], fk[1], v))]) for v in r['A']}; r['from_GA'] = {v: sorted(SRC[('NT:GA', (fk[0], fk[1], v))]) for v in r['B']}
    out[label] = dict(main=main, pairs=allp,
                      C1=dict(p_low=main['p_low'], z=main['z'], holds=main['p_low'] <= 0.05),
                      C2=dict(re_ga_z=main['z'], re_others_median_z=statistics.median(r['z'] for r in rez) if rez else None, n=len(rez),
                              holds=bool(rez) and main['z'] < statistics.median(r['z'] for r in rez)),
                      C3=dict(re_more_salient=sum(1 for a, b in diff if a > b), ga_more_salient=sum(1 for a, b in diff if b > a)),
                      re_by_book=sorted(((r['z'], (r['B'] if r['A'] == 'NT:RE' else r['A']), r['fields'], formal_share.get(r['B'] if r['A'] == 'NT:RE' else r['A'])) for r in allp if 'NT:RE' in (r['A'], r['B']))),
                      ga_by_book=sorted(((r['z'], (r['B'] if r['A'] == 'NT:GA' else r['A']), r['fields']) for r in allp if 'NT:GA' in (r['A'], r['B']))),
                      median_z_all=statistics.median(r['z'] for r in allp) if allp else None)
    print(label, 'C1', out[label]['C1'], 'C2', out[label]['C2'], 'C3', out[label]['C3'], flush=True)
json.dump(out, open(HERE / 'comp02.json', 'w'), ensure_ascii=False, indent=1, default=str)
