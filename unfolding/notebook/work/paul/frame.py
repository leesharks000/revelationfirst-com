#!/usr/bin/env python3
"""The frame test across the nine letters (DESIGN-FRAME.sealed.md, P28). Output: frame.json."""
import sys, json, hashlib, pathlib, re, unicodedata
H = pathlib.Path(__file__).resolve().parent
SEAL = hashlib.sha256((H / "DESIGN-FRAME.sealed.md").read_bytes()).hexdigest()
assert SEAL.startswith("cd585ac275b61614"), SEAL
sys.path.insert(0, str(H.parent)); import paths
T = pathlib.Path(paths.CORPORA) / "gnt-nestle1904" / "text"
def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    s = s.replace("ς", "σ").replace("’", " ").replace("'", " "); return " ".join(re.sub(r"[^\w\s]", " ", s).split())
def verses(b): return [l.split("\t", 1) for l in (T / f"{b}.txt").read_text(encoding="utf-8").splitlines() if "\t" in l]
def W(s): return " " + norm(s).replace("σ", "σ") + " "
def has_word(w, x): return re.search(r"(?:^| )" + re.escape(norm(w)), x) is not None
def has_run(r, x): return (" " + norm(r) + " ") in x or (" " + norm(r)) in x
OPEN = [("O1", "w", "χαρις"), ("O2", "w", "ειρηνη"), ("O3", "r", "χαρις υμιν και ειρηνη απο"), ("O4", "w", "εκκλησι"),
        ("O5", "r", "ιησου χριστου"), ("O6", "w", "αμαρτι"), ("O7", "w", "αγαπ"), ("O8", "w", "δοξα"),
        ("O9", "r", "αιωνας των αιωνων"), ("O10", "w", "αμην")]
def C2(x):
    t = x.split(); return any(t[i].startswith("κυριου") and "ιησου" in [u[:5] for u in t[i + 1:i + 4]] for i in range(len(t)))
def score(b):
    V = verses(b); o = " " + " ".join(norm(t) for _, t in V[:7]) + " "; c = " " + " ".join(norm(t) for _, t in V[-8:]) + " "
    E = {}
    for k, kind, s in OPEN: E[k] = has_word(s, o) if kind == "w" else has_run(s, o)
    E["C1"] = has_run("η χαρις", c); E["C2"] = C2(c); E["C3"] = has_word("μετα", c) or has_word("μεθ", c); E["C4"] = has_word("παντων", c)
    return {"open_refs": [V[0][0], V[min(6, len(V) - 1)][0]], "close_refs": [V[-8][0] if len(V) >= 8 else V[0][0], V[-1][0]],
            "elements": E, "open_score": sum(E[k] for k, _, _ in OPEN), "frame_score": sum(E.values())}
NINE = ["Rom", "1Cor", "2Cor", "Gal", "Eph", "Phil", "Col", "1Thess", "2Thess"]
CTRL = ["Heb", "Jas", "1Pet", "2Pet", "1John", "2John", "3John", "Jude", "Acts"]
REST = ["1Tim", "2Tim", "Titus", "Phlm"]
OUT = {"seal": SEAL, "books": {b: score(b) for b in NINE + CTRL + REST}}
# Revelation itself, on its own frame (sanity: opening window 1:4-6 via the first seven verses)
OUT["books"]["Rev"] = score("Rev")
S = OUT["books"]; F = {}
F["T1"] = sum(S[b]["elements"]["O3"] for b in NINE) >= 8 and not any(S[b]["elements"]["O3"] for b in CTRL)
c12 = lambda b: S[b]["elements"]["C1"] and S[b]["elements"]["C3"]
F["T2"] = all(c12(b) for b in NINE) and [b for b in CTRL if c12(b)] == ["Heb"]
F["T3"] = min(S[b]["frame_score"] for b in NINE) > max(S[b]["frame_score"] for b in CTRL)
g = S["Gal"]["open_score"]; F["T4"] = all(g > S[b]["open_score"] for b in NINE if b != "Gal")
dox = lambda b: S[b]["elements"]["O9"] and S[b]["elements"]["O10"]
F["T5"] = dox("Gal") and not any(dox(b) for b in NINE + CTRL if b != "Gal")
OUT["forecasts"] = F
for b in NINE + CTRL + REST + ["Rev"]:
    e = S[b]["elements"]; print(f"{b:7} open {S[b]['open_score']:2} frame {S[b]['frame_score']:2}  " + " ".join(k for k, v in e.items() if v))
print(F)
(H / "frame.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1), encoding="utf-8")
