"""RECOVER-01 (custody 5.19bs; queue 49) — does the instrument recover what the BLIND-01 writers used?

Lee, 2026-12-09 19:56 ("yes, lets"), on the review of 19:53 checked in 5.19br: test the instrument on the known constructions
before reading anything more from it. No new writing. Design fixed here, committed and pushed before the run.

MATERIAL. The 126 BLIND-01 letters (out/), headings and citations hidden from the scorer. The writers' citations ("from") are the
key. Sources are the packets the writers were given (packets/), place names masked as they saw them.
  Pools (every verse a sentence may be matched to): CP and CW, the nine Pauline letters (CW-all.txt); CI, the seven Ignatian
  epistles (CI-I1..7); EL, ER and EC, the whole of Revelation (REV-store.txt). EL writers saw one church letter and EC writers
  one passage; matching them against the whole book is the harder test and the same for all three.
  Packets (the assigned source of a letter): CP, CP-U1..7; CI, CI-I1..7; EL and ER, the seven church letters; EC, EC-K1..7.
  CW has no assigned packet per letter; sentence-level only.

CITATION AUDIT (before scoring; recorded, nothing dropped silently). Each reference is classed: none; unparsed; not in the pool;
in the pool but outside the assigned packet; in the assigned packet. Every in-pool reference is part of the key. Citations are the
writer's claim; they are not filtered by overlap, which would make the test circular.

KINDS (what this instrument can see; the coverage of links2 v0.3.1, minus what generated Greek cannot carry):
  LEMMA, ROOT (ROOT2 across part of speech and form), FIELD (Louw-Nida subdomain), OPP (opposed root families), PAIR (two roots
  held in one unit), SPAN (a pair held in one unit matched to the same pair spread over the unit and its neighbour, either way),
  RECIP (a root repeated with ὡς, καθώς, καθάπερ, ὥσπερ or ἀντί; matched on the unit's verbs).
  NOT SEEN: the frame kinds (F_SAME, F_NEGATE, F_EXCHANGE, F_VOICE, F_OPPOSE). They need MACULA's syntax trees, and generated Greek
  has none; this instrument cannot see role exchange, voice turned or polarity turned within a frame. Also not seen: order beyond
  one neighbour, discontinuous anchors.
  Lemmatization: both sides through one path, the surface form mapped to its most frequent NT lemma (MACULA), content classes
  only, negators out; forms the NT does not attest are not seen (their share is reported). idf over NT verses (ln N/df).
  Each kind's matrix is scaled so its mean positive link = 1 (links2 v0.3.1); the score S is the sum over kinds. No context term.

CONFIGURATIONS, all reported: LEMMA alone; LEX = LEMMA + ROOT + FIELD + OPP; ALL = LEX + PAIR + SPAN + RECIP; each kind alone.
ALL is the instrument under test; the others show what each kind adds.

SENTENCE LEVEL. For each sentence with at least one in-pool citation: rank every pool verse by S; the sentence's rank is the
best rank of any cited verse (ties averaged). Reported per condition: hit@1, hit@10, mean reciprocal rank (MRR), median rank;
LOCAL (one cited verse) and DISTRIBUTED (two or more) apart; for distributed sentences also recall@10 (share of the cited verses
in the top ten), the recovery of a combination.
  Null: the citation sets permuted among the condition's keyed sentences (1,000 permutations, seed 49): p = share of permuted
  hit@10 (and MRR, recall@10) at or above the observed. Recovery is DETECTED for a condition when ALL's hit@10 p < 0.05.

PACKET LEVEL. For each letter and each candidate packet: the mean over the letter's sentences of the best S to any verse of the
packet. Raw: the packet with the highest mean. Normalized: each packet's means z-scored across all letters of the condition, so
that a packet that scores high for every letter (breadth; 5.19br) cannot win by that alone. Hits out of 21 against the binomial
with p = 1/7; p < 0.05 = recovered. Raw and normalized both reported.

READING, fixed now (the review, 5.19br). A condition whose audited sources are not recovered shows a limit of the instrument
for that construction: its silence there is no evidence. Where sources are recovered and the historical church assignment is
still not found (5.19bd–5.19bq), the missing mapping weighs more. Neither outcome bears on direction.
Output: recover-results.json. Breaches are recorded, never fatal.
"""
import sys, pathlib, json, re, math, collections, unicodedata, hashlib
import numpy as np, scipy.sparse as sp
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument')); import items
rel = items.rel; rng = np.random.default_rng(49); PK = H / 'packets'
def norm(t): t = unicodedata.normalize('NFD', t); return ''.join(c for c in t if not unicodedata.combining(c)).lower().replace('ς', 'σ')
TOK = re.compile(r'[Ͱ-Ͽἀ-῿]+')
EXCH = {'ὡς', 'καθώς', 'καθάπερ', 'ὥσπερ', 'ἀντί'}
# ---- lemmatizer and idf from MACULA
f2l = collections.defaultdict(collections.Counter); f2a = collections.defaultdict(collections.Counter); vl = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); f = norm(r['text']); f2a[f][r['lemma']] += 1
    if r['class'] in ('noun', 'verb', 'adj', 'adv') and r['lemma'] not in items.NEGATORS:
        f2l[f][(r['lemma'], r['class'])] += 1; vl[(bk, cv)].append(r['lemma'])
F2L = {f: c.most_common(1)[0][0] for f, c in f2l.items()}; F2A = {f: c.most_common(1)[0][0] for f, c in f2a.items()}
NV = len(vl)
def feats_of(text):
    """unit text -> (lemmas, roots, fields, pairs, verbs-with-class, has_exch, n_tokens, n_known)"""
    toks = [norm(w) for w in TOK.findall(text)]
    known = sum(t in F2A for t in toks); lc = [F2L[t] for t in toks if t in F2L]
    L = {rel.norm(l) for l, _ in lc}; Rt = set(); Fd = set(); verbs = set(); rc = collections.Counter()
    for l, c in lc:
        rs = items.rids(l); Rt |= rs; rc.update(rs); Fd |= set(rel.sub(rel.norm(l)))
        if c == 'verb' and rs: verbs.add(min(rs))
    rs = sorted(Rt); P = {(a, b) for i, a in enumerate(rs) for b in rs[i + 1:]}
    recip = verbs if (any(v >= 2 for v in rc.values()) and any(F2A.get(t) in EXCH for t in toks)) else set()
    return dict(LEMMA=L, ROOT=Rt, FIELD=Fd, PAIR=P, RECIP=recip, n=len(toks), known=known)
# NT document frequencies, through the same path
_vf = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); _vf[(bk, cv)].append(r['text'])
NTF = {k: feats_of(' '.join(v)) for k, v in _vf.items()}
DF = {k: collections.Counter(x for f in NTF.values() for x in f[k]) for k in ('LEMMA', 'ROOT', 'FIELD', 'PAIR', 'RECIP')}
_keys = list(NTF); _xp = collections.Counter()
for i, k in enumerate(_keys):
    nb = [_keys[j] for j in (i - 1, i + 1) if 0 <= j < len(_keys) and _keys[j][0] == k[0]]
    a = NTF[k]['ROOT']; b = set().union(*[NTF[x]['ROOT'] for x in nb]) if nb else set()
    _xp.update({tuple(sorted((x, y))) for x in a for y in b - a})
PDF = DF['PAIR'] + _xp
idf = lambda kind, x: math.log(NV / max(1, (PDF if kind in ('PAIR', 'SPAN') else DF[kind])[x]))
PART = collections.defaultdict(set)
for a in list(items._side):
    for b in list(items._side):
        if a != b and items.opposed(a, b): PART[a].add(b)
# ---- units
def xpairs(seq):
    """SPAN features: pairs spread over a unit and its neighbour (same document)."""
    out = []
    for i, f in enumerate(seq):
        nb = [seq[j] for j in (i - 1, i + 1) if 0 <= j < len(seq)]
        b = set().union(*[x['ROOT'] for x in nb]) if nb else set()
        out.append({tuple(sorted((x, y))) for x in f['ROOT'] for y in b - f['ROOT']})
    return out
def read_packet(name):
    rows = []
    for line in open(PK / name, encoding='utf-8'):
        if '\t' in line: ref, t = line.rstrip('\n').split('\t', 1); rows.append((ref.strip(), t))
    return rows
def pool_of(files):
    rows = [r for f in files for r in read_packet(f)]; seen = set(); out = []
    for ref, t in rows:
        if ref not in seen: seen.add(ref); out.append((ref, t))
    docs = collections.defaultdict(list)
    for ref, t in out: docs[ref.split()[0]].append((ref, feats_of(t)))
    refs, F = [], []
    for d, lst in docs.items():
        xs = xpairs([f for _, f in lst])
        for (ref, f), x in zip(lst, xs): f['XP'] = x; refs.append(ref); F.append(f)
    return refs, F
def mat(gen, src, kind):
    def fs(f):
        if kind == 'SPAN_A': return f['XP']
        return f[{'OPP': 'ROOT', 'SPAN_B': 'PAIR'}.get(kind, kind)]
    ka = 'PAIR' if kind.startswith('SPAN') else kind
    if kind == 'SPAN_A': ga, sb = [f['XP'] for f in gen], [f['PAIR'] | f['XP'] for f in src]
    elif kind == 'SPAN_B': ga, sb = [f['PAIR'] for f in gen], [f['XP'] for f in src]
    elif kind == 'OPP': ga, sb = [f['ROOT'] for f in gen], [{y for x in f['ROOT'] for y in PART.get(x, ())} for f in src]
    else: ga, sb = [f[kind] for f in gen], [f[kind] for f in src]
    allf = {x for s in ga for x in s} & {x for s in sb for x in s}; fid = {x: i for i, x in enumerate(allf)}
    w = np.array([idf('ROOT' if kind == 'OPP' else ka, x) for x in fid]) if fid else np.zeros(0)
    def M(sets):
        r, c = [], []
        for i, s in enumerate(sets):
            for x in s:
                if x in fid: r.append(i); c.append(fid[x])
        return sp.csr_matrix((np.ones(len(r)), (r, c)), shape=(len(sets), len(fid)))
    return (M(ga) @ sp.diags(w) @ M(sb).T).toarray() if fid else np.zeros((len(ga), len(sb)))
KINDS = ['LEMMA', 'ROOT', 'FIELD', 'OPP', 'PAIR', 'SPAN', 'RECIP']
CONF = {'LEMMA': ['LEMMA'], 'LEX': ['LEMMA', 'ROOT', 'FIELD', 'OPP'], 'ALL': KINDS, **{'only_' + k: [k] for k in KINDS}}
def scores(gen, src):
    B = {}
    for k in KINDS:
        m = mat(gen, src, 'SPAN_A') + mat(gen, src, 'SPAN_B') if k == 'SPAN' else mat(gen, src, k)
        pos = m[m > 0]; B[k] = m / pos.mean() if pos.size else m
    return B
# ---- letters
def parse(ref):
    m = re.match(r'^([1-3]?[A-Z]{2,3}|IGN\d)\s+(praef\.\d+|\d+[:.]\d+)$', ref.strip()); return m.group(0).strip() if m else None
def load(cond):
    out = []
    for m in ['haiku', 'sonnet', 'opus']:
        for f in sorted((H / 'out' / cond / m).glob('*.json')):
            j = json.load(open(f, encoding='utf-8'))
            for i, L in enumerate(j['letters']):
                out.append(dict(cond=cond, writer=m, job=f.stem, idx=i, sents=[s['greek'] for s in L['sentences']],
                                cites=[[c for c in (s.get('from') or [])] for s in L['sentences']]))
    return out
JOBS = json.load(open(H / 'jobs.json'))
def packet_refs(job):
    return {r for r, _ in read_packet(f'{job}.txt')}
POOLS = {'PAUL': ['CW-all.txt'], 'IGN': [f'CI-I{i}.txt' for i in range(1, 8)], 'REV': ['REV-store.txt']}
COND_POOL = {'CP': 'PAUL', 'CW': 'PAUL', 'CI': 'IGN', 'EL': 'REV', 'ER': 'REV', 'EC': 'REV'}
COND_PACKETS = {'CP': [f'CP-U{i}' for i in range(1, 8)], 'CI': [f'CI-I{i}' for i in range(1, 8)],
                'EL': [f'E-L{i}' for i in range(1, 8)], 'ER': [f'E-L{i}' for i in range(1, 8)], 'EC': [f'EC-K{i}' for i in range(1, 8)]}
def ranks(S, keyed):
    """S: n_sent x n_pool; keyed: list of (row, [cols]) -> best rank per row (ties averaged)"""
    out = []
    for r, cols in keyed:
        s = S[r]; b = max(s[c] for c in cols)
        out.append(1 + (s > b).sum() + 0.5 * ((s == b).sum() - 1))
    return np.array(out)
def recall10(S, keyed):
    out = []
    for r, cols in keyed:
        top = set(np.argsort(-S[r], kind='stable')[:10]); out.append(sum(c in top for c in cols) / len(cols))
    return np.array(out)
def metr(rk): return dict(hit1=round(float((rk <= 1).mean()), 4), hit10=round(float((rk <= 10).mean()), 4),
                          mrr=round(float((1 / rk).mean()), 4), median_rank=float(np.median(rk)))
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': [], 'audit': {}, 'coverage': {},
       'sentence': {}, 'packet': {}}
POOLDATA = {p: pool_of(fs) for p, fs in POOLS.items()}
for cond in ['CP', 'CW', 'CI', 'EL', 'ER', 'EC']:
    try:
        refs, SF = POOLDATA[COND_POOL[cond]]; ri = {r: i for i, r in enumerate(refs)}
        letters = load(cond); gen, owner = [], []
        for li, L in enumerate(letters):
            fs = [feats_of(t) for t in L['sents']]
            for f, x in zip(fs, xpairs(fs)): f['XP'] = x
            gen += fs; owner += [li] * len(fs)
        tok = sum(f['n'] for f in gen); kn = sum(f['known'] for f in gen)
        res['coverage'][cond] = dict(tokens=tok, share_forms_attested_in_NT=round(kn / max(1, tok), 3))
        # audit
        aud = collections.Counter(); keyed = []; row = 0
        for li, L in enumerate(letters):
            pk = packet_refs(L['job']) if cond in COND_PACKETS else None
            for cs in L['cites']:
                cols = []
                if not cs: aud['none'] += 1
                for c in cs:
                    p = parse(c)
                    if c.strip().lower() == 'none': aud['none'] += 1
                    elif not p: aud['unparsed'] += 1
                    elif p not in ri: aud['not_in_pool'] += 1
                    else:
                        cols.append(ri[p]); aud['in_pool_outside_packet' if (pk is not None and p not in pk) else 'in_packet_or_pool'] += 1
                if cols: keyed.append((row, sorted(set(cols))))
                row += 1
        res['audit'][cond] = dict(aud, sentences=row, keyed_sentences=len(keyed))
        B = scores(gen, SF)
        out = {}
        for cname, ks in CONF.items():
            S = sum(B[k] for k in ks)
            rk = ranks(S, keyed); loc = np.array([len(c) == 1 for _, c in keyed]); dist = ~loc
            o = dict(all=metr(rk), local=metr(rk[loc]) if loc.any() else None, distributed=metr(rk[dist]) if dist.any() else None,
                     n_local=int(loc.sum()), n_distributed=int(dist.sum()))
            if dist.any():
                dk = [kc for kc, d in zip(keyed, dist) if d]; o['distributed_recall10'] = round(float(recall10(S, dk).mean()), 4)
            if cname in ('ALL', 'LEX', 'LEMMA'):
                rows_ = [r for r, _ in keyed]; sets_ = [c for _, c in keyed]
                h_obs, m_obs = o['all']['hit10'], o['all']['mrr']; hc = mc = 0; hn = []
                for _ in range(1000):
                    perm = rng.permutation(len(sets_)); rp = ranks(S, list(zip(rows_, [sets_[i] for i in perm])))
                    h = (rp <= 10).mean(); hn.append(h); hc += h >= h_obs; mc += (1 / rp).mean() >= m_obs
                o['null'] = dict(hit10_mean=round(float(np.mean(hn)), 4), p_hit10=round((hc + 1) / 1001, 4), p_mrr=round((mc + 1) / 1001, 4))
                if dist.any():
                    dk = [kc for kc, d in zip(keyed, dist) if d]; r_obs = o['distributed_recall10']; rc = 0
                    drows = [r for r, _ in dk]; dsets = [c for _, c in dk]
                    for _ in range(1000):
                        perm = rng.permutation(len(dsets)); rc += recall10(S, list(zip(drows, [dsets[i] for i in perm]))).mean() >= r_obs
                    o['null']['p_recall10'] = round((rc + 1) / 1001, 4)
            out[cname] = o
        res['sentence'][cond] = out
        res['sentence'][cond]['detected'] = bool(out['ALL']['null']['p_hit10'] < 0.05)
        # packet level
        if cond in COND_PACKETS:
            S = sum(B[k] for k in KINDS); pkts = COND_PACKETS[cond]
            cols = {p: [ri[r] for r in packet_refs(p) if r in ri] for p in pkts}
            M = np.zeros((len(letters), len(pkts)))
            for li in range(len(letters)):
                rows_ = [i for i, o_ in enumerate(owner) if o_ == li]
                for pj, p in enumerate(pkts): M[li, pj] = S[np.ix_(rows_, cols[p])].max(axis=1).mean() if cols[p] else 0
            Z = (M - M.mean(0)) / (M.std(0) + 1e-12)
            truth = [pkts.index(L['job']) for L in letters]
            def hits(X): return int(sum(int(np.argmax(X[i])) == t for i, t in enumerate(truth)))
            def bp(k, n=21, p=1 / 7): return round(float(sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))), 6)
            hr, hz = hits(M), hits(Z)
            res['packet'][cond] = dict(raw_hits=hr, raw_p=bp(hr), z_hits=hz, z_p=bp(hz), n=len(letters),
                                       raw_modal=collections.Counter(pkts[int(np.argmax(M[i]))] for i in range(len(letters))).most_common(3),
                                       recovered=bool(bp(hz) < 0.05))
    except Exception as e:
        res['breaches'].append(f'{cond}: {type(e).__name__}: {e}')
json.dump(res, open(H / 'recover-results.json', 'w'), indent=1, ensure_ascii=False)
print(json.dumps({c: {k: (v['ALL']['all'], v['ALL']['null'], v['detected']) if isinstance(v, dict) and 'ALL' in v else v for k, v in [('s', res['sentence'].get(c, {}))]} for c in res['sentence']}, ensure_ascii=False))
print(json.dumps(res['packet'], ensure_ascii=False)); print(res['breaches'])
