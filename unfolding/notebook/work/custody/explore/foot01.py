"""FOOT-CAL-01 — the churches' footprints in the whole of Revelation, calibrated inside Revelation. Sealed before it is run
(custody 5.19au).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:00: "so we now have a tool that can see revelations relations, but not yet one that can see if or how the
broader mapping might transform or fit best with one of the seven"; 16:02, on the three-step plan: "adopted. lets do it".

GIVEN: each church letter draws its speaker's title from the vision of chapter 1 and points its promise to the end of the
book; the letters do not keep their own boundary. A footprint is therefore the set of Revelation verses outside 2:1–3:22
that a church letter draws on.

INSTRUMENT: UNIT-CAL-04/05's, unchanged: SENSE (Louw–Nida entries), MACULA content classes, proper nouns excluded, idf over
all NT verses; for a verse, its top 20 Revelation verses OUTSIDE 2:1–3:22 (365 candidates).
FRAME VERSES (title and promise), fixed here:
    Ephesus 2:1, 2:7 · Smyrna 2:8, 2:10, 2:11 · Pergamum 2:12, 2:17 · Thyatira 2:18, 2:26, 2:27, 2:28 ·
    Sardis 3:1, 3:5 · Philadelphia 3:7, 3:12 · Laodicea 3:14, 3:21
BODY VERSES: the letter's other verses.
FOOTPRINT F_c: the union of the top-20 outside verses of c's frame verses.

C1 (anchors): the title verse's top 20 contains its chapter-1 source, fixed here: Ephesus {1:13, 1:16, 1:20};
    Smyrna {1:17, 1:18}; Pergamum {1:16}; Thyatira {1:14, 1:15}; Sardis {1:4, 1:16, 1:20}; Philadelphia {1:18};
    Laodicea {1:5}. PASS: at least 6 of 7.
C2 (coherence, the calibration that matters): each church's body hits (the top-20 outside verses of each body verse, with
    multiplicity) counted into each footprint; the 7 x 7 table scored by Pearson residual on the contingency expectation;
    a church is recovered when its own footprint ranks first for its body. PASS: at least 5 of 7 recovered; also reported,
    the permutation p of the diagonal sum among all 5,040 assignments.
CALIBRATED: C1 and C2 both pass. Only a calibrated footprint is used to fit the letters (step 3, sealed separately).
"""
import csv, json, math, pathlib, collections, itertools, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)
V = collections.defaultdict(set)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split()
        for d in r["ln"].split(): V[(bk, cv)].add(d)
NV = len(V); df = collections.Counter(x for s in V.values() for x in s); idf = {x: math.log(NV / n) for x, n in df.items()}
key = lambda cv: tuple(map(int, cv.split(":")))
REV = sorted([k[1] for k in V if k[0] == "REV"], key=key)
inside = lambda cv: (2, 1) <= key(cv) <= (3, 22)
OUT = [cv for cv in REV if not inside(cv)]
def top(cv, k=20):
    s = {o: sum(idf[x] for x in V[("REV", cv)] & V[("REV", o)]) for o in OUT}
    return sorted(OUT, key=lambda o: (-s[o], key(o)))[:k]
CH = {"Ephesus": ((2, 1), (2, 7)), "Smyrna": ((2, 8), (2, 11)), "Pergamum": ((2, 12), (2, 17)), "Thyatira": ((2, 18), (2, 29)),
      "Sardis": ((3, 1), (3, 6)), "Philadelphia": ((3, 7), (3, 13)), "Laodicea": ((3, 14), (3, 22))}
FRAME = {"Ephesus": ["2:1", "2:7"], "Smyrna": ["2:8", "2:10", "2:11"], "Pergamum": ["2:12", "2:17"], "Thyatira": ["2:18", "2:26", "2:27", "2:28"],
         "Sardis": ["3:1", "3:5"], "Philadelphia": ["3:7", "3:12"], "Laodicea": ["3:14", "3:21"]}
SRC = {"Ephesus": {"1:13", "1:16", "1:20"}, "Smyrna": {"1:17", "1:18"}, "Pergamum": {"1:16"}, "Thyatira": {"1:14", "1:15"},
       "Sardis": {"1:4", "1:16", "1:20"}, "Philadelphia": {"1:18"}, "Laodicea": {"1:5"}}
names = list(CH)
verses = {c: [cv for cv in REV if lo <= key(cv) <= hi] for c, (lo, hi) in CH.items()}
body = {c: [cv for cv in verses[c] if cv not in FRAME[c]] for c in names}
foot = {c: set().union(*[set(top(v)) for v in FRAME[c]]) for c in names}
c1 = {c: bool(set(top(FRAME[c][0])) & SRC[c]) for c in names}
cnt = {c: [sum(sum(1 for o in top(v) if o in foot[d]) for v in body[c]) for d in names] for c in names}
G = sum(sum(r) for r in cnt.values()); col = [sum(cnt[c][j] for c in names) for j in range(7)]
res = {c: [(cnt[c][j] - sum(cnt[c]) * col[j] / G) / math.sqrt(sum(cnt[c]) * col[j] / G) if col[j] and sum(cnt[c]) else 0.0 for j in range(7)] for c in names}
own_first = {c: max(range(7), key=lambda j: res[c][j]) == names.index(c) for c in names}
diag = sum(res[c][i] for i, c in enumerate(names))
vals = [sum(res[c][p[i]] for i, c in enumerate(names)) for p in itertools.permutations(range(7))]
p = sum(1 for v in vals if v >= diag - 1e-12) / len(vals)
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(),
       "C1": {"anchors": c1, "hits": sum(c1.values()), "PASS": sum(c1.values()) >= 6},
       "C2": {"own_first": own_first, "recovered": sum(own_first.values()), "diag_p": round(p, 4), "PASS": sum(own_first.values()) >= 5,
              "residuals": {c: {d: round(res[c][j], 2) for j, d in enumerate(names)} for c in names},
              "footprint_sizes": {c: len(foot[c]) for c in names}, "footprints": {c: sorted(foot[c], key=key) for c in names}}}
out["CALIBRATED"] = out["C1"]["PASS"] and out["C2"]["PASS"]
json.dump(out, open(H / "foot01-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("C1 anchors", sum(c1.values()), "/7", c1, "PASS" if out["C1"]["PASS"] else "FAIL")
print("C2 own first", sum(own_first.values()), "/7 | diag p", round(p, 4), "PASS" if out["C2"]["PASS"] else "FAIL")
print("body \\ footprint".ljust(14), " ".join(n[:4].rjust(6) for n in names))
for c in names: print(c.ljust(14), " ".join(f"{x:6.2f}" for x in res[c]))
print("CALIBRATED:", out["CALIBRATED"])
