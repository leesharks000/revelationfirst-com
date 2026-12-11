#!/usr/bin/env python3
"""Measure the finding aid against the hand trace. Gold: every Borrowings row of EAST-TRACE.md graded
verbatim or close. A row is found when any Revelation verse it names stands in the aid's first five for
any letter verse of the row.  python3 eval_aid.py aid-   (v1 files)   python3 eval_aid.py aid2-  (v2)
--figure adds the rows graded figure."""
import re, sys, collections
BOOKS = [('Jude','JUD',True),('2 John','2JN',True),('3 John','3JN',True),('James','JAS',False),
         ('1 Peter','1PE',False),('2 Peter','2PE',False),('1 John','1JN',False),('Hebrews','HEB',False)]
T = open('EAST-TRACE.md', encoding='utf-8').read()
def refs(spec, onechap):
    spec = re.sub(r'\([^)]*\)', '', spec).replace('*', '')
    out = []; cur = None
    for part in re.split(r'[;,]', spec):
        p = part.strip()
        m = re.match(r'(\d+):(\d+)(?:–(\d+)(?::(\d+))?)?', p)
        if m:
            c, a = int(m.group(1)), int(m.group(2)); cur = c
            if m.group(4): out += [f'{c}:{a}', f'{m.group(3)}:{m.group(4)}']
            else: out += [f'{c}:{x}' for x in range(a, int(m.group(3) or a) + 1)]
            continue
        m = re.match(r'(\d+)(?:–(\d+))?$', p)
        if m:
            c = 1 if onechap else cur
            if c: out += [f'{c}:{x}' for x in range(int(m.group(1)), int(m.group(2) or m.group(1)) + 1)]
    return out
GRADES = ('verbatim', 'close', 'figure') if '--figure' in sys.argv else ('verbatim', 'close')
prefix = sys.argv[1]; tot = collections.Counter(); hit = collections.Counter(); missed = []
for name, code, one in BOOKS:
    sec = T.split(f'## {name}\n', 1)[1].split('### Borrowings', 1)[1].split('### What', 1)[0]
    A = collections.defaultdict(set); cur = None
    for l in open(f'{prefix}{code}.txt', encoding='utf-8'):
        m = re.match(rf'{code} (\d+:\d+)', l)
        if m: cur = m.group(1); continue
        m = re.match(r'\s+REV (\d+:\d+)', l)
        if m: A[cur].add(m.group(1))
    for row in sec.split('\n'):
        c = [x.strip() for x in row.strip().strip('|').split('|')]
        if len(c) < 6 or c[3] not in GRADES: continue
        lv = refs(c[0], one); rv = set(refs(c[1], False))
        tot[name] += 1
        if any(A[v] & rv for v in lv): hit[name] += 1
        else: missed.append(f'{name} {c[0]}')
for name, _, _ in BOOKS: print(f'{name:8} {hit[name]:3}/{tot[name]:<3}')
print(f'{"all":8} {sum(hit.values()):3}/{sum(tot.values())}')
if '-v' in sys.argv: print('missed:', '; '.join(missed))
