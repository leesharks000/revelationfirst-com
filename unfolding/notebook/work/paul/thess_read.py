#!/usr/bin/env python3
"""Reading support for P6 (not sealed): verse lookups and lemma co-occurrence checks over the tagged New Testament and the Swete seat."""
import sys, re, json, glob, pathlib, unicodedata, collections
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import V
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)
C = pathlib.Path(paths.CORPORA)
def ng(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower(); return s.replace("ς", "σ")
NT = {}
for p in glob.glob(str(C / "gnt-nestle1904/text/*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line: r, t = line.rstrip("\n").split("\t", 1); NT[r] = t
LXX = {}
for p in glob.glob(str(C / "lxx-swete/text/*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line: r, t = line.rstrip("\n").split("\t", 1); LXX[r] = t
BK = {"RE": "Rev", "1TH": "1Thess", "2TH": "2Thess"}
def lemv(*ls):
    """NT verses (book code, ch, v) holding every lemma in ls."""
    return sorted("%s %d:%d" % (b, *k) for (b, k), L in V.items() if all(l in L for l in ls))
out = {}
for q in [("αρπαζω",), ("απωλεια",), ("ωδιν",), ("γαστηρ", "εχω"), ("θλιψισ", "υπομονη", "βασιλεια"), ("φλοξ", "πυρ"), ("αποκαλυψισ", "ιησουσ"), ("σημειον", "ψευδοσ"), ("σημειον", "πλαναω"), ("νεφελη", "αηρ"), ("σαλπιγξ", "φωνη", "ουρανοσ"), ("αναστασισ", "πρωτοσ"), ("ανιστημι", "πρωτοσ"), ("κλεπτησ", "γρηγορεω"), ("μεθυω",), ("θωραξ",), ("εκδικησισ",), ("καταξιοω", "βασιλεια"), ("πλανη",), ("ανομια",)]:
    out[" + ".join(q)] = lemv(*q)
def lx(pat): return [(r, ng(t)[:160]) for r, t in LXX.items() if re.search(pat, ng(t.split("  ")[0]))][:12]
out["LXX Isa 11:4"] = [ng(LXX[k]) for k in LXX if k.endswith("11:4") and "Ἠσα" in k][:1]
out["LXX Isa 59:17"] = [ng(LXX[k]) for k in LXX if k.endswith("59:17") and "Ἠσα" in k][:1]
out["LXX Isa 26:17"] = [ng(LXX[k]) for k in LXX if k.endswith("26:17") and "Ἠσα" in k][:1]
out["LXX πνευματι του στοματοσ"] = lx(r"πνευματι του στοματοσ")
out["LXX εν γαστρι εχουσα .{0,60}ωδιν|ωδιν.{0,60}εν γαστρι"] = lx(r"εν γαστρι εχουσ.{0,80}ωδιν|ωδιν.{0,80}εν γαστρι εχουσ")
for r in ["1Thess 4:14","1Thess 4:15","1Thess 4:16","1Thess 4:17","1Thess 5:2","1Thess 5:3","1Thess 5:4","1Thess 5:6","1Thess 5:8","1Thess 4:9","2Thess 1:4","2Thess 1:5","2Thess 1:7","2Thess 1:8","2Thess 2:3","2Thess 2:4","2Thess 2:8","2Thess 2:9","2Thess 2:10","2Thess 2:11","Rev 1:9","Rev 11:11","Rev 11:12","Rev 11:15","Rev 12:2","Rev 12:5","Rev 16:15","Rev 16:17","Rev 20:5","Rev 17:8","Rev 13:13","Rev 13:14","Rev 19:11","Rev 19:12","Rev 19:15","Rev 3:8","Rev 9:2","Rev 1:7"]:
    out.setdefault("text", {})[r] = NT.get(r)
(H / "thess_read.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out.items():
    if k != "text": print(k, "→", v)
