"""Exact SVG views of the declared Gospel placements; no generated image data."""
from html import escape
from gospel_checks import POLES,CORNERS,PAIRINGS

def panel(layout,title,interactive=True,xoffset=0):
    def xy(book):
        x,y=layout[book];return 160+100*x,150-100*y
    groups=[]
    for key,p in PAIRINGS.items():
        lines=[]
        for n,(a,b) in enumerate(p['pairs']):
            x1,y1=xy(a);x2,y2=xy(b)
            lines.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{["#a04e25","#247a80"][n]}" stroke-width="3"/>')
        hidden=' hidden' if key!='births-beginnings' else ''
        if interactive:groups.append(f'<g class="axis-pair{hidden}" data-pairing="{key}">{"".join(lines)}</g>')
        elif key=='births-beginnings':groups.extend(lines)
    nodes=[]
    for b in layout:
        x,y=xy(b)
        nodes.append(f'<g><rect x="{x-44}" y="{y-14}" width="88" height="28" rx="8" fill="#fbf8f1" stroke="#776850"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="15" fill="#27231d">{b}</text></g>')
    centre='<rect x="108" y="130" width="104" height="40" rx="7" fill="#fbf8f1" stroke="#776850"/><text x="160" y="147" text-anchor="middle" font-size="13" fill="#27231d">Revelation</text><text x="160" y="161" text-anchor="middle" font-size="10" fill="#625849">Thomas within</text>'
    return f'<g transform="translate({xoffset},0)"><text x="160" y="21" text-anchor="middle" font-size="15" fill="#27231d">{escape(title)}</text>{"".join(groups)}{centre}{"".join(nodes)}</g>'

def svg(layout,title):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 295" role="img" aria-label="{escape(title)}" style="width:100%;height:auto;background:#fbf8f1;border-radius:8px">{panel(layout,title)}</svg>'

def html():
    buttons=''.join(f'<button type="button" data-axis="{k}" aria-pressed="{str(k=="births-beginnings").lower()}">{escape(p["label"])}</button>' for k,p in PAIRINGS.items())
    return f'''<figure class="axis-explorer"><figcaption>Hold the book names fixed; follow one pairing between the two placements.</figcaption><div class="axis-buttons">{buttons}</div><div class="axis-views">{svg(POLES,'At the poles')}{svg(CORNERS,'At the corners')}</div><p id="axis-readout">Births and beginnings: opposite at the poles; neighbours at the corners.</p><p class="small">Mark north / John south is a displayed choice. Swapping those poles leaves the opposition test unchanged. Lines follow declared pairings; their historical significance rests on the passage routes.</p></figure>'''

def script():
    return '''(()=>{const root=document.querySelector('.axis-explorer');if(!root)return;const readout={'births-beginnings':'Births and beginnings: opposite at the poles; neighbours at the corners.','affiliations':'Affiliations: neighbours in both views; the western and eastern pairs become the two sides.','third':'Third pairing: neighbours at the poles; opposite at the corners.'};for(const b of root.querySelectorAll('[data-axis]'))b.addEventListener('click',()=>{for(const p of root.querySelectorAll('.axis-pair'))p.classList.toggle('hidden',p.dataset.pairing!==b.dataset.axis);for(const c of root.querySelectorAll('[data-axis]'))c.setAttribute('aria-pressed',String(c===b));root.querySelector('#axis-readout').textContent=readout[b.dataset.axis];});})();'''

def static_svg():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 335" role="img" aria-label="Gospel pairings before and after relocation"><rect width="640" height="335" fill="#fbf8f1"/>{panel(POLES,'At the poles',False)}{panel(CORNERS,'At the corners',False,320)}<text x="320" y="312" text-anchor="middle" font-size="12" fill="#27231d">Births and beginnings: opposite → neighbours. Book identities held fixed.</text><text x="320" y="329" text-anchor="middle" font-size="10" fill="#625849">A declared placement transform; not a recovered chronology. Mark / John north–south remains open.</text></svg>'''
