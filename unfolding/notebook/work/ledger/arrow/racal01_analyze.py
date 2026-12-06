"""RA-CAL-01 analysis, as fixed in SEAL-RA-CAL-01.md."""
import hashlib, json, random, itertools, statistics as st
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
assert hashlib.sha256((HERE / "SEAL-RA-CAL-01.md").read_bytes()).hexdigest() == "408a971ffb1ce3aeff4ef7f38e264a570575a0af807de3a17d54c7696be02461"
CX = json.loads((HERE / "racal01-complexes.json").read_text())
PK = json.loads((HERE / "racal01-packets.json").read_text())
M = CX["M"]

def adj(a, b):
    a, b = set(a), set(b)
    if not a or not b: return None
    e = len(a) * len(b) / M
    den = min(len(a), len(b)) - e
    return (len(a & b) - e) / den if den > 0 else None

def boot(xs, n=10000, seed=7):
    r = random.Random(seed); m = []
    for _ in range(n): m.append(st.mean(r.choice(xs) for _ in xs))
    m.sort(); return m[int(.05 * n)], m[int(.95 * n)]

def main():
    reads = defaultdict(list)   # (cid, arm) -> [(reader, choices, conf)]
    missing = []
    for key, items in PK.items():
        f = HERE / "answers" / f"{key}.json"
        if not f.exists(): missing.append(key); continue
        ans = {x["qid"]: x for x in json.loads(f.read_text())["items"]}
        for it in items:
            a = ans.get(it["qid"], {"choices": [], "confidence": None})
            ch = [c - 1 for c in a.get("choices", [])][:3]
            reads[(it["cid"], it["arm"])].append((key, ch, a.get("confidence")))
    res = {"missing_readers": missing, "pairs": {}}
    for name, P in CX["pairs"].items():
        rows = []
        for c in P["complexes"]:
            row = {"id": c["id"]}
            for arm in "AB":
                rs = reads[(c["id"], arm)]; g = c[arm]["gold"]
                pairs = [adj(x[1], y[1]) for x, y in itertools.combinations(rs, 2)]
                v = [p for p in pairs if p is not None]
                row[arm] = {"n": len(rs), "agree": st.mean(v) if v else None,
                            "raw_overlap": st.mean(len(set(x[1]) & set(y[1])) for x, y in itertools.combinations(rs, 2)) if len(rs) > 1 else None,
                            "hit1": st.mean(1 if x[1][:1] == [g] else 0 for x in rs) if rs else None,
                            "hit3": st.mean(1 if g in x[1] else 0 for x in rs) if rs else None,
                            "abstain": st.mean(0 if x[1] else 1 for x in rs) if rs else None,
                            "conf": st.mean(x[2] for x in rs if x[2] is not None) if any(x[2] is not None for x in rs) else None,
                            "nchoice": st.mean(len(x[1]) for x in rs) if rs else None,
                            "choices": {x[0].split("-")[-1]: [i + 1 for i in x[1]] for x in rs}, "gold": g + 1}
            rows.append(row)
        out = {"complexes": rows}
        for m in ("agree", "hit1", "hit3", "abstain", "conf", "nchoice", "raw_overlap"):
            d = [r["A"][m] - r["B"][m] for r in rows if r["A"][m] is not None and r["B"][m] is not None]
            out[f"delta_{m}"] = {"mean": st.mean(d) if d else None, "ci90": boot(d) if len(d) > 1 else None, "n": len(d),
                                 "A": st.mean(r["A"][m] for r in rows if r["A"][m] is not None) if d else None,
                                 "B": st.mean(r["B"][m] for r in rows if r["B"][m] is not None) if d else None}
        # per model hit@3 by arm
        pm = defaultdict(lambda: defaultdict(list))
        for r in rows:
            for arm in "AB":
                for mdl, ch in r[arm]["choices"].items(): pm[mdl][arm].append(1 if r[arm]["gold"] in ch else 0)
        out["per_model_hit3"] = {m: {a: round(st.mean(v), 3) for a, v in d.items()} for m, d in pm.items()}
        res["pairs"][name] = out
    (HERE / "racal01.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    for name, o in res["pairs"].items():
        print(name, {k: (round(v["A"], 3) if v["A"] is not None else None, round(v["B"], 3) if v["B"] is not None else None,
                         round(v["mean"], 3) if v["mean"] is not None else None, tuple(round(x, 3) for x in v["ci90"]) if v["ci90"] else None)
                     for k, v in o.items() if k.startswith("delta")})
        print("  per model hit@3", o["per_model_hit3"])
    print("missing", missing)

if __name__ == "__main__":
    main()
