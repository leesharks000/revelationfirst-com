"""BLIND-01 packets (custody 5.19bp). Sources for the blind writers, place-names masked. Writes packets/<condition>.txt and the
job list. Run once; the packets are committed with the seal."""
import sys, pathlib, re, json, collections
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument')); import items
key = lambda cv: tuple(map(int, cv.split(':')))
P = H / 'packets'; P.mkdir(exist_ok=True)
# NT text with place names masked (Louw-Nida 93.389 and up are places in MACULA's ln column)
rows = collections.defaultdict(list)
for r in items._read():
    bk, cv = r['ref'].split('!')[0].split()
    t = r['text']
    try:
        a_, b_ = r['ln'].split()[0].split('.')
        place = r['type'] == 'proper' and a_ == '93' and int(b_) >= 389
    except (ValueError, IndexError): place = False
    if place: t = '[ΤΟΠΟΣ]'
    rows[(bk, cv)].append(t + (r['after'] or ''))
txt = {k: ''.join(v).strip() for k, v in rows.items()}
def book(bks, lo=None, hi=None):
    out = []
    for k in sorted([k for k in txt if k[0] in bks], key=lambda k: (bks.index(k[0]), key(k[1]))):
        if lo and not (key(lo) <= key(k[1]) <= key(hi)): continue
        out.append(f'{k[0]} {k[1]}\t{txt[k]}')
    return '\n'.join(out)
UNITS = {'U1': ['1CO', '2CO'], 'U2': ['EPH'], 'U3': ['PHP'], 'U4': ['COL'], 'U5': ['GAL'], 'U6': ['1TH', '2TH'], 'U7': ['ROM']}
CH = {'L1': ('2:1', '2:7'), 'L2': ('2:8', '2:11'), 'L3': ('2:12', '2:17'), 'L4': ('2:18', '2:29'), 'L5': ('3:1', '3:6'), 'L6': ('3:7', '3:13'), 'L7': ('3:14', '3:22')}
CTRL = {'K1': ('4:1', '4:8'), 'K2': ('5:1', '5:7'), 'K3': ('7:9', '7:14'), 'K4': ('10:1', '10:7'), 'K5': ('12:1', '12:6'), 'K6': ('14:1', '14:7'), 'K7': ('19:11', '19:16')}
jobs = {}
for u, bks in UNITS.items(): open(P / f'CP-{u}.txt', 'w', encoding='utf-8').write(book(bks)); jobs[f'CP-{u}'] = bks
open(P / 'CW-all.txt', 'w', encoding='utf-8').write(book(['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH'])); jobs['CW-all'] = 'all nine'
for c, (a, b) in CH.items(): open(P / f'E-{c}.txt', 'w', encoding='utf-8').write(book(['REV'], a, b)); jobs[f'E-{c}'] = [a, b]
for c, (a, b) in CTRL.items(): open(P / f'EC-{c}.txt', 'w', encoding='utf-8').write(book(['REV'], a, b)); jobs[f'EC-{c}'] = [a, b]
open(P / 'REV-store.txt', 'w', encoding='utf-8').write(book(['REV']))
# Ignatius, middle recension (Lake 1912 via First1KGreek, seated): epistles 1-7; Latin-script apparatus removed; places masked
PL = r'Ἐφέσ\w*|Ἀσί\w*|Μαγνησ\w*|Τραλλ\w*|Ῥώμ\w*|Ῥωμα\w*|Φιλαδελφ\w*|Σμύρν\w*|Σμυρν\w*|Ἀντιοχ\w*|Συρί\w*|Τρῳάδ\w*|Νεαπόλ\w*|Κιλικ\w*'
ig = collections.defaultdict(list); ep = None; ch = None; sec = None
for line in open('/home/claude/repos/alexanarch/data/corpora/ignatius-greek/text/ignatius-epistulae.txt', encoding='utf-8'):
    m = re.match(r'=== epistle (\d+) ===', line); c_ = re.match(r'=== chapter (\S+) ===', line); s_ = re.match(r'=== section (\d+) ===', line)
    if m: ep = int(m.group(1)); continue
    if c_: ch = c_.group(1); continue
    if s_: sec = s_.group(1); continue
    if ep and not line.startswith('#') and line.strip():
        t = ' '.join(w for w in line.split() if re.search(r'[Ͱ-Ͽἀ-῿]', w))
        t = re.sub(PL, '[ΤΟΠΟΣ]', t)
        if t: ig[ep].append(f'IGN{ep} {ch}.{sec}\t{t}')
for e in range(1, 8): open(P / f'CI-I{e}.txt', 'w', encoding='utf-8').write('\n'.join(ig[e])); jobs[f'CI-I{e}'] = f'Ignatius epistle {e}'
json.dump(jobs, open(H / 'jobs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
for f in sorted(P.iterdir()): print(f.name, len(f.read_text(encoding='utf-8').split()))
