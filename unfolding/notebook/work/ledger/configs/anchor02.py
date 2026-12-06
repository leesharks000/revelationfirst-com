"""ANCHOR-01 (sealed: SEAL-ANCHOR-02.md, sha256 72297ea3…; otherwise SEAL-ANCHOR-01): verbatim anchors as ordered content-root pairs between Galatians and Revelation, placed against each book's self-referential joints."""
import sys, io, contextlib, re, json, collections, pathlib, hashlib
from math import comb
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-ANCHOR-02.md').read_bytes()).hexdigest().startswith('72297ea3')
sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import cfg_multi as M
NT = {b[3:]: [(r, {(a, c) for a, c in zip(rs, rs[1:]) if a != c}) for r, rs in v] for b, v in M.books.items() if b.startswith('NT:')}
df = collections.Counter(r for v in NT.values() for _, rs in v for r in rs)
def cv(r): c, v = r.split(':'); return int(c), int(v)
def inj(book, ref):
    c, v = cv(ref)
    if book == 'GA': return (c == 1 and v <= 12) or (c == 6 and v >= 11)
    if book == 'RE': return (c == 1 and v <= 8) or (c == 22 and v >= 6)
def hyper_p(N, K, n, k):
    """P(X >= k): X ~ Hypergeom(N population, K joint verses, n draws)"""
    tot = comb(N, n); return sum(comb(K, x) * comb(N - K, n - x) for x in range(k, min(K, n) + 1)) / tot
def place(book, other):
    roots_b = set().union(*(rs for _, rs in NT[book])); roots_o = set().union(*(rs for _, rs in NT[other]))
    A = {r for r in roots_b & roots_o if df[r] <= 10}
    V = NT[book]; N = len(V); K = sum(inj(book, r) for r, _ in V)
    av = [(r, sorted(rs & A)) for r, rs in V if rs & A]; n = len(av); J = sum(inj(book, r) for r, _ in av)
    exp = n * K / N
    return dict(book=book, other=other, verses=N, joint_verses=K, anchor_roots=len(A), anchor_verses=n, in_joints=J,
                expected=round(exp, 2), enrichment=round(J / exp, 3) if exp else None, p=round(hyper_p(N, K, n, J), 5) if n else None,
                anchors_in_joints=[x for x in av if inj(book, x[0])], anchor_list=sorted(A))
out = {'GA': place('GA', 'RE'), 'RE': place('RE', 'GA')}
out['A1'] = out['GA']['p'] <= 0.05; out['A2'] = out['RE']['p'] <= 0.05
others = [b for b in NT if b not in ('GA', 'RE')]
ctrl = {b: place('GA', b) for b in others}
ens = sorted(c['enrichment'] for c in ctrl.values() if c['enrichment'] is not None); med = ens[len(ens) // 2]
out['A3'] = dict(rev=out['GA']['enrichment'], median_other=med, holds=out['GA']['enrichment'] > med,
                 rank=1 + sum(e > out['GA']['enrichment'] for e in ens), of=len(ens) + 1,
                 others={b: (c['anchor_verses'], c['in_joints'], c['enrichment'], c['p']) for b, c in ctrl.items()})
rctrl = {b: place('RE', b) for b in others}
out['RE_vs_others'] = {b: (c['anchor_verses'], c['in_joints'], c['enrichment'], c['p']) for b, c in rctrl.items()}
# beside: the programme's mapped pairs (paul/ord.json), placed the same way
try:
    ordj = json.load(open(HERE.parents[1] / 'paul' / 'ord.json'))
    out['mapped_note'] = 'ord.json read; structure: ' + (type(ordj).__name__)
except Exception as e:
    out['mapped_note'] = str(e)
for b in ('GA', 'RE'):
    o = out[b]; print(b, 'verses', o['verses'], 'joint', o['joint_verses'], 'anchor roots', o['anchor_roots'], 'anchor verses', o['anchor_verses'],
                      'in joints', o['in_joints'], 'expected', o['expected'], 'enrichment', o['enrichment'], 'p', o['p'])
    print('   in joints:', o['anchors_in_joints'])
print('A1', out['A1'], 'A2', out['A2']); print('A3', {k: v for k, v in out['A3'].items() if k != 'others'})
print('GA against others (anchor verses, in joints, enrichment, p):', sorted(out['A3']['others'].items(), key=lambda x: -(x[1][2] or 0))[:8])
print('RE against others:', sorted(out['RE_vs_others'].items(), key=lambda x: -(x[1][2] or 0))[:8])
json.dump(out, open(HERE / 'anchor02.json', 'w'), ensure_ascii=False, indent=1)
