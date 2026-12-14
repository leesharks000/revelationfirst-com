"""The relation layer (custody 5.19bh; wording revised 5.19bj). It scores relations held, identically or under a transform, each
transform counting as fully as identity. It is one view among others: it does not see single shared words, which are links in
their own right (Lee, 2026-12-09 17:47, "that would exclude Ephesus in Ephesus"); the exploratory map is links2.py.
Lee, 2026-12-09 17:39: "it must also cover reversals and other transforms. weve already covered this - blessing to cursing,
if the relations hold, is way stronger than exact matches withoit the relations".
The transforms are the ones already declared in the work: OPPOSE (the opposite family, rel.py's table: bless/curse, bind/loose,
shut/open, watch/sleep, naked/clothed …); NEGATE and UNDO (the same relation with the negative set or removed: the map, 2A.5,
"the undoing in this corpus is nearly always done by the negative"); EXCHANGE / REVERSE-DOER (the same deed with the parties'
roles exchanged, or the voice turned: 2A.5; Matt 22:6 against Rev 19:21); KIN (one root across part of speech and form).

Two kinds of relation per verse, both on root ids (items.py, ROOT2):
  PAIR   two content roots in one verse (PHR's unit). Matched when both members are the same root, or one is the same and the
         other opposed (OPPOSE). Proper nouns excluded, as in PHR.
  FRAME  a verb's root, a role (A0 agent, A1 patient, from MACULA's frame column), the argument's root, the polarity (a negator
         among the four words before the verb: οὐ μή οὐδέ μηδέ οὐκέτι μηκέτι οὐδείς μηδείς οὔτε μήτε), and the voice. Pronoun
         arguments are resolved through MACULA's referent column; arguments may lie in another verse and may be proper nouns
         (Satan binds). Matched SAME (all equal), NEGATE (polarity differs), OPPOSE (verb or argument opposed, role equal),
         EXCHANGE (verb and argument equal, role A0/A1 exchanged, or voice active/passive turned with the argument kept).
  FIELD  (a kind to be calibrated, not part of the floor until it passes): a PAIR held with one member replaced by a root of
         the same Louw-Nida subdomain (ἔρχομαι/ἥκω; οἶδα/γινώσκω), the member kept being rare (in at most 1% of NT verses). XIII.1d: FIELD alone
         carried no weight (1.3 : 1); here it is tried only inside a held relation.
Kinds: score(A, B, kinds) with kinds from PAIR, FRAME, FIELD, NOOPP (NOOPP switches OPPOSE off in PAIR, for calibration).
Weights: a relation's rarity, ln(N / NT verses holding the same two roots), the same for every transform.
score(A, B, kinds) returns the total and the list of matched relations with their transform, for reading."""
import csv, collections, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); import items
NEG = {'οὐ', 'μή', 'οὐδέ', 'μηδέ', 'οὐκέτι', 'μηκέτι', 'οὐδείς', 'μηδείς', 'οὔτε', 'μήτε', 'οὐχί'}
rows = items._read()
byid = {r['xml:id']: r for r in rows}
def _root(r, depth=0):
    if r is None: return None
    if r['class'] in ('pron', 'det') and r['referent'] and depth < 3:
        return _root(byid.get(r['referent'].split()[0]), depth + 1)
    if r['class'] in ('noun', 'verb', 'adj', 'adv'):
        return min(items.rids(r['lemma']))
    return None
PAIRS = collections.defaultdict(set); FRAMES = collections.defaultdict(set)
_items = items.items()
for k, v in _items.items():
    v = sorted(v); PAIRS[k] = {(a, b) for i, a in enumerate(v) for b in v[i + 1:]}
seq = collections.defaultdict(list)
for r in rows:
    bk, cv = r['ref'].split('!')[0].split(); seq[(bk, cv)].append(r)
PUNCT = set(',.;·:')
def polarity(ws):
    """v0.4 (2026-12-14): a verb is negated by a negator among the four words before it (as before); an infinitive also takes
    the negation of a negated finite verb in its own clause, on either side (2 John 12 γράφειν οὐκ ἐβουλήθην; 3 John 13 οὐ θέλω
    … γράφειν). Clauses end at the punctuation MACULA prints after a word."""
    local = [r['class'] == 'verb' and any(w['lemma'] in NEG for w in ws[max(0, i - 4):i]) for i, r in enumerate(ws)]
    clause, c = [], 0
    for r in ws:
        clause.append(c)
        if PUNCT & set(r['after'] or ''): c += 1
    neg_fin = {clause[i] for i, r in enumerate(ws) if local[i] and r['mood'] in ('indicative', 'subjunctive', 'imperative', 'optative')}
    return [local[i] or (r['class'] == 'verb' and r['mood'] == 'infinitive' and clause[i] in neg_fin) for i, r in enumerate(ws)]
NEGACTS = collections.defaultdict(set)   # v0.4: verse -> verb roots under negation (the act refused or forbidden)
for k, ws in seq.items():
    POL = polarity(ws)
    for i, r in enumerate(ws):
        if r['class'] == 'verb' and POL[i]: NEGACTS[k].add(min(items.rids(r['lemma'])))
    for i, r in enumerate(ws):
        if r['class'] != 'verb' or not r['frame']: continue
        vr = min(items.rids(r['lemma']))
        pol = POL[i]
        voice = 'P' if r['voice'] == 'passive' else 'A'
        for part in r['frame'].split():
            role, _, ids = part.partition(':')
            if role not in ('A0', 'A1'): continue
            for tid in ids.split(';'):
                ar = _root(byid.get(tid))
                if ar and ar != vr: FRAMES[k].add((vr, role, ar, pol, voice))
NV = len(_items)
_df = collections.Counter()
for k in set(PAIRS) | set(FRAMES):
    s = set(PAIRS.get(k, ())) | {tuple(sorted((f[0], f[2]))) for f in FRAMES.get(k, ())}
    _df.update(s)
def w(a, b): return math.log(NV / max(1, _df[tuple(sorted((a, b)))]))
_opp = {}
SUBS = collections.defaultdict(set)
for _l in items.rel.LEM: SUBS[items.root2.R2[_l]] |= items.rel.sub(_l)
_sdf = collections.Counter(d for v in _items.values() for d in set().union(*[SUBS[x] for x in v]) if v)
_rdf = collections.Counter(x for v in _items.values() for x in v)
def field(a, b, keep=None):
    """two roots share a Louw-Nida subdomain, and the member the pair keeps is in no more than 1% of NT verses: the swap
    (ἔρχομαι/ἥκω; ἡμέρα/ὥρα) is read only where a rare member anchors the relation (κλέπτης)."""
    return bool(SUBS.get(a, set()) & SUBS.get(b, set())) and (keep is None or _rdf[keep] <= 0.01 * NV)
def opp(a, b):
    if (a, b) not in _opp: _opp[(a, b)] = items.opposed(a, b)
    return _opp[(a, b)]
def score(A, B, kinds=('PAIR', 'FRAME')):
    """A, B: verse keys (book, 'c:v') or lists of them. Returns (total, matches)."""
    A = [A] if isinstance(A, tuple) else A; B = [B] if isinstance(B, tuple) else B
    pa = set().union(*[PAIRS.get(k, set()) for k in A]); pb = set().union(*[PAIRS.get(k, set()) for k in B])
    fa = set().union(*[FRAMES.get(k, set()) for k in A]); fb = set().union(*[FRAMES.get(k, set()) for k in B])
    got = {}
    if 'PAIR' in kinds:
        for p in pa & pb: got[('PAIR', p)] = ('SAME', w(*p))
        tr = [t for t in ('OPPOSE', 'FIELD') if t in kinds or 'PAIR' in kinds and t == 'OPPOSE' and 'NOOPP' not in kinds]
        if 'FIELD' in kinds and 'FIELD' not in tr: tr.append('FIELD')
        if tr:
            ib = collections.defaultdict(list)
            for q in pb:
                ib[q[0]].append((q, q[1])); ib[q[1]].append((q, q[0]))
            for p in pa - pb:
                for keep, other in ((p[0], p[1]), (p[1], p[0])):
                    for q, o2 in ib.get(keep, ()):
                        if o2 == other or q in pa: continue
                        if 'OPPOSE' in tr and opp(other, o2): got.setdefault(('PAIR', p, q), ('OPPOSE', w(*p)))
                        elif 'FIELD' in tr and field(other, o2, keep): got.setdefault(('PAIR', p, q), ('FIELD', w(*p)))
    if 'FRAME' in kinds:
        ib = collections.defaultdict(list)
        for f in fb: ib[f[0]].append(f); ib[f[2]].append(f)
        for f in fa:
            v1, r1, a1, p1, x1 = f
            for g in set(ib.get(v1, []) + ib.get(a1, [])):
                v2, r2, a2, p2, x2 = g
                t = None
                if v1 == v2 and a1 == a2:
                    if r1 == r2 and p1 == p2 and x1 == x2: t = 'SAME'
                    elif r1 == r2 and p1 != p2: t = 'NEGATE'
                    elif r1 != r2 or x1 != x2: t = 'EXCHANGE'
                elif r1 == r2 and ((a1 == a2 and opp(v1, v2)) or (v1 == v2 and opp(a1, a2))): t = 'OPPOSE'
                if t: got.setdefault(('FRAME', f, g), (t, w(v1, a1)))
    return sum(x[1] for x in got.values()), sorted(((x[0], k) for k, x in got.items()), key=lambda z: z[0])
if __name__ == '__main__':
    for a, b in [(('LUK', '13:16'), ('REV', '20:2')), (('LUK', '13:16'), ('REV', '20:3')), (('1TH', '5:15'), ('REV', '18:6')),
                 (('1TH', '5:2'), ('REV', '3:3')), (('JHN', '5:35'), ('REV', '18:23'))]:
        s, m = score(a, b, ('PAIR', 'FRAME', 'FIELD')); print(a, b, round(s, 2), collections.Counter(t for t, _ in m))
