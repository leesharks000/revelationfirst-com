#!/usr/bin/env python3
"""genre_steps.py — the genre steps of GENERATION §C, coded by rule from the text (C.6).

The triangles are those of §C: a Thomas unit, a Gospel parallel named under it (*Innocent*), and a Gospel-trace row
at that parallel that takes one of the Thomas unit's Revelation verses. Both sides start at step 1 (a saying).

Step 2, a setting in a told life: a motion or position verb and a place, in one clause of narration.
  Gospel: a verse from 12 before the parallel through its last verse in which a motion/position verb
          (MOVE_G) stands in a narrative tense (indicative aorist, imperfect or pluperfect, third person)
          together with a place noun (PLACE_G).
  Thomas: the saying contains a motion/position verb (MOVE_C) and a place noun (PLACE_C), in any form.
          (Looser than the Greek: it can only count against the prediction.)
Step 3, a return to the end or a fulfilment: one of the marker sets, all its lemmas in one verse
  (Gospel: the parallel through 6 verses after it) or in the saying (Thomas).

Declared prediction: the Gospel side takes more steps than the Thomas side at more triangles than the reverse;
one-sided sign test over the triangles that differ, p < 0.05.

Usage: python3 genre_steps.py [--corpora …/alexanarch/data/corpora] [--repo …/revelationfirst-com]
"""
import argparse, collections, json, math, re, xml.etree.ElementTree as ET
from pathlib import Path

MOVE_G = {'ἔρχομαι', 'ἀπέρχομαι', 'εἰσέρχομαι', 'ἐξέρχομαι', 'προσέρχομαι', 'ἀναβαίνω', 'καταβαίνω', 'πορεύομαι',
          'εἰσπορεύομαι', 'ἐκπορεύομαι', 'περιάγω', 'ὑπάγω', 'κάθημαι', 'καθίζω', 'ἵστημι', 'ἀναχωρέω', 'ἐμβαίνω',
          'διαπορεύομαι', 'ἐπανάγω', 'συνάγω', 'περιπατέω', 'παραγίνομαι', 'ἐπισυνάγω'}
PLACE_G = {'θάλασσα', 'ὄρος', 'οἶκος', 'οἰκία', 'ἱερός', 'ναός', 'πόλις', 'κώμη', 'ὁδός', 'συναγωγή', 'ἔρημος', 'πλοῖον',
           'τόπος', 'ἀγρός', 'πεδινός', 'γαζοφυλάκιον', 'ὅριον', 'χώρα', 'Ἱεροσόλυμα', 'Ἰερουσαλήμ', 'Ἱερουσαλήμ', 'Γαλιλαία',
           'Καφαρναούμ', 'Βηθανία', 'Ἰουδαία', 'Ἰορδάνης', 'Βηθσαϊδά', 'Ἰεριχώ', 'Σαμάρεια', 'Ναζαρά', 'Ναζαρέθ', 'Ναζαρέτ', 'Τύρος',
           'Σιδών', 'Δεκάπολις', 'Γεννησαρέτ', 'Καισάρεια', 'Βηθλέεμ', 'Ἐλαιών', 'ἐλαιών', 'ἐλαία'}
MOVE_C = {'ⲉⲓ', 'ⲃⲱⲕ', 'ϩⲙⲟⲟⲥ', 'ⲁϩⲉⲣⲁⲧ', 'ⲁⲗⲉ', 'ⲙⲟⲟϣⲉ', 'ⲡⲱⲧ', 'ⲥⲱⲟⲩϩ', 'ⲕⲧⲟ'}
PLACE_C = {'ⲑⲁⲗⲁⲥⲥⲁ', 'ⲧⲟⲟⲩ', 'ⲏⲓ', 'ⲣⲡⲉ', 'ⲡⲟⲗⲓⲥ', 'ϯⲙⲉ', 'ϩⲓⲏ', 'ⲥⲩⲛⲁⲅⲱⲅⲏ', 'ϫⲁⲓⲉ', 'ϫⲟⲓ', 'ⲧⲟⲡⲟⲥ', 'ⲥⲱϣⲉ',
           'ⲓⲟⲩⲇⲁⲓⲁ', 'ⲓⲉⲣⲟⲩⲥⲁⲗⲏⲙ', 'ⲅⲁⲗⲓⲗⲁⲓⲁ', 'ⲕⲱⲙⲏ'}
END_G = [{'συντέλεια', 'αἰών'}, {'υἱός', 'ἄνθρωπος', 'ἔρχομαι'}, {'ἄγγελος'}, {'κάμινος'}, {'ἐγείρω', 'νεκρός'},
         {'παρουσία'}, {'ἡμέρα', 'ἔρχομαι'}, {'κρίσις', 'ἡμέρα'}]
END_C = [{'ⲥⲩⲛⲧⲉⲗⲉⲓⲁ'}, {'ϣⲏⲣⲉ', 'ⲣⲱⲙⲉ', 'ⲉⲓ'}, {'ⲁⲅⲅⲉⲗⲟⲥ'}, {'ϩⲟⲟⲩ', 'ⲉⲓ'}, {'ⲧⲱⲟⲩⲛ', 'ⲙⲟⲟⲩⲧ'}]
BOOK = {'Matthew': 'MAT', 'Mark': 'MRK', 'Luke': 'LUK', 'John': 'JHN'}
INN = {'Matt': 'Matthew', 'Mark': 'Mark', 'Luke': 'Luke', 'John': 'John'}


def gospels(corpora):
    V = collections.OrderedDict()  # (book, 'c:v') -> list of (lemma, narrative_motion)
    with open(corpora / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8') as f:
        h = f.readline().rstrip('\n').split('\t'); ix = {x: i for i, x in enumerate(h)}
        for line in f:
            c = line.rstrip('\n').split('\t'); ref = c[ix['ref']]; b = ref[:3]
            if b not in BOOK.values(): continue
            cv = ref[4:].split('!')[0]
            narr = (c[ix['mood']] == 'indicative' and c[ix['tense']] in ('aorist', 'imperfect', 'pluperfect')
                    and c[ix['person']] == 'third')
            V.setdefault((b, cv), []).append((c[ix['lemma']], narr))
    order = collections.defaultdict(list)
    for (b, cv) in V: order[b].append(cv)
    return V, order


def thomas(corpora):
    root = ET.parse(corpora / 'coptic-gnostic/original/thomas_gospel.tei.xml').getroot()
    T = {}
    for d in root.iter('{http://www.tei-c.org/ns/1.0}div1'):
        if (d.get('n') or '').isdigit():
            T[d.get('n')] = {w.get('lemma') for w in d.iter('{http://www.tei-c.org/ns/1.0}w') if w.get('lemma')}
    return T


def triangles(repo):
    tr = json.loads((repo / 'relations/api/v1/trace-readings.json').read_text())
    R = tr['records'] if 'records' in tr else tr['readings']
    G = {r['locus']: r for r in R if r['kind'] == 'generation-unit'}
    B = [r for r in R if r['trace'] == 'gospel-trace' and r['kind'] == 'borrowing']
    txt = (repo / 'unfolding/notebook/work/thomas/GENERATION.md').read_text()

    def refs(s):
        out, bk = [], None
        for m in re.finditer(r'(?:\b(Matt|Mark|Luke|John|[A-Z0-9][A-Za-z ]{1,10}?)\s+)?(\d+):(\d+)(?:[–-](\d+)(?::(\d+))?)?', s):
            b, c, v1, v2, v3 = m.groups()
            if b: bk = b.strip()
            if bk not in INN: continue
            c, v1 = int(c), int(v1)
            out.append((INN[bk], c, v1, int(v2), int(v3)) if v3 else (INN[bk], c, v1, c, int(v2) if v2 else v1))
        return out

    def lp(l):
        m = re.match(r'(\d+):(\d+)(?:[–-](\d+)(?::(\d+))?)?', l)
        if not m: return None
        c, v1, v2, v3 = m.groups(); c, v1 = int(c), int(v1)
        return (c, v1, int(v2), int(v3)) if v3 else (c, v1, c, int(v2) if v2 else v1)

    out, seen = [], set()
    for m in re.finditer(r'\n\*\*(\d+)\.\*\* (.*?)(?=\n\*\*\d+\.\*\* |\n## )', txt, re.S):
        n = m.group(1)
        if n in seen: continue
        seen.add(n)
        il = re.search(r'\*Innocent:\*(.*)', m.group(2))
        g = G.get(n)
        if not il or not g: continue
        for (bk, c1, v1, c2, v2) in refs(il.group(1)):
            for b in B:
                if b['work'] != bk: continue
                q = lp(b['locus'])
                if not q or (q[2], q[3]) < (c1, v1) or (c2, v2) < (q[0], q[1]): continue
                if set(b['revelation']) & set(g['revelation']):
                    out.append({'thomas': n, 'book': bk, 'ref': f'{bk} {c1}:{v1}-{c2}:{v2}', 'locus': b['locus'], 'span': q})
    # one triangle per Thomas unit and parallel reference, as §C counts them; the span covers its trace rows
    tri = {}
    for t in out:
        k = (t['thomas'], t['ref'])
        if k not in tri:
            tri[k] = dict(t)
        else:
            a, q = tri[k]['span'], t['span']
            tri[k]['span'] = min(a[:2], q[:2]) + max(a[2:], q[2:])
            tri[k]['locus'] += ', ' + t['locus']
    return list(tri.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--corpora', default='/home/claude/repos/alexanarch/data/corpora')
    ap.add_argument('--repo', default='/home/claude/repos/revelationfirst-com')
    a = ap.parse_args(); corpora, repo = Path(a.corpora), Path(a.repo)
    V, order = gospels(corpora); T = thomas(corpora); tri = triangles(repo)
    rows = []
    for t in tri:
        b = BOOK[t['book']]; seq = order[b]
        c1, v1, c2, v2 = t['span']
        i0 = seq.index(f'{c1}:{v1}'); i1 = seq.index(f'{c2}:{v2}')
        pre = seq[max(0, i0 - 12): i1 + 1]; post = seq[i0: min(len(seq), i1 + 7)]
        s2_g = [cv for cv in pre if any(n and l in MOVE_G for l, n in V[(b, cv)]) and any(l in PLACE_G for l, _ in V[(b, cv)])]
        s3_g = [cv for cv in post if any(m <= {l for l, _ in V[(b, cv)]} for m in END_G)]
        L = T[t['thomas']]
        s2_t = bool(L & MOVE_C) and bool(L & PLACE_C)
        s3_t = any(m <= L for m in END_C)
        g_steps = 1 + bool(s2_g) + bool(s3_g); t_steps = 1 + s2_t + s3_t
        rows.append({**t, 'span': list(t['span']), 'gospel_steps': g_steps, 'thomas_steps': t_steps,
                     'gospel_step2_at': s2_g, 'gospel_step3_at': s3_g, 'thomas_step2': s2_t, 'thomas_step3': s3_t})
    more = sum(r['gospel_steps'] > r['thomas_steps'] for r in rows)
    fewer = sum(r['gospel_steps'] < r['thomas_steps'] for r in rows)
    n = more + fewer
    p = sum(math.comb(n, k) for k in range(more, n + 1)) / 2 ** n if n else 1.0
    res = {'what': 'GENERATION §C.6: genre steps coded by rule (genre_steps.py).', 'triangles': len(rows),
           'gospel_more_steps': more, 'thomas_more_steps': fewer, 'equal': len(rows) - n, 'sign_test_p_one_sided': p,
           'thomas_step_counts': dict(collections.Counter(r['thomas_steps'] for r in rows)),
           'gospel_step_counts': dict(collections.Counter(r['gospel_steps'] for r in rows)), 'rows': rows}
    (Path(__file__).with_name('genre-steps.json')).write_text(json.dumps(res, ensure_ascii=False, indent=1) + '\n')
    for r in sorted(rows, key=lambda r: (int(r['thomas']), r['book'])):
        print(f"Th{r['thomas']:>3} {r['book']:8} {r['locus']:10} T={r['thomas_steps']} G={r['gospel_steps']} "
              f"s2@{','.join(r['gospel_step2_at'][:3])} s3@{','.join(r['gospel_step3_at'][:3])}")
    print({k: v for k, v in res.items() if k != 'rows'})


if __name__ == '__main__':
    main()
