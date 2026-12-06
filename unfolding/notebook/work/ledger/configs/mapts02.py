"""MAP-TS-02 (sealed: SEAL-MAP-TS-02.md, sha256 ee9b0593…): the scrolls against every Greek text, statistic chosen out of sample.
Part S of mapts01.py (SEAL-MAP-TS-01 §2) unchanged except count(), which returns three candidate statistics (A linked pairs,
B strict units at >= 4, C best window), and the choice/test protocol of SEAL-MAP-TS-02 §4."""
import sys, re, json, math, random, pickle, glob, collections, pathlib, hashlib
import numpy as np
from scipy import sparse
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-MAP-TS-02.md').read_bytes()).hexdigest().startswith('ee9b0593')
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
        want = 'LXX ' + MTB[bk]; r = dict(scroll=s, book=bk, windows=cal['nwin'][s])
        for k, nm in enumerate('ABC'):
            ex = cal['O'][k][:, j] - cal['E'][k][:, j]; top = cal['books'][int(np.argmax(ex))]
            top = 'LXX Psalms' if top == 'LXX Odes' else top
            r[nm] = dict(top=top, excess=round(float(ex.max()), 2), hit=top == want)
        rows.append(r)
    assert len(rows) == 108, len(rows)
    odd, even = rows[0::2], rows[1::2]
    score = {nm: sum(r[nm]['hit'] for r in odd) for nm in 'ABC'}
    CH = max('ABC', key=lambda nm: (score[nm], -'ABC'.index(nm)))
    test = sum(r[CH]['hit'] for r in even)
    res['S1'] = dict(choose_on_odd=score, chosen=CH, even_hits=test, even_n=len(even), even_share=round(test / len(even), 3),
                     even_all={nm: sum(r[nm]['hit'] for r in even) for nm in 'ABC'}, holds=test / len(even) >= 0.7, rows=rows)
    print('S1', {k: v for k, v in res['S1'].items() if k != 'rows'}, flush=True)
    del cal
    # the map: non-biblical scrolls against every Greek unit
    m = run(False, None, 'map')
    pairs = []
    for i, b in enumerate(m['books']):
        for j, s in enumerate(m['scrolls']):
            o, e = m['O'][:, i, j], m['E'][:, i, j]
            if o.any() or e.any():
                pairs.append(dict(X=b, Y='Scroll ' + s, **{nm: dict(obs=int(o[k]), exp=round(float(e[k]), 3), excess=round(float(o[k] - e[k]), 3)) for k, nm in enumerate('ABC')}))
    res['pairs'] = pairs; res['scroll_windows'] = {s: int(n) for s, n in m['nwin'].items()}
    def topof(s, k=3, pref=None):
        p = sorted((r for r in pairs if r['Y'] == 'Scroll ' + s and (pref is None or r['X'].startswith(pref))), key=lambda r: -r[CH]['excess'])
        return [(r['X'], r[CH]['excess']) for r in p[:k]]
    t3 = topof('11Q19'); res['S2'] = dict(top3=t3, holds=sum(x in ('LXX Exodus', 'LXX Leviticus', 'LXX Numbers', 'LXX Deuteronomy') for x, _ in t3) >= 2)
    t1 = topof('1QpHab', 1, 'LXX'); res['S3'] = dict(top=t1, holds=bool(t1) and t1[0][0] == 'LXX Habakkuk')
    res['chosen'] = CH; res['calibrated'] = res['S1']['holds']
    print('S2', res['S2']); print('S3', res['S3'])
    OUT['S'] = res

part_S()
json.dump(OUT, open(HERE / 'mapts02.json', 'w'), ensure_ascii=False, indent=1, default=lambda o: int(o) if isinstance(o, np.integer) else str(o))
print('written mapts02.json')
