"""SIG-02 (exploratory, not sealed): each ledger relation against 50 window pairs of the SAME size drawn from the SAME
two books at random (not conditioned on sharing anything). Per feature: AUC = P(ledger relation > its matched control)."""
import sys; sys.argv = [sys.argv[0]]
import json, random, collections, statistics
import sig01 as S, cfg as C, rev01 as R
rng = random.Random(20261206)
keys = ['n_rare', 'n_shared', 'domain_beyond', 'domain_jacc', 'sense_shift', 'role_shift', 'person_shift', 'mood_shift']
def window(book, n):
    V = C.books[book]; i = rng.randrange(0, len(V) - n + 1); return V[i:i + n]
res = collections.defaultdict(lambda: collections.defaultdict(list)); rows = []
for r in S.LED:
    if len(r['texts']) != 2 or not all(t in S.NAME for t in r['texts']) or 'Revelation' not in r['texts']: continue
    A, B = r['texts']; la, lb = R.lc(r['loci'].get(A)), R.lc(r['loci'].get(B))
    if not la or not lb: continue
    KA, KB = S.exact(S.NAME[A], la), S.exact(S.NAME[B], lb)
    if not KA or not KB or len(KA) > 20 or len(KB) > 20: continue
    if A == 'Revelation': KA, KB = KB, KA; A, B = B, A
    g = 'MR' if A == 'Matthew' else ('GRg' if r['bucket'] == 'generated' else 'GRr')
    f = S.feats(KA, KB)
    ctl = [S.feats(window(S.NAME[A], len(KA)), window('RE', len(KB))) for _ in range(50)]
    row = dict(id=r['id'], grp=g, half=('tune' if int(__import__('hashlib').sha1(r['id'].encode()).hexdigest(), 16) % 2 == 0 else 'test'))
    for k in keys:
        if k in ('sense_shift', 'role_shift') and f['n_shared'] == 0: continue
        cv = [c[k] for c in ctl if not (k in ('sense_shift', 'role_shift') and c['n_shared'] == 0)]
        if not cv: continue
        auc = (sum(1 for c in cv if f[k] > c) + 0.5 * sum(1 for c in cv if f[k] == c)) / len(cv)
        res[g][k].append(auc); row[k] = auc
    rows.append(row)
print('AUC per feature: ledger relation vs 50 size-matched random window pairs from the same two books (0.5 = no difference)')
for g in ('MR', 'GRg', 'GRr'):
    print(g, len(res[g]['n_rare']), {k: round(statistics.mean(v), 3) for k, v in res[g].items()})
json.dump(rows, open('sig02-rows.json', 'w'))
