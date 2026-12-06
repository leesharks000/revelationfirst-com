"""FRAME-01 (sealed: SEAL-FRAME-01.md, sha256 c7dd6a7b…): a relation extractor (relation, bearer, object) measured on held-out
NT books against MACULA's frames. The extractor sees only word forms and punctuation; its form table comes from the other books."""
import sys, csv, re, json, collections, pathlib, hashlib, unicodedata
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-FRAME-01.md').read_bytes()).hexdigest().startswith('c7dd6a7b')
NB = HERE.parents[2]
sys.path.insert(0, str(NB / 'scripts')); import rel
TSV = '/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
FINITE = {'indicative', 'subjunctive', 'imperative', 'optative'}
def root(lemma):
    l = rel.norm(lemma); return rel.ROOT.get(l, l)
def nform(w):
    w = unicodedata.normalize('NFD', w.lower()); w = ''.join(c for c in w if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^α-ως]', '', w).replace('ς', 'σ')

W = []                                                  # word rows in order
for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'):
    m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
    if m: r['book'] = m.group(1); r['vref'] = f'{m.group(1)} {m.group(2)}:{m.group(3)}'; W.append(r)
ID = {r['xml:id']: r for r in W}
BOOKS = list(dict.fromkeys(r['book'] for r in W))

def arg_root(i):
    w = ID.get(i)
    if not w: return None
    if w['class'] == 'pron' and w.get('referent'):
        ref = ID.get(w['referent'].split()[0].split(';')[0])
        if ref: return root(ref['lemma'])
    return root(w['lemma'])
def truth(book):
    """verse -> set of ('A0', rel, arg) and ('A1', rel, arg)"""
    T = collections.defaultdict(set)
    for w in W:
        if w['book'] != book or w['class'] != 'verb' or w['mood'] not in FINITE or not w['frame']: continue
        args = dict(a.split(':', 1) for a in w['frame'].split() if ':' in a)
        for k in ('A0', 'A1'):
            for i in args.get(k, '').split(';'):
                a = arg_root(i) if i and i != 'n00000000000' else None
                if a: T[w['vref']].add((k, root(w['lemma']), a))
    return T
def form_table(exclude):
    c = collections.defaultdict(collections.Counter)
    for w in W:
        if w['book'] == exclude: continue
        c[nform(w['text'])][(w['class'], w['case'], w['number'], w['person'], w['mood'], w['voice'], root(w['lemma']))] += 1
    return {f: v.most_common(1)[0][0] for f, v in c.items()}

def extract(tokens, FT):
    """tokens: list of (form, punctuation_after). Returns set of ('A0'|'A1', rel, arg)."""
    out = set(); clauses = [[]]
    for f, after in tokens:
        clauses[-1].append(f)
        if re.search(r'[.·;,:]', after or ''): clauses.append([])
    for cl in clauses:
        an = [FT.get(nform(f)) for f in cl]
        for i, a in enumerate(an):
            if not a or a[0] != 'verb' or a[4] not in FINITE: continue
            relr, num, voice = a[6], a[2], a[5]
            def nearest(pred):
                best = None
                for j, b in enumerate(an):
                    if j != i and b and pred(j, b) and (best is None or abs(j - i) < abs(best[0] - i)): best = (j, b)
                return best[1][6] if best else None
            nomin = lambda j, b: b[0] in ('noun', 'pron') and b[1] == 'nominative'
            accus = lambda j, b: b[0] in ('noun', 'pron') and b[1] == 'accusative'
            if voice == 'passive':
                o = nearest(nomin)
                bear = None
                for j in range(len(cl) - 1):
                    if nform(cl[j]) in ('υπο', 'υφ', 'υπ'):
                        b = an[j + 1] if j + 1 < len(an) else None
                        if b and b[1] == 'genitive' and b[0] in ('noun', 'pron'): bear = b[6]
                        elif j + 2 < len(an) and an[j + 2] and an[j + 2][1] == 'genitive': bear = an[j + 2][6]
            else:
                bear = nearest(lambda j, b: nomin(j, b) and (not num or not b[2] or b[2] == num) and a[3] in ('third', ''))
                o = nearest(accus)
            if bear: out.add(('A0', relr, bear))
            if o: out.add(('A1', relr, o))
    return out
def verses_of(book):
    V = collections.OrderedDict()
    for w in W:
        if w['book'] == book: V.setdefault(w['vref'], []).append((w['text'], w['after']))
    return V

if __name__ == '__main__':
    agg = collections.Counter(); per = {}; cov = collections.Counter()
    for b in BOOKS:
        FT = form_table(b); T = truth(b); c = collections.Counter()
        for v, toks in verses_of(b).items():
            for f, _ in toks:
                cov['tok'] += 1; cov['known'] += nform(f) in FT
            P = extract(toks, FT); G = T.get(v, set())
            for k in ('A0', 'A1'):
                p = {x for x in P if x[0] == k}; g = {x for x in G if x[0] == k}
                c[k + '_pred'] += len(p); c[k + '_true'] += len(g); c[k + '_hit'] += len(p & g)
        per[b] = {k: (round(c[k + '_hit'] / max(1, c[k + '_pred']), 3), round(c[k + '_hit'] / max(1, c[k + '_true']), 3)) for k in ('A0', 'A1')}
        agg.update(c)
    res = {k: dict(precision=round(agg[k + '_hit'] / agg[k + '_pred'], 3), recall=round(agg[k + '_hit'] / agg[k + '_true'], 3),
                   counts=[agg[k + '_hit'], agg[k + '_pred'], agg[k + '_true']]) for k in ('A0', 'A1')}
    res['F1'] = all(res[k]['precision'] >= 0.60 for k in ('A0', 'A1')); res['F2'] = all(res[k]['recall'] >= 0.40 for k in ('A0', 'A1'))
    res['coverage_heldout_NT'] = round(cov['known'] / cov['tok'], 3)
    FT = form_table(None); L = json.load(open(HERE / 'lxx-clean.json')); lt = lk = 0
    for name, vs in L.items():
        for ref, t in vs:
            for f in t.split():
                if nform(f): lt += 1; lk += nform(f) in FT
    res['coverage_LXX_clean'] = round(lk / lt, 3); res['by_book'] = per
    print(json.dumps({k: v for k, v in res.items() if k != 'by_book'}, ensure_ascii=False)); print('REV', per.get('REV'), 'GAL', per.get('GAL'), 'MAT', per.get('MAT'))
    json.dump(res, open(HERE / 'frame01.json', 'w'), ensure_ascii=False, indent=1)
