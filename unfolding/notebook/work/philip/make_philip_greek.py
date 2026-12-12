#!/usr/bin/env python3
"""Assemble PHILIP-GREEK-v0.1.md: the head, the frame's prescript, each unit
(the Coptic as seated, the Greek, the English, the notes), and the frame's
closing once the body is complete.

Inputs: body/HEAD.md; body/units-*.md (blocks "### N", "G:", "E:", "N:");
PHILIP-FRAME-v0.1.md (§4.1, §4.2, §4.3); the seated Coptic, through
philip_units.py. v0.2: the Greek of each unit is printed in its four layers
(witnessed in bold, rule R marked, received and filled bracketed) by
layers_v02.py, with a count per unit and totals in §4.
Usage: make_philip_greek.py <alexanarch root>
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import philip_units as PU  # noqa: E402
import layers_v02 as LY  # noqa: E402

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
    body, total = [], {"witnessed": 0, "read": 0, "R": 0, "E": 0, "received": 0, "filled": 0}
    for n in done:
        _, a, b, raw = cop[n - 1]
        g, e, notes = units[n]
        mg, cnt = LY.mark(g, PU.running(raw))
        for k in total:
            total[k] += cnt[k]
        body += [f"### {n} · ll. {a}–{b}", "",
                 "**Coptic.** " + show(PU.running(raw)), "",
                 "**Greek.** " + mg, "",
                 "**English.** " + e, "",
                 f"*Layers, in words: witnessed {cnt['witnessed']} · read {cnt['read']} · rule R {cnt['R']} · rule E {cnt['E']} · received {cnt['received']} · filled {cnt['filled']}.*", ""]
        if notes:
            body += [notes, ""]
    allw = sum(total.values())
    pct = lambda k: f"{100 * total[k] / allw:.1f}%"
    out += ["## 4. Stage", "",
            f"Units composed: {len(done)} of {TOTAL} ({done[0]}–{done[-1]})." if done else "None yet.",
            ("The body is complete: the closing (frame §4.2) and the colophon follow unit 97."
             if len(done) == TOTAL else
             "Units not yet composed are not printed. The closing (frame §4.2) follows unit 97 when the body is complete."), "",
            f"The Greek of the body, in words, by layer (§0.1): witnessed {total['witnessed']} ({pct('witnessed')}); "
            f"read {total['read']} ({pct('read')}); chosen by rule R {total['R']} ({pct('R')}); joined by rule E {total['E']}; "
            f"received restorations {total['received']} ({pct('received')}); filled {total['filled']} ({pct('filled')}). "
            f"Total {allw}. The frame is wholly authored and is not counted.", ""]
    out += ["## 5. The letter", "", "### The prescript (frame §4.1)", ""] + frame_quotes("4.1") + [""]
    out += body
    if len(done) == TOTAL:
        out += ["### The closing (frame §4.2)", ""] + frame_quotes("4.2") + [""]
        out += ["### The colophon (frame §4.3)", "",
                "ⲡⲉⲩⲁⲅⲅⲉⲗⲓⲟⲛ ⲡⲕⲁⲧⲁ ⲫⲓⲗⲓⲡⲡⲟⲥ · τὸ εὐαγγέλιον τὸ κατὰ Φίλιππον · *the gospel according to Philip*", ""]
    ver = HERE / "body" / "VERSIONS.md"
    if ver.exists():
        out += [ver.read_text(encoding="utf-8").rstrip(), ""]
    OUT.write_text("\n".join(out).rstrip() + "\n", encoding="utf-8")
    print(OUT.name, len(done), "units", OUT.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
