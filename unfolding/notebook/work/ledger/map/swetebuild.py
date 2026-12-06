"""Layer: Swete 1906 (The Apocalypse of St John, §XIII, the table of the Old Testament's use, pp. cxxxv–cxlviii).
Reads Swete-1906-transcription.txt; resolves every Old Testament locus Swete prints against Swete's own Septuagint (the seat),
by the rules of the WH layer (map_common: the same units and score; as printed, then Psalm-title shift, then a neighbouring
verse only with three shared words, else the printed locus kept); and sets each row against the WH layer (map-WH.json):
  agrees with WH        WH cites the same Septuagint verse (or the next or previous one) at the same Revelation verse
  agrees at a parallel  WH cites it at one of the parallel verses Swete names in brackets
  same chapter in WH    WH cites the same Septuagint chapter at that Revelation verse, another verse
  not in WH             WH has no row joining that Revelation verse to that Septuagint chapter
Swete's printing conventions differ from WH's: the Greek (LXX) chapter comes first and the Hebrew in brackets; Kingdoms are
1–4 Regn; 2 Esdr is numbered as the Greek book (Nehemiah = 2 Esdr xi–xxiii). Nothing is dropped."""
import sys, re, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from map_common import BOOK, roman, units, score, lxx_keys, wh_layer, wh_relation, wh_only

SW = {'Isa': 'Is', '1 Regn': '1 Sam', '2 Regn': '2 Sam', '3 Regn': '1 Reg', '4 Regn': '2 Reg'}
BKS = sorted(set(BOOK) | set(SW) | {'2 Esdr'}, key=len, reverse=True)
BK_RE = '(' + '|'.join(re.escape(b) for b in BKS) + r')(?![a-z])'
RN = r'[ivxlc]+'

def keys(book, ch, v):
    if book == '2 Esdr': return [('LXX:Ἔσδρας_Βʹ', ch, v)]
    return lxx_keys(SW.get(book, book), ch, v)

def parse_ot(item):
    """'cf Ps lxxxviii (lxxxix) 28 [σ']' -> dict(book, tries=[(ch, v, how)], flags, printed)"""
    printed = item.strip(); flags = re.findall(r'\[([^\]]*)\]', printed)
    s = re.sub(r'\[[^\]]*\]', '', printed).strip()
    if s.startswith('cf '): flags = ['cf'] + flags; s = s[3:].strip()
    m = re.match(BK_RE + rf'\s+({RN})(?:\s*\(({RN})\))?\s*\.?\s*(.*)$', s)
    if not m: return dict(printed=printed, flags=flags + ['unparsed'], book=None, tries=[])
    book, ch, heb, rest = m.group(1), roman(m.group(2)), m.group(3), m.group(4).strip()
    tries = []
    if rest.startswith('tit'): return dict(printed=printed, flags=flags + ['title'], book=book, ch=ch, tries=[(ch, 1, 'the title (verse 1 in the Greek)')])
    if not rest: return dict(printed=printed, flags=flags + ['whole chapter'], book=book, ch=ch, tries=[])
    alt = re.search(rf'\((?:({RN})\.)?\s*(\d+)\)', rest)                 # "31 (34)", "3 (vii.28)", "1 (5) f."
    main = re.sub(r'\([^)]*\)', '', rest)
    vv = [int(x) for x in re.findall(r'\d+', main)]
    if re.search(r'\bff?\.', main) and vv: vv = vv + [vv[0] + 1]
    tries += [(ch, v, 'as printed') for v in vv]
    if alt:
        ach = roman(alt.group(1)) if alt.group(1) else ch
        tries += [(ach, int(alt.group(2)), 'Swete\'s bracketed alternative')]
    return dict(printed=printed, flags=flags, book=book, ch=ch, heb_ch=roman(heb) if heb else None, tries=tries)

def parse_rev(left):
    """'REV i.5a (ii.13, iii.14)' -> (ch, [verses], [(ch, v) parallels])"""
    s = left[4:].strip()
    par = re.search(r'\(([^)]*)\)', s); s0 = re.sub(r'\([^)]*\)', '', s).strip()
    m = re.match(rf'({RN})\.(.*)', s0); ch = roman(m.group(1)); rest = m.group(2)
    if '–' in rest:
        a, b = map(int, re.findall(r'\d+', rest)[:2]); vv = list(range(a, b + 1))
    else:
        vv = [int(x) for x in re.findall(r'\d+', rest)]
        if re.search(r'\bf\.', rest): vv = vv + [vv[-1] + 1]
    pars = []
    if par:
        pc = ch
        for seg in par.group(1).replace('cf', '').replace('cp', '').split(','):
            seg = seg.strip(); mm = re.match(rf'({RN})\.\s*(\d+)', seg)
            if mm: pc = roman(mm.group(1)); pars.append((pc, int(mm.group(2))))
            elif re.match(r'\d+', seg): pars.append((pc, int(re.match(r'\d+', seg).group(0))))
    return ch, vv, pars

WH, whx = wh_layer('REV')

rows = []
for line in open(HERE / 'Swete-1906-transcription.txt', encoding='utf-8'):
    if not line.startswith('REV '): continue
    note = line.split('#', 1)[1].strip() if '#' in line else ''
    left, ot, page = [x.strip() for x in line.split('#')[0].split('|')]
    rc, rvv, pars = parse_rev(left)
    items = [x for x in re.split(r';\s*(?![^\[]*\])', ot) if x.strip()]          # a ';' inside Swete's version bracket does not split
    # a bare "Dan i.12, 14" stays one item; a later item without a book takes the book before it
    lastbook = None
    for it in items:
        p = parse_ot(it if re.match(r'(cf )?' + BK_RE, it.strip()) or lastbook is None else (('cf ' if it.strip().startswith('cf ') else '') + lastbook + ' ' + it.strip().removeprefix('cf ')))
        lastbook = p['book'] or lastbook
        row = dict(source='Swete 1906, The Apocalypse of St John, §XIII table', page=page, rev_printed=left[4:], rev_verses=[f'{rc}:{v}' for v in rvv],
                   rev_parallels=[f'{c}:{v}' for c, v in pars], ot_printed=p['printed'], flags=p['flags'], transcribed_in='Swete-1906-transcription.txt')
        if note: row['note'] = note
        if not p['book']:
            row.update(status='unresolved (could not parse)'); rows.append(row); continue
        if BOOK.get(SW.get(p['book'], p['book']), 'x') is None and p['book'] != '2 Esdr':
            row.update(status='unresolved: book not in the Swete seat'); rows.append(row); continue
        if not p['tries']:
            row.update(status='a whole chapter or a title Swete gives without a verse: kept as printed, not checked verse by verse'); rows.append(row); continue
        def search(shifts, need):
            b = None
            for (lc, lv, how) in p['tries']:
                for dv in shifts:
                    for key in keys(p['book'], lc, lv + dv):
                        if key not in units: continue
                        for v in rvv:
                            nk = ('NT:RE', rc, v)
                            if nk not in units: continue
                            sc, sh = score(units[nk], units[key])
                            if len(sh) < need: continue
                            if b is None or sc > b[0]: b = (sc, sh, key, v, how if dv == 0 else f'{how}, verse {dv:+d} (versification)')
            return b
        best = search((0,), 1)
        if best is None and p['book'] == 'Ps': best = search((1, 2), 1)
        if best is None: best = search((1, -1), 3)
        rev_how = 'printed'
        # Swete's Revelation verse misnumbered by one ("xxii. 13" for xxii.12): only where the page was rechecked and the transcription
        # note records it; shared wording then confirms the verse. (Wording alone is not enough: the seat's 2 Esdr xviii is cut badly,
        # and a merged unit there shares words with the wrong Revelation verse.)
        if best is None and 'stand at' in note:
            rv0 = rvv; rvv = [v + d for v in rv0 for d in (-1, 1)]
            best = search((0,), 2)
            if best is not None: rev_how = f'Swete prints {rc}:{rv0[0]}; the words stand at {rc}:{best[3]}'
            rvv = rv0
        if best is None: best = search((0,), 0)
        if best is None:
            other = [f for f in p['flags'] if re.search(r"θ'|α'|σ'|M\.T\.|Heb", f)]
            row.update(status=('unresolved: absent from the Septuagint; Swete quotes ' + ', '.join(other) + ' here; locus kept as printed') if other
                       else 'unresolved: missing from the Swete seat (a seat defect, or a verse the Greek lacks; to be checked on the seat page); locus kept as printed')
            rows.append(row); continue
        sc, sh, key, v, how = best
        rel, wh = wh_relation(whx, rc, sorted(set(rvv) | {v}), pars, key)
        row.update(rev_resolved=f'{rc}:{v}', rev_how=rev_how, lxx=f'{key[0][4:]} {key[1]}:{key[2]}', lxx_how=how, shared=sh[:8], score=sc,
                   status=('verified: shared wording' if len(sh) >= 2 else ('partly verified: one shared word' if sh else 'not verified: no shared word (allusion by idea, or a version other than the LXX)')),
                   wh=rel, wh_row=wh)
        rows.append(row)

# ---- WH rows Swete's table does not carry (he calls it "not exhaustive")
wh_only = wh_only(WH, rows)
json.dump(dict(rows=rows, wh_only=wh_only), open(HERE / 'map-Swete1906.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'Swete rows;', dict(collections.Counter(r['status'] for r in rows)))
print('against WH:', dict(collections.Counter(r.get('wh', '-') for r in rows)))
print('main loci only:', dict(collections.Counter(r.get('wh', '-') for r in rows if 'cf' not in r['flags'])))
print('WH Revelation rows Swete does not carry:', len(wh_only), 'of', len(WH))
