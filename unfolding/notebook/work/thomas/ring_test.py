#!/usr/bin/env python3
"""ring_test.py — the sealed ring test for Revelation and Thomas (GENERATION §E).

The pairs are fixed by rule before any position is looked at, and the rule is the same for both books.

  unit      Revelation: the verse (Nestle 1904, MACULA Greek, 405 verses).
            Thomas: the saying (Coptic SCRIPTORIUM NHC II, div1 n=0..114; the closing subtitle excluded).
  tokens    content lemmas, in order within the unit.
            Greek classes: noun, verb, adj, adv, num.
            Coptic types: N, NPROP, V, VSTAT, VIMP, VBD, ADV, NUM.
  pair      a contiguous k-gram of content lemmas that occurs in exactly two distinct units.
            Several k-grams joining the same two units count as one pair. Primary k = 3; k = 2 and k = 4 reported beside it.
  axis      (position of first + position of second) / 2.
  window    w = round(0.02 * number of units): Revelation 8 verses, Thomas 2 sayings.
  S1        the best fold: the axis c (in half-unit steps) that the most pairs fall within w of; its count.
  S2        the middle: the count of pairs whose axis falls within w of the arithmetic middle.
  S3        nesting: Spearman correlation of first against second position over the pairs (a ring is negative).
  null      the order of the units permuted, 10,000 times (seed 20261211); the pairs keep their units.
            p is the share of permutations at least as extreme as the observed value
            (S1, S2: count at least as large; S3: correlation at least as negative).

Usage: python3 ring_test.py [--corpora /path/to/alexanarch/data/corpora] [--out ring-test.json]
       python3 ring_test.py --second   (E.5: pairs at least a quarter of the book apart, k = 2 and 3; ring-test-2.json)
       python3 ring_test.py --third    (E.7: refrains and reworded pairs by lemma pairs, outermost span, a quarter apart; ring-test-3.json)
"""
import argparse, collections, json, random, re, xml.etree.ElementTree as ET
from pathlib import Path

GREEK = {'noun', 'verb', 'adj', 'adv', 'num'}
COPTIC = {'N', 'NPROP', 'V', 'VSTAT', 'VIMP', 'VBD', 'ADV', 'NUM'}
NPERM, SEED = 10000, 20261211


def revelation(corpora):
    rows = collections.OrderedDict()
    with open(corpora / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8') as f:
        head = f.readline().rstrip('\n').split('\t'); ix = {h: i for i, h in enumerate(head)}
        for line in f:
            c = line.rstrip('\n').split('\t')
            ref = c[ix['ref']]
            if not ref.startswith('REV '):
                continue
            verse = ref[4:].split('!')[0]
            rows.setdefault(verse, [])
            if c[ix['class']] in GREEK:
                rows[verse].append(c[ix['lemma']])
    return list(rows.keys()), list(rows.values())


def thomas(corpora):
    ns = {'t': 'http://www.tei-c.org/ns/1.0'}
    root = ET.parse(corpora / 'coptic-gnostic/original/thomas_gospel.tei.xml').getroot()
    labels, units = [], []
    for d in root.iter('{http://www.tei-c.org/ns/1.0}div1'):
        n = d.get('n')
        if not (n or '').isdigit():
            continue
        labels.append(n)
        units.append([w.get('lemma') for w in d.iter('{http://www.tei-c.org/ns/1.0}w') if w.get('type') in COPTIC and w.get('lemma')])
    return labels, units


def pairs_of(units, k):
    where = collections.defaultdict(set)
    for u, toks in enumerate(units):
        for i in range(len(toks) - k + 1):
            where[tuple(toks[i:i + k])].add(u)
    P = collections.defaultdict(list)
    for g, us in where.items():
        if len(us) == 2:
            a, b = sorted(us); P[(a, b)].append(' '.join(g))
    return P


def pairs_third(units, floor, cap=4):
    """E.7: refrains and reworded pairs. Within a unit, take every unordered pair of distinct content lemmas.
    A lemma pair found in 2..cap units joins its first and last unit (the outermost span), if they stand at least
    `floor` units apart. Several lemma pairs joining the same two units count as one pair."""
    where = collections.defaultdict(set)
    for u, toks in enumerate(units):
        ls = sorted(set(toks))
        for i in range(len(ls)):
            for j in range(i + 1, len(ls)):
                where[(ls[i], ls[j])].add(u)
    P = collections.defaultdict(list)
    for g, us in where.items():
        if 2 <= len(us) <= cap:
            a, b = min(us), max(us)
            if b - a >= floor:
                P[(a, b)].append(' + '.join(g))
    return P


def spearman(x, y):
    def rk(v):
        o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
        while i < len(o):
            j = i
            while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
            for t in range(i, j + 1): r[o[t]] = (i + j) / 2
            i = j + 1
        return r
    if len(x) < 3: return float('nan')
    a, b = rk(x), rk(y); n = len(a); ma, mb = sum(a) / n, sum(b) / n
    num = sum((p - ma) * (q - mb) for p, q in zip(a, b))
    den = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** .5
    return num / den if den else float('nan')


def stats(pos_pairs, n, w):
    # sums s = a + b run over 0 .. 2n-2; a pair is within w of axis c (half-unit steps c2 = 2c) when |s - c2| <= 2w
    cnt = [0] * (2 * n - 1)
    for a, b in pos_pairs: cnt[a + b] += 1
    pre = [0]
    for x in cnt: pre.append(pre[-1] + x)
    def within(c2):
        lo, hi = max(0, c2 - 2 * w), min(2 * n - 2, c2 + 2 * w)
        return pre[hi + 1] - pre[lo]
    best_c2, best = 0, -1
    for c2 in range(0, 2 * n - 1):
        k = within(c2)
        if k > best: best, best_c2 = k, c2
    s2 = within(n - 1)
    s3 = spearman([min(a, b) for a, b in pos_pairs], [max(a, b) for a, b in pos_pairs])
    return best_c2 / 2, best, s2, s3


def run(labels, units, k, rnd, floor=0, third=False):
    n = len(units); w = round(0.02 * n)
    P = pairs_third(units, floor) if third else pairs_of(units, k)
    keys = sorted(x for x in P if x[1] - x[0] >= floor)
    c, s1, s2, s3 = stats(keys, n, w)
    ge1 = ge2 = le3 = 0
    for _ in range(NPERM):
        perm = list(range(n)); rnd.shuffle(perm)
        pp = [(perm[a], perm[b]) for a, b in keys]
        _, t1, t2, t3 = stats(pp, n, w)
        ge1 += t1 >= s1; ge2 += t2 >= s2; le3 += t3 <= s3
    return {'k': k, 'floor': floor, 'units': n, 'window': w, 'middle': (n - 1) / 2, 'middle_label': labels[(n - 1) // 2],
            'pairs': len(keys),
            'S1_best_axis': c, 'S1_best_axis_label': labels[int(c)] + ('' if c == int(c) else '/' + labels[int(c) + 1]),
            'S1_count': s1, 'S1_p': (ge1 + 1) / (NPERM + 1),
            'S2_middle_count': s2, 'S2_p': (ge2 + 1) / (NPERM + 1),
            'S3_spearman': round(s3, 4), 'S3_p': (le3 + 1) / (NPERM + 1),
            'pair_list': [{'first': labels[a], 'second': labels[b], 'axis_pos': (a + b) / 2, 'grams': P[(a, b)]} for a, b in keys]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--corpora', default='/home/claude/repos/alexanarch/data/corpora')
    ap.add_argument('--out', default=None)
    ap.add_argument('--second', action='store_true', help='E.5: keep only pairs at least a quarter of the book apart; k = 2 and 3')
    ap.add_argument('--third', action='store_true', help='E.7: lemma pairs within a unit, found in 2-4 units, first and last joined, a quarter apart')
    ap.add_argument('--corrected', action='store_true', help='E.9: E.5 and E.7 under the corrected null; ring-test-corrected.json')
    a = ap.parse_args(); corpora = Path(a.corpora)
    if a.corrected:
        return main_corrected(corpora, a.out or str(Path(__file__).with_name('ring-test-corrected.json')))
    a.out = a.out or str(Path(__file__).with_name('ring-test-3.json' if a.third else 'ring-test-2.json' if a.second else 'ring-test.json'))
    out = {'what': 'The sealed ring test (GENERATION §E): pairs fixed by rule, the same rule for both books; see ring_test.py.',
           'seed': SEED, 'permutations': NPERM, 'books': {}}
    for name, (labels, units) in (('Revelation', revelation(corpora)), ('Thomas', thomas(corpora))):
        rnd = random.Random(SEED)
        if a.third:
            out['books'][name] = [run(labels, units, 0, rnd, floor=len(units) // 4, third=True)]
        elif a.second:
            out['books'][name] = [run(labels, units, k, rnd, floor=len(units) // 4) for k in (2, 3)]
        else:
            out['books'][name] = [run(labels, units, k, rnd) for k in (3, 2, 4)]
    Path(a.out).write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    for name, rs in out['books'].items():
        for r in rs:
            print(f"{name:10} k={r['k']} units={r['units']} pairs={r['pairs']:4} | S1 best axis {r['S1_best_axis']} ({r['S1_best_axis_label']}) "
                  f"count {r['S1_count']} p={r['S1_p']:.4f} | S2 middle {r['middle_label']} count {r['S2_middle_count']} p={r['S2_p']:.4f} "
                  f"| S3 rho {r['S3_spearman']} p={r['S3_p']:.4f}")




# ---- E.9: the corrected null. The rule is applied again to each shuffled book. ----

def candidates(units, mode, k=0, cap=4):
    """Position-free candidates: a list of unit sets. mode 'kgram': k-grams in exactly two units (E.5);
    mode 'lemmapair': lemma pairs within a unit found in 2..cap units (E.7)."""
    where = collections.defaultdict(set)
    for u, toks in enumerate(units):
        if mode == 'kgram':
            for i in range(len(toks) - k + 1):
                where[tuple(toks[i:i + k])].add(u)
        else:
            ls = sorted(set(toks))
            for i in range(len(ls)):
                for j in range(i + 1, len(ls)):
                    where[(ls[i], ls[j])].add(u)
    lo, hi = (2, 2) if mode == 'kgram' else (2, cap)
    return [sorted(us) for us in where.values() if lo <= len(us) <= hi]


def corrected(labels, units, mode, k, floor, seed=SEED, nperm=NPERM):
    import numpy as np
    n = len(units); w = round(0.02 * n)
    C = candidates(units, mode, k)
    M = np.full((len(C), 4), -1, dtype=np.int64)
    for i, us in enumerate(C): M[i, :len(us)] = us
    valid = M >= 0

    def spans(pos):
        P = np.where(valid, pos[np.where(valid, M, 0)], -1)
        a = np.where(valid, P, n + 1).min(1); b = P.max(1)
        keep = (b - a) >= floor
        key = np.unique(a[keep] * (n + 2) + b[keep])
        return key // (n + 2), key % (n + 2)

    def st(a, b):
        cnt = np.bincount(a + b, minlength=2 * n - 1)
        pre = np.concatenate([[0], np.cumsum(cnt)])
        c2 = np.arange(2 * n - 1)
        lo = np.clip(c2 - 2 * w, 0, 2 * n - 2); hi = np.clip(c2 + 2 * w, 0, 2 * n - 2)
        win = pre[hi + 1] - pre[lo]
        best = int(win.max()); bc = int(win.argmax())
        s2 = int(win[n - 1])
        ra = np.argsort(np.argsort(a)); rb = np.argsort(np.argsort(b))
        s3 = float(np.corrcoef(ra, rb)[0, 1]) if len(a) > 2 else float('nan')
        return bc / 2, best, s2, s3

    a, b = spans(np.arange(n))
    c, s1, s2, s3 = st(a, b)
    rnd = np.random.default_rng(seed); ge1 = ge2 = le3 = 0
    for _ in range(nperm):
        pos = rnd.permutation(n)
        pa, pb = spans(pos)
        _, t1, t2, t3 = st(pa, pb)
        ge1 += t1 >= s1; ge2 += t2 >= s2; le3 += t3 <= s3
    return {'test': mode, 'k': k, 'floor': floor, 'units': n, 'window': w, 'pairs': int(len(a)),
            'S1_best_axis': c, 'S1_best_axis_label': labels[int(c)] + ('' if c == int(c) else '/' + labels[int(c) + 1]),
            'S1_count': s1, 'S1_p': (ge1 + 1) / (nperm + 1), 'S2_middle_label': labels[(n - 1) // 2],
            'S2_middle_count': s2, 'S2_p': (ge2 + 1) / (nperm + 1), 'S3_spearman': round(s3, 4), 'S3_p': (le3 + 1) / (nperm + 1),
            'pair_list': [{'first': labels[x], 'second': labels[y], 'axis_pos': (x + y) / 2} for x, y in zip(a.tolist(), b.tolist())]}


def main_corrected(corpora, out):
    res = {'what': 'E.9/E.10: E.5 and E.7 under the corrected null (the rule re-applied to each shuffled book).',
           'seed': SEED, 'permutations': NPERM, 'books': {}}
    for name, (labels, units) in (('Revelation', revelation(corpora)), ('Thomas', thomas(corpora))):
        n = len(units)
        res['books'][name] = [corrected(labels, units, 'kgram', 2, n // 4), corrected(labels, units, 'kgram', 3, n // 4),
                              corrected(labels, units, 'lemmapair', 0, n // 4)]
    Path(out).write_text(json.dumps(res, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    for name, rs in res['books'].items():
        for r in rs:
            print(f"{name:10} {r['test']:9} k={r['k']} pairs={r['pairs']:4} | S1 {r['S1_best_axis']} ({r['S1_best_axis_label']}) count {r['S1_count']} p={r['S1_p']:.4f} "
                  f"| S2 {r['S2_middle_label']} count {r['S2_middle_count']} p={r['S2_p']:.4f} | S3 rho {r['S3_spearman']} p={r['S3_p']:.4f}")


if __name__ == '__main__':
    main()
