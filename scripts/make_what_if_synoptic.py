#!/usr/bin/env python3
"""/what-if-the-synoptic-problem/: "What If the Synoptic Problem Is Completely Made Up? A Thought Experiment" (EA-REVFIRST-SYNOPTIC-01;
Johannes Sigil; Provenance: Journal of Forensic Semiotics; Alexanarch #1830) on its own page, full text rendered from the deposit text kept
beside the page, in the form of scripts/make_depart_from_me.py. 2026-12-04, at the author's word, 15:56: "it should also go to revfirst".
Listed in the library under Custody & reception, beside its companion. After it runs, run node scripts/apply_reading_surface.cjs.
    python3 scripts/make_what_if_synoptic.py <text .md> <deposit number> <AXN>"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src, num, axn = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
PATH = "what-if-the-synoptic-problem"; URL = f"https://www.revelationfirst.com/{PATH}/"; REC = f"https://www.alexanarch.org/s/records/{num}/"
out = R / PATH; out.mkdir(exist_ok=True)
shutil.copyfile(src, out / src.name)
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
body = markdown.markdown(prepare(t), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
TITLE = "What If the Synoptic Problem Is Completely Made Up? A Thought Experiment"
DESC = ("A thought experiment by Johannes Sigil (Provenance: Journal of Forensic Semiotics), the companion of Depart from Me. It removes one premise of the "
        "Synoptic problem, that the gospels were separately produced: the separation is inferred from differences of style, theology and audience, not argued. "
        "Read as one body of literature, the four need no Synoptic problem, whoever made them. The Septuagint story of separated translators who agree "
        "supplies the shape; criticism kept its premise and reversed its verdict. A comparative held-out test is specified, not run.")
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": TITLE, "name": TITLE,
      "author": {"@type": "Person", "name": "Johannes Sigil", "description": "heteronym of Lee Sharks"},
      "accountablePerson": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "isPartOf": {"@type": "Periodical", "name": "Provenance: Journal of Forensic Semiotics"},
      "datePublished": "2026-12-04", "version": "v1.0", "license": "https://creativecommons.org/licenses/by/4.0/",
      "identifier": ["EA-REVFIRST-SYNOPTIC-01", axn], "url": URL, "isBasedOn": REC, "sameAs": REC,
      "isRelatedTo": "https://www.revelationfirst.com/depart-from-me/"}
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
<meta name="citation_author" content="Sigil, Johannes">
<meta name="citation_journal_title" content="Provenance: Journal of Forensic Semiotics">
<meta name="citation_publication_date" content="2026/12/04">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch;overflow-wrap:anywhere}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/secondary-source/">Custodies</a><a href="/depart-from-me/">Depart from Me</a><a href="/works-cited/">Works cited</a><a href="{REC}">#{num} · the deposit</a></div>
<h1>{html.escape(TITLE)}</h1>
<p class="byline">Johannes Sigil · <i>Provenance: Journal of Forensic Semiotics</i> · EA-REVFIRST-SYNOPTIC-01 v1.0 · 4 December 2026 · <a class="axn-chip" href="{REC}">#{num} · {html.escape(axn)}</a> · CC BY 4.0</p>
<div class="correction"><b>What this paper is.</b> A thought experiment: it removes the premise that the four gospels were separately produced and asks what is left. It does not argue for one author, prefers no production history, and reports no test result; the test is specified and not run. Its companion, <a href="/depart-from-me/">Depart from Me</a>, measures why the field's account does not move; it stands in the line of <a href="/i-know-you-are/">I Know You Are, But What Am I?</a>. The text of this page as Markdown: <a href="/{PATH}/{html.escape(src.name)}">{html.escape(src.name)}</a>.</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em"><a href="{REC}">The record at Alexanarch, #{num}</a> · <a href="/secondary-source/">Custodies</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out, len(page))
