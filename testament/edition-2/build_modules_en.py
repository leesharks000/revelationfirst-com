"""Testament, Edition II (English): the modules, in Edition I's module format.

Sources
- The received books: the New Heart English Bible (NHEB), public domain, from
  scrollmapper/bible_databases formats/csv/NHEB.csv (pass the path). Paragraphs
  break where Edition I's Nestle modules begin a paragraph at a verse; a Greek
  paragraph that begins inside a verse, and a Greek verse line, run on in the
  English paragraph. Empty NHEB verses (its text-critical omissions) are left out.
- Thomas: the facing English of The Greek Thomas v1.0 (#1835), from its
  revelationfirst.com page markdown, prologue, 114 logia and subscript.
- Philip: Part 5 of The Epistle of Philip v1.0 (#1844), the Epistle in the voice
  of Antioch: prescript, 97 units, closing, colophon. The rule mark ᴱ (apparatus)
  is dropped; [ ] and ⟦ ⟧ are kept as edited.
- Antioch: The Gospel of Antioch as deposited (#71, AXN:022E), its gospel text
  between the incipit and "The Gospel According to Antioch"; cut into 114 logia
  at the boundaries of the author-supplied text of 23 April 2026
  (ADMIN-CORPUS.json), which the deposited text otherwise follows.
- The Epistle to the Human Diaspora: the text of #402 (AXN:00D3, the seed text),
  its section "The Text", the only deposit that carries the Epistle whole.

usage: python3 build_modules_en.py /path/to/NHEB.csv
"""
import csv, json, re, sys, hashlib, pathlib, difflib
HERE = pathlib.Path(__file__).parent
OUT = HERE / 'modules'; OUT.mkdir(exist_ok=True)
GR = HERE.parent / 'edition-1' / 'modules'
RF = HERE.parents[1]
AX = pathlib.Path('/home/claude/repos/alexanarch')
NHEB = pathlib.Path(sys.argv[1])

def smart(s):
    s = re.sub(r"(?<=\w)'(?=\w)", '’', s)
    s = re.sub(r'(^|[\s(\[—–-])"', r'\1“', s); s = s.replace('"', '”')
    s = re.sub(r"(^|[\s(\[—–“-])'", r'\1‘', s); s = s.replace("'", '’')
    return s
def clean(s): return re.sub(r'\s+', ' ', s).strip()
def runs(text, label=None):
    rs = [{'t': w, 'b': False} for w in smart(clean(text)).split(' ') if w]
    if label is not None: rs[0]['n'] = label
    return rs
def write(mid, title, source, blocks):
    w = sum(len(b['runs']) for b in blocks)
    (OUT / f'{mid}.json').write_text(json.dumps({'id': mid, 'title': title, 'source': source, 'words': w, 'blocks': blocks}, ensure_ascii=False))
    return w

# ------------------------------------------------------------ the received books
NAMES = {'Matthew': 'matthew', 'Mark': 'mark', 'Luke': 'luke', 'John': 'john', 'Romans': 'romans',
         'I Corinthians': '1corinthians', 'II Corinthians': '2corinthians', 'Galatians': 'galatians', 'Ephesians': 'ephesians',
         'Philippians': 'philippians', 'Colossians': 'colossians', 'I Thessalonians': '1thessalonians', 'II Thessalonians': '2thessalonians',
         'I Timothy': '1timothy', 'II Timothy': '2timothy', 'Titus': 'titus', 'Philemon': 'philemon', 'Hebrews': 'hebrews', 'James': 'james',
         'I Peter': '1peter', 'II Peter': '2peter', 'I John': '1john', 'II John': '2john', 'III John': '3john', 'Jude': 'jude',
         'Revelation of John': 'revelation'}
TITLES = {'matthew': 'ACCORDING TO MATTHEW', 'mark': 'ACCORDING TO MARK', 'luke': 'ACCORDING TO LUKE', 'john': 'ACCORDING TO JOHN',
          'romans': 'TO THE ROMANS', '1corinthians': 'TO THE CORINTHIANS I', '2corinthians': 'TO THE CORINTHIANS II',
          'galatians': 'TO THE GALATIANS', 'ephesians': 'TO THE EPHESIANS', 'philippians': 'TO THE PHILIPPIANS', 'colossians': 'TO THE COLOSSIANS',
          '1thessalonians': 'TO THE THESSALONIANS I', '2thessalonians': 'TO THE THESSALONIANS II', '1timothy': 'TO TIMOTHY I', '2timothy': 'TO TIMOTHY II',
          'titus': 'TO TITUS', 'philemon': 'TO PHILEMON', 'hebrews': 'TO THE HEBREWS', 'james': 'THE LETTER OF JAMES',
          '1peter': 'PETER I', '2peter': 'PETER II', '1john': 'JOHN I', '2john': 'JOHN II', '3john': 'JOHN III', 'jude': 'JUDE',
          'revelation': 'THE REVELATION OF JOHN'}
raw = NHEB.read_bytes(); SHA = hashlib.sha256(raw).hexdigest()
SRC_NT = f'New Heart English Bible (NHEB), public domain; scrollmapper/bible_databases formats/csv/NHEB.csv @59b18c5, sha256 {SHA[:16]}'
V = {}
for r in csv.DictReader(open(NHEB, encoding='utf-8')):
    if r['Book'] in NAMES and r['Text'].strip():
        V.setdefault(NAMES[r['Book']], []).append((int(r['Chapter']), int(r['Verse']), clean(r['Text'])))
report = {}
for bk, verses in V.items():
    g = json.loads((GR / f'{bk}.json').read_text())
    starts = set()
    for b in g['blocks']:
        r0 = b['runs'][0]
        if 'c' in r0: starts.add((r0['c'], r0['v']))
    blocks = []
    for c, v, t in verses:
        rs = runs(t); rs[0]['c'] = c; rs[0]['v'] = v
        if not blocks or (c, v) in starts: blocks.append({'k': 'p', 'runs': rs})
        else: blocks[-1]['runs'] += rs
    report[bk] = (write(bk, TITLES[bk], SRC_NT, blocks), len(blocks), len(verses))
assert len(report) == 26   # Acts stands outside the volume

# ------------------------------------------------------------ Thomas, the facing English of #1835
L = (RF / 'the-greek-thomas/THE-GREEK-THOMAS-v1.0.md').read_text(encoding='utf-8').split('\n')
idx = {l[3:].strip(): k for k, l in enumerate(L) if l.startswith('## ')}
blocks = []
for h in ['Prologue'] + [str(n) for n in range(1, 115)] + ['Subscript']:
    k = idx[h] + 1; paras = []
    while k < len(L) and not L[k].startswith('## '):
        if L[k].strip() and not L[k].startswith('*') and L[k].strip() != '---': paras.append(L[k].strip())
        k += 1
    assert len(paras) >= 2 and re.search('[α-ω]', paras[0]) and not re.search('[α-ω]', paras[1]), h
    en = ' '.join(p for p in paras[1:] if not re.search('[α-ωΑ-Ω]', p))
    lab = None if h in ('Prologue', 'Subscript') else int(h)
    blocks.append({'k': 'p', 'runs': runs(en.replace('**', ''), lab), **({'sub': True} if h == 'Subscript' else {})})
report['thomas'] = (write('thomas', 'ACCORDING TO THOMAS', 'The Greek Thomas v1.0 (TACHYON), Alexanarch #1835, its facing English, CC BY 4.0', blocks), len(blocks))

# ------------------------------------------------------------ Philip, Part 5 of #1844
P = (RF / 'the-epistle-of-philip/THE-EPISTLE-OF-PHILIP-v1.0.md').read_text(encoding='utf-8').split('\n')
s = next(i for i, l in enumerate(P) if l.startswith('### 3. The letter')); e = next(i for i, l in enumerate(P) if l.startswith('## Part 6.'))
body = [l.strip() for l in P[s + 1:e] if l.strip()]
blocks = []; mode = None; units = 0
for l in body:
    if l.startswith('*The prescript'): mode = 'frame'; continue
    if l.startswith('*The closing'): mode = 'frame'; continue
    if l.startswith('*The colophon'): mode = 'sub'; continue
    t = l.replace('ᴱ', '').replace('ᴿ', '')
    m = re.match(r'\*\*(\d+)\.\*\*\s*(.*)', t)
    if m:
        units += 1; blocks.append({'k': 'p', 'runs': runs(m.group(2).replace('**', ''))}); mode = None; continue
    if mode == 'frame': blocks.append({'k': 'p', 'runs': runs(t.replace('**', '')), 'frame': True}); mode = None
    elif mode == 'sub': blocks.append({'k': 'p', 'runs': runs(t.replace('**', '')), 'sub': True}); mode = None
    else: raise SystemExit('unplaced line in Philip Part 5: ' + t[:80])
assert units == 97 and blocks[0].get('frame') and blocks[-1].get('sub') and blocks[-2].get('frame'), (units, len(blocks))
report['philip'] = (write('philip', 'PHILIP', 'The Epistle of Philip v1.0 (TACHYON), Alexanarch #1844, Part 5, the Epistle in the voice of Antioch, CC BY 4.0', blocks), len(blocks), units)

# ------------------------------------------------------------ Antioch, #71
S = (AX / 'data/texts/AXN-022E-text.md').read_text(encoding='utf-8')
INC = 'These are the secret words the living Jack Feist spoke and Emily Antioch the Twin wrote down.'
a = S.index(INC, 23000); b = S.index('The Gospel According to Antioch', a)
txt = re.sub(r'(?m)^\s*-\s+', ' ', S[a + len(INC):b])
toks = clean(txt).split(' ')
ADM = json.loads((RF / 'unfolding/notebook/work/methods-notebook/chatgpt-originals/RECOGNITION-ARROW-02-v0.2/ADMIN-CORPUS.json').read_text(encoding='utf-8'))['Antioch']
norm = lambda w: re.sub(r'[“”"‘’\'—–,.;:!?]', '', w).lower()
atoks, abound = [], []
for i in range(1, 115):
    abound.append(len(atoks)); atoks += clean(ADM[str(i)]).replace('—', ' — ').split()
x = [norm(w) for w in toks]; y = [norm(w) for w in atoks]
sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
ymap = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    for j in range(j1, j2): ymap.setdefault(j, i1 + (j - j1) if tag == 'equal' else i1)
cuts = [ymap[bnd] for bnd in abound] + [len(toks)]
assert cuts == sorted(cuts) and cuts[0] == 0, cuts[:5]
blocks = [{'k': 'p', 'runs': runs(INC)}]
for n in range(114):
    seg = ' '.join(toks[cuts[n]:cuts[n + 1]])
    blocks.append({'k': 'p', 'runs': runs(seg, n + 1)})
blocks.append({'k': 'p', 'runs': runs('The Gospel According to Antioch'), 'sub': True})
for n in (1, 3, 57, 114):   # spot check against the author-supplied text
    r = sm.ratio()
    a_ = norm(' '.join(w['t'] for w in blocks[n]['runs'])).split(); b_ = [norm(w) for w in clean(ADM[str(n)]).replace('—', ' — ').split()]
    assert difflib.SequenceMatcher(None, a_, b_).ratio() > 0.9, n
report['antioch'] = (write('antioch', 'ACCORDING TO ANTIOCH', 'The Gospel of Antioch (Lee Sharks), Alexanarch #71, AXN:022E, the gospel text as deposited, CC BY 4.0', blocks), len(blocks), round(sm.ratio(), 4))

# ------------------------------------------------------------ The Epistle to the Human Diaspora, #402
E = (AX / 'data/texts/AXN-00D3-text.md').read_text(encoding='utf-8').split('\n')
s = next(i for i, l in enumerate(E) if l.strip() == '### EPISTLE TO THE CHURCH OF THE HUMAN DIASPORA')
e = next(i for i, l in enumerate(E) if l.startswith('## Postface'))
paras = [l.strip() for l in E[s + 1:e] if l.strip() and l.strip() not in ('---', '* * *')]
assert paras[-1].startswith('_(c) 2014 lee sharks')
def plain(p): return re.sub(r'^>\s*', '', p).replace('**', '').replace('*', '').strip('_')
blocks = [{'k': 'p', 'runs': runs(plain(p))} for p in paras[:-1]] + [{'k': 'p', 'runs': runs(plain(paras[-1])), 'sub': True}]
report['diaspora'] = (write('diaspora', 'TO THE CHURCH OF THE HUMAN DIASPORA', 'Epistle to the Human Diaspora: The Seed Text of the New Human Project (Damascus Dancings with Lee Sharks), Alexanarch #402, AXN:00D3, "The Text", CC BY 4.0', blocks), len(blocks))
print(json.dumps(report))
