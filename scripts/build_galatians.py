#!/usr/bin/env python3
"""Render unfolding/galatians/generation.json into unfolding/galatians/index.html: the Galatians generation, executable.

The whole generation is in the page as static HTML (149 verses, their places, operations and standing; the bands; the
residue; the tests as they fell), so a reader without JavaScript and a machine fetcher get all of it. The script on the
page only replays the generation and filters it: by operation, by standing, and by a cell of the bands.
The styles are the James derivation's (/unfolding/james/), taken from that page.
    python3 scripts/build_galatians.py          # write
    python3 scripts/build_galatians.py --check  # exit 1 if the page is out of date
"""
import html, json, pathlib, re, sys

R = pathlib.Path(__file__).resolve().parents[1]
DATA, PAGE = R / "unfolding/galatians/generation.json", R / "unfolding/galatians/index.html"
URL = "https://www.revelationfirst.com/unfolding/galatians/"


def e(s): return html.escape(str(s), quote=True)


def key(ref):
    c, v = ref.split(":"); return int(c), int(v)


D = json.loads(DATA.read_text(encoding="utf-8"))
V, OPS, C = D["verses"], D["operations"], D["counts"]
james = (R / "unfolding/james/index.html").read_text(encoding="utf-8")
STYLE = james[james.index("<style>"):james.index("</style>", james.index('<style id="linkguard">')) + 8]
PARTS = ["praescript", "exordium", "narratio", "propositio", "probatio", "exhortatio", "conclusio"]
SPAN = {p: (min(v["ref"] for v in V if v["part"] == p and key(v["ref"]) == min(key(x["ref"]) for x in V if x["part"] == p)),
            max((v for v in V if v["part"] == p), key=lambda v: key(v["ref"]))["ref"]) for p in PARTS}

out = []; w = out.append
w(f'<div class="working"><div class="lbl">WHAT THIS PAGE EXECUTES</div>The generation of Galatians from Revelation whole, verse by verse, '
  f'as the paper <a href="/unfolding/paul/">Erasing the Reader</a> reports it (Alexanarch <a href="{e(D["deposit"]["record"])}">#{D["deposit"]["number"]}</a>, §5). '
  f'Every verse carries its Greek, the places it is read from, the operations that make it, and its standing. Nothing is hidden: the residue is the falsification surface, '
  f'and the tests are reported as they fell, failures first where they failed. Built from '
  + ", ".join(f'<a href="/{e(x["path"])}">{e(n)}</a> <span class="dim">({e(x["sha256"][:12])}…)</span>' for n, x in D["inputs"].items())
  + f'. The readers of Gal 1:12 that the paper reads are seated in <a href="{e(D["corpus"]["record"])}">EA-CORPORA-45 (#{D["corpus"]["number"]})</a>.</div>')

w('<h2>The source: Revelation whole, in bands</h2>')
w('<div class="stage" style="overflow-x:auto"><div class="lbl">PLACES NAMED · GALATIANS CHAPTER × REVELATION CHAPTER · CLICK A CELL TO SEE ITS VERSES</div><table class="bands"><tr><td></td>'
  + "".join(f'<td class="h">{c}</td>' for c in range(1, 23)) + '<td class="h">Σ</td></tr>')
mx = max(n for b in D["bands"] for n in b["by_revelation_chapter"].values())
for b in D["bands"]:
    w(f'<tr><td class="h">Gal {b["galatians"]}</td>')
    for c in range(1, 23):
        n = b["by_revelation_chapter"].get(str(c), 0)
        a = 0 if not n else .12 + .88 * (n / mx) ** .6
        w(f'<td class="cell" data-g="{b["galatians"]}" data-r="{c}" style="background:rgba(122,90,30,{a:.2f})" title="Gal {b["galatians"]} · Rev {c}: {n}">{n or ""}</td>')
    w(f'<td class="h">{b["places"]}</td></tr>')
w('</table><div class="note-s">Each part of the letter draws on its own band of Revelation, out of Revelation\'s order: Gal 3 takes the tree and the curse of Rev 22 before Gal 4 takes the woman of Rev 12 (49 of its 92 places). '
  'The places fall close together (local clustering, z 10.7) but do not walk forward through Revelation, except in the frame (DESIGN-ORD).</div></div>')

w('<h2>The operations</h2>')
w(f'<div class="stage"><div class="lbl">SIXTEEN · EACH NAMED BY WHAT IT DOES · CLICK TO FILTER</div><table class="rules">'
  + "".join(f'<tr class="opr" data-op="{e(o["op"])}"><td class="op">{e(o["op"])}<br><span class="fam">{o["verses"]} verse{"s" if o["verses"] != 1 else ""}</span></td>'
            f'<td>{e(o["does"])}<br><span class="sig">e.g. {e(o["example"])}</span></td></tr>' for o in OPS) + '</table></div>')

w('<div class="runbar"><button class="runbtn" id="run" type="button">▶ &nbsp;GENERATE GALATIANS FROM REVELATION</button></div>')
w('<div class="filters" id="filters"><span class="lbl" style="margin:0">STANDING</span>'
  + "".join(f'<button type="button" class="fb st-{s}" data-st="{s}">{s} · {C[s]}</button>' for s in ("sourced", "candidate", "residue"))
  + '<button type="button" class="fb" id="clear">show all</button><span id="shown" class="stats" style="margin:0 0 0 auto"></span></div>')

w('<h2>The generation</h2><div id="output">')
for p in PARTS:
    vs = [v for v in V if v["part"] == p]
    w(f'<div class="part" data-part="{p}"><div class="lbl" style="margin-top:18px">{p.upper()} · {e(SPAN[p][0])}–{e(SPAN[p][1])} · {len(vs)} VERSES</div>')
    for v in vs:
        g = key(v["ref"])[0]
        rch = sorted({int(x.split(":")[0]) for x in v["rev"]})
        w(f'<div class="em in v st-{v["standing"]}" data-ref="{e(v["ref"])}" data-st="{v["standing"]}" data-ops="{" ".join(v["operations"])}" '
          f'data-g="{g}" data-r="{" ".join(map(str, rch))}"><div class="head"><span class="vref">Gal {e(v["ref"])}</span>'
          + "".join(f'<span class="op">{e(o)}</span>' for o in v["operations"])
          + f'<span class="badge">{e(v["standing"])}</span></div><div class="gkv">{e(v["greek"])}</div>')
        if v["rev"] or v["lxx"]:
            w('<div class="chips">' + "".join(f'<span class="chip">Rev {e(x)}</span>' for x in v["rev"])
              + "".join(f'<span class="chip lxx">LXX {e(x)}</span>' for x in v["lxx"]) + '</div>')
        w(f'<div class="match"><div class="note"><b>Source.</b> {e(v["source"])}</div>')
        if v["operation_note"]: w(f'<div class="note"><b>Operation.</b> {e(v["operation_note"])}</div>')
        if v["standing_note"] not in (v["standing"] + ".", v["standing"]): w(f'<div class="note"><b>Standing.</b> {e(v["standing_note"])}</div>')
        w('</div>')
        if v["received"]: w(f'<details><summary>The received reading</summary><div class="note">{e(v["received"])}</div></details>')
        w('</div>')
    w('</div>')
w('</div>')
w(f'<div class="stats" id="tot">verses: {C["verses"]} · sourced: {C["sourced"]} · candidate: {C["candidate"]} · residue: {C["residue"]} · '
  f'Revelation named at {C["revelation_named"]} · the Septuagint named at {C["septuagint_named"]}</div>')

w('<h2>The residue — falsification surface</h2>')
w('<div class="falsif"><div class="lbl">NINE VERSES WITH NO SOURCE PLACE</div>' + "".join(
    f'<div class="res"><span class="ref">Gal {e(r["ref"])}</span><span>{e(r["note"])}</span></div>' for r in D["residue"])
  + '<div class="txt">A verse with no source place weighs against the case. So does any place shown to run the other way.</div></div>')

w('<h2>What the generation stands on, tested</h2>')
w('<p class="kn">The generation is a reading, and its counts are the reader\'s. What an instrument can test in it was tested, each design sealed (sha256) before its run. Each forecast is reported as it fell.</p>')
w('<div class="stage"><table class="anchors">' + "".join(
    f'<tr><td class="a">{e(t["id"])}<br><span class="dim">paper §{e(t["section"])}{" · held " + e(t["held"]) if t["held"] else ""}</span></td>'
    f'<td><b>{e(t["question"])}</b><br>{e(t["fell"])}</td></tr>' for t in D["tests"]) + '</table>'
  f'<div class="txt" style="margin-top:10px"><b>The direction.</b> {e(D["direction"])}</div></div>')

BODY = "\n".join(out)
DESC = ("Galatians generated from Revelation whole, verse by verse: 149 verses, 109 sourced, 31 candidate, 9 residue; sixteen operations; "
        "the bands of Revelation each part of the letter draws on; and the sealed tests as they fell. From Erasing the Reader (Alexanarch #1823, v1.1).")
LD = {"@context": "https://schema.org", "@type": "LearningResource", "name": D["title"], "url": URL,
      "author": {"@type": "Person", "name": "Lee Sharks", "identifier": "https://orcid.org/0009-0000-1599-0703"},
      "license": "https://creativecommons.org/licenses/by/4.0/", "learningResourceType": "executable derivation",
      "about": "Revelation whole → the Epistle to the Galatians, verse by verse", "isBasedOn": [D["deposit"]["record"], D["corpus"]["record"]],
      "identifier": D["deposit"]["axn"], "isPartOf": {"@type": "WebSite", "name": "Revelation First", "url": "https://www.revelationfirst.com/"}}
EXTRA = """<style>
.bands{border-collapse:collapse;font-family:var(--msp-mono);font-size:10.5px;min-width:620px}
.bands td{width:26px;height:24px;text-align:center;border:1px solid var(--paper);color:var(--deep)}
.bands td.h{color:#8a8c80;white-space:nowrap;padding:0 6px}
.bands td.cell{cursor:pointer}.bands td.cell.on{outline:2px solid var(--halt)}
.rules tr.opr{cursor:pointer}.rules tr.opr.on{background:rgba(200,150,60,.14)}
.filters{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0;font-family:var(--msp-mono)}
.fb{font-family:var(--msp-mono);font-size:11px;border:1px solid var(--msp-chipbd);background:#fff;border-radius:9px;padding:3px 10px;cursor:pointer;color:var(--deep)}
.fb.on{background:rgba(200,150,60,.2);border-color:var(--gold)}
.em.v{padding:10px 13px;margin:7px 0;transition:opacity .25s,transform .25s}
.em .vref{font-family:var(--msp-mono);font-size:12px;font-weight:600;color:var(--deep);margin-right:4px}
.em .badge{font-family:var(--msp-mono);font-size:9.5px;letter-spacing:.1em;text-transform:uppercase;margin-left:auto;color:var(--ok)}
.em.st-candidate .badge{color:var(--gold)}.em.st-residue .badge{color:var(--halt)}
.em.st-residue{border-color:rgba(164,22,35,.35);background:rgba(164,22,35,.03)}
.gkv{font-size:1.02em;color:var(--deep);margin:2px 0 4px}
.chip.lxx{border-style:dashed;color:#5c5e53}
.em details{font-size:.87em;color:#5c5e53;margin-top:4px}.em summary{cursor:pointer;font-family:var(--msp-mono);font-size:10.5px;letter-spacing:.06em}
.hid{display:none!important}
</style>"""
SCRIPT = """<script>
/* The generation is in the page as HTML; this replays it and filters it. */
(function(){
  var vs=[].slice.call(document.querySelectorAll('#output .v')), parts=[].slice.call(document.querySelectorAll('#output .part'));
  var st=null, op=null, cell=null, shown=document.getElementById('shown');
  function apply(){
    var n=0;
    vs.forEach(function(d){
      var ok=(!st||d.dataset.st===st)&&(!op||(' '+d.dataset.ops+' ').indexOf(' '+op+' ')>=0)&&
             (!cell||(d.dataset.g===cell[0]&&(' '+d.dataset.r+' ').indexOf(' '+cell[1]+' ')>=0));
      d.classList.toggle('hid',!ok); if(ok) n++;
    });
    parts.forEach(function(p){p.classList.toggle('hid',!p.querySelector('.v:not(.hid)'));});
    shown.textContent=(st||op||cell)?('showing '+n+' of '+vs.length+(op?' · '+op:'')+(st?' · '+st:'')+(cell?' · Gal '+cell[0]+' × Rev '+cell[1]:'')):'';
    document.querySelectorAll('.fb[data-st]').forEach(function(b){b.classList.toggle('on',b.dataset.st===st);});
    document.querySelectorAll('tr.opr').forEach(function(r){r.classList.toggle('on',r.dataset.op===op);});
    document.querySelectorAll('td.cell').forEach(function(c){c.classList.toggle('on',!!cell&&c.dataset.g===cell[0]&&c.dataset.r===cell[1]);});
  }
  function go(){document.getElementById('output').scrollIntoView({behavior:'smooth',block:'start'});}
  document.querySelectorAll('.fb[data-st]').forEach(function(b){b.addEventListener('click',function(){st=(st===b.dataset.st)?null:b.dataset.st;apply();});});
  document.querySelectorAll('tr.opr').forEach(function(r){r.addEventListener('click',function(){op=(op===r.dataset.op)?null:r.dataset.op;apply();go();});});
  document.querySelectorAll('td.cell').forEach(function(c){if(c.textContent){c.addEventListener('click',function(){var k=[c.dataset.g,c.dataset.r];cell=(cell&&cell[0]===k[0]&&cell[1]===k[1])?null:k;apply();go();});}});
  document.getElementById('clear').addEventListener('click',function(){st=op=cell=null;apply();});
  var btn=document.getElementById('run');
  btn.addEventListener('click',function(){
    st=op=cell=null; apply(); btn.disabled=true; btn.textContent='GENERATING…'; go();
    vs.forEach(function(d){d.classList.remove('in');});
    vs.forEach(function(d,i){setTimeout(function(){d.classList.add('in');},300+i*45);});
    setTimeout(function(){btn.textContent='RUN AGAIN';btn.disabled=false;},300+vs.length*45+300);
  });
})();
</script>"""
page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png"><link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Galatians Generation — Revelation → Galatians, executable | Revelation First</title>
<meta name="description" content="{e(DESC)}">
<link rel="canonical" href="{URL}">
<meta property="og:title" content="{e(D["title"])}"><meta property="og:description" content="{e(DESC)}">
<meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta property="og:site_name" content="Revelation First"><meta name="twitter:card" content="summary">
<link rel="stylesheet" href="/assets/msp-tokens.css">
<link rel="stylesheet" href="/assets/type.css">
<script type="application/ld+json">{json.dumps(LD, ensure_ascii=False)}</script>
{STYLE}
{EXTRA}
</head>
<body>
<div class="wrap">
<div class="nav"><a href="/">Revelation First</a><a href="/unfolding/">The Algorithmic Kernel</a><a href="/unfolding/paul/">Erasing the Reader</a><a href="/unfolding/james/">The James Derivation</a><a href="/unfolding/notebook/work/paul/">the working folder</a><a href="{e(D["deposit"]["record"])}">#{D["deposit"]["number"]} · the deposit</a></div>
<h1>The Galatians Generation</h1>
<div class="sub">Revelation whole → Galatians, executable. {C["verses"]} verses, each read from its places in Revelation and the Septuagint, made by sixteen operations, and given its standing: {C["sourced"]} sourced, {C["candidate"]} candidate, {C["residue"]} residue. Run it, filter it by operation, by standing, or by a cell of the bands.</div>
<!-- BUILD:generation -->
{BODY}
<!-- /BUILD:generation -->
<div class="witness-row" style="margin-top:2em"><a class="w-chip" href="{e(D["deposit"]["record"])}">the paper · #{D["deposit"]["number"]}</a> <a class="w-chip" href="{e(D["corpus"]["record"])}">the readers · #{D["corpus"]["number"]}</a> <a class="w-chip" href="/unfolding/galatians/generation.json">machine layer</a></div>
<div class="mspcolophon">EA-REVFIRST-PAUL-01 · {e(D["deposit"]["axn"])} · Sharks, Lee · CC-BY-4.0 · Greek: Nestle 1904 and Swete as seated in the archive's originals library · The residue and the failed forecasts are part of the demonstration.</div>
</div>
{SCRIPT}
<nav class="machine-access" aria-label="Machine and source access" style="margin:2.5rem auto 1rem;max-width:60rem;padding:.6rem 1rem;border-top:1px solid rgba(127,127,127,.25);font-size:.8rem;opacity:.75"><a href="/unfolding/galatians/generation.json">JSON data</a> · <a href="https://github.com/leesharks000/revelationfirst-com">repository</a> · <a href="{e(D["deposit"]["record"])}">archival deposit</a></nav>
</body>
</html>
"""
if "--check" in sys.argv:
    ok = PAGE.exists() and PAGE.read_text(encoding="utf-8") == page
    print("up to date" if ok else "OUT OF DATE"); sys.exit(0 if ok else 1)
PAGE.write_text(page, encoding="utf-8"); print("wrote", PAGE.relative_to(R), len(page))
