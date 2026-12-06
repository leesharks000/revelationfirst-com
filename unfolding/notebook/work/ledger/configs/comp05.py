"""COMP-05 (sealed: SEAL-COMP-05.md): the episode (Masoretic paragraph). Loader, salience and attachments from COMP-03 (built on COMP-02): complementarity on received fields (Westcott–Hort decisive; the received union beside it). Sealed: SEAL-COMP-02.md.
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

# ======== COMP-05 (SEAL-COMP-05 §2–3) ========
WLC = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/hebrew-wlc/original') if False else __import__('pathlib').Path('/home/claude/repos/alexanarch/data/corpora/hebrew-wlc/original')
BOOKS = {'Gen': 'Γένεσις', 'Lev': 'Λευϊτικόν', 'Num': 'Ἀριθμοί', 'Deut': 'Δευτερονόμιον', 'Josh': 'The_Old_Testament_in_Greek', 'Judg': 'Κριταί_(Cod._Alexandrinus)',
         'Ruth': 'Ῥούθ', '1Sam': 'Βασιλειῶν_Αʹ', '2Sam': 'Βασιλειῶν_Βʹ', 'Isa': 'Ἠσαΐας', 'Ezek': 'Ἰεζεκιήλ', 'Hos': 'Ὡσηέ', 'Amos': 'Ἀμώς', 'Obad': 'Ὀβδιού',
         'Jonah': 'Ἰωνᾶς', 'Mic': 'Μιχαίας', 'Nah': 'Ναούμ', 'Hab': 'Ἀμβακούμ', 'Zeph': 'Σοφονίας', 'Hag': 'Ἀγγαῖος', 'Zech': 'Ζαχαρίας', 'Lam': 'Θρῆνοι', 'Song': 'Ἆσμα'}
PARA = {}          # (family, ch, v) -> episode id
NPARA = collections.Counter()
for code, gname in BOOKS.items():
    full = 'LXX:' + gname
    if full not in seatbooks: print('not in seat:', full); continue
    F = fam(full); xml = (WLC / f'{code}.xml').read_text(encoding='utf-8')
    heb = {}; pid = 0
    for m in re.finditer(r'<verse\b[^>]*osisID="[^.]+\.(\d+)\.(\d+)"[^>]*>([\s\S]*?)</verse>', xml):
        heb[(int(m.group(1)), int(m.group(2)))] = pid
        if re.search(r'type="x-(pe|samekh)"', m.group(3)): pid += 1
    seatv = sorted({(u[2], u[3]) for u in units if u[1] == F and u[2] is not None})
    cur = 0
    for cv in seatv:
        cur = heb.get(cv, cur); PARA[(F, cv[0], cv[1])] = (F, cur)
    NPARA[F] = len(set(heb.values()))
PS = fam('LXX:Ψαλμοί')
for u in units:
    if u[1] == PS and u[2] is not None: PARA[(PS, u[2], u[3])] = (PS, 'Ps', u[2])
INCL = set(f for f, _, _ in PARA)
def episode_takes(T):
    """E1: (family, pid) -> set of (ch, v); E2: family -> set of pid"""
    E1 = {k: collections.defaultdict(set) for k in T}; E2 = {k: collections.defaultdict(set) for k in T}; outside = collections.Counter()
    for nt, Fd in T.items():
        for (f, ch), vs in Fd.items():
            for v in vs:
                p = PARA.get((f, ch, v))
                if p is None: outside[nt] += 1; continue
                E1[nt][p].add((ch, v)); E2[nt][f].add(p)
    return E1, E2, outside
VERSES_OF = collections.defaultdict(list)
for k, p in PARA.items(): VERSES_OF[p].append((k[1], k[2]))
def wv(f, ch, v): return fv[(f, ch)].get(v, 1)
rng = np.random.default_rng(20261205)
def gtest(TA, TB, units_of, weight_of, fields, draws=10000):
    obs = 0; D = np.zeros(draws); rows = []
    for f in fields:
        U = units_of(f); idx = {u: i for i, u in enumerate(U)}
        w = np.array([weight_of(f, u) for u in U], float); p = w / w.sum()
        a = {u for u in TA[f] if u in idx}; b = {u for u in TB[f] if u in idx}
        if not a or not b: continue
        o = len(a & b); obs += o
        for d in range(draws):
            D[d] += len(set(rng.choice(len(U), len(a), replace=False, p=p)) & set(rng.choice(len(U), len(b), replace=False, p=p)))
        rows.append(dict(field=str(f), units=len(U), A=sorted(map(str, a)), B=sorted(map(str, b)), both=sorted(map(str, a & b))))
    if not rows: return None
    sd = D.std() or 1e-9
    return dict(fields=len(rows), obs=obs, mean=round(float(D.mean()), 2), z=round(float((obs - D.mean()) / sd), 2), p_low=round(float((D <= obs).mean()), 4), rows=rows)
E1_units = lambda f: sorted(VERSES_OF[f]); E1_w = lambda f, u: wv(f[0], u[0], u[1])
def E2_units(f): return sorted({p for p in VERSES_OF if p[0] == f}, key=str)
def E2_w(f, p): return float(np.mean([wv(f, ch, v) for ch, v in VERSES_OF[p]]))
ATT = [('decisive: received + ours (probable, certain)', merge(take_un, ours_pc)), ('received + ours (all confidences)', merge(take_un, ours_all)),
       ('ours alone (probable, certain)', ours_pc), ('received alone', take_un)]
out = {'paragraphs_per_book': {k[4:]: v for k, v in NPARA.items()}}
for label, T in ATT:
    TT = {'RE': T['NT:RE'], 'GA': T['NT:GA'], 'OTHERS': collections.defaultdict(set)}
    for nt, Fd in take_wh.items():
        if nt in ('NT:RE', 'NT:GA'): continue
        for f, vs in Fd.items(): TT['OTHERS'][f] |= vs
    E1, E2, outside = episode_takes(TT)
    res = {'outside_included_books': dict(outside)}
    for name, E, U, W in (('E1 within the episode', E1, E1_units, E1_w), ('E2 across episodes', E2, E2_units, E2_w)):
        shared = sorted(set(k for k in E['RE'] if E['RE'][k]) & set(k for k in E['GA'] if E['GA'][k]), key=str)
        m = gtest(E['RE'], E['GA'], U, W, shared)
        o = gtest(E['RE'], E['OTHERS'], U, W, shared)
        res[name] = dict(main=m, others=({k: o[k] for k in ('fields', 'obs', 'mean', 'z', 'p_low')} if o else None),
                         C1=bool(m) and m['p_low'] <= 0.05, C2=bool(m and o) and m['z'] < o['z'])
        print(label, '|', name, '| fields', m and m['fields'], 'both', m and m['obs'], 'null', m and m['mean'], 'z', m and m['z'], 'p', m and m['p_low'],
              '| others z', o and o['z'], 'fields', o and o['fields'], flush=True)
    print('   rows outside included books:', dict(outside))
    out[label] = res
json.dump(out, open(HERE / 'comp05.json', 'w'), ensure_ascii=False, indent=1, default=str)
print('paragraphs per book:', out['paragraphs_per_book'])
