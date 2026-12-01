"""Why nothing passed: how often a shared stem changes its part of speech or tense at all, by set; NAT by kind of row."""
import pathlib as _pl, sys as _sy; _sy.path.insert(0, str(next(p for p in _pl.Path(globals().get("__file__") or _pl.Path.cwd() / "_").resolve().parents if (p / "paths.py").exists()))); from paths import UM as _UM  # where the corpora are: see paths.py
import re, json, collections, sys
import arrow as A
src = open(str(_UM)+"/scripture/x1.py", encoding="utf-8").read()
EXPL = eval(re.search(r"EXPL=(\[.*?\])\n", src, re.S).group(1)); TAC = eval(re.search(r"TAC=(\[.*?\])\n", src, re.S).group(1))
from rev_lxx_sealed import ROWS as RR
L = json.load(open(str(_UM)+"/map/rev-matthew-ledger.json"))["rows"]
sets = {"LXX→Matt explicit": [(A.lxxspan(b, c, v, A.ntspan("Matt", m)), A.ntspan("Matt", m), b, "Matt") for m, b, c, v in EXPL],
        "LXX→Matt tacit": [(A.lxxspan(r[1], r[2], r[3], A.ntspan("Matt", r[0])), A.ntspan("Matt", r[0]), r[1], "Matt") for r in TAC],
        "LXX→Rev": [(A.lxxspan(b, c, v, A.ntspan("Rev", rv)), A.ntspan("Rev", rv), b, "Rev") for rv, b, c, v, _ in RR],
        "Rev→Matt": [(A.ntspan("Rev", r["rev"]), A.ntspan("Matt", r["matt"]), "Rev", "Matt") for r in L]}
out = {}
for name, rows in sets.items():
    rows = [r for r in rows if r[0] and r[1]]; ch = same = tch = tsame = 0; nat = []; shared = []
    for S, T, sb, tb in rows:
        pS = {A.stem(x[0]): x for x in S if A.content(x[0]) and x[1]}; pT = {A.stem(x[0]): x for x in T if A.content(x[0]) and x[1]}
        sh = set(pS) & set(pT); shared.append(len(A.stems_of(S) & A.stems_of(T)))
        for w in sh:
            if pS[w][1] != pT[w][1]: ch += 1
            else: same += 1
            if pS[w][1] == pT[w][1] == "verb":
                if (pS[w][2], pS[w][3]) != (pT[w][2], pT[w][3]): tch += 1
                else: tsame += 1
        f = A.feats(S, T, sb, tb)
        if "NAT" in f: nat.append(f["NAT"])
    out[name] = {"rows": len(rows), "mean_shared_stems": round(sum(shared) / len(shared), 2), "pos_changed": f"{ch} of {ch + same}",
                 "verb_tense_or_mood_changed": f"{tch} of {tch + tsame}", "NAT_true_mean": round(sum(nat) / len(nat), 3)}
    print(name, out[name])
json.dump(out, open("diag.json", "w"), ensure_ascii=False, indent=1)
