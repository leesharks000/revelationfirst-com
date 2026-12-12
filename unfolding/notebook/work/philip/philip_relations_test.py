#!/usr/bin/env python3
"""PHIL-REL-01: Philip's surviving body against the seven letters and the whole of Revelation (custody 5.19gr).

Lee Sharks, 2026-12-12 03:06, on the test ChatGPT proposed (PHILIP-GREEK §3.2): "yes, lets do so." The proposal: "Philip's surviving
body against all seven letters and the whole of Revelation, with the frame and new fills excluded. Preserve semantic relations and
alternative Greek renderings; do not retreat to exact lemmas. Then report which Philadelphia relations persist across those
alternatives." Sealed before it runs (the commit that adds this file); its results go to PHIL-REL-01-RESULTS.md beside it.

COVERAGE (INSTRUMENT-FLOOR.md; every result carries it):
  lexical      LEMMA and ROOT: one root across part of speech and form (ROOT2, custody/root/root2.py, through instrument/items.py),
               the same word included; names kept as lexical links. OPP: opposed families (rel.py's table on root ids).
  relational   PAIR: two content roots held together, in one Philip sentence and one Revelation verse; matched SAME (both roots), or
               OPPOSE (one root the same, the other opposed). Proper nouns and negators are not pair members.
  not seen     FRAME (Philip's Greek is composed and has no MACULA frames), FIELD, SPAN, RECIP; sequence and order.
  lemmas       Philip's Greek is lemmatized by its forms' lemmas in MACULA (Nestle 1904), accents and case folded; a form not found
               in the New Testament is not read (its share is reported). Barnabas and the LXX are not in the lexicon.

THE BODY, in five renderings (PHILIP-GREEK v0.3 §0.1 layers; the frame is excluded from all):
  A   the Greek as edited, without the fills: witnessed, read, rule-R words, received restorations [ ].
  A0  A without the received restorations: what the transcription's letters carry.
  B   A0 with every rule-R word replaced by the first other word the Coptic admits (§3.1); where §3.1 gives none, the word stands,
      since no other rendering is open; where the other word is not in the New Testament, the word is dropped.
  C   A0 with every rule-R word removed.
  D   the witnessed layer alone: the Greek words the Coptic itself carries.
  Joins made by rule E are particles and carry no root; they are dropped from all five.

THE TARGETS: the seven letters (Rev 2:1–7, 2:8–11, 2:12–17, 2:18–29, 3:1–6, 3:7–13, 3:14–22), each as the set of its verses;
and the rest of Revelation by chapter (1, 4–22).
THE SCORE, set-level so that length does not count twice: S = Σ ROOT w(r) over roots shared + Σ OPP over opposed roots (the mean of
the two weights) + Σ PAIR w(p) over pairs held, w = ln(N / df), df the number of New Testament verses holding the root (or both roots).
THE BACKGROUND: for each rendering, 300 draws of New Testament verses outside Revelation (seeded), each draw grown until its distinct
roots reach the rendering's; each target's expected score and spread from the draws; z = (S − mean) / sd. A target is read by its z,
so that a long letter or a common vocabulary does not win by size.
THE REPORT: per rendering, the seven letters' z and Philadelphia's rank; the five chapters of the rest of Revelation with the highest z;
and Philadelphia's matched items with their witnesses (Philip units and words, Revelation verses and words), marked by the renderings
they hold in. "Persist" means: held in A0, B and C.
"""
import collections, math, pathlib, random, re, sys, json, unicodedata
H = pathlib.Path(__file__).resolve().parent; W = H.parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(W / 'instrument')); sys.path.insert(0, str(W / 'custody' / 'root'))
import items, root2, make_philip_greek as M, philip_units as PU, layers_v02 as L
ALEX = '/home/claude/repos/alexanarch'
SEED, DRAWS = 20261212, 300
LETTERS = [('Ephesus', 2, 1, 2, 7), ('Smyrna', 2, 8, 2, 11), ('Pergamum', 2, 12, 2, 17), ('Thyatira', 2, 18, 2, 29),
           ('Sardis', 3, 1, 3, 6), ('Philadelphia', 3, 7, 3, 13), ('Laodicea', 3, 14, 3, 22)]
NEG = items.NEGATORS
# alternatives from PHILIP-GREEK §3.1 (lemma -> the first other word; None: no other word is admitted, the word stands)
ALT = {'ἀγοράζω': 'ὠνέομαι', 'ἱμάτιον': 'ἐσθής', 'ἀμνός': 'ἀρνίον', 'λατρεύω': 'δουλεύω', 'μόσχος': None, 'ποιμαίνω': None,
       'ὄφις': None, 'πρῶτος': 'ἀρχή', 'ἔσχατος': 'τέλος', 'μέσος': None, 'μετρέω': None, 'σαλεύω': 'κινέω', 'σφάζω': None,
       'συντρίβω': 'κατάγνυμι', 'κεραμικός': None, 'ὑάλινος': None, 'κοπιάω': 'μοχθέω', 'κόπος': 'μόχθος', 'μένω': 'διαμένω',
       'ὑπομονή': 'μακροθυμία', 'κρατέω': 'κατέχω', 'ἀναγεννάω': None, 'κλείω': None, 'θύρα': None, 'ἀπώλεια': 'φθορά',
       'ἔσοπτρον': 'κατοπτρίζομαι', 'ἀνοίγω': None, 'ἀνορθόω': 'ὀρθός', 'ἀνήρ': None, 'ἀποκαλύπτω': None, 'σκάνδαλον': 'πρόσκομμα',
       'ξύλον': 'δένδρον', 'προσκυνέω': None, 'πληρόω': 'τελέω', 'πτῶμα': None, 'ἄφθαρτος': None, 'ἀφθαρσία': None,
       'γέμω': 'μεστός', 'ἐκχέω': None, 'τίκτω': None, 'ἀκμάζω': 'πεπαίνω'}

def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if not unicodedata.combining(c)).lower()
    return s.replace('ς', 'σ').replace('’', '').replace("'", '')

# ---- the lexicon: MACULA forms
rows = items._read()
FORM = collections.defaultdict(collections.Counter); CLASS = {}; PROPER = set()
for r in rows:
    f = fold(r['normalized'] or r['text']); FORM[f][r['lemma']] += 1
    CLASS[r['lemma']] = r['class']
    if r['type'] == 'proper': PROPER.add(r['lemma'])
def lemma_of(w):
    c = FORM.get(fold(w)); return c.most_common(1)[0][0] if c else None
CONTENT = ('noun', 'verb', 'adj', 'adv')
def roots(lem):
    if lem is None or lem in NEG or CLASS.get(lem) not in CONTENT: return set()
    return set(root2.rids(lem))

# ---- New Testament verses: roots, df, pairs
NT = items.items(proper=True)              # (book, c:v) -> root ids (names in)
NTP = items.items(proper=False)            # names out, for pairs
N = len(NT)
DF = collections.Counter(r for v in NT.values() for r in v)
INV = collections.defaultdict(set)
for k, v in NTP.items():
    for r in v: INV[r].add(k)
w = lambda r: math.log(N / DF[r]) if DF[r] else 0.0
def wpair(a, b):
    if (a, b) not in _wp:
        n = len(INV[a] & INV[b]); _wp[(a, b)] = math.log(N / n) if n else math.log(N)
    return _wp[(a, b)]
def pairs(s): s = sorted(s); return {(a, b) for i, a in enumerate(s) for b in s[i + 1:]}
SIDE = list(items._side)                       # the roots that carry one side of an OPP pair
OPPOF = collections.defaultdict(set)
for a in SIDE:
    for b in SIDE:
        if a != b and items.opposed(a, b): OPPOF[a].add(b)
def extend(TP):
    """A target's pairs, with each member replaced in turn by a root opposed to it: the pairs that match SAME or OPPOSE."""
    out = {}
    for (a, b) in TP:
        out[(a, b)] = ('SAME', (a, b))
        for y in OPPOF.get(b, ()): out.setdefault(tuple(sorted((a, y))), ('OPPOSE', (a, b)))
        for x in OPPOF.get(a, ()): out.setdefault(tuple(sorted((x, b))), ('OPPOSE', (a, b)))
    return out
_wp = {}

def target(spans):
    R, P = set(), set(); vv = {}
    for (c0, v0, c1, v1) in spans:
        for (bk, cv), rs in NT.items():
            if bk != 'REV': continue
            c, v = map(int, cv.split(':'))
            if (c0, v0) <= (c, v) <= (c1, v1):
                R |= rs; P |= pairs(NTP[(bk, cv)]); vv[cv] = rs
    return R, P, vv

# ---- Philip: tokens by layer, sentences, renderings
cop = PU.units(PU.load(ALEX, 'coptic')); U = M.read_units()
TOK = []   # (unit, sentence index, word, layer)
for n in sorted(U):
    g, raw = U[n][0], PU.running(cop[n - 1][3]); cp = L.coptic_plain(raw); ct = L.coptic_tokens(cp)
    si, fill, rec = 0, 0, 0
    for p in re.split(r'(⟦|⟧|\[|\]|[.·;;])', g):
        if p == '⟦': fill += 1; continue
        if p == '⟧': fill -= 1; continue
        if p == '[': rec += 1; continue
        if p == ']': rec -= 1; continue
        if p in ('.', '·', ';', ';'): si += 1; continue
        for m in L.WORD.finditer(p):
            wd = m.group(0).rstrip('’')
            if fill: lay = 'fill'
            elif wd.endswith('ᴱ'): lay = 'E'
            elif rec: lay = 'received'
            elif L.rule_r(wd, cp): lay = 'R'
            elif L.witnessed(wd, ct): lay = 'witnessed'
            else: lay = 'read'
            TOK.append((n, si, wd, lay))
KEEP = {'A': {'witnessed', 'read', 'R', 'received'}, 'A0': {'witnessed', 'read', 'R'}, 'B': {'witnessed', 'read', 'R'},
        'C': {'witnessed', 'read'}, 'D': {'witnessed'}}
def rendering(name):
    sent = collections.defaultdict(set); sentP = collections.defaultdict(set); wit = collections.defaultdict(set)
    seen = found = 0
    for (n, si, wd, lay) in TOK:
        if lay not in KEEP[name]: continue
        lem = lemma_of(wd); seen += 1; found += lem is not None
        if name == 'B' and lay == 'R' and lem is not None:
            if lem in ALT and ALT[lem] is not None:
                lem = ALT[lem] if ALT[lem] in CLASS else None
        rs = roots(lem)
        for r in rs: wit[r].add((n, wd))
        sent[(n, si)] |= rs
        if lem not in PROPER: sentP[(n, si)] |= rs
    R = set().union(*sent.values()) if sent else set()
    P = set().union(*(pairs(s) for s in sentP.values())) if sentP else set()
    return R, P, wit, (found, seen)

def score(R, P, TR, TPX):
    root = sum(w(r) for r in R & TR)
    ra, tb = R - TR, TR - R
    oppl = {(a, b) for b in tb for a in OPPOF.get(b, ()) if a in ra}
    opp = sum((w(a) + w(b)) / 2 for (a, b) in oppl)
    held = {(a, b, TPX[(a, b)][0]) for (a, b) in P & TPX.keys()}
    pair = sum(wpair(*TPX[(a, b)][1]) for (a, b, _) in held)   # weighted by the pair as the target holds it
    return root + opp + pair, root, opp, pair, held, oppl

def draws(k_roots, rng, ALLTP):
    keys = [k for k in NT if k[0] != 'REV']; out = []
    VP = {k: pairs(NTP[k]) & ALLTP for k in keys}
    for _ in range(DRAWS):
        R, P = set(), set(); rng.shuffle(keys); i = 0
        while len(R) < k_roots and i < len(keys):
            R |= NT[keys[i]]; P |= VP[keys[i]]; i += 1
        out.append((R, P))
    return out

def main():
    rng = random.Random(SEED)
    T = {nm: target([(a, b, c, d)]) for (nm, a, b, c, d) in LETTERS}
    CH = {f'Rev {c}': target([(c, 1, c, 99)]) for c in [1] + list(range(4, 23))}
    T = {k: (R_, extend(P_), vv) for k, (R_, P_, vv) in T.items()}; CH = {k: (R_, extend(P_), vv) for k, (R_, P_, vv) in CH.items()}
    ALLTP = set().union(*(v[1].keys() for v in list(T.values()) + list(CH.values())))
    out = {'coverage': 'LEMMA, ROOT (ROOT2), OPP, PAIR (SAME); not FRAME, FIELD, SPAN, RECIP, order', 'seed': SEED, 'draws': DRAWS, 'renderings': {}}
    phil_items = {}
    for name in ['A', 'A0', 'B', 'C', 'D']:
        R, P, wit, (found, seen) = rendering(name)
        P = P & ALLTP
        bg = draws(len(R), rng, ALLTP)
        res = {'words': seen, 'lemmatized': found, 'roots': len(R), 'pairs': len(P), 'letters': {}, 'chapters': {}}
        for grp, TT in (('letters', T), ('chapters', CH)):
            for nm, (TR, TP, vv) in TT.items():
                s, root, opp, pair, held, oppl = score(R, P, TR, TP)
                xs = [score(bR, bP, TR, TP)[0] for (bR, bP) in bg]
                mu = sum(xs) / len(xs); sd = (sum((x - mu) ** 2 for x in xs) / len(xs)) ** .5 or 1
                res[grp][nm] = {'S': round(s, 2), 'root': round(root, 2), 'opp': round(opp, 2), 'pair': round(pair, 2),
                                'mean': round(mu, 2), 'sd': round(sd, 2), 'z': round((s - mu) / sd, 2)}
                if nm == 'Philadelphia':
                    its = {('ROOT', r) for r in R & TR} | {('PAIR-' + kd, a, b) for (a, b, kd) in held} | {('OPP', a, b) for (a, b) in oppl}
                    phil_items[name] = (its, wit, vv)
        z = sorted(res['letters'].items(), key=lambda kv: -kv[1]['z'])
        res['rank_philadelphia'] = [k for k, _ in z].index('Philadelphia') + 1
        res['top_chapters'] = [(k, v['z']) for k, v in sorted(res['chapters'].items(), key=lambda kv: -kv[1]['z'])[:5]]
        out['renderings'][name] = res
    # persistence and witnesses
    def show(it, wit, vv):
        if it[0] == 'OPP': rs, rr = (it[1],), (it[2],)
        elif it[0] == 'PAIR-OPPOSE': rs, rr = it[1:], ()
        else: rs, rr = it[1:], it[1:]
        ph = sorted({f'{n}:{wd}' for r in rs for (n, wd) in wit.get(r, ())}, key=lambda s: int(s.split(':')[0]))
        rv = [cv for cv, s in vv.items() if rr and all(r in s for r in rr)]
        return {'philip': ph[:12], 'rev': sorted(rv, key=lambda c: tuple(map(int, c.split(':'))))}
    PHX = T['Philadelphia'][1]
    allit = set().union(*(phil_items[k][0] for k in phil_items))
    pers = []
    for it in allit:
        held = [k for k in ['A', 'A0', 'B', 'C', 'D'] if it in phil_items[k][0]]
        wt = w(it[1]) if it[0] == 'ROOT' else (wpair(*PHX[(it[1], it[2])][1]) if it[0].startswith('PAIR') else (w(it[1]) + w(it[2])) / 2)
        src = next(k for k in ['A', 'A0', 'B', 'C', 'D'] if it in phil_items[k][0])
        pers.append({'kind': it[0], 'roots': list(it[1:]), 'weight': round(wt, 2), 'held_in': held,
                     'persists': all(k in held for k in ('A0', 'B', 'C')), **show(it, phil_items[src][1], phil_items[src][2])})
    out['philadelphia_items'] = sorted(pers, key=lambda d: (-d['persists'], -d['weight']))
    (H / 'PHIL-REL-01-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    for name, res in out['renderings'].items():
        print(name, res['words'], res['lemmatized'], res['roots'], 'rank', res['rank_philadelphia'],
              {k: v['z'] for k, v in res['letters'].items()}, res['top_chapters'])
    print('persisting items:', sum(d['persists'] for d in pers), 'of', len(pers))

if __name__ == '__main__':
    main()
