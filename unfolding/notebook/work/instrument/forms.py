#!/usr/bin/env python3
"""FORMS v0.3 (2026-12-14): the grain of form, for the Open Relations Instrument.

Lee, 2026-12-14 15:28: "revelation contains epistle, sayings, and narrative. that is generic contact with every other, which
they do not each have laterally with every other. if the instruments cant see that most basic fact, theyre not good for much,
and once they can see that basic fsct, then they can invesitgate more granular arrangements." links2 states it does not see
sequence or order; this layer is the grain above it, read from MACULA Greek (Nestle 1904) morphology and formulas.

Three forms, each read per verse, then per book:
  LETTER     a letter frame: an opening with an addressee in the dative and a greeting (χάρις, χαίρειν, εἰρήνη, ἔλεος) in the
             first seven verses (v0.2; v0.1 read three and missed Rom 1:7), or a closing grace or greeting (χάρις … μετά; ἀσπάζομαι) in the last three; and letters inside a book:
             a dative addressee with χαίρειν, or a command to write to a named addressee (γράφω imperative with a dative).
  SAYINGS    speech set down as spoken: a verse with a verb of saying (λέγω and its aorist, φημί, κράζω, φωνέω) in the
             indicative or a participle (v0.3: v0.2 also took supposed and forbidden speech, εἴπητε, εἴπῃ τις, μὴ λέγετε, and
             ran 2 John 10–12 and James 2 as sayings; the revision is the same for every book) followed in the
             same or the next verse by a first- or second-person form; the speech runs on through following verses that hold
             first- or second-person forms and no third-person past narrative.
  NARRATIVE  told events: a verse whose finite verbs are mostly past indicatives (aorist, imperfect, pluperfect), outside a
             speech run, counted only inside a run of three or more such verses (v0.2: v0.1 counted scattered past tenses,
             and its calibration failed, Galatians 0.34 above John 0.32; the revision was made with Revelation's v0.1 line
             already seen, and changes only how runs and openings are read, the same for every book).

A form is CONSTITUTIVE of a book when the book's own frame is that form (LETTER), or when its share of the book's verses is at
or above the threshold; held BY INCLUSION when present below it (an embedded letter, a told episode inside a letter).

CALIBRATION, sealed before Revelation's line was read: the thresholds for NARRATIVE and SAYINGS are the midpoints between the
lowest share among Matthew, Mark, Luke, John and Acts and the highest share among the thirteen letters under Paul's name. The
received classification (Gospels and Acts narrative with sayings; Paul's letters letters) is the exemplar; whatever the
thresholds then say of Revelation, Hebrews, the catholic letters and Jude is the result. If the calibration cannot separate
those two groups, the layer fails and says so.
   python3 forms.py <out.json>"""
import sys, json, collections, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import items
ORDER = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT', 'ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM',
         'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'REV']
GOSPELS_ACTS = ['MAT', 'MRK', 'LUK', 'JHN', 'ACT']
PAUL = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM']
SAY = {'λέγω', 'φημί', 'κράζω', 'φωνέω', 'εἶπον'}
PAST = {'aorist', 'imperfect', 'pluperfect'}
FINITE = {'indicative', 'subjunctive', 'imperative', 'optative'}
key = lambda cv: tuple(map(int, cv.split(':')))
V = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split(); V[(bk, cv)].append(r)
books = {b: sorted([k for k in V if k[0] == b], key=lambda k: key(k[1])) for b in ORDER}
def p12(ws): return any(w['person'] in ('first', 'second') for w in ws if w['class'] in ('verb', 'pron')) or any(w['mood'] == 'imperative' for w in ws)
def say(ws): return any(w['lemma'] in SAY and w['class'] == 'verb' and w['mood'] in ('indicative', 'participle') for w in ws)   # v0.3: speech reported, not speech supposed or forbidden
def past3(ws):
    fin = [w for w in ws if w['class'] == 'verb' and w['mood'] in FINITE]
    return bool(fin) and sum(w['tense'] in PAST and w['mood'] == 'indicative' for w in fin) / len(fin) >= 0.5
def greet(ws): return any(w['lemma'] in ('χάρις', 'χαίρω', 'εἰρήνη', 'ἀσπάζομαι', 'ἔλεος') for w in ws)
def dative_addressee(ws): return any(w['case'] == 'dative' and (w['class'] in ('noun', 'adj') or w['mood'] == 'participle') for w in ws)
def embedded_letter(ws):
    lem = [w['lemma'] for w in ws]
    if 'χαίρω' in lem and any(w['lemma'] == 'χαίρω' and w['mood'] == 'infinitive' for w in ws) and dative_addressee(ws): return True
    return any(w['lemma'] == 'γράφω' and w['mood'] == 'imperative' for w in ws) and dative_addressee(ws)
out = {}
for b, ks in books.items():
    lab = {}
    speech = False
    for i, k in enumerate(ks):
        ws = V[k]; nxt = V[ks[i + 1]] if i + 1 < len(ks) else []
        if say(ws) and (p12(ws) or p12(nxt)): speech = True
        elif speech and not (p12(ws) and not past3(ws)): speech = False
        lab[k] = 'S' if speech else ('N' if past3(ws) else '-')
    # v0.2: told events are sustained; a narrative verse counts inside a run of three or more (speech inside the run allowed)
    seqv = [lab[k] for k in ks]; keep = set()
    i = 0
    while i < len(seqv):
        if seqv[i] == 'N':
            j = i
            while j < len(seqv) and seqv[j] in ('N', 'S'): j += 1
            if sum(x == 'N' for x in seqv[i:j]) >= 3: keep.update(range(i, j))
            i = j
        else: i += 1
    for idx, k in enumerate(ks):
        if lab[k] == 'N' and idx not in keep: lab[k] = '-'
    n = len(ks)
    opening = any(greet(V[k]) for k in ks[:7]) and any(dative_addressee(V[k]) for k in ks[:7])
    closing = any(greet(V[k]) for k in ks[-3:])
    emb = [k[1] for k in ks if embedded_letter(V[k])]
    out[b] = {'verses': n, 'narrative': round(sum(v == 'N' for v in lab.values()) / n, 3), 'sayings': round(sum(v == 'S' for v in lab.values()) / n, 3),
              'frame_opening': opening, 'frame_closing': closing, 'embedded_letters': emb,
              'labels': {k[1]: v for k, v in lab.items() if v != '-'}}
lo = lambda form, grp: min(out[b][form] for b in grp); hi = lambda form, grp: max(out[b][form] for b in grp)
TH = {}; fails = []
for form in ('narrative', 'sayings'):
    a, c = lo(form, GOSPELS_ACTS), hi(form, PAUL)
    TH[form] = round((a + c) / 2, 3)
    if a <= c: fails.append(f'{form}: lowest Gospel/Acts share {a} is not above highest Pauline share {c}')
for b, d in out.items():
    cons, incl = [], []
    if d['frame_opening']: cons.append('LETTER')   # v0.2: the opening (addressee and greeting) is the frame; a closing alone is inclusion
    elif d['frame_opening'] or d['frame_closing'] or len(d['embedded_letters']) >= 1: incl.append('LETTER')
    if len(d['embedded_letters']) >= 3 and 'LETTER' not in cons: cons.append('LETTER'); incl = [x for x in incl if x != 'LETTER']
    for form, F in (('narrative', 'NARRATIVE'), ('sayings', 'SAYINGS')):
        if d[form] >= TH[form]: cons.append(F)
        elif d[form] > 0: incl.append(F)
    d['constitutive'] = cons; d['by_inclusion'] = incl
contact = {}
for a in ORDER:
    for c in ORDER:
        if a < c:
            shared = sorted(set(out[a]['constitutive']) & set(out[c]['constitutive']))
            contact[f'{a}|{c}'] = shared
deg = {b: sum(1 for c in ORDER if c != b and contact[f'{min(b, c)}|{max(b, c)}']) for b in ORDER}
json.dump({'layer': 'FORMS v0.1', 'rule': __doc__, 'thresholds': TH, 'calibration_failures': fails, 'books': out, 'contact': contact, 'degree': deg},
          open(sys.argv[1], 'w'), ensure_ascii=False, indent=1)
print('thresholds', TH, 'calibration failures:', fails or 'none')
for b in ORDER:
    d = out[b]
    print(f"{b:4} n {d['verses']:>4}  narr {d['narrative']:.2f}  say {d['sayings']:.2f}  frame {int(d['frame_opening'])}{int(d['frame_closing'])}  emb {len(d['embedded_letters']):>2}  constitutive {'+'.join(d['constitutive']) or '-':<26} inclusion {'+'.join(d['by_inclusion']) or '-':<22} touches {deg[b]:>2}/26")
