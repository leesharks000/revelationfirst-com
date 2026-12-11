#!/usr/bin/env python3
"""/unfolding/paul/: "Erasing the Reader: How to Write Paul from Revelation" (Lee Sharks, Grammata: Journal of Operative Philology;
EA-REVFIRST-PAUL-01; Alexanarch #1823) on its own page inside the unfoldings, full text rendered from the deposited text kept beside the
page, in the form of /unfolding/thomas/ (make_thomas.py). 2026-12-02, at the author's word (15:10): "both deposits to revelationfirst".
    python3 scripts/make_paul.py <versioned text .md> <version> <deposit number> <deposited version> [date modified]"""
import html, json, pathlib, re, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src, ver, num, depver = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
MOD = sys.argv[5] if len(sys.argv) > 5 else "2026-12-02"
REC = f"https://www.alexanarch.org/s/records/{num}/"
URL = "https://www.revelationfirst.com/unfolding/paul/"
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)                      # the title line; the page sets its own h1
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
t = prepare(t)                                                   # lists as lists (scripts/md_lists.py)
body = markdown.markdown(re.sub(r"(^[ \t]*(?:[-*+][ \t]+|\d+\.[ \t]+)?|\]:[ \t]+)#(?=\d)", r"\1\\#", t, flags=re.M), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)   # the page owns h1
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")   # wide tables scroll inside the column
TITLE = "Erasing the Reader: How to Write Paul from Revelation"
DESC = ("A paper by Lee Sharks (Grammata: Journal of Operative Philology). Scripture's letters are embedded; the standalone epistle under a commission to churches "
        "first appears in Revelation, which supplies the letters' frame, and the oldest list says Paul followed John. At Gal 1:12 Paul names the source of his gospel by "
        "Revelation's first three words: a letter can cite only a book that exists. Sixteen centuries of commentary saw the words and read them under a condition the book fails. "
        "Galatians is generated from Revelation verse by verse: 139 of 149 verses name a place, residue nine; the sealed tests are reported as they fell.")
SAME = (f'The record at Alexanarch, <a href="{REC}">#{num}</a>, carries the same version.' if ver == depver else
        f'The record at Alexanarch, <a href="{REC}">#{num}</a>, carries {html.escape(depver)}; {html.escape(ver)} has not been deposited there.')
up = (R / "upstream/index.html").read_text(encoding="utf-8")
style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": TITLE, "name": TITLE,
      "author": [{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}],
      "isPartOf": {"@type": "Periodical", "name": "Grammata: Journal of Operative Philology"},
      "datePublished": "2026-12-02", "dateModified": MOD, "version": ver,
      "license": "https://creativecommons.org/licenses/by/4.0/", "url": URL,
      "isBasedOn": REC,
      "about": [{"@type": "CreativeWork", "name": "Epistle to the Galatians"}, {"@type": "CreativeWork", "name": "Revelation"}, {"@type": "Person", "name": "Paul the Apostle"}],
      "citation": "https://www.alexanarch.org/s/records/1822/",
      "disambiguatingDescription": "Revelation First (the priority of Revelation within the formation of the New Testament) is distinct from Revelation Early (a pre-70 date for Revelation). The paper reads Galatians against Revelation whole and the Septuagint, and takes no received date as a premise."}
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
<meta name="citation_author" content="Sharks, Lee">
<meta name="citation_journal_title" content="Grammata: Journal of Operative Philology">
<meta name="citation_publication_date" content="2026/12/02">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch}} .art img{{max-width:100%;height:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="/upstream/">The Upstream Unfoldings</a><a href="/works-cited/">Works cited</a><a href="{REC}">#{num} · the deposit ({html.escape(depver)})</a></div>
<h1>{html.escape(TITLE)}</h1>
<p class="byline">Lee Sharks · <em>Grammata: Journal of Operative Philology</em> · EA-REVFIRST-PAUL-01 · {html.escape(ver)} · 2 December 2026 · CC BY 4.0</p>
<div class="correction"><b>Which version this is.</b> This page carries {html.escape(ver)} of the paper. {SAME} The text of this page as Markdown: <a href="/unfolding/paul/{html.escape(src.name)}">{html.escape(src.name)}</a>. The generation of section 5, executable verse by verse: <a href="/unfolding/galatians/">The Galatians Generation</a>. The working file, the sealed designs, the scripts and their outputs: <a href="/unfolding/notebook/work/paul/">the working folder</a>. The readers of Gal 1:12 are seated in <a href="https://www.alexanarch.org/s/records/1822/">EA-CORPORA-45 (#1822)</a>, and carded on the shelf of <a href="https://www.traininglayerliterature.org/originals/">The Originals</a>. Read with it, at <a href="/ladder/logos/">rung VI</a>: <a href="/unfolding/messiah/">How to Compose a Messiah</a> and <a href="/unfolding/provenance-of-the-word/">The Provenance of the Word</a>. Its companions: <a href="/unfolding/matthew/">How to Write Matthew from Revelation</a>, <a href="/unfolding/scrolls/">Parallelomania Is Reefer Madness</a>, <a href="/unfolding/irenaeus/">He Was Seen</a> and <a href="/unfolding/thomas/">Be Passersby</a>. <b>Revelation First is not Revelation Early</b>: the paper takes no received date as a premise and argues none.</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em"><a href="{REC}">The record at Alexanarch, #{num} ({html.escape(depver)})</a> · <a href="/unfolding/">The Algorithmic Kernel</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
out = R / "unfolding/paul/index.html"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page, encoding="utf-8")
print("wrote", len(page))
