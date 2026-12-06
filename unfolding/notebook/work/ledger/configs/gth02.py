"""GTH-02 (SEAL-GTH-02, sha256 0e94abf3…; otherwise SEAL-GTH-01, ac7f8ae3…). T2 by competitive linking.
GTH-01 stage 2: the Greek Thomas by tiers; leave-one-saying-out accuracy; loan fidelity;
backoff-bias controls; coverage. Needs gth-lex.json from gth_lex.py. Writes gth01.json and gth01-thomas-greek.json."""
import sys, io, contextlib, re, json, collections, pathlib, hashlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-GTH-01.md').read_bytes()).hexdigest().startswith('ac7f8ae3')
assert hashlib.sha256((HERE / 'SEAL-GTH-02.md').read_bytes()).hexdigest().startswith('0e94abf3')
sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import cfg_multi as M
    import gth_lex as GL
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
CORP = pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
LEX = json.load(open(HERE / 'gth-lex.json'))
LO, LN = LEX['OT'], LEX['NT']
CONTENT = GL.CONTENT
COP = dict(zip('ⲁⲃⲅⲇⲉⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡⲣⲥⲧⲩⲫⲭⲯⲱ', 'αβγδεζηθικλμνξοπρστυφχψω'))
def tr(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
    return ''.join(COP.get(c, '') for c in s.replace('ϩ', ''))
def loan_root(lem):
    r = M.tag(tr(lem)); return r[0] if r else None
def lic(c):
    """Greek roots licensed for Coptic lemma c (Dice >= 0.05), OT then NT"""
    return {g for _, g, _ in LO.get(c, [])} | {g for _, g, _ in LN.get(c, [])}

# ---- Thomas, Coptic
tei = (CORP / 'coptic-gnostic/original/thomas_gospel.tei.xml').read_text(encoding='utf-8')
SAY = collections.OrderedDict()
for m in re.finditer(r'<div1 n="([^"]+)">([\s\S]*?)</div1>', tei):
    ws = []
    for w in re.finditer(r'<w ([^>]*)>', m.group(2)):
        a = w.group(1); pos = re.search(r'type="([^"]+)"', a); lem = re.search(r'lemma="([^"]+)"', a)
        if not (pos and lem): continue
        greek = 'xml:lang="Greek"' in a
        if greek or pos.group(1) in CONTENT: ws.append(dict(lemma=lem.group(1), pos=pos.group(1), greek=greek))
    SAY[m.group(1)] = ws

# ---- Thomas, Greek papyri: words with preserved/restored marks (restored letters count; SEAL §2)
lines = collections.defaultdict(list)
for l in open(CORP / 'nh-greek-witnesses/text/gospel-of-thomas-greek.txt', encoding='utf-8'):
    if '\t' in l:
        ref, t = l.rstrip('\n').split('\t', 1); lines[ref.split()[0]].append(t)
def words_of(ls):
    """per line: list of (word, preserved?)"""
    out, inside = [], False
    for t in ls:
        t = re.sub(r'\{[^}]*\}', ' ', t).replace('(', '').replace(')', '')
        ws, cur, rest = [], '', False
        for ch in t + ' ':
            if ch == '[': inside = True; continue
            if ch == ']': inside = False; continue
            if ch.isalpha():
                cur += ch; rest = rest or inside
            else:
                if cur: ws.append((cur, not rest))
                cur, rest = '', False
        out.append(ws)
    return out
def line_roots(ls):
    W = words_of(ls); R = []
    for i, ws in enumerate(W):
        rr = []
        for j, (w, p) in enumerate(ws):
            # a word broken at the line end is joined when the joined form is known and a part is not
            if j == len(ws) - 1 and i + 1 < len(W) and W[i + 1]:
                w2, p2 = W[i + 1][0]; f = M.lem.norm(w + w2)
                if f and M.LEM(f)[1] in ('form', 'stem') and M.LEM(M.lem.norm(w) or 'x')[1] not in ('form', 'stem'):
                    rr += [(r, p and p2) for r in M.tag(w + w2)]; W[i + 1] = W[i + 1][1:]; continue
            rr += [(r, p) for r in M.tag(w)]
        R.append(rr)
    return R
PAP = {p: line_roots(ls) for p, ls in lines.items()}
ORDER = {'POxy654': ['0', '1', '2', '3', '4', '5', '6', '7'], 'POxy1': ['26', '27', '28', '29', '30', '31', '32', '33'],
         'POxy655': ['24', '36', '37', '38', '39']}
EXTRA = {('POxy1', '30'): ['77']}           # 77b stands with 30 in P.Oxy. 1

def coptic_of(p, s):
    ws = list(SAY.get(s, []))
    for x in EXTRA.get((p, s), []): ws += SAY.get(x, [])
    return ws
def score(ws, roots):
    G = {r for r, _ in roots}; n = 0
    for w in ws:
        L = lic(w['lemma'])
        if w['greek']:
            lr = loan_root(w['lemma'])
            if lr: L = L | {lr}
        n += bool(L & G)
    return n
def align(p):
    """monotone segmentation of the papyrus's lines over its ordered sayings (spans may be empty)"""
    L = PAP[p]; S = ORDER[p]; n, k = len(L), len(S)
    best = {(0, 0): (0, None)}
    for j in range(1, k + 1):
        for i in range(0, n + 1):
            cand = []
            for h in range(0, i + 1):
                if (h, j - 1) in best:
                    roots = [r for x in L[h:i] for r in x]
                    cand.append((best[(h, j - 1)][0] + score(coptic_of(p, S[j - 1]), roots), h))
            if cand: best[(i, j)] = max(cand)
    spans, i = {}, n
    for j in range(k, 0, -1):
        h = best[(i, j)][1]; spans[S[j - 1]] = (h, i); i = h
    return spans
SPANS = {p: align(p) for p in PAP}
ALIGNED = []                                      # (papyrus, saying, roots with marks)
for p, sp in SPANS.items():
    for s, (h, i) in sp.items():
        roots = [r for x in PAP[p][h:i] for r in x]
        if roots: ALIGNED.append((p, s, roots, (h + 1, i)))

def dice(c, g):
    return max([d for d, gg, _ in LO.get(c, []) if gg == g] + [d for d, gg, _ in LN.get(c, []) if gg == g] + [0])
def learn_T2(skip=None):
    votes = collections.defaultdict(collections.Counter); best = collections.defaultdict(float)
    for p, s, roots, _ in ALIGNED:
        if s == skip: continue
        G = {r for r, _ in roots}; cand = []
        for t, w in enumerate(coptic_of(p, s)):
            c = w['lemma']
            if w['greek']:
                lr = loan_root(c)
                if lr and lr in G: cand.append((1.0, t, c, lr))
            for g in lic(c) & G: cand.append((dice(c, g), t, c, g))
        usedt, usedg = set(), set()
        for d, t, c, g in sorted(cand, key=lambda x: (-x[0], x[1], x[3])):
            if t in usedt or g in usedg: continue
            usedt.add(t); usedg.add(g); votes[c][g] += 1; best[(c, g)] = max(best[(c, g)], d)
    return {c: max(v, key=lambda g: (v[g], best[(c, g)], g)) for c, v in votes.items()}
def retro(w, T2):
    c = w['lemma']
    if c in T2: return T2[c], 'T2'
    if w['greek']:
        lr = loan_root(c)
        if lr: return lr, 'T3'
    if c in LO: return LO[c][0][1], 'T4-OT'
    if c in LN: return LN[c][0][1], 'T4-NT'
    return None, 'unresolved'

out = {'alignment': [dict(papyrus=p, saying=s, lines=f'{a}–{b}', roots=len(r), preserved=sum(x for _, x in r)) for p, s, r, (a, b) in ALIGNED]}
# ---- 6.1 leave one saying out
agg = collections.Counter(); bytier = collections.defaultdict(collections.Counter); rows = []
for p, s, roots, _ in ALIGNED:
    T2 = learn_T2(skip=s); P = collections.defaultdict(set)
    for w in coptic_of(p, s):
        g, t = retro(w, T2)
        if g: P[g].add(t)
    R = {r for r, _ in roots}; Rp = {r for r, x in roots if x}
    hit = set(P) & R
    agg['pred'] += len(P); agg['true'] += len(R); agg['hit'] += len(hit); agg['true_pres'] += len(Rp); agg['hit_pres'] += len(set(P) & Rp)
    for g, ts in P.items():
        t = sorted(ts)[0]; bytier[t]['pred'] += 1; bytier[t]['hit'] += g in R
    rows.append(dict(papyrus=p, saying=s, pred=len(P), true=len(R), hit=len(hit), hits=sorted(hit)))
loo = dict(precision=round(agg['hit'] / max(1, agg['pred']), 3), recall=round(agg['hit'] / max(1, agg['true']), 3),
           recall_preserved=round(agg['hit_pres'] / max(1, agg['true_pres']), 3), counts=dict(agg),
           by_tier={t: dict(v, precision=round(v['hit'] / max(1, v['pred']), 3)) for t, v in bytier.items()}, sayings=rows)
out['LOO'] = loo; out['G1'] = loo['recall'] >= 0.30
print('LOO', {k: v for k, v in loo.items() if k != 'sayings'}); print('G1', out['G1'])
# ---- 6.2 loan fidelity
lf = collections.Counter()
for p, s, roots, _ in ALIGNED:
    R = {r for r, _ in roots}
    for w in coptic_of(p, s):
        if w['greek'] and w['pos'] not in ('PTC', 'CONJ'):
            lr = loan_root(w['lemma'])
            if lr: lf['loans'] += 1; lf['found'] += lr in R
lf2 = collections.Counter()
for p, s, roots, _ in ALIGNED:
    R = {r for r, _ in roots}
    for w in coptic_of(p, s):
        if w['greek']:
            lr = loan_root(w['lemma'])
            if lr: lf2['loans'] += 1; lf2['found'] += lr in R
out['loan_fidelity'] = dict(content=dict(lf, share=round(lf['found'] / max(1, lf['loans']), 3)), all=dict(lf2, share=round(lf2['found'] / max(1, lf2['loans']), 3)))
out['G2'] = lf2['found'] / max(1, lf2['loans']) >= 0.60
print('loan fidelity', out['loan_fidelity'], 'G2', out['G2'])
# ---- 6.3 controls: Jonah, Ruth; lexicon rebuilt without the book; attachment as COMP's (rare df <= 100, >= 2 shared)
OTV = GL.coptic_verses(GL.SAH / 'ot_TT.zip', GL.ot_book)
RARE = lambda r: M.df.get(r, 0) <= 100
occ = collections.defaultdict(list); NODE = []
for b, v in M.books.items():
    node = BW.node_seat(b)
    for i, (_, rs) in enumerate(v):
        k = len(NODE); NODE.append(node)
        for r in set(rs):
            if RARE(r): occ[r].append(k)
ctrl = {}
for book in ('LXX Jonah', 'LXX Ruth'):
    Lo, _, _ = GL.lexicon({k: v for k, v in OTV.items() if k[0] != book})
    res = {}
    for name, L in (('OT lexicon', Lo), ('NT lexicon', LN)):
        att = collections.Counter(); cov = collections.Counter(); n = 0
        for (b, cv), C in OTV.items():
            if b != book: continue
            G = {L[c][0][1] for c in C if c in L}; n += 1
            cnt = collections.Counter(k for g in G if RARE(g) for k in occ[g])
            for k, x in cnt.items():
                if x >= 2: att[NODE[k]] += 1
        top = att.most_common(5)
        res[name] = dict(verses=n, top=top, holds=bool(top) and top[0][0] == book)
    ctrl[book] = res
    print(book, {k: (v['top'][:3], v['holds']) for k, v in res.items()})
out['controls'] = ctrl
out['B1'] = all(ctrl[b]['OT lexicon']['holds'] for b in ctrl); out['B2'] = all(ctrl[b]['NT lexicon']['holds'] for b in ctrl)
print('B1', out['B1'], 'B2', out['B2'])
# ---- the Greek Thomas and coverage (all of T2 learned; T1 where a papyrus span exists)
T2 = learn_T2(); cov = collections.Counter(); TG = {}
T1 = {s: roots for _, s, roots, _ in ALIGNED}
for s, ws in SAY.items():
    seq = []
    for w in ws:
        g, t = retro(w, T2); cov[t] += 1
        seq.append(dict(coptic=w['lemma'], pos=w['pos'], loan=w['greek'], greek=g, tier=t))
    TG[s] = dict(coptic=seq, papyrus=[dict(root=r, preserved=x) for r, x in T1.get(s, [])])
out['coverage'] = dict(cov); out['T2_pairs'] = len(T2)
print('coverage', dict(cov), 'T2 pairs', len(T2))
json.dump(out, open(HERE / 'gth02.json', 'w'), ensure_ascii=False, indent=1)
json.dump(dict(note='Greek Thomas by rule (SEAL-GTH-01, SEAL-GTH-02). Not a literary text. Tiers: T1 papyrus (preserved/restored marked), T2 Thomas\'s own correspondences, T3 loans, T4-OT backoff (CoptOT, CC-BY-SA), T4-NT backoff (Sahidica, (c) J. Warren Wells, academic use only, not seated).',
               sayings=TG), open(HERE / 'gth02-thomas-greek.json', 'w'), ensure_ascii=False, indent=1)
