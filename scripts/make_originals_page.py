#!/usr/bin/env python3
"""/originals/: the programme's shelf of the seated texts, in the form of the Training-Layer Literature originals library, limited to the
Revelation First subset. 2026-12-10, at the author's word, 20:53: "there should be a library page hosting related originals seatings, like
training layer literature but the relevant subset".

What counts as relevant, stated on the page: (1) every seat the programme's own texts name (a `seat` named in backticks, "seat <name>",
or a corpora/<name> path, in the notebook and the works' Markdown on this site), with the base texts the works cite by edition; and
(2) every corpus seated in the seatings made for the programme: EA-CORPORA-34 (the reception of the Apocalypse), 35 (the making of Q),
37 (the Slavonic Josephus), 45 (the epistolary commentary corpus), 46 (the second custody), 47 (New Testament criticism and the churches).
Cards are generated from the archive's machine index of corpora; the bytes are at alexanarch.org, the reading-room card at
traininglayerliterature.org. Nothing is summarised beyond the index's own fields.
    python3 scripts/make_originals_page.py <alexanarch data/api/corpora.json> <alexanarch data/registry.json>"""
import html, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[1]
corp = json.load(open(sys.argv[1]))["corpora"]; reg = {d["deposit_number"]: d for d in json.load(open(sys.argv[2]))["deposits"]}
by = {c["corpus"]: c for c in corp}
SEATROOT = pathlib.Path(sys.argv[1]).resolve().parents[1] / "corpora"
SEATINGS = {34: 1740, 35: 1744, 37: 1760, 45: 1822, 46: 1826, 47: 1828}
BASE = ["gnt-nestle1904", "lxx-swete", "hebrew-wlc", "philo", "josephus", "dss", "nag-hammadi", "coptic-gnostic", "nh-greek-witnesses",
        "muratorian-fragment-tregelles", "eusebius-historia-ecclesiastica", "irenaeus-adversus-haereses", "tertullian-csel",
        "tertullian-de-praescriptione-1893", "barnabas", "hermas-pastor", "clement-of-rome-greek", "clement-of-alexandria", "ignatius-greek",
        "polycarp-and-martyrium", "tacitus", "swete-apocalypse-1906"]
txt = ""
for p in list((R / "unfolding").rglob("*.md")) + list(R.glob("*/*.md")) + [R / "llms.txt"]:
    try: txt += p.read_text(encoding="utf-8", errors="ignore") + "\n"
    except OSError: pass
named = {n for n in by if re.search(r"`" + re.escape(n) + r"`|\bseats? " + re.escape(n) + r"\b|corpora/" + re.escape(n) + r"\b", txt)}
named |= {n for n in BASE if n in by}
seating_of = lambda c: int(c["seat"].split("/")[0].rsplit("-", 1)[1])
groups = [(n, [c for c in corp if seating_of(c) == n]) for n in SEATINGS]
in_seatings = {c["corpus"] for _, cs in groups for c in cs}
first = sorted((by[n] for n in named if n not in in_seatings), key=lambda c: (seating_of(c), int(c["seat"].split("/")[1])))

def lic(v):
    if isinstance(v, dict):
        return " · ".join(f"{k}: {v[k]}" for k in (["payload", "record"] + [k for k in v if k not in ("payload", "record")]) if v.get(k))
    return str(v)

def card(c):
    d = c.get("data") or {}
    if isinstance(d, str):
        base = d if d.endswith("/") else d + "/"
        tdir = SEATROOT / c["corpus"] / "text"
        d = {"source": base + "source.json", "manifest": base + "MANIFEST.sha256",
             "text": [base + "text/" + f.name for f in sorted(tdir.iterdir()) if f.is_file()] if tdir.is_dir() else []}
    t = d.get("text") or []
    if isinstance(t, str): t = [t]
    links = []
    if d.get("source"): links.append(f'<a href="{html.escape(d["source"])}">source.json</a>')
    if d.get("manifest"): links.append(f'<a href="{html.escape(d["manifest"])}">manifest</a>')
    for u in t[:3]: links.append(f'<a href="{html.escape(u)}">{html.escape(u.rsplit("/", 1)[-1])}</a>')
    if len(t) > 3: links.append(f"{len(t) - 3} more text file{'s' if len(t) - 3 > 1 else ''} in the manifest")
    links.append(f'<a href="https://www.traininglayerliterature.org/originals/{html.escape(c["corpus"])}/">the reading-room card</a>')
    why = c.get("why_seated") or ""
    if isinstance(why, (dict, list)): why = json.dumps(why, ensure_ascii=False)
    why = why if len(why) <= 420 else why[:420].rsplit(" ", 1)[0] + "…"
    loci = c.get("verified_loci") or []
    lines = c.get("lines")
    return (f'<article class="card" id="c-{html.escape(c["corpus"])}"><p class="ser">{html.escape(c["seat"])} · {html.escape(c["corpus"])}'
            f'{f" · {lines:,} lines" if isinstance(lines, int) and lines else ""}</p>'
            f'<h3>{html.escape(c.get("edition") or c["corpus"])}</h3>'
            + (f'<p class="why">{html.escape(why)}</p>' if why else "")
            + (f'<p class="loci">Verified at seat: {html.escape("; ".join(str(x) for x in loci[:3]))}</p>' if loci else "")
            + f'<p class="lic">{html.escape(lic(c.get("license", "")))}</p><p class="links">{" · ".join(links)}</p></article>')

sections = [("named", "Named by the programme's works",
             "The seats the programme's own texts read from: the Greek and Hebrew scriptures, Philo, Josephus, the Scrolls, Nag Hammadi, and every further seat a notebook or a paper on this site names. The Fathers and the received scholarship are under the seatings below.", first)]
for n, cs in groups:
    dep = SEATINGS[n]; ttl = reg.get(dep, {}).get("title", f"EA-CORPORA-{n}")
    sub = re.split(r"Seating:\s*", ttl, maxsplit=1)[-1]
    sections.append((f"s{n}", f"EA-CORPORA-{n} · {sub}",
                     f'Seated for the programme as EA-CORPORA-{n}, <a href="https://www.alexanarch.org/s/records/{dep}/">#{dep}</a>.', sorted(cs, key=lambda c: int(c["seat"].split("/")[1]))))
total = sum(len(cs) for *_, cs in sections)
shelf = "".join(f'<a class="sp" href="#{sid}">{html.escape(h.split(" — ")[0][:70])} <span>{len(cs)}</span></a>' for sid, h, _, cs in sections)
body = "".join(f'<section id="{sid}"><h2>{html.escape(h)}</h2><p class="lede">{lede}</p>{"".join(card(c) for c in cs)}</section>' for sid, h, lede, cs in sections)
URL = "https://www.revelationfirst.com/originals/"
TITLE = "The Originals: the Seated Texts of Revelation First"
DESC = (f"The programme's reading library: {total} seated texts, the ones its works name and the ones seated for it, each with its edition, licence, verified loci and the bytes at alexanarch.org. "
        "The subset of the Training-Layer Literature originals that Revelation First reads from.")
up = (R / "upstream/index.html").read_text(encoding="utf-8"); style = up[up.index("<style>"):up.index("</style>") + 8]
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLE, "url": URL, "description": DESC, "numberOfItems": total,
      "isPartOf": {"@type": "WebSite", "name": "Revelation First", "url": "https://www.revelationfirst.com/"},
      "about": {"@type": "Dataset", "name": "Alexanarch corpora index", "url": "https://www.alexanarch.org/data/api/corpora.json"}}
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="canonical" href="{URL}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(TITLE)} | Revelation First</title>
<meta name="description" content="{html.escape(DESC)}">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
{style}
<style>.lede{{max-width:76ch}} .card{{border:1px solid var(--rule);background:var(--panel);border-radius:6px;padding:10px 14px;margin:12px 0}} .card h3{{margin:.2em 0 .3em;font-size:1.02em}} .card p{{margin:.3em 0;max-width:80ch;overflow-wrap:anywhere}} .ser,.lic,.links{{font-family:var(--msp-mono);font-size:11.5px;color:#5c5e53}} .why{{font-size:.95em}} .loci{{font-size:.9em;color:#3d3f37}} .shelf{{display:flex;flex-wrap:wrap;gap:6px;margin:14px 0 22px}} .sp{{font-family:var(--msp-mono);font-size:11.5px;border:1px solid var(--rule);border-radius:4px;padding:4px 8px;text-decoration:none}} .sp span{{color:#5c5e53}} .def{{border-left:3px solid var(--gold);padding:.2em 1em;margin:1em 0;max-width:76ch}}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/library/">Library</a><a href="/works-cited/">Works cited</a><a href="https://www.traininglayerliterature.org/originals/">All the originals</a><a href="https://www.alexanarch.org/">Alexanarch</a></div>
<h1>The Originals</h1>
<p class="lede">The programme's reading library: {total} seated texts. The bytes are at <a href="https://www.alexanarch.org/">alexanarch.org</a>, the deposit library; each card links them, and the reading-room card for each seat is on the <a href="https://www.traininglayerliterature.org/originals/">Training-Layer Literature shelf</a>, which holds all of them.</p>
<p class="def">A seat holds a source-language text or a primary witness, with its witness, transcription, normalization and licence declared separately. "Original" names the antecedent textual tradition, not a claim that a digital transcription is the manuscript itself. This page lists two kinds: the seats the programme's works name, and the seatings made for the programme.</p>
<nav class="shelf">{shelf}</nav>
{body}
<p style="margin-top:3em"><a href="/library/">Library</a> · <a href="/works-cited/">Works cited</a> · <a href="https://www.traininglayerliterature.org/originals/">All the originals</a> · <a href="/">Revelation First</a></p>
</div>
</body>
</html>
"""
out = R / "originals"; out.mkdir(exist_ok=True)
(out / "index.html").write_text(page, encoding="utf-8")
print("wrote", out, total, "seats;", len(first), "named;", {n: len(cs) for n, cs in groups})
