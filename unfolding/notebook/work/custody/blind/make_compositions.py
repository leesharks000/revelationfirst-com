"""Render the BLIND-01 compositions (out/) into BLIND-01-COMPOSITIONS.md.

Each letter is printed as written by its writer: Greek sentences in order, each followed by the
source references the writer gave for it, in angle brackets. Nothing is edited or scored here.
"""
import json
from pathlib import Path

H = Path(__file__).parent
W = ['haiku', 'sonnet', 'opus']
UNITS = {'CP-U1': 'Corinthians (1–2 Cor)', 'CP-U2': 'Ephesians', 'CP-U3': 'Philippians', 'CP-U4': 'Colossians',
         'CP-U5': 'Galatians', 'CP-U6': 'Thessalonians (1–2 Thess)', 'CP-U7': 'Romans'}
IGN = {'CI-I1': 'Ignatius, Ephesians', 'CI-I2': 'Ignatius, Magnesians', 'CI-I3': 'Ignatius, Trallians',
       'CI-I4': 'Ignatius, Romans', 'CI-I5': 'Ignatius, Philadelphians', 'CI-I6': 'Ignatius, Smyrnaeans',
       'CI-I7': 'Ignatius, Polycarp'}
CH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
jobs = json.load(open(H / 'jobs.json'))


def letter(L):
    out = []
    for s in L['sentences']:
        g = s['greek'].strip()
        f = s.get('from') or []
        out.append(g + (f" ⟨{'; '.join(f)}⟩" if f else ''))
    words = sum(len(s['greek'].split()) for s in L['sentences'])
    return ' '.join(out), words


def block(cond, writer, job, title):
    p = H / 'out' / cond / writer / f'{job}.json'
    d = json.load(open(p))
    md = [f'#### {title} — {writer}', '']
    for k, L in enumerate(d['letters']):
        text, n = letter(L)
        if len(d['letters']) > 1:
            md.append(f'**Letter {k + 1}** ({n} words)')
        else:
            md.append(f'*{n} words*')
        md += ['', text, '']
    return md


md = ['# BLIND-01 — the compositions', '',
      'All 126 letters, as written. Each Greek sentence is followed by the sources its writer cited for it, in ⟨ ⟩. '
      'Place names in the sources were masked as [ΤΟΠΟΣ]; the writers kept the mask. Scores and coverage are in '
      '`BLIND-01-RESULTS.md`; the raw files are in `out/`. Rendered by `make_compositions.py`.', '',
      '## Contents', '',
      '1. Compression: each Pauline unit into one letter (CP)',
      '2. Compression: all nine letters into seven (CW)',
      '3. Compression control: Ignatius (CI)',
      '4. Expansion: each church letter alone (EL)',
      '5. Expansion: each church letter with Revelation as store (ER)',
      '6. Expansion control: other passages of Revelation (EC)', '']

md += ['## 1. Compression: each Pauline unit into one letter (CP)', '']
for j, name in UNITS.items():
    md += [f'### {j}: {name}', '']
    for w in W:
        md += block('CP', w, j, name)

md += ['## 2. Compression: all nine letters into seven (CW)', '']
for w in W:
    md += block('CW', w, 'CW-all', 'All nine letters into seven')

md += ['## 3. Compression control: Ignatius (CI)', '']
for j, name in IGN.items():
    md += [f'### {j}: {name}', '']
    for w in W:
        md += block('CI', w, j, name)

for cond, head in [('EL', '## 4. Expansion: each church letter alone (EL)'),
                   ('ER', '## 5. Expansion: each church letter with Revelation as store (ER)')]:
    md += [head, '']
    for i, c in enumerate(CH, 1):
        j = f'E-L{i}'
        a, b = jobs[j]
        md += [f'### {j}: {c}, Rev {a}–{b}', '']
        for w in W:
            md += block(cond, w, j, f'{c}, Rev {a}–{b}')

md += ['## 6. Expansion control: other passages of Revelation (EC)', '']
for i in range(1, 8):
    j = f'EC-K{i}'
    a, b = jobs[j]
    md += [f'### {j}: Rev {a}–{b}', '']
    for w in W:
        md += block('EC', w, j, f'Rev {a}–{b}')

(H / 'BLIND-01-COMPOSITIONS.md').write_text('\n'.join(md), encoding='utf-8')
print(len(md), 'lines')
