#!/usr/bin/env python3
"""The ancestral-field test and the instrument grading of the generation (DESIGN-ANC.sealed.md). Output: anc.json."""
import sys, json, hashlib, pathlib, collections, math, glob, re
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-ANC.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("e718a273bb9f0a9b"), SEAL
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
def Ix_score(ix, Q, j):
    sh = Q & ix.F[j]
    if len(sh) < 2 or not any(ix.df[f] / ix.N <= 0.05 for f in sh): return 0.0, sorted(sh)
    return sum(ix.w(f) for f in sh) / math.sqrt(len(ix.F[j])), sorted(sh)
def Ix_all(ix, Q, bar):
    acc = set()
    for f in Q:
        if ix.df[f] and ix.df[f] / ix.N <= 0.05: acc.update(ix.inv[f])
    out = []
    for j in acc:
        sc, sh = Ix_score(ix, Q, j)
        if sc > bar: out.append((sc, j, sh))
    return sorted(out, reverse=True)
EPI20 = words55(" ".join(l.strip() for l in open(C + "epictetus-dissertationes-schenkl-1916/text/dissertationes.txt", encoding="utf-8") if not l.startswith("[")), 20)
def bar(ix): c = sorted(ix.best(t)[0] for _, t in EPI20); return c[int(0.95 * len(c)) - 1]
LXXU = []
for p in sorted(glob.glob(C + "lxx-swete/text/*.txt")): LXXU += [(r, t.split("  ")[0]) for r, t in load(p)]
POS = {r: i for i, (r, _) in enumerate(LXXU)}
GAL = dict((r.split(" ", 1)[1], t) for r, t in nt("Gal"))
PHILO = [u for p in sorted(glob.glob(C + "philo/text/*.txt")) for u in load(p)]
JOS = [u for p in sorted(glob.glob(C + "josephus/text/*.txt")) for u in load(p)]
CAT = [(b + " " + r.split(" ", 1)[1], t) for b in ["Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude"] for r, t in nt(b)]
CORP = {"Revelation": nt("Rev"), "Hebrews": nt("Heb"), "1 Peter": nt("1Pet"), "Philo": PHILO,
        "Septuagint": LXXU, "catholic letters": CAT, "Josephus": JOS}
IX, BAR = {}, {}
for k, u in CORP.items():
    IX[k] = Ix(u, 2, True); BAR[k] = bar(IX[k]); print(k, len(u), round(BAR[k], 2), flush=True)
LX = IX["Septuagint"]
B = {"Deut": "Δευτερονόμιον", "Isa": "Ἠσαΐας", "Zech": "Ζαχαρίας", "Joel": "Ἰωήλ", "Prov": "Παροιμίαι", "4Macc": "Μακκαβαίων_Δ΄",
     "Jer": "Ἱερεμίας", "Lev": "Λευϊτικόν", "Gen": "Γένεσις", "Hab": "Ἀμβακούμ", "Exod": "Ἔξοδος", "Ps": "Ψαλμοί"}
FIELDS = {
 "C1": (["Deut 12:32"], ["1:8", "1:9"]), "C2": (["Isa 26:17", "Isa 54:1"], ["4:27"]), "C3": (["Zech 14:11"], ["1:8", "1:9"]),
 "C4": (["Isa 49:3"], ["1:15", "1:16", "1:24"]), "C5": (["Deut 27:26", "Deut 28:58", "Deut 29:20"], ["3:10"]), "C6": (["Joel 3:13", "Prov 22:8"], ["6:7"]),
 "N1": (["4Macc 18:24"], ["1:5"]), "N2": (["Jer 1:5"], ["1:15", "1:16"]), "N3": (["Lev 19:15", "Deut 10:17"], ["2:6"]),
 "N4": (["Gen 15:6"], ["3:6"]), "N5": (["Gen 12:3", "Gen 18:18"], ["3:8", "3:9"]), "N6": (["Hab 2:4"], ["3:11"]),
 "N7": (["Lev 18:5"], ["3:12"]), "N8": (["Deut 21:21"], ["3:13"]), "N9": (["Gen 13:15", "Gen 17:8", "Gen 22:18"], ["3:16"]),
 "N10": (["Exod 12:40"], ["3:17"]), "N11": (["Deut 6:4"], ["3:20"]), "N12": (["Gen 16:15", "Gen 21:10"], ["4:22", "4:30"]),
 "N13": (["Lev 19:18"], ["5:14"]), "N14": (["Exod 34:6"], ["5:22"]), "N15": (["Ps 124:5", "Ps 127:6"], ["6:16"])}
def field_idx(anchors):
    S = set()
    for a in anchors:
        b, cv = a.split(" "); i = POS[B[b] + " " + cv]; bk = LXXU[i][0].rsplit(" ", 1)[0]
        for k in range(i - 10, i + 11):
            if 0 <= k < len(LXXU) and LXXU[k][0].rsplit(" ", 1)[0] == bk: S.add(k)
    return sorted(S)
def best_in(Q, idx):
    b = (0.0, None, [])
    for j in idx:
        sc, sh = Ix_score(LX, Q, j)
        if sc > b[0]: b = (sc, j, sh)
    return b
READ = {"C1": "mediated", "C2": "mediated", "C3": "either", "C4": "either", "C5": "either", "C6": "either"}
OUT = {"seal": SEAL, "bars": {k: round(v, 2) for k, v in BAR.items()}, "fields": {}, "verses": {}}
for X in ["Revelation", "Hebrews", "1 Peter", "Philo"]:
    ix = IX[X]
    for fk, (anchors, gv) in FIELDS.items():
        idx = field_idx(anchors); FF = set().union(*(LX.F[j] for j in idx))
        places = {}
        for ri, (ref, txt) in enumerate(CORP[X]):
            Q = fams(txt)
            for j in idx:
                sc, sh = Ix_score(LX, Q, j)
                if sc > BAR["Septuagint"]: places.setdefault(LXXU[j][0], []).append([ref, round(sc, 2), sh])
        s0 = bool(places); ppos = [POS[p] for p in places]
        a_hits, b_hits = [], []
        for g in gv:
            Q = fams(GAL[g])
            for sc, j, sh in Ix_all(ix, Q, BAR[X]):
                nf = sorted(set(sh) - FF)
                if nf: a_hits.append([g, CORP[X][j][0], round(sc, 2), sh, nf])
            sc, j, sh = best_in(Q, idx)
            if j is not None and s0 and all(abs(j - p) >= 2 for p in ppos): b_hits.append([g, LXXU[j][0], round(sc, 2), sh])
        a, b = bool(a_hits), bool(b_hits)
        rd = "Galatians alone" if not s0 else ("mediated" if a and b else "mediated, not reopened" if a else "either")
        OUT["fields"].setdefault(X, {})[fk] = {"anchors": anchors, "gal": gv, "shared": s0, "places": places, "kept": a_hits[:6], "reopened": b_hits, "reading": rd}
    print(X, {k: v["reading"] for k, v in OUT["fields"][X].items()}, flush=True)
R = OUT["fields"]
def match(fk): rd = R["Revelation"][fk]["reading"]; return (rd == "mediated") == (READ[fk] == "mediated")
A1 = sum(match(f) for f in READ); test = [f for f in FIELDS if f.startswith("N")]
sh = [f for f in test if R["Revelation"][f]["shared"]]; med = {X: sum(R[X][f]["reading"] == "mediated" for f in test) for X in R}
OUT["A"] = {"A1": [A1, A1 >= 4], "A2": [len(sh), len(sh) >= 5], "A3": [med["Revelation"], len(sh), bool(sh) and med["Revelation"] * 3 >= len(sh)],
            "A4": [med, all(med["Revelation"] > med[X] for X in med if X != "Revelation")]}
print("A", OUT["A"], flush=True)

# B. grading
G = (H / "GALATIANS-GENERATION.md").read_text(encoding="utf-8")
ents = re.split(r"\n\*\*(\d:\d+)\*\* ", G)
SEG = re.compile(r"(?:^|(?<=[\s(;.]))(R|LXX|K|Philo|Josephus|Scrolls)(?= )")
def rplaces(src):
    out = set(); parts = SEG.split(src)
    for i in range(1, len(parts), 2):
        if parts[i] != "R": continue
        seg = parts[i + 1]
        for m in re.finditer(r"(\d{1,2}):(\d{1,2})(?:[–-](\d{1,2}))?", seg):
            pre = seg[max(0, m.start() - 7):m.start()]
            if re.search(r"[A-Za-z]{2,}\.? $", pre) or re.search(r"\d $", pre): continue
            c, v1 = int(m.group(1)), int(m.group(2)); v2 = int(m.group(3)) if m.group(3) else v1
            for v in range(v1, min(v2, v1 + 30) + 1): out.add(f"Rev {c}:{v}")
    return out
RV = {r: i for i, (r, _) in enumerate(CORP["Revelation"])}; RIX = IX["Revelation"]
rare = lambda f: NTDF[f] <= 0.02 * NV
OTH = ["Septuagint", "catholic letters", "Philo", "Josephus"]
for i in range(1, len(ents), 2):
    v, body = ents[i], ents[i + 1]
    st = re.search(r"- Standing: (\w+)", body).group(1); op = (re.search(r"- Operation: (.*)", body) or [None, ""])[1]
    m = re.search(r"- Source:(.*?)\n- Operation:", body, re.S); src = m.group(1).strip() if m else ""   # run 2: a Source of several lines (run 1 read the first line only)
    pl = set(p for p in rplaces(src) if p in RV)
    a = re.match(r"As (\d:\d+)", src)                                                                   # run 2: "As 5:22" takes that verse's places
    if a and a.group(1) in OUT["verses"]: pl |= set(OUT["verses"][a.group(1)]["places"])
    pl = sorted(pl)
    Q = fams(GAL[v]); bs, bj, bsh = RIX.best(GAL[v])
    reach = bs > BAR["Revelation"]; bref = CORP["Revelation"][bj][0] if bj is not None else None
    def near(a, b):
        ca, va = map(int, a.split(" ")[1].split(":")); cb, vb = map(int, b.split(" ")[1].split(":")); return ca == cb and abs(va - vb) <= 2
    agree = bool(bref and pl and any(near(bref, p) for p in pl))
    lex = any(len({f for f in (Q & RIX.F[RV[p]]) if rare(f)}) >= 2 for p in pl)
    ops = set(re.findall(r"[A-Z]{3,}", op)); operative = bool(ops - {"CITE", "FRAME", "RUN", "WORDS"})
    named = max([Ix_score(RIX, Q, RV[p])[0] for p in pl] or [0.0]); rr = named / BAR["Revelation"]
    oth = {k: round(IX[k].best(GAL[v])[0] / BAR[k], 3) for k in OTH}
    disc = rr > 0 and all(rr > x for x in oth.values())
    OUT["verses"][v] = {"standing": st, "places": pl, "reach": reach, "best": bref, "agree": agree, "lexical": lex, "configurational": len(pl) >= 2,
                        "operative": operative, "discriminating": disc, "rev_ratio": round(rr, 3), "other_ratio": oth}
V = OUT["verses"]; print("parsed", len(V), flush=True)
def rate(st, k): xs = [x for x in V.values() if x["standing"] == st]; return [sum(x[k] for x in xs), len(xs)]
rch = {s: rate(s, "reach") for s in ["sourced", "candidate", "residue"]}; fr = {s: a / b for s, (a, b) in rch.items()}
src_r = [x for x in V.values() if x["standing"] == "sourced" and x["reach"]]
OUT["B"] = {"B1": [rch, fr["sourced"] > fr["candidate"] > fr["residue"]],
            "B2": [sum(x["agree"] for x in src_r), len(src_r), 2 * sum(x["agree"] for x in src_r) >= len(src_r)],
            "B3": [rate("sourced", "lexical"), rate("sourced", "lexical")[0] >= 0.4 * rate("sourced", "lexical")[1]],
            "B4": [rate("sourced", "discriminating"), 2 * rate("sourced", "discriminating")[0] >= rate("sourced", "discriminating")[1]],
            "B5": [{k: V[k]["discriminating"] for k in ["1:12", "1:8", "1:9", "6:17"]},
                   sum([V["1:12"]["discriminating"], V["1:8"]["discriminating"] or V["1:9"]["discriminating"], V["6:17"]["discriminating"]]) >= 2],
            "dims": {s: {k: rate(s, k) for k in ["reach", "agree", "lexical", "configurational", "operative", "discriminating"]} for s in ["sourced", "candidate", "residue"]}}
print("B", json.dumps(OUT["B"], ensure_ascii=False), flush=True)
(H / "anc.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
