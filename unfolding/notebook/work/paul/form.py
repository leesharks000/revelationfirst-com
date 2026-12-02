#!/usr/bin/env python3
"""The letter form against Revelation's frame and letters (DESIGN-FORM.sealed.md, sha256 a1407a54…). Output: form.json."""
import sys, re, json, hashlib, pathlib, unicodedata, glob, csv, collections
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-FORM.sealed.md").read_bytes()).hexdigest().startswith("a1407a5447cf6370")
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)
C = pathlib.Path(paths.CORPORA)
def ng(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return s.replace("ς", "σ").replace("ϑ", "θ").replace("ʼ", "'").replace("’", "'")
def tagged(paths):
    u = []
    for p in paths:
        for line in open(p, encoding="utf-8"):
            if "\t" in line:
                r, t = line.rstrip("\n").split("\t", 1); u.append((r, ng(t)))
    return u
def ocr(p, name): return [(f"{name} l.{i+1}", ng(l)) for i, l in enumerate(open(p, encoding="utf-8"))]
S = C / "second-temple-pseudepigrapha/text"
OUT = {"LXX": (tagged(sorted(glob.glob(str(C / "lxx-swete/text/*.txt")))), 0),
       "Philo": (tagged(sorted(glob.glob(str(C / "philo/text/*.txt")))), 0),
       "Josephus": (tagged(sorted(glob.glob(str(C / "josephus/text/*.txt")))), 0),
       "T12P (OCR)": (ocr(S / "testaments-twelve-patriarchs-charles-1908.ocr.txt", "T12P"), 1),
       "Sibyllines (OCR)": (ocr(S / "oracula-sibyllina-geffcken-1902.ocr.txt", "Sib"), 1)}
NT = {pathlib.Path(p).stem: tagged([p]) for p in sorted(glob.glob(str(C / "gnt-nestle1904/text/*.txt")))}
NINE = ["Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess"]
def find(units, pat, w=0):
    r = re.compile(pat); out = []
    for i in range(len(units)):
        t = " ".join(units[j][1] for j in range(i, min(len(units), i + w + 1)))
        if r.search(t) and not (out and out[-1][0] >= i - w): out.append((i, units[i][0]))
    return [x[1] for x in out]
def ntfind(pat): return {b: [r for r, t in u if re.search(pat, t)] for b, u in NT.items() if any(re.search(pat, t) for _, t in u)}
def outside(pat): return {k: find(u, pat, w) for k, (u, w) in OUT.items()}
def pos(book, ref, first=None, last=None):
    refs = [r for r, _ in NT[book]]; i = refs.index(ref)
    return (first is not None and i < first) or (last is not None and i >= len(refs) - last)
R = {}
G1 = r"χαρισ υμιν και ειρηνη"
o = outside(G1); n = ntfind(G1)
R["F1"] = {"outside": o, "nt": n,
  "P1a": all(not v for v in o.values()),
  "P1b": [b for b in NINE if any(pos(b, r, first=3) for r in n.get(b, []))]}
G2 = r"η χαρισ (του κυριου (ημων )?ιησου (χριστου )?)?(μεθ|μετα)"
o = outside(G2); n = ntfind(G2)
R["F2"] = {"outside": o, "nt": n, "P2a": all(not v for v in o.values()),
  "P2b": [b for b in NINE if any(pos(b, r, last=5) for r in n.get(b, []))]}
DOX = r"δοξα .{0,40}εισ τουσ αιωνασ των αιωνων,? αμην"
three = []
for b, u in NT.items():
    t = " ".join(x for _, x in u[:6])
    if re.search(G1, t) and re.search(r"αμαρτι", t) and re.search(DOX, t): three.append(b)
o = outside(DOX)
R["F3"] = {"books_all_three_in_first_six": three, "P3a": sorted(three) == ["Gal", "Rev"], "dox_outside": o, "P3b": bool(o["LXX"]), "dox_nt": ntfind(DOX)}
T4 = r"πρωτοτοκοσ (εκ )?των νεκρων"
n = ntfind(T4); o = outside(T4)
R["F4"] = {"nt": n, "outside": o, "P4a": n == {"Rev": ["Rev 1:5"], "Col": ["Col 1:18"]}, "P4b": not (o["LXX"] or o["Philo"] or o["Josephus"])}
# F5 lemmas (MACULA)
import os; TSV = os.environ.get("MACULA_TSV") or os.path.join(paths.CORPORA, "macula-greek-nestle1904", "original", "macula-greek-Nestle1904.tsv")  # the seated copy (MANIFEST c7cf33b8…)
SIX = {"εργον", "κοποσ", "υπομονη", "αγαπη", "πιστισ", "διακονια"}
V = collections.defaultdict(set)
for r in csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"):
    m = re.match(r"(\w+) (\d+):(\d+)", r["ref"]); l = ng(r["lemma"])
    if m and l in SIX: V[(m.group(1), int(m.group(2)), int(m.group(3)))].add(l)
hit = sorted([(k, sorted(v)) for k, v in V.items() if len(v) >= 3])
PAUL13 = {"ROM", "1CO", "2CO", "GAL", "EPH", "PHP", "COL", "1TH", "2TH", "1TI", "2TI", "TIT", "PHM"}
NINEC = {"ROM", "1CO", "2CO", "GAL", "EPH", "PHP", "COL", "1TH", "2TH"}
outr = [h for h in hit if h[0][0] != "REV"]
thanks = [h for h in outr if h[0][0] in NINEC and h[0][1] == 1 and 2 <= h[0][2] <= 11]
R["F5"] = {"verses": [("%s %d:%d" % k, v) for k, v in hit], "P5a": len(hit) <= 12,
  "P5b": (sum(h[0][0] in PAUL13 for h in outr) / len(outr) >= 0.75) if outr else None, "paul_share": f"{sum(h[0][0] in PAUL13 for h in outr)} of {len(outr)}",
  "P5c": len(thanks) >= 2, "thanksgiving_verses": ["%s %d:%d" % h[0] for h in thanks]}
P6 = r"ερ[ευ]υν\w*[^.;·]*?καρδι|καρδι\w*[^.;·]*?ερ[ευ]υν"
def verse6(units):
    return [r for r, t in units if re.search(r"ερ[ευ]υν", t) and re.search(r"καρδι", t)]
n = {b: verse6(u) for b, u in NT.items() if verse6(u)}; lx = verse6(OUT["LXX"][0])
R["F6"] = {"nt": n, "lxx": lx, "P6a": sorted(sum(n.values(), [])) == ["Rev 2:23", "Rom 8:27"] or sorted(sum(n.values(), [])) == sorted(["Rev 2:23", "Rom 8:27"]), "P6b": len(lx) <= 1}
(H / "form.json").write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in R.items():
    print(k, {a: b for a, b in v.items() if a.startswith("P") or a in ("paul_share", "thanksgiving_verses", "books_all_three_in_first_six")})
