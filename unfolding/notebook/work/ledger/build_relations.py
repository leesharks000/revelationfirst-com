"""Relations Ledger: build one undirected relation table from the programme's structured row files.

Ruling (the author, 5 Dec 2026, 14:50): "we presume no direction but revelation first - and even that is
up.for.grabs under enough pressure - and we begin merely by mapping relations. i want the order to emerge as
necessity among the relations without presuming a single hypothetical text."

So: every row becomes a relation among TEXTS at LOCI. No field here says which text is source and which is
target. Where a record asserts a direction, it is copied into `asserted` with its record, and nothing reads it
when building the map. Inputs are read, never written. Output: relations.jsonl, nodes.json, pairs.json.
"""
import json, re, ast, pathlib, collections, hashlib

W = pathlib.Path(__file__).resolve().parents[1]          # unfolding/notebook/work
NB = W.parent                                            # unfolding/notebook
OUT = pathlib.Path(__file__).resolve().parent
AX = pathlib.Path('/home/claude/repos/alexanarch')

LETTER = {'RO': 'Romans', '1CO': '1 Corinthians', '2CO': '2 Corinthians', 'GA': 'Galatians', 'EPH': 'Ephesians',
          'PHP': 'Philippians', 'COL': 'Colossians', '1TH': '1 Thessalonians', '2TH': '2 Thessalonians',
          '1TI': '1 Timothy', '2TI': '2 Timothy', 'HEB': 'Hebrews', 'JAS': 'James', '1PE': '1 Peter',
          '2PE': '2 Peter', '1JN': '1 John', 'JUD': 'Jude'}
NTB = {'Matt': 'Matthew', 'Mark': 'Mark', 'Luke': 'Luke', 'John': 'John', 'Acts': 'Acts', 'Rom': 'Romans',
       '1Cor': '1 Corinthians', '2Cor': '2 Corinthians', 'Gal': 'Galatians', 'Eph': 'Ephesians', 'Phil': 'Philippians',
       'Col': 'Colossians', '1Thess': '1 Thessalonians', '2Thess': '2 Thessalonians', 'Heb': 'Hebrews', 'Jas': 'James',
       '1Pet': '1 Peter', '2Pet': '2 Peter', '1John': '1 John', 'Jude': 'Jude', 'Rev': 'Revelation', '1Tim': '1 Timothy', '2Tim': '2 Timothy', 'Titus': 'Titus', 'Phlm': 'Philemon'}
LXX = {'Σοφία_Σαλομῶντος': 'Wisdom', 'Δευτερονόμιον': 'Deuteronomy', 'Τωβίτ': 'Tobit', 'Μιχαίας': 'Micah',
       'Γένεσις': 'Genesis', 'Ἔξοδος': 'Exodus', 'Λευιτικόν': 'Leviticus', 'Ἠσαίας': 'Isaiah', 'Σοφία_Σειράχ': 'Sirach',
       'Ἐκκλησιαστής': 'Ecclesiastes', 'Ἰώβ': 'Job', 'Βαρούχ': 'Baruch', 'Ψαλμοί': 'Psalms', 'Ἱερεμίας': 'Jeremiah',
       'Παροιμίαι': 'Proverbs', 'Ἀριθμοί': 'Numbers', 'Ὠσηέ': 'Hosea', 'Ζαχαρίας': 'Zechariah', 'Δανιήλ': 'Daniel',
       'Ἰεζεκιήλ': 'Ezekiel', 'Ἀμώς': 'Amos', 'Ἰωήλ': 'Joel', 'Μαλαχίας': 'Malachi', 'Βασιλειῶν_Γ': '3 Kingdoms'}

R = []


def add(texts, loci, members, op, standing, source_file, row_id, asserted='', note='', three_way=False):
    texts = [t for t in dict.fromkeys(texts) if t]
    R.append(dict(id=f'{source_file}#{row_id}', texts=texts, loci=loci, members=members, operation=op,
                  standing=standing, three_way=three_way, asserted=asserted, note=note, record=source_file))


def family(t):
    """the node a text belongs to, for the coarse map: Septuagint books, scrolls, Philo and Josephus works fold"""
    for p in ('LXX:', 'Scrolls:', 'Philo:', 'Josephus:', 'Plato:'):
        if t.startswith(p):
            return p[:-1].replace('LXX', 'Septuagint')
    return t


# 1. Matthew against its sources: the 411 coded rows (#1812 v3.0, section O)
for r in json.load(open(W / 'sources/rows.inventory.json')):
    s, ref = r['source'], r['src_ref']
    shared = []
    if s == 'Revelation':
        t = ['Revelation']; loc = {'Revelation': ref.replace('Rev ', ''), 'Matthew': r['matt']}
    elif s == 'letters':
        b = LETTER.get(ref.split()[0], ref.split()[0]); t = [b]; loc = {b: ref.split(' ', 1)[1], 'Matthew': r['matt']}
    elif s == 'scrolls':
        sc = ref.split()[0]; t = ['Scrolls:' + sc]; loc = {'Scrolls:' + sc: ref, 'Matthew': r['matt']}
    elif s == 'Josephus':
        t = ['Josephus:' + ref]; loc = {'Josephus:' + ref: ref, 'Matthew': r['matt']}
    elif s.startswith('Septuagint'):
        bk = re.split(r'\s(?=\d)', ref)[0]; t = ['LXX:' + bk]; loc = {'LXX:' + bk: ref, 'Matthew': r['matt']}
    elif s.startswith('Philo'):
        t = ['Philo:' + ref.split(' with ')[0], 'Revelation']; loc = {'Philo:' + ref.split(' with ')[0]: ref, 'Matthew': r['matt']}
    else:
        t = [s]; loc = {s: ref, 'Matthew': r['matt']}
    st = r.get('standing', '')
    if s == 'Revelation':
        pass  # standing filled from the ledger below
    elif s == 'letters':
        st = st or 'row of a sealed list (49 of 52 held, #1812 E.9); per-row status not recomputed'
    elif s == 'Josephus':
        st = st or 'row of a sealed list (32 of 38 held as sealed, 35 corrected, #1812 J.3); per-row status not recomputed'
    elif s.startswith('Septuagint'):
        st = st or ('named citation' if 'named' in s else 'tacit; #1812 S.7 list')
    add(t + ['Matthew'], loc, r.get('lemmas') or r.get('src_text') or '', r.get('move', ''), st,
        'sources/rows.inventory.json', r['id'], note=r.get('src_text', '') or '', three_way=bool(r.get('three_way')))

# standing and "shared with" for the 158 Revelation rows, from the ledger itself
led = {(x['rev'], x['matt']): x for x in json.load(open(W / 'map/rev-matthew-ledger.json'))['rows']}
for x in R:
    if x['record'] == 'sources/rows.inventory.json' and x['texts'][0] == 'Revelation':
        L = led.get((x['loci']['Revelation'], x['loci']['Matthew']))
        if L:
            x['standing'] = L['standing']
            for g in ('Mark', 'Luke', 'John'):
                if re.search(rf'shared with {g}|{g} \d', L['standing']) and g not in x['texts']:
                    x['texts'].append(g); x['note'] = (x['note'] + f'; {g} at the same place per the standing').strip('; ')

# scroll rows: holds from the two sealed checks (#1812 D.3; #1819)
dssh = {}
for f in ('dss/check.json', 'dss/check2.json'):
    for r in json.load(open(W / f))['rows']:
        dssh[(r['matt'], r['scroll'], r['named'])] = 'sealed, held' if r.get('holds') else 'sealed, failed as written'
for x in R:
    if x['texts'][0].startswith('Scrolls:'):
        k = x['loci']['Matthew']
        sc = x['texts'][0][8:]; named = x['loci'][x['texts'][0]].split(' ', 1)[1] if ' ' in x['loci'][x['texts'][0]] else ''
        x['standing'] = dssh.get((k, sc, named), 'row of a sealed list; status by #1812 D.3')

# 2. Thomas: the 170 sealed composition rows and the 34 of 2BK (#1821 §5; THOMAS-WORKING T7)
comp = json.load(open(W / 'thomas/composition.json'))
bm = open(NB / 'scripts/bm.py', encoding='utf-8').read()
rows_src = bm[bm.index('ROWS=['):]
depth = 0
for i, ch in enumerate(rows_src):
    if ch == '[': depth += 1
    elif ch == ']':
        depth -= 1
        if depth == 0: break
BM = ast.literal_eval(rows_src[len('ROWS='):i + 1])
bmmap = {}
for row in BM:
    bmmap.setdefault(row[0], row)
for r in comp['rows']:
    cl = r['class']; refs = r.get('refs', [])
    held = 'sealed, held' if r['held'] else 'sealed, failed (key or reference; see THOMAS-WORKING T7.5)'
    if cl == 'R':
        b = bmmap.get(r['unit']) or next((v for k, v in bmmap.items() if r['unit'] in k.replace(' ', '').split(',')), None)
        loc = {'Thomas': r['unit'], 'Revelation': '; '.join(b[3]) if b else '(2BK row)'}
        add(['Thomas', 'Revelation'], loc, (b[1] if b else r['gist']), '', 'sealed 27 Nov (2BK), held' if r['held'] else held,
            'thomas/composition.json', f"R-{r['unit']}", note='Revelation rows of 2BK, checked by scripts/bm.py')
        continue
    texts, loc = ['Thomas'], {'Thomas': r['unit']}
    for ref in refs:
        if cl in 'SJE':
            bk, v = ref.split(' ', 1); n = NTB.get(bk, bk)
        elif cl == 'L':
            bk, v = ref.rsplit(' ', 1); n = 'LXX:' + LXX.get(bk, bk.replace('_', ' '))
        elif cl == 'P':
            bk, v = ref.rsplit(' ', 1); n = 'Philo:' + bk.replace('_', ' ')
        elif cl == 'D':
            bk, v = ref.split(' ', 1); n = 'Scrolls:' + bk
        elif cl == 'K':
            bk, v = ref.rsplit(' ', 1); n = 'Plato:Republic'
        else:
            n, v = ref, ''
        texts.append(n); loc[n] = (loc.get(n, '') + '; ' + v).strip('; ')
    add(texts, loc, r.get('gist', ''), '', held, 'thomas/composition.json', f"{cl}-{r['unit']}-{len(R)}")

# 3. John against Thomas (THOMAS-WORKING T1.5, reseal T10). Loci from the notebook table, typed R/K by one reader
JT = [('J1', 'Prol.', '18:20; 20:24', 'R'), ('J2', 'Prol./1', '8:51-52', 'K'), ('J3', 'Prol./1', '11:16', 'R'),
      ('J4', '5', '20:29', 'R'), ('J5', '13', '20:28', 'R'), ('J6', '17', '20:25, 27', 'R'), ('J7', '24', '14:2-5', 'R'),
      ('J8', '28', '20:19, 26; 1:14', 'K'), ('J9', '29', '1:14', 'R'), ('J10', '112', '6:53-56', 'R'),
      ('J11', '38', '7:34; 13:33', 'K'), ('J12', '77', '8:12', 'K'), ('J13', '13, 108', '4:14; 7:37', 'K'),
      ('J14', '43 (hit at 91)', '8:25', 'K'), ('J15', '59', '14:19', 'K'), ('J16', '52', '8:52-53', 'R'),
      ('J17', '50', '20:30-31', 'R'), ('J18', '60', '1:29, 36; 4:9', 'R'), ('J19', '71', '2:19-21', 'R')]
for j, th, jn, ty in JT:
    st = 'sealed, held' + (' on reseal (T10)' if j in ('J9', 'J10', 'J18') else '')
    if j in ('J11', 'J14'): st += '; hit at another saying than named'
    add(['Thomas', 'John'], {'Thomas': th, 'John': jn}, '', 'REVERSAL (one reader)' if ty == 'R' else 'KEPT (one reader)', st,
        'thomas/jt.json', j, note='type is one reader\'s call; blind second reader owed (#1821 7.5)')

# 4. Galatians against its sources (#1823; paul/ops_map.json)
for k, r in enumerate(json.load(open(W / 'paul/ops_map.json'))):
    src = r['source']
    if src == 'Revelation': t = ['Revelation']
    elif src == 'Septuagint': t = ['LXX:' + (r.get('place', '').split()[0] if r.get('place') else '?')]
    elif src == 'catholic letters': t = ['Catholic letters']
    elif src == 'Revelation + catholic letter': t = ['Revelation', 'Catholic letters']
    elif src == 'Scrolls': t = ['Scrolls:' + (r.get('place', '').split()[0] if r.get('place') else '?')]
    elif src == 'Josephus': t = ['Josephus:' + (r.get('place', '').split()[0] if r.get('place') else '?')]
    else: t = [src]
    loc = {'Galatians': r['locus'].replace('Gal ', ''), t[0]: r.get('place', '')}
    add(['Galatians'] + t, loc, r.get('what', ''), '+'.join(r.get('ops', [])), r.get('kind', ''), 'paul/ops_map.json', f'G{k}')


# 4b. The Galatians generation itself (#1823 §6; paul/ord.json places, paul/anc.json standings), one row per verse
_ord = json.load(open(W / 'paul/ord.json'))['places']; _anc = json.load(open(W / 'paul/anc.json'))['verses']
for v, pl in _ord.items():
    st = (_anc.get(v) or {}).get('standing', '')
    if pl.get('R'):
        add(['Galatians', 'Revelation'], {'Galatians': v, 'Revelation': '; '.join(pl['R'])}, '', '', f'generated ({st})',
            'paul/ord.json', f'GEN-R-{v}')
    for lx in pl.get('LXX', []):
        bk = re.split(r'\s(?=\d)', lx)[0]
        add(['Galatians', 'LXX:' + bk], {'Galatians': v, 'LXX:' + bk: lx}, '', '', f'generated ({st})', 'paul/ord.json', f'GEN-L-{v}-{lx}')

# 5. Revelation against the scrolls (#1819 §5)
for k, r in enumerate(json.load(open(W / 'dss/rev/rev_check.json'))['rows']):
    n = 'Scrolls:' + r['scroll']
    add(['Revelation', n], {'Revelation': r['rev'], n: r['named']}, r.get('what', ''), '',
        'sealed, held' if r.get('holds_extant') or r.get('holds') else 'sealed, failed as written',
        'dss/rev/rev_check.json', f'RD{k}')

# 6. #1813 v1.1 relations other than Matthew's (letters, founding arrows, Philo layers, plans and failures)
K = AX / 'files/EA-HK-REVFIRST-02/kernel/03-relations.jsonl'
for line in open(K, encoding='utf-8'):
    r = json.loads(line)
    if r['family'] == 'matthew': continue
    src = r['source']
    if src.startswith('Philo'):
        t = ['Philo:' + src.split(',', 1)[1].strip() if ',' in src else src]
    else:
        t = ['Revelation']
    add(t + r['books'], {t[0]: src, 'targets': '; '.join(r['targets'])}, (r.get('stated_limit') or '')[:200],
        '+'.join(r['operation']) if isinstance(r['operation'], list) else r['operation'], r['standing'],
        'alexanarch:files/EA-HK-REVFIRST-02/kernel/03-relations.jsonl', r['id'],
        asserted='#1813 draws every relation from Revelation; REL-4: no relation decides order')

# ---- write
with open(OUT / 'relations.jsonl', 'w', encoding='utf-8') as f:
    for x in R: f.write(json.dumps(x, ensure_ascii=False) + '\n')

def bucket(s):
    s = str(s).lower()
    if 'failed' in s and 'held' not in s: return 'failed'
    if re.search(r'held|engine: passes|counted|^run|worked|produced-blind|sealed-held', s): return 'tested'
    if s.startswith('generated'): return 'generated'
    return 'read'
nodes = collections.Counter(); pairs = collections.defaultdict(lambda: dict(n=0, tested=0, generated=0, read=0, failed=0, records=set()))
for x in R:
    x['bucket'] = bucket(x['standing'])
    fam = sorted(set(family(t) for t in x['texts']))
    for t in fam: nodes[t] += 1
    for i in range(len(fam)):
        for j in range(i + 1, len(fam)):
            p = pairs[(fam[i], fam[j])]; p['n'] += 1; p[x['bucket']] += 1; p['records'].add(x['record'])
with open(OUT / 'relations.jsonl', 'w', encoding='utf-8') as f:
    for x in R: f.write(json.dumps(x, ensure_ascii=False) + '\n')
json.dump(dict(nodes.most_common()), open(OUT / 'nodes.json', 'w'), ensure_ascii=False, indent=1)
json.dump({f'{a} | {b}': {**v, 'records': sorted(v['records'])} for (a, b), v in sorted(pairs.items(), key=lambda kv: -kv[1]['n'])},
          open(OUT / 'pairs.json', 'w'), ensure_ascii=False, indent=1)
h = hashlib.sha256(open(OUT / 'relations.jsonl', 'rb').read()).hexdigest()
print(len(R), 'relations;', len(nodes), 'nodes;', len(pairs), 'pairs; sha256', h[:16])
