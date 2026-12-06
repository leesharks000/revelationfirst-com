"""RA-GR-02: new arm A (matched decoys) against RA-GR-01 arm B, by RA-GR-01's analysis."""
import json, hashlib
from pathlib import Path
import ragr01_analyze as A1
HERE = Path(__file__).parent
assert hashlib.sha256((HERE / "SEAL-RA-GR-02.md").read_bytes()).hexdigest() == "f0c1ada08d795a5b6c074310836b2a3d73161b22008b975ce34bdf2734b0c9a1"
p1 = json.loads((HERE / "ragr01-pools.json").read_text()); b1 = json.loads((HERE / "ragr01-blocks.json").read_text())
p2 = json.loads((HERE / "ragr02-pools.json").read_text()); b2 = json.loads((HERE / "ragr02-blocks.json").read_text())
# combine: A from run 2, B from run 1
A1.P = {"M": 24, "queries": p2["queries"] + [q for q in p1["queries"] if q["arm"] == "B"]}
A1.B = {**{k: v for k, v in b2.items()}, **{k: v for k, v in b1.items() if k.startswith("B")}}
orig = A1.HERE
class H(type(HERE)): pass
import shutil, os
tmp = HERE / "_ragr02_answers"; tmp.mkdir(exist_ok=True)
for f in (HERE / "gr2-answers").glob("A*.json"): shutil.copy(f, tmp / f.name)
for f in (HERE / "gr-answers").glob("B*.json"): shutil.copy(f, tmp / f.name)
src = (HERE / "ragr01_analyze.py").read_text()
os.chdir(HERE)
A1.HERE = HERE
import builtins
_open = Path.read_text
# point the reader at the combined answers by swapping the folder name
A1_main = A1.main
def run():
    old = HERE / "gr-answers"
    os.rename(old, HERE / "_gr1"); os.rename(tmp, old)
    try:
        A1.main()
        (HERE / "ragr01.json").rename(HERE / "ragr02.json")
    finally:
        os.rename(old, tmp); os.rename(HERE / "_gr1", old)
        shutil.rmtree(tmp)
run()
