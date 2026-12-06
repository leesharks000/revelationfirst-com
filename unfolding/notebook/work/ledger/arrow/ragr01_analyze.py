"""RA-GR-01 analysis, as fixed in SEAL-RA-GR-01.md."""
import hashlib, json, random, itertools, statistics as st
from collections import defaultdict
from math import comb
from pathlib import Path

HERE = Path(__file__).parent
assert hashlib.sha256((HERE / "SEAL-RA-GR-01.md").read_bytes()).hexdigest() == "8072dc54dce6ec6433659b3e6eae4c7d71d1b21b68cea501daad2803b2ea5ec1"
P = json.loads((HERE / "ragr01-pools.json").read_text())
B = json.loads((HERE / "ragr01-blocks.json").read_text())
M = P["M"]

def adj(a, b):
    a, b = set(a), set(b)
    if not a or not b: return None
    e = len(a) * len(b) / M; den = min(len(a), len(b)) - e
    return (len(a & b) - e) / den if den > 0 else None

def jadj(a, b):
    a, b = set(a), set(b)
    if not a or not b: return None
    na, nb = len(a), len(b)
    ej = sum(comb(nb, x) * comb(M - nb, na - x) / comb(M, na) * x / (na + nb - x) for x in range(0, min(na, nb) + 1))
    j = len(a & b) / len(a | b)
    return (j - ej) / (1 - ej) if ej < 1 else None

def boot(xs, n=10000, seed=7):
    r = random.Random(seed); m = sorted(st.mean(r.choice(xs) for _ in xs) for _ in range(n))
    return round(m[int(.05 * n)], 4), round(m[int(.95 * n)], 4)

def mean(v): v = [x for x in v if x is not None]; return st.mean(v) if v else None

def main():
    Q = {(x["arm"], x["q"]): x for x in P["queries"]}
    reads, missing = defaultdict(list), []
    for blk, items in B.items():
        for mdl in ("opus", "sonnet", "haiku"):
            f = HERE / "gr-answers" / f"{blk}-{mdl}.json"
            if not f.exists(): missing.append(f"{blk}-{mdl}"); continue
            ans = {x["qid"]: x for x in json.loads(f.read_text())["items"]}
            for it in items:
                a = ans.get(it["qid"], {})
                ch = [int(c) for c in a.get("choices", []) if str(c).isdigit() and 1 <= int(c) <= M][:3]
                reads[(it["arm"], it["q"])].append((mdl, ch, a.get("confidence")))
    rows = []
    for k, x in Q.items():
        rs = reads[k]; g = set(x["gold"])
        prs = list(itertools.combinations(rs, 2))
        rows.append({"arm": k[0], "q": k[1], "n_gold": len(x["gold"]), "n_mapped": x["n_mapped"], "n_readers": len(rs),
                     "agree": mean([adj(a[1], b[1]) for a, b in prs]), "jagree": mean([jadj(a[1], b[1]) for a, b in prs]),
                     "hit1": mean([1 if r[1][:1] and r[1][0] in g else 0 for r in rs]),
                     "hit3": mean([1 if g & set(r[1]) else 0 for r in rs]),
                     "recall3": mean([len(g & set(r[1])) / min(3, len(g)) for r in rs]),
                     "abstain": mean([0 if r[1] else 1 for r in rs]),
                     "conf": mean([r[2] for r in rs if isinstance(r[2], (int, float))]),
                     "choices": {r[0]: r[1] for r in rs}, "gold": sorted(g)})
    res = {"missing_readers": missing, "by_arm": {}, "delta": {}, "strata": {}, "per_model": {}}
    for m in ("agree", "jagree", "hit1", "hit3", "recall3", "abstain", "conf"):
        A = [r[m] for r in rows if r["arm"] == "A" and r[m] is not None]
        Bv = [r[m] for r in rows if r["arm"] == "B" and r[m] is not None]
        res["by_arm"][m] = {"A": round(st.mean(A), 4), "B": round(st.mean(Bv), 4), "nA": len(A), "nB": len(Bv)}
        # bootstrap of the difference of means, resampling queries within arm
        r = random.Random(7); ds = sorted(st.mean(r.choice(A) for _ in A) - st.mean(r.choice(Bv) for _ in Bv) for _ in range(10000))
        res["delta"][m] = {"d": round(st.mean(A) - st.mean(Bv), 4), "ci90": (round(ds[500], 4), round(ds[9500], 4))}
    def stratum(n): return "4+" if n >= 4 else str(n)
    for m in ("agree", "jagree", "hit3"):
        per = {}
        for s in ("1", "2", "3", "4+"):
            A = [r[m] for r in rows if r["arm"] == "A" and stratum(r["n_gold"]) == s and r[m] is not None]
            Bv = [r[m] for r in rows if r["arm"] == "B" and stratum(r["n_gold"]) == s and r[m] is not None]
            per[s] = {"A": round(st.mean(A), 4) if A else None, "B": round(st.mean(Bv), 4) if Bv else None, "nA": len(A), "nB": len(Bv)}
        ok = [s for s in per if per[s]["A"] is not None and per[s]["B"] is not None]
        std = st.mean(per[s]["A"] - per[s]["B"] for s in ok)
        # bootstrap the standardized delta
        r = random.Random(7); bs = []
        for _ in range(5000):
            v = []
            for s in ok:
                A = [x[m] for x in rows if x["arm"] == "A" and stratum(x["n_gold"]) == s and x[m] is not None]
                Bv = [x[m] for x in rows if x["arm"] == "B" and stratum(x["n_gold"]) == s and x[m] is not None]
                v.append(st.mean(r.choice(A) for _ in A) - st.mean(r.choice(Bv) for _ in Bv))
            bs.append(st.mean(v))
        bs.sort()
        res["strata"][m] = {"per": per, "standardized_delta": round(std, 4), "ci90": (round(bs[250], 4), round(bs[4750], 4))}
    for mdl in ("opus", "sonnet", "haiku"):
        d = {}
        for arm in "AB":
            hs = [1 if set(c) & set(r["gold"]) else 0 for r in rows if r["arm"] == arm for k2, c in r["choices"].items() if k2 == mdl]
            d[arm] = round(st.mean(hs), 3) if hs else None
        res["per_model"][mdl] = d
    res["rows"] = rows
    (HERE / "ragr01.json").write_text(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))

if __name__ == "__main__":
    main()
