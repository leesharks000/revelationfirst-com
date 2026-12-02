#!/usr/bin/env python3
"""Every extant source against Galatians, on one instrument, with an outside control (DESIGN-GALSRC2.sealed.md). Output: galsrc2.json."""
import sys, json, hashlib, pathlib, collections, math, glob, re, pickle
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-GALSRC2.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("84a9fd08843d5fbd"), SEAL
sys.path.insert(0, str(H.parent)); import paths   # the corpora, by work/paths.py (RUN.md 1.2)
C = paths.CORPORA + "/"
UM = paths.UM
sys.path.insert(0, str(UM / "dss")); from bridge import gnorm, gfeats, hcons, GSTOP
PRE = ["συν", "συμ", "συγ", "συλ", "απο", "αφ", "επι", "εφ", "κατα", "καθ", "κατ", "ανα", "δια", "εκ", "εξ", "εισ", "εν", "εμ", "περι",
       "προσ", "προ", "υπο", "υφ", "υπερ", "παρα", "παρ", "μετα", "μεθ", "μετ", "αντι", "ανθ"]
def deprefix(w):
    for p in sorted(PRE, key=len, reverse=True):
        if w.startswith(p) and len(w) - len(p) >= 4: return w[len(p):]
    return w
def gkey(w): return deprefix(w)[:5]
def fams(t): return {gkey(w) for w in re.findall(r"[α-ω]+", gnorm(t)) if w not in GSTOP and len(w) >= 3}
def load(path):
    out = []
    for l in open(path, encoding="utf-8"):
        if "\t" in l: r, t = l.rstrip("\n").split("\t", 1); out.append((r, t))
    return out
def nt(b): return load(C + f"gnt-nestle1904/text/{b}.txt")
NTDF = collections.Counter(); NV = 0
for f in glob.glob(C + "gnt-nestle1904/text/*.txt"):
    for r, t in load(f): NV += 1; NTDF.update(fams(t))
def win3(units):
    return [(units[i][0], " ".join(t for _, t in units[max(0, i - 1):i + 2])) for i in range(len(units))]
def words55(text, size=55):
    w = text.split(); return [(f"w{i}", " ".join(w[i:i + size])) for i in range(0, len(w), size)]
def greek_only(text): return " ".join(re.findall(r"[Ͱ-Ͽἀ-῿]+", text))
GAL = win3(nt("Gal"))
LXXU = []
for p in sorted(glob.glob(C + "lxx-swete/text/*.txt")):
    LXXU += [(r, t.split("  ")[0]) for r, t in load(p)]
PHU = []
for p in sorted(glob.glob(C + "philo/text/*.txt")): PHU += win3(load(p))
JOU = []
for p in sorted(glob.glob(C + "josephus/text/*.txt")): JOU += win3(load(p))
CAT = []
for b in ["Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude"]: CAT += [(b + " " + r.split(" ", 1)[1], t) for r, t in win3(nt(b))]
PS = C + "second-temple-pseudepigrapha/text/"
SOURCES = {"Revelation": win3(nt("Rev")), "Septuagint": win3(LXXU), "catholic letters": CAT, "Philo": PHU, "Josephus": JOU,
           "Testaments (OCR)": words55(greek_only(open(PS + "testaments-twelve-patriarchs-charles-1908.ocr.txt", encoding="utf-8").read())),
           "Sibyllines (OCR)": words55(greek_only(open(PS + "oracula-sibyllina-geffcken-1902.ocr.txt", encoding="utf-8").read()))}
EPI = words55(" ".join(l.strip() for l in open(C + "epictetus-dissertationes-schenkl-1916/text/dissertationes.txt", encoding="utf-8") if not l.startswith("[")))
class Index:
    def __init__(self, wins):
        self.wins = wins; self.F = [fams(t) for _, t in wins]; self.N = len(wins)
        self.df = collections.Counter(f for S in self.F for f in S)
        self.inv = collections.defaultdict(list)
        for j, S in enumerate(self.F):
            for f in S: self.inv[f].append(j)
    def w(self, f): return math.log(self.N / self.df[f]) + math.log(NV / (1 + NTDF[f]))
    def best(self, text):
        Q = fams(text); acc = collections.defaultdict(list)
        for f in Q:
            if self.df[f] and self.df[f] / self.N <= 0.05:   # very common families do not select candidates
                for j in self.inv[f]: acc[j].append(f)
        best = (0.0, None, [])
        for j, fs in acc.items():
            sh = Q & self.F[j]
            if len(sh) < 3: continue
            sc = sum(self.w(f) for f in sh)
            if sc > best[0]: best = (sc, j, sorted(sh))
        return best

GALV = nt("Gal")
UNITS = {"Revelation": nt("Rev"), "Septuagint": LXXU, "catholic letters": [(b + " " + r.split(" ", 1)[1], t) for b in ["Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude"] for r, t in nt(b)],
         "Philo": [u for p in sorted(glob.glob(C + "philo/text/*.txt")) for u in load(p)],
         "Josephus": [u for p in sorted(glob.glob(C + "josephus/text/*.txt")) for u in load(p)],
         "Testaments (OCR)": words55(greek_only(open(PS + "testaments-twelve-patriarchs-charles-1908.ocr.txt", encoding="utf-8").read()), 20),
         "Sibyllines (OCR)": words55(greek_only(open(PS + "oracula-sibyllina-geffcken-1902.ocr.txt", encoding="utf-8").read()), 20)}
EPI20 = words55(" ".join(l.strip() for l in open(C + "epictetus-dissertationes-schenkl-1916/text/dissertationes.txt", encoding="utf-8") if not l.startswith("[")), 20)
class Ix:
    def __init__(self, wins, minsh, norm):
        self.wins = wins; self.F = [fams(t) for _, t in wins]; self.N = len(wins); self.minsh = minsh; self.norm = norm
        self.df = collections.Counter(f for S in self.F for f in S)
        self.inv = collections.defaultdict(list)
        for j, S in enumerate(self.F):
            for f in S: self.inv[f].append(j)
    def w(self, f): return math.log(self.N / self.df[f]) + math.log(NV / (1 + NTDF[f]))
    def best(self, text):
        Q = fams(text); acc = set()
        for f in Q:
            if self.df[f] and self.df[f] / self.N <= 0.05: acc.update(self.inv[f])
        best = (0.0, None, [])
        for j in acc:
            sh = Q & self.F[j]
            if len(sh) < self.minsh: continue
            sc = sum(self.w(f) for f in sh)
            if self.norm: sc /= math.sqrt(len(self.F[j]))
            if sc > best[0]: best = (sc, j, sorted(sh))
        return best
VAR = {"V1": dict(gal=GAL, src=SOURCES, ctrl=EPI, minsh=3, norm=False),
       "V2": dict(gal=GALV, src=UNITS, ctrl=EPI20, minsh=2, norm=False),
       "V3": dict(gal=GALV, src=UNITS, ctrl=EPI20, minsh=2, norm=True),
       "V4": dict(gal=GALV, src=UNITS, ctrl=EPI20, minsh=3, norm=True)}
CITE = {"3:6": "Γένεσις 15:6", "3:8": "Γένεσις 12:3", "3:10": "Δευτερονόμιον 27:26", "3:11": "Ἀμβακούμ 2:4", "3:12": "Λευϊτικόν 18:5",
        "3:13": "Δευτερονόμιον 21:23", "4:27": "Ἠσαΐας 54:1", "4:30": "Γένεσις 21:10", "5:14": "Λευϊτικόν 19:18"}
def near(place, cited):
    if not place: return False
    pb, pv = place.rsplit(" ", 1); cb, cv = cited.rsplit(" ", 1)
    if pb != cb or ":" not in pv: return False
    pc, pvv = map(int, pv.split(":")); cc, cvv = map(int, cv.split(":")); return pc == cc and abs(pvv - cvv) <= 2
OUT = {"seal": SEAL, "calibration": {}, "sources": {}, "verses": {}}
cal = {}
for vn, cfg in VAR.items():
    ix = Ix(cfg["src"]["Septuagint"], cfg["minsh"], cfg["norm"])
    gref = {r.split(" ", 1)[1]: t for r, t in cfg["gal"]}
    found = {}
    for k, cited in CITE.items():
        sc, j, sh = ix.best(gref[k]); pl = ix.wins[j][0] if j is not None else None; found[k] = [pl, near(pl, cited)]
    ctrl = sorted(ix.best(t)[0] for _, t in cfg["ctrl"]); T95 = ctrl[int(0.95 * len(ctrl)) - 1]
    lxxreach = sum(ix.best(t)[0] > T95 for _, t in cfg["gal"])
    cal[vn] = {"found": sum(v[1] for v in found.values()), "detail": found, "lxx_reach": lxxreach}
    print(vn, cal[vn]["found"], lxxreach, flush=True)
SEL = max(cal, key=lambda v: (cal[v]["found"], -cal[v]["lxx_reach"]))
OUT["calibration"] = {"variants": cal, "selected": SEL}
print("selected", SEL, flush=True)
cfg = VAR[SEL]; GSEL = cfg["gal"]; refs = [r for r, _ in GSEL]
res = {}
for name, wins in cfg["src"].items():
    ix = Ix(wins, cfg["minsh"], cfg["norm"])
    ctrl = sorted(ix.best(t)[0] for _, t in cfg["ctrl"]); T95 = ctrl[int(0.95 * len(ctrl)) - 1]
    rows = []
    for ref, text in GSEL:
        sc, j, sh = ix.best(text); rows.append({"score": round(sc, 2), "place": wins[j][0] if j is not None else None, "shared": sh, "reached": sc > T95})
    res[name] = rows; OUT["sources"][name] = {"units": len(wins), "control_T95": round(T95, 2), "reached": sum(r["reached"] for r in rows)}
    print(name, OUT["sources"][name], flush=True)
EPI, GAL = cfg["ctrl"], GSEL

# the scrolls, by thorough.py's calibrated measure
B = {g: [lex for _, lex in v] for g, v in json.load(open(UM / "dss/bridge.json"))["bridge"].items()}
def hfam(x):
    if len(x) >= 4 and x[0] in "מת": x = x[1:]
    if len(x) >= 4 and x[-1] in "הת": x = x[:-1]
    return x
src = (UM / "dss/thorough.py").read_text(encoding="utf-8")
OPP = eval(re.search(r"OPP = (\[.*?\])\nOPPMAP", src, re.S).group(1))
OPPMAP = collections.defaultdict(set)
for a, b in OPP:
    for x, y in ((a, b), (b, a)): OPPMAP[x] |= {f for f in B if f.startswith(y)}
def links_of(text):
    out = set()
    for w in set(re.findall(r"[α-ω]+", gnorm(text))):
        same = gfeats(w); kin = gfeats(deprefix(w)) - same
        for lvl, feats in (("SAME", same), ("KIN", kin)):
            for f in feats:
                for lex in B.get(f, []): out.add((gkey(w), hfam(lex), lvl))
        for p, opp in OPPMAP.items():
            if w.startswith(p):
                for f in opp:
                    for lex in B.get(f, []): out.add((gkey(w), hfam(lex), "OPP"))
    return out
NTDF2 = collections.Counter()
for f in glob.glob(C + "gnt-nestle1904/text/*.txt"):
    for r, t in load(f): NTDF2.update({gkey(w) for w in re.findall(r"[α-ω]+", gnorm(t))})
d = pickle.load(open(UM / "dss/dss_words.pkl", "rb")); lab = d["lab"]
lines = collections.defaultdict(set)
for (sc, ln, b, c, v, g, bib, lang) in d["rows"]:
    if not bib: lines[ln].add(hfam(hcons(g)))
order = sorted(lines); dwins = []
for i, ln in enumerate(order):
    s, fr, _ = lab[ln]; grp = [ln] + [x for x in order[i + 1:i + 4] if lab[x][:2] == (s, fr)]
    dwins.append((grp, set().union(*(lines[x] for x in grp))))
DN = len(dwins); HDF = collections.Counter()
for _, S in dwins: HDF.update(S)
dinv = collections.defaultdict(list)
for j, (_, S) in enumerate(dwins):
    for h in S:
        if HDF[h] / DN <= 0.015 and len(h) >= 2: dinv[h].append(j)
def dbest(text):
    L = links_of(text); byh = collections.defaultdict(list)
    for g, h, lvl in L: byh[h].append((g, h, lvl))
    cand = collections.defaultdict(list)
    for h, lst in byh.items():
        for j in dinv.get(h, []): cand[j] += lst
    best = (0.0, None, None)
    for j, lk in cand.items():
        hs = {}
        for g, h, lvl in lk:
            w = math.log(DN / HDF[h]) + math.log(NV / (1 + NTDF2[g]))
            if w > hs.get(h, (0,))[0]: hs[h] = (w, g)
        if len(hs) < 3 or len({g for _, g in hs.values()}) < 3: continue
        sc = sum(w for w, _ in hs.values())
        if sc > best[0]: best = (sc, j, lk)
    return best
ctrl = sorted(dbest(t)[0] for _, t in EPI); T95 = ctrl[int(0.95 * len(ctrl)) - 1]
rows = []
for ref, text in GAL:
    sc, j, lk = dbest(text)
    if j is not None:
        grp = dwins[j][0]; a, z = lab[grp[0]], lab[grp[-1]]; place = f"{a[0]} {a[1]}:{a[2]}–{z[2]}" if a[1] else f"{a[0]} {a[2]}–{z[2]}"
    else: place = None
    rows.append({"score": round(sc, 2), "place": place, "shared": sorted({f"{g}→{h}" for g, h, _ in lk}) if lk else [], "reached": sc > T95})
res["Scrolls"] = rows
OUT["sources"]["Scrolls"] = {"windows": DN, "control_T95": round(T95, 2), "reached": sum(r["reached"] for r in rows)}
print("Scrolls", OUT["sources"]["Scrolls"], flush=True)

for i, ref in enumerate(refs): OUT["verses"][ref] = {s: res[s][i] for s in res}
EXT = ["Revelation", "Septuagint", "catholic letters", "Philo", "Josephus", "Scrolls"]
reach = {s: {r for r in refs if OUT["verses"][r][s]["reached"]} for s in res}
union = set().union(*[reach[s] for s in EXT])
rev_only = reach["Revelation"] - set().union(*[reach[s] for s in EXT if s != "Revelation"])
P11 = set()
_pw = open(H / "PAUL-WORKING.md", encoding="utf-8").read()
_sec = _pw.split("P11.2. **The letter in order.**")[1].split("P11.3.")[0]
for line in _sec.splitlines():
    m = re.match(r"\| (\d+:\d+(?:[–-]\d+)?(?:, \d+:\d+)*) \|", line)
    if m:
        for part in m.group(1).split(", "):
            c, vv = part.split(":"); a = vv.split("–")[0].split("-")[0]; z = vv.split("–")[-1].split("-")[-1]
            for v in range(int(a), int(z) + 1): P11.add(f"Gal {c}:{v}")
P11 &= set(refs)
OUT["H"] = {"H1": cal[SEL]["found"] >= 7, "H1_n": cal[SEL]["found"], "H2": len(reach["Revelation"]) >= 30, "H3": len(reach["Septuagint"]) > len(reach["Revelation"]),
            "H4": len(union) / len(refs) >= 0.5, "H4_share": round(len(union) / len(refs), 3), "H5": len(rev_only) >= 10,
            "reach": {s: len(v) for s, v in reach.items()}, "union": len(union), "rev_only": sorted(rev_only, key=refs.index),
            "philo_alone": len(reach["Philo"]), "philo_with_rev": len(reach["Philo"] & reach["Revelation"]),
            "unique": {s: sorted(reach[s] - set().union(*[reach[t] for t in EXT if t != s]), key=refs.index) for s in EXT},
            "residue": sorted(set(refs) - union, key=refs.index),
            "H6_p11_rows": len(P11), "H6_rev_reach_in_p11": len(reach["Revelation"] & P11), "H6_rev_reach_outside_p11": sorted(reach["Revelation"] - P11, key=refs.index),
            "H6_p11_not_reached_by_any": len(P11 - union)}
(H / "galsrc2.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: v for k, v in OUT["H"].items() if k not in ("unique", "residue")}, ensure_ascii=False))
print({s: len(v) for s, v in OUT["H"]["unique"].items()}); print("residue", len(OUT["H"]["residue"]))
