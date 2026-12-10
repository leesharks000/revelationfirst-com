#!/usr/bin/env python3
"""/does-the-way-we-read-the-epistles-make-sense/: "Does the Way We Read the Epistles Make Sense?" (EA-REVFIRST-EPISTLES-01; Lee Sharks;
Grammata) on its own page, full text rendered from the deposit text kept beside the page, in the form of scripts/make_nt_not_christian.py.
2026-12-10, at the author's word, 12:15: "this one should have a link and a standalone page on revfirst too". Listed in the library under
Custody & reception. Before the record is minted the page says so; rerun with the deposit number and AXN once it is live.
    python3 scripts/make_epistles.py <text .md> [deposit number] [AXN]"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src = pathlib.Path(sys.argv[1]); num = sys.argv[2] if len(sys.argv) > 2 else None; axn = sys.argv[3] if len(sys.argv) > 3 else None
PATH = "does-the-way-we-read-the-epistles-make-sense"; URL = f"https://www.revelationfirst.com/{PATH}/"; REC = f"https://www.alexanarch.org/s/records/{num}/" if num else None
out = R / PATH; out.mkdir(exist_ok=True)
shutil.copyfile(src, out / src.name)
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
body = markdown.markdown(prepare(t), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
TITLE = "Does the Way We Read the Epistles Make Sense?"
DESC = ("A paper by Lee Sharks (Grammata: Journal of Operative Philology). Revelation last is a reading, produced and maintained because on the surface of the texts it does not make sense. "
        "The letters are made by reading, and the tradition withdraws that allowance at the one word that names the book, ἀποκάλυψις; it grants Revelation the scriptures and withholds the letters. "
        "Removed at both ends, the asymmetry leaves Revelation first, as a book in largely its present form, the simplest account: the book develops the forms and commissions writing, and the letters adapt them disparately.")
WORK = "/unfolding/notebook/work/custody/"
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": TITLE, "name": TITLE,
      "author": [{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"}],
      "isPartOf": {"@type": "Periodical", "name": "Grammata: Journal of Operative Philology"},
      "datePublished": "2026-12-10", "version": "v1.0", "license": "https://creativecommons.org/licenses/by/4.0/",
      "identifier": ["EA-REVFIRST-EPISTLES-01"] + ([axn] if axn else []), "url": URL}
if REC: ld["isBasedOn"] = REC; ld["sameAs"] = [REC]
DEP = (f'<a href="{REC}">#{num} · the deposit</a>' if REC else "")
CHIP = (f' · <a class="axn-chip" href="{REC}">#{num} · {html.escape(axn or "")}</a>' if REC else "")
RECNOTE = (f'The record at Alexanarch is <a href="{REC}">#{num}</a>.' if REC else "The record at Alexanarch is being minted; its link is added here when it is live.")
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
<meta name="citation_publication_date" content="2026/12/10">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch;overflow-wrap:anywhere}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/paul/">Erasing the Reader</a><a href="{WORK}">Custody notebook</a><a href="/works-cited/">Works cited</a>{DEP}</div>
<h1>{html.escape(TITLE)}</h1>
<p class="byline">Lee Sharks · <em>Grammata: Journal of Operative Philology</em> · EA-REVFIRST-EPISTLES-01 v1.0 · 10 December 2026{CHIP} · CC BY 4.0</p>
<div class="correction"><b>What this is.</b> The paper the custody notebook prepared: what it takes to maintain the standing account of the epistles, locus by locus, and what remains when the maintenance is removed. {RECNOTE} The text of this page as Markdown: <a href="/{PATH}/{html.escape(src.name)}">{html.escape(src.name)}</a>. The working record, with every file the paper names: <a href="{WORK}">the custody notebook</a>. Companions: <a href="/unfolding/paul/">Erasing the Reader</a> (#1823) and <a href="https://www.alexanarch.org/s/records/1735/">Revelation First: Literary Genealogy and the Missing Ancestors of the Epistles</a> (#1735).</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em">{(f'<a href="{REC}">The record at Alexanarch, #{num}</a> · ' if REC else '')}<a href="/unfolding/paul/">Erasing the Reader</a> · <a href="{WORK}">The custody notebook</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out, len(page))
