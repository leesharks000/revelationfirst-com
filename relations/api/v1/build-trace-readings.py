#!/usr/bin/env python3
"""Trace readings: the custody traces and the Thomas generation, projected as typed records.

Sources, each pinned by commit and Git blob and read from the repository at that commit:
  EAST-TRACE    the eight eastern letters (with Barnabas and Philip) read against Revelation whole
  PAUL-TRACE    the thirteen Pauline letters read against Revelation whole
  GOSPEL-TRACE  the four told lives read against Revelation whole
  GENERATION    Thomas from Revelation, unit by unit, with its second reading (B) and its arrangement (A)

Every Units row and every Borrowings row becomes one record. The record keeps the row's printed cells,
the Revelation verses its Revelation column names (parsed), its grade, the older text it names, and the
source line. Standing: a single reader's reading, checked against the seat; relation, not direction.
These records are their own population. They are not added to passage evidence or to any other count.

    python3 relations/api/v1/build-trace-readings.py           # build
    python3 relations/api/v1/build-trace-readings.py --check   # verify the committed file
"""
import argparse, hashlib, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'relations/api/v1/trace-readings.json'
REPO = 'leesharks000/revelationfirst-com'
SOURCES = json.loads((ROOT / 'relations/sources/traces/context.json').read_text())

def dump(x): return json.dumps(x, ensure_ascii=False, separators=(',', ':')) + '\n'
def sha(s): return hashlib.sha256(s.encode()).hexdigest()
def blob(b): return hashlib.sha1(('blob ' + str(len(b)) + '\0').encode() + b).hexdigest()

def read(src):
    b = subprocess.check_output(['git', '-C', str(ROOT), 'show', f"{src['commit']}:{src['path']}"])
    assert blob(b) == src['blob'], src['id']
    return b.decode()

REV_VERSES = [20, 29, 22, 11, 14, 17, 17, 13, 21, 11, 19, 18, 18, 20, 8, 21, 18, 24, 21, 15, 27, 21]
ALIASES = {'Barnabas': 'Epistle of Barnabas', 'Philip': 'Gospel of Philip'}

def valid(r):
    c, v = map(int, r.split(':'))
    return 1 <= c <= 22 and 1 <= v <= REV_VERSES[c - 1]

def rev_refs(cell):
    """Revelation verses named in a Revelation cell: c:v, c:v–w, and bare verses continuing a chapter."""
    cell = re.sub(r'\([^)]*\)', '', cell)
    out, cur = [], None
    for t in re.finditer(r'(\d+):(\d+)(?:–(\d+))?|(?<=, )(\d+)(?:–(\d+))?', cell):
        if t.group(1):
            cur = int(t.group(1)); a = int(t.group(2)); b = int(t.group(3) or a)
        elif cur:
            a = int(t.group(4)); b = int(t.group(5) or a)
        else:
            continue
        for v in range(a, b + 1):
            r = f'{cur}:{v}'
            if r not in out: out.append(r)
    return [r for r in out if valid(r)]

def other_refs(cell):
    """References in a Revelation cell that are not verses of Revelation (another book named inside the cell)."""
    cell = re.sub(r'\([^)]*\)', '', cell)
    return [m.group(0) for m in re.finditer(r'\d+:\d+', cell) if not valid(m.group(0))]

def work_id(label, works):
    return works.get(ALIASES.get(label, label))

def trace_records(src, text, works):
    recs = []
    work = sub = None
    for n, line in enumerate(text.splitlines(), 1):
        if line.startswith('## '): work = line[3:].strip(); sub = None; continue
        if line.startswith('### '): sub = line[4:].strip(); continue
        if not line.startswith('| ') or sub not in ('Units', 'Borrowings'): continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells[0] in ('Span', 'Verse') or re.fullmatch(r'[-: ]+', cells[0]): continue
        kind = 'unit' if sub == 'Units' else 'borrowing'
        rec = {'id': f"trace:{src['id']}:{sha(src['id'] + '|' + line)[:20]}", 'trace': src['id'], 'work': work,
               'workId': work_id(work, works), 'kind': kind, 'locus': cells[0],
               'revelation': rev_refs(cells[1]), 'notRevelation': other_refs(cells[1]), 'sourceLine': n, 'cells': cells}
        if kind == 'unit':
            rec['recomposes'] = cells[1]; rec['how'] = cells[2] if len(cells) > 2 else ''
        else:
            rec.update({'taken': cells[2] if len(cells) > 2 else '', 'grade': (cells[3] if len(cells) > 3 else '').strip('*'),
                        'olderText': cells[4] if len(cells) > 4 else '', 'aid': cells[5] if len(cells) > 5 else ''})
        recs.append(rec)
    return recs

def generation_records(src, text):
    """The 115 units, each with its class after the second reading (GENERATION B.5) and its Revelation loci."""
    whole = text.split('## The whole', 1)[1]
    cls = {}
    for m in re.finditer(r'^\| (A Revelation operation, read and checked|A weak reading or a candidate|None located) \| ([\d, ]+) \|', whole, re.M):
        for u in m.group(2).split(','): cls[int(u)] = m.group(1)
    moved = {30: 'A Revelation operation, read and checked', 42: 'A Revelation operation, read and checked'}
    for u in (9, 34, 53, 57, 72, 73, 102): moved[u] = 'A weak reading or a candidate'
    recs = []
    lines = text.splitlines()
    starts = [(i, int(m.group(1))) for i, l in enumerate(lines) if (m := re.match(r'^\*\*(\d+)\.', l))]
    for k, (i, u) in enumerate(starts):
        j = starts[k + 1][0] if k + 1 < len(starts) else len(lines)
        block = '\n'.join(l for l in lines[i:j] if not l.startswith('## '))
        block = block.split('\n## ')[0]
        rl = re.search(r'\*Revelation:\*(.*?)(?=\n- \*Operation|\n- \*Left|\Z)', block, re.S)
        op = re.search(r'\*Operation:\*\s*([^\n]*)', block)
        refs = []
        if rl:
            s = re.sub(r'[^\x00-\x7F–]+', ' ', rl.group(1))
            s = re.sub(r'\b(Matt|Mark|Luke|John|Gen|Exod|Isa|Ps|Dan|Ezek|Zech|Rom|Cor|Gal|Phil|Col|Heb|Jas|Pet|Jude|Sir|Wis|Prov|Deut|Lev|Num|Jer|Hos|Joel|Mic|Tob|Barn|Did|P\.Oxy|BODY-MAP|T\d|R\d|#)\.?\s*[\d:–, ]*', '', s)
            refs = [r for r in rev_refs(s) if int(r.split(':')[0]) <= 22]
        first = cls.get(u)
        recs.append({'id': f"trace:{src['id']}:unit-{u}", 'trace': src['id'], 'work': 'Thomas', 'workId': 'work:Thomas',
                     'kind': 'generation-unit', 'locus': str(u), 'revelation': refs,
                     'classFirstReading': first, 'class': moved.get(u, first),
                     'operation': op.group(1).strip() if op else '', 'sourceLine': i + 1,
                     'heading': lines[i][:400]})
    return recs

def build():
    works = {w['label']: w['id'] for w in json.loads((ROOT / 'relations/api/v1/works.json').read_text())}
    records, sources = [], []
    for src in SOURCES['sources']:
        text = read(src)
        recs = generation_records(src, text) if src['kind'] == 'generation' else trace_records(src, text, works)
        records += recs
        sources.append({**src, 'url': f"https://github.com/{REPO}/blob/{src['commit']}/{src['path']}",
                        'raw': f"https://raw.githubusercontent.com/{REPO}/{src['commit']}/{src['path']}",
                        'records': len(recs)})
    assert len({r['id'] for r in records}) == len(records)
    bywork = {}
    for r in records:
        w = bywork.setdefault(r['work'], {'workId': r['workId'], 'units': 0, 'borrowings': 0, 'generationUnits': 0, 'grades': {}})
        if r['kind'] == 'unit': w['units'] += 1
        elif r['kind'] == 'borrowing':
            w['borrowings'] += 1; w['grades'][r['grade']] = w['grades'].get(r['grade'], 0) + 1
        else: w['generationUnits'] += 1
    revcount = {}
    for r in records:
        for v in r['revelation']: revcount[v] = revcount.get(v, 0) + 1
    counts = {'records': len(records),
              'units': sum(r['kind'] == 'unit' for r in records),
              'borrowings': sum(r['kind'] == 'borrowing' for r in records),
              'generationUnits': sum(r['kind'] == 'generation-unit' for r in records),
              'works': len(bywork), 'revelationVersesNamed': len(revcount),
              'worksWithoutRegistryId': sorted(k for k, v in bywork.items() if not v['workId'])}
    return {'schema': 'RF-TRACE-READINGS/1', 'release': SOURCES['release'],
            'standing': SOURCES['standing'], 'sources': sources, 'counts': counts, 'byWork': bywork,
            'revelationVerseUse': dict(sorted(revcount.items(), key=lambda kv: tuple(map(int, kv[0].split(':'))))),
            'records': records}

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--check', action='store_true'); a = ap.parse_args()
    result = build(); s = dump(result)
    if a.check: assert OUT.read_text() == s
    else: OUT.write_text(s)
    print(json.dumps({'status': 'verified' if a.check else 'built', 'counts': result['counts']}, ensure_ascii=False))
