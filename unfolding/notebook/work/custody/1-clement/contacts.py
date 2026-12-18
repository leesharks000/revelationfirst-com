#!/usr/bin/env python3
"""1 Clement (Lake 1912, as seated) against Revelation (Nestle 1904, as seated): shared stem n-grams (n=2..5), each
checked for presence in the LXX (Swete, as seated) and the rest of the NT (Nestle 1904). Output contacts.json + contacts.txt.
Stems: accents stripped, lower case, final sigma normalised, first 5 letters; stop-words dropped."""
import re, json, unicodedata, pathlib, collections
A = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
def norm(w):
    w = unicodedata.normalize("NFD", w.lower()); w = "".join(c for c in w if not unicodedata.combining(c)); return w.replace("ς", "σ")
STOP = set(norm(x) for x in "ὁ ἡ τό τοῦ τῆς τῷ τῇ τόν τήν οἱ αἱ τά τῶν τοῖς ταῖς τούς τάς καί δέ γάρ ἐν εἰς ἐκ ἐξ ἀπό ἐπί πρός διά κατά μετά παρά περί ὑπό ὑπέρ ὡς οὐ οὐκ οὐχ μή ἵνα ὅτι εἰ ἐάν ἄν τε οὖν ἀλλά ἀλλ αὐτός αὐτοῦ αὐτῷ αὐτόν αὐτῶν αὐτοῖς αὐτούς αὐτῆς αὐτήν ἡμεῖς ἡμῶν ἡμῖν ἡμᾶς ὑμεῖς ὑμῶν ὑμῖν ὑμᾶς μου μοι με σου σοι σε ἐγώ σύ οὗτος τοῦτο ταῦτα τούτου τούτων ὅς ἥ ὅ οὗ ᾧ ὅν ἥν ὧν οἷς ἐστιν ἐστίν εἰσίν ἦν εἶναι καθώς οὕτως ἤ μέν πᾶς πάντα πάντες πάντων πᾶσαν πᾶσι".split())
TOK = re.compile(r"[\u0370-\u03ff\u1f00-\u1fff]+")
def stems(text): return [norm(w)[:5] for w in TOK.findall(text) if norm(w) not in STOP and len(norm(w)) > 1]
def clem_units():
    ch = sec = None; U = []
    for l in (A / "clement-of-rome-greek/text/1-clement.txt").read_text(encoding="utf-8").split("\n"):
        m = re.match(r"=== chapter (\S+) ===", l)
        if m: ch = m.group(1); continue
        m = re.match(r"=== section (\S+) ===", l)
        if m: sec = m.group(1); continue
        if l.strip() and not l.startswith("#"):
            l2 = re.sub(r"\*?[A-Za-z][A-Za-z0-9 ,.;:/()*=|\\'\-]*", " ", l)  # drop Latin-letter apparatus and beta-code notes
            U.append((f"1Clem {ch}.{sec}", l, l2))
    return U
def nt_units():
    U = []
    for f in sorted((A / "gnt-nestle1904/text").glob("*.txt")):
        for l in f.read_text(encoding="utf-8").split("\n"):
            if "\t" in l: r, t = l.split("\t", 1); U.append((r, t))
    return U
def lxx_units():
    U = []
    for f in sorted((A / "lxx-swete/text").glob("*.txt")):
        for l in f.read_text(encoding="utf-8").split("\n"):
            if "\t" in l: r, t = l.split("\t", 1); U.append((r, t))
    return U
def grams(st, n): return {tuple(st[i:i+n]) for i in range(len(st) - n + 1)}
C = clem_units(); NT = nt_units(); LXX = lxx_units()
REV = [(r, t) for r, t in NT if r.startswith("Rev ")]; OTHER = [(r, t) for r, t in NT if not r.startswith("Rev ")]
def index(units, ns=(2, 3, 4, 5)):
    I = collections.defaultdict(set)
    for r, t in units:
        s = stems(t)
        for n in ns:
            for g in grams(s, n): I[g].add(r)
    return I
IR, IO, IL = index(REV), index(OTHER), index(LXX)
# Bigrams are only counted when non-adjacent in Revelation? keep all, rank later.
hits = []
for ref, raw, clean in C:
    s = stems(clean)
    for n in (5, 4, 3, 2):
        for g in grams(s, n):
            if g in IR:
                hits.append({"clem": ref, "n": n, "gram": " ".join(g), "rev": sorted(IR[g]), "nt_other": len(IO.get(g, ())), "lxx": len(IL.get(g, ())),
                             "nt_other_refs": sorted(IO.get(g, ()))[:6], "lxx_refs": sorted(IL.get(g, ()))[:6]})
# keep maximal grams: drop a gram contained in a longer hit at the same clem unit
by = collections.defaultdict(list)
for h in hits: by[h["clem"]].append(h)
keep = []
for ref, hs in by.items():
    hs.sort(key=lambda h: -h["n"])
    for h in hs:
        if any(h["gram"] in k["gram"] and k["n"] > h["n"] and set(h["rev"]) <= set(k["rev"]) | set(h["rev"]) for k in keep if k["clem"] == ref): continue
        keep.append(h)
json.dump({"units_clem": len(C), "units_rev": len(REV), "hits": keep}, open("contacts.json", "w"), ensure_ascii=False, indent=0)
# distinctiveness: Rev-only contacts (absent from LXX and rest of NT) first, then rarer
keep.sort(key=lambda h: (h["lxx"] + h["nt_other"] > 0, -h["n"], h["lxx"] + h["nt_other"]))
with open("contacts.txt", "w", encoding="utf-8") as F:
    for h in keep:
        if h["n"] == 2 and (h["lxx"] + h["nt_other"]) > 3: continue
        F.write(f'{h["clem"]:<14} n{h["n"]} [{h["gram"]}] Rev {",".join(r[4:] for r in h["rev"][:6])} | LXX {h["lxx"]} NT {h["nt_other"]}\n')
print(len(C), len(REV), len(keep))
