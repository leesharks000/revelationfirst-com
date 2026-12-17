#!/usr/bin/env python3
"""Render the authored introduction's bounded Markdown subset as a static reading page."""
from pathlib import Path
import argparse,html,re
ROOT=Path(__file__).resolve().parents[1]
SOURCE=ROOT/'relations/INTRODUCTION.md'
TARGET=ROOT/'relations/introduction/index.html'
def inline(s):
    s=html.escape(s)
    s=re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)',lambda m:'<a href="'+m[2]+'">'+m[1]+'</a>',s)
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
def render():
    lines=SOURCE.read_text().splitlines();out=[];i=0
    while i<len(lines):
        line=lines[i]
        if not line.strip():i+=1;continue
        if line.startswith('#'):
            level=len(line)-len(line.lstrip('#'));text=line[level:].strip();slug=re.sub(r'[^a-z0-9]+','-',text.lower()).strip('-')
            out.append(f'<h{level} id="{slug}">'+inline(text)+f'</h{level}>');i+=1;continue
        if line.startswith('|'):
            cells=lambda l:[inline(x.strip()) for x in l.strip().strip('|').split('|')]
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):rows.append(cells(lines[i]));i+=1
            assert len(rows)>2 and all(len(r)==len(rows[0]) for r in rows)
            out.append('<div class="table-scroll" tabindex="0" role="region" aria-label="Instrument layers"><table><thead><tr>'+''.join('<th scope="col">'+x+'</th>' for x in rows[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+x+'</td>' for x in r)+'</tr>' for r in rows[2:])+'</tbody></table></div>');continue
        if re.match(r'^\d+\. ',line):
            rows=[]
            while i<len(lines) and re.match(r'^\d+\. ',lines[i]):rows.append(re.sub(r'^\d+\. ','',lines[i]));i+=1
            out.append('<ol>'+''.join('<li>'+inline(x)+'</li>' for x in rows)+'</ol>');continue
        para=[]
        while i<len(lines) and lines[i].strip():para.append(lines[i]);i+=1
        out.append('<p>'+inline(' '.join(para))+'</p>')
    return '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Introducing the Open Relations Instrument | Revelation First</title><meta name="description" content="A guide to the Open Relations Instrument: passages, texts, scholarship, methods and an evolving Revelation-centered working model."><link rel="canonical" href="https://www.revelationfirst.com/relations/introduction/"><link rel="stylesheet" href="/assets/type.css"><link rel="stylesheet" href="/assets/reading-surface.css"><script defer src="/assets/reading-surface.js"></script><style>body{margin:0;background:#faf8f2;color:#29251f;font:18px/1.7 Georgia,serif}.intro{max-width:900px;margin:auto;padding:2rem 1.2rem 4rem}.intro h1{font-size:clamp(2.3rem,6vw,4.4rem);line-height:1.08;margin:1rem 0}.intro h2{font-size:1.55rem;line-height:1.25;margin:2.2rem 0 .7rem}.intro a{color:#79551e;text-underline-offset:.2em}.intro .eyebrow{font:12px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.12em;color:#79551e}.intro li{padding:.3rem 0}.table-scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-size:.92rem}th,td{text-align:left;vertical-align:top;padding:.7rem;border-bottom:1px solid #d6cbb9}th{font-family:system-ui,sans-serif}.entry{padding:1rem;border:1px solid #cbbb9c;border-radius:6px}.entry a{display:inline-block;margin-right:1rem}@media(max-width:600px){body{font-size:17px}.intro{padding:1rem .9rem 3rem}th,td{min-width:145px}}</style></head><body><header class="rf-mast"><a class="rf-skip" href="#content">Skip to content</a><div class="rf-mast-inner"><a class="rf-wordmark" href="/">✦ Revelation First</a><nav aria-label="Primary navigation"><a href="/#ladder">Argument</a><a href="/relations/introduction/">Relations</a><a href="/testament/">Testament</a><a href="/secondary-source/">Custodies</a><a href="/ladder/logos/">Logos</a><a href="/unfolding/">Workshop</a><a href="/library/">Library</a></nav></div></header><main class="intro" id="content"><p class="eyebrow">Introduction · updated 17 December 2026 · v0.3 · catalog v0.15.0</p><p class="entry"><a href="/relations/explorer/">Enter the graph →</a><a href="/relations/WORKPLAN-PROGRESS.md">Workplan progress</a><a href="/relations/INTRODUCTION.md">Markdown text</a></p>'''+''.join(out)+'''<p class="entry"><a href="/relations/explorer/">Explore the instrument →</a><a href="/relations/">Historical relation atlas</a></p></main></body></html>\n'''
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args();text=render()
    if args.check:assert TARGET.read_text()==text,'Introduction needs regeneration'
    else:TARGET.parent.mkdir(parents=True,exist_ok=True);TARGET.write_text(text)
    print('Introduction verified' if args.check else 'Introduction rendered')

