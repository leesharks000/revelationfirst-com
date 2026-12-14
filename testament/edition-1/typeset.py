"""Testament, a print interior from an arrangement file.

Every source page is laid out once, as a plain face designed as a recto (spine
on the left, fore-edge on the right), and stored as a PDF form. Each leaf
prints that form twice: the recto plain, the verso the same form reflected
horizontally (the ink through the leaf). Physical order runs from the west
cover to the east cover: the west front reversed (outermost first), then the
east front. In Revelation's pages Thomas is set in an inset rectangle at the
spine, a smaller book in the book, and is reflected on the plain face, so that
where Revelation is plain Thomas is in mirror, and where Revelation is in
mirror Thomas is plain. The inset is widened until both books end on the same
page.

usage: python3 typeset.py arrangement.json out.pdf [--proof]
"""
import json, sys, pathlib, math
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = pathlib.Path(__file__).parent
FONTDIR = '/usr/share/fonts/truetype/google-fonts/ofl/cardo/'
pdfmetrics.registerFont(TTFont('R', FONTDIR + 'Cardo-Regular.ttf'))
pdfmetrics.registerFont(TTFont('B', FONTDIR + 'Cardo-Bold.ttf'))
pdfmetrics.registerFont(TTFont('I', FONTDIR + 'Cardo-Italic.ttf'))
import os
DEBUG = os.environ.get("TDEBUG")
TOL = 6.0
IN = 72.0
W_ = pdfmetrics.stringWidth

def greek_numeral(n):
    U = ['', 'α', 'β', 'γ', 'δ', 'ε', 'ϛ', 'ζ', 'η', 'θ']
    T = ['', 'ι', 'κ', 'λ', 'μ', 'ν', 'ξ', 'ο', 'π', 'ϟ']
    H = ['', 'ρ', 'σ', 'τ', 'υ', 'φ', 'χ', 'ψ', 'ω', 'ϡ']
    s = ''
    if n >= 1000: s += '͵' + U[n // 1000]; n %= 1000
    return s + H[n // 100] + T[(n // 10) % 10] + U[n % 10] + 'ʹ'

# ---------------------------------------------------------------- tokens
class Flow:
    """A stream of words from a module, taken a line at a time."""
    def __init__(self, mod, size, numbers, label_kind='verse'):
        self.size = size; self.toks = []; self.pos = 0
        sup = size * 0.58
        for bi, b in enumerate(mod['blocks']):
            first = True
            for r in b['runs']:
                pieces = []
                if numbers and 'c' in r and r.get('v') == 1:
                    pieces.append(('B', size, str(r['c']), 0.0)); pieces.append(('SP', size, ' ', 0))
                elif numbers and 'v' in r:
                    pieces.append(('R', sup, str(r['v']), size * 0.36)); pieces.append(('GAP', sup, '', 0))
                if numbers and 'n' in r:
                    pieces.append(('R', sup, str(r['n']), size * 0.36)); pieces.append(('GAP', sup, '', 0))
                pieces.append(('B' if r.get('b') else 'R', size, r['t'], 0.0))
                w = 0.0
                for f, s, t, rise in pieces:
                    if f == 'SP': w += W_(' ', 'R', s)
                    elif f == 'GAP': w += s * 0.25
                    else: w += W_(t, f, s)
                self.toks.append({'p': pieces, 'w': w, 'start': first, 'k': b['k'],
                                  'cont': b.get('cont', False), 'sub': b.get('sub', False),
                                  'end': False})
                first = False
            if self.toks: self.toks[-1]['end'] = True
        self.space = W_(' ', 'R', size)

    def done(self): return self.pos >= len(self.toks)
    def reset(self): self.pos = 0

    def line(self, width):
        """Take one line of at most `width`; return (items, justify, indent)."""
        if self.done(): return None
        t0 = self.toks[self.pos]
        indent = 0.0
        if t0['start'] and t0['k'] == 'p' and not t0['cont'] and not t0['sub']: indent = self.size * 1.0
        if t0['k'] == 'l': indent = self.size * (2.0 if t0['start'] else 3.0)
        if t0['sub']: indent = 0.0
        avail = width - indent
        words = []; w = 0.0
        while not self.done():
            t = self.toks[self.pos]
            if words and t['start']: break
            add = t['w'] + (self.space if words else 0)
            if words and w + add > avail: break
            words.append(t); w += add; self.pos += 1
            if t['end']: break
        last = words[-1]['end']
        justify = (not last) and words[0]['k'] == 'p' and len(words) > 1
        return {'words': words, 'natural': w, 'avail': avail, 'indent': indent,
                'justify': justify, 'sub': words[0]['sub']}

    def _mkline(self, words, avail, indent, last):
        nat = sum(t['w'] for t in words) + self.space * (len(words) - 1)
        justify = (not last) and words[0]['k'] == 'p' and len(words) > 1
        return {'words': words, 'natural': nat, 'avail': avail, 'indent': indent,
                'justify': justify, 'sub': words[0]['sub']}

    def blocks(self):
        i = 0; n = len(self.toks)
        while i < n:
            j = i
            while not self.toks[j]['end']: j += 1
            yield i, j + 1; i = j + 1

    def break_all(self, width_of, const=False):
        """All lines of the flow. width_of(g) gives the measure of global line g.
        Justified paragraphs are broken by total fit (least demerits); verse
        lines and subscripts are set ragged, line by line."""
        out = []; g = 0
        for a, b in self.blocks():
            t0 = self.toks[a]
            if t0['k'] != 'p' or t0['sub']:
                self.pos = a
                while self.pos < b:
                    ln = self.line(width_of(g)); out.append(ln); g += 1
                continue
            ind = 0.0 if t0['cont'] else self.size
            sp = self.space; stretch = sp * 1.0; shrink = sp * 0.30
            W = [t['w'] for t in self.toks[a:b]]; n = b - a
            import heapq
            best = {(0, 0): (0.0, None, 0)}
            agenda = [(0, 0)]; seen = set()
            while agenda:
                k, L = heapq.heappop(agenda)
                if (k, L) in seen: continue
                seen.add((k, L))
                d0 = best[(k, L)][0]
                LL = best[(k, L)][2] if len(best[(k, L)]) > 2 else L
                width = width_of(g + LL) - (ind if k == 0 else 0)
                nat = -sp; cnt = 0
                for e in range(k, n):
                    nat += W[e] + sp; cnt += 1
                    last = (e == n - 1)
                    gaps = cnt - 1
                    if nat > width + gaps * shrink and cnt > 1: break
                    if nat <= width:
                        r = 0.0 if last else ((width - nat) / (gaps * stretch) if gaps else 9.0)
                    else:
                        r = (width - nat) / (gaps * shrink) if gaps else -9.0
                    if r < -1.0 and cnt > 1: continue
                    if not last and r > TOL:
                        forced = cnt == 1 and (e + 1 >= n or nat + sp + W[e + 1] > width + shrink)
                        if cnt > 1 or not forced:
                            if not (cnt == 1 and forced): continue
                    bad = min(100 * abs(r) ** 3, 10000)
                    dem = (1 + bad) ** 2 + (3000 if (not last and r > 2.0) else 0)
                    key = (e + 1, 0 if const else L + 1)
                    if key not in best or d0 + dem < best[key][0]:
                        best[key] = (d0 + dem, (k, L), LL + 1)
                    if not last and key not in seen: heapq.heappush(agenda, key)
            ends = [kv for kv in best if kv[0] == n]
            if not ends:                      # no fit within tolerance: set greedily
                self.pos = a
                while self.pos < b:
                    out.append(self.line(width_of(g))); g += 1
                continue
            node = min(ends, key=lambda kv: best[kv][0])
            path = []
            while node != (0, 0):
                prev = best[node][1]; path.append((prev[0], node[0], best[node][2] - 1)); node = prev
            for k, e, L in reversed(path):
                words = self.toks[a + k:a + e]
                width = width_of(g + L)
                indent = ind if k == 0 else 0.0
                out.append(self._mkline(words, width - indent, indent, e == n))
            g += len(path)
        self.pos = len(self.toks)
        return out

def greedy_all(fl, width_of):
    fl.reset(); out = []; g = 0
    while not fl.done():
        out.append(fl.line(width_of(g))); g += 1
    return out

def draw_line(ops, ln, x, y):
    gaps = len(ln['words']) - 1
    extra = (ln['avail'] - ln['natural']) / gaps if (ln['justify'] and gaps) else 0.0
    cx = x + ln['indent']
    if ln['sub']: cx = x + (ln['avail'] - ln['natural']) / 2
    for i, t in enumerate(ln['words']):
        px = cx
        for f, s, txt, rise in t['p']:
            if f == 'SP': px += W_(' ', 'R', s); continue
            if f == 'GAP': px += s * 0.25; continue
            ops.append(('t', f, s, px, y + rise, txt)); px += W_(txt, f, s)
        cx += t['w'] + (W_(' ', 'R', t['p'][-1][1]) + extra)

# ---------------------------------------------------------------- page geometry
class Geo:
    def __init__(self, A):
        P = A['page']; T = A['type']
        self.b = P['bleed_in'] * IN
        self.W = (P['trim_in'][0] + 2 * P['bleed_in']) * IN
        self.H = (P['trim_in'][1] + 2 * P['bleed_in']) * IN
        self.tw, self.th = P['trim_in'][0] * IN, P['trim_in'][1] * IN
        self.x0 = self.b + P['inner_in'] * IN
        self.x1 = self.b + self.tw - P['outer_in'] * IN
        self.top = self.b + self.th - P['top_in'] * IN
        self.bot = self.b + P['bottom_in'] * IN
        self.size, self.lead = T['size'], T['leading']
        self.nlines = int((self.top - self.bot) / self.lead)
        self.width = self.x1 - self.x0
    def baseline(self, j): return self.top - self.size * 0.8 - j * self.lead

def page_furniture(G, ops, head=None, folio=None, tab=None):
    if head:
        s = 7.6
        ops.append(('t', 'R', s, G.x0 + (G.width - W_(head, 'R', s)) / 2, G.top + 16, head))
    if folio:
        s = 8.5
        ops.append(('t', 'R', s, G.x0 + (G.width - W_(folio, 'R', s)) / 2, G.bot - 26, folio))
    if tab is not None: draw_tab(G, ops, tab)

def draw_tab(G, ops, tab):
    """Thumb tab bleeding off the fore-edge (right side of the plain face)."""
    label, pos, shaft = tab['label'], tab['pos'], tab.get('shaft', False)
    th = G.th; b = G.b
    if pos == 'top': y0, y1 = 0.35, 1.15
    elif pos == 'bottom': y0, y1 = th / IN - 1.15, th / IN - 0.35
    else:
        top, bottom = 1.40, th / IN - 1.40
        step = (bottom - top) / 7
        y0, y1 = top + (pos - 1) * step + 0.04, top + pos * step - 0.04
    ya, yb = b + th - y1 * IN, b + th - y0 * IN          # pdf coords
    depth = (0.30 if shaft else 0.22) * IN
    xa = b + G.tw - depth
    ops.append(('r', xa, ya, G.W - xa, yb - ya, 0.0))
    if label:
        s = 6.6
        ops.append(('rt', 'B', s, xa + depth / 2 + s * 0.33, (ya + yb) / 2, label, 1.0))

# ---------------------------------------------------------------- setting books
def set_book(G, mod, A, numbers, head, tab, first_title=None):
    """Pages for one module at full measure. Returns list of op-lists."""
    fl = Flow(mod, G.size, numbers)
    lines = fl.break_all(lambda g: G.width, const=True)
    pages = []; li = 0
    while li < len(lines):
        ops = []; j = 0
        if not pages:
            t = first_title or mod['title']; s = 15
            ops.append(('t', 'R', s, G.x0 + (G.width - W_(t, 'R', s)) / 2, G.baseline(1), t))
            j = 4
        while j < G.nlines and li < len(lines):
            draw_line(ops, lines[li], G.x0, G.baseline(j)); j += 1; li += 1
        pages.append({'ops': ops, 'head': head if len(pages) else None, 'tab': tab})
    return pages

def set_middle(G, A, mods):
    """Revelation with Thomas inset, the inset widened until both end on one page."""
    M = A['middle']; ins = M['inset']; T = A['type']
    rev, tho = mods[M['book']], mods[ins['book']]
    gap = 9.0; pad = 7.0
    LEAD = [T['inset_leading']]
    FR = Flow(rev, G.size, A['numbers']['verses'])
    FT = Flow(tho, T['inset_size'], A['numbers']['logia'])
    def layout(wI, render=False, kp=False):
        hI = min(wI * ins['aspect'], G.top - G.bot - 4 * G.lead)
        cy = (G.top + G.bot) / 2
        iy0, iy1 = cy - hI / 2, cy + hI / 2
        ix0 = G.x0; ix1 = G.x0 + wI
        isz, ilead = T['inset_size'], LEAD[0]
        inner_w = wI - 2 * pad
        itop = iy1 - pad - 9          # below the inset's own running head
        ibot = iy0 + pad + 9          # above its own folio
        nil = int((itop - ibot) / ilead)
        # global line g of Revelation -> (page, j, x, w)
        slots = []
        pg = 0
        while len(slots) < 4000:
            for j in range(4 if pg == 0 else 0, G.nlines):
                y = G.baseline(j)
                if y - G.size * 0.3 < iy1 + gap and y + G.size * 0.8 > iy0 - gap:
                    slots.append((pg, j, ix1 + gap, G.x1 - (ix1 + gap)))
                else:
                    slots.append((pg, j, G.x0, G.width))
            pg += 1
            if pg > 120: break
        tslots = []
        pg = 0
        while len(tslots) < 4000 and pg <= 120:
            for k in range(3 if pg == 0 else 0, nil): tslots.append((pg, k))
            pg += 1
        brk = (lambda f, wf: f.break_all(wf)) if kp else greedy_all
        rlines = brk(FR, lambda g: slots[g][3])
        tlines = (FT.break_all(lambda g: inner_w, const=True) if kp else greedy_all(FT, lambda g: inner_w))
        rlast = (slots[len(rlines) - 1][0], slots[len(rlines) - 1][1] + 1)
        tlast = (tslots[len(tlines) - 1][0], tslots[len(tlines) - 1][1] + 1)
        npages = max(rlast[0], tlast[0]) + 1
        if not render:
            return None, rlast, tlast, (wI, hI, nil)
        pages = []
        for pn in range(npages):
            ops = []; inset = []
            if pn == 0:
                t = M['middle_title']; s = 17
                ops.append(('t', 'R', s, G.x0 + (G.width - W_(t, 'R', s)) / 2, G.baseline(1), t))
                t = ins['title']; s = isz * 1.35
                inset.append(('t', 'R', s, ix0 + (wI - W_(t, 'R', s)) / 2, itop - s, t))
            for g, ln in enumerate(rlines):
                p_, j, x, w = slots[g]
                if p_ == pn: draw_line(ops, ln, x, G.baseline(j))
            for g, ln in enumerate(tlines):
                p_, k = tslots[g]
                if p_ == pn: draw_line(inset, ln, ix0 + pad, itop - isz * 0.8 - k * ilead)
            if pn:
                s = 5.2; ih = ins['title']
                inset.append(('t', 'R', s, ix0 + (wI - W_(ih, 'R', s)) / 2, iy1 - pad - 4, ih))
            f = greek_numeral(pn + 1); s = 5.6
            inset.append(('t', 'R', s, ix0 + (wI - W_(f, 'R', s)) / 2, iy0 + pad - 1, f))
            block = [('rs', ix0, iy0, wI, hI, 0.45)] + inset
            ops.append(('mirror', ix0 + wI / 2, block) if ins['mirror_on_plain_face'] else ('group', block))
            pages.append({'ops': ops, 'head': 'ΑΠΟΚΑΛΥΨΙΣ ΙΩΑΝΟΥ' if pn else None, 'tab': None})
        return pages, rlast, tlast, (wI, hI, nil)
    import time
    nominal = T['inset_leading']
    cands = []
    for dl in [0, -0.05, 0.05, -0.1, 0.1, -0.15, 0.15, -0.2, 0.2, -0.25, 0.25, -0.3, 0.3]:
        LEAD[0] = nominal + dl
        wI = 1.6 * IN
        while wI < 3.2 * IN:
            _, rl, tl, g3 = layout(wI)
            if rl[0] == tl[0] or abs(rl[0] - tl[0]) <= 1:
                fr_, ft_ = rl[1] / G.nlines, tl[1] / g3[2]
                cands.append((abs(rl[0] - tl[0]) + abs(dl) * 0.5 + abs(fr_ - ft_) * 0.3 + (1 - min(fr_, ft_)) * 0.4, wI, LEAD[0]))
            wI += 0.01 * IN
    cands.sort()
    best = None; t0 = time.time()
    for sc, wI, ld in cands[:160]:
        LEAD[0] = ld
        _, rl, tl, g3 = layout(wI, kp=True)
        if DEBUG: print('kp', round(ld, 2), round(wI / IN, 2), rl, tl)
        if rl[0] == tl[0]:
            fr_, ft_ = rl[1] / G.nlines, tl[1] / g3[2]
            score = abs(fr_ - ft_) + (1 - min(fr_, ft_)) * 0.8 + abs(ld - nominal) * 0.5
            if best is None or score < best[0]: best = (score, wI, ld)
            if score < 0.12: break
    if DEBUG: print('kp search', round(time.time() - t0, 1), 's')
    if best is None: raise SystemExit('no inset width ends both books on one page')
    LEAD[0] = best[2]
    pages, rl, tl, geo = layout(best[1], render=True, kp=True)
    return pages, {'inset_width_in': round(best[1] / IN, 3), 'inset_height_in': round(geo[1] / IN, 3),
                   'inset_lines': geo[2], 'inset_leading_pt': round(LEAD[0], 2), 'revelation_ends': rl, 'thomas_ends': tl, 'pages': len(pages)}

def set_blank(G, n, tab):
    pages = []
    for _ in range(n):
        ops = []
        for j in range(1, G.nlines):
            y = G.baseline(j) - 2
            ops.append(('l', G.x0, y, G.x1, y, 0.3, 0.55))
        pages.append({'ops': ops, 'head': None, 'tab': tab, 'blank': True})
    return pages

def title_page(G, title):
    s = 30
    return {'ops': [('t', 'R', s, G.x0 + (G.width - W_(title, 'R', s)) / 2, G.b + G.th * 0.62, title)],
            'head': None, 'tab': None, 'nofolio': True}

def colophon_page(G, A, stats):
    lines = A['colophon']
    ops = []; y = G.top - 30
    for ln in lines:
        s = ln.get('size', 8.6); f = ln.get('font', 'R')
        words = ln['text'].split(' '); cur = ''
        rows = []
        for w in words:
            tst = (cur + ' ' + w).strip()
            if W_(tst, f, s) > G.width and cur: rows.append(cur); cur = w
            else: cur = tst
        if cur: rows.append(cur)
        for r in rows:
            x = G.x0 + ((G.width - W_(r, f, s)) / 2 if ln.get('center') else 0)
            ops.append(('t', f, s, x, y, r)); y -= s * 1.38
        y -= ln.get('after', 5)
    return {'ops': ops, 'head': None, 'tab': None, 'nofolio': True}

# ---------------------------------------------------------------- the fronts
def build(A):
    G = Geo(A)
    mods = {p.stem: json.loads(p.read_text()) for p in (HERE / 'modules').glob('*.json')}
    mid, stats = set_middle(G, A, mods)
    fronts = {}
    for side in ('west', 'east'):
        seq = [dict(p, src=p) for p in mid]
        for grp in A['fronts'][side]:
            tab = None
            if grp.get('tab') is not None:
                tab = {'label': grp['tab'], 'pos': grp['pos'], 'shaft': grp.get('shaft', False)}
            if 'blank' in grp:
                seq += set_blank(G, grp['blank']['leaves'], tab); continue
            for bk in grp['books']:
                m = mods[bk]
                seq += set_book(G, m, A, A['numbers']['verses'] if bk != 'philip' else False, m['title'], tab)
        for end in A['ends'][side]:
            seq.append(title_page(G, A['title']) if end == 'title' else colophon_page(G, A, stats))
        n = 0
        for p in seq:
            if not p.get('nofolio'):
                n += 1; p['folio'] = greek_numeral(n)
        fronts[side] = seq
    return G, fronts, stats

# ---------------------------------------------------------------- drawing
def run_ops(c, ops):
    for op in ops:
        k = op[0]
        if k == 't':
            _, f, s, x, y, txt = op; c.setFont(f, s); c.drawString(x, y, txt)
        elif k == 'r':
            _, x, y, w, h, g = op; c.setFillGray(g); c.rect(x, y, w, h, stroke=0, fill=1); c.setFillGray(0)
        elif k == 'rs':
            _, x, y, w, h, lw = op; c.setLineWidth(lw); c.rect(x, y, w, h, stroke=1, fill=0)
        elif k == 'l':
            _, xa, ya, xb, yb, lw, g = op; c.setLineWidth(lw); c.setStrokeGray(g); c.line(xa, ya, xb, yb); c.setStrokeGray(0)
        elif k == 'rt':
            _, f, s, x, y, txt, g = op
            c.saveState(); c.translate(x, y); c.rotate(90); c.setFillGray(g); c.setFont(f, s)
            c.drawCentredString(0, 0, txt); c.restoreState()
        elif k == 'mirror':
            _, cx, sub = op
            c.saveState(); c.translate(2 * cx, 0); c.scale(-1, 1); run_ops(c, sub); c.restoreState()
        elif k == 'group':
            run_ops(c, op[1])

def render(G, fronts, out, proof=False, only=None):
    c = canvas.Canvas(str(out), pagesize=(G.W, G.H))
    c.setTitle('Testament'); c.setAuthor('Lee Sharks (arrangement)')
    phys = list(reversed(fronts['west'])) + fronts['east']
    if only: phys = phys[only[0]:only[1]]
    made = {}
    def form_for(p):
        key = id(p.get('src', p))
        if key in made: return made[key]
        name = f'P{len(made)}'
        c.beginForm(name)
        ops = list(p['ops'])
        page_furniture(G, ops, p.get('head'), p.get('folio'), p.get('tab'))
        run_ops(c, ops)
        c.endForm(); made[key] = name
        return name
    for p in phys:
        for face in ('plain', 'mirror'):
            trim = (G.b, G.b, G.b + G.tw, G.b + G.th)
            c.setTrimBox(trim); c.setBleedBox((0, 0, G.W, G.H))
            name = form_for(p)
            if face == 'plain':
                c.doForm(name)
            else:
                c.saveState(); c.translate(G.W, 0); c.scale(-1, 1); c.doForm(name); c.restoreState()
            if proof:
                c.setLineWidth(0.25); c.setStrokeColorRGB(0.85, 0.2, 0.2)
                c.rect(G.b, G.b, G.tw, G.th, stroke=1, fill=0); c.setStrokeGray(0)
            c.showPage()
    c.save()
    return len(phys)

if __name__ == '__main__':
    A = json.loads(pathlib.Path(sys.argv[1]).read_text())
    A['colophon'] = json.loads((HERE / 'colophon.json').read_text())
    G, fronts, stats = build(A)
    # a Revelation page is the same object on both fronts: share its form
    for i, p in enumerate(fronts['east']):
        pass
    n = render(G, fronts, sys.argv[2], proof='--proof' in sys.argv)
    stats.update({'leaves': n, 'pdf_pages': 2 * n,
                  'west_source_pages': len(fronts['west']), 'east_source_pages': len(fronts['east'])})
    print(json.dumps(stats, ensure_ascii=False, indent=1))
