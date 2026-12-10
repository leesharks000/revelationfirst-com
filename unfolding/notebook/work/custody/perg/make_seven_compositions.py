"""Render SEVEN-01's Sonnet transformations into SEVEN-01-COMPOSITIONS.md, church by church: for each job, the clause accounting,
then every step as recorded. Pergamum's jobs are PERG-01's Sonnet jobs (out/PA/sonnet). Nothing is edited or scored here."""
import json
from pathlib import Path
H = Path(__file__).parent; J = json.load(open(H / 'jobs.json'))
CH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
JOBS = [f'P-U{i}' for i in range(1, 8)] + ['P-I1', 'P-I4']
md = ['# SEVEN-01 — the transformations (Sonnet)', '', "Each of Paul's seven units, and two Ignatian epistles as control, transformed into each of the seven church letters, as the writer recorded it. Scores in `SEVEN-01-RESULTS.md`. Rendered by `make_seven_compositions.py`.", '']
for c in CH:
    tf = H / 'packets' / ('TARGET.txt' if c == 'Pergamum' else f'TARGET-{c}.txt')
    TGT = dict(l.rstrip('\n').split('\t') for l in open(tf, encoding='utf-8') if '\t' in l)
    md += [f'## {c}', '']
    for j in JOBS:
        f = H / 'out' / 'PA' / 'sonnet' / f'{j}.json' if c == 'Pergamum' else H / 'out' / 'S7' / 'sonnet' / c / f'{j}.json'
        d = json.load(open(f, encoding='utf-8'))
        md += [f'### {c} ← {j}: {J[j]} — {len(d["steps"])} steps', '', '| Clause | Target | Origin | Source refs | Note |', '|---|---|---|---|---|']
        for a in d['accounting']:
            md.append(f"| {a['clause']} | {TGT.get(a['clause'], '')} | {a.get('origin')} | {'; '.join(a.get('source_refs') or [])} | {(a.get('note') or '').replace('|', '/')} |")
        md += ['']
        for s in d['steps']:
            md += [f"{s.get('n')}. *{s.get('operation')}* — inputs: {'; '.join(str(x) for x in (s.get('inputs') or []))}", f"   - kept: {s.get('kept', '')}", f"   - changed: {s.get('changed', '')}", f"   - text: {s.get('text', '')}", '']
(H / 'SEVEN-01-COMPOSITIONS.md').write_text('\n'.join(md), encoding='utf-8'); print(len(md))
