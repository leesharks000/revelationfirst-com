#!/usr/bin/env python3
"""EAST-TRACE finding aid (v2). For each verse of an eastern letter, the Revelation verses ranked by
the rarest combination of content lemmas the two verses share, measured over the whole New Testament
(MACULA, Nestle 1904). A finding aid for reading, of the class that sees a fraction (CR 5.19cv): it
proposes where to look and weighs nothing.

v2 (Lee, 2026-12-11 03:40, "score rare combinations"): a shared set S of lemmas is scored by its
rarest sub-combination T (one, two or three lemmas): the information -log2(N(T)/V), where N(T) is the
number of New Testament verses holding every lemma of T and V the number of verses. A Revelation verse
is listed only if its rarest combination stands in at most 30 verses. Common words count
when they meet rarely: δίκαιος + ποιέω + δικαιοσύνη stands in three verses (1 John 2:29; 3:7; Rev 22:11).
v1 scored single rare lemmas and dropped εἰμί, λέγω, γίνομαι, ἔχω, ποιέω and αὐτός; v2 keeps every
content lemma. v1 is kept as --single, which reproduces the aid-*.txt files the trace's Aid column cites.

    python3 east_aid.py JUD > aid2-JUD.txt          # v2, rare combinations
    python3 east_aid.py JUD --single > aid-JUD.txt  # v1, as cited in the trace's Aid column
"""
import csv, sys, math, collections, itertools
M = '/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
FUNC = {'conj','det','prep','ptcl','pron','intj'}
V1_DROP = ('εἰμί','λέγω','γίνομαι','ἔχω','ποιέω','αὐτός')
verses = collections.defaultdict(list); text = collections.defaultdict(list); freq = collections.Counter()
lemmas = collections.defaultdict(set)          # v2: every content lemma
with open(M, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        ref = r['ref'].split('!')[0]
        text[ref].append(r['text'] + (r['after'] or ''))
        if r['class'] in FUNC: continue
        lemmas[ref].add(r['lemma'])
        if r['lemma'] in V1_DROP: continue
        verses[ref].append(r['lemma']); freq[r['lemma']] += 1
rev = [v for v in text if v.startswith('REV ')]
book = sys.argv[1]
single = '--single' in sys.argv

def v1(v):
    lem = set(verses[v]); out = []
    for rv in rev:
        sh = lem & set(verses[rv])
        if not sh: continue
        w = sum(1 / math.log(1 + freq[l]) for l in sh)
        if any(freq[l] <= 60 for l in sh) and (len(sh) >= 2 or any(freq[l] <= 12 for l in sh)):
            out.append((w, rv, ' '.join(f'{l}({freq[l]})' for l in sorted(sh, key=lambda l: freq[l]))))
    return sorted(out, reverse=True)[:5]

if not single:
    where = collections.defaultdict(set)       # lemma -> verses holding it
    for ref, ls in lemmas.items():
        for l in ls: where[l].add(ref)
    NV = len(lemmas); memo = {}
    def n(T):
        if T not in memo:
            memo[T] = len(set.intersection(*(where[l] for l in T)))
        return memo[T]
    CAP = 30                                   # the rarest combination must stand in at most 30 verses

def v2(v):
    lem = lemmas[v]; out = []
    for rv in rev:
        sh = sorted(lem & lemmas[rv], key=lambda l: len(where[l]))
        if not sh: continue
        best = None
        for k in (1, 2, 3):
            for T in itertools.combinations(sh[:12], k):
                c = n(T)
                info = -math.log2(c / NV)
                if best is None or info > best[0]: best = (info, T, c)
        if best[2] <= CAP:
            out.append((round(best[0], 2), len(sh), rv, ' + '.join(best[1]) + f' [{best[2]}]'))
    out.sort(reverse=True)
    return [(i, rv, d) for i, _, rv, d in out[:5]]

for v in [x for x in text if x.startswith(book + ' ')]:
    print(v, ''.join(text[v]).strip())
    for w, rv, d in (v1(v) if single else v2(v)):
        print('   ', rv, round(w, 2), d)
