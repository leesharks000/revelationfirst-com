#!/usr/bin/env python3
"""Assemble PHILIP-GREEK-v0.1.md: the head, the frame's prescript, each unit
(the Coptic as seated, the Greek, the English, the notes), and the frame's
closing once the body is complete.

Inputs: body/HEAD.md; body/units-*.md (blocks "### N", "G:", "E:", "N:");
PHILIP-FRAME-v0.1.md (§4.1, §4.2, §4.3); the seated Coptic, through
philip_units.py. Usage: make_philip_greek.py <alexanarch root>
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import philip_units as PU  # noqa: E402

OUT = HERE / "PHILIP-GREEK-v0.1.md"
TOTAL = 97


def frame_quotes(section):
    s = (HERE / "PHILIP-FRAME-v0.1.md").read_text(encoding="utf-8")
    m = re.search(r"^### " + re.escape(section) + r".*?\n(.*?)(?=^### |^## )", s, re.S | re.M)
    return [ln for ln in m.group(1).split("\n") if ln.startswith("> ")]


def show(coptic):
    """Print the seated Coptic legibly; the seat file is unchanged.
    \\X + U+0305 -> X + U+0305 (the supralinear stroke without the escape);
    / -> U+02BC (the mark the seat records after a consonant);
    I+ -> I + U+0308 (the trema); @10 title lines are left to the colophon."""
    t = coptic.replace("\\", "")
    t = t.replace("/", "\u02bc")
    t = re.sub(r"ⲓ\+", "ⲓ\u0308", t).replace("+", "\u0308")
    t = re.sub(r"\s*@10.*$", "", t)
    return re.sub(r" {2,}", " · ", t).strip()


def read_units():
    units = {}
    for f in sorted((HERE / "body").glob("units-*.md")):
        for block in re.split(r"^### ", f.read_text(encoding="utf-8"), flags=re.M)[1:]:
            head, _, rest = block.partition("\n")
            n = int(head.strip())
            g = re.search(r"^G: (.*)$", rest, re.M).group(1).strip()
            e = re.search(r"^E: (.*)$", rest, re.M).group(1).strip()
            notes = rest.split("\nN:\n", 1)[1].strip() if "\nN:\n" in rest else ""
            assert n not in units, f"unit {n} twice"
            units[n] = (g, e, notes)
    return units


def main():
    root = sys.argv[1]
    cop = PU.units(PU.load(root, "coptic"))
    assert len(cop) == TOTAL, len(cop)
    units = read_units()
    done = sorted(units)
    out = [(HERE / "body" / "HEAD.md").read_text(encoding="utf-8").rstrip(), ""]
    out += ["## 4. Stage", "",
            f"Units composed: {len(done)} of {TOTAL} ({done[0]}–{done[-1]})." if done else "None yet.",
            ("The body is complete: the closing (frame §4.2) and the colophon follow unit 97."
             if len(done) == TOTAL else
             "Units not yet composed are not printed. The closing (frame §4.2) follows unit 97 when the body is complete."), ""]
    out += ["## 5. The letter", "", "### The prescript (frame §4.1)", ""] + frame_quotes("4.1") + [""]
    for n in done:
        _, a, b, raw = cop[n - 1]
        g, e, notes = units[n]
        out += [f"### {n} · ll. {a}–{b}", "",
                "**Coptic.** " + show(PU.running(raw)), "",
                "**Greek.** " + g, "",
                "**English.** " + e, ""]
        if notes:
            out += [notes, ""]
    if len(done) == TOTAL:
        out += ["### The closing (frame §4.2)", ""] + frame_quotes("4.2") + [""]
        out += ["### The colophon (frame §4.3)", "",
                "ⲡⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲡⲕⲁⲧⲁ ⲫⲓⲗⲓⲡⲡⲟⲥ · τὸ εὐαγγέλιον τὸ κατὰ Φίλιππον · *the gospel according to Philip*", ""]
    OUT.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(OUT.name, len(done), "units", OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
