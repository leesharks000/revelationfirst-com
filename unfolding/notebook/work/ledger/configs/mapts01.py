"""MAP-TS-01 (sealed: SEAL-MAP-TS-01.md, sha256 9f1b8ce9…): Thomas and the scrolls against every seated Greek text. Undirected.
Part T: Thomas (Coptic loan lemmas by saying; Greek papyri by window) in CFG-02's Greek root space.
Part S: non-biblical scrolls (4-line windows) against every Greek unit through dss/bridge.py; calibration on biblical scrolls.
Usage: python3 mapts01.py [T|S|all]"""
import sys, io, contextlib, re, json, math, random, pickle, glob, collections, unicodedata, pathlib, hashlib
import numpy as np
from scipy import sparse
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-MAP-TS-01.md').read_bytes()).hexdigest().startswith('9f1b8ce9')
PART = sys.argv[1] if len(sys.argv) > 1 else 'all'
sys.argv = [sys.argv[0]]
SEED = 20261205
DSS = HERE.parents[1] / 'dss'
CORP = pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
OUT = {}

# ================= PART T =================
def part_T():
    with contextlib.redirect_stdout(io.StringIO()):
        import cfg_multi as M
    df = M.df
    RARE = lambda r: 2 <= df.get(r, 0) <= 200
    occ = collections.defaultdict(list)
    G = []                                                   # (book, index)
    for b, v in M.books.items():
        for i, (_, rs) in enumerate(v):
            k = len(G); G.append((b, i))
            for r in set(rs):
                if RARE(r): occ[r].append(k)
    # T-C: Coptic loans by saying
    COP = dict(zip('ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ', 'αβγδεζηθικλμνξοπρστυφχψω'))
    def tr(s):
        s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
        return ''.join(COP.get(c, '') for c in s.replace('ϩ', ''))
    tei = (CORP / 'coptic-gnostic/original/thomas_gospel.tei.xml').read_text(encoding='utf-8')
    TC = {}
    for m in re.finditer(r'<div1 n="([^"]+)">([\s\S]*?)</div1>', tei):
        lem = [tr(x) for x in re.findall(r'<w [^>]*lemma="([^"]+)"[^>]*xml:lang="Greek"', m.group(2))]
        TC[m.group(1)] = sorted({r for r in M.tag(' '.join(lem)) if RARE(r)})
    # T-G: papyri, 3-line windows; preserved (decisive) and edited (beside)
    lines = collections.defaultdict(list)
    for l in open(CORP / 'nh-greek-witnesses/text/gospel-of-thomas-greek.txt', encoding='utf-8'):
        if '\t' in l:
            ref, t = l.rstrip('\n').split('\t', 1); lines[ref.split()[0]].append(t)
    def preserved(ls):
        out, inside, cur = [], False, ''
        for t in ls:
            s = ''
            for c in t:
                if c == '[': inside = True; s += ' '
                elif c == ']': inside = False; s += ' '
                elif not inside: s += c
            out.append(s)
        return [re.sub(r'\{[^}]*\}', ' ', s).replace('(', '').replace(')', '').replace('…', ' ').replace('.', ' ') for s in out]
    def edited(ls):
        return [re.sub(r'\{[^}]*\}', ' ', t).translate(str.maketrans('', '', '[]()')).replace('…', ' ').replace('.', ' ') for t in ls]
    def windows(fn):
        W = {}
        for p, ls in lines.items():
            L = fn(ls)
            for i in range(len(L)):
                grp = L[i:i + 3]
                text = ' '.join(grp)
                joined = ' '.join(a.rstrip().split(' ')[-1] + b.lstrip().split(' ')[0] for a, b in zip(grp, grp[1:]) if a.strip() and b.strip())
                W[f'{p} l.{i + 1}–{min(i + 3, len(L))}'] = sorted({r for r in M.tag(text + ' ' + joined) if RARE(r)})
        return W
    TGp, TGe = windows(preserved), windows(edited)

    def links(U):
        """unit -> {greek row index: shared count} for >= 2 shared rare roots"""
        res = {}
        for u, rs in U.items():
            c = collections.Counter()
            for r in rs:
                for k in occ[r]: c[k] += 1
            res[u] = {k for k, n in c.items() if n >= 2}
        return res
    def per_book(L):
        tu, xu = collections.Counter(), collections.defaultdict(set)
        for u, ks in L.items():
            bs = {G[k][0] for k in ks}
            for b in bs: tu[b] += 1
            for k in ks: xu[G[k][0]].add(G[k][1])
        return tu, {b: len(s) for b, s in xu.items()}
    def redeal(U, rng):
        pool = [r for rs in U.values() for r in rs]; rng.shuffle(pool); out = {}; i = 0
        for u, rs in U.items(): out[u] = set(pool[i:i + len(rs)]); i += len(rs)
        return out
    res = {}
    for name, U in (('T-C coptic loans', TC), ('T-G papyri preserved', TGp), ('T-G papyri edited (not evidence)', TGe)):
        tu, xu = per_book(links(U)); rng = random.Random(SEED); E = collections.Counter(); NR = 200
        for _ in range(NR):
            t0, _x = per_book(links(redeal(U, rng)))
            for b, n in t0.items(): E[b] += n / NR
        rows = sorted(({'X': b, 'obs': tu[b], 'exp': round(E[b], 3), 'excess': round(tu[b] - E[b], 3), 'x_units': xu.get(b, 0)} for b in set(tu) | set(E)), key=lambda r: -r['excess'])
        res[name] = dict(units=len(U), units_with_rare=sum(1 for v in U.values() if v), rare_tokens=sum(len(v) for v in U.values()), pairs=rows)
        print(f'\n== {name}: units {len(U)}, with rare roots {res[name]["units_with_rare"]}, rare tokens {res[name]["rare_tokens"]}')
        for r in rows[:15]: print(f"  {BW.node_seat(r['X']):38} obs {r['obs']:3}  exp {r['exp']:7}  excess {r['excess']:7}  units of X {r['x_units']}")
    # T2
    nt = [r for r in res['T-C coptic loans']['pairs'] if r['X'].startswith('NT:')]
    top3 = [r['X'] for r in nt[:3]]; res['T2'] = dict(top3=top3, holds='NT:MT' in top3 and 'NT:LU' in top3)
    # T1: papyri windows against Coptic sayings in the same root space
    SCOPE = {'POxy654': {str(i) for i in range(0, 8)}, 'POxy1': {str(i) for i in range(26, 34)} | {'77'}, 'POxy655': {'24', '36', '37', '38', '39'}}
    def t1(TCx):
        inv = collections.defaultdict(set)
        for s, rs in TCx.items():
            for r in rs: inv[r].add(s)
        tot = ins = 0
        for w, rs in TGp.items():
            c = collections.Counter(s for r in rs for s in inv[r])
            for s, n in c.items():
                if n >= 2: tot += 1; ins += s in SCOPE[w.split()[0]]
        return tot, ins
    tot, ins = t1({s: set(v) for s, v in TC.items()}); rng = random.Random(SEED); null = []
    for _ in range(200):
        a, b = t1(redeal({s: set(v) for s, v in TC.items()}, rng)); null.append(b / a if a else 0)
    share = ins / tot if tot else 0
    res['T1'] = dict(links=tot, in_scope=ins, share=round(share, 3), null_mean=round(float(np.mean(null)), 3), p=round(float(np.mean([x >= share for x in null])), 4),
                     holds=tot > 0 and share >= 0.5 and np.mean([x >= share for x in null]) <= 0.05)
    print('\nT1', res['T1']); print('T2', res['T2'])
    res['coptic_units'] = TC; res['papyri_preserved'] = TGp
    OUT['T'] = res

# ================= PART S =================
NTF = {'Matt': 'MT', 'Mark': 'MR', 'Luke': 'LU', 'John': 'JOH', 'Acts': 'AC', 'Rom': 'RO', '1Cor': '1CO', '2Cor': '2CO', 'Gal': 'GA', 'Eph': 'EPH', 'Phil': 'PHP',
       'Col': 'COL', '1Thess': '1TH', '2Thess': '2TH', '1Tim': '1TI', '2Tim': '2TI', 'Titus': 'TIT', 'Phlm': 'PHM', 'Heb': 'HEB', 'Jas': 'JAS', '1Pet': '1PE',
       '2Pet': '2PE', '1John': '1JO', '2John': '2JO', '3John': '3JO', 'Jude': 'JUDE', 'Rev': 'RE'}
MTB = {'Gen': 'Genesis', 'Ex': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Josh': 'Joshua', 'Judg': 'Judges', '1Sam': '1 Kingdoms',
       '2Sam': '2 Kingdoms', '1Kgs': '3 Kingdoms', '2Kgs': '4 Kingdoms', 'Is': 'Isaiah', 'Jer': 'Jeremiah', 'Ezek': 'Ezekiel', 'Hos': 'Hosea', 'Joel': 'Joel',
       'Amos': 'Amos', 'Obad': 'Obadiah', 'Jonah': 'Jonah', 'Mic': 'Micah', 'Nah': 'Nahum', 'Hab': 'Habakkuk', 'Zeph': 'Zephaniah', 'Hag': 'Haggai',
       'Zech': 'Zechariah', 'Mal': 'Malachi', 'Ps': 'Psalms', 'Job': 'Job', 'Prov': 'Proverbs', 'Ruth': 'Ruth', 'Song': 'Song of Songs', 'Eccl': 'Ecclesiastes',
       'Lam': 'Lamentations', 'Esth': 'Esther', 'Dan': 'Daniel', 'Ezra': '2 Esdras', 'Neh': '2 Esdras', '1Chr': '1 Paralipomena', '2Chr': '2 Paralipomena'}
def part_S():
    sys.path.insert(0, str(DSS)); from bridge import gnorm, gfeats, hcons
    B = {g: [lex for _, lex in v] for g, v in json.load(open(DSS / 'bridge.json'))['bridge'].items()}
    d = pickle.load(open(DSS / 'dss_words.pkl', 'rb')); lab = d['lab']
    # Greek units
    GU = []                                                  # (seat name, ref, text)
    for fn in sorted(glob.glob(str(CORP / 'gnt-nestle1904/text/*.txt'))):
        b = 'NT:' + NTF[pathlib.Path(fn).stem]
        for l in open(fn, encoding='utf-8'):
            if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); GU.append((b, r.split(' ', 1)[1], t))
    for corpus, pat, nm in (('LXX', 'lxx-swete/text/*.txt', lambda s: s.split('-', 1)[1]), ('PHILO', 'philo/text/*.txt', lambda s: s.split('-', 1)[1]),
                            ('JOS', 'josephus/text/*.txt', lambda s: s)):
        for fn in sorted(glob.glob(str(CORP / pat))):
            b = f'{corpus}:{nm(pathlib.Path(fn).stem)}'
            for l in open(fn, encoding='utf-8'):
                if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); GU.append((b, r.split(' ')[-1], t))
    GB = [BW.node_seat(b) for b, _, _ in GU]
    print('Greek units', len(GU), flush=True)

    def build(bib):
        lines = collections.defaultdict(set)
        for (sc, ln, bk, c, v, g, bb, lang) in d['rows']:
            if bool(bb) == bib: lines[ln].add(hcons(g))
        order = sorted(lines); wins = []
        for i, ln in enumerate(order):
            s, fr, _ = lab[ln]; grp = [ln]
            for ln2 in order[i + 1:i + 4]:
                if lab[ln2][:2] == (s, fr): grp.append(ln2)
            wins.append((s, grp))
        return lines, order, wins
    def run(bib, greek_filter=None, label=''):
        lines, order, wins = build(bib)
        N = len(wins); dfc = collections.Counter()
        WS = [set().union(*(lines[x] for x in g)) for _, g in wins]
        for S in WS: dfc.update(S)
        LEX = sorted(l for l, n in dfc.items() if n / N <= 0.015 and len(l) >= 2); LI = {l: i for i, l in enumerate(LEX)}
        scroll_of = np.array([s for s, _ in wins]); SC = sorted(set(scroll_of)); SI = {s: i for i, s in enumerate(SC)}
        wsc = np.array([SI[s] for s in scroll_of])
        def smat(sets):
            r, c = [], []
            for i, S in enumerate(sets):
                for l in S:
                    if l in LI: r.append(i); c.append(LI[l])
            return sparse.csr_matrix((np.ones(len(r), np.int16), (r, c)), shape=(len(sets), len(LEX)))
        idx = [i for i in range(len(GU)) if greek_filter is None or greek_filter(GU[i][0])]
        r, c = [], []
        for k, i in enumerate(idx):
            reach = set()
            for w in set(re.findall(r'[α-ω]+', gnorm(GU[i][2]))):
                for f in gfeats(w):
                    for l in B.get(f, ()):
                        if l in LI: reach.add(LI[l])
            r += [k] * len(reach); c += list(reach)
        Gm = sparse.csr_matrix((np.ones(len(r), np.int16), (r, c)), shape=(len(idx), len(LEX)))
        books = sorted(set(GB[i] for i in idx)); BIx = {b: j for j, b in enumerate(books)}; gb = np.array([BIx[GB[i]] for i in idx])
        def count(Sm):
            O = np.zeros((len(books), len(SC)))
            ST = Sm.T.tocsc()
            for a in range(0, Gm.shape[0], 1500):
                P = (Gm[a:a + 1500] @ ST).tocoo()
                m = P.data >= 3
                pr, pc = P.row[m] + a, wsc[P.col[m]]
                if len(pr):
                    u = np.unique(pr * len(SC) + pc)
                    np.add.at(O, (gb[u // len(SC)], u % len(SC)), 1)
            return O
        O = count(smat(WS)); print(label, 'observed done; windows', N, 'lexemes', len(LEX), flush=True)
        rng = random.Random(SEED); E = np.zeros_like(O); byscroll = collections.defaultdict(list)
        for s, g in wins: byscroll[s] += g
        sl = {s: sorted(set(v)) for s, v in byscroll.items()}
        for k in range(5):
            null = [set().union(*(lines[x] for x in rng.sample(sl[s], min(4, len(sl[s]))))) for s, _ in wins]
            E += count(smat(null)) / 5; print(label, 'null', k + 1, flush=True)
        nwin = collections.Counter(scroll_of)
        return dict(books=books, scrolls=SC, O=O, E=E, nwin=nwin, wins=wins, lines=lines)

    res = {}
    # calibration on the biblical scrolls, Septuagint units only (S1)
    cal = run(True, lambda b: b.startswith('LXX:'), 'calibration')
    own = {}
    for (sc, ln, bk, c, v, g, bb, lang) in d['rows']:
        if bb: own.setdefault(lab[ln][0], collections.Counter())[bk] += 1
    rows = []
    for j, s in enumerate(cal['scrolls']):
        cnt = own.get(s, collections.Counter()); tot = sum(cnt.values())
        if not tot or cal['nwin'][s] < 20: continue
        bk, n = cnt.most_common(1)[0]
        if n / tot < 0.8 or bk not in MTB: continue
        want = 'LXX ' + MTB[bk]
        ex = cal['O'][:, j] - cal['E'][:, j]; top = cal['books'][int(np.argmax(ex))]
        top = 'LXX Psalms' if top == 'LXX Odes' else top
        rows.append(dict(scroll=s, book=bk, windows=cal['nwin'][s], top=top, top_excess=round(float(ex.max()), 2), hit=top == want))
    res['S1'] = dict(scrolls=len(rows), hits=sum(r['hit'] for r in rows), share=round(sum(r['hit'] for r in rows) / max(1, len(rows)), 3), rows=rows)
    res['S1']['holds'] = res['S1']['share'] >= 0.7
    if __import__('os').environ.get('DIAG'):
        res['S1_diag'] = {r['scroll']: {b: (float(cal['O'][i, cal['scrolls'].index(r['scroll'])]), round(float(cal['E'][i, cal['scrolls'].index(r['scroll'])]), 2)) for i, b in enumerate(cal['books']) if cal['O'][i, cal['scrolls'].index(r['scroll'])] or cal['E'][i, cal['scrolls'].index(r['scroll'])] > 1} for r in rows}
        json.dump(res, open(HERE / 'mapts01-S1diag.json', 'w'), ensure_ascii=False, default=str); return
    print('S1', {k: v for k, v in res['S1'].items() if k != 'rows'}, flush=True)
    del cal
    # the map: non-biblical scrolls against every Greek unit
    m = run(False, None, 'map')
    pairs = []
    for i, b in enumerate(m['books']):
        for j, s in enumerate(m['scrolls']):
            o, e = m['O'][i, j], m['E'][i, j]
            if o or e: pairs.append(dict(X=b, Y='Scroll ' + s, obs=int(o), exp=round(float(e), 3), excess=round(float(o - e), 3)))
    res['pairs'] = pairs; res['scroll_windows'] = {s: int(n) for s, n in m['nwin'].items()}
    def topof(s, k=3, pref=None):
        p = sorted((r for r in pairs if r['Y'] == 'Scroll ' + s and (pref is None or r['X'].startswith(pref))), key=lambda r: -r['excess'])
        return [(r['X'], r['excess']) for r in p[:k]]
    t3 = topof('11Q19'); res['S2'] = dict(top3=t3, holds=sum(x in ('LXX Exodus', 'LXX Leviticus', 'LXX Numbers', 'LXX Deuteronomy') for x, _ in t3) >= 2)
    t1 = topof('1QpHab', 1, 'LXX'); res['S3'] = dict(top=t1, holds=bool(t1) and t1[0][0] == 'LXX Habakkuk')
    print('S2', res['S2']); print('S3', res['S3'])
    OUT['S'] = res

if PART in ('T', 'all'): part_T()
if PART in ('S', 'all'): part_S()
fn = HERE / f'mapts01-{PART}.json'
json.dump(OUT, open(fn, 'w'), ensure_ascii=False, indent=1, default=lambda o: sorted(o) if isinstance(o, set) else int(o) if isinstance(o, np.integer) else str(o))
print('written', fn.name)
