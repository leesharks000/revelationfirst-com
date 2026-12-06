"""CFG-02: the configuration finder across corpora: the New Testament (MACULA roots), Swete's Septuagint, Philo and
Josephus (roots by lem.py, our own lemmatizer). Undirected. Same instrument as cfg.py v0.3 (greedy boxes; a null that
permutes each book's rare roots within frequency bins). Sealed beforehand: SEAL-CFG-02.md.
The scrolls (Hebrew) are not in this run."""
import sys, pathlib, csv, re, math, random, collections, json, itertools, glob
HERE = pathlib.Path(__file__).resolve().parent
NB = HERE.parents[2]
sys.path.insert(0, str(NB / 'scripts')); sys.path.insert(0, str(NB / 'work')); sys.path.insert(0, str(HERE))
import rel, paths, lem

W = 3; DFMAX = 80; T = 18.0; NULLS = 10
C = pathlib.Path(paths.CORPORA)

units = collections.OrderedDict()   # book -> [(ref, [roots in order])]
corpus_of = {}
# New Testament: MACULA roots directly
for r in csv.DictReader(open(C / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
    if not m or r['class'] not in lem.CONTENT: continue
    b = 'NT:' + rel.BK[m.group(1)]; ref = f'{m.group(2)}:{m.group(3)}'
    L = units.setdefault(b, []); corpus_of[b] = 'NT'
    if not L or L[-1][0] != ref: L.append((ref, []))
    l = rel.norm(r['lemma']); L[-1][1].append(rel.ROOT.get(l, l))
LEM = lem.Lemmatizer(lem.load_macula())
NEWKEY = lambda s: '~' + lem.strip_aug(s)[:6]          # unseen forms: trunc6 (recall 43%, purity 96.5% on held-out NT)
cover = collections.Counter()
def tag(text):
    out = []
    for w in text.split():
        f = lem.norm(w)
        if not f: continue
        root, how = LEM(f)
        cover[how] += 1
        if root is None: continue
        if how == 'new': root = NEWKEY(lem.strip(f))
        out.append(root)
    return out
def load(corpus, pattern, name_of):
    for fn in sorted(glob.glob(str(C / pattern))):
        b = f'{corpus}:{name_of(pathlib.Path(fn).stem)}'
        corpus_of[b] = corpus; L = units.setdefault(b, [])
        for line in open(fn, encoding='utf-8'):
            if '\t' not in line: continue
            ref, t = line.rstrip('\n').split('\t', 1)
            L.append((ref.split(' ')[-1], tag(t)))
load('LXX', 'lxx-swete/text/*.txt', lambda s: s.split('-', 1)[1])
load('PHILO', 'philo/text/*.txt', lambda s: s.split('-', 1)[1])
load('JOS', 'josephus/text/*.txt', lambda s: s)
books = units
N = sum(len(v) for v in books.values())
df = collections.Counter(r for v in books.values() for _, rs in v for r in set(rs))
rare = {r for r, n in df.items() if 2 <= n <= DFMAX}
occ = collections.defaultdict(list)
for b, v in books.items():
    for i, (_, rs) in enumerate(v):
        for r in set(rs) & rare: occ[r].append((b, i))
w8 = lambda r: math.log(N / df[r])
BINS = collections.defaultdict(list)
for r in rare: BINS[min(7, int(math.log2(df[r])))].append(r)
rank = {b: n for n, b in enumerate(books)}

def relabel_map(rng):
    M = {}
    for b in books:
        m = {}
        for k, L in BINS.items():
            P = L[:]; rng.shuffle(P); m.update(zip(L, P))
        M[b] = m
    return M

def member_hits(relabel=None):
    oc = occ
    if relabel:
        oc = collections.defaultdict(list)
        for r, L in occ.items():
            for (b, i) in L: oc[relabel[b][r]].append((b, i))
    hits = collections.defaultdict(list)
    for r, L in oc.items():
        L = sorted(L, key=lambda x: (rank[x[0]], x[1]))
        for a in range(len(L)):
            b1, i1 = L[a]
            for c in range(a + 1, len(L)):
                b2, i2 = L[c]
                if b1 != b2: hits[(b1, b2)].append((i1, i2, r))
    return hits

def links(hits, keep=False):
    out = {}
    for pair, H in hits.items():
        H.sort(); boxes = []; active = []
        for h in H:
            active = [bx for bx in active if h[0] - bx[0] <= W - 1]
            for bx in active:
                if max(bx[3], h[1]) - min(bx[2], h[1]) <= W - 1 and all(h[2] != g[2] for g in bx[4]):
                    bx[1] = max(bx[1], h[0]); bx[2] = min(bx[2], h[1]); bx[3] = max(bx[3], h[1]); bx[4].append(h); break
            else:
                nb = [h[0], h[0], h[1], h[1], [h]]; boxes.append(nb); active.append(nb)
        res = []
        for bx in boxes:
            rs = {h[2] for h in bx[4]}
            if len(rs) < 2: continue
            sc = sum(w8(r) for r in rs)
            if sc < T: continue
            res.append((bx[0], bx[1], bx[2], bx[3], sorted(rs), round(sc, 1)) if keep else 1)
        if res: out[pair] = res
    return out

if __name__ == '__main__':
    print('units', N, 'books', len(books), 'rare roots', len(rare), 'coverage', dict(cover), flush=True)
    obs = links(member_hits(), keep=True)
    random.seed(20261205)
    nul = collections.defaultdict(float)
    for s in range(NULLS):
        for p, v in links(member_hits(relabel_map(random))).items(): nul[p] += len(v) / NULLS
        print('null', s, flush=True)
    rows = []
    for p in set(obs) | set(nul):
        o = len(obs.get(p, [])); e = nul.get(p, 0.0)
        rows.append(dict(X=p[0], Y=p[1], cx=corpus_of[p[0]], cy=corpus_of[p[1]], nx=len(books[p[0]]), ny=len(books[p[1]]),
                         obs=o, exp=round(e, 2), excess=round(o - e, 1), ratio=round((o + 0.5) / (e + 0.5), 2)))
    rows.sort(key=lambda r: -r['ratio'])
    json.dump(dict(params=dict(W=W, DFMAX=DFMAX, T=T, NULLS=NULLS, N=N, rare=len(rare)), coverage=dict(cover), pairs=rows),
              open(HERE / 'cfg04-multi.json', 'w'), ensure_ascii=False, indent=0)
    with open(HERE / 'cfg04-multi-links.jsonl', 'w', encoding='utf-8') as f:
        for p, v in obs.items():
            for (x0, x1, y0, y1, rs, sc) in v:
                f.write(json.dumps(dict(X=p[0], x=f'{books[p[0]][x0][0]}–{books[p[0]][x1][0]}', Y=p[1],
                                        y=f'{books[p[1]][y0][0]}–{books[p[1]][y1][0]}', members=rs, score=sc), ensure_ascii=False) + '\n')
    print('done', sum(len(v) for v in obs.values()), round(sum(nul.values()), 1))
