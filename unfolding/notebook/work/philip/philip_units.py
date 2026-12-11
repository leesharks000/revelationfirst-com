#!/usr/bin/env python3
"""Split NHC II,3 (the Gospel according to Philip) into the units the seated
transcription marks, keeping the manuscript line numbers of the seat file.

Source: alexanarch data/corpora/nag-hammadi/text/{ascii-marcion,coptic}/
nhc-ii-the-gospel-of-philip.txt (Konvicka/Marcion, GPL-2.0; seat EA-CORPORA-02/15).
The seat marks unit openings with %14 (the transcription's paragraph sign);
the closing title is marked @10. Line numbers are lines of the seat file
(line 5 is the first line of text, NHC II 51,29).

Usage:
  philip_units.py <alexanarch root> list            # unit, lines, length
  philip_units.py <alexanarch root> ascii A B       # running ASCII text of units A..B
  philip_units.py <alexanarch root> coptic A B      # running Unicode Coptic of units A..B
  philip_units.py <alexanarch root> json OUT        # all units, both layers, to OUT
The Coptic layers stay under GPL-2.0; this script is CC BY 4.0.
"""
import json, re, sys
from pathlib import Path

REL = "data/corpora/nag-hammadi/text/{}/nhc-ii-the-gospel-of-philip.txt"


def load(root, layer):
    lines = Path(root, REL.format(layer)).read_text(encoding="utf-8").split("\n")
    return lines


def units(lines):
    """Return [(n, first_line, last_line, raw_text)] split at %14."""
    out, cur, start = [], [], None
    for i, ln in enumerate(lines, 1):
        if ln.startswith("#") or not ln.strip():
            continue
        parts = ln.split("%14")
        for k, p in enumerate(parts):
            if k > 0:  # a marker before this part opens a new unit
                if cur:
                    out.append((start, last, cur))
                cur, start = [], i
            if start is None:
                start = i
            cur.append(p)
            last = i
        # line join: keep a hyphen marker for word breaks
        cur.append("\n")
    if cur:
        out.append((start, last, cur))
    out = [u for u in out if "".join(u[2]).strip()]  # the opening marker leaves an empty unit
    res = []
    for n, (a, b, chunks) in enumerate(out, 1):
        raw = "".join(chunks)
        res.append((n, a, b, raw))
    return res


def running(raw):
    """Join manuscript lines: a line ending in '-' joins the next word."""
    t = re.sub(r"-\n", "", raw)
    t = t.replace("\n", " ")
    t = re.sub(r" {2,}", "  ", t).strip()
    return t


def main():
    root, cmd = sys.argv[1], sys.argv[2]
    asc = units(load(root, "ascii-marcion"))
    cop = units(load(root, "coptic"))
    assert len(asc) == len(cop), (len(asc), len(cop))
    if cmd == "list":
        for (n, a, b, raw) in asc:
            print(n, a, b, len(running(raw)))
    elif cmd in ("ascii", "coptic"):
        src = asc if cmd == "ascii" else cop
        A, B = int(sys.argv[3]), int(sys.argv[4])
        for (n, a, b, raw) in src[A - 1:B]:
            print(f"[{n}] ll.{a}-{b}: {running(raw)}\n")
    elif cmd == "json":
        data = [{"unit": n, "lines": [a, b], "ascii": running(r1), "coptic": running(r2)}
                for (n, a, b, r1), (_, _, _, r2) in zip(asc, cop)]
        Path(sys.argv[3]).write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(data), "units")


if __name__ == "__main__":
    main()
