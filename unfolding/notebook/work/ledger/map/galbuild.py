"""Layer: Burton 1920 and Lightfoot 1890 on the text of Galatians' formal quotations.
Reads Galatians-commentators-transcription.txt; resolves each Old Testament locus in Swete's Septuagint (the seat) against the Galatians
verse by the rules of the other layers (map_common), sets each row against WH (the shared rule) and against the programme's own
Galatians–Septuagint rows (relations.jsonl), and lines the two commentators up quotation by quotation. The layer's own field is the
commentator's judgement on the text; the shared-wording check is reported beside it and does not decide it."""
import sys, re, json, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from map_common import units, score, lxx_keys, wh_layer, wh_relation

EN = {'Gen': 'Gen', 'Ex': 'Ex', 'Lev': 'Lev', 'Deut': 'Deut', 'Is': 'Is', 'Hab': 'Hab', 'Ps': 'Ps'}
def parse_ot(item):
    m = re.match(r'(Gen|Ex|Lev|Deut|Is|Hab|Ps)\s+(\d+)\s*(?:\((\d+)\))?:(\d+)', item.strip())
    return m.group(1), int(m.group(2)), (int(m.group(3)) if m.group(3) else None), int(m.group(4))

# the programme's Galatians–Septuagint rows (layer 4), as (book, chapter, verse) with the Galatians verse
PROG = []
for l in open(HERE.parent / 'relations.jsonl', encoding='utf-8'):
    x = json.loads(l)
    if 'Galatians' not in x['texts']: continue
    for t in x['texts']:
        if not t.startswith('LXX'): continue
        book = None
        for m in re.finditer(r'(Γένεσις|Ἔξοδος|Λευϊτικόν|Δευτερονόμιον|Ἠσαΐας|Ἀμβακούμ|Ψαλμοί|Gen|Gn|Exod|Ex|Lev|Deut|Dt|Isa|Is|Hab|Ps)?\w*\.?\s*(\d+):(\d+)', x['loci'].get(t) or ''):
            if m.group(1): book = m.group(1)                          # "Gen 15:6, 12:3": a bare chapter:verse keeps the book before it
            if not book: continue
            b = {'Γένεσις': 'Gen', 'Ἔξοδος': 'Ex', 'Λευϊτικόν': 'Lev', 'Δευτερονόμιον': 'Deut', 'Ἠσαΐας': 'Is', 'Ἀμβακούμ': 'Hab', 'Ψαλμοί': 'Ps',
                 'Gn': 'Gen', 'Exod': 'Ex', 'Dt': 'Deut', 'Isa': 'Is'}.get(book, book)
            PROG.append((x['loci'].get('Galatians') or '', b, int(m.group(2)), int(m.group(3)), x['record']))

WH, whx = wh_layer('GAL')
rows = []
for line in open(HERE / 'Galatians-commentators-transcription.txt', encoding='utf-8'):
    if not re.match(r'(BURTON|LIGHTFOOT) \|', line): continue
    src, gal, ot, pages, judg, words = [x.strip() for x in line.split('|', 5)]
    gc, gv = map(int, gal.split()[1].split(':'))
    for it in [x for x in ot.split(';') if x.strip()]:
        b, ch, heb, v = parse_ot(it)
        tries = [(ch, v)] + ([(ch, v + d) for d in (1, 2)] if b == 'Ps' else [])
        best = None
        for (lc, lv) in tries:
            for key in lxx_keys(b, lc, lv):
                if key in units and ('NT:GA', gc, gv) in units:
                    sc, sh = score(units[('NT:GA', gc, gv)], units[key])
                    if best is None or sc > best[0]: best = (sc, sh, key)
        row = dict(source={'BURTON': 'Burton 1920, ICC Galatians', 'LIGHTFOOT': 'Lightfoot 1890, Galatians (10th ed.)'}[src], gal=f'{gc}:{gv}',
                   ot_printed=it.strip(), pages=pages, judgement=judg, words=words, transcribed_in='Galatians-commentators-transcription.txt')
        if best is None:
            row.update(status='unresolved: missing from the Swete seat'); rows.append(row); continue
        sc, sh, key = best
        rel, wh = wh_relation(whx, gc, [gv], [], key, label='Gal')
        hit = [p for p in PROG if p[0].split(',')[0].split('–')[0].strip() == f'{gc}:{gv}' and p[1] == b and p[2] == key[1] and abs(p[3] - key[2]) <= 1]
        row.update(lxx=f'{key[0][4:]} {key[1]}:{key[2]}', shared=sh[:8], score=sc,
                   status=('verified: shared wording' if len(sh) >= 2 else ('partly verified: one shared word' if sh else 'not verified: no shared word')),
                   wh=rel, wh_row=wh, programme=('in the programme (' + ', '.join(sorted({p[4] for p in hit})) + ')' if hit else 'not in the programme'))
        rows.append(row)

# the two commentators, quotation by quotation
by = collections.defaultdict(dict)
for r in rows: by[(r['gal'], r['ot_printed'])][r['source'].split()[0]] = r['judgement']
pairs = [dict(gal=g, ot=o, burton=d.get('Burton', '—'), lightfoot=d.get('Lightfoot', '—'),
              agree=('agree' if d.get('Burton') == d.get('Lightfoot') else 'differ')) for (g, o), d in sorted(by.items(), key=lambda k: tuple(map(int, k[0][0].split(':'))))]
json.dump(dict(rows=rows, pairs=pairs), open(HERE / 'map-GalCommentators.json', 'w'), ensure_ascii=False, indent=1)
print(len(rows), 'rows;', dict(collections.Counter(r['status'] for r in rows)))
print('against WH:', dict(collections.Counter(r.get('wh', '-') for r in rows)), '| programme:', dict(collections.Counter(r.get('programme', '-')[:22] for r in rows)))
for p in pairs: print(p['gal'], p['ot'], '|', p['burton'], '|', p['lightfoot'])
