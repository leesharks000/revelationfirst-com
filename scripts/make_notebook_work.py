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
# The working notebooks (2026-12-09 09:23, at the author's word: "yes, lets build those"): working files, not deposited, each rendered whole
# on a page of its own so that it can be found and read, with the Markdown beside it. (page dir under work/, source file under work/, title, what it is)
NOTEBOOKS = [
    ("custody", "custody/CUSTODY-RELATIONS.md", "Custody Relations — working notebook",
     "The relations of the first custody: Philip and Revelation's seven; Titus; the rabbinic tradition (R. Zadok and the fig; Zadok and James); Josephus's credentials; the frame (the Gospels on the two fronts, west Mark and Luke, east Matthew and John; removal as collapse); the body composed together (mutual citation); the first custody in order, from Philo's family at the acclamation to Nerva and Trajan; the verification queue."),
    ("body", "body/BODY-MAP.md", "Thomas and Revelation as bodies — the body map",
     "Where the scroll baptism comes from; the garment axis; the body by reading; whether the generation builds a body (v0.3); with its data."),
    ("thomas/generation", "thomas/GENERATION.md", "Thomas from Revelation — the generation, by reading",
     "All 115 units of Thomas mapped to a Revelation operation by reading (86 with an operation, 17 weak, 12 none); the letter to Laodicea read whole. Be Passersby (#1821) carries a remediation note pointing here."),
    ("antioch", "antioch/ANTIOCH-WORKING.md", "New Human: How to Write the Gospel of Antioch from Thomas — working file",
     "The working file for the paper New Human: the question and the maker's account, what the archive already holds, a worked transform (Thomas 16 → Antioch 16), admitted material (Thomas 66 → Antioch 66)."),
]
RAWS = [("unfolding/notebook/HOW-TO-WRITE-MATTHEW-FROM-REVELATION-draft-v2.1.md", "How to Write Matthew from Revelation, working draft v2.1 (the deposited text is v3.0, #1812, at /unfolding/matthew/)"),
        ("unfolding/notebook/work/john/THE-JOHANNINE-APERTURE-v1.1.md", "The Johannine Aperture v1.1 (#1833), the text"),
        ("unfolding/notebook/work/john/JOHN-WORKING.md", "The Johannine Aperture, the working file"),
        ("relations/WORKING-STATE.md", "The relations instrument, working state"),
        ("relations/ARCHITECTURAL-DIRECTIONALITY.md", "AD-01, the unfinished architecture"),
        ("relations/SAPPHO-METHODS-ANTECEDENTS.md", "Sappho, methods and antecedents"),
        ("unfolding/notebook/work/methods-notebook/NOTEBOOK.md", "The methods notebook")]
for _, src, _, _ in NOTEBOOKS: assert (W / src).is_file(), src
for p, _ in RAWS: assert (R / p).is_file(), p
def notebooks_block():
    li = "".join(f'<li><a href="/unfolding/notebook/work/{d}/">{html.escape(t)}</a> — {html.escape(b)} <a href="/unfolding/notebook/work/{s}">Markdown</a>.</li>' for d, s, t, b in NOTEBOOKS)
    li += "".join(f'<li><a href="/{p}">{html.escape(t)}</a> (Markdown).</li>' for p, t in RAWS)
    return f'<h3 id="notebooks">The working notebooks</h3><p>Working files, not deposited, kept as data. They change as the work goes; each page shows the file as it stands.</p><ul>{li}</ul>'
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
{notebooks_block()}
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
for d, src, title, blurb in NOTEBOOKS:
    md = (W / src).read_text(encoding="utf-8")
    nb = markdown.markdown(re.sub(r"^# [^\n]*\n+", "", md, count=1), extensions=["fenced_code", "tables"])
    nbp = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="https://www.revelationfirst.com/unfolding/notebook/work/{d}/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Revelation First</title>
<meta name="description" content="{html.escape(blurb)}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:80ch}} .art table{{border-collapse:collapse;font-size:13px}} .art td,.art th{{border:1px solid #ccc;padding:3px 6px;vertical-align:top}}</style>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="/unfolding/notebook/work/#notebooks">the working notebooks</a><a href="/unfolding/notebook/work/{src}">Markdown</a></div>
<h1>{html.escape(title)}</h1>
<div class="art">
<p><em>A working notebook of the Revelation First programme, not deposited; the page shows the file as it stands (<a href="/unfolding/notebook/work/{src}">{html.escape(src.split("/")[-1])}</a>).</em></p>
{nb}
</div>
</div>
</body>
</html>
"""
    (W / d).mkdir(parents=True, exist_ok=True)
    (W / d / "index.html").write_text(nbp, encoding="utf-8"); print("wrote notebook", d, len(nbp))
