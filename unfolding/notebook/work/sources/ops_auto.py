"""The operations SCHEME.md §1 lets a script decide from the seated texts, for every coded row. The rest (O2, O3, O4, O12, O15, O16,
O17) need a reader and are owed. Greek sources only for the word-based tests; the scrolls are Hebrew and Aramaic and get O5 and O6 only.
  O1  phrase kept: two or more consecutive content words of the Matthew place whose stems (four letters) run in the same order in the source place
  O5  conflation: the Matthew place is in a coded row of another source as well (verse overlap)
  O6  spread: the source place is used in two or more coded rows of this source at different Matthew places (not for Josephus, whose rows name a work, not a place)
  O7/O8  compressed/expanded: Matthew place words against source place words, ratio below 0.8 / above 1.25
  O9/O10/O11  numbers added/kept/dropped: number words and numerals (fixed list) in Matthew only / both / source only
  O13/O14  proper names added/kept: capitalized words of Nestle and Swete, the figure's own names and God's excluded, in Matthew only / both.
  O7, O8, O13, O14 are not computed for Josephus (the place is the check's three-unit window, lowercased) or Philo (whole sections).
Writes ops_auto.json."""
import json, re, sys, collections, statistics, pathlib, unicodedata as U
H = pathlib.Path(__file__).resolve().parent
sys.argv = [sys.argv[0], "4"]
src = (H / "m2.py").read_text(encoding="utf-8").split("inv = {r[\"id\"]: r for r in json.load")[0]
ns = {"__file__": str(H / "m2.py")}; exec(src, ns)
NT = ns["NT"]; span, LX, philo_text, jplaces, JROWS, BOOK, gnorm = ns["span"], ns["LX"], ns["philo_text"], ns["jplaces"], ns["JROWS"], ns["BOOK"], ns["gnorm"]
from codes import F, EXCL
inv = {r["id"]: r for r in json.load(open(H / "rows.inventory.json"))}
NUM = re.compile(r"^(εἷς|μία|ἕν|δύο|τρεῖς|τρία|τρισ|τέσσαρ|πέντε|ἕξ|ἑπτά|ὀκτώ|ἐννέα|δέκα|δώδεκα|εἴκοσι|τριάκοντα|τεσσεράκοντα|πεντήκοντα|ἑκατόν|χίλι|μύρι|ἑβδομήκοντα|πρῶτ|δεύτερ|τρίτ|ἕβδομ|ἑκατοντ|διακόσ|τριακόσ|τετρακ|πεντακ|ἑξακ|τρισχίλ|πεντακισχ|ἑπτάκις|δίς)", re.I)
def nums(t): return {U.normalize("NFC", w).lower()[:5] for w in re.findall(r"\w+", t) if NUM.match(U.normalize("NFC", w).lower())}
FIG = {"ιησου", "ιησο", "χριστ", "θεου", "θεοσ", "θεον", "θεω", "κυριο", "κυρι", "πατηρ", "πατρο", "πατρι", "πνευμ", "υιοσ", "υιου"}
LOWER = set()     # stems seen in lower case anywhere in the seated New Testament: a capital on such a word is a sentence or speech start, not a name
for bk in NT:
    for t in NT[bk].values():
        LOWER |= {gnorm(w)[:5] for w in re.findall(r"\w+", U.normalize("NFC", t)) if w[0].islower()}
def names(t): return {gnorm(w)[:5] for w in re.findall(r"\w+", U.normalize("NFC", t)) if len(w) > 2 and w[0].isupper()} - FIG - LOWER
def stems(t): return [x[:4] for x in re.findall(r"[α-ω]+", gnorm(t)) if len(x) >= 4]
def phrase_kept(a, b):
    A, B = stems(a), stems(b); bigr = {(B[i], B[i + 1]) for i in range(len(B) - 1)}
    return any((A[i], A[i + 1]) in bigr for i in range(len(A) - 1))
def srctext(i):
    r = inv[i]; s = r["source"]
    if s == "Revelation": return span("Rev", r["src_ref"][4:])
    if s == "letters": return " ".join(span(BOOK[b], sp) for b, sp in (p.split(" ", 1) for p in r["src_ref"].split("; ")))
    if s.startswith("Septuagint"):
        b, cv = r["src_ref"].split(); c, v = map(int, cv.split(":")); return next((t for rr, t in LX[b] if re.search(rf"\b{c}:{v}$", rr)), "")
    if s.startswith("Philo"): return philo_text(r["src_ref"])
    if s == "Josephus":
        row = [x for x in JROWS if x[0] == r["matt"] and x[4] == r["src_text"]][0]; pl = jplaces(row[1], row[2]); return pl[0] if pl else ""
    return None
def mverses(s):
    out = set()
    for part in re.split(r"[;,]\s*", s):
        m = re.match(r"\s*(\d+):(\d+)(?:[-–](\d+))?", part)
        if m: out |= {(int(m.group(1)), v) for v in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1)}
    return out
coded = [i for i in F]
MV = {i: mverses(inv[i]["matt"]) for i in coded}
out = {}
for i in coded:
    s = inv[i]["source"]; mt = span("Matt", inv[i]["matt"]); st = srctext(i)
    o = {"O5": any(MV[i] & MV[j] for j in coded if inv[j]["source"] != s),
         "O6": None if s == "Josephus" else sum(1 for j in coded if inv[j]["source"] == s and inv[j]["src_ref"] == inv[i]["src_ref"] and not (MV[i] & MV[j])) >= 1}
    if st:
        a, b = len(mt.split()), len(st.split()); ratio = a / b if b else None
        nm, ns_ = nums(mt), nums(st); pm, ps = names(mt), names(st)
        o.update({"O1": phrase_kept(mt, st), "O9": bool(nm - ns_), "O10": bool(nm & ns_), "O11": bool(ns_ - nm), "words": [a, b]})
        if s in ("Revelation", "letters") or s.startswith("Septuagint"):   # a source place of its own extent, in capitalized text; Josephus's place is the check's window, lowercased, and Philo's whole sections
            o.update({"O7": ratio is not None and ratio < 0.8, "O8": ratio is not None and ratio > 1.25, "O13": bool(pm - ps), "O14": bool(pm & ps)})
    out[i] = o
json.dump(out, open(H / "ops_auto.json", "w"), ensure_ascii=False, indent=0)
SRC = ["Septuagint, named", "Septuagint, tacit", "Revelation", "Philo, with Revelation", "letters", "Josephus", "scrolls"]
KEYS = ["O1", "O5", "O6", "O7", "O8", "O9", "O10", "O11", "O13", "O14"]
print(f"{'source':24} {'n':>4} " + " ".join(f"{k:>5}" for k in KEYS))
for s in SRC:
    ids = [i for i in coded if inv[i]["source"] == s]
    row = []
    for k in KEYS:
        xs = [out[i][k] for i in ids if out[i].get(k) is not None]
        row.append(f"{100 * sum(xs) / len(xs):5.0f}" if xs else "    —")
    print(f"{s:24} {len(ids):4} " + " ".join(row))
