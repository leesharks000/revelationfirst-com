"""The cover of Testament, as one spread with bleed: east cover | spine | west cover.

Laid flat from outside, the right panel is the cover over the first leaf, the west; the left panel is the cover
over the last leaf, the east. The rule of the book holds from outside: the name reads plain on the west and in
mirror on the east. The spine width is leaves x caliper; the caliper is the printer's, set here as a default.

usage: python3 covers.py arrangement.json leaves out.pdf [caliper_in]
"""
import json, sys
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
pdfmetrics.registerFont(TTFont('R', '/usr/share/fonts/truetype/google-fonts/ofl/cardo/Cardo-Regular.ttf'))
IN = 72.0

def main(arr, leaves, out, caliper=0.0025):
    A = json.load(open(arr)); P = A['page']
    tw, th, b = P['trim_in'][0] * IN, P['trim_in'][1] * IN, P['bleed_in'] * IN
    spine = leaves * caliper * IN
    W, H = 2 * tw + spine + 2 * b, th + 2 * b
    c = canvas.Canvas(out, pagesize=(W, H)); c.setTitle('Testament: cover')
    c.setTrimBox((b, b, W - b, H - b)); c.setBleedBox((0, 0, W, H))
    title = A['title']; s = 34; ids = A.get('identifiers', [])
    def panel(cx):
        c.setFont('R', s); c.drawCentredString(cx, b + th * 0.62, title)
        y = b + th * 0.62 - 38          # the identifiers by the bare title
        for i, t in enumerate(ids):
            z = 13 if i == 0 else 11.5
            c.setFont('R', z); c.drawCentredString(cx, y, t); y -= z * 1.55
    # west (right panel), plain
    xw = b + tw + spine
    panel(xw + tw / 2)
    # east (left panel), in mirror
    c.saveState(); c.translate(b + tw / 2, 0); c.scale(-1, 1); panel(0); c.restoreState()
    # spine: the name, top to bottom
    c.saveState(); c.translate(b + tw + spine / 2, b + th / 2); c.rotate(-90)
    sp = title + ('   ' + A['designation'] if A.get('designation') else '')
    c.setFont('R', min(14, spine * 0.45)); c.drawCentredString(0, -min(14, spine * 0.45) * 0.35, sp); c.restoreState()
    # guides, outside the trim only: fold lines as short ticks in the bleed
    c.setLineWidth(0.3)
    for x in (b + tw, b + tw + spine):
        c.line(x, 0, x, b * 0.8); c.line(x, H, x, H - b * 0.8)
    c.showPage(); c.save()
    return {'spine_in': round(spine / IN, 3), 'width_in': round(W / IN, 3), 'height_in': round(H / IN, 3), 'caliper_in': caliper}

if __name__ == '__main__':
    cal = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0025
    print(json.dumps(main(sys.argv[1], int(sys.argv[2]), sys.argv[3], cal)))
