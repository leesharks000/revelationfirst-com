"""RA-GR-01 build: whole Gal-Rev mapping -> pools and reader packets. Sealed by SEAL-RA-GR-01.md."""
import hashlib, json, random
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).parent
SEAL = "8072dc54dce6ec6433659b3e6eae4c7d71d1b21b68cea501daad2803b2ea5ec1"
assert hashlib.sha256((HERE / "SEAL-RA-GR-01.md").read_bytes()).hexdigest() == SEAL
NT = Path("/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/text")
M, CAP = 24, 8

def book(name):
    out = {}
    for ln in (NT / f"{name}.txt").read_text().splitlines():
        if "\t" in ln:
            ref, t = ln.split("\t", 1); out[ref.split()[1]] = t.strip()
    return out

KEY = """THE KEY — kinds of compositional transformation that may relate the two texts. Each is stated without saying which text is prior; any of them may run either way.
- CITE: one text names the other as the source of what it says.
- FRAME: the opening and closing formulae of one serve as those of the other.
- RUN: a sequence kept in its order.
- SPEAKER: what one figure says to an addressee is said by another speaker ("I know" ~ "we remember").
- FUSE / SPLIT: matter from two places made one / one place's matter put in two places.
- TURN: the direction of a movement reversed (ascent ~ descent, giving ~ receiving).
- INVERT: the terms kept, their value reversed.
- TRANSFER: a sanction on one object becomes a sanction on another.
- ALLEGORIZE: a vision and an allegory of scripture, the one said as the other.
- EXCLUDE: being outside a city and not inheriting a kingdom, the one said as the other.
- POSITION: a promise or role in one assigns positions to named persons in the other.
- DIVIDE: different kinds of one matter taken into different places.
- WORDS: where the shared matter is carried by the words of a third text (often scripture cited).
- INTERIORIZE: an outward event of a vision and the inner life of a speaker or community, the one said as the other.
- SCHEMA: one takes the form of a set piece of the other (title, rebuke, threat, hearing, promise)."""

HEAD = """You are an independent reader. Each item gives a MARKED PASSAGE (one verse) from Text 1 and 24 numbered CANDIDATE verses from Text 2, in Text 2's own order (not consecutive). Use the key below.
For each item: identify up to 3 candidates most tightly related to the marked passage by one or more of the key's transformations, ranked best first. Name the operation(s), state what is preserved, and give a confidence from 0 to 1. Do not assume which text is prior. If no candidate is discriminably related, abstain (empty list).
Work only from what is given here: no tools, no search, no outside lookup. Answer each item on its own.

""" + KEY

def main():
    gen = json.loads((HERE / "gal-generation.json").read_text())
    gh = hashlib.sha256((HERE / "gal-generation.json").read_bytes()).hexdigest()
    gal, rev = book("Gal"), book("Rev")
    G, R = defaultdict(set), defaultdict(set)
    for v in gen["verses"]:
        for r in v["rev"]: G[v["ref"]].add(r); R[r].add(v["ref"])
    missing = [x for x in G if x not in gal] + [x for x in R if x not in rev]
    rng = random.Random(20261206)
    def key(v): a, b = v.split(":"); return (int(a), int(b))
    queries = []
    for arm, Q, src, tgt in (("A", G, gal, rev), ("B", R, rev, gal)):
        allt = sorted(tgt, key=key)
        for q in sorted(Q, key=key):
            gold = sorted(Q[q], key=key)
            if len(gold) > CAP: gold = sorted(rng.sample(gold, CAP), key=key)
            dec = rng.sample([t for t in allt if t not in Q[q]], M - len(gold))
            pool = sorted(gold + dec, key=key)
            queries.append({"arm": arm, "q": q, "query": src[q], "pool": pool, "pool_text": [tgt[p] for p in pool],
                            "gold": [pool.index(x) + 1 for x in gold], "n_mapped": len(Q[q])})
    out = {"seal": SEAL, "generation_sha256": gh, "M": M, "cap": CAP, "missing_refs": missing, "queries": queries}
    (HERE / "ragr01-pools.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    # blocks: arm-pure; each block read by opus, sonnet, haiku
    blocks = {}
    for arm, nb in (("A", 5), ("B", 6)):
        qs = [x for x in queries if x["arm"] == arm]
        r2 = random.Random("blocks" + arm); idx = list(range(len(qs))); r2.shuffle(idx)
        for b in range(nb):
            mine = [qs[i] for i in idx[b::nb]]
            blocks[f"{arm}{b+1}"] = [{"qid": f"q{j+1:02d}", "arm": arm, "q": x["q"]} for j, x in enumerate(mine)]
            PR = HERE / "gr-packets"; PR.mkdir(exist_ok=True)
            lines = [HEAD]
            for j, x in enumerate(mine):
                lines.append(f"\n=== q{j+1:02d} ===\nMARKED PASSAGE (Text 1):\n{x['query']}\n\nCANDIDATES (Text 2):")
                lines += [f"[{n+1}] {t}" for n, t in enumerate(x["pool_text"])]
            (PR / f"{arm}{b+1}.txt").write_text("\n".join(lines) + "\n")
    (HERE / "ragr01-blocks.json").write_text(json.dumps(blocks, indent=1))
    print("missing", missing, "A", sum(1 for x in queries if x["arm"] == "A"), "B", sum(1 for x in queries if x["arm"] == "B"),
          {k: len(v) for k, v in blocks.items()}, "gen", gh[:16])

if __name__ == "__main__":
    main()
