"""GTH-01 stage 1 (SEAL-GTH-01 §2–5, sha256 ac7f8ae3…): Coptic lemma -> Greek root lexicons by Dice over aligned verses.
OT: sahidic.ot (CoptOT, CC-BY-SA 4.0) against Swete as seated. NT: sahidica.nt (© J. Warren Wells, academic use only; not seated)
against Nestle 1904 (MACULA roots). Writes gth-lex.json (lexicons, and per-verse Coptic/Greek sets for the controls)."""
import sys, io, contextlib, re, json, zipfile, collections, pathlib, hashlib
HERE = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((HERE / 'SEAL-GTH-01.md').read_bytes()).hexdigest().startswith('ac7f8ae3')
sys.argv = [sys.argv[0]]
with contextlib.redirect_stdout(io.StringIO()):
    import cfg_multi as M
sys.path.insert(0, str(HERE.parent)); import build_whole as BW
SAH = pathlib.Path('/home/claude/work-data/sah')
CONTENT = {'N', 'NPROP', 'V', 'VSTAT', 'VIMP', 'ADV', 'NUM'}

def coptic_verses(zf, book_of):
    """(node, 'c:v') -> set of content lemmas (Greek-tagged words always kept, lemma prefixed 'G:')"""
    out = collections.defaultdict(set); z = zipfile.ZipFile(zf)
    for n in z.namelist():
        node = book_of(n)
        if not node: continue
        t = z.read(n).decode('utf-8')
        for m in re.finditer(r'<verse_n ([^>]*)>([\s\S]*?)(?=<verse_n |\Z)', t):
            a = m.group(1); vn = re.search(r'vname="[^"]*?(\d+):(\d+)"', a)
            if vn: cv = f'{vn.group(1)}:{vn.group(2)}'
            else:
                ch = re.search(r'chapter="(\d+)"', t[:4000]); v = re.search(r'verse_n="(\d+)"', a)
                if not (ch and v): continue
                cv = f'{ch.group(1)}:{v.group(1)}'
            for w in re.finditer(r'<norm [^>]*>', m.group(2)):
                tag = w.group(0); pos = re.search(r'pos="([^"]+)"', tag); lem = re.search(r'lemma="([^"]+)"', tag)
                if not (pos and lem): continue
                greek = 'lang="Greek"' in tag
                if greek or pos.group(1) in CONTENT: out[(node, cv)].add(lem.group(1))
    return out

OTB = {'Genesis': 'Genesis', 'Exodus': 'Exodus', 'Leviticus': 'Leviticus', 'Numbers': 'Numbers', 'Deuteronomy': 'Deuteronomy', 'Joshua': 'Joshua',
       'Judges': 'Judges', 'Ruth': 'Ruth', 'I_Samuel': '1 Kingdoms', 'II_Samuel': '2 Kingdoms', 'I_Kings': '3 Kingdoms', 'II_Kings': '4 Kingdoms',
       'I_Chronicles': '1 Paralipomena', 'II_Chronicles': '2 Paralipomena', 'Esther': 'Esther', 'Job': 'Job', 'Psalms': 'Psalms', 'Proverbs': 'Proverbs',
       'Song_of_Solomon': 'Song of Songs', 'Isaiah': 'Isaiah', 'Jeremiah': 'Jeremiah', 'Lamentations': 'Lamentations', 'Ezekiel': 'Ezekiel', 'Daniel': 'Daniel',
       'Hosea': 'Hosea', 'Joel': 'Joel', 'Amos': 'Amos', 'Obadiah': 'Obadiah', 'Jonah': 'Jonah', 'Micah': 'Micah', 'Nahum': 'Nahum', 'Habakkuk': 'Habakkuk',
       'Zephaniah': 'Zephaniah', 'Haggai': 'Haggai', 'Zechariah': 'Zechariah', 'Tobit': 'Tobit', 'Judith': 'Judith', 'Wisdom': 'Wisdom', 'Sirach': 'Sirach',
       'Baruch': 'Baruch', 'Epistle_of_Jeremiah': 'Epistle of Jeremiah', 'II_Maccabees': '2 Maccabees'}
def ot_book(n):
    m = re.match(r'\d+_(.+?)_\d+\.tt$', n)
    return ('LXX ' + OTB[m.group(1)]) if m and m.group(1) in OTB else None
NTB = {'Matthew': 'Matthew', 'Mark': 'Mark', 'Luke': 'Luke', 'John': 'John', 'Acts': 'Acts', 'Romans': 'Romans', 'I_Corinthians': '1 Corinthians',
       'II_Corinthians': '2 Corinthians', 'Galatians': 'Galatians', 'Ephesians': 'Ephesians', 'Philippians': 'Philippians', 'Colossians': 'Colossians',
       'I_Thessalonians': '1 Thessalonians', 'II_Thessalonians': '2 Thessalonians', 'I_Timothy': '1 Timothy', 'II_Timothy': '2 Timothy', 'Titus': 'Titus',
       'Philemon': 'Philemon', 'Hebrews': 'Hebrews', 'James': 'James', 'I_Peter': '1 Peter', 'II_Peter': '2 Peter', 'I_John': '1 John', 'II_John': '2 John',
       'III_John': '3 John', 'Jude': 'Jude', 'Revelation': 'Revelation'}
def nt_book(n):
    m = re.match(r'\d+_(.+?)_\d+\.tt$', n)
    return NTB.get(m.group(1)) if m else None

# Greek side: CFG-02's units, keyed by node and c:v
GV = collections.defaultdict(set)
for b, v in M.books.items():
    node = BW.node_seat(b)
    for ref, rs in v:
        mm = re.search(r'(\d+):(\d+)$', ref)
        if mm: GV[(node, f'{int(mm.group(1))}:{int(mm.group(2))}')] |= set(rs)

def lexicon(CV):
    pairs = [(c, GV[k]) for k, c in CV.items() if k in GV and GV[k]]
    nc, ng, nj = collections.Counter(), collections.Counter(), collections.Counter()
    for C, G in pairs:
        nc.update(C); ng.update(G)
        for c in C:
            for g in G: nj[(c, g)] += 1
    best = collections.defaultdict(list)
    for (c, g), n in nj.items():
        if n < 3: continue
        d = 2 * n / (nc[c] + ng[g])
        if d >= 0.05: best[c].append((round(d, 4), g, n))
    lex = {c: sorted(v, reverse=True)[:10] for c, v in best.items()}
    return lex, len(pairs), len(CV)

if __name__ == '__main__':
    OT = coptic_verses(SAH / 'ot_TT.zip', ot_book); NT = coptic_verses(SAH / 'nt_TT.zip', nt_book)
    LO, po, vo = lexicon(OT); LN, pn, vn = lexicon(NT)
    print('OT: coptic verses', vo, 'aligned', po, 'lemmas in lexicon', len(LO))
    print('NT: coptic verses', vn, 'aligned', pn, 'lemmas in lexicon', len(LN))
    for c in ('ⲣⲱⲙⲉ', 'ⲛⲟⲩⲧⲉ', 'ϫⲟⲉⲓⲥ', 'ⲙⲟⲩ', 'ⲱⲛϩ', 'ϣⲓⲛⲉ', 'ϭⲓⲛⲉ', 'ⲣⲣⲟ', 'ⲙⲛⲧⲉⲣⲟ', 'ⲡⲉ', 'ϩⲏⲧ', 'ⲕⲁϩ', 'ⲟⲩⲟⲉⲓⲛ', 'ⲕⲁⲕⲉ', 'ϣⲏⲣⲉ', 'ⲉⲓⲱⲧ', 'ⲙⲁⲁⲩ', 'ⲥⲱⲧⲙ'):
        print(f'  {c:8} OT {LO.get(c, [])[:2]}   NT {LN.get(c, [])[:2]}')
    json.dump(dict(OT=LO, NT=LN, stats=dict(ot=[vo, po, len(LO)], nt=[vn, pn, len(LN)]),
                   ot_verses={f'{k[0]}|{k[1]}': sorted(v) for k, v in OT.items() if k[0] in ('LXX Jonah', 'LXX Ruth')}),
              open(HERE / 'gth-lex.json', 'w'), ensure_ascii=False)
