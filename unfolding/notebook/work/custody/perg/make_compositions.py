"""Render the PERG-01 transformations (out/<arm>/) into PERG-01-COMPOSITIONS.md: for each job, the clause accounting,
then every step as the writer recorded it (operation, inputs, kept, changed, full text). Nothing is edited or scored here."""
import json, sys
from pathlib import Path
H = Path(__file__).parent; arm = sys.argv[1] if len(sys.argv) > 1 else 'PA'
if arm == 'S7': raise SystemExit('use make_seven_compositions.py')
J = json.load(open(H / 'jobs.json')); W = ['haiku', 'sonnet', 'opus']
TGT = dict(l.rstrip('\n').split('\t') for l in open(H / 'packets' / 'TARGET.txt', encoding='utf-8') if '\t' in l)
md = [f'# PERG-01 — the transformations (arm {arm})', '',
      "Each of Paul's seven units, and each of the seven Ignatian epistles as control, transformed into the letter to Pergamum "
      '(Rev 2:12–17, clauses T1–T22) step by step, as the writers recorded it. For each job: the clause accounting, then every step '
      '(operation; inputs; what was kept; what changed; the full text after the step). Scores in `PERG-01-RESULTS.md`; raw files in '
      f'`out/{arm}/`. Rendered by `make_compositions.py`.', '', '## Contents', '']
jobs = [f'P-U{i}' for i in range(1, 8)] + [f'P-I{i}' for i in range(1, 8)]
md += [f'- {j}: {J[j]}' for j in jobs] + ['']
for j in jobs:
    md += [f'## {j}: {J[j]}', '']
    for w in W:
        f = H / 'out' / arm / w / f'{j}.json'
        if not f.exists(): md += [f'### {w}', '', '*no output*', '']; continue
        d = json.load(open(f, encoding='utf-8'))
        md += [f'### {w} — {len(d["steps"])} steps; source read to {d.get("source_read_to")}', '', '**Accounting**', '',
               '| Clause | Target | Origin | Source refs | Note |', '|---|---|---|---|---|']
        for a in d['accounting']:
            md.append(f"| {a['clause']} | {TGT.get(a['clause'], '')} | {a.get('origin')} | {'; '.join(a.get('source_refs') or [])} | {(a.get('note') or '').replace('|', '/')} |")
        md += ['', '**Steps**', '']
        for s in d['steps']:
            ins = '; '.join(str(x) for x in (s.get('inputs') or []))
            md += [f"{s.get('n')}. *{s.get('operation')}* — inputs: {ins}", f"   - kept: {s.get('kept', '')}", f"   - changed: {s.get('changed', '')}",
                   f"   - text: {s.get('text', '')}", '']
(H / 'PERG-01-COMPOSITIONS.md').write_text('\n'.join(md), encoding='utf-8')
print('written', len(md))
