#!/usr/bin/env python3
"""Exploratory instruments for custody §5.19 (Lee, 2026-12-09 11:53: "lets run some instruments... we are not yet testing sealed
hypotheses. we are seeing of the instruments can help us develop stronger hypotheses to test").

Nothing here is sealed and nothing is a test. Each instrument counts something and lists the words it counted, so that what it
finds can be read. Run beside a clone of the Alexanarch repository (ALEX, below).

  I1  lean       each letter-unit against the four Gospels: lemmas the unit shares with exactly one Gospel, rare in the NT
  I2  phrases    each letter-unit against the Gospels and Revelation: shared three-word strings, flagged when the LXX has them too
  I3  mirror     west unit against east unit: rare lemmas the two share and no other letter-unit has
  I4  churches   each letter-unit against Revelation's seven church letters: rare lemmas shared, observed over expected

Units. West by place (custody 5.4): Corinth (1-2 Cor), Ephesus, Philippi, Colossae, Galatia, Thessalonica (1-2 Thess), Rome; outside
the seven: Pastorals (1-2 Tim, Titus), Philemon. East by name (5.19t): James, Peter (1-2), John (1-3 John), Jude, Hebrews, Barnabas,
Hermas. Philip is not run: its seat is Coptic and these instruments compare Greek.

Lemmas: MACULA Greek (Nestle 1904) for the NT. Barnabas and Hermas have no lemma layer; their forms are mapped to an NT lemma where the
same normalized form occurs in the NT, otherwise kept as their own normalized form. That under-counts their ties; it is stated, not fixed.
    python3 explore.py   (writes results.json and RESULTS.md beside this file)"""
import csv, json, math, pathlib, re, unicodedata, collections, sys
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)

def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn").replace("ς", "σ")
    return re.sub(r"[^α-ω]", "", w)

# ---------- the NT, lemmatized ----------
tok = collections.defaultdict(list)          # book -> [(lemma, normform, ref)]
form2lemma = collections.Counter()
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        ref = r["ref"]; bk = ref.split()[0]; lem = norm(r["lemma"]); nf = norm(r["text"])
        if not lem: continue
        tok[bk].append((lem, nf, ref.split("!")[0]))
        form2lemma[(nf, lem)] += 1
f2l = {}
for (nf, lem), n in sorted(form2lemma.items(), key=lambda x: -x[1]):
    f2l.setdefault(nf, lem)

def outside(path, strip_notes):
    t = open(path, encoding="utf-8").read()
    t = re.sub(r"===.*?===|#####.*", " ", t)
    out = []
    for w in t.split():
        if not re.search(r"[Ͱ-Ͽἀ-῿]", w): continue      # Greek tokens only; the apparatus is in Latin letters
        nf = norm(w)
        if nf: out.append((f2l.get(nf, "*" + nf), nf, ""))
    return out
tok["BARN"] = outside(ALEX / "barnabas/text/barnabas.txt", True)
tok["HERM"] = outside(ALEX / "hermas-pastor/text/hermas-pastor.txt", True)

UNITS = {
    "W:Corinth": ["1CO", "2CO"], "W:Ephesus": ["EPH"], "W:Philippi": ["PHP"], "W:Colossae": ["COL"], "W:Galatia": ["GAL"],
    "W:Thessalonica": ["1TH", "2TH"], "W:Rome": ["ROM"], "W(out):Pastorals": ["1TI", "2TI", "TIT"], "W(out):Philemon": ["PHM"],
    "E:James": ["JAS"], "E:Peter": ["1PE", "2PE"], "E:John": ["1JN", "2JN", "3JN"], "E:Jude": ["JUD"], "E:Hebrews": ["HEB"],
    "E:Barnabas": ["BARN"], "E:Hermas": ["HERM"]}
GOSPELS = {"Matthew": "MAT", "Mark": "MRK", "Luke": "LUK", "John": "JHN"}
DOCS = list(tok)                                   # 27 NT books + BARN + HERM
df = collections.Counter()
for d in DOCS:
    for l in set(x[0] for x in tok[d]): df[l] += 1
def lemset(books): return set(x[0] for b in books for x in tok[b])
def ntdf(l): return sum(1 for d in DOCS if d not in ("BARN", "HERM") and l in lemcache[d])
lemcache = {d: set(x[0] for x in tok[d]) for d in DOCS}
RARE = 6                                           # a lemma in at most six of the 27 NT books (Barnabas, Hermas not counted in df)
U = {u: lemset(b) for u, b in UNITS.items()}
G = {g: lemcache[b] for g, b in GOSPELS.items()}

# ---------- I1 lean ----------
I1 = {}
gex = {g: {l for l in G[g] if sum(l in G[h] for h in G) == 1 and 0 < ntdf(l) <= RARE} for g in G}   # Gospel-exclusive rare lemmas
gtot = sum(len(v) for v in gex.values())
for u, S in U.items():
    row = {}
    hits = {g: sorted(S & gex[g]) for g in G}
    n = sum(len(v) for v in hits.values())
    for g in G:
        exp = n * len(gex[g]) / gtot if gtot else 0
        row[g] = {"obs": len(hits[g]), "exp": round(exp, 2), "ratio": round(len(hits[g]) / exp, 2) if exp else None, "lemmas": hits[g][:40]}
    I1[u] = row

# ---------- I2 phrases ----------
FUNC = set(norm(w) for w in "ὁ ἡ τό τοῦ τῆς τῷ τῇ τόν τήν τά τῶν τοῖς ταῖς τούς τάς οἱ αἱ καί δέ γάρ ἐν εἰς ἐκ ἐξ ἀπό πρός ἐπί διά κατά μετά περί ὑπό ὑπέρ παρά οὐ οὐκ οὐχ μή ὅτι ἵνα ὡς ἀλλά ἀλλ αὐτοῦ αὐτῷ αὐτόν αὐτῶν αὐτοῖς αὐτούς αὐτός ὑμῶν ὑμῖν ὑμᾶς ἡμῶν ἡμῖν ἡμᾶς μου μοι με σου σοι σε τις τι ἐστιν εἰμί ἦν εἰ ἄν".split())
def grams(seq, n=3):
    s = set()
    for i in range(len(seq) - n + 1):
        g = tuple(seq[i:i + n])
        if sum(w not in FUNC for w in g) >= 2: s.add(g)
    return s
lxx = set()
for p in (ALEX / "lxx-swete/text").glob("*.txt"):
    words = [norm(w) for w in re.sub(r"\S+ \d+:\d+\t", " ", p.read_text(encoding="utf-8")).split()]
    lxx |= grams([w for w in words if w])
def ugrams(books): return set().union(*(grams([x[1] for x in tok[b]]) for b in books))
TGT = dict(GOSPELS, Revelation="REV", Acts="ACT")
TG = {t: grams([x[1] for x in tok[b]]) for t, b in TGT.items()}
I2 = {}
for u, books in UNITS.items():
    ug = ugrams(books)
    I2[u] = {t: {"n": len(ug & TG[t]), "not_lxx": sorted(" ".join(g) for g in (ug & TG[t]) - lxx)[:60],
                 "n_not_lxx": len((ug & TG[t]) - lxx)} for t in TGT}

# ---------- I3 mirror ----------
west = [u for u in UNITS if u.startswith("W")]; east = [u for u in UNITS if u.startswith("E")]
letter_units = west + east
I3 = []
rare_in = {u: {l for l in U[u] if 0 < ntdf(l) <= RARE or (l.startswith("*"))} for u in letter_units}
for w in west:
    for e in east:
        shared = rare_in[w] & rare_in[e]
        excl = sorted(l for l in shared if sum(l in rare_in[o] for o in letter_units) == 2)
        exp = len(rare_in[w]) * len(rare_in[e]) / max(1, len(set().union(*rare_in.values())))
        ph = sorted(" ".join(g) for g in (ugrams(UNITS[w]) & ugrams(UNITS[e])) - lxx)
        I3.append({"west": w, "east": e, "shared_rare": len(shared), "exp": round(exp, 2), "ratio": round(len(shared) / exp, 2) if exp else None,
                   "exclusive": excl, "phrases_not_lxx": ph[:40], "n_phrases_not_lxx": len(ph)})

# ---------- I4 churches ----------
CH = [("Ephesus", "2:1", "2:7"), ("Smyrna", "2:8", "2:11"), ("Pergamum", "2:12", "2:17"), ("Thyatira", "2:18", "2:29"),
      ("Sardis", "3:1", "3:6"), ("Philadelphia", "3:7", "3:13"), ("Laodicea", "3:14", "3:22")]
def vkey(r): c, v = r.split()[1].split(":"); return (int(c), int(v))
church = {}
for name, a, b in CH:
    lo, hi = tuple(map(int, a.split(":"))), tuple(map(int, b.split(":")))
    church[name] = {x[0] for x in tok["REV"] if lo <= vkey(x[2]) <= hi}
chrare = {c: {l for l in s if 0 < ntdf(l) <= RARE} for c, s in church.items()}
I4 = {}
allch = set().union(*chrare.values())
for u in letter_units:
    ur = {l for l in U[u] if 0 < ntdf(l) <= RARE}
    row = {}
    tot = sum(len(ur & chrare[c]) for c in chrare)
    for c in chrare:
        exp = tot * len(chrare[c]) / sum(len(v) for v in chrare.values())
        row[c] = {"obs": len(ur & chrare[c]), "exp": round(exp, 2), "ratio": round(len(ur & chrare[c]) / exp, 2) if exp else None,
                  "lemmas": sorted(ur & chrare[c])}
    I4[u] = row

json.dump({"I1": I1, "I2": I2, "I3": I3, "I4": I4, "rare_df_max": RARE}, open(H / "results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---------- report ----------
L = ["# Exploratory instruments for custody §5.19 — results", "", "Not sealed, not tests. Generated by explore.py; read with its docstring. Ratios are observed over expected; the lemmas are the evidence and are to be read.", ""]
L += ["## I1. Lean to a Gospel (rare lemmas shared with exactly one Gospel)", "", "| unit | Matthew | Mark | Luke | John | top |", "|---|---|---|---|---|---|"]
for u, row in I1.items():
    cells = [f"{row[g]['obs']} ({row[g]['ratio']})" for g in G]
    top = max(G, key=lambda g: (row[g]["ratio"] or 0))
    L.append(f"| {u} | " + " | ".join(cells) + f" | {top} |")
L += ["", "Lemmas behind each cell are in results.json (I1)."]
L += ["", "## I2. Shared three-word strings not in the LXX", "", "| unit | Matthew | Mark | Luke | John | Revelation | Acts |", "|---|---|---|---|---|---|---|"]
for u, row in I2.items():
    L.append(f"| {u} | " + " | ".join(str(row[t]["n_not_lxx"]) for t in TGT) + " |")
L += ["", "## I3. Mirrors, west against east (rare lemmas shared; exclusive to the pair; phrases not in the LXX)", "",
      "| west | east | shared rare (ratio) | exclusive to the pair | phrases not in LXX |", "|---|---|---|---|---|"]
for r in sorted(I3, key=lambda r: -(r["ratio"] or 0)):
    L.append(f"| {r['west']} | {r['east']} | {r['shared_rare']} ({r['ratio']}) | {', '.join(r['exclusive'][:8])} | {r['n_phrases_not_lxx']} |")
L += ["", "## I4. Each unit against the seven churches (rare lemmas shared; ratio)", "",
      "| unit | " + " | ".join(c for c, _, _ in CH) + " | top |", "|---|" + "---|" * (len(CH) + 1)]
for u, row in I4.items():
    top = max(row, key=lambda c: (row[c]["ratio"] or 0, row[c]["obs"]))
    L.append(f"| {u} | " + " | ".join(f"{row[c]['obs']} ({row[c]['ratio']})" for c, _, _ in CH) + f" | {top} |")
(H / "RESULTS.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("done")
