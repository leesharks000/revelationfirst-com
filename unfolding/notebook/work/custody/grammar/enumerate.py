"""The frame grammar of Testament, as code: derive an edition's fronts from a derivation, check that the deposited
editions are derivations, count the frames, and emit an arrangement file the typesetter (testament/edition-2/typeset.py)
can set. See GRAMMAR-v0.1.md beside this file.

usage:
    python3 enumerate.py check                      derive Editions I and II and compare with their arrangement files
    python3 enumerate.py count                      count the frames of the grammar
    python3 enumerate.py emit spec.json out.json    write an arrangement file for a derivation (base: Edition II's page, type, middle)
"""
import json, sys, itertools, pathlib
HERE = pathlib.Path(__file__).resolve().parent
RF = HERE.parents[4]
ED1 = RF / 'testament/edition-1/arrangement.json'
ED2 = RF / 'testament/edition-2/arrangement.json'

# The west, by place, in the Muratorian Fragment's count (prima ... septima).
WEST = [('corinth', ['1corinthians', '2corinthians'], 'ΚΟΡΙΝΘΟΣ', 'CORINTH'), ('ephesus', ['ephesians'], 'ΕΦΕΣΟΣ', 'EPHESUS'),
        ('philippi', ['philippians'], 'ΦΙΛΙΠΠΟΙ', 'PHILIPPI'), ('colossae', ['colossians'], 'ΚΟΛΟΣΣΑΙ', 'COLOSSAE'),
        ('galatia', ['galatians'], 'ΓΑΛΑΤΙΑ', 'GALATIA'), ('thessalonica', ['1thessalonians', '2thessalonians'], 'ΘΕΣΣΑΛΟΝΙΚΗ', 'THESSALONICA'),
        ('rome', ['romans'], 'ΡΩΜΗ', 'ROME')]
# The east, by sender, in the order the editions give (the seventh is a slot).
EAST = [('james', ['james'], 'ΙΑΚΩΒΟΣ', 'JAMES'), ('peter', ['1peter', '2peter'], 'ΠΕΤΡΟΣ', 'PETER'),
        ('john', ['1john', '2john', '3john'], 'ΙΩΑΝΗΣ', 'JOHN'), ('hebrews', ['hebrews'], 'ΠΡΟΣ ΕΒΡΑΙΟΥΣ', 'HEBREWS'),
        ('jude', ['jude'], 'ΙΟΥΔΑΣ', 'JUDE'), ('philip', ['philip'], 'ΦΙΛΙΠΠΟΣ', 'PHILIP'), ('seventh', None, '', '')]
GOSPELS = {'luke': ('ΛΟΥΚΑΣ', 'LUKE'), 'mark': ('ΜΑΡΚΟΣ', 'MARK'), 'matthew': ('ΜΑΘΘΑΙΟΣ', 'MATTHEW'), 'john': ('ΙΩΑΝΗΣ', 'JOHN')}
PERSONS = ['1timothy', '2timothy', 'titus', 'philemon']
SHAPES = ('corners', 'flank', 'ends')   # corners: B B B W B B B G G (Editions I, II); flank: B B B G W G B B B; ends: G B B B W B B B G

def turn(seq, witness):
    """The count turned so that the witness stands fourth, at the shaft: outward from Revelation, positions 1..7."""
    i = [s[0] for s in seq].index(witness)
    return [seq[(i - 3 + k) % 7] for k in range(7)]

def wing(seq, witness, shape, gospels, lang, seventh=None, extra=None, notes=None):
    L = 3 if lang == 'en' else 2
    notes = notes or {}
    branches = []
    for pos, (key, books, gr, en) in enumerate(turn(seq, witness), 1):
        g = {'tab': en if lang == 'en' else gr, 'pos': pos}
        if pos == 4: g['shaft'] = True
        if key == 'seventh':
            if seventh is None or seventh.get('blank'):
                g = {'tab': '', 'pos': pos, 'blank': {'leaves': 12, 'balance': True}}
            else:
                g = {'tab': seventh['tab'], 'pos': pos, 'books': seventh['books']}
        else:
            g['books'] = books
        if key in notes: g['note'] = notes[key]
        branches.append(g)
    top, bottom = ({'tab': GOSPELS[x][lang == 'en'], 'pos': p, 'books': [x]} for x, p in zip(gospels, ('top', 'bottom')))
    extra = extra or []
    if shape == 'corners': return branches + extra + [top, bottom]
    if shape == 'flank':   return branches[:3] + [top, branches[3], bottom] + branches[4:] + extra
    if shape == 'ends':    return [top] + branches + extra + [bottom]
    raise ValueError(shape)

def derive(spec):
    lang = spec['language']
    west = wing(WEST, spec['west']['witness'], spec['west']['shape'], spec['west']['gospels'], lang,
                extra=[{'tab': None, 'pos': None, 'books': PERSONS}])
    east = wing(EAST, spec['east']['witness'], spec['east']['shape'], spec['east']['gospels'], lang,
                seventh=spec['east'].get('seventh'), extra=spec['east'].get('extra'))
    return {'west': west, 'east': east}

EDITION_I = {'language': 'grc', 'west': {'witness': 'colossae', 'shape': 'corners', 'gospels': ['luke', 'mark']},
             'east': {'witness': 'hebrews', 'shape': 'corners', 'gospels': ['matthew', 'john'], 'seventh': {'blank': True}}}
EDITION_II = {'language': 'en', 'west': {'witness': 'corinth', 'shape': 'corners', 'gospels': ['luke', 'mark']},
              'east': {'witness': 'hebrews', 'shape': 'corners', 'gospels': ['matthew', 'john'],
                       'seventh': {'tab': 'DAMASCUS', 'books': ['diaspora']},
                       'extra': [{'tab': None, 'pos': None, 'blank': {'leaves': 0, 'balance': True}}]}}

def skeleton(fronts):
    """What the grammar decides: per front, in order, the tab, the position, the shaft, the books, a blank."""
    return {s: [(g.get('tab'), g.get('pos'), bool(g.get('shaft')), tuple(g.get('books') or ()), 'blank' in g) for g in fronts[s]] for s in ('west', 'east')}

def check():
    ok = True
    for name, spec, path in (('Edition I', EDITION_I, ED1), ('Edition II', EDITION_II, ED2)):
        got, want = skeleton(derive(spec)), skeleton(json.loads(path.read_text())['fronts'])
        same = got == want
        print(f'{name}: {"derived" if same else "NOT derived"} (witness west {spec["west"]["witness"]}, shape {spec["west"]["shape"]})')
        if not same:
            for s in ('west', 'east'):
                for a, b in itertools.zip_longest(got[s], want[s]):
                    if a != b: print('  ', s, 'grammar', a, '| edition', b)
        ok &= same
    return ok

def count():
    """Frames: a shape for each wing, a witness for each wing (the count turned to stand it at the shaft), and the
    four Gospels two to a wing in either order. The seventh's filling, the inset and the language are further choices."""
    shapes = len(SHAPES) ** 2
    witnesses = 7 * 7
    gospels = len(list(itertools.combinations(GOSPELS, 2))) * 2 * 2
    return {'shapes (per wing, both wings)': shapes, 'witnesses (west x east)': witnesses, 'gospel placings': gospels,
            'frames': shapes * witnesses * gospels,
            'frames with the east witness held at Hebrews': shapes * 7 * gospels,
            "frames in Lee's two shapes only (flank, ends), Hebrews held": 4 * 7 * gospels}

def emit(spec, out):
    A = json.loads(ED2.read_text())
    A['fronts'] = derive(spec)
    A['language'] = spec['language']
    A['note'] = 'Derived from the frame grammar (unfolding/notebook/work/custody/grammar/): ' + json.dumps(spec, ensure_ascii=False)
    for k in ('edition', 'identifiers', 'designation'):
        if k in spec: A[k] = spec[k]
    pathlib.Path(out).write_text(json.dumps(A, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check': sys.exit(0 if check() else 1)
    if cmd == 'count': print(json.dumps(count(), indent=1))
    if cmd == 'emit': emit(json.loads(pathlib.Path(sys.argv[2]).read_text()), sys.argv[3])
