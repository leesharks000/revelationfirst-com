"""APERTURE-01 (sealed: SEAL-APERTURE-01.md, sha256 87ff0f82acb6d30fb8176da458b80a566f6043f4b00a6bbf26fe8fb24e95c161). John's chapters against each other on REL-02's rule."""
import sys, hashlib, json, random, collections, itertools, math, pathlib
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256(open(HERE / 'SEAL-APERTURE-01.md', 'rb').read()).hexdigest() == '87ff0f82acb6d30fb8176da458b80a566f6043f4b00a6bbf26fe8fb24e95c161'
sys.path.insert(0, str(HERE.parent / 'ledger' / 'configs')); sys.argv = [sys.argv[0]]
import rel02 as M
J = M.FR['JOH']; CH = sorted({f[0][0] for f in J})
F = {c: [f for f in J if f[0][0] == c] for c in CH}
def sig(t, w): return (t,) + tuple(x for x in w if x not in ('pt', 'ag', 'v'))
def run(F):
    I = {c: M.index(F[c]) for c in CH}; D = {}; T = {}
    for a, b in itertools.combinations(CH, 2):
        S = {}; 
        for t, i, j, w in M.matches(F[a], F[b], I[b]): S.setdefault(sig(t, w), (t, F[a][i][0], F[b][j][0]))
        D[(a, b)] = S
    return D
obs = run(F); rng = random.Random(M.SEED); nul = collections.Counter()
for s in range(M.NULLS):
    G = {c: M.shuffled(F[c], rng) for c in CH}
    for k, v in run(G).items(): nul[k] += len(v) / M.NULLS
rows = []
for k, v in obs.items():
    o = len(v); e = nul[k]; tc = collections.Counter(x[0] for x in v.values())
    rows.append(dict(pair=f'{k[0]}-{k[1]}', obs=o, exp=round(e, 2), z=round((o - e) / math.sqrt(e + 1), 2), ratio=round(o / e, 2) if e else None, types=dict(tc)))
rows.sort(key=lambda r: -r['z'])
for i, r in enumerate(rows): r['rank_z'] = i + 1
r121 = next(r for r in rows if r['pair'] == '1-21')
rr = sorted([r for r in rows if r['obs'] >= 5 and r['ratio']], key=lambda r: -r['ratio']); rank_ratio = [r['pair'] for r in rr].index('1-21') + 1 if r121 in rr else None
exs = sorted((r['types'].get('EXCHANGE', 0) / r['obs']) for r in rows if r['obs']); med = exs[len(exs) // 2]
loci = sorted(obs[(1, 21)].items(), key=lambda kv: kv[1][1])
out = dict(seal='87ff0f82acb6d30fb8176da458b80a566f6043f4b00a6bbf26fe8fb24e95c161', H=dict(rank_z=r121['rank_z'], holds=r121['rank_z'] <= 10), pair_1_21=r121, rank_ratio=rank_ratio,
           exchange_share_1_21=round(r121['types'].get('EXCHANGE', 0) / r121['obs'], 3) if r121['obs'] else None, exchange_share_median=round(med, 3),
           top10=rows[:10], relations_1_21=[dict(rel=' '.join(str(z) for z in k), loci=f'{v[1][0]}:{v[1][1]} / {v[2][0]}:{v[2][1]}') for k, v in loci])
json.dump(out, open(HERE / 'aperture01.json', 'w'), ensure_ascii=False, indent=1)
print(json.dumps({k: out[k] for k in ('H', 'pair_1_21', 'rank_ratio', 'exchange_share_1_21', 'exchange_share_median')}, ensure_ascii=False))
print([ (r['pair'], r['obs'], r['exp'], r['z']) for r in rows[:12]])
