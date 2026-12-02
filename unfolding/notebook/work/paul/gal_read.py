#!/usr/bin/env python3
"""Reading support for P8 (not sealed): Galatians against Revelation whole, verse texts and lemma co-occurrence."""
import sys, re, json, glob, pathlib, unicodedata
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import V
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)
C = pathlib.Path(paths.CORPORA)
def ng(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower(); return s.replace("ς", "σ")
NT = {}; LXX = {}
for p in glob.glob(str(C / "gnt-nestle1904/text/*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line: r, t = line.rstrip("\n").split("\t", 1); NT[r] = t
for p in glob.glob(str(C / "lxx-swete/text/*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line: r, t = line.rstrip("\n").split("\t", 1); LXX[r] = t
def lemv(*ls): return sorted("%s %d:%d" % (b, *k) for (b, k), L in V.items() if all(l in L for l in ls))
out = {"lemmas": {}}
for q in [("διωκω",), ("κληρονομεω",), ("ξυλον", "καταρα"), ("ξυλον", "επικαταροσ"), ("καταθεμα",), ("καταρα",), ("κτισισ", "καινοσ"), ("στιγμα",), ("χαραγμα",), ("στυλοσ",), ("ωδινω",), ("τικτω", "ωδινω"), ("ερημοσ", "τικτω"), ("ιερουσαλημ", "ανω"), ("ιερουσαλημ", "καινοσ"), ("φαρμακεια",), ("φαρμακοσ",), ("ειδωλολατρια",), ("ειδωλολατρησ",), ("μητηρ", "ιερουσαλημ"), ("αρσην", "θηλυσ"), ("αρσην",)]:
    out["lemmas"][" + ".join(q)] = lemv(*q)
LX = {k: ng(v)[:260] for k, v in LXX.items() if k in ("Ἠσαίας 54:1", "Δευτερονόμιον 21:23", "Γένεσις 21:10", "Δευτερονόμιον 4:2", "Δευτερονόμιον 13:1", "Δευτερονόμιον 27:26")}
out["lxx"] = LX
want = ["Gal 1:1","Gal 2:9","Gal 3:10","Gal 3:13","Gal 3:14","Gal 3:28","Gal 4:4","Gal 4:19","Gal 4:22","Gal 4:25","Gal 4:26","Gal 4:27","Gal 4:29","Gal 4:30","Gal 5:19","Gal 5:20","Gal 5:21","Gal 6:14","Gal 6:15","Gal 6:16","Gal 6:17",
        "Rev 3:12","Rev 12:1","Rev 12:2","Rev 12:5","Rev 12:6","Rev 12:13","Rev 12:14","Rev 12:17","Rev 21:2","Rev 21:5","Rev 21:7","Rev 21:8","Rev 22:2","Rev 22:3","Rev 22:15","Rev 13:16","Rev 14:1"]
out["text"] = {r: NT.get(r) for r in want}
(H / "gal_read.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out["lemmas"].items(): print(k, "→", v)
for k, v in LX.items(): print(k, "|", v)
for r in want: print(r, "|", NT.get(r))
