#!/usr/bin/env python3
"""Do the reorderings run in a direction? (DESIGN-DIR.sealed.md, P29). Output: dir.json."""
import sys, json, hashlib, pathlib, random, statistics, re, csv, unicodedata
from collections import defaultdict
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-DIR.sealed.md").read_bytes()).hexdigest(); assert SEAL.startswith("daa46acb9761ac72"), SEAL
sys.path.insert(0, str(H.parent)); import paths
C = pathlib.Path(paths.CORPORA)
PL = json.load(open(H / "ord.json", encoding="utf-8"))["places"]
def verses(b): return [l.split("\t", 1) for l in (C / "gnt-nestle1904/text" / f"{b}.txt").read_text(encoding="utf-8").splitlines() if "\t" in l]
REV = [r.split(" ", 1)[1] for r, _ in verses("Rev")]; GAL = {r.split(" ", 1)[1]: t for r, t in verses("Gal")}
GV = [v for v in GAL if PL[v]["R"]]; assert len(GV) == 139
# morphology
M = defaultdict(list)
with open(C / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        bk, rest = row["ref"].split(" ", 1)
        if bk in ("REV", "GAL") and row["class"] == "verb" and row["mood"] in ("indicative", "subjunctive", "imperative", "optative"):
            M[(bk, rest.split("!")[0])].append((row["tense"], row["mood"], row["person"]))
FUT = lambda t, m, p: t == "future" or m == "imperative"
PAST = lambda t, m, p: m == "indicative" and t in ("aorist", "imperfect", "perfect", "pluperfect")
FIRST = lambda t, m, p: p == "first"; THIRD = lambda t, m, p: p == "third"
def cnt(bk, refs, f): vs = [x for r in refs for x in M[(bk, r)]]; return sum(f(*x) for x in vs), len(vs)
def pooled(sides, f):
    a = b = 0
    for s in sides: x, n = cnt("REV", s, f); a += x; b += n
    return a / b if b else None
N = 10000
def draw_test(vs, f, seed=1):
    sides = [PL[v]["R"] for v in vs]; obs = pooled(sides, f); rnd = random.Random(seed); ge = 0; nul = []
    for _ in range(N):
        d = [rnd.sample(REV, min(len(s), 405)) for s in sides]; x = pooled(d, f); nul.append(x); ge += x >= obs
    return {"verses": len(vs), "obs": round(obs, 4), "null_mean": round(statistics.mean(nul), 4), "p": round(ge / N, 4)}
OUT = {"seal": SEAL}
OUT["D1"] = draw_test(GV, FUT)
NARR = [v for v in GV if (int(v.split(":")[0]), int(v.split(":")[1])) >= (1, 12) and (int(v.split(":")[0]), int(v.split(":")[1])) <= (2, 14)]
OUT["D2"] = draw_test(NARR, FUT)
OUT["D4"] = draw_test(GV, THIRD)
def share(bk, refs, f): x, n = cnt(bk, refs, f); return x / n if n else None
def rank(xs):
    o = sorted(range(len(xs)), key=lambda i: xs[i]); r = [0] * len(xs); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and xs[o[j + 1]] == xs[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r
def spear(a, b):
    ra, rb = rank(a), rank(b); ma, mb = statistics.mean(ra), statistics.mean(rb)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb)); den = (sum((x - ma) ** 2 for x in ra) * sum((y - mb) ** 2 for y in rb)) ** .5
    return num / den if den else 0
both = [v for v in GV if share("GAL", [v], PAST) is not None and share("REV", PL[v]["R"], FUT) is not None]
ga = [share("GAL", [v], PAST) for v in both]; rs = [PL[v]["R"] for v in both]; rf = [share("REV", s, FUT) for s in rs]
rho = spear(ga, rf); rnd = random.Random(1); ge = 0
for _ in range(N):
    rr = rf[:]; rnd.shuffle(rr); ge += spear(ga, rr) >= rho
OUT["D3"] = {"verses": len(both), "rho": round(rho, 4), "p": round(ge / N, 4)}
# ---------- H
RIX = {r: i for i, r in enumerate(REV)}
def rng(spec):
    out = set()
    for part in spec.split(", "):
        a, b = part.split("–") if "–" in part else (part, part)
        if ":" not in b: b = a.split(":")[0] + ":" + b
        for k in range(RIX[a], RIX[b] + 1): out.add(REV[k])
    return out
HOST = rng("12:3–4, 12:9, 12:13–17, 20:2–3, 20:7–10, 11:7, 13:1–18, 14:9–11, 15:2, 16:2, 16:10, 16:13, 17:3–17, 19:19–21, 20:4, "
           "14:8, 16:19, 17:1–18:24, 11:7–10, 2:6, 2:14–15, 2:20–24, 2:2, 2:9, 3:9, 9:20–21, 19:20, 20:10, 20:14–15, 21:8, 21:27, 22:15")
OTHER = rng("5:6–14, 7:9–17, 14:1–5, 19:7–9, 7:2–8, 21:1–7, 21:9–26, 22:1–5, 22:14, 22:17")
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return " " + " ".join(re.sub(r"[^\w\s]", " ", s.replace("ς", "σ").replace("’", " ")).split()) + " "
def has(v, stems): x = norm(GAL[v]); return any((" " + norm(s).strip()) in x for s in stems)
L = ["νομ", "περιτ", "σαρ", "Ἁγάρ", "Σινᾶ", "στοιχει", "ζυγ", "ψευδαδελφ", "ταρασσ", "ἀναστατ", "βασκαιν", "ἐκκλει", "ἐνεκοπ"]
S = ["πνευμ", "πιστ", "ἐλευθερ", "υἱοθεσ", "ἐπαγγελ", "κληρονομ", "χαρι", "καρπ"]
hasL = {v: has(v, L) for v in GV}; hasS = {v: has(v, S) for v in GV}
def diff(sides, flag, pred):
    a = [pred(v) for v, s in zip(GV, sides) if set(s) & flag]; b = [pred(v) for v, s in zip(GV, sides) if not set(s) & flag]
    return (sum(a) / len(a) if a else 0) - (sum(b) / len(b) if b else 0), len(a), sum(a), len(b), sum(b)
def htest(flag, pred, seed=1):
    sides = [PL[v]["R"] for v in GV]; d0, na, ka, nb, kb = diff(sides, flag, pred); rnd = random.Random(seed); ge = le = 0
    for _ in range(N):
        ss = sides[:]; rnd.shuffle(ss); d = diff(ss, flag, pred)[0]; ge += d >= d0; le += d <= d0
    return {"diff": round(d0, 4), "with": [na, ka], "without": [nb, kb], "p_ge": round(ge / N, 4), "p_le": round(le / N, 4)}
OUT["H1"] = htest(HOST, lambda v: hasL[v]); OUT["H2"] = htest(OTHER, lambda v: hasS[v]); OUT["H3"] = htest(HOST, lambda v: hasS[v] and not hasL[v])
OUT["H_lists"] = {"hostile_verses_read": sorted([v for v in GV if set(PL[v]["R"]) & HOST], key=lambda v: tuple(map(int, v.split(":")))),
                  "L_verses": [v for v in GV if hasL[v]], "S_verses": [v for v in GV if hasS[v]]}
F = {"D1": OUT["D1"]["p"] < 0.05, "D2": OUT["D2"]["p"] < 0.05, "D3": OUT["D3"]["rho"] > 0 and OUT["D3"]["p"] < 0.05, "D4": OUT["D4"]["p"] < 0.05,
     "H1": OUT["H1"]["diff"] > 0 and OUT["H1"]["p_ge"] < 0.05, "H2": OUT["H2"]["diff"] > 0 and OUT["H2"]["p_ge"] < 0.05, "H3": OUT["H3"]["diff"] <= 0}
OUT["forecasts"] = F
for k in ["D1", "D2", "D3", "D4", "H1", "H2", "H3"]: print(k, OUT[k])
print(F)
(H / "dir.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
