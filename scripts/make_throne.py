#!/usr/bin/env python3
"""/unfolding/throne/: "Revelation from the throne outward", the whole book as one tree read down from the throne room, the parallel parts
side by side (made 2026-11-29 in the working tree, unfolding/notebook/work/feist/REVELATION-DIAGRAM.html), on its own page. 2026-12-01, at the
author's word (06:52): "tbe revelation visual diagram, simultaneous around the throne room : that should go to revfirst". The diagram is
taken as it stands in the working tree; this script adds only the page's metadata, a line of links at the top and the footer's provenance.
The edition it is drawn from (REVELATION-CENTRE-OUT.md) is kept beside it as Markdown.
    python3 scripts/make_throne.py"""
import html, json, pathlib, shutil
R = pathlib.Path(__file__).resolve().parents[1]
W = R / "unfolding/notebook/work/feist"; OUT = R / "unfolding/throne"; OUT.mkdir(parents=True, exist_ok=True)
h = (W / "REVELATION-DIAGRAM.html").read_text(encoding="utf-8")
URL = "https://www.revelationfirst.com/unfolding/throne/"
TITLE = "Revelation from the throne outward"
DESC = ("The whole of Revelation as one tree, read down from the throne room: the five places of the room (on the throne, in the midst, around, before, out of it), "
        "then the seals, trumpets and bowls side by side as each leaves the room from a different place, the pauses, the two witnesses, the Lamb's side and the dragon's side, "
        "the great city, what is under, and the centre come down. Each box carries its verses. Compressed from the Greek of Nestle 1904; a map, not a translation.")
ld = {"@context": "https://schema.org", "@type": "CreativeWork", "name": TITLE, "url": URL, "description": DESC,
      "author": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "dateCreated": "2026-11-29", "datePublished": "2026-12-01", "inLanguage": "en", "license": "https://creativecommons.org/licenses/by/4.0/",
      "isPartOf": {"@type": "WebSite", "name": "Revelation First", "url": "https://www.revelationfirst.com/"},
      "about": {"@type": "Book", "name": "Revelation", "alternateName": "Apocalypse of John"},
      "isBasedOn": {"@type": "CreativeWork", "name": "Revelation from the centre outward (working edition, 2026-11-29)", "url": "https://www.revelationfirst.com/unfolding/throne/REVELATION-CENTRE-OUT.md"},
      "creativeWorkStatus": "working draft"}
HEAD = (f'<link rel="canonical" href="{URL}"><meta name="description" content="{html.escape(DESC)}">'
        f'<meta property="og:title" content="{TITLE}"><meta property="og:url" content="{URL}"><meta property="og:description" content="{html.escape(DESC)}">'
        f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')
assert h.count("</head>") == 1 and h.count("<main>") == 1 and h.count("<footer>") == 1
h = h.replace("</head>", HEAD + "</head>")
NAV = ('<p class="intro" style="font-size:13px;margin:0 0 18px"><a href="/unfolding/">← The unfoldings</a> · '
       '<a href="/unfolding/throne/REVELATION-CENTRE-OUT.md">the edition it is drawn from, centre outward, in a line and as a tree (Markdown)</a> · '
       '<a href="/unfolding/matthew/">How to Write Matthew from Revelation</a></p>')
h = h.replace("<main>", "<main>" + NAV)
a = h.index("<footer>"); b = h.index("</footer>") + 9
h = h[:a] + ("<footer>Compressed from the Greek of Nestle 1904 as seated in the archive. It is a map and not a translation. Made 29 November 2026 at Lee Sharks's word "
             "(“it almost needs to be arranged as a tree - throne.room, then split parallel layers side by side”), in the working tree of The Unfolding Map "
             "(<a href=\"/unfolding/notebook/work/feist/REVELATION-DIAGRAM\">its working copy</a>); on its own page 1 December 2026. Working draft. CC BY 4.0.</footer>") + h[b:]
(OUT / "index.html").write_text(h, encoding="utf-8")
shutil.copyfile(W / "REVELATION-CENTRE-OUT.md", OUT / "REVELATION-CENTRE-OUT.md")
print(OUT / "index.html", len(h))
