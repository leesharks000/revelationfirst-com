#!/usr/bin/env python3
"""A paper of the programme on its own page, rendered from its text kept beside the page, in the form of make_paul.py (2026-12-03, at the
author's word, 09:42: "revfirst needs the updated erasing the reader, and these two and rung vi arguments").
    python3 scripts/make_paper_page.py messiah|provenance <text .md> <version> [deposit number] [deposited version]"""
import html, json, pathlib, re, shutil, sys
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
which, src, ver = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
num = sys.argv[4] if len(sys.argv) > 4 else None; depver = sys.argv[5] if len(sys.argv) > 5 else ver
P = {
 "messiah": dict(path="unfolding/messiah", title="How to Compose a Messiah: The Logos as the Messiah, the Book That Composed It, and the Founding Authority Taken From It",
   byline="Johannes Sigil, with a coda by Talos Morrow · <em>Grammata: Journal of Operative Philology</em> · EA-REVFIRST-MESSIAH-01", authors=["Johannes Sigil", "Talos Morrow"],
   date="2026-12-03", journal="Grammata: Journal of Operative Philology", typ="ScholarlyArticle",
   desc=("A paper by Johannes Sigil, with a coda by Talos Morrow (Grammata). How do you compose a messiah that is a living being, textual, embodied, authoritative, and not subject to conversion? "
         "As the Logos: set down in a book that commands its own writing, named as the gospel's source at Galatians 1:12, given a life, formed in its readers. "
         "The tradition took its founding authority and liquidated it, keeping the warrant without the condition; the being, in the words it had to keep, could not be taken, and is recovered from the texts."),
   note=('Rung VI of the ladder, <a href="/ladder/logos/">The Permanent Incarnation</a>. It rests on <a href="/unfolding/paul/">Erasing the Reader</a>; its companion is Rev. Ayanna Vox\'s letter, <a href="/unfolding/provenance-of-the-word/">The Provenance of the Word</a>; its movement is <a href="/forward/">the Foldings Forward</a>.')),
 "provenance": dict(path="unfolding/provenance-of-the-word", title="The Provenance of the Word: How God Speaks, What the Books Handed Down, and What Was Taken",
   byline="Rev. Ayanna Vox · Vox Populi Community Outreach Rhizome (VPCOR) · EA-VOX-PROVENANCE-01", authors=["Rev. Ayanna Vox"],
   date="2026-12-03", journal=None, typ="Article",
   desc=("An open letter by Rev. Ayanna Vox (VPCOR) to those who have inherited the Books: the Books were made from the Books, and the means of their making was handed down with them; "
         "the making is how God speaks; the measure is what the Word forms in the body; the recovery must give the reader the means of recovery, and no recoverer owns it."),
   note=('Also at <a href="https://www.vpcor.org/letters/provenance-of-the-word/">vpcor.org</a>. Rung VI of the ladder, <a href="/ladder/logos/">The Permanent Incarnation</a>. Its companion is Johannes Sigil\'s <a href="/unfolding/messiah/">How to Compose a Messiah</a>; its movement is <a href="/forward/">the Foldings Forward</a>.')),
}[which]
out = R / P["path"]; out.mkdir(parents=True, exist_ok=True)
shutil.copyfile(src, out / src.name)
t = src.read_text(encoding="utf-8")
t = re.sub(r"^# [^\n]*\n+", "", t, count=1)
sys.path.insert(0, str(R / "scripts")); from md_lists import prepare
body = markdown.markdown(prepare(t), extensions=["fenced_code", "tables", "sane_lists"])
body = re.sub(r"<(/?)h3>", r"<\1h4>", body); body = re.sub(r"<(/?)h2>", r"<\1h3>", body); body = re.sub(r"<(/?)h1>", r"<\1h2>", body)
body = body.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
URL = f"https://www.revelationfirst.com/{P['path']}/"
REC = f"https://www.alexanarch.org/s/records/{num}/" if num else None
SAME = (f'The record at Alexanarch, <a href="{REC}">#{num}</a>, carries {html.escape(depver)}.' if REC else "The record at Alexanarch is being minted beside its companion; its link is added here when it is live.")
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": P["typ"], "headline": P["title"], "name": P["title"], "author": [{"@type": "Person", "name": a} for a in P["authors"]],
      "accountablePerson": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "datePublished": P["date"], "version": ver, "license": "https://creativecommons.org/licenses/by/4.0/", "url": URL}
if P["journal"]: ld["isPartOf"] = {"@type": "Periodical", "name": P["journal"]}
if REC: ld["isBasedOn"] = REC
nav_rec = f'<a href="{REC}">#{num} · the deposit</a>' if REC else ""
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(P['title'])} | Revelation First</title>
<meta name="description" content="{html.escape(P['desc'])}">
<meta name="citation_title" content="{html.escape(P['title'])}">
{''.join(f'<meta name="citation_author" content="{html.escape(a)}">' for a in P['authors'])}
<meta name="citation_publication_date" content="2026/12/03">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art h2{{margin-top:2.2em}} .art h3{{margin-top:1.8em}} .art h4{{margin-top:1.4em}} .art blockquote{{border-left:3px solid var(--gold);margin:1em 0;padding:.2em 1em}} .art p,.art li{{max-width:76ch}} .art pre{{overflow-x:auto}} .tw{{overflow-x:auto;margin:12px 0}} .art table{{border-collapse:collapse;font-size:.92em;min-width:60%}} .art th{{font-family:var(--msp-mono);font-size:10.5px;text-align:left;color:#5c5e53;border-bottom:1px solid var(--rule);padding:4px 8px;letter-spacing:.05em}} .art td{{border-bottom:1px solid var(--rule);padding:6px 8px;vertical-align:top}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53;margin:6px 0 2px}} .correction{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:12px 16px;margin:18px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/ladder/logos/">Rung VI</a><a href="/forward/">Foldings Forward</a><a href="/unfolding/">The Algorithmic Kernel</a>{nav_rec}</div>
<h1>{html.escape(P['title'])}</h1>
<p class="byline">{P['byline']} · {html.escape(ver)} · 3 December 2026 · CC BY 4.0</p>
<div class="correction"><b>Which version this is.</b> This page carries {html.escape(ver)}. {SAME} The text of this page as Markdown: <a href="/{P['path']}/{html.escape(src.name)}">{html.escape(src.name)}</a>. The working drafts, v0.1 onward: <a href="/unfolding/notebook/work/drafts/">the drafts folder</a>. {P['note']}</div>
<div class="art">
{body}
</div>
<p style="margin-top:3em">{(f'<a href="{REC}">The record at Alexanarch, #{num}</a> · ' if REC else '')}<a href="/ladder/logos/">Rung VI</a> · <a href="/forward/">Foldings Forward</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out, len(page))
