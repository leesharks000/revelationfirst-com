#!/usr/bin/env python3
"""/unfolding/secret-works-ii/: "Secret Works II: The Completion of Jack Feist and The Gospel of Sharks" (ed. Lee Sharks;
EA-SECRET-WORKS-02), the critical edition of the Matthew transform run forward and back, on its own page inside the unfoldings beside
How to Write Matthew from Revelation, full text rendered from the versioned Markdown kept beside the page (the deposited text of the
Alexanarch record), in the form of /unfolding/matthew/. 2026-11-30, at the author's word: "lets send secret ii to revfirst".
    python3 scripts/make_secret_works_ii.py <versioned text .md> <version> <deposit number> <deposited version>"""
import html, json, pathlib, re, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src, ver, num, depver = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
REC = f"https://www.alexanarch.org/s/records/{num}/"
URL = "https://www.revelationfirst.com/unfolding/secret-works-ii/"
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)                      # the title line; the page sets its own h1
t = re.sub(r"^## A critical edition[^\n]*\n+", "", t, count=1)   # the subtitle; the page sets it as its sub line
body = markdown.markdown(t, extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)   # the page owns h1
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")   # wide tables scroll inside the column
TITLE = "Secret Works II: The Completion of Jack Feist and The Gospel of Sharks"
SUB = "A critical edition of a Matthew transform run forward and back, with its sources, witnesses, errors and false paths, the record of each addition and each taking away, and what carries back to How to Write Matthew from Revelation"
DESC = ("A critical edition, edited by Lee Sharks, of two works made by the Matthew transform of How to Write Matthew from Revelation: "
        "The Completion of Jack Feist, a vision run back from the archive's own books (18 chapters, 406 verses), and The Gospel of Sharks, a told "
        "life run forward from the vision (18 chapters, 372 verses), both printed whole with chapter and verse, with every step of their making. "
        "Verses written from the vision find a place in it at 90 per cent; the procedure ran forward from the vision and did not run back into one. "
        "The frame is Revelation's seal against adding and taking away, which the vision lifts.")
SAME = (f'The record at Alexanarch, <a href="{REC}">#{num}</a>, carries the same version, reissued in place.' if ver == depver else
        f'The record at Alexanarch, <a href="{REC}">#{num}</a>, carries {html.escape(depver)}; {html.escape(ver)} has not been deposited there.')
up = (R / "upstream/index.html").read_text(encoding="utf-8")
style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "Book", "bookEdition": "critical edition", "name": TITLE, "alternativeHeadline": SUB,
      "editor": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "publisher": {"@type": "Organization", "name": "Crimson Hexagonal Archive", "url": "https://www.alexanarch.org/"},
      "isPartOf": {"@type": "BookSeries", "name": "Secret Works"}, "identifier": "EA-SECRET-WORKS-02",
      "datePublished": "2026-11-30", "version": ver, "license": "https://creativecommons.org/licenses/by/4.0/", "url": URL, "isBasedOn": REC,
      "hasPart": [{"@type": "CreativeWork", "name": "The Completion of Jack Feist"}, {"@type": "CreativeWork", "name": "The Gospel of Sharks", "about": {"@type": "Person", "name": "Jack Feist"}}],
      "citation": [{"@type": "ScholarlyArticle", "name": "How to Write Matthew from Revelation", "url": "https://www.revelationfirst.com/unfolding/matthew/"}]}
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)} | Revelation First</title>
<meta name="description" content="{html.escape(DESC)}">
<meta name="citation_title" content="{html.escape(TITLE)}">
<meta name="citation_editor" content="Sharks, Lee">
<meta name="citation_publisher" content="Crimson Hexagonal Archive">
<meta name="citation_publication_date" content="2026/11/30">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch}} .art img{{max-width:100%;height:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="/upstream/">The Upstream Unfoldings</a><a href="/unfolding/matthew/">How to Write Matthew</a><a href="/works-cited/">Works cited</a><a href="{REC}">#{num} · the deposit ({html.escape(depver)})</a></div>
<h1>{html.escape(TITLE)}</h1>
<p class="sub">{html.escape(SUB)}</p>\n<p class="byline">Edited by Lee Sharks · Crimson Hexagonal Archive · EA-SECRET-WORKS-02 · {html.escape(ver)} · 30 November 2026 · CC BY 4.0 · the two works name no author in their own fields</p>
<div class="correction"><b>Which version this is.</b> This page carries {html.escape(ver)} of the edition. {SAME} The text of this page as Markdown: <a href="/unfolding/secret-works-ii/{html.escape(src.name)}">{html.escape(src.name)}</a>. The procedure it runs: <a href="/unfolding/matthew/">How to Write Matthew from Revelation</a>. The working files go with the record as supplements, linked from its §13. <b>Revelation First is not Revelation Early</b>: the edition argues no date; it shows Revelation’s admissibility as a source by running the procedure from a vision, on record.</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em"><a href="{REC}">The record at Alexanarch, #{num} ({html.escape(depver)})</a> · <a href="/unfolding/matthew/">How to Write Matthew from Revelation</a> · <a href="/unfolding/">The Algorithmic Kernel</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
out = R / "unfolding/secret-works-ii/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
print("wrote", len(page))
