"""Extract Nestle 1904 books (biblicalhumanities XML, as seated in alexanarch
data/corpora/gnt-nestle1904) into Testament modules: blocks of runs.
Block: {"k":"p"|"l", "runs":[{"t":word+punct, "b":bold, "c":chap?, "v":verse?}]}"""
import json, sys, xml.etree.ElementTree as ET, pathlib
SEAT = pathlib.Path('/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/original')
OUT = pathlib.Path(__file__).parent / 'modules'
BOOKS = {'matthew':'01','mark':'02','luke':'03','john':'04','romans':'06','1corinthians':'07',
 '2corinthians':'08','galatians':'09','ephesians':'10','philippians':'11','colossians':'12',
 '1thessalonians':'13','2thessalonians':'14','1timothy':'15','2timothy':'16','titus':'17',
 'philemon':'18','hebrews':'19','james':'20','1peter':'21','2peter':'22','1john':'23',
 '2john':'24','3john':'25','jude':'26','revelation':'27'}

def extract(name):
    root = ET.parse(SEAT / f'{BOOKS[name]}-{name}.xml').getroot()
    title = root.find('title').text.strip()
    blocks = []; cur = None; pend = {}; nwords = 0
    def newblock(k, cont=False):
        nonlocal cur
        cur = {'k': k, 'runs': []}
        if cont: cur['cont'] = True
        blocks.append(cur)
    def walk(el, bold, chap):
        nonlocal cur, nwords
        for ch in el:
            tag = ch.tag
            if tag == 'title': continue
            if tag == 'p':
                newblock('p'); walk(ch, bold, chap); cur = None
            elif tag == 'lg':
                walk(ch, bold, chap); cur = None
            elif tag == 'l':
                newblock('l'); walk(ch, bold, chap); cur = None
            elif tag in ('div',):
                walk(ch, bold, chap)
            elif tag == 'q':
                walk(ch, bold or ch.get('rend') == 'bold', chap)
            elif tag == 'milestone' and ch.get('unit') == 'tc':
                d = (ch.get('display') or '').strip()
                if ch.get('type') == 'start': pend['pre'] = pend.get('pre','') + d
                elif cur is not None and cur['runs']: cur['runs'][-1]['t'] += d
            elif tag == 'milestone':
                mid = ch.get('id') or ch.get('osisID') or ch.get('osisId') or ch.get('sID')
                if not mid: continue
                v = mid.split('.')
                pend['c'] = int(v[1]); pend['v'] = int(v[2])
            elif tag == 'w':
                if cur is None: newblock('p', cont=True)
                r = {'t': pend.pop('pre','') + ch.text.strip(), 'b': bool(bold)}
                if 'v' in pend:
                    r['v'] = pend.pop('v'); r['c'] = pend.pop('c')
                cur['runs'].append(r); nwords += 1
            elif tag == 'pc':
                s = ch.text.strip().lstrip('>')
                if cur is None: newblock('p', cont=True)
                if s == '(' :
                    pend['open'] = s
                    cur['runs'].append({'t': '(', 'b': bold, 'glue': True})
                elif cur['runs']:
                    cur['runs'][-1]['t'] += s
                else:
                    cur['runs'].append({'t': s, 'b': bold})
            if ch.tail and ch.tail.strip():
                pass
    for chapter in root.findall('chapter'):
        walk(chapter, False, None)
    # glue '(' to the following word
    for b in blocks:
        out = []; glue = ''
        for r in b['runs']:
            if r.get('glue'): glue = '('; continue
            if glue: r = dict(r); r['t'] = glue + r['t']; glue = ''
            out.append(r)
        b['runs'] = out
    blocks = [b for b in blocks if b['runs']]
    mod = {'id': name, 'title': title, 'source': 'Nestle 1904 (biblicalhumanities/Nestle1904 @713f28a, seated as alexanarch EA-CORPORA-01/04)', 'words': nwords, 'blocks': blocks}
    (OUT / f'{name}.json').write_text(json.dumps(mod, ensure_ascii=False))
    return title, nwords, len(blocks)

if __name__ == '__main__':
    tot = 0
    for n in BOOKS:
        t, w, b = extract(n); tot += w
        print(f'{n:15} {t:24} words {w:6} blocks {b}')
    print('total words', tot)
