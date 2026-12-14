#!/usr/bin/env python3
"""Lemmas that stand in exactly two books of the New Testament (MACULA Nestle 1904), by book pair.
Calibration: Μιχαήλ (Jude, Rev), σκηνόω (John, Rev), ἐκκεντέω (John, Rev) must come out.
   python3 pair_lemmas.py <macula tsv> <out.json>"""
import sys, csv, json, collections, itertools
B = collections.defaultdict(set); toks = collections.Counter()
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
    if r["lemma"]:
        b = r["ref"].split()[0]; B[r["lemma"]].add(b); toks[b] += 1
pair = collections.defaultdict(list)
for l, bs in B.items():
    if len(bs) == 2: pair["|".join(sorted(bs))].append(l)
json.dump({"tokens": toks, "pairs": pair}, open(sys.argv[2], "w"), ensure_ascii=False)
for l in ["Μιχαήλ", "σκηνόω", "ἐκκεντέω"]: print(l, sorted(B.get(l, [])))
