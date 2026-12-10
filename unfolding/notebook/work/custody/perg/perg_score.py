"""PERG-01 (custody 5.19bt) — each of Paul's seven units transformed into the letter to Pergamum, step by step.

Lee, 2026-12-09 20:13: "lets take pergamum. and have writers transform each of paul's seven into it, tracking each intermediary
step.." 20:14: "should they be able to use revelation as an intermediary or not yet?" / "the full book i mean". Ruled here: not
yet for the first arm, so that what Paul alone reaches is measured and every import names what Paul lacks; the book-as-
intermediary arm is sealed now with it, before anything is written, and runs after.

ARMS.
  PA  Paul alone. Card `packets/CARD-TRANSFORM.md`. Source: one Pauline unit (P-U1..7, the BLIND-01 CP packets: Corinthians,
      Ephesians, Philippians, Colossians, Galatians, Thessalonians, Romans); target: Rev 2:12–17 cut into 22 clauses
      (`packets/TARGET.txt`, checked token for token against the BLIND-01 packet E-L3). Origins: source, import.
  PB  The full book as intermediary. Card `packets/CARD-TRANSFORM-BOOK.md`; store `packets/REV-store.txt` (the whole of
      Revelation; material from 2:12–17 itself counts as import). Origins: source, revelation, import.
  Control in both arms: the seven Ignatian epistles (P-I1..7) under the same card. Writers: haiku, sonnet, opus, one writer per
  model per arm per source family (Paul, Ignatius), seven jobs each. Writers are told nothing of the purpose. They will know
  these texts from training; masking hides the addressee, not the corpus. Only differences against the control count.

MEASURES (per job).
  M0 VALIDITY   the last step's text against the target, tokens normalized: share of target tokens matched in order
                (difflib); below 0.95 is recorded as a breach and the job is still scored.
  M1 CLAIMED    share of the 22 clauses by origin (source / revelation / import), by clause and weighted by each clause's
                content tokens; for PB, revelation clauses with and without source_refs apart.
  M2 AUDITED    each clause claimed from source (or store) refs is scored against those refs with RECOVER-01's instrument
                (recover.py, sealed eabae3d: one lemmatization path; kinds LEMMA ROOT FIELD OPP PAIR SPAN RECIP, each scaled
                to mean positive link 1 over the clause-by-pool matrix; S the sum; frames not seen). Null: the same clause
                against the same number of refs drawn at random from the same pool (the job's source packet; for store
                refs, the store outside 2:12–17), 1,000 draws (seed 50). A claim is AUDITED when its score exceeds the
                null's 95th percentile. Claims scoring 0 are counted apart: reached, if at all, by operations this
                instrument cannot see.
  M3 STEPS      number of steps; operations used; imports; source_read_to (the long units, after BLIND-01's coverage).
COMPARISONS.
  C1 Paul against Ignatius, per arm: claimed source share and audited source share; jobs as units (21 against 21); one-sided
     permutation, 10,000; p < 0.05.
  C2 Which unit: mean audited source share per Pauline unit; agreement of the three writers on the order of the seven
     (Kendall's W, permutation p over 10,000); each writer's best unit.
  C3 The candidates, reported: the rank of Rome (5.19bf working assignment, Rome–Pergamum); of Ephesus and Colossae (BLIND-01
     compression modal for Pergamum); of the unit at Pergamum's place (third) in the Muratorian (Philippi), Victorinus
     (Galatia) and Tertullian (Philippi) lists as BLIND-01 set them.
  C4 Clause map: for each clause, how many Paul jobs and how many Ignatius jobs audit-derive it, and from which units: shared
     stock against what one unit alone supplies.
  C5 PA against PB (when PB is in): per clause, origin moved from import to revelation, and from source to revelation.
Output: perg-results.json. Missing or malformed files are recorded and left out; nothing stops the scoring.
"""
import sys, pathlib, json, re, math, collections, difflib, hashlib, itertools
import numpy as np
H = pathlib.Path(__file__).resolve().parent; B = H.parent / 'blind'
_src = open(B / 'recover.py', encoding='utf-8').read(); _g = {'__file__': str(B / 'recover.py'), '__name__': 'recover_defs'}
exec(compile(_src[:_src.index('res = {')], str(B / 'recover.py'), 'exec'), _g)   # recover.py's definitions, unchanged
_g['PK'] = H / 'packets'   # read_packet reads this folder's packets
feats_of, xpairs, scores, KINDS, read_packet, norm, TOK, F2A = (_g[k] for k in ('feats_of', 'xpairs', 'scores', 'KINDS', 'read_packet', 'norm', 'TOK', 'F2A'))
rng = np.random.default_rng(50); PK = H / 'packets'
TGT = [l.rstrip('\n').split('\t') for l in open(PK / 'TARGET.txt', encoding='utf-8') if '\t' in l]
TC = [t for _, t in TGT]; TF = [feats_of(t) for t in TC]
for f, x in zip(TF, xpairs(TF)): f['XP'] = x
w_tok = np.array([max(1, len(f['LEMMA'])) for f in TF], float)
UNITS = ['Corinth', 'Ephesus', 'Philippi', 'Colossae', 'Galatia', 'Thessalonica', 'Rome']
IGN = ['Ephesians', 'Magnesians', 'Trallians', 'Romans', 'Philadelphians', 'Smyrnaeans', 'Polycarp']
def toks(t): return [norm(x) for x in TOK.findall(t.replace('’', ' ').replace("'", ' '))]
TT = toks(' '.join(TC))
def pool(name, drop=()):
    rows = [(r, t) for r, t in read_packet(name) if r not in drop]
    fs = [feats_of(t) for _, t in rows]
    for f, x in zip(fs, xpairs(fs)): f['XP'] = x
    return [r for r, _ in rows], fs
PERG = {f'REV 2:{v}' for v in range(12, 18)}
STORE = pool('REV-store.txt', PERG)
def S_of(pool_):
    refs, fs = pool_; Bk = scores(TF, fs); return {r: i for i, r in enumerate(refs)}, sum(Bk[k] for k in KINDS)
def audit(S, ri, ci, refs):
    cols = [ri[r] for r in refs if r in ri]
    if not cols: return None
    obs = S[ci, cols].max(); n = len(cols)
    null = np.array([S[ci, rng.choice(S.shape[1], n, replace=False)].max() for _ in range(1000)])
    return dict(score=round(float(obs), 3), q95=round(float(np.quantile(null, 0.95)), 3), audited=bool(obs > np.quantile(null, 0.95)), zero=bool(obs == 0))
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': [], 'jobs': {}, 'arms': {}}
POOLS = {}; S_STORE = S_of(STORE)
for arm in ['PA', 'PB']:
    jobs = {}
    for fam, n in (('U', 7), ('I', 7)):
        for i in range(1, n + 1):
            job = f'P-{fam}{i}'
            if job not in POOLS: POOLS[job] = S_of(pool(f'{job}.txt'))
            ri, S = POOLS[job]
            for m in ['haiku', 'sonnet', 'opus']:
                f = H / 'out' / arm / m / f'{job}.json'
                if not f.exists(): continue
                try:
                    j = json.load(open(f, encoding='utf-8')); steps = j['steps']; acc = {a['clause']: a for a in j['accounting']}
                    last = toks(steps[-1]['text']); val = difflib.SequenceMatcher(None, TT, last, autojunk=False)
                    validity = sum(b.size for b in val.get_matching_blocks()) / len(TT)
                    if validity < 0.95: res['breaches'].append(f'{arm}/{m}/{job}: final text matches the target at {validity:.3f}')
                    origin, aud = [], []
                    for ci, (tid, _) in enumerate(TGT):
                        a = acc.get(tid)
                        if a is None: res['breaches'].append(f'{arm}/{m}/{job}: no accounting for {tid}'); origin.append('missing'); aud.append(None); continue
                        o = a.get('origin', 'missing'); origin.append(o)
                        rec = {}
                        if o in ('source', 'revelation') and a.get('source_refs'): rec['source'] = audit(S, ri, ci, a['source_refs'])
                        if o == 'revelation' and a.get('store_refs'): rec['store'] = audit(S_STORE[1], S_STORE[0], ci, [r for r in a['store_refs'] if r not in PERG])
                        aud.append(rec)
                    src = np.array([o == 'source' for o in origin]); rv = np.array([o == 'revelation' for o in origin]); im = np.array([o == 'import' for o in origin])
                    srcA = np.array([bool(o == 'source' and r and r.get('source') and r['source']['audited']) for o, r in zip(origin, aud)])
                    zero = sum(1 for o, r in zip(origin, aud) if o == 'source' and r and r.get('source') and r['source']['zero'])
                    revS = sum(1 for o, r in zip(origin, aud) if o == 'revelation' and r and r.get('source'))
                    jobs[(m, job)] = dict(validity=round(validity, 3), steps=len(steps), ops=collections.Counter(s.get('operation') for s in steps),
                                          source_read_to=j.get('source_read_to'), origin=origin,
                                          claimed_source=round(float(src.mean()), 4), claimed_source_w=round(float((src * w_tok).sum() / w_tok.sum()), 4),
                                          revelation=round(float(rv.mean()), 4), revelation_with_source=revS, imported=round(float(im.mean()), 4),
                                          audited_source=round(float(srcA.mean()), 4), audited_source_w=round(float((srcA * w_tok).sum() / w_tok.sum()), 4),
                                          source_claims_scoring_zero=zero, audit=aud, audited_vec=srcA.tolist())
                except Exception as e:
                    res['breaches'].append(f'{arm}/{m}/{job}: {type(e).__name__}: {e}')
    if not jobs: continue
    res['jobs'][arm] = {f'{m}:{j}': {k: (dict(v) if isinstance(v, collections.Counter) else v) for k, v in d.items() if k != 'audited_vec'} for (m, j), d in jobs.items()}
    A = {}
    def perm(a, b, n=10000):
        a, b = np.array(a, float), np.array(b, float)
        if not len(a) or not len(b): return None
        obs = a.mean() - b.mean(); allv = np.concatenate([a, b]); c = 0
        for _ in range(n): p = rng.permutation(allv); c += (p[:len(a)].mean() - p[len(a):].mean()) >= obs
        return round((c + 1) / (n + 1), 4)
    P = {k: d for k, d in jobs.items() if k[1].startswith('P-U')}; I = {k: d for k, d in jobs.items() if k[1].startswith('P-I')}
    for meas in ('claimed_source', 'audited_source', 'audited_source_w', 'imported', 'steps'):
        A[f'C1_{meas}'] = dict(paul=round(float(np.mean([d[meas] for d in P.values()])), 4) if P else None,
                               ignatius=round(float(np.mean([d[meas] for d in I.values()])), 4) if I else None,
                               p_paul_greater=perm([d[meas] for d in P.values()], [d[meas] for d in I.values()]))
    # C2
    unit_mean = {UNITS[i - 1]: round(float(np.mean([d['audited_source'] for (m, j), d in P.items() if j == f'P-U{i}'] or [np.nan])), 4) for i in range(1, 8)}
    A['C2_unit_audited_source'] = unit_mean
    W = None; ranks = {}
    for m in ['haiku', 'sonnet', 'opus']:
        v = [P.get((m, f'P-U{i}'), {}).get('audited_source') for i in range(1, 8)]
        if None not in v: ranks[m] = np.argsort(np.argsort(-np.array(v) + 1e-9 * np.arange(7))) + 1
    def kendallW(R):
        R = np.array(R, float); k, n = R.shape; s = R.sum(0); return 12 * ((s - s.mean()) ** 2).sum() / (k ** 2 * (n ** 3 - n))
    if len(ranks) >= 2:
        Wo = kendallW(list(ranks.values())); c = sum(kendallW([rng.permutation(7) + 1 for _ in ranks]) >= Wo for _ in range(10000))
        W = dict(W=round(float(Wo), 4), p=round((c + 1) / 10001, 4), writers=len(ranks))
    A['C2_agreement'] = W
    A['C2_best_unit_by_writer'] = {m: UNITS[int(np.argmin(r))] for m, r in ranks.items()}
    order = sorted([u for u in unit_mean if not np.isnan(unit_mean[u])], key=lambda u: -unit_mean[u])
    A['C3_candidates'] = {f'{u} ({why})': (order.index(u) + 1 if u in order else None) for u, why in
                          [('Rome', '5.19bf working'), ('Ephesus', 'BLIND-01 compression'), ('Colossae', 'BLIND-01 compression'),
                           ('Philippi', 'Muratorian and Tertullian third'), ('Galatia', 'Victorinus third')]}
    A['C4_clause_map'] = {tid: dict(paul_jobs=int(sum(d['audited_vec'][ci] for d in P.values())), ignatius_jobs=int(sum(d['audited_vec'][ci] for d in I.values())),
                                    paul_units=sorted({UNITS[int(j[-1]) - 1] for (m, j), d in P.items() if d['audited_vec'][ci]}))
                          for ci, (tid, _) in enumerate(TGT)}
    res['arms'][arm] = A
if 'PA' in res['jobs'] and 'PB' in res['jobs']:
    mv = collections.Counter()
    for k, d in res['jobs']['PB'].items():
        a = res['jobs']['PA'].get(k)
        if a:
            for oa, ob in zip(a['origin'], d['origin']): mv[f'{oa}->{ob}'] += 1
    res['C5_PA_to_PB'] = dict(mv)
json.dump(res, open(H / 'perg-results.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps(res['arms'], ensure_ascii=False, indent=1)[:6000]); print(res['breaches'])
