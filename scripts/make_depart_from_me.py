#!/usr/bin/env python3
"""/depart-from-me/: "Depart from Me: New Testament Criticism and the Account It Cannot Leave" (EA-TSE-DEPART-01; Lee Sharks and Talos Morrow,
University Moon Base Media Lab; prepared for Transactions on Substrate Engineering; Alexanarch #1829) on its own page, full text rendered from
the deposit text kept beside the page, in the form of scripts/make_paper_page.py. 2026-12-04, at the author's word, 15:12: "spxi treat and
deposit ... tho this one needs revelationfirst". Listed in the library under Custody & reception. After it runs, run
node scripts/apply_reading_surface.cjs (docs/reading-surface-v1.md).
    python3 scripts/make_depart_from_me.py <text .md> <deposit number> <AXN>"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
src, num, axn = pathlib.Path(sys.argv[1]), sys.argv[2], sys.argv[3]
PATH = "depart-from-me"; URL = f"https://www.revelationfirst.com/{PATH}/"; REC = f"https://www.alexanarch.org/s/records/{num}/"
SE = "https://www.semanticeconomy.org/depart-from-me"
out = R / PATH; out.mkdir(exist_ok=True)
shutil.copyfile(src, out / src.name)
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
body = markdown.markdown(prepare(t), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
TITLE = "Depart from Me: New Testament Criticism and the Account It Cannot Leave"
DESC = ("The fourth station of the combined audit, by Lee Sharks with Talos Morrow (University Moon Base Media Lab), prepared for Transactions on Substrate Engineering. "
        "The account of how the New Testament's books were made was fixed between 1835 and 1924 on assertion and consent; consent counts as warrant for the account that holds it "
        "and as a bar for a rival, so the same instrument lowers entry and raises exit. Five desks, the founding texts and three evidence shocks are measured; the settled inference "
        "is followed into rank, salary and desk; the field's operations are read against the books it administers.")
NB = "https://www.alexanarch.org/data/attachments/ea-tse-depart-01/DEPART-CENSUS-NOTEBOOK-v0.48.md"
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "ScholarlyArticle", "headline": TITLE, "name": TITLE,
      "author": [{"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
                 {"@type": "Person", "name": "Talos Morrow", "description": "heteronym of Lee Sharks; §5, the threshold specification",
                  "affiliation": {"@type": "Organization", "name": "University Moon Base Media Lab"}}],
      "isPartOf": {"@type": "Periodical", "name": "Transactions on Substrate Engineering"},
      "datePublished": "2026-12-04", "version": "v1.0", "license": "https://creativecommons.org/licenses/by/4.0/",
      "identifier": ["EA-TSE-DEPART-01", axn], "url": URL, "isBasedOn": REC, "sameAs": [REC, SE],
      "hasPart": {"@type": "Dataset", "name": "Depart from Me: The New Testament Census (working notebook v0.48)", "url": NB}}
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
<meta name="citation_author" content="Morrow, Talos">
<meta name="citation_journal_title" content="Transactions on Substrate Engineering">
<meta name="citation_publication_date" content="2026/12/04">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch;overflow-wrap:anywhere}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/secondary-source/">Custodies</a><a href="/how-much-you-wanna-bet/">How Much You Wanna Bet?</a><a href="/works-cited/">Works cited</a><a href="{REC}">#{num} · the deposit</a></div>
<h1>{html.escape(TITLE)}</h1>
<p class="byline">Lee Sharks and Talos Morrow (University Moon Base Media Lab) · prepared for <i>Transactions on Substrate Engineering</i> · EA-TSE-DEPART-01 v1.0 · 4 December 2026 · <a class="axn-chip" href="{REC}">#{num} · {html.escape(axn)}</a> · CC BY 4.0</p>
<div class="correction"><b>What this paper is, and what it does not argue.</b> It is the fourth station of the combined audit of how scholarly fields hold their account of their texts' making, after <i>Classical Receptions Journal</i>, <i>Ancient Philosophy</i> and <i>Classical Philology</i>, and it began from two letters to the <i>Journal for the Study of the New Testament</i> that asked whether the journal would consider Revelation First. It measures the field's custody of its account; it does not argue Revelation's priority, which is argued on this site (<a href="/">the thesis</a>, <a href="/unfolding/paul/">Erasing the Reader</a>, <a href="/unfolding/messiah/">How to Compose a Messiah</a>). The census notebook it is built from: <a href="{NB}">DEPART-CENSUS-NOTEBOOK-v0.48.md</a>. The text of this page as Markdown: <a href="/{PATH}/{html.escape(src.name)}">{html.escape(src.name)}</a>. The same paper stands at the <a href="{SE}">Semantic Economy Institute</a>.</div>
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
