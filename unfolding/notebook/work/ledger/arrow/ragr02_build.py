"""RA-GR-02 build: arm A with decoys drawn only from mapped Revelation verses. Sealed by SEAL-RA-GR-02.md."""
import hashlib, json, random
from collections import defaultdict
from pathlib import Path
import ragr01_build as B1

HERE = Path(__file__).parent
assert hashlib.sha256((HERE / "SEAL-RA-GR-02.md").read_bytes()).hexdigest() == "f0c1ada08d795a5b6c074310836b2a3d73161b22008b975ce34bdf2734b0c9a1"

def main():
    gen = json.loads((HERE / "gal-generation.json").read_text())
    gal, rev = B1.book("Gal"), B1.book("Rev")
    G, R = defaultdict(set), defaultdict(set)
    for v in gen["verses"]:
        for r in v["rev"]: G[v["ref"]].add(r); R[r].add(v["ref"])
    rng = random.Random(20261207)
    key = lambda v: tuple(int(x) for x in v.split(":"))
    mapped = sorted(R, key=key)
    qs = []
    for q in sorted(G, key=key):
        gold = sorted(G[q], key=key)
        if len(gold) > B1.CAP: gold = sorted(rng.sample(gold, B1.CAP), key=key)
        dec = rng.sample([t for t in mapped if t not in G[q]], B1.M - len(gold))
        pool = sorted(gold + dec, key=key)
        qs.append({"arm": "A", "q": q, "query": gal[q], "pool": pool, "pool_text": [rev[p] for p in pool],
                   "gold": [pool.index(x) + 1 for x in gold], "n_mapped": len(G[q])})
    (HERE / "ragr02-pools.json").write_text(json.dumps({"seal": "f0c1ada0", "M": B1.M, "queries": qs}, ensure_ascii=False, indent=1))
    r2 = random.Random("blocksA2"); idx = list(range(len(qs))); r2.shuffle(idx)
    blocks = {}; PR = HERE / "gr2-packets"; PR.mkdir(exist_ok=True)
    for b in range(5):
        mine = [qs[i] for i in idx[b::5]]
        blocks[f"A{b+1}"] = [{"qid": f"q{j+1:02d}", "arm": "A", "q": x["q"]} for j, x in enumerate(mine)]
        lines = [B1.HEAD]
        for j, x in enumerate(mine):
            lines.append(f"\n=== q{j+1:02d} ===\nMARKED PASSAGE (Text 1):\n{x['query']}\n\nCANDIDATES (Text 2):")
            lines += [f"[{n+1}] {t}" for n, t in enumerate(x["pool_text"])]
        (PR / f"A{b+1}.txt").write_text("\n".join(lines) + "\n")
    (HERE / "ragr02-blocks.json").write_text(json.dumps(blocks, indent=1))
    print(len(qs), {k: len(v) for k, v in blocks.items()})

if __name__ == "__main__":
    main()
