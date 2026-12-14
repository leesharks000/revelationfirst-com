"""Check that every word of every module is drawn, once per front it belongs to."""
import json, collections, typeset as T
A = json.load(open('arrangement.json')); A['colophon'] = json.load(open('colophon.json'))
G, F, st = T.build(A)
mods = {k: json.load(open(f'modules/{k}.json')) for k in
        [b for side in A['fronts'].values() for g in side for b in g.get('books', [])] + ['revelation'] + A['middle']['inset'].get('books', [A['middle']['inset'].get('book')])}
def words_in(ops, acc):
    for op in ops:
        if op[0] == 'w': acc.append(op[1])
        elif op[0] == 'mirror': words_in(op[2], acc)
        elif op[0] == 'group': words_in(op[1], acc)
def expected(m):
    return [r['t'] for b in m['blocks'] for r in b['runs']]
ok = True
for side in ('west', 'east'):
    drawn = []
    for p in F[side]: words_in(p['ops'], drawn)
    c = collections.Counter(drawn)
    need = collections.Counter()
    need.update(expected(mods['revelation']))
    for ib in A['middle']['inset'].get('books', [A['middle']['inset'].get('book')]): need.update(expected(mods[ib]))
    for g in A['fronts'][side]:
        for b in g.get('books', []): need.update(expected(mods[b]))
    missing = need - c
    print(side, 'words expected', sum(need.values()), 'missing', sum(missing.values()), list(missing.items())[:5])
    ok &= not missing
print('ALL WORDS PRESENT' if ok else 'MISSING WORDS')
