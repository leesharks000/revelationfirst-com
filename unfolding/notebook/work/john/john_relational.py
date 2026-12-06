"""JOHN-REL-01 (post hoc, unsealed; 6 December 2026; the L configurations added the same day for JOHN-WORKING J5.5 and J5.7). John against Philo and the scrolls, read by configuration, not by word.
A configuration is a set of slots that must all stand in one window: NT verse with its neighbours; a Philo section;
a Septuagint verse with its neighbours (NT and LXX: 2 either side, 5 verses); a non-biblical scroll line with its neighbours (3 lines, same scroll). Every unit of every
corpus is read on the same rule. Expected = windows x product of slot rates (independence); obs/exp reported with loci.
Greek slots are regexes on accent-stripped forms; Hebrew slots are ETCBC lexemes (glex, points stripped); the P configurations are Greek only (דבר and כהן are not λόγος and ἀρχιερεύς).
Seat caution: the Philo text files interleave the critical apparatus with the sections; apparatus Greek can enter a window."""
import re, glob, json, pathlib, pickle, unicodedata, collections, math
CORP = pathlib.Path('/home/claude/repos/alexanarch/data/corpora'); DSS = pathlib.Path(__file__).resolve().parents[1] / 'dss'
st = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower().replace('ς', 'σ')
G = {  # Greek slots
 'LOGOS': r'λογ(οσ|ου|ω|ον)', 'THEOS': r'θε(οσ|ου|ω|ον)', 'ARCHE': r'αρχ(η|ησ|ην)', 'LIGHT': r'φω(σ|τοσ|τι|τα|των)|φωτιζ\w*',
 'LIFE': r'ζω(η|ησ|ην)', 'DARK': r'σκοτ(ια|ιασ|οσ|ουσ|ει|ια)', 'KOSMOS': r'κοσμ(οσ|ου|ω|ον)', 'FIRST': r'πρωτογον\w*|μονογεν\w*',
 'HIGHPR': r'αρχιερε\w*', 'SHEPH': r'ποιμ(ην|ενοσ|ενα|ενι|ενεσ|ενων)|ποιμαιν\w*|ποιμαν\w*|εποιμ\w*', 'MANNA': r'μαννα|μαν', 'BREAD': r'αρτ(οσ|ου|ω|ον|οι|ουσ|ων)',
 'HEAVEN': r'ουραν\w*', 'SPRING': r'πηγ\w*', 'WATER': r'υδ(ωρ|ατοσ|ατι|ατα|ασι|ατων)', 'PARAKL': r'παρακλητ\w*', 'SWORD': r'ρομφαι\w*',
 'FLAME': r'φλογ\w*|φλοξ|πυρ|πυροσ|πυρι|πυρινη\w*', 'TENT': r'σκην\w*|εσκηνωσ\w*', 'GLORY': r'δοξ(α|ησ|αν|η)', 'NAME': r'ονομ(α|ατοσ|ατι)',
 'TRUTH': r'αληθει(α|ασ|αν)', 'SPIRIT': r'πνευμ(α|ατοσ|ατι|ατα|ατων)', 'ERROR': r'πλαν(η|ησ|ην)|πλανω\w*|πλανα\w*|πλανη\w*',
 'WALK': r'περιπατ\w*', 'DO': r'ποι(ει|ω|ων|ουν|ησ|ουσ|ειν|ηθ|ουμ)\w*|εποι\w*|πεποι\w*', 'LIE': r'ψευδ\w*|ψευσ\w*', 'SONS': r'υι(οι|ουσ|ων|οισ)',
 'VINE': r'αμπελ\w*', 'MOUTH': r'στοματ\w*|στομα', 'TREE': r'ξυλ(ον|ου|ω)', 'PARAD': r'παραδεισ\w*', 'SUN': r'ηλι(οσ|ου|ω|ον)',
 'SHEEP': r'προβατ\w*', 'VOICE': r'φων(η|ησ|ην)', 'ONE': r'εισ|ενα|ενοσ|μια|εν', 'OPEN': r'ανοιγ\w*|ηνοιξ\w*|ανεωξ\w*|ηνεωχ\w*|ανεωχ\w*', 'GRAVE': r'μνημ(α|ατα|ατων|ασι|ει\w*)|ταφ(οσ|ου|ουσ|οι|ων)',
 'PIERCE': r'εκκεντ\w*|εξεκεντ\w*', 'SEE': r'οψ(ονται|εται|εσθε)|ορα\w*|ιδ\w*|ειδ\w*|επιβλεψ\w*|βλεψ\w*', 'RIVER': r'ποταμ\w*', 'LIVE': r'ζων|ζωντ\w*|ζωσ(α|ησ|αν)',
 'SEEK': r'ζητ\w*|εζητ\w*', 'LOVE': r'αγαπ\w*|ηγαπ\w*|φιλ(ω|ει|εισ)', 'HOLD': r'κρατ\w*|εκρατ\w*|απτ\w*|αψ\w*|ηψ\w*', 'BRANCH': r'κλημα\w*|βοτρυ\w*', 'PRESS': r'ληνο\w*|ληνω|ληνον', 'HIDDEN': r'κεκρυμμ\w*|κρυπτ\w*'}
GR = {k: re.compile('^(' + v + ')$') for k, v in G.items() if v}
H = {'SPIRIT': {'רוח'}, 'TRUTH': {'אמת'}, 'LIGHT': {'אור'}, 'DARK': {'חשך'}, 'SONS': {'בן'}, 'WALK': {'הלך'}, 'DO': {'עשה'},
     'ERROR': {'עול', 'עולה', 'תעה'}, 'LIE': {'שקר'}, 'SPRING': {'מקור'}, 'WATER': {'מים'}, 'BREAD': {'לחם'}, 'SWORD': {'חרב'}, 'FLAME': {'אש', 'להב', 'להבה'},
     'SHEPH': {'רעה'}, 'HIGHPR': {'כהן'}, 'NAME': {'שם'}, 'LOGOS': {'דבר'}, 'THEOS': {'אל', 'אלהים'}, 'GLORY': {'כבוד'}, 'LIFE': {'חיים', 'חי'}}
CONF = [  # (id, slots, what it is)
 ('P1', ('LOGOS', 'THEOS', 'ARCHE'), 'the Logos, God, the beginning (John 1:1-2)'),
 ('P2', ('LOGOS', 'KOSMOS'), 'the Logos and the world (John 1:10)'),
 ('P3', ('LOGOS', 'LIGHT'), 'the Logos and light (John 1:4-9)'),
 ('P4', ('LOGOS', 'FIRST'), 'the Logos firstborn or only-begotten (John 1:14, 18)'),
 ('P5', ('LOGOS', 'HIGHPR'), 'the Logos as high priest'),
 ('P6', ('LOGOS', 'SHEPH'), 'the Logos as shepherd (John 10)'),
 ('P7', ('MANNA', 'BREAD', 'HEAVEN'), 'manna, bread, heaven (John 6:31-33)'),
 ('P7b', ('MANNA', 'LOGOS'), 'manna as Logos'),
 ('P8', ('SPRING', 'WATER', 'LIFE'), 'spring of the water of life (John 4:14; Rev 7:17, 21:6)'),
 ('P8b', ('SPRING', 'LOGOS'), 'the Logos as spring'),
 ('P9', ('PARAKL',), 'the paraclete'),
 ('P10', ('LOGOS', 'SWORD'), 'the Logos and the ῥομφαία (Rev 19:13-15)'),
 ('P10b', ('LOGOS', 'SWORD', 'FLAME'), 'the Logos, the ῥομφαία, flame (Rev 19:12-15; Gen 3:24)'),
 ('P11', ('LOGOS', 'NAME', 'THEOS'), 'the name: the Logos of God (Rev 19:13)'),
 ('P14', ('SWORD', 'MOUTH'), 'the ῥομφαία from the mouth (Rev 1:16, 2:16, 19:15, 19:21)'),
 ('P15', ('TREE', 'LIFE', 'PARAD'), 'the tree of life in paradise (Gen 2-3; Rev 2:7)'),
 ('P16', ('SWORD', 'FLAME', 'SUN'), 'the flaming ῥομφαία and the sun (Rev 1:14-16; Philo Cher 26)'),

 ('L1', ('SHEPH', 'SHEEP', 'VOICE'), 'the shepherd, the sheep, the voice (John 10:3-4, 16, 27)'),
 ('L1b', ('SHEPH', 'SHEEP', 'ONE'), 'one shepherd, one flock (John 10:16; Ezek 34:23, 37:24)'),
 ('L2', ('SHEPH', 'WATER', 'LIFE'), 'the shepherd leads to the water of life (Rev 7:17; Ps 22 LXX)'),
 ('L3', ('OPEN', 'GRAVE'), 'the graves opened (Ezek 37:12-13; John 5:28, 11:38-44)'),
 ('L4', ('PIERCE', 'SEE'), 'they will see whom they pierced (John 19:37; Rev 1:7; Zech 12:10)'),
 ('L5', ('RIVER', 'WATER', 'LIVE'), 'rivers of living water (John 7:38; Zech 14:8; Rev 22:1)'),
 ('L5b', ('RIVER', 'WATER', 'LIFE'), 'the river of the water of life (Rev 22:1)'),
 ('L6', ('MANNA', 'BREAD'), 'manna and bread (John 6:31, 49, 58; Exod 16)'),
 ('L6b', ('MANNA', 'HIDDEN'), 'the hidden manna (Rev 2:17)'),
 ('L7', ('SEEK', 'LOVE', 'HOLD'), 'seeking the beloved and holding (Song 3:1-4; John 20:15-17)'),
 ('L8', ('VINE', 'FLAME'), 'the vine and the fire (John 15:6; Ezek 15:4-6; Rev 14:18)'),
 ('L8b', ('VINE', 'BRANCH'), 'the vine and its branches or clusters (John 15:2-6; Rev 14:18)'),
 ('L8c', ('VINE', 'PRESS'), 'the vine and the winepress (Rev 14:19; Isa 63:2-3)'),
 ('P12', ('LOGOS', 'TENT', 'GLORY'), 'the Logos tents, glory (John 1:14)'),
 ('P13', ('LOGOS', 'LIFE'), 'the Logos and life (John 1:4; 1 John 1:1)'),
 ('S1', ('SPIRIT', 'TRUTH'), 'spirit and truth (John 4:23-24, 14:17; 1 John 4:6)'),
 ('S2', ('SPIRIT', 'TRUTH', 'ERROR'), 'the spirit of truth and the spirit of error (1 John 4:6; 1QS III-IV)'),
 ('S3', ('LIGHT', 'DARK'), 'light and darkness (John 1:5, 3:19, 8:12, 12:35)'),
 ('S4', ('SONS', 'LIGHT'), 'sons of light (John 12:36)'),
 ('S5', ('WALK', 'DARK'), 'walking in darkness (John 8:12, 12:35; 1 John 1:6, 2:11)'),
 ('S5b', ('WALK', 'LIGHT'), 'walking in the light (John 11:9-10; 1 John 1:7; Rev 21:24)'),
 ('S6', ('DO', 'TRUTH'), 'doing the truth (John 3:21; 1 John 1:6)'),
 ('S7', ('DO', 'LIE'), 'doing the lie (Rev 21:27, 22:15)'),
 ('S8', ('TRUTH', 'LIGHT'), 'truth and light (John 3:21)'),
 ('S9', ('SPIRIT', 'ERROR'), 'spirit(s) of error, deceiving spirits (1 John 4:6; Rev 16:13-14)')]
def tok(t): return [w for w in re.findall(r'[Ͱ-Ͽἀ-῿]+', st(t))]
def gslots(t):
    return {k for w in tok(t) for k, r in GR.items() if r.match(w)}
units = collections.defaultdict(list)          # unit -> list of (ref, slotset)
NTF = {}
for fn in sorted(glob.glob(str(CORP / 'gnt-nestle1904/text/*.txt'))):
    b = 'NT:' + pathlib.Path(fn).stem
    for l in open(fn, encoding='utf-8'):
        if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); units[b].append((r.split(' ', 1)[1], gslots(t)))
for fn in sorted(glob.glob(str(CORP / 'philo/text/*.txt'))):
    b = 'PHILO:' + pathlib.Path(fn).stem.split('-', 1)[1]
    for l in open(fn, encoding='utf-8'):
        if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); units[b].append((r.split(' ')[-1], gslots(t)))
for fn in sorted(glob.glob(str(CORP / 'lxx-swete/text/*.txt'))):
    b = 'LXX:' + pathlib.Path(fn).stem.split('-', 1)[1]
    for l in open(fn, encoding='utf-8'):
        if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); units[b].append((r.split(' ')[-1], gslots(t)))
d = pickle.load(open(DSS / 'dss_words.pkl', 'rb')); lab = d['lab']; hst = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c))
HL = {v: k for k, vs in H.items() for v in vs}; lines = collections.OrderedDict()
for sc, ln, bk, ch, vs, g, bib, lang in d['rows']:
    if bib or ln is None: continue
    s = lines.setdefault(ln, set()); k = HL.get(hst(g))
    if k: s.add(k)
for ln, s in lines.items():
    S, fr, L = lab[ln]; units['DSS:' + S].append((f'{fr} {L}'.strip(), s))
WIN = {'NT': 2, 'LXX': 2, 'PHILO': 0, 'DSS': 1}   # 5 NT or LXX verses come near one Philo section in length
res = {}; rate = collections.Counter(); nwin = collections.Counter()
for u, rows in units.items():
    c = u.split(':')[0]; w = WIN[c]
    for i in range(len(rows)):
        S = set().union(*(rows[j][1] for j in range(max(0, i - w), min(len(rows), i + w + 1))))
        nwin[c] += 1
        for k in S: rate[(c, k)] += 1
        for cid, slots, _ in CONF:
            if all(s in S for s in slots) and (c != 'DSS' or (cid.startswith('S') and all(s in H for s in slots))):
                if not all(s in rows[i][1] for s in slots[:1]): continue   # anchor the window on its first slot, so a run counts once
                res.setdefault(cid, collections.defaultdict(list))[u].append(rows[i][0])
out = {}
for cid, slots, what in CONF:
    by = res.get(cid, {}); rowsC = {}
    for c in ('NT', 'LXX', 'PHILO', 'DSS'):
        if c == 'DSS' and (cid[0] in 'PL' or not all(s in H for s in slots)): continue
        obs = sum(len(v) for u, v in by.items() if u.startswith(c + ':'))
        p = rate[(c, slots[0])] / nwin[c] / (2 * WIN[c] + 1) if WIN[c] else rate[(c, slots[0])] / nwin[c]
        p1 = (rate[(c, slots[0])] / nwin[c]) / (2 * WIN[c] + 1)      # rate of the anchor slot in a single unit, approx
        exp = nwin[c] * p1 * math.prod(rate[(c, s)] / nwin[c] for s in slots[1:])
        rowsC[c] = dict(obs=obs, exp=round(exp, 2))
    out[cid] = dict(slots=slots, what=what, corpora=rowsC, units={u: dict(n=len(v), loci=v[:12]) for u, v in sorted(by.items(), key=lambda x: -len(x[1]))})
json.dump(dict(rule=__doc__, windows=dict(nwin), results=out), open(pathlib.Path(__file__).with_name('john-rel-01.json'), 'w'), ensure_ascii=False, indent=0)
for cid, o in out.items():
    print(cid, o['what'], o['corpora'])
    print('   ', [(u, x['n']) for u, x in list(o['units'].items())[:9]])
