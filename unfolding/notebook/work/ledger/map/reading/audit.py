"""Audit the readers' rows before they enter the map (layer: our own reading, 2026-12-05).
For every row of every reader-*.tsv:
  - the NT words must stand verbatim in the NT verse cited (Nestle 1904, MACULA), whitespace and final punctuation aside;
  - the Septuagint words must stand verbatim in the seat at the reference cited (Swete, lxx-swete);
  - the row must not repeat a received row (same NT verse, same Septuagint book and chapter);
  - the shared roots are computed (map_common.score), so that "verbal" rows can be told from "figure" rows by count, not by claim.
A row that fails a check is kept in the output with the failure named; nothing is dropped silently."""
import sys, re, csv, json, glob, pathlib, collections, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent))
import lxx as T
from map_common import units, score
def norm(s): return re.sub(r'[\s·.,;:·⸀⸂⸃]+', ' ', unicodedata.normalize('NFC', s)).strip()
def plain(s): return T.plain(norm(s)).replace('ʼ', "'").replace('’', "'")
NT = {f'{b} {c}:{v}': ''.join(w) for (b, c, v), w in T.nt_text().items()}
LX = {ref: t for ref, t, _ in T.LXX}
SEATNT = {'GAL': 'NT:GA', 'REV': 'NT:RE'}
def frag_in(frag, text):
    """every fragment of the quotation (split at '…' or '...') stands in the text, in order, accents and punctuation aside"""
    t = plain(text); pos = 0
    for part in re.split(r'\s*(?:…|\.\.\.)\s*', frag):
        p = plain(part)
        if not p: continue
        i = t.find(p, pos)
        if i < 0: return False
        pos = i + len(p)
    return True
rows = []
for fn in sorted(glob.glob(str(HERE / 'reader-*.tsv'))):
    for r in csv.DictReader(open(fn, encoding='utf-8'), delimiter='\t'):
        if not r.get('nt'): continue
        r = {k: (v or '').strip() for k, v in r.items()}; r['reader'] = pathlib.Path(fn).name
        fails = []
        ntv = NT.get(r['nt'])
        if ntv is None: fails.append('NT verse not found')
        elif not frag_in(r['nt_words'], ntv): fails.append('NT words not in the verse')
        lv = LX.get(r['lxx'])
        if lv is None: fails.append('Septuagint reference not in the seat')
        elif not frag_in(r['lxx_words'], lv):
            nxt = re.sub(r'(\d+)$', lambda m: str(int(m.group(1)) + 1), r['lxx'])          # a quotation the seat prints across two verses
            if LX.get(nxt) and frag_in(r['lxx_words'], lv + ' ' + LX[nxt]): r['spans'] = f"runs into {nxt}"
            else: fails.append('Septuagint words not at that reference')
        b, cv = (r['lxx'].rsplit(' ', 1) + [''])[:2]
        bk, ncv = r['nt'].split(' ');
        try:
            c, v = map(int, ncv.split(':')); lc, lv_ = map(int, cv.split(':'))
        except ValueError:
            # the seat's own non-numeric references (Greek Esther's prologue, Daniel OG 4:14a): quotes are checked; the duplicate check is by book
            dup = [h for h in T.had(bk, ncv) if h[2] and h[2].rsplit(' ', 1)[0].split('_')[0] == b.split('_')[0] and h[2].rsplit(' ', 1)[1].split(':')[0] == cv.split(':')[0]]
            if dup: fails.append('already received: ' + ', '.join(sorted({d[0] for d in dup})))
            r['ref_note'] = "the seat's own reference, outside chapter:verse numbering"; r['fails'] = fails; rows.append(r); continue
        dup = [h for h in T.had(bk, f'{c}:{v}') if h[2] and h[2].rsplit(' ', 1)[0].split('_')[0] == b.split('_')[0] and h[2].rsplit(' ', 1)[1].split(':')[0] == str(lc)]
        if dup: fails.append('already received: ' + ', '.join(sorted({d[0] for d in dup})))
        nk, lk = (SEATNT[bk], c, v), ('LXX:' + b.replace(' ', '_'), lc, lv_)
        if nk in units and lk in units:
            sc, sh = score(units[nk], units[lk]); r['shared'] = ' '.join(sh[:6]); r['score'] = sc; r['n_shared'] = len(sh)
        r['fails'] = fails; rows.append(r)
ok = [r for r in rows if not r['fails']]
json.dump(rows, open(HERE / 'audit.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'rows;', len(ok), 'pass;', dict(collections.Counter(f.split(':')[0] for r in rows for f in r['fails'])))
print('by reader:', dict(collections.Counter(r['reader'] for r in rows)), 'pass by reader:', dict(collections.Counter(r['reader'] for r in ok)))
print('passing, by kind:', dict(collections.Counter(r.get('kind') for r in ok)), 'by confidence:', dict(collections.Counter(r.get('confidence') for r in ok)))
