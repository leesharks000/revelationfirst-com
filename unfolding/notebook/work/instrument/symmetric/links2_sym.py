#!/usr/bin/env python3
"""links2 v0.3.1, run every book against every book (the Open Relations Instrument's measurement engine, made symmetric).

Why: links2 scores each New Testament verse against Revelation's 405 only, so it cannot say whether Revelation's contact with
the other books differs from theirs with one another (Lee, 2026-12-14 15:25 and 15:34). This runs the same engine with each
of the 27 books in turn as the column set.

What is kept unchanged from links2 (imported, not copied): features, the twelve kinds, rarity (ln N/df over the whole NT),
the kind weights w_k fitted in the Revelation run, the per-kind normalizers of the Revelation run (a typical Revelation link
of each kind = 1, so a link's size means the same in every column set), and the scale (median positive direct score of the
Revelation run). Context terms are left out: only the direct score D, which links2 keeps "for every pair, whatever S does".

SEALED, rule 1 (v0.3.1, before any symmetric score was looked at): tau = the smallest D/scale among the calibration relations
  ranked in the top ten. Result: every book in contact with every other; the rule does not discriminate (links2_sym_v031*).
SEALED, rule 2 (v0.4, 16:20, before the v0.4 symmetric run): tau = the MEDIAN D/scale of the calibration relations that links2
  v0.4 ranks in its top ten against Revelation (READING-SEVEN.md; CALIBRATION.txt): a link as strong as a typical relation
  confirmed by reading. Two books are in contact if at least one verse pair, one
  in each, has D/scale >= tau. Reported for every pair: the number of verse pairs at or above tau, and the largest D/scale.
  The prediction (Lee, 15:25): Revelation in contact with all 26; the other books, length for length, with fewer.
   python3 links2_sym.py <out.json>"""
import sys, json, math, collections, time
sys.path.insert(0, '/home/claude/repos/revelationfirst-com/unfolding/notebook/work/instrument')
import numpy as np, scipy.sparse as sp
import links2 as L

KINDS = L.KINDS
NT, N, ix = L.NT, L.N, L.ix
raw = L.raw   # v0.4: the engine itself now takes any column set

if __name__ == '__main__':
    t0 = time.time()
    norm = L.NORM
    rev = raw(L.RV); assert np.allclose(sum(L.w[k] * rev[k] / norm[k] for k in KINDS), L.D), 'raw(RV) does not reproduce the engine'; del rev
    # tau, sealed: smallest D/scale among calibration relations ranked in the top ten against Revelation
    cal = [l.split('\t') for l in open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'CALIBRATION.txt'), encoding='utf-8') if l.strip() and not l.startswith('#')]
    vals = []
    for b, x, y, lab in cal:
        a, r = (b, x), ('REV', y)
        if L.rank(L.D, a, r) <= 10: vals.append((float(L.D[ix[a], L.jx[r]] / L.scale), f'{b} {x} / Rev {y} ({lab.strip()})'))
    vals.sort(); tau = float(np.median([v for v, _ in vals])); tau_from = 'median of ' + str(len(vals)) + ' calibrations ranked top ten'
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
