#!/usr/bin/env python3
"""EAST-TRACE finding aid. For each verse of an eastern letter, the Revelation verses that share
content lemmas, weighted by rarity in the New Testament (MACULA, Nestle 1904). A finding aid for
reading, of the class that sees a fraction (CR 5.19cv): it proposes where to look and weighs nothing.
    python3 east_aid.py JUD > aid-JUD.txt
"""
import csv, sys, math, collections
M = '/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
FUNC = {'conj','det','prep','ptcl','pron','intj'}
verses = collections.defaultdict(list); text = collections.defaultdict(list); freq = collections.Counter()
with open(M, encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        ref = r['ref'].split('!')[0]
        text[ref].append(r['text'] + (r['after'] or ''))
        if r['class'] in FUNC or r['lemma'] in ('εἰμί','λέγω','γίνομαι','ἔχω','ποιέω','αὐτός'): continue
        verses[ref].append(r['lemma']); freq[r['lemma']] += 1
rev = [v for v in verses if v.startswith('REV ')]
book = sys.argv[1]
for v in [x for x in text if x.startswith(book + ' ')]:
    lem = set(verses[v]); out = []
    for rv in rev:
        sh = lem & set(verses[rv])
        if not sh: continue
        w = sum(1 / math.log(1 + freq[l]) for l in sh)
        if any(freq[l] <= 60 for l in sh) and (len(sh) >= 2 or any(freq[l] <= 12 for l in sh)):
            out.append((w, rv, sorted(sh, key=lambda l: freq[l])))
    out.sort(reverse=True)
    print(v, ''.join(text[v]).strip())
    for w, rv, sh in out[:5]:
        print('   ', rv, round(w, 2), ' '.join(f'{l}({freq[l]})' for l in sh))
