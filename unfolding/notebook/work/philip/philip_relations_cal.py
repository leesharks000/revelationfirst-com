#!/usr/bin/env python3
"""PHIL-REL-01b: calibration of PHIL-REL-01 on the eastern letters whose churches the vision gives (custody 5.19gr).

Added after PHIL-REL-01 ran (Philadelphia ranked fifth of seven in A, A0, B and C), and sealed before it runs. The question it
answers is whether the instrument can see the relation at all. The same score, background and targets are run with each eastern
letter in the New Testament as the body, in its own Greek (MACULA lemmas, verse as sentence): James (Smyrna), 1 Peter and 2 Peter
(Pergamum), Jude (Sardis), Hebrews (Thyatira), 1 John (Ephesus), after The Unfinished Original §5 and PHILIP-FRAME §2 (T1-T8).
Barnabas (Laodicea) is not in MACULA and is not run. The draws exclude the body's own book.
A letter that ranks its church first, or near it, shows the instrument can see the relation the vision gives; one that does not
shows the instrument's limit on that relation. PHIL-REL-01's result is read through this one.
COVERAGE: as PHIL-REL-01 (LEMMA, ROOT, OPP, PAIR; not FRAME, FIELD, SPAN, RECIP, order)."""
import collections, json, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_relations_test as T
BODIES = [('JAS', 'Smyrna'), ('1PE', 'Pergamum'), ('2PE', 'Pergamum'), ('JUD', 'Sardis'), ('HEB', 'Thyatira'), ('1JN', 'Ephesus')]
def body(bk):
    R, P = set(), set()
    for k, rs in T.NT.items():
        if k[0] == bk: R |= rs; P |= T.pairs(T.NTP[k])
    return R, P
def draws(k_roots, rng, ALLTP, skip):
    keys = [k for k in T.NT if k[0] not in ('REV', skip)]; out = []
    VP = {k: T.pairs(T.NTP[k]) & ALLTP for k in keys}
    for _ in range(T.DRAWS):
        R, P = set(), set(); rng.shuffle(keys); i = 0
        while len(R) < k_roots and i < len(keys):
            R |= T.NT[keys[i]]; P |= VP[keys[i]]; i += 1
        out.append((R, P))
    return out
def main():
    rng = random.Random(T.SEED)
    TG = {nm: T.target([(a, b, c, d)]) for (nm, a, b, c, d) in T.LETTERS}
    TG = {k: (R_, T.extend(P_), vv) for k, (R_, P_, vv) in TG.items()}
    ALLTP = set().union(*(v[1].keys() for v in TG.values()))
    out = {}
    for bk, church in BODIES:
        R, P = body(bk); P &= ALLTP
        bg = draws(len(R), rng, ALLTP, bk); z = {}
        for nm, (TR, TP, vv) in TG.items():
            s = T.score(R, P, TR, TP)[0]; xs = [T.score(bR, bP, TR, TP)[0] for (bR, bP) in bg]
            mu = sum(xs) / len(xs); sd = (sum((x - mu) ** 2 for x in xs) / len(xs)) ** .5 or 1
            z[nm] = round((s - mu) / sd, 2)
        order = [k for k, _ in sorted(z.items(), key=lambda kv: -kv[1])]
        out[bk] = {'church': church, 'roots': len(R), 'z': z, 'rank_of_church': order.index(church) + 1, 'first': order[0]}
        print(bk, church, len(R), 'rank', order.index(church) + 1, 'first', order[0], z)
    (H / 'PHIL-REL-01b-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
if __name__ == '__main__':
    main()
