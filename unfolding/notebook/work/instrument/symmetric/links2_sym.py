#!/usr/bin/env python3
"""links2 v0.3.1, run every book against every book (the Open Relations Instrument's measurement engine, made symmetric).

Why: links2 scores each New Testament verse against Revelation's 405 only, so it cannot say whether Revelation's contact with
the other books differs from theirs with one another (Lee, 2026-12-14 15:25 and 15:34). This runs the same engine with each
of the 27 books in turn as the column set.

What is kept unchanged from links2 (imported, not copied): features, the twelve kinds, rarity (ln N/df over the whole NT),
the kind weights w_k fitted in the Revelation run, the per-kind normalizers of the Revelation run (a typical Revelation link
of each kind = 1, so a link's size means the same in every column set), and the scale (median positive direct score of the
Revelation run). Context terms are left out: only the direct score D, which links2 keeps "for every pair, whatever S does".

SEALED before the run (14 December 2026, before any symmetric score was looked at):
  contact threshold tau = the smallest D/scale among the calibration relations that links2 ranks in its top ten against
  Revelation (READING-SEVEN.md; the rank list in CALIBRATION.txt). Two books are in contact if at least one verse pair, one
  in each, has D/scale >= tau. Reported for every pair: the number of verse pairs at or above tau, and the largest D/scale.
  The prediction (Lee, 15:25): Revelation in contact with all 26; the other books, length for length, with fewer.
   python3 links2_sym.py <out.json>"""
import sys, json, math, collections, time
sys.path.insert(0, '/home/claude/repos/revelationfirst-com/unfolding/notebook/work/instrument')
import numpy as np, scipy.sparse as sp
import links2 as L

KINDS = L.KINDS
NT, N, ix = L.NT, L.N, L.ix

def raw(cols):
    """Unnormalized direct evidence of each kind, every NT verse (rows) against the verse keys in cols (columns)."""
    jc = {k: j for j, k in enumerate(cols)}; out = {}
    for kind in ('LEMMA', 'ROOT', 'FIELD', 'PAIR'):
        df = collections.Counter(f for k in NT for f in L.lex[kind].get(k, ()))
        fid = {f: i for i, f in enumerate(df)}; idf = np.array([math.log(N / df[f]) for f in fid])
        A = L.sparse([(i, L.lex[kind].get(k, ())) for i, k in enumerate(NT)], fid); Bm = A[[ix[k] for k in cols]]
        out[kind] = (A @ sp.diags(idf) @ Bm.T).toarray()
        if kind == 'ROOT':
            oi, oj = [], []
            for a, ps in L.PART.items():
                for b in ps:
                    if a in fid and b in fid: oi.append(fid[a]); oj.append(fid[b])
            O = sp.csr_matrix((np.ones(len(oi)), (oi, oj)), shape=(len(fid), len(fid)))
            out['OPP'] = (A @ sp.diags(idf) @ O @ Bm.T).toarray()
    for kind in ('F_SAME', 'F_NEGATE', 'F_EXCHANGE', 'F_VOICE', 'F_OPPOSE'):
        fa = [(i, L.frame_keys(k, kind, 'A')) for i, k in enumerate(NT)]
        fb = [(j, L.frame_keys(k, kind, 'B')) for j, k in enumerate(cols)]
        allf = {f for _, fs in fa for f in fs} | {f for _, fs in fb for f in fs}
        fid = {f: i for i, f in enumerate(allf)}
        wv = np.array([math.log(N / max(1, L.fdf[tuple(sorted((f[0], f[2])))])) for f in fid])
        out[kind] = (L.sparse(fa, fid) @ sp.diags(wv) @ L.sparse(fb, fid).T).toarray()
    out['SPAN'] = (L._mm([(i, L.XP.get(k, set())) for i, k in enumerate(NT)], [(j, L.lex['PAIR'].get(k, set()) | L.XP.get(k, set())) for j, k in enumerate(cols)], L.pidf)
                   + L._mm([(i, L.lex['PAIR'].get(k, set())) for i, k in enumerate(NT)], [(j, L.XP.get(k, set())) for j, k in enumerate(cols)], L.pidf))
    out['RECIP'] = L._mm([(i, {v for v, _ in L.RECIP.get(k, ())}) for i, k in enumerate(NT)], [(j, {v for v, _ in L.RECIP.get(k, ())}) for j, k in enumerate(cols)],
                         lambda v: math.log(N / max(1, L.vdf[v])))
    for kind in KINDS:
        for k in cols: out[kind][ix[k], jc[k]] = 0
    return out

if __name__ == '__main__':
    t0 = time.time()
    rev = raw(L.RV)
    norm = {k: float(rev[k][rev[k] > 0].mean()) for k in KINDS}
    D_rev = sum(L.w[k] * rev[k] / norm[k] for k in KINDS)
    assert np.allclose(D_rev, L.D), 'the symmetric engine does not reproduce links2 on Revelation'
    del rev, D_rev
    # tau, sealed: smallest D/scale among calibration relations ranked in the top ten against Revelation
    cal = [l.split('\t') for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'CALIBRATION.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    vals = []
    for b, x, y, lab in cal:
        a, r = (b, x), ('REV', y)
        if L.rank(L.D, a, r) <= 10: vals.append((float(L.D[ix[a], L.jx[r]] / L.scale), f'{b} {x} / Rev {y} ({lab})'))
    tau, tau_from = min(vals)
    print(f'tau = {tau:.3f} from {tau_from}; {len(vals)} calibrations in the top ten')
    books = L.ORDER; bk = np.array([books.index(k[0]) for k in NT])
    pairs, peak = {}, {}
    for T in books:
        cols = [k for k in NT if k[0] == T]
        R_ = raw(cols); D = sum(L.w[k] * R_[k] / norm[k] for k in KINDS) / L.scale; del R_
        for A in books:
            if A == T: continue
            sub = D[bk == books.index(A)]
            pairs[f'{A}|{T}'] = int((sub >= tau).sum()); peak[f'{A}|{T}'] = round(float(sub.max()), 3)
        print(T, len(cols), 'columns', round(time.time() - t0), 's', flush=True)
    json.dump({'engine': L.VERSION, 'rule': __doc__, 'tau': tau, 'tau_from': tau_from, 'calibrations_top10': vals,
               'verses': {b: int((bk == books.index(b)).sum()) for b in books}, 'pairs_at_or_above_tau': pairs, 'peak': peak},
              open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
