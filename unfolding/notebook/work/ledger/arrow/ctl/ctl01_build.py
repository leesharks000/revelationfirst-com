"""RA-CTL-01 build: K2 (Feist reciprocal), K1 (Josephus whole-protocol), R1 (random Gal-Rev mapping). Sealed by SEAL-RA-CTL-01.md."""
import hashlib, json, random, re, sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent))
SEAL = "e648f71d54e7d29a4d2f51971efe3749afa85bfc5f78eb741291b8fd751bc28d"
assert hashlib.sha256((HERE / "SEAL-RA-CTL-01.md").read_bytes()).hexdigest() == SEAL
import racal01_build as CAL
import ragr01_build as GR
V01 = HERE.parents[2] / "methods-notebook/chatgpt-originals/RECOGNITION-ARROW-02-v0.1"
M = 24

def blocks(p):
    s = p.read_text(); parts = re.split(r'^## Text ([XY])\s*$', s, flags=re.M); out = {}
    for i in range(1, len(parts), 2):
        out[parts[i]] = [b.strip() for b in re.split(r'^### [XY]\d+\s*$', parts[i + 1], flags=re.M)[1:]]
    return out

K2HEAD = """You are an independent reader. Below are two texts, Text 1 and Text 2, each divided into numbered blocks whose IDs have been randomly assigned (the numbering means nothing and the blocks are shown in random order). The two texts have a compositional relationship; which was prior is not stated and is not asked.
For EVERY block of Text 1 (the queries, Q-numbers): identify up to 3 blocks of Text 2 (C-numbers) most tightly related to it by a literary operation, ranked best first, or ABSTAIN.
Response format: one TSV row per query, fields: query_id, first_candidate_or_ABSTAIN, second_candidate_or_dash, third_candidate_or_dash, confidence_0_to_100, brief_structural_reason. Every query must have a row. After all rows, a short note on whether you recognized either text.
Work only from what is given here: no tools, no search, no outside lookup."""

def k2():
    m1, m2 = blocks(V01 / "M1-ordered.md"), blocks(V01 / "M2-ordered.md")
    assert m1["Y"] == m2["Y"]
    arms = {"M1-L": (m1["X"], m1["Y"]), "M1-V": (m1["Y"], m1["X"]), "M2-L": (m2["X"], m2["Y"]), "M2-V": (m2["Y"], m2["X"])}
    key = {}
    PR = HERE / "k2-packets"; PR.mkdir(exist_ok=True)
    for name, (Q, C) in arms.items():
        r = random.Random(f"20261206{name}")
        qi, ci = list(range(len(Q))), list(range(len(C))); r.shuffle(qi); r.shuffle(ci)
        key[name] = {"queries": {f"Q{j+1:03d}": i for j, i in enumerate(qi)}, "cands": {f"C{j+1:03d}": i for j, i in enumerate(ci)}}
        lines = [K2HEAD, "\n## Text 1 — queries"]
        lines += [f"\n### Q{j+1:03d}\n{Q[i]}" for j, i in enumerate(qi)]
        lines += ["\n## Text 2 — candidates"] + [f"\n### C{j+1:03d}\n{C[i]}" for j, i in enumerate(ci)]
        (PR / f"{name}.txt").write_text("\n".join(lines) + "\n")
    (HERE / "k2-key.json").write_text(json.dumps(key, indent=1))
    return {k: (len(v[0]), len(v[1])) for k, v in arms.items()}

def pools(queries_by_arm, texts, gold_of, decoy_universe, seed):
    rng = random.Random(seed); out = []
    for arm, qs in queries_by_arm.items():
        tgt_text, uni = texts[arm], decoy_universe[arm]
        for q, qtext in qs:
            gold = sorted(gold_of[arm][q])[:8]
            dec = rng.sample([t for t in uni if t not in gold_of[arm][q]], M - len(gold))
            pool = sorted(gold + dec, key=lambda x: (str(type(x)), x))
            out.append({"arm": arm, "q": q, "query": qtext, "pool": pool, "pool_text": [tgt_text[p] for p in pool],
                        "gold": [pool.index(g) + 1 for g in gold], "n_mapped": len(gold_of[arm][q])})
    return out

def packets(name, qs):
    PR = HERE / f"{name}-packets"; PR.mkdir(exist_ok=True); blocks_ = {}
    for arm in "AB":
        mine = [x for x in qs if x["arm"] == arm]
        r = random.Random(f"{name}{arm}"); r.shuffle(mine)
        for b in range(2):
            part = mine[b::2]
            blocks_[f"{arm}{b+1}"] = [{"qid": f"q{j+1:02d}", "arm": arm, "q": x["q"]} for j, x in enumerate(part)]
            lines = [GR.HEAD]
            for j, x in enumerate(part):
                lines.append(f"\n=== q{j+1:02d} ===\nMARKED PASSAGE (Text 1):\n{x['query']}\n\nCANDIDATES (Text 2):")
                lines += [f"[{n+1}] {t}" for n, t in enumerate(x["pool_text"])]
            (PR / f"{arm}{b+1}.txt").write_text("\n".join(lines) + "\n")
    (HERE / f"{name}-pools.json").write_text(json.dumps({"seal": SEAL[:8], "M": M, "queries": qs}, ensure_ascii=False, indent=1))
    (HERE / f"{name}-blocks.json").write_text(json.dumps(blocks_, indent=1))
    return {k: len(v) for k, v in blocks_.items()}

def k1():
    KG = CAL.units(CAL.lxx(["tlg011", "tlg012", "tlg013", "tlg014"]))
    J = CAL.units(CAL.jos({6, 7, 8, 9, 10}))
    best = CAL.align(J, KG)
    elig = [(b[1], i, b[0]) for i, b in enumerate(best) if b[0] is not None and b[1] >= 1.5 * max(b[2], 1e-9)]
    elig.sort(); n = len(elig); mid = elig[n // 3: 2 * n // 3]
    pick = random.Random(11).sample(mid, min(60, len(mid)))  # addendum: 50 available
    alignedJ = sorted({i for _, i, _ in elig}); alignedK = sorted({j for _, _, j in elig})
    JtoK = defaultdict(set); KtoJ = defaultdict(set)
    for _, i, j in elig: JtoK[i].add(j); KtoJ[j].add(i)
    qa = [(i, J[i]["text"]) for _, i, _ in pick]
    qb = [(j, KG[j]["text"]) for j in sorted({j for _, _, j in pick})]
    gold = {"A": {i: JtoK[i] for i, _ in qa}, "B": {j: KtoJ[j] for j, _ in qb}}
    texts = {"A": [u["text"] for u in KG], "B": [u["text"] for u in J]}
    qs = pools({"A": qa, "B": qb}, texts, gold, {"A": alignedK, "B": alignedJ}, 11)
    for x in qs:
        side = J if x["arm"] == "A" else KG
        x["q_ref"] = side[x["q"]]["refs"][0]
    return {"eligible": n, "B_queries": len(qb), **packets("k1", qs)}

def r1():
    gen = json.loads((HERE.parent / "gal-generation.json").read_text())
    gal, rev = GR.book("Gal"), GR.book("Rev")
    E = sorted({(v["ref"], r) for v in gen["verses"] for r in v["rev"]})
    orig = set(E); rng = random.Random(13); edges = list(E); target = 20 * len(edges); done = tries = 0
    while done < target and tries < 200 * len(edges):
        tries += 1
        a, b = rng.sample(range(len(edges)), 2)
        (g1, r1_), (g2, r2_) = edges[a], edges[b]
        if g1 == g2 or r1_ == r2_: continue
        n1, n2 = (g1, r2_), (g2, r1_)
        cur = set(edges)
        if n1 in cur or n2 in cur: continue
        edges[a], edges[b] = n1, n2; done += 1
    for _ in range(100000):  # targeted swaps until no original edge is kept
        bad = [k for k, e in enumerate(edges) if e in orig]
        if not bad: break
        a = rng.choice(bad); b = rng.randrange(len(edges))
        (g1, r1_), (g2, r2_) = edges[a], edges[b]
        if g1 == g2 or r1_ == r2_: continue
        n1, n2 = (g1, r2_), (g2, r1_); cur = set(edges)
        if n1 in cur or n2 in cur: continue
        edges[a], edges[b] = n1, n2
    kept = len(set(edges) & orig)
    G, R = defaultdict(set), defaultdict(set)
    for g, r in edges: G[g].add(r); R[r].add(g)
    key = lambda v: tuple(int(x) for x in v.split(":"))
    qa = [(q, gal[q]) for q in random.Random(13).sample(sorted(G, key=key), 60)]
    qb = [(q, rev[q]) for q in random.Random(14).sample(sorted(R, key=key), 60)]
    texts = {"A": rev, "B": gal}
    qs = pools({"A": qa, "B": qb}, texts, {"A": G, "B": R}, {"A": sorted(R, key=key), "B": sorted(G, key=key)}, 13)
    for x in qs: x["pool"] = sorted(x["pool"], key=key)  # book order
    for x in qs:
        tt = texts[x["arm"]]; gold = sorted((G if x["arm"] == "A" else R)[x["q"]], key=key)[:8]
        x["pool_text"] = [tt[p] for p in x["pool"]]; x["gold"] = [x["pool"].index(g) + 1 for g in gold]
    (HERE / "r1-edges.json").write_text(json.dumps({"swaps": done, "kept_original_edges": kept, "edges": edges}))
    return {"swaps": done, "kept": kept, **packets("r1", qs)}

if __name__ == "__main__":
    print("K2", k2()); print("K1", k1()); print("R1", r1())
