"""RA-CTL-01 analysis, as fixed in SEAL-RA-CTL-01.md."""
import hashlib, json, random, re, statistics as st, sys, os
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
assert hashlib.sha256((HERE / "SEAL-RA-CTL-01.md").read_bytes()).hexdigest() == "e648f71d54e7d29a4d2f51971efe3749afa85bfc5f78eb741291b8fd751bc28d"

def parse_tsv(text, nq):
    rows = {}
    for ln in text.splitlines():
        f = [x.strip() for x in ln.split("\t")]
        if not f or not re.fullmatch(r"Q\d{3}", f[0]) or f[0] in rows: continue
        rows[f[0]] = [c for c in f[1:4] if re.fullmatch(r"C\d{3}", c)]
    return rows

def k2():
    key = json.loads((HERE / "k2-key.json").read_text())
    res = {}
    per_query = {}
    for arm in ("M1-L", "M1-V", "M2-L", "M2-V"):
        files = sorted((HERE / "k2-answers").glob(f"{arm}-*.tsv"))
        qs = sorted(key[arm]["queries"])
        readers = [parse_tsv(f.read_text(), len(qs)) for f in files]
        complete = [len(r) for r in readers]
        m = [[r.get(q, []) for q in qs] for r in readers]
        out = {"readers": [f.stem for f in files], "rows": complete}
        for k in (1, 3):
            def agree(mm):
                v = []
                for i in range(len(qs)):
                    s = c = 0
                    for a in range(len(mm)):
                        for b in range(a + 1, len(mm)):
                            s += len(set(mm[a][i][:k]) & set(mm[b][i][:k])) / k; c += 1
                    v.append(s / c)
                return v
            obs = agree(m)
            r = random.Random(7); nulls = []
            for _ in range(1000):
                sh = []
                for rd in m:
                    x = rd[:]; r.shuffle(x); sh.append(x)
                nulls.append(st.mean(agree(sh)))
            base = st.mean(nulls)
            adjq = [(o - base) / (1 - base) for o in obs]
            out[f"k{k}"] = {"raw": round(st.mean(obs), 4), "null": round(base, 4), "adj": round(st.mean(adjq), 4)}
            per_query[(arm, k)] = adjq
        res[arm] = out
    def boot(fn, k, n=10000):
        r = random.Random(7); vals = []
        arrs = {a: per_query[(a, k)] for a in ("M1-L", "M1-V", "M2-L", "M2-V")}
        for _ in range(n):
            s = {a: st.mean(r.choice(v) for _ in v) for a, v in arrs.items()}
            vals.append(fn(s))
        vals.sort(); return round(vals[int(.05 * n)], 4), round(vals[int(.95 * n)], 4)
    D = lambda s: 0.5 * ((s["M1-V"] - s["M1-L"]) + (s["M2-L"] - s["M2-V"]))
    G = lambda s: 0.5 * ((s["M1-L"] - s["M1-V"]) + (s["M2-L"] - s["M2-V"]))
    for k in (1, 3):
        s = {a: st.mean(per_query[(a, k)]) for a in ("M1-L", "M1-V", "M2-L", "M2-V")}
        res[f"k{k}_derivative_advantage"] = {"D": round(D(s), 4), "ci90": boot(D, k)}
        res[f"k{k}_genre_term"] = {"G": round(G(s), 4), "ci90": boot(G, k)}
        res[f"k{k}_per_pair"] = {"M1 (vision derivative): V-L": round(s["M1-V"] - s["M1-L"], 4),
                                 "M2 (life derivative): L-V": round(s["M2-L"] - s["M2-V"], 4)}
    (HERE / "k2-results.json").write_text(json.dumps(res, indent=1))
    return res

def gr_style(name):
    import ragr01_analyze as A1
    run = HERE / f"{name}-run"; run.mkdir(exist_ok=True)
    link = run / "gr-answers"
    if not link.exists(): os.symlink(HERE / f"{name}-answers", link)
    A1.HERE = run
    A1.P = json.loads((HERE / f"{name}-pools.json").read_text())
    A1.B = json.loads((HERE / f"{name}-blocks.json").read_text())
    A1.M = A1.P["M"]
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): A1.main()
    out = json.loads((run / "ragr01.json").read_text())
    (HERE / f"{name}-results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    link.unlink(); (run / "ragr01.json").unlink(); run.rmdir()
    return {k: out[k] for k in ("missing_readers", "by_arm", "delta", "per_model")} | {"strata_std": {m: (v["standardized_delta"], v["ci90"]) for m, v in out["strata"].items()}}

if __name__ == "__main__":
    which = sys.argv[1:] or ["k2", "k1", "r1"]
    for w in which:
        print(w, json.dumps(k2() if w == "k2" else gr_style(w), indent=1))
