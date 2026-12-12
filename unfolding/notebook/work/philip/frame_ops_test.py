#!/usr/bin/env python3
"""OPS-01: the frame operations, read on the eastern letters against the seven church letters, with letters of ordinary
convention as the control (custody 5.19gs).

Lee Sharks, 2026-12-12 03:34: "lets do so", to the test named at the close of PHIL-REL-01-RESULTS.md: "an instrument of
operations ... the frame operations T1–T8, read on the six eastern letters in their Greek, with matched controls from ordinary
epistolary convention", which is the other half of ChatGPT's report (PHILIP-GREEK §3.2): "T1–T8 currently identify possible
transformations; they do not yet establish that the designated church supplies each letter's frame better than another church or
ordinary letter conventions." Sealed before it runs; results to OPS-01-results.json and OPS-01-RESULTS.md.

WHAT IS COMPARED. The operations of PHILIP-FRAME §2 take parts of a church letter into parts of a letter's frame:
  T1 the speaker's titles into the sender; T2 the church's praise into the addressees; T4 the promise into the blessing;
  T5 "hold fast" into the last charge; T6 "I come" into the visit; T7 the named faithful one into the companion;
  T8 "the one who has an ear" into the closing grace.
The parts are fixed by position and formula, never by match, so that nothing is chosen because it fits:
  church letter (Rev 2–3)  HEAD    its first verse (the address to the angel and "Thus says" with the titles)
                           CLOSE   from the first verse holding νικάω or οὖς to the letter's end (the promise and the ear)
                           BODY    the verses between
  any letter               PRESCRIPT  its first 60 Greek words
                           CLOSING    its last 120 Greek words
Four pairings, each a family of the operations, and their sum:
  P1 PRESCRIPT ~ HEAD   (T1)        P2 PRESCRIPT ~ BODY  (T2, with T3's greeting as convention)
  P3 CLOSING ~ CLOSE    (T4, T8)    P4 CLOSING ~ BODY    (T5, T6, T7)
THE LINKS (INSTRUMENT-FLOOR.md): ROOT (ROOT2; the same word included), OPP (opposed roots), PAIR (two roots in one sentence of the
letter and one verse of the church letter; SAME or OPPOSE), weighted ln(N / df) over New Testament verses, through
philip_relations_test.score. Not seen: FRAME (the controls outside the New Testament have no frames), FIELD, SPAN, order.
Every letter, New Testament or not, is lemmatized the same way, by its forms' lemmas in MACULA (the share read is reported);
editors' references in the seated texts (Latin letters and numerals) are dropped.
THE BODIES AND THE CHURCH THE VISION GIVES EACH (The Unfinished Original §5; PHILIP-FRAME §2):
  James: Smyrna. 1 Peter, 2 Peter: Pergamum. Jude: Sardis. Hebrews: Thyatira. 1, 2, 3 John: Ephesus. Barnabas: Laodicea.
  The six groups are James, Peter, Jude, Hebrews, John and Barnabas; a group of more than one letter takes the mean of its ranks.
THE CONTROLS (ordinary convention): Paul's thirteen letters (MACULA); and the letters of the Apostolic Fathers seated in the
archive: 1 Clement; Ignatius to the Ephesians, Magnesians, Trallians, Romans, Philadelphians, Smyrnaeans and to Polycarp;
Polycarp to the Philippians (chapters 1–9, the Greek; 10–14 survive in Latin); the Martyrdom of Polycarp (the Smyrnaeans' letter).
The two control groups are reported apart and together; the main reading is against both together.
THE STATISTIC. For a body B, pairing k and church j: z = (score(B, j) − mean over the controls of score(c, j)) / their spread,
so that a church letter whose parts suit every letter does not win by that. The rank of B's assigned church among the seven by z.
Under the null (the assignment carries nothing), each group's rank is uniform on 1..7; the p of the observed mean rank over the six
groups is read from 200,000 seeded draws.
THE POSITIVE CONTROL: the frame of PHILIP-FRAME §4.1–4.2, built from Philadelphia by the operations, read as a letter with church
Philadelphia. It must rank Philadelphia first if the instrument can see what the operations do; it is not evidence, by construction.
THE ASIDE: Ignatius to the Ephesians, Philadelphians and Smyrnaeans: where their own city's church letter ranks (leave-one-out).
"""
import collections, json, pathlib, random, re, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_relations_test as T
items = T.items
C = pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
SEED, DRAWS, NPRE, NCLO = 20261212, 200000, 60, 120
CHURCH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
SPAN = {'Ephesus': (2, 1, 2, 7), 'Smyrna': (2, 8, 2, 11), 'Pergamum': (2, 12, 2, 17), 'Thyatira': (2, 18, 2, 29),
        'Sardis': (3, 1, 3, 6), 'Philadelphia': (3, 7, 3, 13), 'Laodicea': (3, 14, 3, 22)}
BODIES = {'JAS': 'Smyrna', '1PE': 'Pergamum', '2PE': 'Pergamum', 'JUD': 'Sardis', 'HEB': 'Thyatira', '1JN': 'Ephesus',
          '2JN': 'Ephesus', '3JN': 'Ephesus', 'Barnabas': 'Laodicea'}
GROUPS = {'James': ['JAS'], 'Peter': ['1PE', '2PE'], 'Jude': ['JUD'], 'Hebrews': ['HEB'], 'John': ['1JN', '2JN', '3JN'], 'Barnabas': ['Barnabas']}
PAUL = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM']
GREEK = re.compile(r"[Ͱ-Ͽἀ-῿]+[’']?")
SENT = re.compile(r"[.;·;:]")

def verse_key(bk, cv): return (bk, cv)
def rev_parts():
    parts = {}
    for ch, (c0, v0, c1, v1) in SPAN.items():
        vs = sorted([cv for (bk, cv) in T.NT if bk == 'REV' and (c0, v0) <= tuple(map(int, cv.split(':'))) <= (c1, v1)],
                    key=lambda s: tuple(map(int, s.split(':'))))
        txt = items.text({'REV'})
        close_from = next(i for i, cv in enumerate(vs) if i > 0 and re.search(r'νικ|οὖς', txt[('REV', cv)]))
        head, body, close = vs[:1], vs[1:close_from], vs[close_from:]
        def el(vv):
            R, P = set(), set()
            for cv in vv: R |= T.NT[('REV', cv)]; P |= T.pairs(T.NTP[('REV', cv)])
            return R, T.extend(P)
        parts[ch] = {'HEAD': el(head), 'BODY': el(body), 'CLOSE': el(close), 'verses': {'HEAD': head, 'BODY': body, 'CLOSE': close}}
    return parts

def words_nt(bk):
    out = []
    for r in items._read():
        if r['ref'].split('!')[0].split()[0] != bk: continue
        out.append(r['text']);
        if r['after'] and SENT.search(r['after']): out.append('.')
    return out
def words_text(s):
    s = re.sub(r'=== .*? ===|##### .*', ' ', s)
    s = re.sub(r'\b[IVX]*\s*[A-Za-z][A-Za-z.]*\s*\d+[,.\d\s-]*', ' ', s)   # editors' references (Jude 2, I Cor. 1, 3)
    out = []
    for tok in re.findall(r"[Ͱ-Ͽἀ-῿]+[’']?|[.;·;:]", s):
        out.append('.' if SENT.fullmatch(tok) else tok)
    return out
def ignatius():
    t = (C / 'ignatius-greek/text/ignatius-epistulae.txt').read_text(encoding='utf-8')
    names = {1: 'Ign. Eph.', 2: 'Ign. Magn.', 3: 'Ign. Trall.', 4: 'Ign. Rom.', 5: 'Ign. Phld.', 6: 'Ign. Smyrn.', 7: 'Ign. Pol.'}
    parts = re.split(r'=== epistle (\d+) ===', t)
    return {names[int(parts[i])]: words_text(parts[i + 1]) for i in range(1, len(parts), 2)}
def af():
    out = {'1 Clement': words_text((C / 'clement-of-rome-greek/text/1-clement.txt').read_text(encoding='utf-8'))}
    out.update(ignatius())
    pol = (C / 'polycarp-and-martyrium/text/polycarp-philippians.txt').read_text(encoding='utf-8')
    out['Pol. Phil.'] = words_text(pol.split('=== chapter 10 ===')[0])
    out['Mart. Pol.'] = words_text((C / 'polycarp-and-martyrium/text/martyrium-polycarpi.txt').read_text(encoding='utf-8'))
    out['Barnabas'] = words_text((C / 'barnabas/text/barnabas.txt').read_text(encoding='utf-8'))
    return out
def frame_letter():
    s = (H / 'PHILIP-FRAME-v0.1.md').read_text(encoding='utf-8')
    pre = re.search(r'### 4\.1.*?\n> (⟦Φίλιππος.*?⟧)', s, re.S).group(1)
    clo = re.search(r'### 4\.2.*?\n> (⟦Ὑμεῖς.*?⟧)', s, re.S).group(1)
    return words_text(pre.strip('⟦⟧')), words_text(clo.strip('⟦⟧'))

def element(ws):
    R, P, sent, seen, read = set(), set(), set(), 0, 0
    for w in ws + ['.']:
        if w == '.':
            P |= T.pairs({r for r in sent}); sent = set(); continue
        lem = T.lemma_of(w); seen += 1; read += lem is not None
        rs = T.roots(lem); R |= rs
        if lem not in T.PROPER: sent |= rs
    return R, P, seen, read
def frame_of(ws):
    gw = [w for w in ws if w != '.']
    if len(gw) < NPRE + NCLO: return None
    # cut by Greek word count, keeping the sentence marks inside each span
    idx = [i for i, w in enumerate(ws) if w != '.']
    pre = ws[:idx[NPRE - 1] + 1]; clo = ws[idx[-NCLO]:]
    return element(pre), element(clo)

PAIRING = {'P1': ('PRE', 'HEAD'), 'P2': ('PRE', 'BODY'), 'P3': ('CLO', 'CLOSE'), 'P4': ('CLO', 'BODY')}
def scores(fr, parts):
    (pR, pP, *_), (cR, cP, *_) = fr
    out = {}
    for k, (side, part) in PAIRING.items():
        R, P = (pR, pP) if side == 'PRE' else (cR, cP)
        for ch in CHURCH:
            TR, TPX = parts[ch][part]
            out[(k, ch)] = T.score(R, P & TPX.keys(), TR, TPX)[0]
    for ch in CHURCH: out[('ALL', ch)] = sum(out[(k, ch)] for k in PAIRING)
    return out
def zrank(s, ctrl, church):
    res = {}
    for k in list(PAIRING) + ['ALL']:
        z = {}
        for ch in CHURCH:
            xs = [c[(k, ch)] for c in ctrl]; mu = sum(xs) / len(xs); sd = (sum((x - mu) ** 2 for x in xs) / len(xs)) ** .5 or 1
            z[ch] = (s[(k, ch)] - mu) / sd
        order = sorted(CHURCH, key=lambda c: -z[c])
        res[k] = {'rank': order.index(church) + 1, 'first': order[0], 'z': {c: round(z[c], 2) for c in CHURCH}}
    return res

def main():
    parts = rev_parts()
    texts = {bk: words_nt(bk) for bk in ['JAS', '1PE', '2PE', 'JUD', 'HEB', '1JN', '2JN', '3JN'] + PAUL}
    texts.update(af())
    FR = {k: frame_of(v) for k, v in texts.items()}
    short = [k for k, v in FR.items() if v is None]
    pre, clo = frame_letter(); FR['Philip frame'] = (element(pre), element(clo))
    S = {k: scores(v, parts) for k, v in FR.items() if v is not None}
    CONV_NT = [k for k in PAUL if k in S]
    CONV_AF = [k for k in ['1 Clement', 'Ign. Eph.', 'Ign. Magn.', 'Ign. Trall.', 'Ign. Rom.', 'Ign. Phld.', 'Ign. Smyrn.', 'Ign. Pol.', 'Pol. Phil.', 'Mart. Pol.'] if k in S]
    out = {'coverage': 'ROOT (ROOT2), OPP, PAIR (SAME, OPPOSE); not FRAME, FIELD, SPAN, order',
           'parts_of_the_church_letters': {ch: parts[ch]['verses'] for ch in CHURCH}, 'too_short_for_a_frame': short,
           'lemmatized': {k: [FR[k][0][3], FR[k][0][2], FR[k][1][3], FR[k][1][2]] for k in FR if FR[k]}, 'controls': {}}
    rng = random.Random(SEED)
    for cname, ctrl_keys in (('both', CONV_NT + CONV_AF), ('Paul', CONV_NT), ('Apostolic Fathers', CONV_AF)):
        res = {'bodies': {}, 'groups': {}}
        for b, ch in BODIES.items():
            if b in S: res['bodies'][b] = zrank(S[b], [S[c] for c in ctrl_keys if c != b], ch)
        for k in list(PAIRING) + ['ALL']:
            g = {gn: sum(res['bodies'][b][k]['rank'] for b in bs if b in res['bodies']) / len([b for b in bs if b in res['bodies']])
                 for gn, bs in GROUPS.items() if any(b in res['bodies'] for b in bs)}
            obs = sum(g.values()) / len(g)
            n = len(g); hit = 0
            sizes = [len([b for b in GROUPS[gn] if b in res['bodies']]) for gn in g]
            for _ in range(DRAWS):
                m = sum(sum(rng.randint(1, 7) for _ in range(sz)) / sz for sz in sizes) / n
                hit += m <= obs
            res['groups'][k] = {'ranks': g, 'mean_rank': round(obs, 2), 'p': round(hit / DRAWS, 4), 'firsts': sum(1 for v in g.values() if v == 1)}
        res['positive_control'] = zrank(S['Philip frame'], [S[c] for c in ctrl_keys], 'Philadelphia')
        res['aside_ignatius'] = {k: zrank(S[k], [S[c] for c in ctrl_keys if c != k], city)
                                 for k, city in (('Ign. Eph.', 'Ephesus'), ('Ign. Phld.', 'Philadelphia'), ('Ign. Smyrn.', 'Smyrna')) if k in S}
        out['controls'][cname] = res
    (H / 'OPS-01-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1, default=str), encoding='utf-8')
    for cname, res in out['controls'].items():
        print('==', cname)
        for k, g in res['groups'].items(): print(' ', k, g)
        print('  positive control:', {k: (v['rank'], v['first']) for k, v in res['positive_control'].items()})
        print('  ignatius:', {n: {k: v['rank'] for k, v in r.items()} for n, r in res['aside_ignatius'].items()})
    print('too short:', short); print('lemmatized (pre read/seen, clo read/seen):', out['lemmatized'])

if __name__ == '__main__':
    main()
