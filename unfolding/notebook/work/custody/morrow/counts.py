#!/usr/bin/env python3
"""Talos Morrow's counts for The Unfinished Original, run at the seat.
Seats: MACULA Greek Nestle 1904 (alexanarch data/corpora/macula-greek-nestle1904, lemma table)
and the plain Nestle 1904 text (data/corpora/gnt-nestle1904/text). Every count the vision states,
or that a pointer in the commentary rests on, is recomputed here; output counts.json.
usage: counts.py ALEXANARCH_ROOT"""
import csv, json, re, sys, unicodedata, glob, os
AX = sys.argv[1]
TSV = AX + "/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv"
TXT = AX + "/data/corpora/gnt-nestle1904/text/"

def strip(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("ς", "σ")

rows = list(csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"))
verses = []
for p in sorted(glob.glob(TXT + "*.txt")):
    for line in open(p, encoding="utf-8"):
        if "\t" in line:
            ref, t = line.rstrip("\n").split("\t", 1)
            verses.append((ref, t, strip(t)))

def lemma(*lems):
    out = []
    for r in rows:
        if r["lemma"] in lems:
            out.append(r["ref"].split("!")[0])
    return out

def phrase(rx, books=None):
    R = re.compile(strip(rx))
    return [ref for ref, t, s in verses if R.search(s) and (not books or ref.split()[0] in books)]
BOOKS = {"5.5 Son of God, in Hebrews and Revelation (any case)": ("Heb", "Rev")}

LEMMAS = {
    "2.2 ποδήρης": ["ποδήρης"],
    "n.10 λυχνία": ["λυχνία"],
    "n.10 λύχνος": ["λύχνος"],
    "4.4 Λαοδίκεια": ["Λαοδίκεια"],
    "4.4 πρωτότοκος": ["πρωτότοκος"],
    "4.5 ταλαίπωρος": ["ταλαίπωρος"],
    "4.5 ταλαιπωρέω": ["ταλαιπωρέω"],
    "4.5 ταλαιπωρία": ["ταλαιπωρία"],
    "6.3 Μᾶρκος": ["Μᾶρκος"],
    "6.3 Λουκᾶς": ["Λουκᾶς"],
    "6.4 βορρᾶς": ["βορρᾶς"],
    "6.6 Κηφᾶς": ["Κηφᾶς"],
    "6.6 διασπορά": ["διασπορά"],
    "6.6 πιστικός": ["πιστικός"],
    "6.8 Μάρθα": ["Μάρθα"],
    "6.8 ἐκμάσσω": ["ἐκμάσσω"],
    "10.6 τετράγωνος": ["τετράγωνος"],
    "10.6 ἀρνίον": ["ἀρνίον"],
    "10.6 ἀρήν": ["ἀρήν"],
    "10.6 ῥομφαία": ["ῥομφαία"],
    "A.3 σικάριος": ["σικάριος"],
    "5.17b Βαβυλών": ["Βαβυλών"],
    "5.8 Ἱεράπολις": ["Ἱεράπολις"],
    "9.8 σκηνή (the tent)": ["σκηνή"],
    "7.2 Θαδδαῖος": ["Θαδδαῖος"],
}
PHRASES = {
    "4.4 the firstborn of the dead": r"πρωτοτοκοσ (εκ )?των νεκρων",
    "4.4 the beginning of the creation (Rev 3:14) / the beginning, firstborn (Col 1:18)": r"η αρχη τησ κτισεωσ|αρχη, πρωτοτοκοσ",
    "4.4 firstborn of all creation": r"πρωτοτοκοσ πασησ κτισεωσ",
    "5.5 Son of God, in Hebrews and Revelation (any case)": r"(?=.)\bυι\w* του θεου",
    "6.4 north and south in one verse": r"βορρα.*νοτου|νοτου.*βορρα",
    "6.6 three hundred denarii (either order)": r"δηναριων τριακοσιων|τριακοσιων δηναριων",
    "9.6 the labourer worthy of his wage": r"αξιοσ (γαρ )?ο εργατησ του μισθου",
    "9.6 justified by faith / works": r"δικαιουσθαι (πιστει )?ανθρωπον|εξ εργων δικαιουται ανθρωποσ",
    "10.3 ἀποκάλυψις Ἰησοῦ Χριστοῦ (any case)": r"αποκαλυψ\w* ιησου χριστου",
    "10.6 half an hour": r"ημιωρ",
    "10.6 a door opened": r"θυρα ηνεωγμενη",
    "10.6 woe, woe, woe": r"ουαι ουαι ουαι",
    "10.6 bridegroom and bride": r"φωνη νυμφιου και νυμφησ",
    "2.4 sent out (ἀπεσταλμένοι)": r"απεσταλμεν",
    "7.2 Judas of James": r"ιουδαν ιακωβου|ιουδασ ιακωβου",
    "4.4 ἀπ’ ἀρχῆς κτίσεως (the phrase of time)": r"απ. αρχησ κτισεωσ",
    "9.7 the crown of life": r"στεφανον τησ ζωησ",
    "9.8 the thousand years": r"χιλια ετη",
    "9.7 the depths (τὰ βάθη, τὰ βαθέα) of God, of Satan": r"τα βαθ(η|εα) του",
    "9.7 those who say they are Jews": r"λεγοντων (εαυτουσ )?ιουδαιουσ|λεγοντασ εαυτουσ ιουδαιουσ|ιουδαιοσ επονομαζη",
    "9.7 those who say they are apostles": r"λεγοντασ εαυτουσ αποστολουσ|ψευδαποστολοι",
    "4.1 to the seven churches (Rev 1:11)": r"ταισ επτα εκκλησιαισ",
}
out = {"seats": {"lemmas": "MACULA Greek Nestle 1904, macula-greek-Nestle1904.tsv",
                 "phrases": "Nestle 1904 plain text, gnt-nestle1904/text, accents and case folded"},
       "lemmas": {}, "phrases": {}}
for k, v in LEMMAS.items():
    f = lemma(*v); out["lemmas"][k] = {"n": len(f), "refs": f}
for k, v in PHRASES.items():
    f = phrase(v, BOOKS.get(k)); out["phrases"][k] = {"n": len(f), "refs": f, "regex": v}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "counts.json"), "w"),
          ensure_ascii=False, indent=1)
for sec in ("lemmas", "phrases"):
    for k, v in out[sec].items():
        print(f"{k}: {v['n']} {', '.join(v['refs'][:16])}")
