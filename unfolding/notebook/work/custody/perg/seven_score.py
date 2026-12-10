"""SEVEN-01 (custody 5.19bv) — each of Paul's seven units transformed into each of the seven church letters; is there an organization?

Lee, 2026-12-09 21:28: "did models perform the same? if this works id like to use it more extensively, and that will burn thru
budget very quickly"; 21:31: "lets use sonnet, see if there are usable results among the organization of pauls epistles".
Sonnet was chosen on PERG-01's showing (5.19bu): the same Paul-Ignatius gap as haiku and opus, the order of the seven closest to
the other two (Spearman 0.98), the most honest accounting, the fewest tokens.

DESIGN. PERG-01 arm PA's card, one writer (Sonnet), Paul alone. Targets: the seven church letters (E-L1..7), place names masked.
Pergamum keeps PERG-01's hand cut (TARGET.txt) and its seven Sonnet jobs; the six others are cut by one rule (make_targets.py:
at verse boundaries, before Τάδε λέγει, after , · . ; and pieces under three words joined), and use CARD-TRANSFORM-N.md, the
same card with the clause count left open. Sources: the seven Pauline units (P-U1..7). Control: two Ignatian epistles fixed
now, P-I1 (Ephesians) and P-I4 (Romans), against every target. 49 Paul cells and 14 control cells; 42 + 12 new jobs.
  The conventional reading, first: Sonnet knows these texts; a claimed path is a modern construction, not a recovered one;
  Paul and Revelation share the churches' idiom, so Paul over Ignatius is expected whichever came first.

MEASURE PER CELL: PERG-01's audit unchanged. Each clause claimed from source refs is scored with RECOVER-01's instrument
(recover.py, sealed eabae3d) against its cited verses and set against 1,000 draws of as many verses from the same source
(seed 51); it passes above the 95th percentile. Cell value M[u,c] = share of the target's clauses passing. Also: validity of the
final text (below 0.95 is a breach, still scored), claimed share, imported share, steps.

ANALYSIS.
  A1 Paul against Ignatius: per church, mean of the seven Paul cells and of the two control cells; overall one-sided
     permutation over cells (10,000).
  A2 Main effects: row means (how far each unit reaches any church) with the units' verse counts (Spearman); column means
     (how reachable each church is).
  A3 Organization. Row and column effects add the same amount to every one-to-one assignment, so the best assignment of
     units to churches (Hungarian, on M) is decided by the interaction alone. Statistic: its total. Null: each row's seven
     values permuted independently (row effects kept, organization broken), 10,000 times; p = share at or above. p < 0.05 =
     an organization beyond the main effects.
  A4 Specificity: the residual R = M - row mean - column mean + grand mean; for each church the unit with the highest R, for
     each unit the church with the highest R; mutual best pairs.
  A5 Stability: the target's clauses resampled with replacement within every cell (1,000 times, seed 52), the best
     assignment recomputed; how often each pair appears in it.
  A6 Against the candidates: the best assignment and the mutual pairs set against the working assignment (5.19bf), the
     Muratorian, Victorinus and Tertullian lists as BLIND-01 set them, BLIND-01's compression modal, and PERG-01 (Rome first
     for Pergamum); agreements reported (one is expected by chance).
  Single writer: no writer-agreement test here; A5 is the substitute.
Output: seven-results.json. Missing or malformed files are recorded and left out; nothing stops the scoring.
"""
import sys, pathlib, json, re, math, collections, difflib, hashlib, itertools
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.stats import spearmanr
H = pathlib.Path(__file__).resolve().parent; B = H.parent / 'blind'
_src = open(B / 'recover.py', encoding='utf-8').read(); _g = {'__file__': str(B / 'recover.py'), '__name__': 'recover_defs'}
exec(compile(_src[:_src.index('res = {')], str(B / 'recover.py'), 'exec'), _g)   # recover.py's definitions, unchanged
_g['PK'] = H / 'packets'
feats_of, xpairs, scores, KINDS, read_packet, norm, TOK = (_g[k] for k in ('feats_of', 'xpairs', 'scores', 'KINDS', 'read_packet', 'norm', 'TOK'))
rng = np.random.default_rng(51); rng2 = np.random.default_rng(52); PK = H / 'packets'
UNITS = ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome']
CH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
CTRL = ['P-I1', 'P-I4']
def toks(t): return [norm(x) for x in TOK.findall(t.replace('’', ' ').replace("'", ' '))]
def target(c):
    f = PK / ('TARGET.txt' if c == 'Pergamum' else f'TARGET-{c}.txt')
    T = [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8') if '\t' in l]
    F = [feats_of(t) for _, t in T]
    for x, y in zip(F, xpairs(F)): x['XP'] = y
    return T, F
def outfile(c, job): return H / 'out' / 'PA' / 'sonnet' / f'{job}.json' if c == 'Pergamum' else H / 'out' / 'S7' / 'sonnet' / c / f'{job}.json'
SRC = {}
def source(job):
    if job not in SRC:
        rows = read_packet(f'{job}.txt'); fs = [feats_of(t) for _, t in rows]
        for x, y in zip(fs, xpairs(fs)): x['XP'] = y
        SRC[job] = ([r for r, _ in rows], fs)
    return SRC[job]
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': [], 'cells': {}}
cellvec = {}
for c in CH:
    T, TF = target(c); TT = toks(' '.join(t for _, t in T)); ids = [i for i, _ in T]
    for job in [f'P-U{i}' for i in range(1, 8)] + CTRL:
        f = outfile(c, job)
        if not f.exists(): res['breaches'].append(f'{c}/{job}: no output'); continue
        try:
            d = json.load(open(f, encoding='utf-8')); acc = {a['clause']: a for a in d['accounting']}
            m = difflib.SequenceMatcher(None, TT, toks(d['steps'][-1]['text']), autojunk=False)
            val = sum(b.size for b in m.get_matching_blocks()) / len(TT)
            if val < 0.95: res['breaches'].append(f'{c}/{job}: final text matches the target at {val:.3f}')
            refs, fs = source(job); ri = {r: i for i, r in enumerate(refs)}; Bk = scores(TF, fs); S = sum(Bk[k] for k in KINDS)
            passed, origin = [], []
            for ci, tid in enumerate(ids):
                a = acc.get(tid); o = a.get('origin', 'missing') if a else 'missing'; origin.append(o); ok = False
                if a is None: res['breaches'].append(f'{c}/{job}: no accounting for {tid}')
                elif o == 'source':
                    cols = [ri[r] for r in (a.get('source_refs') or []) if r in ri]
                    if cols:
                        obs = S[ci, cols].max(); null = [S[ci, rng.choice(S.shape[1], len(cols), replace=False)].max() for _ in range(1000)]
                        ok = bool(obs > np.quantile(null, 0.95))
                passed.append(ok)
            cellvec[(job, c)] = np.array(passed, float)
            res['cells'][f'{job}|{c}'] = dict(validity=round(val, 3), steps=len(d['steps']), passed=round(float(np.mean(passed)), 4),
                                               claimed=round(float(np.mean([o == 'source' for o in origin])), 4),
                                               imported=round(float(np.mean([o == 'import' for o in origin])), 4), clauses=len(ids),
                                               source_read_to=d.get('source_read_to'))
        except Exception as e:
            res['breaches'].append(f'{c}/{job}: {type(e).__name__}: {e}')
def matrix(vec):
    return np.array([[vec[(f'P-U{i}', c)].mean() if (f'P-U{i}', c) in vec else np.nan for c in CH] for i in range(1, 8)])
M = matrix(cellvec); res['M'] = {UNITS[i]: dict(zip(CH, [round(float(x), 4) for x in M[i]])) for i in range(7)}
complete = not np.isnan(M).any(); res['complete'] = complete
# A1
P = [cellvec[(f'P-U{i}', c)].mean() for i in range(1, 8) for c in CH if (f'P-U{i}', c) in cellvec]
I = [cellvec[(j, c)].mean() for j in CTRL for c in CH if (j, c) in cellvec]
def perm(a, b, n=10000):
    a, b = np.array(a), np.array(b); obs = a.mean() - b.mean(); allv = np.concatenate([a, b]); k = 0
    for _ in range(n): p = rng.permutation(allv); k += (p[:len(a)].mean() - p[len(a):].mean()) >= obs
    return round((k + 1) / (n + 1), 4)
res['A1'] = dict(paul=round(float(np.mean(P)), 4), ignatius=round(float(np.mean(I)), 4), p=perm(P, I) if P and I else None,
                 by_church={c: dict(paul=round(float(np.nanmean(M[:, j])), 4),
                                    ignatius=round(float(np.mean([cellvec[(x, c)].mean() for x in CTRL if (x, c) in cellvec] or [np.nan])), 4)) for j, c in enumerate(CH)})
if complete:
    verses = [sum(1 for l in open(PK / f'P-U{i}.txt', encoding='utf-8') if '\t' in l) for i in range(1, 8)]
    rm, cm, g = M.mean(1), M.mean(0), M.mean()
    rho = spearmanr(verses, rm)
    res['A2'] = dict(row_means={UNITS[i]: round(float(rm[i]), 4) for i in range(7)}, verses=dict(zip(UNITS, verses)),
                     spearman_rows_verses=round(float(rho[0]), 3), p=round(float(rho[1]), 4), col_means={CH[j]: round(float(cm[j]), 4) for j in range(7)})
    def best(X): r, cidx = linear_sum_assignment(-X); return cidx, X[r, cidx].sum()
    bc, bt = best(M); k = 0
    for _ in range(10000):
        Xp = np.array([rng.permutation(row) for row in M]); k += best(Xp)[1] >= bt - 1e-12
    res['A3'] = dict(assignment={UNITS[i]: CH[bc[i]] for i in range(7)}, total=round(float(bt), 4), p=round((k + 1) / 10001, 4),
                     organization=bool((k + 1) / 10001 < 0.05))
    R = M - rm[:, None] - cm[None, :] + g
    cb = {CH[j]: UNITS[int(np.argmax(R[:, j]))] for j in range(7)}; ub = {UNITS[i]: CH[int(np.argmax(R[i]))] for i in range(7)}
    res['A4'] = dict(residual={UNITS[i]: dict(zip(CH, [round(float(x), 4) for x in R[i]])) for i in range(7)},
                     best_unit_per_church=cb, best_church_per_unit=ub, mutual=[(u, c) for u, c in ub.items() if cb[c] == u])
    cnt = collections.Counter()
    for _ in range(1000):
        Mb = np.array([[cellvec[(f'P-U{i}', c)][rng2.integers(0, len(cellvec[(f'P-U{i}', c)]), len(cellvec[(f'P-U{i}', c)]))].mean() for c in CH] for i in range(1, 8)])
        bcb, _ = best(Mb)
        for i in range(7): cnt[(UNITS[i], CH[bcb[i]])] += 1
    res['A5'] = {f'{u}–{c}': round(n / 1000, 3) for (u, c), n in cnt.most_common() if n >= 100}
    LISTS = {'Muratorian': ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome'],
             'Victorinus': ['Rome', 'Corinth', 'Galatia', 'Ephesus', 'Thessalonica', 'Philippi', 'Colossae'],
             'Tertullian': ['Corinth', 'Galatia', 'Philippi', 'Thessalonica', 'Ephesus', 'Rome', None]}
    CAND = {n: {u: CH[i] for i, u in enumerate(L) if u} for n, L in LISTS.items()}
    CAND['working (5.19bf)'] = {'Corinth': 'Smyrna', 'Ephesus': 'Ephesus', 'Philippi': 'Sardis', 'Colossae': 'Laodicea', 'Galatia': 'Philadelphia', 'Thessalonica': 'Thyatira', 'Rome': 'Pergamum'}
    CAND['BLIND-01 compression modal'] = {'Corinth': 'Thyatira', 'Ephesus': 'Pergamum', 'Philippi': 'Sardis', 'Colossae': 'Pergamum', 'Galatia': 'Ephesus', 'Thessalonica': 'Thyatira', 'Rome': 'Thyatira'}
    A = res['A3']['assignment']; mu = dict(res['A4']['mutual'])
    res['A6'] = {n: dict(assignment_agrees=sorted(u for u in A if L.get(u) == A[u]), mutual_agrees=sorted(u for u in mu if L.get(u) == mu[u])) for n, L in CAND.items()}
    res['A6']['PERG-01 (Rome first for Pergamum)'] = dict(best_unit_for_Pergamum_here=UNITS[int(np.argmax(M[:, CH.index('Pergamum')]))],
                                                         best_by_residual=cb['Pergamum'])
json.dump(res, open(H / 'seven-results.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({k: v for k, v in res.items() if k not in ('cells', 'M')}, ensure_ascii=False, indent=1)[:5000])
