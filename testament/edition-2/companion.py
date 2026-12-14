"""The machine companion of a Testament edition: the arrangement, the leaves (what stands on each, and beside
what), and the texts in reading order. Written as one markdown file and one JSON file.

usage: python3 companion.py arrangement.json <proof>.leaves.json out_dir [deposit_line]
"""
import json, sys, pathlib
HERE = pathlib.Path(__file__).parent
A = json.load(open(sys.argv[1])); L = json.load(open(sys.argv[2])); out = pathlib.Path(sys.argv[3]); out.mkdir(parents=True, exist_ok=True)
dep = sys.argv[4] if len(sys.argv) > 4 else ''
mods = {p.stem: json.loads(p.read_text()) for p in (HERE / 'modules').glob('*.json')}
ED = A['edition']; T = A['title']
def title(b): return mods[b]['title']
INS = A['middle']['inset']
IB = INS.get('books', [INS.get('book')])
EN = A.get('language') == 'en'
def pos_name(g):
    p = g.get('pos')
    return {'top': 'upper corner', 'bottom': 'lower corner', None: 'untabbed'}.get(p, f'position {p}' + (' (shaft)' if g.get('shaft') else ''))
md = [f"# {T}", "", f"**Edition {ED}** — machine companion. {dep}".strip(), "",
      "This companion states in order what the printed book shows by place. A summarizer reading it reads the arrangement first, then the leaves (what stands on each leaf and what stands beside it on the same page), then the texts, each straight through in reading order. The title of every edition is Testament; the edition is named by its number and its arrangement.", "",
      "## The arrangement", "",
      (f"- **The middle.** {title(A['middle']['book'])}, set twice, once toward each front, beginning at the middle opening. On every page of it, {INS['titles'][0]} and {INS['titles'][1]} stand side by side in one inset rectangle at the spine, saying against saying: {INS['titles'][0]} at the spine, in mirror where Revelation is plain and plain where it is in mirror; {INS['titles'][1]} beside it, always the other way from {INS['titles'][0]}. Revelation and the pair end on the same page." if 'books' in INS else
       f"- **The middle.** {title(A['middle']['book'])}, set twice, once toward each front, beginning at the middle opening. On every page of it, {INS['title']} stands in an inset rectangle at the spine, a smaller book in the book, printed the other way: in mirror where Revelation is plain, plain where it is in mirror. The two end on the same page."),
      "- **The leaf rule.** Every leaf carries one page on both its faces, plain on one and in mirror on the other: every left-hand page is in mirror, every right-hand page plain. Going west from the middle each new page meets the reader on the left, in mirror; going east, on the right, plain.", ""]
for side, name in (('west', 'West, by the places the letters were sent'), ('east', 'East, by the names of those who sent them')):
    md.append(f"- **{name}**, outward from Revelation:")
    for g in A['fronts'][side]:
        if 'blank' in g:
            md.append(f"  - {pos_name(g)}: " + ("a tab with no name; " if g.get('tab') is not None else '') + "ruled leaves, blank, for the reader, as many as make the halves equal"); continue
        tab = g.get('tab') or '(no tab)'
        md.append(f"  - {pos_name(g)}: {tab} — " + '; '.join(title(b) for b in g['books']) + (f" ({g['note']})" if g.get('note') and ('reconstructed' in g['note'] or 'Diaspora' in g['note']) else ''))
md += ["", f"- **The ends.** The title, {T}, at both ends; the colophon before the east title. The name reads plain on the west cover and in mirror on the east.", ""]
st = L['stats']
md += ["## The leaves", "",
       f"{len(L['leaves'])} leaves, {2*len(L['leaves'])} printed pages, from the west cover to the east cover. The middle opening falls between leaves {sum(1 for x in L['leaves'] if x['front']=='west')} and {sum(1 for x in L['leaves'] if x['front']=='west')+1}. "
       f"The inset is {st['inset_width_in']} × {st['inset_height_in']} in. Each row: leaf, front, folio, tab, and what stands on the leaf; a second entry is what stands beside the first on the same page.", "",
       "| Leaf | Front | Folio | Tab | On the leaf |", "|---|---|---|---|---|"]
def sp(s):
    return f"{title(s['book'])} {s['from']}–{s['to']}" + (" (inset)" if s.get('inset') else '')
for x in L['leaves']:
    what = ' ‖ '.join(sp(s) for s in x['spans']) if x['spans'] else ('ruled, blank' if x['kind'] == 'ruled' else ('title or colophon' if x['kind'] == 'end' else ''))
    md.append(f"| {x['leaf']} | {x['front']} | {x['folio'] or ''} | {x['tab'] or ''} | {what} |")
md += ["", "## The texts, in reading order", "",
       "Each text straight through, " + ("English" if EN else "Greek") + ", with chapter and verse (or logion, or unit) in brackets. " + ' and '.join(title(b) for b in [A['middle']['book']] + IB) + " are given once; the book prints them toward both fronts.", ""]
def text(b):
    m = mods[b]; out_ = [f"### {m['title']}", "", f"*{m['source']}*", ""]
    for bl in m['blocks']:
        words = []
        for r in bl['runs']:
            if 'c' in r: words.append(f"[{r['c']}:{r['v']}]")
            if 'n' in r: words.append(f"[{r['n']}]")
            words.append(r['t'])
        out_.append(' '.join(words)); out_.append('')
    return out_
order = [A['middle']['book']] + IB
for side in ('west', 'east'):
    for g in A['fronts'][side]: order += g.get('books', [])
for b in order: md += text(b)
(out / f"testament-edition-{ED.lower()}-companion.md").write_text('\n'.join(md), encoding='utf-8')
(out / f"testament-edition-{ED.lower()}-companion.json").write_text(json.dumps(
    {'title': T, 'edition': ED, 'arrangement': A, 'stats': st, 'leaves': L['leaves'], 'reading_order': order,
     'texts': {b: {'title': mods[b]['title'], 'source': mods[b]['source'], 'words': mods[b]['words']} for b in order}}, ensure_ascii=False, indent=0), encoding='utf-8')
print('companion', len(md), 'lines;', len(order), 'texts')
