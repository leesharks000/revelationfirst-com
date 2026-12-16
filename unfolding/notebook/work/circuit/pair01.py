#!/usr/bin/env python3
"""PAIR-01: the seven positions of Testament, Edition IV (EA-TESTAMENT-04), speaker letter against assembly letter, for The Circuit
(Sparrow Wells, draft v0.1, §8). Lee Sharks, 2026-12-16 11:47: "lets run instruments in the remaining pairs. and lets read them
carefully without instruments, as well."

Sealed before it runs (the commit that adds this file).

Two levels.
 (1) BODY. Each speaker body against the seven assembly bodies, and each assembly body against the six speaker bodies, with
     PHIL-REL-01c's score and z (philip_relations_01c.zs: LEMMA/ROOT, OPP, PAIR with SAME and OPPOSE, the floor's three ROOT2
     conflations mended), background drawn from the New Testament outside the letters (as its known-dependence calibration,
     where 2 Peter-Jude and Colossians-Ephesians rank first of 20). Reported: each partner's rank among the alternatives, and a
     permutation test of the edition's assignment (every assignment of the six speakers to distinct assemblies, 7P6 = 5040):
     how many give a sum of partner ranks at most the edition's.
     Speakers: James; 1-2 Peter; 1-3 John; Hebrews; Jude; Philip (#1844) in renderings C and D (PHIL-REL-01: C the witnessed and
     read Greek without the rule-R words; D only the Greek words the Coptic carries). Assemblies: Galatians; 1-2 Thessalonians;
     Romans; 1-2 Corinthians; Ephesians; Philippians; Colossians. The letters set "above" (1-2 Timothy, Titus, Philemon) and the
     reader's leaves (position 7's speaker side: Thomas and Antioch) are not scored here.
     Known confounds, stated before the run: Jude and 2 Peter share text (so 1-2 Peter and Jude may each pull the other's partner);
     Colossians and Ephesians share text (so Ephesus and Colossae may trade).
 (2) VERSE, for the three pairs not yet read (John-Rome, Jude-Ephesus, Philip-Philippi): every verse (Philip: every unit) of the
     speaker against every verse of the assembly. NT-NT by instrument/relations.score(A, B, ('PAIR', 'FRAME')) (the floor's V2:
     pairs SAME/OPPOSE, frames SAME/NEGATE/EXCHANGE/OPPOSE), top 25 with witnesses; Philip-Philippians by T.score on the unit's and
     the verse's roots and pairs (C and D), top 25 with witnesses. Plus, per pair, the shared roots by rarity (ln N/df), top 30.
COVERAGE: LEMMA, ROOT (ROOT2 mended), OPP, PAIR, FRAME (NT-NT verse level only). Not: FIELD, SPAN, RECIP, sequence, order,
argument without shared roots. A verse-level list is a list of entry points for reading, not a mapping."""
import itertools, json, pathlib, random, sys, collections
H = pathlib.Path(__file__).resolve().parent; W = H.parent
sys.path.insert(0, str(W / 'philip')); sys.path.insert(0, str(W / 'instrument'))
import philip_relations_01c as C01
T = C01.T
import relations as REL

SPEAKERS = [('James', ['JAS']), ('Peter', ['1PE', '2PE']), ('John', ['1JN', '2JN', '3JN']), ('Hebrews', ['HEB']), ('Jude', ['JUD']),
            ('Philip', 'PHILIP')]
ASSEMBLIES = [('Galatia', ['GAL']), ('Thessalonica', ['1TH', '2TH']), ('Rome', ['ROM']), ('Corinth', ['1CO', '2CO']),
              ('Ephesus', ['EPH']), ('Philippi', ['PHP']), ('Colossae', ['COL'])]
PARTNER = {'James': 'Galatia', 'Peter': 'Thessalonica', 'John': 'Rome', 'Hebrews': 'Corinth', 'Jude': 'Ephesus', 'Philip': 'Philippi'}
SKIP = tuple(C01.LETTERBOOKS)

def body(books):
    R, P = set(), set()
    for bk in books:
        r, p = C01.book(bk); R |= r; P |= p
    return R, P

def philip(ren):
    R, P, wit, _ = T.rendering(ren); return R, P, wit

def ranks(z, partner):
    order = [k for k, _ in sorted(z.items(), key=lambda kv: -kv[1])]; return order.index(partner) + 1, order

def perm_test(zmat, speakers, assemblies, observed):
    better = total = 0
    for perm in itertools.permutations(assemblies, len(speakers)):
        s = 0
        for sp, a in zip(speakers, perm):
            order = sorted(zmat[sp].items(), key=lambda kv: -kv[1]); s += [k for k, _ in order].index(a) + 1
        total += 1; better += s <= observed
    return better, total

def unit_sets(ren):
    sent = collections.defaultdict(set); sentP = collections.defaultdict(set); wit = collections.defaultdict(set)
    for (n, si, wd, lay) in T.TOK:
        if lay not in T.KEEP[ren]: continue
        lem = T.lemma_of(wd); rs = T.roots(lem)
        for r in rs: wit[n].add((r, wd))
        sent[(n, si)] |= rs
        if lem not in T.PROPER: sentP[(n, si)] |= rs
    U = collections.defaultdict(lambda: [set(), set()])
    for (n, si), rs in sent.items(): U[n][0] |= rs
    for (n, si), rs in sentP.items(): U[n][1] |= T.pairs(rs)
    return U, wit

def verses(books): return [k for k in T.NT if k[0] in books]

def shared_roots(R1, R2, n=30):
    return [(r, round(T.w(r), 2)) for r in sorted(R1 & R2, key=lambda r: -T.w(r))[:n]]

def main():
    rng = random.Random(T.SEED); out = {'coverage': 'LEMMA, ROOT (ROOT2 mended), OPP, PAIR; FRAME at NT-NT verse level', 'body': {}, 'verse': {}}
    AS = {nm: body(bks) for nm, bks in ASSEMBLIES}
    ASt = {nm: (R, T.extend(P), None) for nm, (R, P) in AS.items()}
    SP = {}
    for nm, bks in SPEAKERS:
        if bks == 'PHILIP':
            for ren in ('C', 'D'):
                R, P, _ = philip(ren); SP[f'Philip-{ren}'] = (R, P, [])
        else:
            R, P = body(bks); SP[nm] = (R, P, bks)
    # (1a) speaker -> the seven assemblies
    zs_sp = {}
    for nm, (R, P, bks) in SP.items():
        z = C01.zs(R, P, ASt, rng, tuple(bks) + SKIP); zs_sp[nm] = z
        partner = PARTNER[nm.split('-')[0]]; rk, order = ranks(z, partner)
        out['body'].setdefault('speaker_to_assembly', {})[nm] = {'partner': partner, 'rank': rk, 'of': 7, 'order': order, 'z': z}
        print('S->A', nm, partner, rk, order[:3])
    # (1b) assembly -> the six speakers (Philip as C and, separately, as D)
    for ren in ('C', 'D'):
        SPt = {nm.split('-')[0]: (R, T.extend(P), None) for nm, (R, P, _) in SP.items() if not nm.startswith('Philip') or nm == f'Philip-{ren}'}
        for nm, (R, P) in AS.items():
            bks = dict(ASSEMBLIES)[nm]
            z = C01.zs(R, P, SPt, rng, tuple(bks) + SKIP)
            sp_partner = [s for s, a in PARTNER.items() if a == nm]
            if not sp_partner: continue
            rk, order = ranks(z, sp_partner[0])
            out['body'].setdefault(f'assembly_to_speaker_Philip{ren}', {})[nm] = {'partner': sp_partner[0], 'rank': rk, 'of': 6, 'order': order, 'z': z}
            print('A->S', ren, nm, sp_partner[0], rk, order[:3])
    # permutation test, speaker -> assembly, with Philip as C and as D
    for ren in ('C', 'D'):
        names = ['James', 'Peter', 'John', 'Hebrews', 'Jude', f'Philip-{ren}']
        zm = {n.split('-')[0]: zs_sp[n] for n in names}
        obs = sum(out['body']['speaker_to_assembly'][n]['rank'] for n in names)
        b, t = perm_test(zm, [n.split('-')[0] for n in names], [a for a, _ in ASSEMBLIES], obs)
        out['body'][f'permutation_Philip{ren}'] = {'sum_of_partner_ranks': obs, 'assignments_at_most': b, 'of': t, 'p': round(b / t, 4)}
        print('perm', ren, obs, b, t)
    # (2) verse level for the three unread pairs
    for sp_nm, sp_bks, as_nm, as_bks in [('John', ['1JN', '2JN', '3JN'], 'Rome', ['ROM']), ('Jude', ['JUD'], 'Ephesus', ['EPH'])]:
        A, B = verses(sp_bks), verses(as_bks); rows = []
        for a in A:
            for b in B:
                s, m = REL.score(a, b, ('PAIR', 'FRAME'))
                if s > 0: rows.append((s, a, b, m))
        rows.sort(key=lambda x: -x[0])
        out['verse'][f'{sp_nm}-{as_nm}'] = {
            'instrument': "relations.score(('PAIR','FRAME'))", 'pairs_scored': len(A) * len(B), 'pairs_positive': len(rows),
            'top': [{'s': round(s, 2), 'speaker': f'{a[0]} {a[1]}', 'assembly': f'{b[0]} {b[1]}', 'matches': [[t, repr(k)] for t, k in m]} for s, a, b, m in rows[:25]],
            'shared_roots': shared_roots(body(sp_bks)[0], body(as_bks)[0])}
        print('verse', sp_nm, as_nm, len(rows), [(round(s, 1), a[1], b[1]) for s, a, b, _ in rows[:5]])
    PHP = verses(['PHP'])
    for ren in ('C', 'D'):
        U, wit = unit_sets(ren); rows = []
        for n, (R, P) in U.items():
            for k in PHP:
                TR, TP = T.NT[k], T.extend(T.pairs(T.NTP[k]))
                s, root, opp, pair, held, oppl = T.score(R, P, TR, TP)
                if s > 0: rows.append((s, n, k, sorted(R & TR), sorted(held), sorted(oppl)))
        rows.sort(key=lambda x: -x[0])
        out['verse'][f'Philip{ren}-Philippi'] = {
            'instrument': 'T.score (ROOT, OPP, PAIR) per unit against each verse', 'top': [
                {'s': round(s, 2), 'unit': n, 'assembly': f'PHP {k[1]}', 'roots': [[r, round(T.w(r), 2)] for r in rr],
                 'pairs': [list(map(str, h)) for h in hh], 'opp': [list(o) for o in oo],
                 'philip_words': sorted({wd for (r, wd) in wit[n] if r in rr})} for s, n, k, rr, hh, oo in rows[:25]],
            'shared_roots': shared_roots(philip(ren)[0], body(['PHP'])[0])}
        print('verse Philip', ren, [(round(s, 1), n, k[1]) for s, n, k, *_ in rows[:5]])
    (H / 'PAIR-01-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')

if __name__ == '__main__':
    main()
