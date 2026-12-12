#!/usr/bin/env python3
"""CATH-03: Philip against the vision's two fronts (custody 5.19gt).

Added after CATH-02 ran, and sealed before it runs. Lee Sharks asked whether Philip belongs with the Catholic letters more than it
has been given credit for; CATH-02 put its vocabulary nearest John's Gospel and the Apostolic Fathers. In The Unfinished Original the
Catholic letters are not a group of their own: they are the eastern front, the letters filed by name (James, Peter, John, Hebrews in the
midst, Jude) with Matthew and John beyond them; the western front is Paul's letters filed by place, with Luke and Mark beyond them.
This test reads Philip against those two fronts, by CATH-02's measure (ROOT2 idf cosine for language, Louw–Nida proportions for theme;
200 seeded samples of 2000 content tokens per group).
GROUPS: East = James, 1–2 Peter, 1–3 John, Jude, Hebrews, Matthew, John; West = the thirteen Pauline letters, Luke, Mark. Also the
letters alone (East letters, West letters) and the Gospels alone (Matthew and John; Luke and Mark).
CALIBRATION: every book of both fronts placed with its own book left out of its front's samples; the share placed on its own front.
Philip as C and D (CATH-01's renderings).
"""
import json, pathlib, random, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_catholic_test2 as Q, philip_catholic_test as K, philip_relations_test as T
EL = ['JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD', 'HEB']; WL = K.PAUL
EG, WG = ['MAT', 'JHN'], ['LUK', 'MRK']
SETS = {'fronts': {'East': EL + EG, 'West': WL + WG}, 'letters': {'East letters': EL, 'West letters': WL}, 'gospels': {'Matthew and John': EG, 'Luke and Mark': WG}}
def main():
    rng = random.Random(Q.SEED); out = {}
    for sname, groups in SETS.items():
        U = {g: Q.units_nt(set(b)) for g, b in groups.items()}
        SAMP = {g: [Q.sample(U[g], rng) for _ in range(Q.DRAWS)] for g in U}
        def place(R, D, leave=None):
            res = {}
            vr, vd = Q.vecR(R), Q.vecD(D)
            for g in U:
                sm = SAMP[g] if leave is None or leave not in groups[g] else [Q.sample(U[g], rng, leave) for _ in range(Q.DRAWS)]
                xr = [Q.cos(vr, a) for a, _ in sm]; xd = [Q.cos(vd, b) for _, b in sm]
                mr, md = sum(xr) / len(xr), sum(xd) / len(xd)
                res[g] = {'language': round(mr, 4), 'language_sd': round((sum((x - mr) ** 2 for x in xr) / len(xr)) ** .5, 4),
                          'theme': round(md, 4), 'theme_sd': round((sum((x - md) ** 2 for x in xd) / len(xd)) ** .5, 4)}
            return res
        cal = {}
        for g, bks in groups.items():
            for bk in bks:
                R, D = [], []
                for b, (r, d) in U[g]:
                    if b == bk: R += r; D += d
                p = place(R, D, bk)
                cal[bk] = {'front': g, 'language': max(p, key=lambda x: p[x]['language']), 'theme': max(p, key=lambda x: p[x]['theme'])}
        acc = {k: round(sum(v[k] == v['front'] for v in cal.values()) / len(cal), 3) for k in ('language', 'theme')}
        ph = {}
        for name, lays in {'C': {'witnessed', 'read'}, 'D': {'witnessed'}}.items():
            R, D, *_ = K.toks_of_words([wd for (n, si, wd, lay) in T.TOK if lay in lays]); ph[name] = place(R, D)
        out[sname] = {'calibration': cal, 'accuracy': acc, 'philip': ph}
        print(sname, 'accuracy', acc); print('  misplaced:', {k: v for k, v in cal.items() if v['language'] != v['front'] or v['theme'] != v['front']})
        for n, p in ph.items(): print('  philip', n, p)
    (H / 'CATH-03-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
if __name__ == '__main__':
    main()
