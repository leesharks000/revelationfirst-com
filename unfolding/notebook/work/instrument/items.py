"""A shared reader of MACULA Greek (Nestle 1904): root ids per verse, and opposition on root ids (custody 5.19bg; wording revised
5.19bj). It sits beside the lemma, not in place of it: nothing is excluded (Lee, 17:48). See INSTRUMENT-FLOOR.md.
Lee, 2026-12-09 17:37: "we keep saying and then developing instruments that go beyond basic lemma, but it doesn't carry
forward. and we already know that is a trash instrument. it is a next to useless instrument." 17:48: "its not that bade lemmas
should be excluded - its that i dont want to think were running a proper mapping and find out we could only see exact matches."

items(books=None, proper=False) -> {(book, 'c:v'): set of root ids}   ROOT2 (custody/root/root2.py): rel.py's ROOT, its
    second pass, compounds carrying each part's root. Verb and noun, adjective and adverb, privative and plain: one item.
opposed(a, b) -> bool   rel.py's OPP table (the families opposed by hand: first/last, rich/poor, watch/sleep, naked/clothed …)
    read onto root ids. XIII.1d: OPP tells a true pair from a false one (5.8 : 1); FIELD alone does not (1.3 : 1).
text(books) -> {(book, 'c:v'): Greek as printed}"""
import csv, collections, pathlib, sys
W = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(W / 'custody' / 'root')); import root2, rel
TSV = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv')
csv.field_size_limit(10**8)
_rows = None
NEGATORS = {'οὐ', 'μή', 'οὐδέ', 'μηδέ', 'οὐκέτι', 'μηκέτι', 'οὐδείς', 'μηδείς', 'οὔτε', 'μήτε', 'οὐχί'}
def _read():
    global _rows
    if _rows is None:
        _rows = list(csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'))
    return _rows
_rc = {}
def rids(lemma):
    if lemma not in _rc: _rc[lemma] = root2.rids(lemma)
    return _rc[lemma]
def items(books=None, proper=False):
    out = collections.defaultdict(set)
    for r in _read():
        bk, cv = r['ref'].split('!')[0].split()
        if books and bk not in books: continue
        if r['class'] not in ('noun', 'verb', 'adj', 'adv'): continue
        if r['type'] == 'proper' and not proper: continue
        if r['lemma'] in NEGATORS: continue   # polarity, not content: carried by relations.py's FRAME polarity
        out[(bk, cv)] |= rids(r['lemma'])
    return out
def text(books):
    out = collections.defaultdict(list)
    for r in _read():
        bk, cv = r['ref'].split('!')[0].split()
        if bk in books: out[(bk, cv)].append(r['text'] + (r['after'] or ''))
    return {k: ''.join(v).strip() for k, v in out.items()}
# OPP onto root ids: a root id is opposed to another when some lemma of each carries one side of an OPP pair in rel.FAM.
_side = collections.defaultdict(set)
for _l in rel.LEM:
    for _f in set(rel.FAM[_l]) | {rel.ST[_l], rel.ROOT[_l]}:
        for _k in rel.OPPS:   # exact, or the lemma's key extends an OPP key of five letters or more (περιβαλλ- on περιβαλ)
            if _f == _k or (len(_k) >= 5 and _f.startswith(_k)): _side[root2.R2[_l]].add(_k)
def opposed(a, b):
    return any(y in rel.OPPS[x] for x in _side.get(a, ()) for y in _side.get(b, ()))
if __name__ == '__main__':
    I = items({'1TH', 'REV'})
    print(len(I), 'verses;', sorted(I[('1TH', '1:9')])[:12])
    print('opposed γρηγορ/καθευδ:', opposed(root2.rids('γρηγορέω').pop(), root2.rids('καθεύδω').pop()),
          '| γυμν/περιβαλ:', opposed(root2.rids('γυμνός').pop(), root2.rids('περιβάλλω').pop()))
