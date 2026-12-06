"""Layer: Charles 1920 (ICC Revelation, vol. I, Introduction ch. VII §§3–6, pp. lxviii–lxxxii).
Reads Charles-1920-transcription.txt; resolves each Old Testament locus in Swete's Septuagint (the seat) by the rules of the
other layers (map_common), and sets each row against WH (map-WH.json) by the shared rule. What this layer adds is Charles's
section: his judgement of which text the seer worked from (§3 the Hebrew directly; §4 the Hebrew influenced by ο'; §5 the
Hebrew influenced by a later form of ο' preserved in θ'; §6 phrases that echo the O.T.). That judgement is carried on every
row; the shared-wording check against the Septuagint is reported beside it and does not decide it.
Charles's conventions: chapter and verse in arabic figures (superscript on the page); English book names (1 Kings = 3 Kgdms,
2 Kings = 4 Kgdms); for Psalms and Jeremiah the Greek number first and the Hebrew in brackets; "Neh 19:6" in the Greek 2 Esdr
numbering. Books outside Swete's Septuagint (1 Enoch, Jubilees, Pss. Sol.) and Ecclesiastes (not in the seat) are kept with
their status. Nothing is dropped."""
import sys, re, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from map_common import BOOK, units, score, lxx_keys, wh_layer, wh_relation, wh_only

CH = {'Is': 'Is', 'Ezek': 'Ez', 'Dan': 'Dan', 'Zech': 'Zech', 'Ex': 'Ex', 'Gen': 'Gen', 'Lev': 'Lev', 'Num': 'Num', 'Deut': 'Deut',
      'Josh': 'Jos', '1 Sam': '1 Sam', '2 Sam': '2 Sam', '1 Kings': '1 Reg', '2 Kings': '2 Reg', 'Neh': 'Neh', 'Esth': 'Esth', 'Job': 'Job',
      'Ps': 'Ps', 'Prov': 'Prov', 'Eccles': 'Eccl', 'Cant': 'Cant', 'Lam': 'Lam', 'Jer': 'Jer', 'Hos': 'Hos', 'Joel': 'Joel', 'Amos': 'Am',
      'Nah': 'Nah', 'Zeph': 'Zeph', 'Hab': 'Hab', 'Bar': 'Bar'}
OUTSIDE = ('1 Enoch', 'Jub', 'Pss Sol')
BK = sorted(list(CH) + list(OUTSIDE) + ['2 Esdr'], key=len, reverse=True)
BK_RE = '(' + '|'.join(re.escape(b) for b in BK) + r')(?![a-z])'

def keys(book, ch, v):
    if book == '2 Esdr': return [('LXX:Ἔσδρας_Βʹ', ch, v)]
    return lxx_keys(CH[book], ch, v)

def parse_ot(item):
    """'cf Ps 68 (69):29 [θ']' -> dict(book, tries=[(ch, v, how)], flags, printed)"""
    printed = item.strip(); flags = re.findall(r'\[([^\]]*)\]', printed)
    s = re.sub(r'\[[^\]]*\]', '', printed).strip()
    if s.startswith('cf '): flags = ['cf'] + flags; s = s[3:].strip()
    m = re.match(BK_RE + r'\s+(\d+)\s*(?:\((\d+)\))?\s*:\s*([\d,\s\-f\.]+)?\s*(?:\((?:(\d+):)?([\d\-]+)\))?', s)
    if not m: return dict(printed=printed, flags=flags + ['unparsed'], book=None, tries=[])
    book = m.group(1)
    if book in OUTSIDE: return dict(printed=printed, flags=flags, book=book, tries=[], outside=True)
    ch, heb_ch = int(m.group(2)), m.group(3)
    vs = m.group(4) or ''
    vv = [int(x) for x in re.findall(r'\d+', vs)]
    if re.search(r'\d+\s*-\s*\d+', vs): a, b = map(int, re.search(r'(\d+)\s*-\s*(\d+)', vs).groups()); vv = list(range(a, b + 1))
    if re.search(r'\bf\.', vs) and vv: vv = vv + [vv[-1] + 1]
    tries = [(ch, v, 'as printed') for v in vv]
    if m.group(6):                                                    # "Ex 40:29 (35)", "Ps 113:21 (115:13)": the bracket is the other numbering
        och = int(m.group(5)) if m.group(5) else ch
        ov = [int(x) for x in re.findall(r'\d+', m.group(6))]
        tries += [(och, v, "Charles's bracketed other numbering") for v in ov]
    if heb_ch:                                                        # "Ps 68 (69):29": Greek chapter first, Hebrew in brackets
        tries += [(int(heb_ch), v, "Charles's bracketed (Hebrew) chapter") for v in vv]
    return dict(printed=printed, flags=flags, book=book, tries=tries)

def parse_rev(left):
    """'REV 1:13a (14:14)' -> (ch, [verses], [(ch, v) parallels])"""
    s = left[4:].strip()
    par = re.search(r'\(([^)]*)\)', s); s0 = re.sub(r'\([^)]*\)', '', s).strip()
    m = re.match(r'(\d+):(.*)', s0); ch = int(m.group(1)); rest = m.group(2)
    if re.search(r'\d+[a-g]?\s*-\s*\d+', rest):
        a, b = map(int, re.findall(r'\d+', rest)[:2]); vv = list(range(a, b + 1))
    else:
        vv = [int(x) for x in re.findall(r'\d+', rest)]
    pars = []
    if par:
        pc = ch
        for seg in re.split(r'[;,]', par.group(1).replace('cf', '').replace('see', '')):
            seg = seg.strip(); mm = re.match(r'(\d+):(\d+)', seg)
            if mm: pc = int(mm.group(1)); pars.append((pc, int(mm.group(2))))
            elif re.match(r'\d+$', seg): pars.append((pc, int(seg)))
    return ch, vv, pars

WH, whx = wh_layer('REV')
SECT = {'§3': 'Hebrew directly', '§4': "Hebrew, influenced by ο'", '§5': "Hebrew, influenced by a later ο' (θ')", '§6': 'phrase echoing the O.T.'}
rows = []
for line in open(HERE / 'Charles-1920-transcription.txt', encoding='utf-8'):
    if not line.startswith('§'): continue
    note = line.split('#', 1)[1].strip() if '#' in line else ''
    sect, left, ot, page = [x.strip() for x in line.split('#')[0].split('|')]
    rc, rvv, pars = parse_rev(left)
    items = [x for x in re.split(r';\s*(?![^\[]*\])', ot) if x.strip()]
    for it in items:
        p = parse_ot(it)
        row = dict(source='Charles 1920, ICC Revelation, vol. I, ch. VII', section=sect, base=SECT[sect], page=page, rev_printed=left[4:],
                   rev_verses=[f'{rc}:{v}' for v in rvv], rev_parallels=[f'{c}:{v}' for c, v in pars], ot_printed=p['printed'], flags=p['flags'],
                   transcribed_in='Charles-1920-transcription.txt')
        if note: row['note'] = note
        if p.get('outside'):
            row.update(status='outside the Septuagint: a book of the Pseudepigrapha, kept as Charles gives it'); rows.append(row); continue
        if not p['book']:
            row.update(status='unresolved (could not parse)'); rows.append(row); continue
        if p['book'] != '2 Esdr' and BOOK.get(CH[p['book']], 'x') is None:
            row.update(status='unresolved: book not in the Swete seat'); rows.append(row); continue
        def search(shifts, need, rv=rvv):
            b = None
            for (lc, lv, how) in p['tries']:
                for dv in shifts:
                    for key in keys(p['book'], lc, lv + dv):
                        if key not in units: continue
                        for v in rv:
                            nk = ('NT:RE', rc, v)
                            if nk not in units: continue
                            sc, sh = score(units[nk], units[key])
                            if len(sh) < need: continue
                            if b is None or sc > b[0]: b = (sc, sh, key, v, how if dv == 0 else f'{how}, verse {dv:+d} (versification)')
            return b
        rev_how = 'printed'
        best = search((0,), 1)
        if best is None and p['book'] == 'Ps': best = search((1, 2), 1)
        if best is None: best = search((1, -1), 3)
        # Charles's Revelation verse misnumbered ("10²" for ὥσπερ λέων μυκᾶται, Rev 10:3): only where the page was read and the transcription
        # note names the verse the words stand at; shared wording then confirms it (the same rule as the Swete layer)
        mrev = re.search(r', Rev (\d+):(\d+)', note)
        if best is None and mrev and int(mrev.group(1)) == rc:
            b2 = search((0,), 1, [int(mrev.group(2))])
            if b2 is not None: best = b2; rev_how = f'Charles prints {rc}:{rvv[0]}; the words stand at {rc}:{b2[3]}'
        if best is None: best = search((0,), 0)
        if best is None:
            other = [f for f in p['flags'] if re.search(r"Heb|> ο'", f)]
            row.update(status=('unresolved: absent from the Septuagint (Charles: ' + ', '.join(other) + '); locus kept as printed') if other
                       else 'unresolved: missing from the Swete seat (a seat defect, or a verse the Greek lacks; to be checked on the seat page); locus kept as printed')
            rows.append(row); continue
        sc, sh, key, v, how = best
        rel, wh = wh_relation(whx, rc, sorted(set(rvv) | {v}), pars, key)
        row.update(rev_resolved=f'{rc}:{v}', rev_how=rev_how, lxx=f'{key[0][4:]} {key[1]}:{key[2]}', lxx_how=how, shared=sh[:8], score=sc,
                   status=('verified: shared wording' if len(sh) >= 2 else ('partly verified: one shared word' if sh else 'not verified: no shared word (allusion by idea, or a rendering of the Hebrew)')),
                   wh=rel, wh_row=wh)
        rows.append(row)

only = wh_only(WH, rows)
json.dump(dict(rows=rows, wh_only=only), open(HERE / 'map-Charles1920.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'Charles rows;', dict(collections.Counter(r['status'] for r in rows)))
print('by section:', dict(collections.Counter(r['section'] for r in rows)))
print('against WH:', dict(collections.Counter(r.get('wh', '-') for r in rows)))
print('WH Revelation rows Charles does not carry:', len(only), 'of', len(WH))
