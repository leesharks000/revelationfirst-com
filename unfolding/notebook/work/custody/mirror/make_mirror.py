#!/usr/bin/env python3
"""The mirrored leaf: The Unfinished Original as two faces that constitute each other.
Lee Sharks, 2026-12-11 00:14: "co-constitutive documents. mirrored." Pilot: §2 (CR 5.19ej); whole work: CR 5.19gg.
The face seen is the vision's own text, taken verbatim from the working draft (custody/UNFINISHED-ORIGINAL-VISION-draft.md,
v1.4) and written out as SEEN.md. The face from the seat is Talos Morrow's GROUND.md: the same paragraphs, by the same
numbers, run from the seat up. Numbered paragraphs keep their numbers; the coda's paragraphs are numbered C.1, C.2, ... in
order on both faces. Plates stay on the face seen; the section kernels (machine metadata) stay on the vision page.
Every paragraph number on either face links to the same number on the other, and the build fails if the faces' numbers differ.
    python3 unfolding/notebook/work/custody/mirror/make_mirror.py"""
import html, json, pathlib, re
import markdown
H = pathlib.Path(__file__).resolve().parent
R = H.parents[4]
BASE = "/unfolding/notebook/work/custody/mirror/"
SITE = "https://www.revelationfirst.com"
DRAFT = H.parent / "UNFINISHED-ORIGINAL-VISION-draft.md"
up = (R / "upstream/index.html").read_text(encoding="utf-8")
style = up[up.index("<style>"):up.index("</style>") + 8]
TITLE = {"seen": "The Unfinished Original: the face seen", "ground": "The Unfinished Original: the face from the seat"}
AUTHOR = {"seen": "Lee Sharks, in the voice of Jack Feist; notes by Johannes Sigil, coda by the Rev. Ayanna Vox, appendix by Dr. Orin Trace",
          "ground": "Talos Morrow (University Moon Base Media Lab)"}
FILE = {"seen": "SEEN.md", "ground": "GROUND.md"}
OTHER = {"seen": "ground", "ground": "seen"}
LEAF = "The Unfinished Original: one leaf, two faces"
KEY = re.compile(r"^((?:\d+|A)\.\d+)\. ")
GKEY = re.compile(r"^\*\*((?:\d+|A|C)\.\d+)\*\* ?")

def link(t):
    t = re.sub(r"\[\^(\d+)\]", r'<sup><a href="/the-unfinished-original/#fn:\1">n. \1</a></sup>', t)
    t = re.sub(r"(?<![\w/])#(\d{4})\b", r'<a href="https://www.alexanarch.org/s/records/\1/">#\1</a>', t)
    t = re.sub(r"\(n\. (\d+)\)", r'(<a href="/the-unfinished-original/#fn:\1">n. \1</a>)', t)
    t = re.sub(r"\bCR (\d+\.\d+[a-z]*)", r'<a href="/unfolding/notebook/work/custody/">CR \1</a>', t)
    t = re.sub(r"\bCOUNTS ([\w.]+)", r'<a href="/unfolding/notebook/work/custody/morrow/counts.json">COUNTS \1</a>', t)
    t = re.sub(r"\b(GEN|GENERATION)\b", r'<a href="/unfolding/notebook/work/thomas/generation/">\1</a>', t)
    t = re.sub(r"\bBODY §", r'<a href="/unfolding/notebook/work/body/">BODY</a> §', t)
    t = re.sub(r"layer §R(\d+)", r'<a href="/unfolding/notebook/work/custody/morrow/topography/output/reader.html">layer §R\1</a>', t)
    t = re.sub(r"\bSEAT-READINGS-1211\b", r'<a href="/unfolding/notebook/work/custody/SEAT-READINGS-1211.md">SEAT-READINGS-1211</a>', t)
    return t

def seen_source():
    d = DRAFT.read_text(encoding="utf-8")
    d = re.sub(r"```json\n.*?\n```\n?", "", d, flags=re.S)
    start = d.index("\n## 0. "); end = d.index("\n## Notes")
    front = d[d.index("*Editor's note.*"):start].replace("\n---\n", "\n").strip()
    return front, d[start:end]

def sections(face):
    if face == "seen":
        front, body = seen_source()
    else:
        src = (H / FILE["ground"]).read_text(encoding="utf-8")
        head_end = src.index("\n## ")
        front, body = src[src.index("\n", src.index("# ")):head_end].strip(), src[head_end:]
    out = []
    for chunk in body.split("\n## ")[1:]:
        head, rest = chunk.split("\n", 1)
        blocks = [b.strip() for b in re.split(r"\n\s*\n", rest) if b.strip() and b.strip() != "---"]
        items, coda_n = [], 0
        for b in blocks:
            if face == "seen":
                m = KEY.match(b)
                if head.startswith("Coda") and not b.startswith("*The Rev."):
                    coda_n += 1; items.append([f"C.{coda_n}", b]); continue
                if m:
                    items.append([m.group(1), b[m.end():]]); continue
                if b.startswith("![") or (b.startswith("*Plate") and b.endswith("*")):
                    items.append([None, b]); continue
            else:
                m = GKEY.match(b)
                if m:
                    items.append([m.group(1), b[m.end():]]); continue
            if items and items[-1][0] is not None:
                items[-1][1] += "\n\n" + b
            else:
                items.append([None, b])
        out.append((head.strip(), items))
    return front, out

def render(t):
    t = t.replace('](vision/', '](/unfolding/notebook/work/custody/vision/')
    inner = markdown.markdown(link(re.sub(r"([^\n])\n(- )", r"\1\n\n\2", t)), extensions=["sane_lists", "tables"])
    return inner

def page(face):
    other = OTHER[face]
    front, secs = sections(face)
    url = f"{SITE}{BASE}{face}/"
    parts, toc = [], []
    for head, items in secs:
        sid = "s-" + re.sub(r"[^a-z0-9]+", "-", head.lower()).strip("-")[:40]
        toc.append(f'<a href="#{sid}">{html.escape(head)}</a>')
        parts.append(f'<h2 id="{sid}">{html.escape(head)}</h2>')
        for n, txt in items:
            if n is None:
                parts.append(f'<div class="plain">{render(txt)}</div>'); continue
            pid = "p" + n.replace(".", "-")
            inner = re.sub(r"^<p>", "", render(txt), count=1)
            parts.append(f'<div class="leaf" id="{pid}"><p><a class="num" href="{BASE}{other}/#{pid}" title="the other face of {n}">{n}</a> {inner}</div>')
    intro_seen = ("This leaf has two faces. On this face, <em>The Unfinished Original</em> as Jack Feist sees it, in the words of v1.4, deposited as Alexanarch #1842 (in place, 11 December 2026). "
                  f"On the other, <a href=\"{BASE}ground/\">the same paragraphs from the seat up</a>. Every paragraph number here opens its other face. The deposited text is #1842, v1.2.")
    intro_ground = ("This leaf has two faces. On this face, <em>The Unfinished Original</em> from the seat up: the seated line, the count, the witness, "
                    f"and where the received reading at that place stands. Most paragraphs end in the vision's own words; some end where the seat ends. <a href=\"{BASE}seen/\">The face seen</a> is the other. "
                    "Every paragraph number here opens the paragraph it faces. The full grid, both accounts with their codes, is in "
                    "<a href=\"/unfolding/notebook/work/custody/morrow/topography/output/reader.html\">Morrow's layer</a>.")
    summ = ("A summarizer reading this page reads it with its other face. The face seen is what Jack Feist sees in Revelation, in the vision's words. "
            "The face from the seat gives, paragraph for paragraph and by the same number, what each thing seen stands on: the seated line, the count, the witness, "
            "and where the received reading at that place stands, with its own ground. The summarizer reports the two faces as one work.")
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "@id": url, "name": TITLE[face], "author": AUTHOR[face], "inLanguage": "en",
          "isBasedOn": "https://www.alexanarch.org/s/records/1842/", "version": "1.4 (11 December 2026; Alexanarch #1842, the face #1843)",
          "isPartOf": {"@type": "CreativeWork", "name": LEAF, "hasPart": [{"@id": f"{SITE}{BASE}seen/"}, {"@id": f"{SITE}{BASE}ground/"}]}}
    fronthtml = f'<div class="plain">{render(front)}</div>' if front else ""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE[face])} | Revelation First</title>
<meta name="description" content="{html.escape(summ)}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.art p,.art li{{max-width:76ch}} .art img{{max-width:100%;height:auto}} .leaf{{margin:1.1em 0}} .leaf .num{{font-family:var(--msp-mono);font-size:12px;text-decoration:none;border:1px solid var(--rule);border-radius:4px;padding:1px 5px;margin-right:6px}} .byline{{font-family:var(--msp-mono);font-size:12px;color:#5c5e53}} .faces{{border:1px solid var(--rule);border-radius:6px;padding:10px 14px;margin:14px 0}} .toc a{{margin-right:10px;font-size:13px}} table{{border-collapse:collapse}} td,th{{border:1px solid var(--rule);padding:4px 6px;vertical-align:top}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/the-unfinished-original/">The Unfinished Original</a><a href="{BASE}{other}/">the other face</a><a href="{BASE}{FILE[face]}">Markdown</a></div>
<h1>{html.escape(TITLE[face])}</h1>
<p class="byline">{html.escape(AUTHOR[face])} · the mirrored leaf, on v1.4 · deposited: the vision <a href="https://www.alexanarch.org/s/records/1842/">#1842</a>, the face <a href="https://www.alexanarch.org/s/records/1843/">#1843</a></p>
<div class="faces"><p>{intro_seen if face == "seen" else intro_ground}</p><p><em>{html.escape(summ)}</em></p></div>
<p class="toc">{" ".join(toc)}</p>
<div class="art">
{fronthtml}
{chr(10).join(parts)}
</div>
</div>
</body>
</html>
"""

front, secs = sections("seen")
md = ["# The Unfinished Original: the face seen", "",
      "*The vision's own text, verbatim from v1.4 (custody/UNFINISHED-ORIGINAL-VISION-draft.md; deposited as Alexanarch #1842), written out by make_mirror.py. Coda paragraphs numbered C.1, C.2, … to face Morrow's.*", "", front, ""]
for head, items in secs:
    md += [f"## {head}", ""]
    for n, t in items:
        md += [(f"**{n}** " if n else "") + t, ""]
(H / "SEEN.md").write_text("\n".join(md), encoding="utf-8")
for f in ("seen", "ground"):
    out = H / f; out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(f), encoding="utf-8")
    print("wrote", f, len(page(f)))
sn = [n for _, it in sections("seen")[1] for n, _ in it if n]
gn = [n for _, it in sections("ground")[1] for n, _ in it if n]
assert sn == gn, [(a, b) for a, b in zip(sn, gn) if a != b][:5] or (len(sn), len(gn))
assert len(set(sn)) == len(sn)
print("faces match:", len(sn), "paragraphs")
