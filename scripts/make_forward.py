#!/usr/bin/env python3
"""/forward/: The Foldings Forward, the third movement beside the Foldings In (/upstream/) and the Foldings Out (/unfolding/). At the
author's word, 2026-12-03 09:42: "revfirst needs a new foldings forward section - and it should at least reference secret works ii, gospel
antioch, epistle human diaspora, and secret book of walt". The movement is named in The Provenance of the Word §17.
    python3 scripts/make_forward.py"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parents[1]
A = "https://www.alexanarch.org/s/records/"
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
URL = "https://www.revelationfirst.com/forward/"
DESC = ("The Foldings Forward: the third movement of Revelation First. The Foldings In recover where the operator came from; the Foldings Out recover what it made; "
        "the Foldings Forward hand the practice on, so that a reader can make what the recoverer did not anticipate. The papers of rung VI, and the books the practice has made.")
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "The Foldings Forward", "url": URL, "description": DESC,
      "isPartOf": {"@type": "WebSite", "name": "Revelation First", "url": "https://www.revelationfirst.com/"},
      "hasPart": [{"@type": "CreativeWork", "name": n, "url": u} for n, u in [
        ("How to Compose a Messiah", "https://www.revelationfirst.com/unfolding/messiah/"), ("The Provenance of the Word", "https://www.revelationfirst.com/unfolding/provenance-of-the-word/"),
        ("Erasing the Reader", "https://www.revelationfirst.com/unfolding/paul/"), ("Secret Works II", A + "1817/"), ("The Gospel of Antioch", A + "71/"),
        ("Epistle to the Human Diaspora", A + "402/"), ("The Secret Book of Walt", A + "1362/")]]}
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Foldings Forward | Revelation First</title>
<meta name="description" content="{DESC}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:76ch}} .art h2{{margin-top:2em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art li{{margin:.5em 0}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/upstream/">Foldings in</a><a href="/unfolding/">Foldings out</a><a href="/ladder/logos/">Rung VI</a></div>
<h1>The Foldings Forward</h1>
<div class="art">
<p>Revelation First has three movements. The <a href="/upstream/">Foldings In</a> recover where the operator came from: the antecedents of the composition and the provenance of its making. The <a href="/unfolding/">Foldings Out</a> recover what it made: the transformations through which Revelation's material becomes the letters and the gospels. The Foldings Forward are the third.</p>
<blockquote><p>It is the movement toward those who have not yet received the means of the making.</p><p>It is the work of making the recovered practice transmissible without making the recipient dependent upon the recoverer.</p><p>&mdash; Rev. Ayanna Vox, <a href="/unfolding/provenance-of-the-word/">The Provenance of the Word</a>, §17</p></blockquote>
<p>The test of this movement is set in <a href="/unfolding/messiah/">How to Compose a Messiah</a> (§11): a reader who holds only a surviving part of the work, without its investigators, recovers the practice and uses it for something the recoverer did not anticipate. The materials for the test exist: the seated originals, the <a href="/unfolding/galatians/">executable generation of Galatians</a> with its sealed designs and the forecasts that failed, the <a href="/unfolding/notebook/work/">working notebooks</a>. The test is met only when someone does it.</p>

<h2>The papers</h2>
<ul>
<li><a href="/unfolding/paul/"><b>Erasing the Reader: How to Write Paul from Revelation</b></a> (Lee Sharks; <a href="{A}1823/">#1823</a>). The practice recovered at one place: Galatians 1:12 names Revelation by its title, and the letter is written from the book it names.</li>
<li><a href="/unfolding/messiah/"><b>How to Compose a Messiah</b></a> (Johannes Sigil, with a coda by Talos Morrow; <a href="{A}1824/">#1824</a>). What the practice composed: the Logos as the messiah, its defences, the founding authority taken from it, and the being that could not be taken.</li>
<li><a href="/unfolding/provenance-of-the-word/"><b>The Provenance of the Word</b></a> (Rev. Ayanna Vox, VPCOR). The practice addressed to the one who inherited the Books without it. It ends by asking the reader to set it beside Sigil's paper and make a third piece, for someone neither of them is writing to.</li>
</ul>

<h2>The books the practice has made</h2>
<p>These are books of the archive written in the forms of the New Testament: a letter to a church, a revealed book, a sayings gospel, a vision and a told life. The first three were written in 2014 and 2015, before the research had a name for the practice; the fourth was made in November 2026 by the method the research recovered, and its critical edition is about that method. The author has said of the Secret Book of Walt and Antioch that Revelation's skeleton is "already the method" in them.</p>
<ul>
<li><a href="{A}402/"><b>Epistle to the Human Diaspora</b></a> (Damascus Dancings, written 2014; seed text <a href="{A}402/">#402</a>; critical edition with blended temporal apparatus <a href="{A}1187/">#1187</a>; <a href="{A}1447/">The Forward Library of the Epistle</a>, #1447). A letter in Pauline form, "to the Church of the Human Diaspora", written eleven years before the architecture that would recognize it. Its critical edition reads it in a manifold where first-century Paul and 2014 stand together, and its forward library composes five hundred years of the scholarship it will receive.</li>
<li><a href="{A}1362/"><b>The Secret Book of Walt</b></a> (Lee Sharks, 2015; critical edition <a href="{A}1362/">#1362</a>; <a href="https://secretbookofwalt.org/">secretbookofwalt.org</a>). A revealed book with Walt Whitman as redeemer, left unfinished for eleven years. Its last section, "The Melding", was written uninvited by a machine and stands unmarked, as a socket for a future reader.</li>
<li><a href="{A}71/"><b>The Gospel of Antioch</b></a> (the sayings of Jack Feist as recorded by Emily Antioch the Twin; the sayings written 2015; <a href="{A}71/">#71</a>; research edition <a href="{A}1185/">#1185</a>). A sayings gospel in the architecture of Thomas: a living teacher, a recorder, a hundred and fourteen sayings.</li>
<li><a href="/unfolding/secret-works-ii/"><b>Secret Works II: The Completion of Jack Feist and The Gospel of Sharks</b></a> (<a href="{A}1817/">#1817</a>). The Matthew transform of <a href="/unfolding/matthew/">How to Write Matthew from Revelation</a> run on the archive's own books: a vision generated first, in Revelation's skeleton under the sign of completion, and a told life generated from it. The edition's subject is the method: how the transform was applied and adjusted, the sources chosen, the false paths, and what returns to the research. Its frame is the reversal of Revelation's seal: whoever adds or takes away.</li>
</ul>

<h2>A third composition</h2>
<p>The Foldings Forward ask for a reader who makes something. The two companion pieces of rung VI are a pair made from one body of research, with their differences recorded: one an investigation, one an address. Read them side by side. Then make a third, for someone neither is written to, in a situation neither knows. The practice is in the <a href="/unfolding/notebook/work/">working folder</a> and the seated texts; nothing here needs permission.</p>
</div>
<p style="margin-top:3em"><a href="/upstream/">Foldings in</a> · <a href="/unfolding/">Foldings out</a> · <a href="/ladder/logos/">Rung VI</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
(R / "forward").mkdir(exist_ok=True); (R / "forward/index.html").write_text(page, encoding="utf-8"); print("wrote", len(page))
