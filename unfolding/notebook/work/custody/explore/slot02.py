"""SLOT-02 — do the seven letters cohere by part once the formula is removed? Sealed before the run (custody 5.19ax;
queue 33(a)).

Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 16:31: "lets do that...".

WHAT IS TESTED: MAP-CAL-01's exploration (5.19aw, unsealed) found the 47 letter verses classify by part (title, promise,
body) at 0.766 against a shuffled 0.326, and warned that the formula (Τάδε λέγει; ὁ νικῶν; the refrain) may carry it.
FORMULA REMOVED, on the query side only (the letter verses), fixed here by lemma:
    λέγω, γράφω, ἄγγελος, ἐκκλησία, οἶδα, ἔργον, νικάω, οὖς, ἀκούω, πνεῦμα, ἔχω, δίδωμι
INSTRUMENT otherwise unchanged (SENSE, Louw–Nida entries; content classes; proper nouns excluded; idf over all NT verses;
top 20 Revelation verses outside 2:1–3:22).
PARTS, fixed: title = 2:1, 2:8, 2:12, 2:18, 3:1, 3:7, 3:14; promise = 2:7, 2:10, 2:11, 2:17, 2:26, 2:27, 2:28, 3:5, 3:12,
3:21; body = the rest; the four refrains standing alone excluded (2:29, 3:6, 3:13, 3:22).
PROCEDURE: as MAP-CAL-01 at VERSE grain: each part's map the hits of its verses; leave-one-out; a verse assigned to the
nearest map by summed share (ties a miss). Accuracy against 1,000 label shuffles (seeds 0..999).
PASS: accuracy above the null's 95th percentile. Reported: accuracy per part.
"""
import csv, json, math, pathlib, collections, random, hashlib
ALEX = pathlib.Path("/home/claude/repos/alexanarch/data/corpora"); H = pathlib.Path(__file__).resolve().parent
csv.field_size_limit(10**8)
FORM = {"λέγω", "γράφω", "ἄγγελος", "ἐκκλησία", "οἶδα", "ἔργον", "νικάω", "οὖς", "ἀκούω", "πνεῦμα", "ἔχω", "δίδωμι"}
key = lambda cv: tuple(map(int, cv.split(":")))
inletters = lambda cv: (2, 1) <= key(cv) <= (3, 22)
V = collections.defaultdict(set); Q = collections.defaultdict(set)
with open(ALEX / "macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv", encoding="utf-8") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["class"] not in ("noun", "verb", "adj", "adv") or r["type"] == "proper": continue
        bk, cv = r["ref"].split("!")[0].split()
        for d in r["ln"].split():
            V[(bk, cv)].add(d)
            if bk == "REV" and inletters(cv) and r["lemma"] not in FORM: Q[cv].add(d)
NV = len(V); df = collections.Counter(x for s in V.values() for x in s); idf = {x: math.log(NV / n) for x, n in df.items()}
REV = sorted([k[1] for k in V if k[0] == "REV"], key=key)
OUT = [cv for cv in REV if not inletters(cv)]
def top(cv):
    s = {o: sum(idf[x] for x in Q[cv] & V[("REV", o)]) for o in OUT}
    return sorted(OUT, key=lambda o: (-s[o], key(o)))[:20]
TITLE = {"2:1", "2:8", "2:12", "2:18", "3:1", "3:7", "3:14"}
PROM = {"2:7", "2:10", "2:11", "2:17", "2:26", "2:27", "2:28", "3:5", "3:12", "3:21"}
REFR = {"2:29", "3:6", "3:13", "3:22"}
items = [cv for cv in REV if inletters(cv) and cv not in REFR]
part = lambda cv: "title" if cv in TITLE else ("promise" if cv in PROM else "body")
HITS = {cv: top(cv) for cv in items}
cls = ["title", "promise", "body"]
def run(labels):
    maps = {c: collections.Counter() for c in cls}
    for cv, c in zip(items, labels):
        for o in HITS[cv]: maps[c][o] += 1
    ok = collections.Counter(); n = collections.Counter()
    for cv, c in zip(items, labels):
        own = maps[c].copy()
        for o in HITS[cv]: own[o] -= 1
        sc = {}
        for d in cls:
            M = own if d == c else maps[d]; t = sum(M.values())
            sc[d] = sum(M[o] for o in HITS[cv]) / t if t else 0.0
        b = max(sc.values()); w = [d for d in cls if sc[d] == b]
        n[c] += 1; ok[c] += (w == [c])
    return sum(ok.values()) / len(items), {c: f"{ok[c]}/{n[c]}" for c in cls}
labels = [part(cv) for cv in items]
acc, per = run(labels); null = []
for seed in range(1000):
    lab = labels[:]; random.Random(seed).shuffle(lab); null.append(run(lab)[0])
null.sort(); q95 = null[949]
out = {"sha256_of_this_file": hashlib.sha256(open(__file__, "rb").read()).hexdigest(), "accuracy": round(acc, 3), "per_part": per,
       "null_mean": round(sum(null) / len(null), 3), "null_q95": round(q95, 3), "p": round(sum(1 for x in null if x >= acc) / len(null), 4),
       "PASS": acc > q95}
json.dump(out, open(H / "slot02-results.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(out, ensure_ascii=False))
