#!/usr/bin/env python3
"""Thomas against Revelation: taxonomy and direction (DESIGN-REVDIR.sealed.md, sha256 6d318ea4…). Output: revdir.json."""
import re, json, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-REVDIR.sealed.md").read_bytes()).hexdigest().startswith("6d318ea4a205dda5")
src = (H / "jt.py").read_text(encoding="utf-8").split("out = {")[0]; ns = {"__file__": str(H / "jt.py")}; exec(src, ns)
TH, RE, verses, th_find, G2C = ns["TH"], ns["RE"], ns["verses"], ns["th_find"], ns["G2C"]
LU, MK, MT = verses("Luke"), verses("Mark"), verses("Matt")
REV = " ".join(RE.values()); rev_words = len(REV.split()); th_units = sum(len(l.split()) for l in TH); THf = "".join(TH).replace(" ", "")
out = {"design_sha256": hashlib.sha256((H / "DESIGN-REVDIR.sealed.md").read_bytes()).hexdigest()}
# R1
LEM = {"παραδεισ": "19", "πηγ": "13", "αρχη": "18", "αναπαυσ|αναπαησ|αναπαυ": "2, 51", "πτωμ": "56/80", "μυστηρ": "62", "εικον|ικων": "83/84",
       "μαργαρ": "76, 93", "πολεμ": "16", "προφητ": "52, 88", "αγγελ": "88", "νυμφ": "75, 104", "πολι[σνν]|πολεω": "32", "καρπ": "21"}
cop = lambda stem: "".join(G2C.get(c, c) for c in stem)
r1 = []
for g, rows in LEM.items():
    rc = len(re.findall(r"\b(" + g + ")", REV))
    alts = [a.rstrip("[σνν]") for a in g.split("|")]
    tc = max(THf.count(cop(a.replace("[σνν]", ""))) for a in g.split("|"))
    if g.startswith("εικον"): tc = THf.count("ϩⲓⲕⲱⲛ")
    r1.append({"lemma": g, "rows": rows, "rev": rc, "rev_per_1000": round(1000 * rc / rev_words, 2), "thomas": tc, "thomas_per_1000": round(1000 * tc / th_units, 2)})
hi = sum(x["rev_per_1000"] > x["thomas_per_1000"] for x in r1)
# Correction after the run, kept beside the run: the seat spells ⲡⲁⲣⲁⲇⲓⲥⲟⲥ, which the transliteration of ει missed.
pc = THf.count("ⲡⲁⲣⲁⲇⲓⲥⲟⲥ"); r1c = [dict(x) for x in r1]; r1c[0].update({"thomas": pc, "thomas_per_1000": round(1000 * pc / th_units, 2)})
hic = sum(x["rev_per_1000"] > x["thomas_per_1000"] for x in r1c)
out["R1_corrected"] = {"note": "παράδεισος recounted with the seated spelling ⲡⲁⲣⲁⲇⲓⲥⲟⲥ", "rev_higher": hic, "of": len(r1c), "held": hic >= len(r1c) * 2 / 3}
out["R1"] = {"rows": r1, "rev_higher": hi, "of": len(r1), "sealed": ">= 2/3", "held": hi >= len(r1) * 2 / 3, "rev_words": rev_words, "thomas_units": th_units}
# R2
A = {"3": ['ⲉⲩϣⲁⲛϫⲟⲟⲥ', 'ⲧⲙⲛⲧⲉⲣⲟ'], "18": ['ϫⲟⲟⲥⲉⲣⲟⲛ', 'ϩⲁⲏ', 'g:αρχη'], "37": ['ⲟⲩⲱⲛϩ', 'ϣⲓⲡⲉ'], "51": ['ⲁϣⲛϩⲟⲟⲩ', 'g:αναπαυσ'], "52": ['ϫⲟⲩⲧⲁϥⲧⲉ', 'ⲁⲧⲉⲧⲛⲕⲱ']}
ra = {k: th_find(v)[:4] for k, v in A.items()}
B = {"3:1 ~ Th 11": (['ⲙⲟⲟⲩⲧ', 'ⲟⲛϩ'], ['3:1'], ['ζησ', 'νεκροσ']), "3:17 ~ Th 81": (['ⲣⲙⲙⲁⲟ', 'ⲣⲣⲟ'], ['3:17'], ['πλουσιοσ', 'πεπλουτηκα'])}
rb = {}
for k, (ck, refs, rk) in B.items():
    t = " ".join(RE[r] for r in refs); rb[k] = {"thomas_lines": th_find(ck)[:4], "rev_missing": [x for x in rk if not re.search(x, t)]}
na = sum(bool(v) for v in ra.values()); nb = sum(bool(v["thomas_lines"]) and not v["rev_missing"] for v in rb.values())
out["R2"] = {"a": ra, "a_holding": na, "b": rb, "b_pairing": nb, "sealed": "a >= 4 of 5; b <= 2; a > b", "held": na >= 4 and nb <= 2 and na > nb}
# R3
ROWS = [("0", "1:18"), ("2", "3:21"), ("3", "2:9"), ("4", "1:17"), ("8", "2:7"), ("10", "8:5"), ("16", "6:4"), ("11", "21:1"), ("111", "6:14"), ("13", "21:6"), ("18", "21:6"),
        ("19", "2:7"), ("21", "14:14"), ("23", "5:11"), ("28", "5:6"), ("32", "21:10"), ("37", "3:18"), ("51", "14:13"), ("52", "4:4"), ("56", "11:8"), ("60", "5:6"), ("61", "2:22"),
        ("62", "10:7"), ("64", "19:9"), ("75", "3:20"), ("76", "18:11"), ("77", "1:8"), ("83", "13:14"), ("88", "22:6"), ("93", "22:15"), ("98", "19:18"), ("104", "18:23"), ("108", "3:16"), ("114", "12:5")]
order = {r: i for i, r in enumerate(RE)}
xs = [int(a) for a, _ in ROWS]; ys = [order[b] for _, b in ROWS]
def rank(v):
    s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
    while i < len(s):
        j = i
        while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]: j += 1
        for k in range(i, j + 1): r[s[k]] = (i + j) / 2 + 1
        i = j + 1
    return r
rx, ry = rank(xs), rank(ys); mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
rho = sum((a - mx) * (b - my) for a, b in zip(rx, ry)) / (sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry)) ** 0.5
out["R3"] = {"n": len(ROWS), "rho": round(rho, 3), "sealed": "|rho| < 0.3", "held": abs(rho) < 0.3}
# R4
SYN = {"16": (LU, span := [f"12:{v}" for v in range(51, 54)]), "3": (LU, ["17:20", "17:21"]), "21": (MK, ["4:29"]), "32": (MT, ["5:14"]), "76": (MT, ["13:45", "13:46"])}
C4 = {"16": {"X": ("πολεμ", ['g:πολεμ'], ["12:7", "13:7"]), "Y": ("οικ", ['ϯⲟⲩ', 'ⲏⲉⲓ'])},
      "3": {"X": ("πτωχ", ['ⲙⲛⲧϩⲏⲕⲉ'], ["3:17"]), "Y": ("εντοσ", ['ⲙⲡⲉⲧⲛϩⲟⲩⲛ'])},
      "21": {"X": ("χειρι", ['ϭⲓϫ', 'ⲁⲥϩ'], ["14:14"]), "Y": ("ευθυσ", ['ϭⲉⲡⲏ'])},
      "32": {"X": ("υψηλ", ['ϫⲟⲥⲉ'], ["21:10"]), "Y": ("κρυβ|κρυψ", ['ϩⲱⲡ'])},
      "76": {"X": (None, ['g:φορτι'], ["18:11", "18:12"]), "Y": ("ενα.{0,30}μαργαρ", ['ⲟⲩⲱⲧ', 'g:μαργαρ'])}}
r4 = {}
for row, d in C4.items():
    D, refs = SYN[row]; syn = " ".join(D[r] for r in refs)
    xg, xc, xr = d["X"]; yg, yc = d["Y"]
    x_rev = True if xg is None else bool(re.search(xg, " ".join(RE[r] for r in xr)))
    x_not_syn = True if xg is None else not re.search(xg, syn)
    y_syn = bool(re.search(yg, syn)); y_not_rev = not re.search(yg, REV)
    th = bool(th_find(xc + yc, w=4))
    r4[row] = {"thomas_has_X_and_Y": th, "X_in_rev": x_rev, "X_not_in_syn": x_not_syn, "Y_in_syn": y_syn, "Y_nowhere_in_rev": y_not_rev,
               "X_checkable_as_word": xg is not None, "composite": th and x_rev and x_not_syn and y_syn and y_not_rev}
nc = sum(v["composite"] for v in r4.values())
out["R4"] = {"rows": r4, "composites": nc, "sealed": ">= 4 of 5", "held": nc >= 4}
(H / "revdir.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ("rows",)} for k, v in out.items() if k != "design_sha256"}, ensure_ascii=False, indent=1))
for x in r1: print(x)
for k, v in r4.items(): print(k, v)
