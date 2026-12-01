"""Print the seated Greek of named spans, for reading episodes whole."""
import pathlib as _pl, sys as _sy; _sy.path.insert(0, str(next(p for p in _pl.Path(globals().get("__file__") or _pl.Path.cwd() / "_").resolve().parents if (p / "paths.py").exists()))); from paths import CORPORA as _CORP  # where the corpora are: see paths.py
import re, glob, sys
C = _CORP+"/"
SW = {"Gen":"001","Exod":"002","Num":"004","Ps":"027","Isa":"048","Jer":"049","Ezek":"053","Dan":"057","Hos":"036","Mic":"038","Jonah":"041","Zech":"046","3Kgdms":"013"}
def lxx(b):
    d = {}
    for l in open(glob.glob(C + f"lxx-swete/text/tlg{SW[b]}-*.txt")[0], encoding="utf-8"):
        if "\t" in l:
            r, t = l.rstrip("\n").split("\t", 1); m = re.search(r"(\d+):(\d+)$", r)
            if m: d[(int(m[1]), int(m[2]))] = " ".join(w for w in t.split() if any(0x300 <= ord(c) <= 0x36f for c in __import__("unicodedata").normalize("NFD", w)) or not re.search(r"[A-Za-z0-9\]]", w))
    return d
def nt(b):
    d = {}
    for l in open(C + f"gnt-nestle1904/text/{b}.txt", encoding="utf-8"):
        r, t = l.rstrip("\n").split("\t", 1); c, v = r.split(" ")[1].split(":"); d[(int(c), int(v))] = t
    return d
def show(book, spec):
    d = nt(book) if book in ("Matt", "Rev") else lxx(book)
    c1, v1, c2, v2 = re.match(r"(\d+):(\d+)-(?:(\d+):)?(\d+)", spec).groups()
    c2 = c2 or c1
    for k in sorted(d):
        if (int(c1), int(v1)) <= k <= (int(c2), int(v2)): print(f"{book} {k[0]}:{k[1]}  {d[k]}")
for a in sys.argv[1:]:
    b, s = a.split(" ", 1); show(b, s); print()
