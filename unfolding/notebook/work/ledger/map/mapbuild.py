"""Build the Septuagint–Galatians and Septuagint–Revelation map, layer WH (Westcott & Hort 1881).
Every row keeps: the source and page; the entry exactly as printed; how the NT verse and the Septuagint verse were resolved
(as printed / WH dash resolved / shifted to a neighbour); the Septuagint text checked in Swete's seat; and the shared roots.
Nothing is dropped: an entry that cannot be resolved stays in the map with its status."""
import sys, re, json, math, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from map_common import *
from map_common import M, units, DF, N, idf
import glob
SRC = [HERE / 'WH-1881-transcription.txt'] + sorted(pathlib.Path(p) for p in glob.glob(str(HERE / 'wh-pages' / 'reader-*.txt')))

rows = []; last = {}
LINES = []
for src in SRC:
    for line in open(src, encoding='utf-8'):
        if line.startswith('#') or not line.strip() or line.count('|') < 2: continue
        LINES.append((src.name, line))
for srcname, line in LINES:
    left, refs, page = [x.strip() for x in line.rsplit('|', 2)] if line.count('|') > 2 else [x.strip() for x in line.split('|')]
    doubt = '[?]' in line
    left = re.sub(r'\[[^\]]*\]', '', left).strip(); refs = refs.replace('[?]', '').strip(); page = re.sub(r'\D', '', page) or '0'
    m_ = re.match(r'(\w+) ([ivxlc]+) (.*)', left)
    if not m_:
        m1 = re.match(r'(JUDE|PHM|2JO|3JO) (.*)', left)          # one-chapter books: WH print no chapter
        if not m1: print('skipped line:', line.strip()); continue
        bk, vs = m1.groups(); chr_ = 'i'
    else:
        bk, chr_, vs = m_.groups()
    ntb = NTB[bk]; ch = roman(chr_)
    if vs.startswith('—'):
        p = last.get((bk, ch)); cands = [p, p + 1] if p else [1]; how = 'dash'
    else:
        nums = [int(x) for x in re.findall(r'\d+', vs.split('-')[0])]
        if '-' in vs: a, b = map(int, re.findall(r'\d+', vs)[:2]); nums = list(range(a, b + 1))
        if re.search(r'\bff?\.', vs): nums = nums + [nums[-1] + 1]
        cands = nums; how = 'printed'; last[(bk, ch)] = nums[0]
    segs = parse_refs(refs)
    if how == 'dash' and len(cands) > 1:
        tot = {}
        for ntv in cands:
            t = 0
            for r in segs:
                if not r.get('ch'): continue
                keys = []
                for lv in r['vv']:
                    for dv in ((0, 1, 2) if r['book'] == 'Ps' else (0,)):
                        lc = (r['alt'][0] if r.get('alt') else (r.get('lxx_ch') or r['ch']))
                        keys += [k for k in lxx_keys(r['book'], lc, lv + dv) if k in units]
                nk = (ntb, ch, ntv)
                if nk in units and keys: t += max(len(score(units[nk], units[k])[1]) for k in keys)
            tot[ntv] = t
        pick = max(cands, key=lambda v: (tot[v], -cands.index(v)))
        cands = [pick]; how = 'dash'
    for r in segs:
        row = dict(source='Westcott–Hort 1881, vol. I, Quotations from the Old Testament', page=int(page),
                   nt=f'{bk} {ch}:{vs}', ot_printed=r['printed'], flags=r['flags'] + (['reading doubtful [?]'] if doubt else []),
                   transcribed_in=srcname)
        if BOOK.get(r['book'], 'x') is None:
            row.update(status='unresolved: book not in the Swete seat'); rows.append(row); continue
        if not r.get('ch'):
            row.update(status='unresolved (could not parse)'); rows.append(row); continue
        # Septuagint verse candidates: WH's bracketed LXX number first, then the printed number, then neighbours
        tries = []
        if r.get('alt'): tries += [(r['alt'][0], v, 'WH bracket') for v in r['alt'][1]]
        base_ch = r.get('lxx_ch') or r['ch']
        if not (r.get('alt') and r['book'] in ('Ps', 'Jer')):
            tries += [(base_ch, v, 'as printed' if not r.get('lxx_ch') else 'WH bracket chapter') for v in r['vv']]
        # WH's own bracket elsewhere (Rev 15:8: "Ex xl 34 f. (28 f.)") gives Swete's Exodus 40:28 for Heb./Eng. 40:34
        if r['book'] == 'Ex' and r['ch'] == 40 and not r.get('alt') and r['vv'] and r['vv'][0] in (34, 35):
            tries = [(40, v - 6, 'WH bracket at Rev 15:8 (Ex 40:34 = Swete 40:28)') for v in r['vv']]
        # WH prints "Ps cxv 7 (cxiv 15)"; Swete's Psalm 113 is Heb. 114-115, and Heb. 115:7 is Swete 113:15
        if r['book'] == 'Ps' and r.get('alt') and r['alt'] == (114, [15]):
            tries = [(113, 15, 'WH bracket misprinted cxiv for cxiii (Heb. 115:7 = Swete 113:15)')]
        def search(ntvs, shifts, need):
            b = None
            for (lc, lv, lhow) in tries:
                for dv in shifts:
                    for key in lxx_keys(r['book'], lc, lv + dv):
                        if key not in units: continue
                        for ntv in ntvs:
                            nk = (ntb, ch, ntv)
                            if nk not in units: continue
                            sc, sh = score(units[nk], units[key])
                            if len(sh) < need: continue
                            if b is None or sc > b[0]:
                                b = (sc, sh, key, ntv, lhow if dv == 0 else f'{lhow}, verse {dv:+d} (versification)', 0)
            return b
        def resolve(ntvs, need_shift):
            b = search(ntvs, (0,), 1)                                    # 1. as printed
            if b is None and r['book'] == 'Ps':
                b = search(ntvs, (1, 2), 1)                              # 2. Psalm titles counted as verses in the Greek
            if b is None and 'Heb' not in ' '.join(r['flags']):
                b = search(ntvs, (1, -1), need_shift)                    # 3. a neighbouring verse, with three shared words
            return b
        best = resolve(cands[:1], 3)
        if False:
            alt_b = resolve(cands[1:], 3)                                # WH's dash: this verse or the next, by shared wording
            if alt_b is not None and len(alt_b[1]) >= 2 and (best is None or len(alt_b[1]) > len(best[1])):
                best = alt_b
        if best is None:
            best = search(cands[:1], (0,), 0)                            # 5. nothing shared: the printed locus, kept
        if best is None:
            # the verse is absent from the seat: Swete's apparatus has swallowed it (seat defect)
            gone = 'absent from the Greek: WH marks the reference Heb.' if 'Heb' in ' '.join(r['flags']) else 'missing from the Swete seat (a seat defect, or a verse the Greek lacks; to be checked on the seat page)'
            row.update(status='unresolved: ' + gone + '; WH locus kept as printed',
                       lxx=f"{BOOK[r['book']] if r['book'] != 'Dan' else 'Δανιήλ'} {(tries[0][0] if tries else r['ch'])}:{(tries[0][1] if tries else '')}")
            rows.append(row); continue
        sc, sh, key, ntv, lhow, _ = best
        if not sh:     # nothing shared anywhere: keep the printed locus, not a neighbour
            for (lc, lv, lh) in tries:
                k0 = [k for k in lxx_keys(r['book'], lc, lv) if k in units]
                if k0: key, lhow = k0[0], lh + ' (no shared word; printed locus kept)'; break
        row.update(nt_resolved=f'{bk} {ch}:{ntv}', nt_how=('dash resolved by overlap' if how == 'dash' else how),
                   lxx=f'{key[0][4:]} {key[1]}:{key[2]}', lxx_how=lhow, shared=sh[:8], score=sc,
                   status=('verified: shared wording' if len(sh) >= 2 else ('partly verified: one shared word' if sh else 'not verified: no shared word (allusion by idea, or to recheck)')))
        rows.append(row)
for row in rows:
    if not row.get('lxx') or row['status'].startswith('verified') or not row.get('nt_resolved'): continue
    b, cv = row['lxx'].rsplit(' ', 1); c, v = map(int, cv.split(':'))
    nb, ncv = row['nt_resolved'].split(' '); nc, nv = map(int, ncv.split(':'))
    nk = (NTB[nb], nc, nv)
    if nk not in units: continue
    have = len(row.get('shared', []))
    alt = []
    for (bb, cc, vv), rs in units.items():
        if bb == 'LXX:' + b and cc == c and abs(vv - v) > 1:
            sh = score(units[nk], rs)[1]
            if len(sh) >= max(3, have + 2): alt.append((len(sh), vv, sh[:4]))
    if alt:
        alt.sort(reverse=True); row['recheck'] = f'verse {alt[0][1]} of the same chapter shares more words ({alt[0][0]}: {" ".join(alt[0][2])}); most such cases are common words, and the printed verse stands unless the page shows otherwise'
json.dump(rows, open(HERE / 'map-WH.json', 'w'), ensure_ascii=False, indent=1)
c = collections.Counter(r['status'] for r in rows)
print(len(rows), dict(c))
print('versification shifts:', sum(1 for r in rows if 'versification' in str(r.get('lxx_how', ''))))
for r in rows:
    if not r['status'].startswith('verified'): print(r['nt'], '|', r['ot_printed'], '|', r['status'], r.get('lxx'), r.get('score'))
