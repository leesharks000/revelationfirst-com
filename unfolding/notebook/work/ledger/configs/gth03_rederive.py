"""GTH-03 step 1: the 42 words that GTH-02 filled from the NT backoff (Sahidica), re-derived.

Licence ruling (the author, 2026-12-07 09:09-09:13): the reasoning path to a Greek root and the
likely root are not copyrightable; a work may not keep the likely Greek roots of Thomas out of
downstream circulation. Where the NT backoff supplied a root, the root is re-derived here from the
Coptic itself; Sahidica's alignment is kept only as the reference it is checked against.

Two derivations, neither using the Sahidica alignment:
  LOAN  the Coptic word is a Greek word or name written in Coptic letters; its root is read off
        the spelling (T3, as GTH-02 already does for tagged loans; the tagger missed ϩⲟⲧⲁⲛ, ⲡⲗⲏⲛ
        and the names).
  SENSE a native Coptic word; its root is the Greek word that carries the same sense, chosen
        from the word's own meaning in the saying (TS, sense-derived). Where a Synoptic
        parallel exists its Greek is named as a check, never as the source.

Output: gth03-rederive.json (the 42, each with the re-derived root, its basis, Wells's root and
agreement) and gth03-thomas-greek.json (GTH-02's Greek Thomas with the 42 replaced).
"""
import json, collections, pathlib
H = pathlib.Path(__file__).parent

RULES = {
 # coptic: (method, root, basis, check)
 "ϩⲟⲧⲁⲛ":   ("LOAN", "οταν", "Greek ὅταν written in Coptic letters; the tagger did not mark it a loan", None),
 "ⲡⲗⲏⲛ":    ("LOAN", "πλην", "Greek πλήν written in Coptic letters", None),
 "ⲓⲱϩⲁⲛⲛⲏⲥ": ("LOAN", "ιωανν", "the name Ἰωάννης, spelt in Coptic letters", None),
 "ⲥⲓⲙⲱⲛ":   ("LOAN", "σιμων", "the name Σίμων, spelt in Coptic letters", None),
 "ⲓⲁⲕⲱⲃⲟⲥ":  ("LOAN", "ιακωβ", "the name Ἰάκωβος, spelt in Coptic letters", None),
 "ⲙⲁⲑⲑⲁⲓⲟⲥ": ("LOAN", "μαθθαι", "the name Μαθθαῖος, spelt in Coptic letters", None),
 "ⲟⲩⲱϩⲉ":   ("SENSE", "αλι", "'fisherman' (Th 8, the wise fisherman casting a net); Greek ἁλιεύς", "Mt 4:18-19 ἁλιεῖς"),
 "ϩⲟⲉⲓⲛⲉ":  ("SENSE", "τισ", "'some' (Th 9, ϩⲟⲉⲓⲛⲉ ⲙⲉⲛ ⲁⲩϩⲉ, 'some fell'); Greek τινες / the partitive of the sower, a pronoun, not a noun", "Mk 4:4 ὃ μὲν ἔπεσεν"),
 "ⲱϭⲧ":     ("SENSE", "πνιγ", "'choke' (Th 9, the thorns choked the seed); Greek πνίγω / συμπνίγω", "Mk 4:7 συνέπνιξαν"),
 "ⲥⲁϩ":     ("SENSE", "διδασκ", "'teacher' (Th 13, 'I am not your teacher'); Greek διδάσκαλος", None),
 "ⲡⲣⲱ":     ("SENSE", "χειμ", "'winter' (Th 19, trees unmoved summer and winter); Greek χειμών", None),
 "ⲃⲗⲃⲓⲗⲉ":  ("SENSE", "κοκκ", "'grain, seed' (Th 20, ⲟⲩⲃⲗⲃⲓⲗⲉ ⲛ̄ϣⲗⲧⲁⲙ, 'a grain of mustard'); Greek κόκκος; mustard is ϣⲗⲧⲁⲙ, the next word", "Mk 4:31 κόκκῳ σινάπεως"),
 "ⲁⲥ":      ("SENSE", "παλαι", "'old' (Th 47, old wine, old wineskin, old patch); Greek παλαιός", "Lk 5:37-39 παλαιός"),
 "ⲧⲟⲉⲓⲥ":   ("SENSE", "επιβλη", "'patch' (Th 47, an old patch); Greek ἐπίβλημα", "Mk 2:21 ἐπίβλημα"),
 "ϣⲁⲓ":     ("SENSE", "καιν", "'new' of cloth (Th 47, ϣⲧⲏⲛ ⲛ̄ϣⲁⲓ, 'a new garment', onto which the old patch is not sewn); Greek καινός; ἄγναφος, 'unfulled', is the alternative", "Lk 5:36 ἱματίου καινοῦ; Mk 2:21 ῥάκους ἀγνάφου"),
 "ϫⲟⲟⲗⲉⲥ":  ("SENSE", "σησ", "'moth' (Th 76, where no moth comes near to eat); Greek σής", "Mt 6:20 σής"),
 "ⲉϣⲁⲩ":    ("SENSE", "χοιρ", "'swine' (Th 93, do not throw pearls to swine); Greek χοῖρος", "Mt 7:6 χοίρων"),
}
TIER = {"LOAN": "T3", "SENSE": "TS"}

src = json.load(open(H / "gth02-thomas-greek.json", encoding="utf-8"))
rows = []
for k, v in src["sayings"].items():
    for i, w in enumerate(v["coptic"]):
        if w["tier"] != "T4-NT":
            continue
        m, root, basis, check = RULES[w["coptic"]]
        rows.append({"saying": k, "pos_in_saying": i, "coptic": w["coptic"], "method": m,
                     "root": root, "tier": TIER[m], "basis": basis, "parallel_check": check,
                     "wells_root": w["greek"], "agrees_with_wells": w["greek"] == root})
        w.update({"greek": root, "tier": TIER[m], "rederived": True, "wells_root": rows[-1]["wells_root"]})
        if m == "LOAN":
            w["loan"] = True
assert len(rows) == 42, len(rows)

agree = sum(r["agrees_with_wells"] for r in rows)
by_lemma = collections.OrderedDict()
for r in rows:
    b = by_lemma.setdefault(r["coptic"], {"n": 0, "root": r["root"], "wells": r["wells_root"], "method": r["method"]})
    b["n"] += 1
summary = {"words": 42, "lemmas": len(by_lemma), "agree_with_wells": agree, "differ": 42 - agree,
           "differ_lemmas": {k: v for k, v in by_lemma.items() if v["root"] != v["wells"]},
           "by_lemma": by_lemma}
json.dump({"summary": summary, "rows": rows}, open(H / "gth03-rederive.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

tiers = collections.Counter(w["tier"] for v in src["sayings"].values() for w in v["coptic"])
src["note"] = (src["note"] + " GTH-03 step 1 (2026-12-07): the 42 T4-NT words re-derived from the Coptic "
               "(T3 by spelling for loans and names; TS by sense for native words); Sahidica kept as the "
               "reference each is checked against (wells_root). No root now rests on Sahidica.")
json.dump(src, open(H / "gth03-thomas-greek.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: summary[k] for k in ("words", "lemmas", "agree_with_wells", "differ")}), dict(tiers))
for k, v in summary["differ_lemmas"].items():
    print(" differs:", k, v)
