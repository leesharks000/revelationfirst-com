#!/usr/bin/env python3
"""Thomas against Philo, the Scrolls, the Septuagint and the rest (DESIGN-JEWISH.sealed.md, sha256 bdff01ba…). Output: jewish.json."""
import re, json, hashlib, pathlib, unicodedata, glob
H = pathlib.Path(__file__).resolve().parent
D = H / "DESIGN-JEWISH.sealed.md"
assert hashlib.sha256(D.read_bytes()).hexdigest().startswith("bdff01babf085a25")
C = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")

def ng(s):
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return s.replace("ς", "σ").replace("ϑ", "θ").replace("ʼ", "'")
def nh(s): return s.replace("׳", "").replace("׃", " ")

def tagged(paths, f=ng):
    u = []
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if "\t" in line:
                r, t = line.rstrip("\n").split("\t", 1); u.append((r, f(t)))
    return u
def ocr(p, name):
    return [(f"{name} l.{i+1}", ng(l)) for i, l in enumerate(open(p, encoding="utf-8"))]

nt = sorted(glob.glob(str(C / "gnt-nestle1904/text/*.txt")))
S = C / "second-temple-pseudepigrapha/text"
CORP = {
    "LXX": (tagged(sorted(glob.glob(str(C / "lxx-swete/text/*.txt")))), 1, "g"),
    "Philo": (tagged(sorted(glob.glob(str(C / "philo/text/*.txt")))), 1, "g"),
    "Josephus": (tagged(sorted(glob.glob(str(C / "josephus/text/*.txt")))), 1, "g"),
    "T12P (OCR)": (ocr(S / "testaments-twelve-patriarchs-charles-1908.ocr.txt", "T12P"), 3, "g"),
    "Sibyllines (OCR)": (ocr(S / "oracula-sibyllina-geffcken-1902.ocr.txt", "Sib"), 3, "g"),
    "Scrolls": (tagged([C / "dss/text/nonbiblical.txt"], nh), 1, "h"),
    "NT without Rev": (tagged([p for p in nt if not p.endswith("Rev.txt")]), 1, "g"),
    "Revelation": (tagged([C / "gnt-nestle1904/text/Rev.txt"]), 1, "g"),
}
WORDS = {k: sum(len(t.split()) for _, t in v[0]) for k, v in CORP.items()}

def hits(units, w, a, b=None):
    """Loci where a stands and b (if given) stands within ±w units; adjacent units merged."""
    ra = re.compile(a); rb = re.compile(b) if b else None; idx = []
    for i, (_, t) in enumerate(units):
        if not ra.search(t): continue
        if rb is None or any(rb.search(units[j][1]) for j in range(max(0, i - w), min(len(units), i + w + 1))): idx.append(i)
    loci = []
    for i in idx:
        if loci and i - loci[-1][-1] <= 1: loci[-1].append(i)
        else: loci.append([i])
    return loci
def window(units, w, loc): return " ".join(units[j][1] for j in range(max(0, loc[0] - w), min(len(units), loc[-1] + w + 1)))

A = {
 "A1 (37) garment with shame": ((r"ιματι|ενδυμα|στολη|στολα", r"αισχυν|ασχημοσυν"), (r"בגד", r"בושת|בוש|ערו")),
 "A2 (18) beginning and end": ((r"αρχ\w{0,3} (τε )?και (το |του )?τελ(οσ|ουσ|ει|ευτ)", None), (r"ראשית .{0,3}אחרית|ראשון .{0,3}אחרון", None)),
 "A3 (52) twenty-four": ((r"εικοσι (και )?τεσσαρ|τεσσαρ\w* και εικοσι", None), (r"עשרים וארבע|ארבע\w* ועשרים", None)),
 "A4 (51) rest with the dead": ((r"αναπαυ", r"νεκρ|θανατ|τεθνη|αποθαν|τελευτ"), (r"מנוח", r"מת|מות")),
 "A5 (21) sickle in hand": ((r"δρεπαν", r"χειρ"), (r"מגל", r"יד")),
 "A6 (76) cargo": ((r"\bγομο|\bγομου|\bγομον|φορτι", None), None),
}
MEM = {
 "A1": [r"φανερ|οφθη|οψεσθ|ιδε|βλεπ", r"γυμν", r"παιδ|τεκν|νηπι", r"φοβ", r"πατ"],
 "A2": [r"τελ", r"εστ|στη|τοπ", r"γνω|γινωσκ", r"θανατ"],
 "A3": [r"προφητ", r"ισραηλ", r"λαλ|ελαλ|ειπ", r"ζων|ζω", r"νεκρ"],
 "A4": [r"καιν", r"ερχ|ηλθ|ηκ", r"ζητ|προσδοκ", r"νεκρ"],
 "A5": [r"καρπ|ακμ|ξηρ|θερισ", r"ευθ|ταχ", r"θερισ"],
 "A6": [r"εμπορ", r"μαργαρ", r"\bενα\b|\bμιαν\b|\bεν\b", r"σησ|σκωληξ", r"θησαυρ"],
}
B = {
 "B1 the standing one": ((r"\bο εστωσ|\bτον εστωτα|\bτου εστωτοσ|\bτω εστωτι", None), None),
 "B2 drunk, sober / not thirsty": ((r"μεθ", r"νηφ|διψ"), (r"שכר", r"צמא")),
 "B3 neither male nor female": ((r"(ουτε|ουδε|μητε) (το )?αρ[σρ]εν.{0,40}θηλ", None), (r"זכר ונקבה", r"אחד")),
 "B4 image with light": ((r"εικον|εικων", r"φωσ|φωτ"), (r"צלם", r"אור")),
 "B5 naked, garment put off": ((r"γυμν", r"εκδυ|αποδυ|απεδυ|ιματι|χιτων|ενδυμα"), (r"ערום|ערו", r"בגד|פשט")),
 "B6 know yourself": ((r"γνωθι σαυτον|γνωναι εαυτ|γνωσ\w* εαυτ|επιγνω\w* εαυτ|γνωσεσθε εαυτ", None), None),
 "B7 rest with sabbath": ((r"αναπαυ", r"σαββα|εβδομ"), (r"מנוח", r"שבת")),
 "B8 sabbatize the sabbath": ((r"σαββατι[σζ]", r"σαββατ"), (r"שבת", r"ישבת|לשבות")),
 "B9 the solitary, the one": ((r"μοναχ|μοναδ|μονωσι|μοναστηρ", None), (r"יחיד", None)),
 "B10 body or world a corpse": ((r"σωμα", r"νεκρ"), None),
 "B11 light within": ((r"φωσ|φωτ", r"εντοσ|ενδον|εσω"), (r"בני אור", None)),
 "B12 mysteries to the worthy": ((r"μυστηρι", r"αξι"), (r"רז", r"ראוי|זכה")),
 "B13 inside as outside": ((r"(εντοσ|εσω|ενδον)\w*.{0,40}(εκτοσ|εξω)", None), None),
}
ONE_UNIT = {"B8 sabbatize the sabbath", "B10 body or world a corpse"}
B10b = (r"κοσμ", r"πτωμα")

def run(table):
    res = {}
    for row, (gk, hk) in table.items():
        res[row] = {}
        for cn, (units, w, lang) in CORP.items():
            k = gk if lang == "g" else hk
            if k is None: res[row][cn] = None; continue
            ww = 0 if row in ONE_UNIT else w
            loci = hits(units, ww, k[0], k[1])
            if row.startswith("B10") and lang == "g": loci += hits(units, w, *B10b)
            res[row][cn] = {"n": len(loci), "per_100k": round(1e5 * len(loci) / WORDS[cn], 2),
                            "first": [units[l[0]][0] for l in loci[:12]],
                            "_loci": loci}
    return res

out = {"design_sha256": hashlib.sha256(D.read_bytes()).hexdigest(), "words": WORDS}
ra = run(A); rb = run(B)
# A-close: members carried by Revelation's best locus and by the best outside locus
close = {}
for row, cs in ra.items():
    mk = MEM[row.split()[0]]; best = {}
    for cn, r in cs.items():
        if not r or CORP[cn][2] != "g": continue
        units, w, _ = CORP[cn]; sc = []
        for l in r["_loci"]:
            t = window(units, w, l); sc.append((sum(bool(re.search(m, t)) for m in mk), units[l[0]][0]))
        if sc: best[cn] = sorted(sc, key=lambda x: -x[0])[:3]
    close[row] = best
for r in (ra, rb):
    for row in r.values():
        for v in row.values():
            if v: v.pop("_loci")
OUTSIDE = ["LXX", "Philo", "Josephus", "T12P (OCR)", "Sibyllines (OCR)", "Scrolls"]
outside_rows = [row for row, cs in ra.items() if any(cs[c] and cs[c]["n"] for c in OUTSIDE)]
philo_rows = [row for row, cs in ra.items() if cs["Philo"]["n"]]
out["A"] = {"rows": ra, "close": close, "attested_outside_NT": outside_rows, "philo": philo_rows,
            "pred_A": {"sealed": ">= 4 of 6 outside the NT", "n": len(outside_rows), "held": len(outside_rows) >= 4},
            "pred_A2": {"sealed": "Philo >= 3 of 6", "n": len(philo_rows), "held": len(philo_rows) >= 3}}
carry = {cn: [row for row, cs in rb.items() if cs[cn] and cs[cn]["n"]] for cn in CORP}
heb = [row for row, (g, h) in B.items() if h]
out["B"] = {"rows": rb, "carried": {cn: len(v) for cn, v in carry.items()}, "carried_rows": carry,
            "B-i": {"sealed": "Philo >= 8 of 13", "n": len(carry["Philo"]), "held": len(carry["Philo"]) >= 8},
            "B-ii": {"sealed": "Revelation <= 3 of 13", "n": len(carry["Revelation"]), "held": len(carry["Revelation"]) <= 3},
            "B-iii": {"sealed": f"Scrolls <= 4 of {len(heb)}", "n": len(carry["Scrolls"]), "held": len(carry["Scrolls"]) <= 4}}
tot = {cn: sum(rb[row][cn]["n"] for row in B if rb[row][cn]) for cn in CORP}
dens = {cn: round(1e5 * tot[cn] / WORDS[cn], 1) for cn in CORP}
mx = max(len(v) for cn, v in carry.items() if cn != "Philo")
out["B"]["B-iv"] = {"sealed": "Philo carries more of the 13 than any other corpus, and more per 100k words than LXX and Josephus",
                    "loci_total": tot, "loci_per_100k": dens,
                    "held": len(carry["Philo"]) > mx and dens["Philo"] > dens["LXX"] and dens["Philo"] > dens["Josephus"]}
json.dump(out, open(H / "jewish.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({k: out["A"][k] for k in ("attested_outside_NT", "philo", "pred_A", "pred_A2")}, ensure_ascii=False, indent=1))
for row, cs in ra.items(): print(row, {c: (v["n"] if v else "-") for c, v in cs.items()})
for row, cs in rb.items(): print(row, {c: (v["n"] if v else "-") for c, v in cs.items()})
print({k: out["B"][k] for k in ("carried", "B-i", "B-ii", "B-iii")}); print(out["B"]["B-iv"])
print(json.dumps(close, ensure_ascii=False))
print(WORDS)
