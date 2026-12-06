"""Blind packets for the two owed second readings (JOHN-WORKING J5.2 and the T1 blocker). Seed 20261206.
The packets carry texts only; book names, row ids and the first reader's types are in the keys, which are hashed in SEAL-BLIND-READERS.md."""
import json, random, re, pathlib
H = pathlib.Path(__file__).resolve().parent; W = H.parent; C = pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
rng = random.Random(20261206)
NT = {}
for f in (C / 'gnt-nestle1904/text').glob('*.txt'):
    for l in open(f, encoding='utf-8'):
        if '\t' in l: r, t = l.rstrip('\n').split('\t', 1); NT[r] = t
B = {'JOH': 'John', 'RE': 'Rev', 'MT': 'Matt', 'MR': 'Mark', 'LU': 'Luke'}
def v(b, cv): return NT.get(f'{B[b]} {cv}', '')
# Q21: John against Revelation and against the Synoptics, one verse pair per distinct relation
pools = {'RE': {}, 'SYN': {}}
for l in open(W / 'ledger/configs/rel02-matches.jsonl', encoding='utf-8'):
    d = json.loads(l); X, Y = d['X'], d['Y']
    if 'JOH' not in (X, Y): continue
    o = Y if X == 'JOH' else X; jv, ov = (d['x'], d['y']) if X == 'JOH' else (d['y'], d['x'])
    k = 'RE' if o == 'RE' else 'SYN' if o in ('MT', 'MR', 'LU') else None
    if not k: continue
    sig = (o, d['type'], tuple(str(w) for w in d['w']))
    pools[k].setdefault(sig, (o, jv, ov, d['type']))
items = []
for k in ('RE', 'SYN'):
    for sig in rng.sample(sorted(pools[k]), 20):
        o, jv, ov, t = pools[k][sig]; items.append(dict(group=k, other=o, john=jv, other_ref=ov, type=t))
rng.shuffle(items)
P = ['# Q21 blind packet: John against another text, forty verse pairs', '',
     'For a second reader who has not read JOHN-WORKING. Each item gives a verse of John (A) and a verse of another early Christian text (B), Nestle 1904. The other text is not named.', '',
     'For each item record:', '1. **Act:** is the same act (verb) present in A and B, with the same object or the same bearer? (yes / no)',
     '2. **Bearer:** if yes, who performs the act in A, and who in B?',
     '3. **Class:** (a) in A the act is performed by Jesus or by those who hear or believe him, where in B another bearer performs it; (b) in B the act is Jesus\'s or a believer\'s, and in A another bearer\'s; (c) the same bearer in both; (d) other or unclear.',
     '4. One line: what, if anything, the difference does.', '']
key = []
for i, it in enumerate(items, 1):
    P += [f'## {i}', f'A: {v("JOH", it["john"])}', f'B: {v(it["other"], it["other_ref"])}', '']
    key.append(dict(item=i, **it))
open(H / 'Q21-BLIND-PACKET.md', 'w').write('\n'.join(P)); json.dump(key, open(H / 'Q21-KEY.json', 'w'), ensure_ascii=False, indent=1)
# T1: the nineteen John-Thomas pairs and the ten paired baseline speeches
TH = [l.rstrip('\n').split('\t', 1)[1] for l in open(C / 'coptic-gnostic/text/thomas-gospel-cop.txt', encoding='utf-8') if '\t' in l]
jt = json.load(open(W / 'thomas/jt.json')); bl = json.load(open(W / 'thomas/baseline.json'))
design = open(W / 'thomas/DESIGN-JT.sealed.md', encoding='utf-8').read()
rows = {m.group(1): (m.group(2), m.group(3), m.group(4)) for m in re.finditer(r'^\| (J\d+) \| ([^|]+) \| ([^|]+) \| ([RK]) \|', design, re.M)}
def jrefs(s):
    out = []
    for m in re.finditer(r'(\d+):(\d+)(?:[-–](\d+))?', s):
        c, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
        out += [f'{c}:{x}' for x in range(a, b + 1)]
    return out
T = []
for r in jt['rows']:
    th, jo, ty = rows[r['row']]
    lg = re.match(r'\s*([\w./, ]+?):', th); T.append(dict(origin='design', row=r['row'], first_reader=ty, thomas_lines=r['thomas_lines'], john=jrefs(jo), logion=lg.group(1).strip() if lg else None))
for r in bl['rows']:
    if r.get('pairs'): T.append(dict(origin='baseline', row=f"B {r['verse']}", first_reader=None, thomas_lines=r['thomas_lines'], john=[r['verse']], logion=r['named']))
rng.shuffle(T)
P = ['# T1 blind packet: John against the Gospel of Thomas', '',
     'For a second reader who has not read THOMAS-WORKING or JOHN-WORKING. Each item gives verses of John (Nestle 1904) and lines of the Coptic Thomas (NHC II,2, Coptic SCRIPTORIUM seat, line numbers as seated). Read the Coptic in a translation of your choice and say which.', '',
     'For each item record:', '1. **Type:** KEEP (John states the same proposition as Thomas); REVERSE (John negates or inverts the Thomas formulation while keeping its relation: the same act, object or figure, turned); OTHER (related otherwise); NONE (no relation).',
     '2. **Purpose:** one line, unprompted: what the difference does, if anything.', '']
key = []
for i, it in enumerate(T, 1):
    P += [f'## {i}', 'John: ' + ' '.join(f'({c}) {v("JOH", c)}' for c in it['john']), ('Thomas, logion ' + str(it.get('logion')) + (' (seat lines ' + ', '.join(map(str, it['thomas_lines'][:8])) + '): ' + ' / '.join(TH[n - 1] for n in it['thomas_lines'][:8] if 0 < n <= len(TH)) if it['thomas_lines'] else ': read in the Greek fragment (P.Oxy. 1, 654, 655) and the Coptic')), '']
    key.append(dict(item=i, **it))
open(H / 'T1-BLIND-PACKET.md', 'w').write('\n'.join(P)); json.dump(key, open(H / 'T1-KEY.json', 'w'), ensure_ascii=False, indent=1)
print(len(items), len(T), sum(1 for t in T if t['origin'] == 'design'), sum(1 for t in T if t['origin'] == 'baseline'))
