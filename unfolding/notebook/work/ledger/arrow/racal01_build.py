"""RA-CAL-01 build: units, frozen complexes, pools, reader packets. Sealed by SEAL-RA-CAL-01.md."""
import hashlib, json, math, random, re, unicodedata, sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent
SEAL = "408a971ffb1ce3aeff4ef7f38e264a570575a0af807de3a17d54c7696be02461"
assert hashlib.sha256((HERE / "SEAL-RA-CAL-01.md").read_bytes()).hexdigest() == SEAL
C = Path("/home/claude/repos/alexanarch/data/corpora")
LXX = C / "lxx-swete/text"
M, MINW, K = 12, 35, 3

def lxx(prefixes):
    rows = []
    for p in prefixes:
        f = next(LXX.glob(p + "*"))
        for ln in f.read_text().splitlines():
            if "\t" not in ln: continue
            ref, t = ln.split("\t", 1)
            if t.strip(): rows.append((ref, f.stem.split("-", 1)[1], t.strip()))
    return rows

def jos(books):
    rows = []
    for ln in (C / "josephus/text/AJ.txt").read_text().splitlines():
        ref, t = ln.split("\t", 1)
        b = int(ref.split()[1].split(".")[0])
        if b not in books or not t.strip(): continue
        ws = t.split()
        if len(ws) <= 70: rows.append((ref, f"AJ{b}", t.strip())); continue
        parts = re.split(r"(?<=[.·;])\s+", t.strip())
        for i, s in enumerate(parts): rows.append((f"{ref}~{i}", f"AJ{b}", s))
    return rows

def units(rows):
    out, cur, book = [], [], None
    def flush():
        if cur: out.append({"refs": [r for r, _ in cur], "book": book, "text": " ".join(t for _, t in cur)})
    for ref, b, t in rows:
        if b != book:
            if cur and out and out[-1]["book"] == book and len(" ".join(x for _, x in cur).split()) < MINW:
                out[-1]["refs"] += [r for r, _ in cur]; out[-1]["text"] += " " + " ".join(x for _, x in cur)
            else: flush()
            cur, book = [], b
        cur.append((ref, t))
        if len(" ".join(x for _, x in cur).split()) >= MINW: flush(); cur = []
    if cur:
        if out and out[-1]["book"] == book: out[-1]["refs"] += [r for r, _ in cur]; out[-1]["text"] += " " + " ".join(x for _, x in cur)
        else: flush()
    return out

def stems(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(ch for ch in t if not unicodedata.combining(ch))
    return {w[:5] for w in re.findall(r"[α-ω]+", t) if len(w) >= 4}

def align(D, S):
    sd, ss = [stems(u["text"]) for u in D], [stems(u["text"]) for u in S]
    df = Counter(); [df.update(s) for s in sd + ss]
    N = len(sd) + len(ss); idf = {w: math.log(N / c) for w, c in df.items()}
    inv = defaultdict(list)
    for j, s in enumerate(ss):
        for w in s: inv[w].append(j)
    best = []
    for i, s in enumerate(sd):
        sc = Counter()
        for w in s:
            if df[w] > 200: continue
            for j in inv[w]: sc[j] += idf[w]
        if not sc: best.append((None, 0, 0)); continue
        top = sc.most_common()
        j1, s1 = top[0]
        s2 = next((v for j, v in top[1:] if abs(j - j1) > 3), 0.0)
        best.append((j1, s1, s2))
    return best

def pick(D, best, n=10):
    seg, cx = len(D) / n, []
    for k in range(n):
        lo, hi = int(k * seg), int((k + 1) * seg)
        ok = [(b[1], i) for i in range(lo, hi) for b in [best[i]] if b[0] is not None and b[1] >= 2 * max(b[2], 1e-9)]
        if ok: s, i = max(ok); cx.append((i, best[i][0], round(s, 2), round(best[i][2], 2)))
        else: cx.append(None)
    return cx

def pool(side, true_i, rng):
    pos = rng.randrange(M)
    start = max(0, min(true_i - pos, len(side) - M))
    return list(range(start, start + M))

def main():
    rng = random.Random(20261206)
    KG = lxx(["tlg011", "tlg012", "tlg013", "tlg014"])
    pairs = {
        "P1": (units(lxx(["tlg015", "tlg016"])), units(KG)),
        "P2": (units(jos({6, 7, 8, 9, 10})), units(KG)),
    }
    og, th = units(lxx(["tlg056"])), units(lxx(["tlg057"]))
    pairs["C"] = (og, th)
    out = {"seal": SEAL, "M": M, "K": K, "pairs": {}}
    for name, (D, S) in pairs.items():
        if name == "C":
            loc = {r.split()[-1]: j for j, u in enumerate(S) for r in u["refs"]}
            seg, cx = len(D) / 10, []
            for k in range(10):
                for i in range(int(k * seg), int((k + 1) * seg)):
                    j = loc.get(D[i]["refs"][0].split()[-1])
                    if j is not None: cx.append((i, j, None, None)); break
                else: cx.append(None)
        else:
            cx = pick(D, align(D, S))
        comps = []
        for n, c in enumerate(cx):
            if c is None: continue
            d, s, sc, sc2 = c
            pa, pb = pool(S, s, rng), pool(D, d, rng)
            comps.append({"id": f"{name}-{n+1:02d}", "d": d, "c": s, "score": sc, "second": sc2,
                          "d_refs": D[d]["refs"], "c_refs": S[s]["refs"],
                          "A": {"query": D[d]["text"], "pool": [S[j]["text"] for j in pa], "pool_idx": pa, "gold": pa.index(s)},
                          "B": {"query": S[s]["text"], "pool": [D[j]["text"] for j in pb], "pool_idx": pb, "gold": pb.index(d)}})
        out["pairs"][name] = {"n_units_D": len(D), "n_units_S": len(S), "complexes": comps}
        print(name, len(D), len(S), [(x["id"], x["d_refs"][0], x["c_refs"][0], x["score"], x["second"]) for x in comps])
    (HERE / "racal01-complexes.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
    # reader packets: per pair, triads G1/G2 x models; complexes 1-5 G1->A, G2->B; 6-10 reversed
    models = ["opus", "sonnet", "haiku"]
    packets = {}
    for name, P in out["pairs"].items():
        cs = P["complexes"]
        for g in ("G1", "G2"):
            for m in models:
                items = []
                for n, cpx in enumerate(cs):
                    first = n < len(cs) / 2
                    arm = ("A" if first else "B") if g == "G1" else ("B" if first else "A")
                    items.append({"cid": cpx["id"], "arm": arm, "query": cpx[arm]["query"], "pool": cpx[arm]["pool"]})
                r = random.Random(f"{name}{g}{m}"); r.shuffle(items)
                for q, it in enumerate(items): it["qid"] = f"q{q+1:02d}"
                packets[f"{name}-{g}-{m}"] = items
    (HERE / "racal01-packets.json").write_text(json.dumps(packets, ensure_ascii=False, indent=1))
    PR = HERE / "packets"; PR.mkdir(exist_ok=True)
    for key, items in packets.items():
        lines = [HEAD]
        for it in items:
            lines.append(f"\n=== {it['qid']} ===\nMARKED PASSAGE (Text 1):\n{it['query']}\n\nCANDIDATES (Text 2):")
            for j, t in enumerate(it["pool"]): lines.append(f"[{j+1}] {t}")
        (PR / f"{key}.txt").write_text("\n".join(lines) + "\n")

HEAD = """You are an independent reader. Below are 10 items. In each, a MARKED PASSAGE from Text 1 is followed by 12 numbered CANDIDATE passages, consecutive, from Text 2 (a different text, or a different version).
For each item: identify up to 3 candidates that are most tightly related to the marked passage by a literary operation (copying, abridgement, expansion, paraphrase, translation, retelling, rearrangement, or other), ranked best first. State the operation and the preserved constraints briefly, and give a confidence from 0 to 1. Do not assume which text is prior. If no candidate is discriminably related, abstain (empty list).
Work only from what is given here: no tools, no search, no outside lookup. Answer each item on its own."""

if __name__ == "__main__":
    main()
