#!/usr/bin/env python3
"""/the-new-testament-is-not-a-christian-book/: "The New Testament Is Not a Christian Book: Fragmenting a Tradition" (EA-REVFIRST-NTNC-01;
Lee Sharks, with Sparrow Wells and Dr. Orin Trace; Alexanarch #1836) on its own page, full text rendered from the deposit text kept beside
the page, in the form of scripts/make_depart_from_me.py. 2026-12-07, at the author's word, 18:12: "lets go ahead and deposit the nt is not.
should probably go to revfirst too". Listed in the library under Custody & reception. After it runs, run
node scripts/apply_reading_surface.cjs (docs/reading-surface-v1.md).
    python3 scripts/make_nt_not_christian.py <text .md> <deposit number> <AXN>"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src, num, axn = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
PATH = "the-new-testament-is-not-a-christian-book"; URL = f"https://www.revelationfirst.com/{PATH}/"; REC = f"https://www.alexanarch.org/s/records/{num}/"
out = R / PATH; out.mkdir(exist_ok=True)
shutil.copyfile(src, out / src.name)
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
body = markdown.markdown(prepare(re.sub(r"(^[ \t]*(?:[-*+][ \t]+|\d+\.[ \t]+)?|\]:[ \t]+)#(?=\d)", r"\1\\#", t, flags=re.M)), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
TITLE = "The New Testament Is Not a Christian Book: Fragmenting a Tradition"
DESC = ("A history by Lee Sharks, carried in the voices of Sparrow Wells and Dr. Orin Trace: the books later gathered as the New Testament are Jewish literature, "
        "their messiah composed by the tradition's own literary operations, and the tradition broken apart and taken over in three custodies, Roman, ecclesiastical and "
        "disciplinary. It works under a stated chronology, held from Rome's pattern: Revelation before the destruction, Paul receiving it, the Gospels written in captivity after 70.")
DRAFTS = "/unfolding/notebook/work/drafts/"
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": TITLE, "name": TITLE,
      "alternativeHeadline": "The Production, Appropriation, and Continuing Custody of Jewish Literature",
      "author": [{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
                 {"@type": "Person", "name": "Sparrow Wells", "description": "heteronym of Lee Sharks; the making of the books and their takings"},
                 {"@type": "Person", "name": "Dr. Orin Trace", "description": "heteronym of Lee Sharks; the capture of the word and the erasure of its provenance"}],
      "datePublished": "2026-12-07", "version": "v1.1", "license": "https://creativecommons.org/licenses/by/4.0/",
      "identifier": ["EA-REVFIRST-NTNC-01", axn], "url": URL, "isBasedOn": REC, "sameAs": [REC]}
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
<meta name="citation_author" content="Wells, Sparrow">
<meta name="citation_author" content="Trace, Orin">
<meta name="citation_publication_date" content="2026/12/07">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch;overflow-wrap:anywhere}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/secondary-source/">Custodies</a><a href="/ladder/logos/">Logos</a><a href="/works-cited/">Works cited</a><a href="{REC}">#{num} · the deposit</a></div>
<h1>{html.escape(TITLE)}</h1>
<p class="byline">Lee Sharks, with Sparrow Wells and Dr. Orin Trace · EA-REVFIRST-NTNC-01 v1.1 · 7 December 2026 · <a class="axn-chip" href="{REC}">#{num} · {html.escape(axn)}</a> · CC BY 4.0</p>
<div class="correction"><b>What this is.</b> The programme's history of the books' custody: what Revelation First means for the history of Christianity, of Judaism and of Rome, carried in three voices with the joins left visible. The text of this page as Markdown: <a href="/{PATH}/{html.escape(src.name)}">{html.escape(src.name)}</a>. The working drafts, v0.16–v0.18, and the companion research apparatus: <a href="{DRAFTS}">the drafts folder</a>.</div>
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
