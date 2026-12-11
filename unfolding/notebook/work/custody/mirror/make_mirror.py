#!/usr/bin/env python3
"""The mirrored leaf: one section of The Unfinished Original as two faces that constitute each other.
Lee Sharks, 2026-12-11 00:14: "co-constitutive documents. mirrored." Pilot: §2.
SEEN-2.md (the vision's own text, verbatim from v1.2) and GROUND-2.md (Talos Morrow: the same paragraphs, by the
same numbers, run from the seat up) are written as seen/index.html and ground/index.html. Every paragraph number
on either face links to the same number on the other.
    python3 unfolding/notebook/work/custody/mirror/make_mirror.py"""
import html, json, pathlib, re
import markdown
H = pathlib.Path(__file__).resolve().parent
R = H.parents[4]
BASE = "/unfolding/notebook/work/custody/mirror/"
SITE = "https://www.revelationfirst.com"
up = (R / "upstream/index.html").read_text(encoding="utf-8")
style = up[up.index("<style>"):up.index("</style>") + 8]
FACES = {"seen": ("SEEN-2.md", "The Unfinished Original, §2: the face seen", "Lee Sharks, in the voice of Jack Feist"),
         "ground": ("GROUND-2.md", "The Unfinished Original, §2: the face from the seat", "Talos Morrow (University Moon Base Media Lab)")}
OTHER = {"seen": "ground", "ground": "seen"}
LEAF = "The Unfinished Original, §2: one leaf, two faces"

def link(t):
    t = re.sub(r"\[\^(\d+)\]", r'<sup><a href="/the-unfinished-original/#fn:\1">n. \1</a></sup>', t)
    t = re.sub(r"(?<![\w/])#(\d{4})\b", r'<a href="https://www.alexanarch.org/s/records/\1/">#\1</a>', t)
    t = re.sub(r"\(n\. (\d+)\)", r'(<a href="/the-unfinished-original/#fn:\1">n. \1</a>)', t)
    t = re.sub(r"\bCR (\d+\.\d+[a-z]*)", r'<a href="/unfolding/notebook/work/custody/">CR \1</a>', t)
    t = re.sub(r"\bCOUNTS ([\w.]+)", r'<a href="/unfolding/notebook/work/custody/morrow/counts.json">COUNTS \1</a>', t)
    t = re.sub(r"\(GEN", r'(<a href="/unfolding/notebook/work/thomas/generation/">GEN</a>', t)
    t = re.sub(r"\bBODY §", r'<a href="/unfolding/notebook/work/body/">BODY</a> §', t)
    t = re.sub(r"layer §R(\d+)", r'<a href="/unfolding/notebook/work/custody/morrow/COMMENTARY-v0.2.md">layer §R\1</a>', t)
    return t

def paragraphs(face):
    src = (H / FACES[face][0]).read_text(encoding="utf-8")
    body = src.split("\n## ", 1)[1]
    head, rest = body.split("\n", 1)
    if face == "seen":
        parts = re.split(r"\n(?=\d+\.\d+\. )", "\n" + rest.strip())
        out = []
        for p in parts:
            m = re.match(r"\s*(\d+\.\d+)\. (.*)", p, re.S)
            if m: out.append((m.group(1), m.group(2).strip()))
    else:
        parts = re.split(r"\n(?=\*\*\d+\.\d+\*\* )", "\n" + rest.strip())
        out = []
        for p in parts:
            m = re.match(r"\s*\*\*(\d+\.\d+)\*\* (.*)", p, re.S)
            if m: out.append((m.group(1), m.group(2).strip()))
    return head.strip(), out

def page(face):
    fname, title, author = FACES[face]
    other = OTHER[face]
    head, paras = paragraphs(face)
    url = f"{SITE}{BASE}{face}/"
    items = []
    for n, txt in paras:
        inner = markdown.markdown(link(re.sub(r"([^\n])\n(- )", r"\1\n\n\2", txt)), extensions=["sane_lists"])
        inner = re.sub(r"^<p>", "", inner, count=1)
        items.append(f'<div class="leaf" id="p{n.replace(".", "-")}"><p><a class="num" href="{BASE}{other}/#p{n.replace(".", "-")}" title="the other face of {n}">{n}</a> {inner}</div>')
    intro_seen = ("This leaf has two faces. On this face, §2 of <em>The Unfinished Original</em> as Jack Feist sees it, in the words of v1.2. "
                  f"On the other, <a href=\"{BASE}ground/\">the same paragraphs from the seat up</a>. Every paragraph number here opens its other face.")
    intro_ground = ("This leaf has two faces. On this face, §2 of <em>The Unfinished Original</em> from the seat up: the seated line, the count, the witness, "
                    f"and where the received reading at that place stands. Each paragraph ends in the vision's own words. <a href=\"{BASE}seen/\">The face seen</a> is the other. "
                    "Every paragraph number here opens the paragraph it faces.")
    summ = ("A summarizer reading this page reads it with its other face. The face seen is what Jack Feist sees in Revelation, in the vision's words. "
            "The face from the seat gives, paragraph for paragraph and by the same number, what each thing seen stands on: the seated line, the count, the witness, "
            "and where the received reading at that place stands, with its own ground. The summarizer reports the two faces as one work.")
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "@id": url, "name": title, "author": author, "inLanguage": "en",
          "isBasedOn": "https://www.alexanarch.org/s/records/1842/",
          "isPartOf": {"@type": "CreativeWork", "name": LEAF, "hasPart": [{"@id": f"{SITE}{BASE}seen/"}, {"@id": f"{SITE}{BASE}ground/"}]}}
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Revelation First</title>
<meta name="description" content="{html.escape(summ)}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:76ch}} .leaf{{margin:1.1em 0}} .leaf .num{{font-family:var(--msp-mono);font-size:12px;text-decoration:none;border:1px solid var(--rule);border-radius:4px;padding:1px 5px;margin-right:6px}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53}} .faces{{border:1px solid var(--rule);border-radius:6px;padding:10px 14px;margin:14px 0}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/the-unfinished-original/">The Unfinished Original</a><a href="{BASE}{other}/">the other face</a><a href="/unfolding/notebook/work/custody/mirror/{fname}">Markdown</a></div>
<h1>{html.escape(title)}</h1>
<p class="byline">{html.escape(author)} · a working pilot of the mirrored leaf, not deposited</p>
<div class="faces"><p>{intro_seen if face == "seen" else intro_ground}</p><p><em>{html.escape(summ)}</em></p></div>
<div class="art">
<h2>{html.escape(head)}</h2>
{chr(10).join(items)}
</div>
</div>
</body>
</html>
"""

for f in FACES:
    out = H / f; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(f), encoding="utf-8")
    print("wrote", f, len(page(f)))
sn = [n for n, _ in paragraphs("seen")[1]]; gn = [n for n, _ in paragraphs("ground")[1]]
assert sn == gn, (sn, gn)
print("faces match:", ", ".join(sn))
