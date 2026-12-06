"""PREF-01 (exploratory, not sealed): does any book prefer Revelation? For every verse of every NT book: its best match in
Revelation and its best match in each of three reference books of like size (Hebrews, Romans, 1 Corinthians; a book is
never its own reference), on two measures: (W) summed idf of shared rare lemmas, df <= 300, proper names excluded;
(D) Jaccard of Louw–Nida domains among content words NOT shared (meaning beyond shared words).
Revelation preference of a book = mean over its verses of [best vs Revelation − mean best vs references]."""
import sys; sys.argv = [sys.argv[0]]
import math, statistics, json, collections
import sig01 as S, cfg as C
N = len(C.order)
W = {}; D = {}
for k in C.order:
    T = [t for t in S.TOK[k] if t['cls'] in S.CONTENT and t['typ'] != 'proper']
    W[k] = {t['lem']: math.log(N / S.DF[t['lem']]) for t in T if S.DF[t['lem']] <= 300}
    D[k] = [(t['lem'], t['dom']) for t in T]
def lems(k): return {l for l, _ in D[k]}
def score(kx, ky):
    w = sum(v for l, v in W[kx].items() if l in W[ky])
    sh = lems(kx) & lems(ky)
    da = set().union(*[d for l, d in D[kx] if l not in sh]) if D[kx] else set()
    db = set().union(*[d for l, d in D[ky] if l not in sh]) if D[ky] else set()
    return w, (len(da & db) / len(da | db) if da | db else 0.0)
REFS = ['HEB', 'RO', '1CO']; ALT = {'HEB': 'JOH', 'RO': 'JOH', '1CO': 'JOH'}
def best(kx, book):
    bw = bd = 0.0
    for ky in C.books[book]:
        w, d = score(kx, ky)
        if w > bw: bw = w
        if d > bd: bd = d
    return bw, bd
out = {}
for X in C.books:
    if X == 'RE': continue
    refs = [r if r != X else ALT[r] for r in REFS]
    pw = []; pd = []
    V = C.books[X][::max(1, len(C.books[X]) // 250)]          # at most ~250 verses per book, evenly spaced
    for kx in V:
        rw, rd = best(kx, 'RE')
        bb = [best(kx, r) for r in refs]
        pw.append(rw - statistics.mean(b[0] for b in bb)); pd.append(rd - statistics.mean(b[1] for b in bb))
    out[X] = dict(n=len(V), word=round(statistics.mean(pw), 3), meaning=round(statistics.mean(pd), 4))
    print(X, out[X], flush=True)
json.dump(out, open('pref01.json', 'w'), indent=1)
for m in ('word', 'meaning'):
    print(m, 'ranked:', [(b, out[b][m]) for b in sorted(out, key=lambda b: -out[b][m])])
