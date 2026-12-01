#!/usr/bin/env python3
"""An account of Thomas from extant sources (DESIGN-COMPOSITION.sealed.md, sha256 55f89a12…). Output: composition.json."""
import re, json, hashlib, pathlib, unicodedata, glob
H = pathlib.Path(__file__).resolve().parent
D = H / "DESIGN-COMPOSITION.sealed.md"; raw = D.read_bytes()
assert hashlib.sha256(raw).hexdigest().startswith("55f89a120f39c05d")
ns = {}; exec(raw.decode("utf-8").split("```python")[1].split("```")[0], ns); LEDGER = ns["LEDGER"]
C = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
def ng(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return s.replace("ς", "σ").replace("ϑ", "θ")
def nh(s):
    s = unicodedata.normalize("NFD", s); s = "".join(c for c in s if not unicodedata.combining(c))
    return s.replace("׳", "").replace("־", " ").replace("׃", " ")
U = {}; ORDER = {}
def load(paths, f, book_prefix=False):
    for p in paths:
        for i, line in enumerate(open(p, encoding="utf-8")):
            if "\t" not in line: continue
            r, t = line.rstrip("\n").split("\t", 1); U[r] = U.get(r, "") + " " + f(t)
            if book_prefix: ORDER.setdefault(r, len(ORDER))
load(sorted(glob.glob(str(C / "gnt-nestle1904/text/*.txt"))), ng, True)
load(sorted(glob.glob(str(C / "lxx-swete/text/*.txt"))), ng)
load(sorted(glob.glob(str(C / "philo/text/*.txt"))), ng)
load(sorted(glob.glob(str(C / "plato/text/*.txt"))), ng)
load([C / "hebrew-wlc/text/Eccl.txt"], nh)
load([C / "dss/text/nonbiblical.txt"], nh)

rows = []
for unit, gist, cls, refs, keys in LEDGER:
    found = [r for r in refs if r in U]; t = " ".join(U[r] for r in found)
    kk = [nh(k) if re.search("[֐-׿]", k) else ng(k) for k in keys]
    miss_keys = [k for k in kk if not re.search(k, t)]
    rows.append({"unit": unit, "gist": gist, "class": cls, "refs": refs, "refs_missing": [r for r in refs if r not in U],
                 "keys_missing": miss_keys, "held": bool(found) and not miss_keys and len(found) == len(refs)})
R_UNITS = ["0", "2", "3", "4", "8", "21", "24", "63", "65", "96", "10", "11", "13", "16", "18", "19", "23", "28", "32", "37", "51", "52",
           "56", "80", "60", "61", "62", "64", "75", "76", "77", "83", "84", "88", "93", "98", "104", "108", "111", "114"]
for u in R_UNITS: rows.append({"unit": u, "gist": "2BK row", "class": "R", "refs": [], "held": True, "from": "bm.py, 27 Nov"})
units = [str(i) for i in range(0, 115)]
by = {u: {} for u in units}
for r in rows:
    if r["held"]: by[r["unit"]].setdefault(r["class"], []).append(r["gist"])
covered = [u for u in units if by[u]]; residue = [u for u in units if not by[u]]
S_units = [u for u in units if "S" in by[u]]; nonS = [u for u in units if "S" not in by[u]]
nonS_cov = [u for u in nonS if by[u]]
p_only = [u for u in units if set(by[u]) == {"P"}]

def rho(xs, ys):
    def rank(v):
        s = sorted(range(len(v)), key=lambda i: v[i]); r = [0] * len(v); i = 0
        while i < len(s):
            j = i
            while j + 1 < len(s) and v[s[j + 1]] == v[s[i]]: j += 1
            for k in range(i, j + 1): r[s[k]] = (i + j) / 2 + 1
            i = j + 1
        return r
    a, b = rank(xs), rank(ys); ma, mb = sum(a) / len(a), sum(b) / len(b)
    return sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (sum((x - ma) ** 2 for x in a) * sum((y - mb) ** 2 for y in b)) ** 0.5
order = {}
for book in ("Matt", "Luke", "Mark"):
    pts = []
    for u in units:
        refs = [ref for r in rows if r["unit"] == u and r["class"] == "S" and r["held"] for ref in r["refs"] if ref.startswith(book + " ")]
        if refs: pts.append((int(u), min(ORDER[ref] for ref in refs)))
    order[book] = {"n": len(pts), "rho": round(rho([a for a, _ in pts], [b for _, b in pts]), 3) if len(pts) > 2 else None}
cls_count = {c: len([u for u in units if c in by[u]]) for c in "SJERLPKD"}
out = {"design_sha256": hashlib.sha256(raw).hexdigest(), "rows": rows, "by_unit": by, "class_units": cls_count,
       "C1": {"sealed": ">= 100 of 115", "n": len(covered), "held": len(covered) >= 100},
       "C2": {"sealed": "residue <= 15", "residue": residue, "held": len(residue) <= 15},
       "C3": {"sealed": ">= 55 with S", "n": len(S_units), "held": len(S_units) >= 55},
       "C4": {"sealed": ">= 80% of non-S covered", "n": len(nonS_cov), "of": len(nonS), "held": len(nonS_cov) >= 0.8 * len(nonS)},
       "C5": {"sealed": "rho < 0.3 for Matthew and Luke", "order": order,
              "held": all(order[b]["rho"] is not None and abs(order[b]["rho"]) < 0.3 for b in ("Matt", "Luke"))},
       "C6": {"sealed": "P only <= 5", "p_only": p_only, "held": len(p_only) <= 5}}
json.dump(out, open(H / "composition.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for k in ("C1", "C2", "C3", "C4", "C5", "C6"): print(k, out[k])
print(cls_count)
print("FAILED rows:"); [print(" ", r["unit"], r["class"], r["gist"][:40], r["refs_missing"], r["keys_missing"]) for r in rows if not r["held"]]
