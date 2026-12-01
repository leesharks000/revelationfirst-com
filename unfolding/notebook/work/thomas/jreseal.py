#!/usr/bin/env python3
"""J9, J10, J18 resealed (DESIGN-JRESEAL.sealed.md). Uses jt.py's seats and checks unchanged. Output: jreseal.json."""
import hashlib, json, pathlib
H = pathlib.Path(__file__).resolve().parent
h = hashlib.sha256((H / "DESIGN-JRESEAL.sealed.md").read_bytes()).hexdigest()
ns = {"__file__": str(H / "jt.py")}; exec((H / "jt.py").read_text(encoding="utf-8").split("out = {")[0], ns)
th_find, jv, span = ns["th_find"], ns["jv"], ns["span"]
ROWS = [("J9", ['g:σαρξ', 'ⲡⲛⲁ', 'ⲙⲛⲧⲣⲙⲙⲁⲟ', 'ⲙⲛⲧϩⲏⲕⲉ'], ['1:14'], ['σαρξ', 'εσκηνωσεν', 'δοξ']),
        ("J10", ['g:σαρξ', 'g:ψυχ', 'ⲟⲩⲟⲉⲓ'], span('6:53', 56), ['σαρκα', 'φαγ']),
        ("J18", ['ϩⲓⲉⲓⲃ', 'g:σαμαρ'], ['1:29', '1:36', '4:9'], ['αμνοσ του θεου', 'σαμαρειτ'])]
out = {"design_sha256": h, "rows": []}
for rid, ck, refs, jk in ROWS:
    loci = th_find(ck); jm, rm = jv(refs, jk)
    out["rows"].append({"row": rid, "thomas_lines": loci[:6], "john_missing_keys": jm, "holds": bool(loci) and not jm and not rm})
out["held"] = sum(r["holds"] for r in out["rows"])
(H / "jreseal.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8"); print(json.dumps(out, ensure_ascii=False))
