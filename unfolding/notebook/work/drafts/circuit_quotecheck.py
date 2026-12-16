"""Checks every Greek quotation in THE-CIRCUIT draft against its seat (Nestle 1904, the Didache, Philo's De vita contemplativa, from v0.2 the reconstructed Greek of Philip, PHILIP-GREEK v0.1, from v0.4 the Praeparatio evangelica (Exagoge) and the Ps.-Platonic Hipparchus, and from v0.5 Josephus's Bellum and Philo's In Flaccum),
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
seat += greek((C / "eusebius-vc-pe-de/text/eusebius-praeparatio.txt").read_text(encoding="utf-8"))
seat += greek((C / "josephus/text/BJ.txt").read_text(encoding="utf-8"))
seat += "".join(greek(p.read_text(encoding="utf-8")) for p in (C / "philo/text").glob("*Flacc*"))
seat += greek((C / "plato/text/tlg015-Ἵππαρχος.txt").read_text(encoding="utf-8"))
seat += greek(pathlib.Path("/home/claude/repos/revelationfirst-com/unfolding/notebook/work/philip/PHILIP-GREEK-v0.1.md").read_text(encoding="utf-8"))
doc = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
qs = [q for q in re.findall(r"\"([^\"]+)\"", doc) if len(greek(q)) >= 6]
bad = [q for q in qs if any(greek(part) not in seat for part in q.split("…") if len(greek(part)) >= 6)]   # an ellipsis checks each part
print(f"{len(qs)} Greek quotations; {len(qs) - len(bad)} verified against seat")
for q in bad: print("NOT FOUND:", q[:120])
sys.exit(1 if bad else 0)
