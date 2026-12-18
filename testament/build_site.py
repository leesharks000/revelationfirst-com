"""Build the legacy Testament Edition I and II readers and companions.
The curated /testament/ collection and Edition III/IV pages are not generated here.

usage: python3 testament/build_site.py
Each edition's files (interior, cover, leaves, companion) stand in its own directory, testament/<slug>/.
"""
import json, sys, pathlib, shutil, html, markdown
ROOT = pathlib.Path(__file__).resolve().parents[1]
EDITIONS = [
 {"ed": "I", "slug": "edition-i", "lang": "Greek", "code": "grc", "date": "13 December 2026", "number": 1848,
  "axn": "AXN:0E1F.TESTAMENT.🌟💛🌋🌑🤲✏️", "designation": "EA-TESTAMENT-01", "middle_word": "ΑΠΟΚΑΛΥΨΙΣ", "ruled": "East · the seventh, for the reader",
  "line": ("Revelation in the midst, set toward both fronts, with Thomas inset in its pages; west by place, Colossae the shaft, "
           "then Luke and Mark; east by sender, Hebrews the shaft, Philip sixth, the seventh ruled and blank for the reader, "
           "then Matthew and John. Each leaf carries its page plain and in mirror."),
  "inset_note": "Thomas lies inside Revelation's pages, printed the other way.",
  "desc_tail": "Revelation with Thomas inset, the letters west and east, the Gospels at the corners.",
  "rights": "Nestle 1904 is public domain; The Greek Thomas and The Epistle of Philip are CC BY 4.0.",
  "comp_note": "<p class=\"tm-note\"><em>Note, 2026-12-13, outside the companion.</em> The arrangement argues that its books are scripture, and only scripture: set around Revelation, by the places the letters were sent and the names of those who sent them, they stand under no confession&#39;s name. In Edition I the west carries Paul&#39;s letters to seven places, and the east the catholic epistles, καθολικαὶ ἐπιστολαί, James, Peter, John and Jude, with Hebrews at the shaft and Philip sixth. Neither half is the other&#39;s remainder. (The remediation note on <a href=\"https://www.alexanarch.org/s/records/1848/\">#1848</a>; the companion files are as deposited.)</p>"},
 {"ed": "II", "slug": "edition-ii", "lang": "English", "code": "en", "date": "14 December 2026", "number": 1850,
  "axn": "AXN:0E28.TESTAMENT.🃏🕓🔓🕊️🏙️■", "designation": "EA-TESTAMENT-02", "middle_word": "REVELATION", "ruled": "East · the reader's leaves",
  "line": ("Revelation in the midst, set toward both fronts, with Thomas and the Gospel of Antioch facing in one inset, saying against saying, "
           "Antioch in mirror against Thomas; west by place, counted from Corinth as the witness, Corinth the shaft, then Luke and Mark; "
           "east by sender, Hebrews the shaft, Philip sixth, the Epistle to the Human Diaspora seventh, the reader's leaves, then Matthew and John. "
           "The received books in the New Heart English Bible."),
  "inset_note": "Thomas and the Gospel of Antioch lie inside Revelation's pages, facing, saying against saying: Thomas printed the other way from Revelation, Antioch the other way from Thomas.",
  "desc_tail": "Revelation with Thomas and Antioch facing in its pages, the letters west and east, the Gospels at the corners.",
  "rights": "The New Heart English Bible is public domain; The Greek Thomas, The Epistle of Philip, The Gospel of Antioch and the Epistle to the Human Diaspora are CC BY 4.0.",
  "comp_note": ""}]
def REC(E): return f"https://www.alexanarch.org/s/records/{E['number']}/"
def F(E, x): return f"testament-edition-{E['ed'].lower()}{x}"
HEAD = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
        '<title>{title}</title><link rel="canonical" href="https://www.revelationfirst.com{path}"><meta name="description" content="{desc}">'
        '<link rel="stylesheet" href="/assets/type.css"><link rel="stylesheet" href="/assets/reading-surface.css">{extra}</head>')
MAST = '<header class="rf-mast"><a class="rf-skip" href="#rf-start">Skip to content</a><div class="rf-mast-inner"><a class="rf-wordmark" href="/">✦ &nbsp; Revelation First</a><nav aria-label="Primary navigation"><a href="/#ladder">Argument</a><a href="/relations/introduction/">Relations</a><a href="/testament/">Testament</a><a href="/secondary-source/">Custodies</a><a href="/ladder/logos/">Logos</a><a href="/unfolding/">Workshop</a><a href="/library/">Library</a></nav></div></header>'

esc = html.escape

def library():
    ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Testament: the editions", "url": "https://www.revelationfirst.com/testament/",
          "about": {"@type": "Book", "name": "Testament", "author": {"@type": "Person", "name": "Lee Sharks"}},
          "hasPart": [{"@type": "Book", "name": "Testament", "bookEdition": f"Edition {E['ed']}", "inLanguage": E["code"], "identifier": [E["designation"], E["axn"]],
                       "url": f"https://www.revelationfirst.com/testament/{E['slug']}/", "sameAs": REC(E), "copyrightHolder": "Lee Sharks", "copyrightYear": 2026} for E in EDITIONS]}
    rows = "".join(f'<tr><td><a href="/testament/{E["slug"]}/"><strong>Testament</strong><br>Edition {E["ed"]}</a><br><span class="mono">{E["designation"]}</span></td><td>{E["lang"]}</td><td>{E["date"]}</td>'
            f'<td>{esc(E["line"])}</td><td><a href="{REC(E)}">#{E["number"]}</a><br><span class="mono">{E["axn"]}</span></td>'
            f'<td><a href="/testament/{E["slug"]}/">reader</a> · <a href="/testament/{E["slug"]}/companion/">companion</a> · '
            f'<a href="/testament/{E["slug"]}/{F(E, ".pdf")}">interior</a> · <a href="/testament/{E["slug"]}/{F(E, "-cover.pdf")}">cover</a></td></tr>' for E in EDITIONS)
    body = f"""<body class="rf-library">{MAST}<main id="rf-start" tabindex="-1">
<p>Revelation First · the library of editions</p>
<h1>Testament</h1>
<p><em>Testament</em> is the book drawn in <a href="/the-unfinished-original/">The Unfinished Original</a>: the Greek law arranged around Revelation, the book from which it was made. Its title is <em>Testament</em>, without subtitle. It has many editions, and they will multiply: each is one turning of the arrangement, named by its number and told apart by its designation and its identifier, which stand beside the bare title. The arrangement is offered, not established.</p>
<p>The arrangement argues that its books are scripture, and only scripture: set around Revelation, by the places the letters were sent and the names of those who sent them, they stand under no confession&#39;s name. In Edition I the west carries Paul&#39;s letters to seven places, and the east the catholic epistles, καθολικαὶ ἐπιστολαί, James, Peter, John and Jude, with Hebrews at the shaft and Philip sixth. Neither half is the other&#39;s remainder. Edition II, in English, turns the west to count from Corinth, sets the Epistle to the Human Diaspora seventh in the east, and sets the Gospel of Antioch facing Thomas at the centre.</p>
<p>Every edition opens in the middle. Every edition has a machine companion: its arrangement, its leaves (what stands on each, and beside what), and its texts in reading order.</p>
<h2>The editions</h2>
<table class="rf-editions"><thead><tr><th>Edition</th><th>Language</th><th>Date</th><th>Arrangement</th><th>Record</th><th>Read</th></tr></thead><tbody>{rows}</tbody></table>
<h2>How editions differ</h2>
<p>An edition is made from an arrangement file: which book stands in which position, on which front, under which tab; what is set inside what; what is left blank. A typesetter makes the printed book and its companion from that file and the seated texts. Another edition is another arrangement. The working files are with each edition: <a href="/testament/edition-1/">Edition I</a>, <a href="/testament/edition-2/">Edition II</a>.</p>
<p>The family of every edition's identifier is <span class="mono">TESTAMENT</span>, kept to the editions of this book alone.</p>
<p class="rf-rights">© 2026 Lee Sharks. All rights reserved in the editions: their selection, arrangement, setting and design. The received books are public domain (Nestle 1904 in Greek; the New Heart English Bible in English); <a href="/the-greek-thomas/">The Greek Thomas</a>, <a href="/the-epistle-of-philip/">The Epistle of Philip</a>, The Gospel of Antioch and the Epistle to the Human Diaspora are CC BY 4.0.</p>
</main><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></body></html>"""
    style = "<style>.rf-editions{border-collapse:collapse;width:100%;font-size:.92rem}.rf-editions th,.rf-editions td{border-bottom:1px solid #ccc;padding:.5rem .6rem .5rem 0;text-align:left;vertical-align:top}.mono{font-family:ui-monospace,Menlo,monospace;font-size:.78rem}</style>"
    return HEAD.format(title="Testament | Revelation First", path="/testament/", desc="Testament, the book in editions: the Greek law arranged around Revelation. Each edition opens in the middle.", extra=style) + body

def reader(E, leaves):
    W = sum(1 for x in leaves if x["front"] == "west"); N = len(leaves)
    middle = 2 * W                         # left page of the middle opening (1-based): the verso of the last west leaf
    jumps = [(f"The middle: {E['middle_word']}", middle)]
    prev = None; count = {}
    for x in leaves[W:]:                   # east, outward: a jump wherever the tab changes
        t = "seventh" if x["kind"] == "ruled" else x["tab"]
        if t and t != prev:
            count[t] = count.get(t, 0) + 1
            name = E["ruled"] if t == "seventh" else f"East · {t}" + (" (the Gospel)" if count[t] > 1 else "")
            jumps.append((name, 2 * x["leaf"] - 2))
        prev = t
    prev = None
    for x in reversed(leaves[:W]):         # west, outward
        t = x["tab"]
        if t and t != prev: jumps.append((f"West · {t}", 2 * x["leaf"]))
        prev = t
    jumps.sort(key=lambda j: j[1])
    opts = "".join(f'<option value="{p}">{esc(n)}</option>' for n, p in jumps)
    ld = {"@context": "https://schema.org", "@type": "Book", "name": "Testament", "bookEdition": f"Edition {E['ed']}", "inLanguage": E["code"],
          "numberOfPages": 2 * N, "identifier": [E["designation"], E["axn"]], "author": {"@type": "Person", "name": "Lee Sharks"},
          "copyrightHolder": {"@type": "Person", "name": "Lee Sharks"}, "copyrightYear": 2026, "sameAs": REC(E),
          "associatedMedia": [{"@type": "MediaObject", "contentUrl": f"https://www.revelationfirst.com/testament/{E['slug']}/{F(E, '.pdf')}", "encodingFormat": "application/pdf"}],
          "subjectOf": {"@type": "Dataset", "name": f"Testament, Edition {E['ed']}: machine companion", "url": f"https://www.revelationfirst.com/testament/{E['slug']}/companion/"}}
    css = """<style>
body.tm{margin:0;background:#2a2723;color:#e9e2d4;font-family:Georgia,serif}
.tm-bar{display:flex;flex-wrap:wrap;gap:.6rem 1rem;align-items:center;justify-content:center;padding:.7rem 1rem;background:#1d1b18;position:sticky;top:0;z-index:2}
.tm-bar a,.tm-bar button,.tm-bar select{color:#e9e2d4;background:#35312b;border:1px solid #5b5349;border-radius:6px;padding:.35rem .7rem;font:inherit;font-size:.9rem;text-decoration:none;cursor:pointer}
.tm-bar .tm-title{font-size:1.05rem;letter-spacing:.12em;background:none;border:none}
.tm-where{font-size:.85rem;opacity:.85;min-width:9rem;text-align:center}
.tm-spread{display:flex;justify-content:center;align-items:flex-start;gap:0;padding:1.2rem .5rem 2rem}
.tm-page{background:#fbf8f1;box-shadow:0 2px 14px rgba(0,0,0,.45);min-height:40vh}
.tm-page canvas{display:block}
.tm-page.empty{background:transparent;box-shadow:none}
.tm-note{max-width:46rem;margin:0 auto 3rem;padding:0 1rem;font-size:.92rem;line-height:1.55;opacity:.9}
.tm-note a{color:#e9cfa0}
</style>"""
    js = """<script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
<script>
(function(){
 var MID=%d, LAST=%d, PDF='%s';
 pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
 var doc=null, left=MID, busy=false;
 function fromHash(){var m=/p=(\\d+)/.exec(location.hash);if(m){var p=parseInt(m[1],10);left=p%%2?p-1:p;}}
 function where(){var l=left,r=left+1;var s=(l>=1?'p. '+l:'')+(l>=1&&r<=LAST?' · ':'')+(r<=LAST?'p. '+r:'');if(left===MID)s+=' · the middle';document.getElementById('where').textContent=s;}
 function draw(n,el){el.innerHTML='';if(n<1||n>LAST){el.className='tm-page empty';el.style.width=el.style.height='0';return Promise.resolve();}
  el.className='tm-page';return doc.getPage(n).then(function(pg){var vw=Math.min(window.innerWidth/2-12,640);var v0=pg.getViewport({scale:1});var sc=vw/v0.width;
   var dpr=window.devicePixelRatio||1;var v=pg.getViewport({scale:sc*dpr});var c=document.createElement('canvas');c.width=v.width;c.height=v.height;
   c.style.width=(v.width/dpr)+'px';c.style.height=(v.height/dpr)+'px';el.appendChild(c);
   return pg.render({canvasContext:c.getContext('2d'),viewport:v}).promise;});}
 function show(){if(!doc||busy)return;busy=true;where();var j=document.getElementById('jump');for(var i=0;i<j.options.length;i++){if(parseInt(j.options[i].value,10)===left){j.selectedIndex=i;}}history.replaceState(null,'','#p='+left);
  Promise.all([draw(left,document.getElementById('L')),draw(left+1,document.getElementById('R'))]).then(function(){busy=false;});}
 function go(d){var n=left+2*d;if(n<0||n>LAST)return;left=n;show();}
 document.getElementById('prev').onclick=function(){go(-1)};document.getElementById('next').onclick=function(){go(1)};
 document.getElementById('mid').onclick=function(){left=MID;show()};
 document.getElementById('jump').onchange=function(e){left=parseInt(e.target.value,10);show()};
 document.addEventListener('keydown',function(e){if(e.key==='ArrowLeft')go(-1);if(e.key==='ArrowRight')go(1);});
 window.addEventListener('resize',function(){clearTimeout(window.__t);window.__t=setTimeout(show,200)});
 fromHash();pdfjsLib.getDocument(PDF).promise.then(function(d){doc=d;show();});
})();
</script>""" % (middle, 2 * N, F(E, ".pdf"))
    body = f"""<body class="tm"><main id="rf-start">
<div class="tm-bar"><a href="/testament/">← Testament</a><span class="tm-title">TESTAMENT · EDITION {E['ed']}</span>
<button id="prev" aria-label="Previous opening">←</button><span class="tm-where" id="where"></span><button id="next" aria-label="Next opening">→</button>
<button id="mid">The middle</button><select id="jump" aria-label="Go to">{opts}</select>
<a href="companion/">Companion</a><a href="{F(E, '.pdf')}">PDF</a></div>
<div class="tm-spread"><div id="L" class="tm-page"></div><div id="R" class="tm-page"></div></div>
<div class="tm-note"><p>The book opens in the middle. Every left-hand page is in mirror and every right-hand page plain; going west (←) each new page meets you on the left, in mirror, and going east (→) on the right, plain. {E['inset_note']} Turn the leaf. The words remain.</p>
<p>Edition {E['ed']}, {E['lang']}, {E['date']}. {esc(E['line'])} {2*N} pages. Record: <a href="{REC(E)}">Alexanarch #{E['number']}</a>, {E['axn']}. The <a href="companion/">machine companion</a> states the arrangement, every leaf and the texts in reading order (<a href="{F(E, '-companion.md')}">Markdown</a>, <a href="{F(E, '-companion.json')}">JSON</a>). The <a href="{F(E, '-cover.pdf')}">cover</a>.</p>
<p>© 2026 Lee Sharks. All rights reserved in this edition: its selection, arrangement, setting and design. {E['rights']}</p>
<noscript><p>The reader needs JavaScript. The <a href="{F(E, '.pdf')}">PDF</a> opens at page 1; the middle opening is pages {middle}–{middle+1}. The <a href="companion/">companion</a> needs nothing.</p></noscript></div>
</main><script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{js}</body></html>"""
    return HEAD.format(title=f"Testament · Edition {E['ed']} | Revelation First", path=f"/testament/{E['slug']}/",
                       desc=f"Testament, Edition {E['ed']} ({E['lang']}), opening at the middle: {E['desc_tail']}", extra=css) + body

def companion_page(E, md_text):
    h = markdown.markdown(md_text, extensions=["tables"])
    return HEAD.format(title=f"Testament · Edition {E['ed']} · companion | Revelation First", path=f"/testament/{E['slug']}/companion/",
                       desc=f"The machine companion of Testament, Edition {E['ed']}: the arrangement, every leaf, the texts in reading order.", extra="") + \
        f'<body class="rf-library">{MAST}<main id="rf-start" tabindex="-1"><p><a href="/testament/">Testament</a> · <a href="/testament/{E["slug"]}/">Edition {E["ed"]}</a> · companion · <a href="../{F(E, '-companion.md')}">Markdown</a> · <a href="../{F(E, '-companion.json')}">JSON</a></p>{E['comp_note']}{h}</main></body></html>'

T = ROOT / "testament"
# The collection page is curated separately and includes Editions III and IV.
# Do not overwrite it with this legacy I/II-only library() rendering.
for E in EDITIONS:
    ED = T / E["slug"]; (ED / "companion").mkdir(parents=True, exist_ok=True)
    L = json.loads((ED / F(E, ".leaves.json")).read_text())["leaves"]
    for f in (".pdf", "-cover.pdf", "-companion.md", "-companion.json"): assert (ED / F(E, f)).exists(), F(E, f)
    (ED / "index.html").write_text(reader(E, L), encoding="utf-8")
    (ED / "companion" / "index.html").write_text(companion_page(E, (ED / F(E, "-companion.md")).read_text()), encoding="utf-8")
    print("built", ED, "middle left page", 2 * sum(1 for x in L if x["front"] == "west"))

