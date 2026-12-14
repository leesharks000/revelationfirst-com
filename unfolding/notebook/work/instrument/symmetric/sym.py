import sys, re, json, math, unicodedata, pathlib, collections
C = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
def toks(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower().replace("ς", "σ")
    return [w[:5] for w in re.findall(r"[α-ω]+", s) if len(w) >= 4]
def verses(p):
    for l in p.read_text(encoding="utf-8", errors="ignore").splitlines():
        if "\t" in l:
            ref, t = l.split("\t", 1); yield ref, set(toks(t))
NT = {p.stem: list(verses(p)) for p in sorted((C / "gnt-nestle1904/text").glob("*.txt"))}
N = sum(len(v) for v in NT.values()); df = collections.Counter(s for b in NT.values() for _, ss in b for s in ss)
rare = {s for s, c in df.items() if c <= 40}; w = lambda s: math.log(N / df[s])
LX = collections.defaultdict(set); i = 0
for p in (C / "lxx-swete/text").glob("*.txt"):
    for ref, ss in verses(p):
        i += 1
        for s in ss & rare: LX[s].add(i)
def lxx(sh):
    sets = [LX[s] for s in sh]
    return all(sets) and bool(set.intersection(*sets))
inv = collections.defaultdict(list)
for b, vs in NT.items():
    for ref, ss in vs:
        for s in ss & rare: inv[s].append((b, ref))
pair = collections.Counter(); pairS = collections.Counter()
for b, vs in NT.items():
    for ref, ss in vs:
        cand = collections.defaultdict(set)
        for s in ss & rare:
            for b2, r2 in inv[s]:
                if b2 > b: cand[(b2, r2)].add(s)
        for (b2, r2), sh in cand.items():
            if len(sh) >= 2:
                pair[(b, b2)] += 1
                if sum(w(s) for s in sh) >= 14 and not lxx(sh): pairS[(b, b2)] += 1
json.dump({"verses": {b: len(v) for b, v in NT.items()}, "all": {f"{a}|{b}": n for (a, b), n in pair.items()}, "strong": {f"{a}|{b}": n for (a, b), n in pairS.items()}}, open("/tmp/sym/sym.json", "w"))
print("books", len(NT), list(NT)[:30])
