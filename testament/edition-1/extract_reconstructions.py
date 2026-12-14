"""Thomas (The Greek Thomas v1.0, Alexanarch #1835) and the Epistle of Philip
(v1.0, #1844), Greek only, from their revelationfirst.com pages' markdown.
Kept: [ ] restorations, < > / ⟨ ⟩ composed, ⟦ ⟧ fills and frame. Dropped: bold
(the Coptic's own Greek words) and the rule marks ᴿ ᴱ, which belong to the apparatus."""
import json, re, pathlib
RF = pathlib.Path('/home/claude/repos/revelationfirst-com')
OUT = pathlib.Path(__file__).parent / 'modules'
def clean(s):
    s = s.replace('**', '').replace('ᴿ', '').replace('ᴱ', '')
    return re.sub(r'\s+', ' ', s).strip()
def runs(text, label=None):
    rs = [{'t': w, 'b': False} for w in text.split(' ')]
    if label is not None: rs[0]['n'] = label
    return rs

def thomas():
    L = (RF / 'the-greek-thomas/THE-GREEK-THOMAS-v1.0.md').read_text().split('\n')
    blocks = []; i = 0
    heads = ['Prologue'] + [str(n) for n in range(1, 115)] + ['Subscript']
    idx = {l[3:].strip(): k for k, l in enumerate(L) if l.startswith('## ')}
    for h in heads:
        k = idx[h] + 1
        while not L[k].strip() or L[k].startswith('*'): k += 1
        g = clean(L[k])
        assert re.search('[α-ω]', g), h
        lab = None if h in ('Prologue', 'Subscript') else int(h)
        blocks.append({'k': 'p', 'runs': runs(g, lab), **({'sub': True} if h == 'Subscript' else {})})
    w = sum(len(b['runs']) for b in blocks)
    mod = {'id': 'thomas', 'title': 'ΚΑΤΑ ΘΩΜΑΝ', 'source': 'The Greek Thomas v1.0 (TACHYON), Alexanarch #1835, CC BY 4.0', 'words': w, 'blocks': blocks}
    (OUT / 'thomas.json').write_text(json.dumps(mod, ensure_ascii=False))
    return w, len(blocks)

def philip():
    L = (RF / 'the-epistle-of-philip/THE-EPISTLE-OF-PHILIP-v1.0.md').read_text().split('\n')
    start = next(k for k, l in enumerate(L) if l.startswith('## Part 4.'))
    end = next(k for k, l in enumerate(L) if l.startswith('## Part 5.'))
    blocks = []; k = start
    while k < end:
        l = L[k]
        if l.startswith('#### The prescript') or l.startswith('#### The closing'):
            j = k + 1
            while not L[j].startswith('> '): j += 1
            blocks.append({'k': 'p', 'runs': runs(clean(L[j][2:])), 'frame': True})
        elif l.startswith('**Greek.**'):
            blocks.append({'k': 'p', 'runs': runs(clean(l[len('**Greek.**'):]))})
        elif l.startswith('#### The colophon'):
            j = k + 1
            while not L[j].strip(): j += 1
            g = [p.strip() for p in L[j].split('·')][1]
            blocks.append({'k': 'p', 'runs': runs(g), 'sub': True})
        k += 1
    nunits = sum(1 for b in blocks if not b.get('frame') and not b.get('sub'))
    w = sum(len(b['runs']) for b in blocks)
    mod = {'id': 'philip', 'title': 'ΦΙΛΙΠΠΟΥ', 'source': 'The Epistle of Philip v1.0 (TACHYON), Alexanarch #1844, CC BY 4.0', 'words': w, 'blocks': blocks}
    (OUT / 'philip.json').write_text(json.dumps(mod, ensure_ascii=False))
    return w, len(blocks), nunits

print('thomas words, blocks', thomas())
print('philip words, blocks, units', philip())
