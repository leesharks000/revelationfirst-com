"""Our own lemmatizer to ROOT for texts whose seats carry no lemmas (Swete's Septuagint, Philo, Josephus).
The author's ruling, 5 Dec 2026: build our own; no outside lemma data. Trained only on MACULA (Nestle 1904, CC BY 4.0),
the same tagging rel.py's ROOT is built from, and measured on the New Testament book by book, held out.

Three steps for a word form:
 1. a form seen in MACULA -> its ROOT (majority);
 2. else strip an inflectional ending (longest first; then an augment) and look the stem up among MACULA's stems;
 3. else a new root '~stem', consistent across every corpus so the Septuagint, Philo and Josephus can still meet.
Words MACULA classes as function words are dropped; unseen short forms are dropped.
"""
import sys, pathlib, csv, re, collections, unicodedata as U
HERE = pathlib.Path(__file__).resolve().parent
NB = HERE.parents[2]
sys.path.insert(0, str(NB / 'scripts')); sys.path.insert(0, str(NB / 'work'))
import rel, paths

def norm(t):
    t = U.normalize('NFD', t)
    t = ''.join(c for c in t if not U.combining(c)).lower().replace('ς', 'σ')
    return re.sub(r'[^α-ω]', '', t)

ENDINGS = sorted(set('''
ομενοι ομενων ομενουσ ομεναι ομενασ ομενη ομενησ ομενον ομενοσ ομενου ομενω ομενα ομενε
μενοι μενων μενουσ μεναι μενασ μενη μενησ μενον μενοσ μενου μενω μενα
οντεσ οντων ουσιν ουσαι ουσων ουσα ουσησ ουση ουσαν οντα οντοσ οντι ουντεσ ουντων ουντα
αντεσ αντων ασαι ασων ασα ασησ αντα αντοσ αντι εντεσ εντων εντα εντοσ εισα εισησ
ησομαι ησεται ησονται ησομεθα ησεσθε ησεσθαι ησασθαι ησαμενοσ ηθησαν ηθησεται ηθησονται ηθηναι ηθεισ ηθεντεσ ηθη
θησομαι θησεται θησονται θηναι θεισ θεντεσ θησαν θη
σομαι σεται σονται σεσθαι σασθαι σαμενοσ σαμενοι σασθε σατε σαντεσ σαντων σαντα σασ σασα σαι σαν σεν σε σω σει σουσιν σουσι σετε σομεν σοντ
ομαι εται ονται ομεθα εσθε εσθαι ου οισ ησ αισ ων ουσ ασ ειν ουσι ουσιν ετε ομεν ει εισ ε ω ον οσ οι αι α η ησ ιν σιν σι εσ ι υ
ατοσ ατι ατα ατων ασι ασιν εωσ εων εισ ευσ εα εωσ ηματα ηματοσ ηματι ηματων ημα
'''.split()), key=lambda e: (-len(e), e))

def strip(f):
    for e in ENDINGS:
        if f.endswith(e) and len(f) - len(e) >= 3:
            return f[:-len(e)]
    return f

def strip_aug(s):
    return s[1:] if s.startswith('ε') and len(s) >= 5 else s

TSV = pathlib.Path(paths.CORPORA) / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
CONTENT = ('noun', 'verb', 'adj', 'adv')

def load_macula():
    rows = []
    for r in csv.DictReader(open(TSV, encoding='utf-8'), delimiter='\t'):
        m = re.match(r'(\w+) ', r['ref'])
        if not m: continue
        f = norm(r['text']); l = rel.norm(r['lemma'])
        rows.append((rel.BK[m.group(1)], f, rel.ROOT.get(l, l), r['class'] in CONTENT))
    return rows

class Lemmatizer:
    def __init__(self, rows):
        fr = collections.defaultdict(collections.Counter); stop = collections.Counter(); cont = collections.Counter()
        sr = collections.defaultdict(collections.Counter)
        for b, f, root, c in rows:
            if c:
                fr[f][root] += 1; cont[f] += 1
                s = strip(f); sr[s][root] += 1; sr[strip_aug(s)][root] += 1
            else:
                stop[f] += 1
        self.F2R = {f: c.most_common(1)[0][0] for f, c in fr.items()}
        self.STOP = {f for f in stop if stop[f] > cont.get(f, 0)}
        self.S2R = {}
        for s, c in sr.items():
            root, n = c.most_common(1)[0]
            if len(s) >= 3 and n / sum(c.values()) >= 0.7: self.S2R[s] = root
    def __call__(self, f):
        """-> (root, how) or (None, 'stop')"""
        if f in self.STOP or len(f) < 3: return None, 'stop'
        if f in self.F2R: return self.F2R[f], 'form'
        s = strip(f)
        if s in self.S2R: return self.S2R[s], 'stem'
        sa = strip_aug(s)
        if sa in self.S2R: return self.S2R[sa], 'stem'
        if len(s) >= 4: return '~' + s, 'new'
        return None, 'short'

if __name__ == '__main__':
    rows = load_macula()
    books = sorted({b for b, *_ in rows})
    tot = collections.Counter(); ok = collections.Counter()
    for b in books:
        L = Lemmatizer([r for r in rows if r[0] != b])
        for bb, f, root, c in rows:
            if bb != b or not c: continue
            got, how = L(f)
            tot[how] += 1
            if got == root: ok[how] += 1
    n = sum(tot.values())
    print('held out book by book; content tokens', n)
    for how in ('form', 'stem', 'new', 'stop', 'short'):
        print(f'{how:6} {tot[how]:6} ({100*tot[how]/n:5.1f}%)  correct {ok[how]:6} ({100*ok[how]/max(1,tot[how]):5.1f}%)')
    print('overall correct', sum(ok.values()), f'{100*sum(ok.values())/n:.1f}%')
