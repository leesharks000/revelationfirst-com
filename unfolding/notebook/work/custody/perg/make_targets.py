"""Cut the seven church letters (BLIND-01 packets E-L1..7, place names masked) into numbered clauses for SEVEN-01 (custody 5.19bv).
Rule, one for all six new targets: a cut at every verse boundary, before Τάδε λέγει, and after every , · . ; ; a piece under
three words joins the one before it (or, if first, the one after). Pergamum keeps the hand cut of PERG-01 (TARGET.txt, 22
clauses), since its Sonnet jobs are already written against it. Each cut is checked token for token against its packet."""
import re, unicodedata
CH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
n = lambda t: re.findall(r'\w+', ''.join(c for c in unicodedata.normalize('NFD', t.replace('’', ' ')) if not unicodedata.combining(c)).lower())
for i, c in enumerate(CH, 1):
    if c == 'Pergamum': continue
    pieces = []
    for l in open(f'../blind/packets/E-L{i}.txt', encoding='utf-8'):
        if '\t' not in l: continue
        t = re.sub(r'([,·.;])(?=\S)', r'\1 ', l.rstrip('\n').split('\t')[1])
        t = re.sub(r'\s*Τάδε λέγει', ' | Τάδε λέγει', t)
        ps = [p.strip() for p in re.split(r'(?<=[,·.;])|\|', t) if p.strip()]
        out = []
        for p in ps:
            if out and len(out[-1].split()) < 3: out[-1] += ' ' + p
            else: out.append(p)
        if len(out) > 1 and len(out[-1].split()) < 3: out[-2] += ' ' + out.pop()
        pieces += out
    full = ' '.join(l.rstrip('\n').split('\t')[1] for l in open(f'../blind/packets/E-L{i}.txt', encoding='utf-8') if '\t' in l)
    assert n(' '.join(pieces)) == n(full), c
    open(f'packets/TARGET-{c}.txt', 'w', encoding='utf-8').write(''.join(f'T{k}\t{p}\n' for k, p in enumerate(pieces, 1)))
    print(c, len(pieces))
