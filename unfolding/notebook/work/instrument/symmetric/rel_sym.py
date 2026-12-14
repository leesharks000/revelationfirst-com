#!/usr/bin/env python3
"""Relational contact, every book against every book (MACULA Greek Nestle 1904 frames).
A relation is (verb lemma, slot, argument lemma), slot A0 (agent) or A1 (patient) as MACULA's frame column gives them;
a pronoun argument is replaced by the lemma of its MACULA referent where one is given. A relation is exclusive to a pair
when it stands in exactly those two books and nowhere else in the New Testament. Contact between two books = at least one
exclusive relation. Also counted: relations in at most three books (k<=3), weighted 1/(books-1).
   python3 rel_sym.py <macula tsv> <out.json>"""
import sys, csv, json, collections, itertools
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
byid = {r["xml:id"]: r for r in rows}
def lem(i):
    r = byid.get(i)
    if not r: return None
    if r["class"] == "pron" and r.get("referent"):
        t = byid.get(r["referent"].split()[0].split(";")[0])
        if t: return t["lemma"]
    return r["lemma"]
rel_books = collections.defaultdict(set); per_book = collections.Counter(); occ = []
for r in rows:
    f = r.get("frame") or ""
    if not f: continue
    b = r["ref"].split()[0]; v = r["lemma"]
    for part in f.split():
        if ":" not in part: continue
        slot, ids = part.split(":", 1)
        if slot not in ("A0", "A1"): continue
        for i in ids.split(";"):
            a = lem(i)
            if a:
                key = (v, slot, a); rel_books[key].add(b); per_book[b] += 1; occ.append((b, key, r["ref"]))
books = sorted(per_book)
excl = collections.Counter(); weighted = collections.Counter(); examples = collections.defaultdict(list)
for key, bs in rel_books.items():
    if 2 <= len(bs) <= 3:
        for a, c in itertools.combinations(sorted(bs), 2):
            weighted[(a, c)] += 1 / (len(bs) - 1)
            if len(bs) == 2:
                excl[(a, c)] += 1
                if len(examples[(a, c)]) < 8: examples[(a, c)].append("|".join(key))
json.dump({"instrument": __doc__, "relations_per_book": per_book, "distinct_relations": len(rel_books),
           "exclusive": {f"{a}|{c}": n for (a, c), n in excl.items()},
           "k3_weighted": {f"{a}|{c}": round(n, 2) for (a, c), n in weighted.items()},
           "examples": {f"{a}|{c}": e for (a, c), e in examples.items()}}, open(sys.argv[2], "w"), ensure_ascii=False)
print(len(books), "books;", len(rel_books), "distinct relations;", sum(per_book.values()), "relation tokens")
