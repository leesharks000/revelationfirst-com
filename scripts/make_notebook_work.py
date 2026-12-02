#!/usr/bin/env python3
"""/unfolding/notebook/work/: the working tree of The Unfolding Map (Alexanarch rebuild/unfolding-map/), published so its scripts run
beside a clone of the Alexanarch repository. The page renders the tree's RUN.md and lists its files. 2026-11-30, at the author's word
(22:05): "there are also a substantial number of new/extended foldings in /unfoldings to make executable".
    python3 scripts/make_notebook_work.py"""
import html, pathlib, re
import markdown
R = pathlib.Path(__file__).resolve().parents[1]
W = R / "unfolding/notebook/work"
GH = "https://github.com/leesharks000/alexanarch/tree/main/rebuild/unfolding-map"
TITLE = "The Unfolding Map: the working files"
body = markdown.markdown(re.sub(r"^# [^\n]*\n+", "", (W / "RUN.md").read_text(encoding="utf-8"), count=1), extensions=["fenced_code", "tables"])
body = re.sub(r"<(/?)h2>", r"<\1h3>", body)
FIRST = ["dss", "dss/rev", "dss/challenge", "sources", "arrow", "episodes", "paul", "thomas"]
OWN = {"paul": ("Erasing the Reader: How to Write Paul from Revelation", "/unfolding/paul/", 1823, "PAUL-WORKING.md"),
       "thomas": ("Be Passersby: Revelation in Philo's Room", "/unfolding/thomas/", 1821, "THOMAS-WORKING.md")}
def files(d):
    return sorted(p for p in (W / d).iterdir() if p.is_file() and p.name not in (".gitignore", "index.html"))
def block(d):
    items = "".join(f'<li><a href="/unfolding/notebook/work/{html.escape(d)}/{html.escape(p.name)}">{html.escape(p.name)}</a></li>' for p in files(d))
    head = f'<a href="/unfolding/notebook/work/{html.escape(d)}/">{html.escape(d)}/</a>' if d in OWN else html.escape(d) + "/"
    return f'<h4 id="{html.escape(d.replace("/", "-"))}">{head}</h4><ul class="fl">{items}</ul>'
rest = sorted(p.name for p in W.iterdir() if p.is_dir() and p.name not in FIRST and not p.name.startswith(("_", ".")))
up = (R / "upstream/index.html").read_text(encoding="utf-8")
style = up[up.index("<style>"):up.index("</style>") + 8]
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="https://www.revelationfirst.com/unfolding/notebook/work/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)} | Revelation First</title>
<meta name="description" content="The scripts behind How to Write Matthew from Revelation (Alexanarch #1812), Parallelomania Is Reefer Madness (#1819), Be Passersby (#1821) and Erasing the Reader (#1823), with the order to run them against the corpora seated at Alexanarch, and what a rerun reproduces.">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:80ch}} .art code{{font-size:.9em}} .fl{{columns:3 14em;font-family:var(--msp-mono);font-size:12px;list-style:none;padding:0}} .fl li{{margin:2px 0}}</style>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="/unfolding/matthew/">How to Write Matthew from Revelation</a><a href="/unfolding/scrolls/">Parallelomania Is Reefer Madness</a><a href="/unfolding/notebook/UNFOLDING-MAP-current.md">The Unfolding Map</a></div>
<h1>{html.escape(TITLE)}</h1>
<p>The same tree is kept in the Alexanarch repository at <a href="{GH}">rebuild/unfolding-map/</a>. <a href="/unfolding/notebook/work/RUN.md">RUN.md</a> as Markdown; <a href="/unfolding/notebook/work/paths.py">paths.py</a>.</p>
<div class="art">
{body}
<h3>4. The files</h3>
{''.join(block(d) for d in FIRST)}
<h4>The older folders</h4>
<p class="fl">{' · '.join(f'<a href="{GH}/{n}">{html.escape(n)}/</a>' for n in rest)}</p>
</div>
</div>
</body>
</html>
"""
(W / "index.html").write_text(page, encoding="utf-8")
print("wrote", len(page))
for d, (title, paper, num, acct) in OWN.items():
    sub = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="https://www.revelationfirst.com/unfolding/notebook/work/{d}/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The working folder of {html.escape(title)} | Revelation First</title>
<meta name="description" content="The working file, sealed designs, scripts and outputs behind {html.escape(title)} (Alexanarch #{num}), runnable beside a clone of the Alexanarch repository.">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:80ch}} .fl{{columns:3 14em;font-family:var(--msp-mono);font-size:12px;list-style:none;padding:0}} .fl li{{margin:2px 0}}</style>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="{paper}">{html.escape(title)}</a><a href="/unfolding/notebook/work/">all the working files</a><a href="https://www.alexanarch.org/s/records/{num}/">#{num} · the deposit</a></div>
<h1>The working folder of {html.escape(title)}</h1>
<div class="art">
<p>The research record is <a href="/unfolding/notebook/work/{d}/{acct}">{acct}</a>. Every count in the paper was made by a script here, each sealed design checked by its hash before the run. The order to run them, and what a rerun reproduces: <a href="/unfolding/notebook/work/#{d}">RUN.md, on the page of all the working files</a>. The paper: <a href="{paper}">{html.escape(title)}</a>; the deposit: <a href="https://www.alexanarch.org/s/records/{num}/">Alexanarch #{num}</a>.</p>
{block(d)}
</div>
</div>
</body>
</html>
"""
    (W / d / "index.html").write_text(sub, encoding="utf-8"); print("wrote", d, len(sub))
