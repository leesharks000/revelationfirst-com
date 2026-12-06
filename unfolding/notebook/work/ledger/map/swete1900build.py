"""Layer: Swete 1900 (Introduction to the Old Testament in Greek, Part III ch. II), the table of passages formally cited, the whole NT.
Reads Swete-1900-transcription.txt (table B, by New Testament book). One row per New Testament locus × Old Testament locus: a row naming
parallels ("Mt iii.3; Mc i.3; Lc iii.4–6") gives a row for each Gospel. Each Old Testament locus is resolved in Swete's Septuagint (the seat)
against that New Testament verse by the rules of the other layers, and set against WH by the shared rule. What this layer adds to WH is the
line between formal quotation and allusion: WH's list "does not enable the student to distinguish direct citations from mere allusions"
(Swete, p. 381), and Swete's table is the formal citations only. So every WH row is marked here as a formal citation in Swete's judgement
or not."""
import sys, re, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from map_common import BOOK, roman, units, score, lxx_keys, wh_layer, wh_relation

NT = {'Mt': 'MT', 'Mc': 'MR', 'Lc': 'LU', 'Jo': 'JOH', 'Acts': 'AC', 'Jas': 'JAS', '1 Pet': '1PE', '2 Pet': '2PE', 'Jude': 'JUDE', 'Rom': 'RO',
      '1 Cor': '1CO', '2 Cor': '2CO', 'Gal': 'GAL', 'Eph': 'EPH', '1 Tim': '1TI', '2 Tim': '2TI', 'Heb': 'HEB'}
SEAT = {'GAL': 'NT:GA'}
OT = {'Gen': 'Gen', 'Exod': 'Ex', 'Lev': 'Lev', 'Num': 'Num', 'Deut': 'Deut', '1 Regn': '1 Sam', '2 Regn': '2 Sam', '3 Regn': '1 Reg',
      '4 Regn': '2 Reg', 'Job': 'Job', 'Ps': 'Ps', 'Prov': 'Prov', 'Isa': 'Is', 'Jer': 'Jer', 'Ezek': 'Ez', 'Dan': 'Dan', 'Hos': 'Hos',
      'Joel': 'Joel', 'Amos': 'Am', 'Mic': 'Mic', 'Nah': 'Nah', 'Hab': 'Hab', 'Hagg': 'Hag', 'Zech': 'Zech', 'Mal': 'Mal'}
OT_RE = '(' + '|'.join(sorted(map(re.escape, OT), key=len, reverse=True)) + r')(?![a-z])'
RN = r'[ivxlc]+'

def nt_refs(s):
    """'Mt iii.3; Mc i.3; Lc iii.4–6' -> [(code, ch, [vv], parallels)]"""
    out = []
    for seg in s.split(';'):
        seg = seg.strip(); pars = []
        pm = re.search(r'\(([^)]*)\)', seg)
        if pm:
            for x in pm.group(1).split(','):
                mm = re.match(rf'\s*({RN})\.(\d+)', x)
                if mm: pars.append((roman(mm.group(1)), int(mm.group(2))))
            seg = re.sub(r'\([^)]*\)', '', seg).strip()
        m = re.match(r'(1 Pet|2 Pet|1 Cor|2 Cor|1 Tim|2 Tim|Mt|Mc|Lc|Jo|Acts|Jas|Jude|Rom|Gal|Eph|Heb)\s+(.*)', seg)
        bk, rest = m.group(1), m.group(2)
        for part in re.split(r',\s*(?=[ivxlc]+\.)', rest):           # "viii.8–13, x.16 f." : two loci
            if bk == 'Jude': ch, vs = 1, part
            else:
                mm = re.match(rf'({RN})\.(.*)', part.strip()); ch, vs = roman(mm.group(1)), mm.group(2)
            vv = [int(x) for x in re.findall(r'\d+', vs)]
            if re.search(r'\d+\s*–\s*\d+', vs): a, b = map(int, re.search(r'(\d+)\s*–\s*(\d+)', vs).groups()); vv = list(range(a, b + 1))
            if re.search(r'\bff?\.', vs): vv = vv + [vv[-1] + 1]
            out.append((NT[bk], ch, vv, pars))
    return out

def ot_refs(s):
    """'Zech ix.9 + Isa lxii.11', 'Exod xx.12, xxi.16', 'Ps lxviii.23 f. + xxxiv.8', 'Num xxx.3 (cf Deut xxiii.21)' -> [(book, ch, [vv], how)]"""
    out = []; book = None
    s = s.replace('etc.', '').replace('(?)', '')
    for part in re.split(r'\s*\+\s*|;\s*|,\s*(?=[ivxlc]+\.)|\s*\(\s*(?:cf\s+)?|\)', s):
        part = part.strip()
        if not part: continue
        m = re.match(OT_RE + r'\s+(.*)', part)
        if m: book, part = m.group(1), m.group(2)
        mm = re.match(rf'({RN})\.(.*)', part)
        if not (book and mm): continue
        vs = mm.group(2); vv = [int(x) for x in re.findall(r'\d+', vs)]
        if re.search(r'\d+\s*–\s*\d+', vs): a, b = map(int, re.search(r'(\d+)\s*–\s*(\d+)', vs).groups()); vv = list(range(a, b + 1))
        if re.search(r'\bff?\.', vs) and vv: vv = vv + [vv[-1] + 1]
        out.append((book, roman(mm.group(1)), vv))
    return out

WHB = {}
rows = []
for line in open(HERE / 'Swete-1900-transcription.txt', encoding='utf-8'):
    if not line.startswith('B |'): continue
    note = line.split('#', 1)[1].strip() if '#' in line else ''
    _, nts, ots, page = [x.strip() for x in line.split('#')[0].split('|')]
    for (code, nch, nvv, pars) in nt_refs(nts):
        if code not in WHB: WHB[code] = wh_layer(code)
        WH, whx = WHB[code]
        seat = SEAT.get(code, 'NT:' + code)
        for (ob, och, ovv) in ot_refs(ots):
            row = dict(source='Swete 1900, Introduction to the OT in Greek, table of formal citations', page=page, nt=f'{code} {nch}:{",".join(map(str, nvv))}',
                       nt_printed=nts, ot_printed=ots, ot=f'{ob} {och}:{",".join(map(str, ovv))}', transcribed_in='Swete-1900-transcription.txt')
            if note: row['note'] = note
            if BOOK.get(OT[ob], 'x') is None: row.update(status='unresolved: book not in the Swete seat'); rows.append(row); continue
            best = None
            for (lc, lv, how) in [(och, v, 'as printed') for v in ovv]:
                for dv in ((0, 1, 2) if ob == 'Ps' else (0,)):
                    for key in lxx_keys(OT[ob], lc, lv + dv):
                        if key not in units: continue
                        for v in nvv:
                            nk = (seat, nch, v)
                            if nk not in units: continue
                            sc, sh = score(units[nk], units[key])
                            if best is None or (sc, -abs(dv)) > (best[0], -abs(best[5])): best = (sc, sh, key, v, how if not dv else f'{how}, verse {dv:+d}', dv)
            if best is None: row.update(status='unresolved: missing from the Swete seat'); rows.append(row); continue
            sc, sh, key, v, how, _ = best
            rel, wh = wh_relation(whx, nch, sorted(set(nvv) | {v}), pars, key, label=code)
            row.update(nt_resolved=f'{code} {nch}:{v}', lxx=f'{key[0][4:]} {key[1]}:{key[2]}', lxx_how=how, shared=sh[:8], score=sc,
                       status=('verified: shared wording' if len(sh) >= 2 else ('partly verified: one shared word' if sh else 'not verified: no shared word')),
                       wh=rel, wh_row=wh)
            rows.append(row)

# every WH row, marked as a formal citation in Swete's judgement or not
formal = collections.defaultdict(set)
for r in rows:
    if r.get('lxx'):
        b, cv = r['lxx'].rsplit(' ', 1); c = int(cv.split(':')[0]); b = 'Δανιήλ' if b.startswith('Δανιήλ') else b
        code, ncv = r['nt_resolved'].split(' '); nc = int(ncv.split(':')[0])
        for v in [int(x) for x in r['nt'].split(':')[1].split(',')] + [int(ncv.split(':')[1])]: formal[(code, nc, v)].add((b, c))
WH_ALL = json.load(open(HERE / 'map-WH.json', encoding='utf-8'))
marks = []
for r in WH_ALL:
    if not (r.get('nt_resolved') and r.get('lxx')) or r['nt'].startswith('REV'): continue
    code, ncv = r['nt_resolved'].split(' '); nc, nv = map(int, ncv.split(':')); b, cv = r['lxx'].rsplit(' ', 1); c = int(cv.split(':')[0])
    b = 'Δανιήλ' if b.startswith('Δανιήλ') else b
    marks.append(dict(nt=r['nt'], ot_printed=r['ot_printed'], formal=any((b, c) in formal.get((code, nc, nv + d), ()) for d in (-1, 0, 1))))
json.dump(dict(rows=rows, wh_marks=marks), open(HERE / 'map-Swete1900.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'rows;', dict(collections.Counter(r['status'] for r in rows)))
print('against WH:', dict(collections.Counter(r.get('wh', '-') for r in rows)))
print('WH rows outside the Apocalypse marked formal:', sum(m['formal'] for m in marks), 'of', len(marks))
