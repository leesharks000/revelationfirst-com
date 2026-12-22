#!/usr/bin/env python3
"""Revelation read backwards: build the edition from Nestle 1904 and the unit map.

The units are contiguous spans of the source, each keeping its words in their
source order; the edition runs the units in reverse. No word is added, none is
taken away: the build checks that the edition's words are the source's words,
each used once, and that reading the units back in reverse restores the source.

    python3 build_reversed.py <Rev.txt from gnt-nestle1904> <outdir>
"""
import html, json, re, sys, hashlib, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

verses = []
for line in SRC.read_text(encoding="utf-8").splitlines():
    if not line.strip(): continue
    ref, text = line.split("\t", 1)
    verses.append((ref.split(" ", 1)[1], text.split()))
index = {r: i for i, (r, _) in enumerate(verses)}
PUNCT = ",.·;"
strip = lambda t: t.strip(PUNCT)

joins, splits = set(), {}
for raw in (HERE / "units.spec").read_text(encoding="utf-8").splitlines():
    s = raw.strip()
    if not s or s.startswith("#"): continue
    if s.startswith("J "): joins.add(s[2:].strip()); continue
    assert s.startswith("S "), s
    ref, words = s[2:].split("|", 1); ref = ref.strip(); want = [strip(w) for w in words.split()]
    toks = [strip(t) for t in verses[index[ref]][1]]
    hits = [k for k in range(len(toks)) if toks[k:k + len(want)] == want]
    assert len(hits) == 1, (ref, words, hits)
    assert hits[0] > 0, (ref, words, "a split at the verse's first word is a join's absence, not a split")
    splits.setdefault(ref, set()).add(hits[0])

for r in joins: assert r in index, r
for r in splits: assert r in index, r

# unit starts over the flat token stream
starts = []
for vi, (ref, toks) in enumerate(verses):
    if ref not in joins: starts.append((vi, 0))
    for k in sorted(splits.get(ref, ())): starts.append((vi, k))
assert starts[0] == (0, 0)

flat = [(vi, k) for vi, (_, toks) in enumerate(verses) for k in range(len(toks))]
pos = {p: i for i, p in enumerate(flat)}
cut = sorted(pos[s] for s in starts) + [len(flat)]

def label(vi, k0, k1):
    """1:1, or 1:1a for a part of a verse (parts lettered in source order)."""
    ref, toks = verses[vi]
    parts = sorted({0, *splits.get(ref, ())} if ref not in joins else splits.get(ref, set()) | {0})
    if len(parts) == 1 and k0 == 0 and k1 == len(toks): return ref
    i = max(j for j, p in enumerate(parts) if p <= k0)
    return ref + "abcdefghij"[i]

units = []
for u in range(len(cut) - 1):
    span = flat[cut[u]:cut[u + 1]]
    pieces = []  # per verse: (vi, k0, k1)
    for vi, k in span:
        if pieces and pieces[-1][0] == vi: pieces[-1][2] = k + 1
        else: pieces.append([vi, k, k + 1])
    words = [verses[vi][1][k] for vi, k in span]
    labels = [label(vi, k0, k1) for vi, k0, k1 in pieces]
    kind = ("verses joined" if len(pieces) > 1 else ("part of a verse" if labels[0][-1].isalpha() else "whole verse"))
    units.append({"source": labels, "source_label": labels[0] if len(labels) == 1 else f"{labels[0]}–{labels[-1]}",
                  "kind": kind, "words": len(words), "text": " ".join(words)})

EN = {}
for line in (HERE / "en.tsv").read_text(encoding="utf-8").splitlines():
    k, v = line.split("\t", 1); assert k not in EN, k; EN[k] = v
for u in units: u["en"] = EN[u["source_label"]]
assert len(EN) == len(units)
edition = list(reversed(units))
for n, u in enumerate(edition, 1): u["n"] = n

# checks: nothing added, nothing taken away; the reverse restores the source
src_words = [t for _, toks in verses for t in toks]
ed_words = [t for u in edition for t in u["text"].split()]
assert sorted(src_words) == sorted(ed_words) and len(src_words) == len(ed_words)
assert [t for u in reversed(edition) for t in u["text"].split()] == src_words
assert edition[0]["source_label"] == "22:21", edition[0]
assert edition[-1]["text"].startswith("Ἀποκάλυψις Ἰησοῦ Χριστοῦ"), edition[-1]

# where each source verse went
where = {}
for u in edition:
    for lab in u["source"]:
        ref = re.sub(r"[a-j]$", "", lab)
        where.setdefault(ref, []).append({"part": lab, "n": u["n"], "unit": u["source_label"], "kind": u["kind"]})
compare = [{"ref": ref, "text": " ".join(toks), "parts": sorted(where[ref], key=lambda x: x["part"])} for ref, toks in verses]

stats = {"source_verses": len(verses), "source_words": len(src_words), "units": len(edition),
         "whole_verses": sum(u["kind"] == "whole verse" for u in edition),
         "parts_of_verses": sum(u["kind"] == "part of a verse" for u in edition),
         "joined_units": sum(u["kind"] == "verses joined" for u in edition),
         "verses_divided": sum(1 for c in compare if len({p["part"] for p in c["parts"]}) > 1),
         "spec_sha256": hashlib.sha256((HERE / "units.spec").read_bytes()).hexdigest(),
         "source_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest()}
data = {"title": "Revelation Last: Revelation Recomposed from End to Beginning, Nothing Added and Nothing Taken Away", "designation": "EA-REVFIRST-LAST-01", "author": "Jack Feist (a heteronym of Lee Sharks)", "venue": "Grammata: Journal of Operative Philology", "status": "deposited in Alexanarch (see the record)",
        "source": "Nestle 1904 (Rev), as seated in the Alexanarch corpora (gnt-nestle1904)",
        "english": "Facing English in the voice of Jack Feist, of the Gospel of Antioch: plain, present, spoken; one English unit for each Greek unit, translating that unit and no more.",
        "rule": "Every word of the source appears once and only once; nothing is added and nothing taken away. The book is divided into units, each a contiguous span keeping its words in the source's order, and the units run in reverse. A unit is the smallest span that can stand where reversal puts it: a narrated act, a seeing, a description, or a speech with the words that introduce it. Speeches, hymns and the seven letters are not reversed inside; the letters are reversed against each other.",
        "stats": stats, "edition": edition, "compare": compare}
(OUT / "reversed.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

md = ["# Revelation Last: Revelation Recomposed from End to Beginning, Nothing Added and Nothing Taken Away", "", "*Jack Feist · Grammata: Journal of Operative Philology · EA-REVFIRST-LAST-01 · Nestle 1904, with facing English · 15 December 2026 · CC BY 4.0*", "",
      data["rule"], "", data["english"], "", f"{stats['source_words']} words, {stats['source_verses']} verses, {stats['units']} units: "
      f"{stats['whole_verses']} whole verses, {stats['parts_of_verses']} parts of verses, {stats['joined_units']} spans of joined verses. "
      f"{stats['verses_divided']} verses are divided.", "", "## The text", ""]
for u in edition: md += [f"{u['n']}. ⟨{u['source_label']}⟩ {u['text']}", "", f"    {u['en']}", ""]
md += ["", "## By the source verse", "", "| Verse | Its parts in the edition |", "| --- | --- |"]
for c in compare:
    md.append(f"| {c['ref']} | " + "; ".join(f"{p['part']} → {p['n']}" for p in c["parts"]) + " |")
(OUT / "REVELATION-LAST.md").write_text("\n".join(md) + "\n", encoding="utf-8")
print(json.dumps(stats, ensure_ascii=False))

# the page
E = html.escape
def vid(ref): return "v-" + ref.replace(":", "-")
body = []
body.append('<p><a href="/library/">Library</a> · Revelation Last · EA-REVFIRST-LAST-01</p>')
body.append('<h1>Revelation Last</h1><p class="sub"><em>Revelation Recomposed from End to Beginning, Nothing Added and Nothing Taken Away</em></p>')
body.append('<p><strong>Jack Feist · Grammata: Journal of Operative Philology · EA-REVFIRST-LAST-01 · 15 December 2026</strong><br>'
            'Recomposed from Nestle 1904, with facing English. Jack Feist is a heteronym of Lee Sharks. Set by TACHYON (Claude, Anthropic). <span id="record">The record: <a href="https://www.alexanarch.org/s/records/RECORD_N/">Alexanarch #RECORD_N</a>.</span></p>')
body.append(f'<p>{E(data["rule"])}</p>')
body.append(f'<p>{E(data["english"])}</p>')
body.append(f'<p>It begins with the book\'s last words and ends with its first: Ἀποκάλυψις Ἰησοῦ Χριστοῦ. '
            f'{stats["source_words"]} words in {stats["source_verses"]} verses become {stats["units"]} units: '
            f'{stats["whole_verses"]} whole verses, {stats["parts_of_verses"]} parts of verses, and {stats["joined_units"]} spans of joined verses. '
            f'{stats["verses_divided"]} verses are divided. The build checks that every word of the source stands here once, and that reading the units back in reverse restores the source exactly.</p>')
body.append('<p class="nav"><a href="#text">The text</a> · <a href="#compare">By the source verse</a> · '
            '<a href="reversed.json">Data · JSON</a> · <a href="REVELATION-LAST.md">Markdown</a> · '
            '<a href="/unfolding/notebook/work/reversed/units.spec">The unit map</a> · <a href="/revelation-as-a-play/">Its companion, the same text run forward: Revelation as a Play</a></p>')
body.append('<h2 id="text">The text</h2><ol class="rev">')
for u in edition:
    refs = " ".join(f'<a href="#{vid(re.sub(r"[a-j]$", "", s))}">{E(s)}</a>' for s in u["source"])
    body.append(f'<li id="u-{u["n"]}" value="{u["n"]}"><span class="src">{refs}</span><div class="face"><p lang="grc">{E(u["text"])}</p><p lang="en">{E(u["en"])}</p></div></li>')
body.append('</ol>')
body.append('<h2 id="compare">By the source verse</h2><p>Each verse of Nestle 1904 in its own order, with the places its parts now stand. '
            'A verse in one unit stands whole; a divided verse shows each part (a, b, c…) and where it went; a verse joined to its neighbours stands with them.</p>')
body.append('<table class="cmp"><thead><tr><th>Verse</th><th>Nestle 1904</th><th>In the edition</th></tr></thead><tbody>')
for c in compare:
    parts = "<br>".join(f'<a href="#u-{p["n"]}">{E(p["part"])} → {p["n"]}</a>' + (f' <small>({E(p["unit"])})</small>' if p["kind"] == "verses joined" else "") for p in c["parts"])
    body.append(f'<tr id="{vid(c["ref"])}"><td>{E(c["ref"])}</td><td lang="grc">{E(c["text"])}</td><td>{parts}</td></tr>')
body.append('</tbody></table>')
body.append('<p class="rf-rights">The recomposition: © 2026 Lee Sharks, CC BY 4.0. The Greek text: Nestle 1904, public domain.</p>')
RECORD_N = sys.argv[3] if len(sys.argv) > 3 else None
if not RECORD_N: body = [x.replace(' <span id="record">The record: <a href="https://www.alexanarch.org/s/records/RECORD_N/">Alexanarch #RECORD_N</a>.</span>', "") for x in body]
else: body = [x.replace("RECORD_N", RECORD_N) for x in body]
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">\n'
        '<title>Revelation Last | Revelation First</title>\n'
        '<link rel="canonical" href="https://www.revelationfirst.com/revelation-last/">\n'
        '<meta name="description" content="Revelation Last (Jack Feist; EA-REVFIRST-LAST-01): Revelation recomposed to read backwards, from its last words to its first, in the Greek of Nestle 1904 with facing English in the voice of Jack Feist: no word added or taken away, every unit traceable to its verse.">\n'
        '<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="stylesheet" href="/assets/type.css"><link rel="stylesheet" href="/assets/reading-surface.css">\n'
        '<style>ol.rev{padding-left:3.2em}ol.rev li{margin:.9em 0;line-height:1.55}.face{display:grid;grid-template-columns:1fr 1fr;gap:1.4em}.face p{margin:.2em 0}@media(max-width:700px){.face{grid-template-columns:1fr;gap:.2em}}.src{font-size:.78em;opacity:.7;margin-right:.4em}.src a{text-decoration:none}'
        '[lang=grc]{font-family:"Gentium Plus","Cardo","Times New Roman",serif}table.cmp{border-collapse:collapse;width:100%;font-size:.92em}'
        'table.cmp td,table.cmp th{vertical-align:top;text-align:left;padding:.45rem;border-bottom:1px solid #ccc}table.cmp td:first-child{white-space:nowrap}'
        'table.cmp td:last-child{white-space:nowrap}.nav a{margin-right:.2em}:target{background:#fff3b0}</style>\n'
        '</head><body class="rf-library">\n<header class="rf-mast"><a class="rf-skip" href="#rf-start">Skip to content</a><div class="rf-mast-inner">'
        '<a class="rf-wordmark" href="/">✦ &nbsp; Revelation First</a><nav aria-label="Primary navigation"><a href="/testament/">Testament editions</a>'
        '<a href="/relations/">Composition</a><a href="/library/">Library</a></nav></div></header>\n<main id="rf-start" tabindex="-1">\n'
        + "\n".join(body) + "\n</main></body></html>\n")
(OUT / "index.html").write_text(page, encoding="utf-8")
