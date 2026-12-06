"""APERTURE-02 (sealed: SEAL-APERTURE-02.md, sha256 e1b1292957dfebead125ef21e8906722bc3b8b8820d33ed37c78b010b756e59d)."""
import re, json, math, glob, pathlib, hashlib, unicodedata, collections
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256(open(H / 'SEAL-APERTURE-02.md', 'rb').read()).hexdigest() == 'e1b1292957dfebead125ef21e8906722bc3b8b8820d33ed37c78b010b756e59d'
C = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/text')
st = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('ς', 'σ')
toks = {}
for f in C.glob('*.txt'):
    for l in open(f, encoding='utf-8'):
        if '\t' not in l: continue
        r, t = l.rstrip('\n').split('\t', 1); b, cv = r.rsplit(' ', 1); ch = int(cv.split(':')[0])
        toks.setdefault((b, ch), []).extend(re.findall(r'[α-ω]+', st(t)))
freq = collections.Counter(w for v in toks.values() for w in v); STOP = {w for w, _ in freq.most_common(150)}
where = collections.defaultdict(set)
for k, v in toks.items():
    for i in range(len(v) - 2):
        g = tuple(v[i:i + 3])
        if any(w not in STOP for w in g): where[g].add(k)
pairs = collections.Counter(); ex = collections.defaultdict(list)
for g, ks in where.items():
    if len(ks) == 2:
        a, b = sorted(ks)
        if a[0] == b[0]: pairs[(a[0], a[1], b[1])] += 1; ex[(a[0], a[1], b[1])].append(' '.join(g))
res = {}
for book, n in (('John', 21), ('Rev', 22), ('Matt', 28), ('Mark', 16), ('Luke', 24)):
    rows = []
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            c = pairs[(book, i, j)]; s = c * 1000 / math.sqrt(len(toks[(book, i)]) * len(toks[(book, j)]))
            rows.append((s, i, j, c))
    rows.sort(reverse=True); rank = [(i, j) for _, i, j, _ in rows].index((1, n)) + 1
    fl = next(r for r in rows if (r[1], r[2]) == (1, n))
    res[book] = dict(pairs=len(rows), first_last=dict(score=round(fl[0], 3), count=fl[3], rank=rank, percentile=round(100 * (1 - (rank - 1) / len(rows)), 1), phrases=sorted(ex[(book, 1, n)])),
                     top5=[dict(pair=f'{i}-{j}', score=round(s, 3), count=c) for s, i, j, c in rows[:5]])
cal = res['Rev']['first_last']['percentile'] >= 95
res['calibrates'] = cal; res['H_John'] = (res['John']['first_last']['percentile'] >= 95) if cal else None
json.dump(res, open(H / 'aperture02.json', 'w'), ensure_ascii=False, indent=1)
for b in ('John', 'Rev', 'Matt', 'Mark', 'Luke'): print(b, {k: v for k, v in res[b]['first_last'].items() if k != 'phrases'}, res[b]['first_last']['phrases'][:12], res[b]['top5'][:3])
print('calibrates', cal, 'H', res['H_John'])
