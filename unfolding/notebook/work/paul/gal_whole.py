#!/usr/bin/env python3
"""Reading support for P11 (not sealed): Galatians whole against Revelation whole — verse texts and lemma distributions."""
import sys, json, glob, pathlib
H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H.parents[1] / "scripts"))
from rel import V
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)
C = pathlib.Path(paths.CORPORA)
NT = {}
for p in glob.glob(str(C / "gnt-nestle1904/text/*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line: r, t = line.rstrip("\n").split("\t", 1); NT[r] = t
def lemv(*ls): return sorted("%s %d:%d" % (b, *k) for (b, k), L in V.items() if all(l in L for l in ls))
out = {"lemmas": {}}
for q in [("σταυροω",), ("συσταυροω",), ("σπερμα",), ("κοιλια",), ("κοιλια", "εθνοσ"), ("θεριζω",), ("βαροσ",), ("οφελον",), ("καρποσ",), ("πνευματικωσ",), ("διαθηκη",), ("επιδιατασσομαι",), ("ψευδαδελφοσ",), ("ψευδησ",), ("κραζω",), ("ανατιθημι",), ("προσανατιθημι",), ("γυνη", "υιοσ"), ("αγαπαω", "παραδιδωμι"), ("αγαπαω", "λυω"), ("σκανδαλον",), ("στοιχειον",), ("μην", "ενιαυτοσ"), ("ξυλον", "καρποσ"), ("αραβια",), ("ερημοσ",)]:
    out["lemmas"][" + ".join(q)] = lemv(*q)
want = ["Gal 1:13","Gal 1:15","Gal 1:16","Gal 1:17","Gal 1:18","Gal 2:2","Gal 2:4","Gal 2:6","Gal 2:10","Gal 2:12","Gal 2:20","Gal 3:1","Gal 3:15","Gal 3:16","Gal 3:19","Gal 3:27","Gal 3:29","Gal 4:4","Gal 4:5","Gal 4:6","Gal 4:9","Gal 4:10","Gal 4:14","Gal 5:11","Gal 5:12","Gal 5:22","Gal 5:23","Gal 6:2","Gal 6:5","Gal 6:7","Gal 6:8","Gal 6:9","Gal 6:11","Gal 6:14",
        "Rev 2:2","Rev 2:20","Rev 2:24","Rev 2:25","Rev 3:15","Rev 9:15","Rev 9:20","Rev 10:9","Rev 10:10","Rev 10:11","Rev 11:8","Rev 11:19","Rev 12:17","Rev 14:15","Rev 14:16","Rev 22:8","Rev 22:9","Rev 22:14","Rev 22:15","Acts 15:28","1Cor 4:8"]
out["text"] = {r: NT.get(r) for r in want}
(H / "gal_whole.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in out["lemmas"].items(): print(k, "→", v if len(v) < 30 else f"{len(v)} verses; RE: {[x for x in v if x.startswith('RE')]}; GA: {[x for x in v if x.startswith('GA')]}")
for r in want: print(r, "|", NT.get(r))
