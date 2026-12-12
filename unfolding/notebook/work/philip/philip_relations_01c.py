#!/usr/bin/env python3
"""PHIL-REL-01c: PHIL-REL-01 and 01b rerun with the floor's defects mended, the persistence criterion corrected, the specificity of
Philadelphia's items assessed across the seven letters, and a positive calibration on known literary dependence (custody 5.19gv).

Prompted by ChatGPT's report on The Epistle of Philip v0.1 (2026-12-12 04:24, pasted by Lee Sharks, who said "lets address"):
 (1) "Removing a source-chosen Greek word does not remove the surviving Coptic concept": rendering C deletes a rule-R word with its
     Coptic meaning, so falling in C is not failing to persist. Here an item persists when it holds in A0 and B, the renderings that
     keep the Coptic's meaning (B puts in the other Greek the Coptic admits, and keeps the word where §3.1 admits none). C is reported
     as the floor without rule-R words, not as an alternative rendering.
 (2) "Failed recovery of the proposed assignments does not establish instrument blindness by itself": the calibration below runs
     the same score on relations of literary dependence that are not in dispute (2 Peter and Jude; Colossians and Ephesians), the
     known partner among the other New Testament letters as targets. It shows what the score can see when the relation is lexical.
 (3) "Two acknowledged false links": ROOT2 gives οὐσία the root of οὖς (ουσ), and the κληρονομ- family the roots ονο (ὄνομα) and
     ανο (ἀνομία), the second found while mending. Mended here, in this script only, before every root count: οὐσία -> ουσια;
     κληρονομέω, κληρονομία, κληρονόμος -> κληρ, κληρονο. ROOT2 itself is not changed (INSTRUMENT-FLOOR.md records it).
 (4) Unit 61's ἠνεῳγμένος, not read by the lemmatizer, is read as ἀνοίγω.
Specificity: for each Philadelphia item, the number of the seven letters that hold its root(s).
Sealed before it runs (the commit that adds this file). Seed and draws as PHIL-REL-01.
COVERAGE: as PHIL-REL-01 (LEMMA, ROOT, OPP, PAIR; not FRAME, FIELD, SPAN, RECIP, order)."""
import collections, json, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; W = H.parent
sys.path.insert(0, str(H)); sys.path.insert(0, str(W / 'instrument')); sys.path.insert(0, str(W / 'custody' / 'root'))
import root2
_orig = root2.rids
MEND = {'οὐσία': {'ουσια'}, 'κληρονομέω': {'κληρ', 'κληρονο'}, 'κληρονομία': {'κληρ', 'κληρονο'}, 'κληρονόμος': {'κληρ', 'κληρονο'}}
def rids(lemma): return set(MEND[lemma]) if lemma in MEND else _orig(lemma)
root2.rids = rids
import philip_relations_test as T          # imported after the mend, so the NT verses' roots are mended too
_lo = T.lemma_of
def lemma_of(w):
    f = T.fold(w)
    if f.startswith(('ηνεωγ', 'ανεωγ', 'ηνοιγ')): return 'ἀνοίγω'
    return _lo(w)
T.lemma_of = lemma_of
REN = ['A', 'A0', 'B', 'C', 'D']
CAL = [('2PE', 'JUD'), ('JUD', '2PE'), ('COL', 'EPH'), ('EPH', 'COL')]
LETTERBOOKS = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE',
               '1JN', '2JN', '3JN', 'JUD']

def book(bk):
    R, P = set(), set()
    for k, rs in T.NT.items():
        if k[0] == bk: R |= rs; P |= T.pairs(T.NTP[k])
    return R, P

def zs(R, P, targets, rng, skip):
    ALLTP = set().union(*(v[1].keys() for v in targets.values()))
    P = P & ALLTP
    keys = [k for k in T.NT if k[0] not in skip]; VP = {k: T.pairs(T.NTP[k]) & ALLTP for k in keys}; bg = []
    for _ in range(T.DRAWS):
        bR, bP = set(), set(); rng.shuffle(keys); i = 0
        while len(bR) < len(R) and i < len(keys):
            bR |= T.NT[keys[i]]; bP |= VP[keys[i]]; i += 1
        bg.append((bR, bP))
    z = {}
    for nm, (TR, TP, _) in targets.items():
        s = T.score(R, P, TR, TP)[0]; xs = [T.score(a, b, TR, TP)[0] for (a, b) in bg]
        mu = sum(xs) / len(xs); sd = (sum((x - mu) ** 2 for x in xs) / len(xs)) ** .5 or 1
        z[nm] = round((s - mu) / sd, 2)
    return z

def main():
    rng = random.Random(T.SEED)
    TG = {nm: T.target([(a, b, c, d)]) for (nm, a, b, c, d) in T.LETTERS}
    TG = {k: (R_, T.extend(P_), vv) for k, (R_, P_, vv) in TG.items()}
    out = {'mends': {k: sorted(v) for k, v in MEND.items()}, 'renderings': {}, 'calibration_eastern': {}, 'calibration_known': {}}
    items = {}
    for name in REN:
        R, P, wit, (found, seen) = T.rendering(name)
        z = zs(R, P, TG, rng, ('REV',))
        order = [k for k, _ in sorted(z.items(), key=lambda kv: -kv[1])]
        out['renderings'][name] = {'words': seen, 'lemmatized': found, 'roots': len(R), 'z': z, 'rank_philadelphia': order.index('Philadelphia') + 1}
        TR, TP, vv = TG['Philadelphia']
        items[name] = ({('ROOT', r) for r in R & TR}, wit)
        print(name, out['renderings'][name])
    # Philadelphia's single-root items: where they hold, and how many of the seven letters hold them
    allr = set().union(*(items[k][0] for k in REN))
    rows = []
    for it in sorted(allr, key=lambda x: -T.w(x[1])):
        r = it[1]; held = [k for k in REN if it in items[k][0]]
        nlet = [nm for nm, (TR, _, _) in TG.items() if r in TR]
        src = next(k for k in REN if it in items[k][0])
        rows.append({'root': r, 'weight': round(T.w(r), 2), 'held_in': held, 'persists_coptic_meaning': 'A0' in held and 'B' in held,
                     'in_C': 'C' in held, 'letters_holding': nlet, 'n_letters': len(nlet),
                     'philip': sorted({f'{n}:{wd}' for (n, wd) in items[src][1].get(r, ())}, key=lambda s: int(s.split(':')[0]))[:10]})
    out['philadelphia_roots'] = rows
    # the eastern calibration, mended
    for bk, church in [('JAS', 'Smyrna'), ('1PE', 'Pergamum'), ('2PE', 'Pergamum'), ('JUD', 'Sardis'), ('HEB', 'Thyatira'), ('1JN', 'Ephesus')]:
        R, P = book(bk); z = zs(R, P, TG, rng, ('REV', bk))
        order = [k for k, _ in sorted(z.items(), key=lambda kv: -kv[1])]
        out['calibration_eastern'][bk] = {'church': church, 'rank': order.index(church) + 1, 'first': order[0], 'z': z}
        print(bk, church, order.index(church) + 1, order[0])
    # the known-dependence calibration: the body against every other letter of the New Testament as a target
    for bk, partner in CAL:
        tg = {}
        for t in LETTERBOOKS:
            if t == bk: continue
            R_, P_ = book(t); tg[t] = (R_, T.extend(P_), None)
        R, P = book(bk); z = zs(R, P, tg, rng, (bk,) + tuple(LETTERBOOKS))
        order = [k for k, _ in sorted(z.items(), key=lambda kv: -kv[1])]
        out['calibration_known'][bk] = {'partner': partner, 'rank_of_partner': order.index(partner) + 1, 'of': len(order), 'top5': order[:5]}
        print(bk, partner, order.index(partner) + 1, order[:5])
    (H / 'PHIL-REL-01c-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')

if __name__ == '__main__':
    main()
