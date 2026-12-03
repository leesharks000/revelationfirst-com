#!/usr/bin/env python3
"""Build unfolding/galatians/generation.json, the machine layer of the executable Galatians generation.

Inputs, all in unfolding/notebook/work/paul/ and named with their sha256 in the output:
  GALATIANS-GENERATION.md  v0.3, the generation verse by verse (Greek, received, source, operation, standing);
  ord.json                 the audited places (Revelation 139 verses named, Septuagint 28; DESIGN-ORD, P27);
  ERASING-THE-READER-v1.1.md  the paper as deposited in Alexanarch #1823, for the table of operations (6.1).
Nothing is read from memory. Counts are recomputed here and asserted against the file's own table.
    python3 scripts/build_galatians_data.py
"""
import hashlib, json, pathlib, re
from collections import Counter

R = pathlib.Path(__file__).resolve().parents[1]
W = R / "unfolding/notebook/work/paul"
GEN, ORD, PAPER = W / "GALATIANS-GENERATION.md", W / "ord.json", W / "ERASING-THE-READER-v1.1.md"
OUT = R / "unfolding/galatians/generation.json"

BETZ = [("1:1", "1:5", "praescript"), ("1:6", "1:11", "exordium"), ("1:12", "2:14", "narratio"), ("2:15", "2:21", "propositio"),
        ("3:1", "4:31", "probatio"), ("5:1", "6:10", "exhortatio"), ("6:11", "6:18", "conclusio")]


def key(ref):
    c, v = ref.split(":"); return int(c), int(re.match(r"\d+", v).group(0))


def betz(ref):
    k = key(ref)
    for a, b, name in BETZ:
        if key(a) <= k <= key(b): return name


def plain(s):
    return re.sub(r"\*\*(.*?)\*\*", r"\1", re.sub(r"\*(.*?)\*", r"\1", s)).strip()


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


verses, cur, field = [], None, None
for l in GEN.read_text(encoding="utf-8").split("\n"):
    if l.startswith("## "):
        cur = None; continue
    m = re.match(r"^\*\*(\d+:\d+)\*\* ?(.*)", l)
    if m:
        cur = {"ref": m.group(1), "greek": m.group(2).strip()}; verses.append(cur); field = None; continue
    if cur is None: continue
    m = re.match(r"^- (Received|Source|Operation|Standing):\s*(.*)", l)
    if m: field = m.group(1).lower(); cur[field] = m.group(2).strip(); continue
    if l.startswith("  ") and field and l.strip(): cur[field] += " " + l.strip()

places = json.loads(ORD.read_text(encoding="utf-8"))["places"]
OPS_ORDER = ["CITE", "FRAME", "RUN", "SCHEMA", "SPEAKER", "POSITION", "TURN", "INVERT", "TRANSFER", "SPLIT", "FUSE", "DIVIDE",
             "ALLEGORIZE", "INTERIORIZE", "EXCLUDE", "WORDS"]
rows = []
for v in verses:
    st = re.match(r"\w+", v["standing"]).group(0)
    ops = [o for o in re.findall(r"\b[A-Z]{3,}\b", v.get("operation", "")) if o in OPS_ORDER]
    p = places.get(v["ref"], {"R": [], "LXX": []})
    rows.append({"ref": v["ref"], "part": betz(v["ref"]), "greek": v["greek"], "received": plain(v.get("received", "")),
                 "source": plain(v.get("source", "")), "operation_note": plain(v.get("operation", "")), "operations": ops,
                 "standing": st, "standing_note": plain(v["standing"]),
                 "rev": p["R"], "lxx": [x.replace("_", " ") for x in p["LXX"]]})

# the file's own table, asserted
n = Counter(r["standing"] for r in rows)
assert len(rows) == 149 and (n["sourced"], n["candidate"], n["residue"]) == (109, 31, 9), n
assert sum(1 for r in rows if r["rev"]) == 139 and sum(1 for r in rows if r["lxx"]) == 28

# the operations, from the paper's table 6.1
paper = PAPER.read_text(encoding="utf-8")
sec = paper[paper.index("6.1. **The operations.**"):paper.index("6.2.")]
ops = []
for m in re.finditer(r"^\| ([A-Z]+) \| ([^|]+) \| ([^|]+) \| (\d+) \|$", sec, re.M):
    ops.append({"op": m.group(1), "does": m.group(2).strip(), "example": m.group(3).strip(), "verses": int(m.group(4))})
oc = Counter(o for r in rows for o in r["operations"])
for o in ops: assert oc[o["op"]] == o["verses"], (o["op"], oc[o["op"]], o["verses"])
assert [o["op"] for o in ops] == OPS_ORDER

# the bands: Revelation chapters named, per chapter of Galatians
bands = []
for ch in range(1, 7):
    c = Counter(int(x.split(":")[0]) for r in rows if key(r["ref"])[0] == ch for x in r["rev"])
    bands.append({"galatians": ch, "places": sum(c.values()), "by_revelation_chapter": {str(k): c[k] for k in sorted(c)},
                  "most": [[k, c[k]] for k, _ in c.most_common(3)]})

TESTS = [  # as they fell; the paper's section 7, each with its sealed design
    {"id": "TRI/TRI2/JOINT", "section": "7.1", "question": "Are the catholic letters the channel between Revelation and Paul?",
     "fell": "No. On 12 of 17 countable anchors Paul has Revelation's matter that no window of James, 1–2 Peter, 1–3 John or Jude carries. Where Peter and Paul meet over a verse of Revelation they change it in different ways. One forecast failed: the agreements do not gather at the seven letters.", "held": None},
    {"id": "DESIGN-ANC part B", "section": "7.2", "question": "Is the reader's standing graded, by an instrument that did not know it?",
     "fell": "2 of 5 held. The instrument's reach falls in the reader's order: sourced 20 of 109, candidate 2 of 31, residue 0 of 9. Lexical retention (13 of 109) and discrimination (8 of 109) failed their forecasts. The eight discriminating verses are the citation (1:12), the oath (1:20), the spies (2:4), the poor (2:10), the heir (3:18, 4:7), faith working through love (5:6) and the last line (6:18).", "held": "2/5"},
    {"id": "DESIGN-ANC part A", "section": "7.3", "question": "At a shared Septuagint field, does Galatians keep a feature that is Revelation's own?",
     "fell": "3 of 4 failed. The decisive step was taken at the field's own verse; the kept features stand in the run around it. A defect of the design, demonstrable at the calibration fields. What it did see is the field rule.", "held": "1/4"},
    {"id": "DESIGN-SEQ", "section": "7.4", "question": "Does Revelation supply an order and relation of verses the Septuagint does not, at the grain of the word?",
     "fell": "4 of 5 failed. Revelation holds Galatians' neighbouring verses together no more than a Septuagint stretch of its size (O/E 1.28, at the median of 72). Not at this grain.", "held": "1/5"},
    {"id": "DESIGN-ORD f64be491", "section": "7.5", "question": "Do the generation's own places keep an order?",
     "fell": "1 of 6 held, the strongest result in the record: local clustering, O/E 2.43, z 10.7. No order of sequence across the letter (tau 0.078) or inside the frame (tau −0.002). The places fall in bands, out of Revelation's order.", "held": "1/6"},
    {"id": "DESIGN-FRAME cd585ac2", "section": "4", "question": "Is the frame real, and where is it greatest?",
     "fell": "T1–T5 held. Galatians' opening has 9 of Revelation's 10 features (lacking ἀγαπ-, deferred to 2:20); its grace benediction is the only one ending in ἀμήν.", "held": "5/5"},
    {"id": "DESIGN-DIR daa46acb", "section": "7.6", "question": "Do the reorderings run in a direction?",
     "fell": "2 of 7 held. Not from Revelation's future into Galatians' past. Found without forecast: the places lean to Revelation's address (second person 0.207 against 0.160, p 0.001; imperative p 0.01); 21% of them in the seven letters, against 13% of Revelation's verses. The blessed side carries over (56% against 33%, p 0.01); the hostile side is not refilled with the law (42% against 40%).", "held": "2/7"},
]

D = {
    "title": "The Galatians Generation — Revelation → Galatians, executable",
    "deposit": {"number": 1823, "axn": "AXN:0DC4.PHILOLOGICAL.⏹️🐚🧡🪧🌪️🍀", "record": "https://www.alexanarch.org/s/records/1823/",
                "paper": "Erasing the Reader: How to Write Paul from Revelation (Lee Sharks, Grammata: Journal of Operative Philology; EA-REVFIRST-PAUL-01, v1.1)"},
    "corpus": {"number": 1822, "name": "EA-CORPORA-45, the epistolary reception and commentary corpus", "record": "https://www.alexanarch.org/s/records/1822/"},
    "inputs": {p.name: {"sha256": sha(p), "path": str(p.relative_to(R))} for p in (GEN, ORD, PAPER)},
    "how_to_read": {"greek": "Nestle 1904 as seated; Revelation from the same seat; the Septuagint from Swete as seated.",
                    "standing": {"sourced": "at least one source place, related on two or more features held together",
                                 "candidate": "one feature", "residue": "no source place"},
                    "parts": "Betz's divisions, so the received form and the generation read side by side.",
                    "places": "The places are the generation's own, as audited for the order test (ord.json): Revelation named at 139 verses, the Septuagint at 28."},
    "operations": ops,
    "verses": rows,
    "counts": {"verses": 149, "sourced": 109, "candidate": 31, "residue": 9, "revelation_named": 139, "septuagint_named": 28},
    "bands": bands,
    "residue": [{"ref": r["ref"], "note": r["source"]} for r in rows if r["standing"] == "residue"],
    "tests": TESTS,
    "direction": "The direction is the letter's own statement: at Gal 1:12 Paul names Revelation, by its first words, as the source of his gospel, and a letter that names a book was written after it (paper, 0.4 and 1.7). The tests measure how far the book reaches into the letter and how; they do not set the direction. Taken alone, the frame table is predicted by both accounts (paper, 7.7.4).",
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(D, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("wrote", OUT.relative_to(R), len(rows), "verses;", {o["op"]: o["verses"] for o in ops})
