"""Checks every Greek quotation in THE-CIRCUIT draft against its seat (Nestle 1904, the Didache, Philo's De vita contemplativa),
comparing Greek letters only (accents kept; punctuation, spacing and the seats' inline apparatus ignored).
    python3 circuit_quotecheck.py THE-CIRCUIT-v0.1.md"""
import sys, re, pathlib, unicodedata
C = pathlib.Path("/home/claude/repos/alexanarch/data/corpora")
def greek(s):
    s = unicodedata.normalize("NFC", s.replace("’", "").replace("ʼ", ""))
    return "".join(ch for ch in s if "Ͱ" <= ch <= "Ͽ" or "ἀ" <= ch <= "῿")
seat = "".join(greek(p.read_text(encoding="utf-8")) for p in sorted((C / "gnt-nestle1904/text").glob("*.txt")))
seat += greek((C / "didache/text/didache.txt").read_text(encoding="utf-8"))
seat += greek((C / "philo/text/tlg028-De_vita_contemplativa.txt").read_text(encoding="utf-8"))
doc = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
qs = [q for q in re.findall(r"\"([^\"]+)\"", doc) if len(greek(q)) >= 6]
bad = [q for q in qs if greek(q) not in seat]
print(f"{len(qs)} Greek quotations; {len(qs) - len(bad)} verified against seat")
for q in bad: print("NOT FOUND:", q[:120])
sys.exit(1 if bad else 0)
