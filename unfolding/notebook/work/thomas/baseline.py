#!/usr/bin/env python3
"""The random speech baseline (DESIGN-BASELINE.sealed.md, sha256 55bf91b6…), run by the rule of jt.py. Output: baseline.json."""
import json, hashlib, pathlib
H = pathlib.Path(__file__).resolve().parent
assert hashlib.sha256((H / "DESIGN-BASELINE.sealed.md").read_bytes()).hexdigest().startswith("55bf91b6b79281981ee56e5b6124bde7")
src = (H / "jt.py").read_text(encoding="utf-8").split("out = {")[0]; ns = {"__file__": str(H / "jt.py")}; exec(src, ns)
th_find, jv = ns["th_find"], ns["jv"]
OTHER = {"1:48", "3:26", "4:51", "5:7", "6:28", "7:3", "7:26", "8:33", "8:41", "9:34", "11:21", "11:36", "13:9", "18:31"}
NAMED = {"3:26": (46, ['ⲓⲱϩⲁⲛⲛⲏⲥ', 'ⲃⲁⲡⲧⲓⲥⲧⲏⲥ'], ['ιωανην', 'βαπτιζει']), "4:10": (13, ['ⲥⲱ', 'g:πηγ'], ['πειν', 'υδωρ']),
         "6:28": (6, ['g:νηστευ', 'g:ελεημοσ'], ['ποιωμεν', 'εργα']), "7:3": (99, ['ⲛⲉⲕⲥⲛⲏⲩ', 'ⲧⲉⲕⲙⲁⲁⲩ'], ['αδελφοι']),
         "7:21": (2, ['ⲣϣⲡⲏⲣⲉ'], ['θαυμαζετε']), "8:14": (50, ['ⲉⲃⲟⲗⲧⲱⲛ', 'ⲟⲩⲟⲉⲓⲛ'], ['ποθεν', 'υπαγω']),
         "8:41": (105, ['g:πορν', 'ⲉⲓⲱⲧ'], ['πορνει', 'πατερα']), "13:9": (22, ['ⲟⲩϭⲓϫ', 'ⲟⲩⲉⲣⲏⲧⲉ'], ['ποδασ', 'χειρασ']),
         "16:4": (92, ['ϣⲓⲛⲉ', 'ϫⲟⲟⲩ', 'ⲟⲩⲱϣ'], ['εξ αρχησ', 'ειπον']), "16:15": (61, ['ⲁⲩϯⲛⲁⲉⲓ', 'ⲡⲁⲉⲓⲱⲧ'], ['πατηρ', 'εμα']),
         "16:19": (38, ['ϣⲓⲛⲉ', 'ϩⲉⲁⲛⲉⲣⲟⲉⲓ'], ['μικρον', 'θεωρειτε'])}
draw = json.load(open(H / "baseline-draw.json"))["draw"]
rows = []
for v in draw:
    if v not in NAMED: rows.append({"verse": v, "other_speaker": v in OTHER, "named": None, "pairs": False}); continue
    s, ck, jk = NAMED[v]; loci = th_find(ck); jm, rm = jv([v], jk)
    rows.append({"verse": v, "other_speaker": v in OTHER, "named": s, "thomas_lines": loci[:8], "john_missing": jm, "pairs": bool(loci) and not jm})
n = sum(r["pairs"] for r in rows); no = [r for r in rows if r["other_speaker"]]; m = sum(r["pairs"] for r in no)
out = {"design_sha256": hashlib.sha256((H / "DESIGN-BASELINE.sealed.md").read_bytes()).hexdigest(), "rows": rows,
       "B1": {"pairing": n, "of": len(rows), "sealed": "<=8", "held": n <= 8},
       "B2": {"pairing": m, "of": len(no), "sealed": "<=3 (of 15 as written; the table gives 14)", "held": m <= 3}}
(H / "baseline.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
for r in rows:
    if r["named"]: print(r["verse"], r["named"], r["pairs"], r.get("thomas_lines"), r.get("john_missing"))
print(out["B1"], out["B2"])
