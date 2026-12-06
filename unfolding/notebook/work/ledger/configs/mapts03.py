"""MAP-TS-03 (sealed: SEAL-MAP-TS-03.md, sha256 7b120048…): sharpened bridge (top lexeme, Dice >= 0.20), contingency expectation
with Pearson residuals, pesharim calibration. Built from mapts02.py; count() unchanged."""
import sys, re, json, math, random, pickle, glob, collections, pathlib, hashlib
import numpy as np
from scipy import sparse
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-MAP-TS-03.md').read_bytes()).hexdigest().startswith('7b120048')
sys.argv = [sys.argv[0]]
SEED = 20261205
DSS = HERE.parents[1] / 'dss'
CORP = pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
OUT = {}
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
    B = {g: [v[0][1]] for g, v in json.load(open(DSS / 'bridge.json'))['bridge'].items() if v and v[0][0] >= 0.20}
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
            A = np.zeros((len(books), len(SC))); Bs = np.zeros_like(A); Cs = np.zeros_like(A)
            ST = Sm.T.tocsc(); nS = len(SC)
            for a in range(0, Gm.shape[0], 1500):
                P = (Gm[a:a + 1500] @ ST).tocoo()
                m2 = P.data >= 2
                pr, pc, pv = P.row[m2] + a, wsc[P.col[m2]], P.data[m2].astype(np.int64)
                if not len(pr): continue
                m3 = pv >= 3
                np.add.at(A, (gb[pr[m3]], pc[m3]), 1)
                key = pr * nS + pc
                order = np.lexsort((pv, key)); key, pv = key[order], pv[order]
                last = np.r_[key[1:] != key[:-1], True]
                ku, best = key[last], pv[last]
                rows_, cols_ = ku // nS, ku % nS
                np.add.at(Cs, (gb[rows_], cols_), best)
                s4 = best >= 4
                np.add.at(Bs, (gb[rows_[s4]], cols_[s4]), 1)
            return np.stack([A, Bs, Cs])
        O = count(smat(WS)); print(label, 'observed done; windows', N, 'lexemes', len(LEX), flush=True)
        nwin = collections.Counter(scroll_of)
        return dict(books=books, scrolls=SC, O=O, nwin=nwin)

    def resid(O, rows):
        Os = O[:, rows, :]; R = Os.sum(2, keepdims=True); C = Os.sum(1, keepdims=True); T = Os.sum((1, 2), keepdims=True)
        E = np.where(T > 0, R * C / np.maximum(T, 1), 0)
        return Os, E, np.where(E > 0, (Os - E) / np.sqrt(np.where(E > 0, E, 1)), 0)
    res = {}
    PESH = {'4Q169': 'LXX Nahum', '4Q171': 'LXX Psalms', '4Q161': 'LXX Isaiah', '4Q162': 'LXX Isaiah', '4Q163': 'LXX Isaiah', '4Q165': 'LXX Isaiah',
            '4Q166': 'LXX Hosea', '4Q167': 'LXX Hosea', '1Q14': 'LXX Micah', '1Q16': 'LXX Psalms'}
    m = run(False, None, 'non-biblical')
    lxx_rows = [i for i, b in enumerate(m['books']) if b.startswith('LXX ')]
    lb = [m['books'][i] for i in lxx_rows]
    Os, E, Z = resid(m['O'], lxx_rows)
    def top(j, k):
        z = Z[k][:, j]; i = int(np.argmax(z)); t = lb[i]; t = 'LXX Psalms' if t == 'LXX Odes' else t
        order = [lb[x] for x in np.argsort(-z)[:5]]
        return t, round(float(z[i]), 2), order
    p1 = []
    for s_, want in list(PESH.items()) + [('1QpHab', 'LXX Habakkuk')]:
        if s_ not in m['scrolls']: p1.append(dict(scroll=s_, missing=True)); continue
        j = m['scrolls'].index(s_); r = dict(scroll=s_, want=want, windows=m['nwin'][s_])
        for k, nm in enumerate('ABC'):
            t, z, o5 = top(j, k); r[nm] = dict(top=t, z=z, top5=o5, hit=t == want, obs_own=int(Os[k][lb.index(want), j]) if want in lb else None)
        raw = Os[0][:, j]; r['A_raw_top'] = lb[int(np.argmax(raw))]
        p1.append(r)
    counted = [r for r in p1 if r.get('scroll') in PESH and not r.get('missing')]
    hits = sum(r['A']['hit'] for r in counted)
    res['P1'] = dict(rows=p1, hits=hits, n=len(counted), holds=hits >= 7, B_hits=sum(r['B']['hit'] for r in counted), C_hits=sum(r['C']['hit'] for r in counted),
                     raw_top_hits=sum(r['A_raw_top'] == r['want'] for r in counted))
    print('P1', {k: v for k, v in res['P1'].items() if k != 'rows'}, flush=True)
    for r in p1: print('  ', r.get('scroll'), r.get('want'), r.get('A', {}).get('top'), r.get('A', {}).get('z'), r.get('A_raw_top'), flush=True)
    # P2, reported only: biblical scrolls
    cal = run(True, lambda b: b.startswith('LXX:'), 'biblical')
    lr = list(range(len(cal['books']))); Ob, Eb, Zb = resid(cal['O'], lr)
    own = {}
    for (sc, ln, bk, c, v, g, bb, lang) in d['rows']:
        if bb: own.setdefault(lab[ln][0], collections.Counter())[bk] += 1
    p2 = []
    for j, s_ in enumerate(cal['scrolls']):
        cnt = own.get(s_, collections.Counter()); tot = sum(cnt.values())
        if not tot or cal['nwin'][s_] < 20: continue
        bk, n = cnt.most_common(1)[0]
        if n / tot < 0.8 or bk not in MTB: continue
        want = 'LXX ' + MTB[bk]; t = cal['books'][int(np.argmax(Zb[0][:, j]))]; t = 'LXX Psalms' if t == 'LXX Odes' else t
        p2.append(dict(scroll=s_, want=want, top=t, hit=t == want))
    res['P2'] = dict(n=len(p2), hits=sum(r['hit'] for r in p2), rows=p2)
    print('P2', res['P2']['hits'], '/', res['P2']['n'], flush=True)
    # P3: the map, all Greek books, Pearson residual on A
    allr = list(range(len(m['books']))); Oa, Ea, Za = resid(m['O'], allr)
    pairs = []
    for i, b in enumerate(m['books']):
        for j, s_ in enumerate(m['scrolls']):
            if Oa[0][i, j] > 0:
                pairs.append(dict(X=b, Y='Scroll ' + s_, obs=int(Oa[0][i, j]), exp=round(float(Ea[0][i, j]), 3), z=round(float(Za[0][i, j]), 3)))
    res['pairs'] = pairs; res['scroll_windows'] = {s_: int(n) for s_, n in m['nwin'].items()}
    res['calibrated'] = res['P1']['holds']
    OUT['S'] = res

part_S()
json.dump(OUT, open(HERE / 'mapts03.json', 'w'), ensure_ascii=False, indent=1, default=lambda o: int(o) if isinstance(o, np.integer) else str(o))
print('written mapts03.json')
