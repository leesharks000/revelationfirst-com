"""SIG-01 (exploratory, not sealed): what distinguishes the ledger's Revelation mappings from chance co-occurrence of the
same two books? Per relation (loci exactly as given, no tolerance), features of the shared lemmas and of the two loci,
against controls: (C2) verse pairs of the same two books sharing a rare lemma, not in the ledger; (C1) Mt–Mk parallels."""
import sys; sys.argv = [sys.argv[0]]
import csv, re, json, random, collections, statistics, math
import cfg as C, rel, rev01 as R
TOK = collections.defaultdict(list)          # (book,(c,v)) -> token dicts
for r in csv.DictReader(open(C.TSV, encoding='utf-8'), delimiter='\t'):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
    if not m: continue
    k = (rel.BK[m.group(1)], (int(m.group(2)), int(m.group(3))))
    l = rel.norm(r['lemma'])
    TOK[k].append(dict(lem=l, root=rel.ROOT.get(l, l), cls=r['class'], ln=set(r['ln'].split()), dom=set(x.split('.')[0] for x in r['ln'].split()),
                       role=r['role'], case=r['case'], person=r['person'], mood=r['mood'], tense=r['tense'], typ=r['type']))
DF = collections.Counter(t['lem'] for k in C.order for t in {x['lem']: x for x in TOK[k]}.values())
CONTENT = ('noun', 'verb', 'adj', 'adv')
def feats(KA, KB):
    A = [t for k in KA for t in TOK[k]]; B = [t for k in KB for t in TOK[k]]
    la = {t['lem'] for t in A if t['cls'] in CONTENT and t['typ'] != 'proper'}; lb = {t['lem'] for t in B if t['cls'] in CONTENT and t['typ'] != 'proper'}
    sh = la & lb; rare = {l for l in sh if DF[l] <= 300}
    f = dict(n_shared=len(sh), n_rare=len(rare), min_df=min([DF[l] for l in sh], default=9999))
    sense = role = case = 0
    for l in rare or sh:
        ta = [t for t in A if t['lem'] == l]; tb = [t for t in B if t['lem'] == l]
        lna = set().union(*[t['ln'] for t in ta]); lnb = set().union(*[t['ln'] for t in tb])
        if lna and lnb and not (lna & lnb): sense += 1
        if {t['role'] for t in ta} and not ({t['role'] for t in ta} & {t['role'] for t in tb}): role += 1
        ca = {t['case'] for t in ta if t['case']}; cb = {t['case'] for t in tb if t['case']}
        if ca and cb and not (ca & cb): case += 1
    k_ = max(len(rare or sh), 1)
    f.update(sense_shift=sense / k_, role_shift=role / k_, case_shift=case / k_)
    def prof(T, key): 
        c = collections.Counter(t[key] for t in T if t['cls'] == 'verb' and t[key]); n = sum(c.values()) or 1
        return {k: v / n for k, v in c.items()}
    pa, pb = prof(A, 'person'), prof(B, 'person'); ma, mb = prof(A, 'mood'), prof(B, 'mood')
    f['person_shift'] = sum(abs(pa.get(k, 0) - pb.get(k, 0)) for k in set(pa) | set(pb)) / 2
    f['mood_shift'] = sum(abs(ma.get(k, 0) - mb.get(k, 0)) for k in set(ma) | set(mb)) / 2
    da = set().union(*[t['dom'] for t in A if t['cls'] in CONTENT]) if A else set(); db = set().union(*[t['dom'] for t in B if t['cls'] in CONTENT]) if B else set()
    f['domain_jacc'] = len(da & db) / max(len(da | db), 1)
    # semantic correspondence beyond shared words: LN domains shared by content words that are NOT shared lemmas
    dA = set().union(*[t['dom'] for t in A if t['cls'] in CONTENT and t['lem'] not in sh]) if A else set()
    dB = set().union(*[t['dom'] for t in B if t['cls'] in CONTENT and t['lem'] not in sh]) if B else set()
    f['domain_beyond'] = len(dA & dB) / max(len(dA | dB), 1)
    return f
def exact(book, ranges):
    return [k for k in C.books[book] if any(a <= k[1] <= e for a, e in ranges)]
LED = [json.loads(l) for l in open('../relations.jsonl')]
NAME = {'Revelation': 'RE', 'Matthew': 'MT', 'Galatians': 'GA'}
groups = collections.defaultdict(list); ledger_keys = collections.defaultdict(set)
for r in LED:
    if len(r['texts']) != 2 or not all(t in NAME for t in r['texts']) or 'Revelation' not in r['texts']: continue
    A, B = r['texts']; la, lb = R.lc(r['loci'].get(A)), R.lc(r['loci'].get(B))
    if not la or not lb: continue
    KA, KB = exact(NAME[A], la), exact(NAME[B], lb)
    if not KA or not KB or len(KA) > 20 or len(KB) > 20: continue
    other = A if B == 'Revelation' else B
    g = 'MR' if other == 'Matthew' else ('GRg' if r['bucket'] == 'generated' else 'GRr')
    if A == 'Revelation': KA, KB = KB, KA          # orient: other book first, Revelation second
    groups[g].append(feats(KA, KB))
    for x in KA:
        for y in KB: ledger_keys[NAME[other]].add((x, y))
rng = random.Random(20261205)
def control(bx, by, n, exclude=set(), size=(1, 1)):
    out = []; VX, VY = C.books[bx], C.books[by]
    rareY = collections.defaultdict(list)
    for k in VY:
        for t in TOK[k]:
            if t['cls'] in CONTENT and t['typ'] != 'proper' and DF[t['lem']] <= 300: rareY[t['lem']].append(k)
    tries = 0
    while len(out) < n and tries < n * 200:
        tries += 1; kx = rng.choice(VX)
        ls = [t['lem'] for t in TOK[kx] if t['cls'] in CONTENT and t['typ'] != 'proper' and t['lem'] in rareY]
        if not ls: continue
        ky = rng.choice(rareY[rng.choice(ls)])
        if (kx, ky) in exclude: continue
        out.append(feats([kx], [ky]))
    return out
groups['C2 Mt–Re unmapped'] = control('MT', 'RE', 300, ledger_keys['MT'])
groups['C2 Ga–Re unmapped'] = control('GA', 'RE', 300, ledger_keys['GA'])
groups['C3 Lu–Re'] = control('LU', 'RE', 300)
groups['C3 Jn–Re'] = control('JOH', 'RE', 300)
groups['C3 Ro–Re'] = control('RO', 'RE', 300)
groups['C3 Mt–Heb'] = control('MT', 'HEB', 300)
# C1: Mt–Mk verse pairs that share 3+ rare lemmas (parallels)
c1 = []
for _ in range(20000):
    kx = rng.choice(C.books['MT']); 
    la = {t['lem'] for t in TOK[kx] if t['cls'] in CONTENT and DF[t['lem']] <= 300}
    if len(la) < 3: continue
    for ky in C.books['MR']:
        lb = {t['lem'] for t in TOK[ky] if t['cls'] in CONTENT}
        if len(la & lb) >= 3: c1.append(feats([kx], [ky])); break
    if len(c1) >= 300: break
groups['C1 Mt–Mk parallels'] = c1
keys = ['n_rare', 'min_df', 'sense_shift', 'role_shift', 'case_shift', 'person_shift', 'mood_shift', 'domain_jacc', 'domain_beyond']
out = {}
print('group'.ljust(22), 'n'.rjust(4), *[k[:11].rjust(12) for k in keys])
for g, L in groups.items():
    row = {k: round(statistics.mean(x[k] for x in L), 3) for k in keys}; row['n'] = len(L); out[g] = row
    print(g.ljust(22), str(len(L)).rjust(4), *[str(row[k]).rjust(12) for k in keys])
json.dump(out, open('sig01.json', 'w'), ensure_ascii=False, indent=1)
json.dump({g: L for g, L in groups.items()}, open('sig01-rows.json', 'w'))
