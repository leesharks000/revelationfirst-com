"""Shared by every layer of the Septuagint–NT map: the book table, WH-style reference parsing, the seat units (Swete's
Septuagint and the NT, by verse, as roots), and the shared-wording score. Moved out of mapbuild.py unchanged (2026-12-05)
so that each received layer is resolved by the same rules."""
import sys, re, json, math, collections, pathlib
sys.argv = [sys.argv[0]]
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'configs'))
import cfg_multi as M

ROMAN = {'i': 1, 'v': 5, 'x': 10, 'l': 50, 'c': 100}
def roman(s):
    s = s.lower(); t = 0
    for a, b in zip(s, s[1:] + ' '):
        v = ROMAN[a]; t += -v if b in ROMAN and ROMAN[b] > v else v
    return t
BOOK = {'Gen': 'Γένεσις', 'Ex': 'Ἔξοδος', 'Lev': 'Λευϊτικόν', 'Num': 'Ἀριθμοί', 'Nu': 'Ἀριθμοί', 'Deut': 'Δευτερονόμιον',
        'Jos': 'The_Old_Testament_in_Greek', 'Jud': 'Κριταί_(Cod._Alexandrinus)', '1 Sam': 'Βασιλειῶν_Αʹ', '2 Sam': 'Βασιλειῶν_Βʹ',
        '1 Reg': 'Βασιλειῶν_Γʹ', '2 Reg': 'Βασιλειῶν_Δʹ', '2 Chr': 'Παραλειπομένων_Βʹ', 'Neh': 'Ἔσδρας_Βʹ', 'Job': 'Ἰώβ',
        'Ps': 'Ψαλμοί', 'Prov': 'Παροιμίαι', 'Is': 'Ἠσαΐας', 'Jer': 'Ἱερεμίας', 'Ez': 'Ἰεζεκιήλ', 'Dan': 'DAN', 'Hos': 'Ὡσηέ',
        'Joel': 'Ἰωήλ', 'Am': 'Ἀμώς', 'Obad': 'Ὀβδιού', 'Hab': 'Ἀμβακούμ', 'Zeph': 'Σοφονίας', 'Zech': 'Ζαχαρίας', 'Mal': 'Μαλαχίας',
        'Ruth': 'Ῥούθ', '1 Chr': 'Παραλειπομένων_Αʹ', 'Ezra': 'Ἔσδρας_Βʹ', 'Esth': 'Ἐσθήρ', 'Cant': 'Ἆσμα', 'Song': 'Ἆσμα',
        'Lam': 'Θρῆνοι', 'Mic': 'Μιχαίας', 'Nah': 'Ναούμ', 'Jon': 'Ἰωνᾶς', 'Hag': 'Ἀγγαῖος', 'Sir': 'Ἐκκλησιαστικός',
        'Ecclus': 'Ἐκκλησιαστικός', 'Wisd': 'Σοφία_Σαλομῶντος', 'Tob': 'Τωβίτ', 'Judith': 'Ἰουδίθ', 'Bar': 'Βαρούχ',
        '1 Macc': 'Μακκαβαίων_Αʹ', '2 Macc': 'Μακκαβαίων_Βʹ', '3 Macc': 'Μακκαβαίων_Γʹ', '4 Macc': 'Μακκαβαίων_Δ΄',
        'Eccl': None, 'Qoh': None}
BK_RE = '(' + '|'.join(sorted((re.escape(k) for k in BOOK), key=len, reverse=True)) + r')(?![a-z])'
RN = r'[ivxlc]+'

def parse_refs(s):
    """'Is xlv 14; xlix 23; lx 14 Heb.' -> [dict(book, ch, vv, flags, printed)]"""
    out = []; book = None; cf = False
    s = re.sub(r'\[marg\.([^\]]*)\]', r'; MARG \1', s)
    s = re.sub(r'\[[^\]]*\]', '', s)
    for seg in re.split(r';|:\s*(?=cf)', s):
        seg = seg.strip()
        if not seg: continue
        flags = []
        if seg.startswith('MARG'): flags.append('marg'); seg = seg[4:].strip()
        if seg.startswith('cf'): cf = True; seg = seg[2:].strip(' .')
        if cf: flags.append('cf')
        m = re.match(BK_RE + r'\s+(.*)', seg)
        if m: book, rest = m.group(1), m.group(2)
        else: rest = seg
        if book is None: continue
        if not m and re.match(r'\d', rest) and out and out[-1].get('ch'):      # "…; 34 f." : a further verse of the same chapter
            prev = out[-1]; vv = [int(x) for x in re.findall(r'\d+', rest)]
            if re.search(r'\bff?\.', rest) and vv: vv = vv + [vv[-1] + 1]
            out.append(dict(book=book, ch=prev['ch'], lxx_ch=prev.get('lxx_ch'), alt=None, vv=vv, flags=flags, printed=seg)); continue
        if book == 'Obad':
            m2 = re.match(r'(\d+)', rest); out.append(dict(book=book, ch=1, lxx_ch=None, alt=None, vv=[int(m2.group(1))], flags=flags, printed=seg)); continue
        m2 = re.match(rf'({RN})\s*(?:\(({RN})\))?\s*([\d,\s\-f\.]+)?\s*(?:\(({RN})?\s*([\d,\s\-f\.]+)\))?(.*)', rest)
        if not m2: out.append(dict(book=book, ch=None, vv=[], lxx=None, flags=flags + ['unparsed'], printed=seg)); continue
        ch = roman(m2.group(1)); lch = roman(m2.group(2)) if m2.group(2) else None
        vv = [int(x) for x in re.findall(r'\d+', m2.group(3) or '')]
        if re.search(r'\d+\s*-\s*\d+', m2.group(3) or ''):
            a, b = map(int, re.search(r'(\d+)\s*-\s*(\d+)', m2.group(3)).groups()); vv = list(range(a, b + 1))
        if re.search(r'\bff?\.', m2.group(3) or '') and vv: vv = vv + [vv[-1] + 1] + ([vv[-1] + 2] if 'ff' in (m2.group(3) or '') else [])
        alt = None
        if m2.group(5):
            alt = (roman(m2.group(4)) if m2.group(4) else (lch or ch), [int(x) for x in re.findall(r'\d+', m2.group(5))])
        tail = m2.group(6) or ''
        for f in ('Heb.', 'LXX', 'Chald.', '(Heb.+LXX)', '(LXX+Heb.)', 'two texts'):
            if f in tail: flags.append(f.strip('().'))
        out.append(dict(book=book, ch=ch, lxx_ch=lch, vv=vv, alt=alt, flags=flags, printed=seg))
    return out

# ---- texts
units = {}
for b, v in M.books.items():
    for ref, rs in v:
        m = re.match(r'(\d+):(\d+)', ref)
        if m: units[(b, int(m.group(1)), int(m.group(2)))] = set(rs)
N = len(units); DF = collections.Counter(r for s in units.values() for r in s)
idf = lambda r: math.log(N / DF[r])
def lxx_keys(book, ch, v):
    if BOOK.get(book, 'x') is None: return []
    if book == 'Dan': return [(f'LXX:Δανιήλ_(translatio_Graeca)', ch, v), (f'LXX:Δανιήλ_(Theodotionis_versio)', ch, v)]
    name = BOOK[book]
    if book == 'Neh': ch = ch + 10
    return [(f'LXX:{name}', ch, v)]
STOP = None
def stem(r): return r.lstrip('~')[:4]
def score(a, b):
    global STOP
    if STOP is None: STOP = {r for r, n in DF.items() if n >= 0.12 * N}
    # one root stands for each shared stem: the rarest in the seat, ties by spelling, so the result does not depend on set order
    # (before 2026-12-05 it took whichever root the set yielded last, which Python's hash seed varies from run to run)
    sa = {}
    for r in sorted((r for r in a if r not in STOP and len(r.lstrip('~')) >= 3), key=lambda r: (-DF.get(r, 0), r)):
        sa[stem(r)] = r
    sb = {stem(r) for r in b if r not in STOP and len(r.lstrip('~')) >= 3}
    sh = [sa[k] for k in sa if k in sb]
    return round(sum(idf(r) for r in sh if r in DF), 1), sorted(sh, key=lambda r: DF.get(r, 0))
NTB = {'GAL': 'NT:GA', 'REV': 'NT:RE'}
for c in 'MT MR LU JOH AC RO 1CO 2CO GA EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JO 2JO 3JO JUDE RE'.split(): NTB[c] = 'NT:' + c


# ---- the WH layer for one NT book, indexed by verse, and the rule a received layer is set against it by (moved from
#      swetebuild.py 2026-12-05 so that every received layer is compared by the same rule)
def wh_layer(code='REV', path=None):
    import json as _j, pathlib as _p
    path = path or (_p.Path(__file__).resolve().parent / 'map-WH.json')
    WH = [r for r in _j.load(open(path, encoding='utf-8')) if r['nt'].startswith(code)]
    whx = collections.defaultdict(list)
    for r in WH:
        if r.get('nt_resolved') and r.get('lxx'):
            b, cv = r['lxx'].rsplit(' ', 1); lc, lv = map(int, cv.split(':'))
            c = int(r['nt_resolved'].split(' ')[1].split(':')[0]); vs = r['nt'].split(':', 1)[1]
            res = int(r['nt_resolved'].split(':')[1])
            nv = [int(x) for x in re.findall(r'\d+', vs)] or [res]
            if re.search(r'\d+\s*-\s*\d+', vs): a_, b_ = map(int, re.search(r'(\d+)\s*-\s*(\d+)', vs).groups()); nv = list(range(a_, b_ + 1))
            if re.search(r'\bff?\.', vs): nv = nv + [nv[-1] + 1]
            nv = set(nv) | {res}
            if vs.strip().startswith('—'): nv |= {res - 1, res + 1}    # WH's dash: the printed verse before it or the next; the WH layer chose one
            lvs = {lv} | {v for x in parse_refs(r['ot_printed']) for v in x.get('vv', [])}
            for v in nv: whx[(c, v)].append((b, lc, lvs, r))
    return WH, whx

def _norm(x): return 'Δανιήλ' if x.startswith('Δανιήλ') else x
def wh_relation(whx, rc, rvv, pars, lkey, label='Rev'):
    b, lc, lv = _norm(lkey[0][4:]), lkey[1], lkey[2]
    for v in rvv:
        for (wb, wc, wv, r) in whx.get((rc, v), []):
            if _norm(wb) == b and wc == lc and any(abs(x - lv) <= 1 for x in wv): return 'agrees with WH', f"WH p. {r['page']}: {r['ot_printed']} at {label} {rc}:{v}"
    for (pc, pv) in pars:
        for (wb, wc, wv, r) in whx.get((pc, pv), []):
            if _norm(wb) == b and wc == lc and any(abs(x - lv) <= 1 for x in wv): return 'agrees at a parallel', f"WH p. {r['page']}: {r['ot_printed']} at {label} {pc}:{pv}"
    for v in rvv:
        for (wb, wc, wv, r) in whx.get((rc, v), []):
            if _norm(wb) == b and wc == lc: return 'same chapter in WH', f"WH p. {r['page']}: {r['ot_printed']} at {label} {rc}:{v}"
    return 'not in WH', ''

def wh_only(WH, layer_rows):
    """WH rows for the book that no row of the layer joins at the same NT verse to the same Septuagint chapter."""
    lx = collections.defaultdict(set)
    for r in layer_rows:
        if r.get('lxx'):
            b, cv = r['lxx'].rsplit(' ', 1); lc = int(cv.split(':')[0])
            for rv in r['rev_verses'] + r['rev_parallels'] + ([r['rev_resolved']] if r.get('rev_resolved') else []): lx[rv].add((_norm(b), lc))
    out = []
    for r in WH:
        if not (r.get('nt_resolved') and r.get('lxx')): continue
        rv = r['nt_resolved'].split(' ')[1]; b, cv = r['lxx'].rsplit(' ', 1); lc = int(cv.split(':')[0])
        if (_norm(b), lc) not in lx.get(rv, set()): out.append(dict(nt=r['nt'], ot_printed=r['ot_printed'], page=r['page'], lxx=r['lxx'], status=r['status']))
    return out
