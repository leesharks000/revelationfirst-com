#!/usr/bin/env python3
"""The map of operations across loci and relations (P15). Built from the readings of PAUL-WORKING.md (P9 operations, P11.2 Galatians in
order, P12–P13 joint transforms) and the source survey galsrc2.json. Not sealed: it is a map of what has been read and what the survey
finds, with each entry's kind marked. Output: OPS-MAP.md, ops_map.json."""
import json, re, pathlib, collections
H = pathlib.Path(__file__).resolve().parent
PW = (H / "PAUL-WORKING.md").read_text(encoding="utf-8")
S = json.load(open(H / "galsrc2.json", encoding="utf-8"))
def table(sec_start, sec_end):
    sec = PW.split(sec_start)[1].split(sec_end)[0]; rows = []
    for line in sec.splitlines():
        if line.startswith("|") and not line.startswith("|---") and not line.startswith("| Galatians") and not line.startswith("| Operation"):
            rows.append([c.strip() for c in line.strip().strip("|").split("|")])
    return rows
P9 = table("## P9.", "Two things stand out.")
P11 = table("P11.2. **The letter in order.**", "P11.3.")
OPS = [r[0] for r in P9]
def verses(spec):
    out = []
    for part in spec.split(", "):
        m = re.match(r"(\d+):(\d+)(?:[–-](\d+))?", part)
        if m:
            for v in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1): out.append(f"Gal {m.group(1)}:{v}")
    return out
rel = []   # one entry per relation
for loc, what, rev, op, lxx in P11:
    ops = [o for o in OPS if re.search(rf"\b{o}\b", op)]
    for v in verses(loc):
        rel.append({"locus": v, "kind": "reading (P11.2)", "source": "Revelation", "place": rev, "what": what, "ops": ops or ["(none named)"], "note": op})
        if lxx: rel.append({"locus": v, "kind": "reading (P11.2)", "source": "Septuagint", "place": lxx, "what": what, "ops": ["WORDS"], "note": ""})
# P16: the reading pass across Revelation (relations the instrument cannot see)
OPS16 = OPS + ["INTERIORIZE", "SCHEMA"]
sec16 = PW.split("P16.4. **The places, in Galatians' order.**")[1].split("P16.5.")[0]
for line in sec16.splitlines():
    if not re.match(r"\| \d+ \|", line): continue
    c = [x.strip() for x in line.strip().strip("|").split("|")]
    n, gal, rev, what, why, op = c[:6]
    refs16 = []
    for m in re.finditer(r"(\d+):(\d+)(?:[–-](\d+))?", gal):
        for v in range(int(m.group(2)), int(m.group(3) or m.group(2)) + 1): refs16.append(f"Gal {m.group(1)}:{v}")
    ops = [o for o in OPS16 if re.search(rf"\b{o}\b", op)] or ["(none named)"]
    cand = "Candidate" in what
    for v in dict.fromkeys(refs16):
        rel.append({"locus": v, "kind": "reading (P16)" + (" candidate" if cand else ""), "source": "Revelation", "place": rev, "what": what, "ops": ops, "note": why})
for vs, rev, what, ops in [(["Gal 3:19"], "15:3–6, the song of Moses and of the Lamb; the tent of the testimony; the seven angels", "the law through angels, Moses unnamed (P16.2)", ["DIVIDE", "INVERT"]),
                           (["Gal 6:12", "Gal 6:13", "Gal 6:14", "Gal 6:15"], "7:3–4, 9:4, 14:1 the seal; 13:16–17, 14:9–11 the beast's mark", "circumcision and the marks (P16.2)", ["INVERT"]),
                           (["Gal 1:1"], "2:8, 1:18: the speaker who was dead and lives", "the speaker's title (P16.3)", ["SCHEMA"]),
                           (["Gal 1:6"], "2:4–5 (Ephesus); Sardis and Laodicea without praise", "rebuke without praise (P16.3)", ["SCHEMA"]),
                           (["Gal 3:2", "Gal 3:5"], "the refrain of the seven letters: let him hear what the Spirit says", "the Spirit received by hearing (P16.3)", ["SCHEMA", "TURN"])]:
    for v in vs:
        rel.append({"locus": v, "kind": "reading (P16)", "source": "Revelation", "place": rev, "what": what, "ops": ops, "note": ""})
OPS = OPS16
JOINT = [("Gal 5:20", "J5 zeal into a vice", "Rev 3:19", "Jas 3:14–16", "none (ἐριθεία absent)")]
for v, j, r, k, l in JOINT:
    rel.append({"locus": v, "kind": "joint transform (P13)", "source": "Revelation + catholic letter", "place": f"{r}; {k}", "what": j, "ops": ["JOINT"], "note": f"Septuagint: {l}"})
for v, row in S["verses"].items():
    for src, x in row.items():
        if x["reached"]:
            rel.append({"locus": v, "kind": "survey (galsrc2, V3)", "source": src, "place": x["place"], "what": ", ".join(x["shared"][:8]), "ops": ["(uncoded)"], "note": f"score {x['score']}"})
json.dump(rel, open(H / "ops_map.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
refs = list(S["verses"])
byv = collections.defaultdict(list)
for r in rel: byv[r["locus"]].append(r)
SRC = ["Revelation", "Septuagint", "catholic letters", "Philo", "Josephus", "Scrolls"]
L = ["# The map of operations across loci and relations — Galatians first", "",
     "v0.2, 2 December 2026, 01:36 (v0.1 at 01:24). Adds the relations of the reading pass across Revelation (P16), marked R (P16); candidates marked as such. Companion to PAUL-WORKING.md (P15). Built by `ops_map.py` from the readings of PAUL-WORKING.md (P9, P11.2, P13, P16) and the source survey `galsrc2.json` (DESIGN-GALSRC2, variant V3). Data: `ops_map.json`, one entry per relation, each marked by kind: **R** a reading in the seat (P11.2), **S** a survey candidate (the instrument reached it over the Epictetus control; not yet read, not coded), **J** a sealed joint transform (P13). Not deposited.", "",
     "The author, 01:24: \"we need a map of operations performed across loci and relations\".", "",
     "## 1. The operations, across the letters", "",
     "Each operation of P9 with every place where it has been read, in any letter, and the Revelation place it works on.", "",
     "| Operation | What it does | Places |", "|---|---|---|"]
for r in P9: L.append(f"| {r[0]} | {r[1]} | {r[2]} |")
L.append("| INTERIORIZE (P16) | an event of the vision said as the inner life of the sender or the church | Gal 2:19–20 (Rev 11:8–11); 3:27 (7:14); 5:15 (11:5, 12:4, 20:9); 5:16–25 (1:10) |")
L.append("| SCHEMA (P16) | the letter takes the form of one of Revelation's letters | Galatians: title, no praise, rebuke, threat, hearing, promise (Sardis, Laodicea, Ephesus) |")
L += ["", "Galatians loci by operation (from P11.2):", "", "| Operation | Galatians loci | Revelation places |", "|---|---|---|"]
byop = collections.defaultdict(lambda: (set(), set()))
for r in rel:
    if r["kind"].startswith("reading") and r["source"] == "Revelation":
        for o in r["ops"]:
            byop[o][0].add(r["locus"]); byop[o][1].add(r["place"].split(",")[0][:60])
def vkey(v): c, n = v.split()[1].split(":"); return (int(c), int(n))
for o in OPS + ["(none named)"]:
    if o in byop:
        ls, ps = byop[o]; L.append(f"| {o} | {', '.join(x[4:] for x in sorted(ls, key=vkey))} | {'; '.join(sorted(ps))} |")
L += ["", "## 2. Galatians, verse by verse, against every source", "",
      "One row per verse. A cell holds the source place: **R** where a reading stands (P11.2), **S** where the survey reached it (with the shared families), both where both. Operation: as read (P11.2), or blank where none is coded. An empty row is residue: neither the reading nor the survey reaches it yet.", "",
      "| Verse | Revelation | Septuagint | catholic letters | Philo | Josephus | Scrolls | Operation |", "|---|---|---|---|---|---|---|---|"]
rv_rows = collections.Counter()
for v in refs:
    cells = []
    for src in SRC:
        bits = []
        for r in byv[v]:
            if r["source"] == src or (src == "Revelation" and r["source"].startswith("Revelation +")):
                tag = "R" if r["kind"].startswith("reading") else ("J" if r["kind"].startswith("joint") else "S")
                pl = r["place"]; pl = pl if len(pl) <= 50 else pl[:50] + "…"
                bits.append(f"{tag}: {pl}")
        cells.append("<br>".join(bits))
    ops = sorted({o for r in byv[v] for o in r["ops"] if o not in ("(uncoded)", "(none named)")})
    L.append(f"| {v[4:]} | " + " | ".join(cells) + f" | {', '.join(ops)} |")
    rv_rows[("read" if any(r['kind'].startswith('reading') for r in byv[v]) else "") + ("+survey" if any(r['kind'].startswith('survey') for r in byv[v]) else "")] += 1
L += ["", "## 3. Revelation's places, and what Galatians does with each", "", "| Revelation | Galatians loci (R) | Operations |", "|---|---|---|"]
byrev = collections.defaultdict(lambda: (set(), set()))
for r in rel:
    if r["kind"].startswith("reading") and r["source"] == "Revelation":
        k = r["place"][:70]; byrev[k][0].add(r["locus"]); byrev[k][1].update(r["ops"])
for k, (ls, os_) in byrev.items(): L.append(f"| {k} | {', '.join(x[4:] for x in sorted(ls, key=vkey))} | {', '.join(sorted(os_))} |")
L += ["", "## 4. Counts", "", f"- Verses with a reading (R): {sum(v for k, v in rv_rows.items() if k.startswith('read'))}; with a survey candidate only: {rv_rows['+survey']}; with neither: {rv_rows['']} (of {len(refs)}).",
      f"- Relations in the map: {len(rel)} ({sum(r['kind'].startswith('reading') for r in rel)} R, {sum(r['kind'].startswith('survey') for r in rel)} S, {sum(r['kind'].startswith('joint') for r in rel)} J)."]
(H / "OPS-MAP.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(dict(rv_rows), len(rel))
