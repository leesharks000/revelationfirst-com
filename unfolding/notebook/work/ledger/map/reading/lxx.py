"""Reading tools on Swete's Septuagint (seat lxx-swete) and the Nestle 1904 NT (MACULA).
  python3 lxx.py show  <Book> <ch:v>[-v2]     a Septuagint passage, verse by verse (Book: Greek name or English abbreviation)
  python3 lxx.py find  <greek> [<greek> ...]  verses holding ALL the words (accent- and case-insensitive; a word matches as a prefix)
  python3 lxx.py nt    <GAL|REV> <ch>[:v[-v2]] the NT text
  python3 lxx.py had   <GAL|REV> <ch:v>       what the received layers (WH, Swete 1906, Charles 1920, Swete 1900, Burton/Lightfoot) already give
Output is the seat's text as seated; quote from it exactly."""
import sys, re, glob, json, csv, unicodedata, pathlib, collections
C = pathlib.Path('/home/claude/repos/alexanarch/data/corpora'); MAP = pathlib.Path(__file__).resolve().parent.parent
def plain(s): return ''.join(ch for ch in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(ch) != 'Mn').replace('ς', 'σ')
EN = {'Gen': 'Γένεσις', 'Ex': 'Ἔξοδος', 'Exod': 'Ἔξοδος', 'Lev': 'Λευϊτικόν', 'Num': 'Ἀριθμοί', 'Deut': 'Δευτερονόμιον', 'Josh': 'The_Old_Testament_in_Greek',
      'Judg': 'Κριταί_(Cod._Alexandrinus)', '1Sam': 'Βασιλειῶν_Αʹ', '2Sam': 'Βασιλειῶν_Βʹ', '1Kgs': 'Βασιλειῶν_Γʹ', '2Kgs': 'Βασιλειῶν_Δʹ',
      '1Chr': 'Παραλειπομένων_Αʹ', '2Chr': 'Παραλειπομένων_Βʹ', '2Esd': 'Ἔσδρας_Βʹ', 'Esth': 'Ἐσθήρ', 'Job': 'Ἰώβ', 'Ps': 'Ψαλμοί', 'Prov': 'Παροιμίαι',
      'Cant': 'Ἆσμα', 'Isa': 'Ἠσαΐας', 'Jer': 'Ἱερεμίας', 'Lam': 'Θρῆνοι', 'Ezek': 'Ἰεζεκιήλ', 'DanOG': 'Δανιήλ_(translatio_Graeca)',
      'DanTh': 'Δανιήλ_(Theodotionis_versio)', 'Hos': 'Ὡσηέ', 'Joel': 'Ἰωήλ', 'Amos': 'Ἀμώς', 'Obad': 'Ὀβδιού', 'Jonah': 'Ἰωνᾶς', 'Mic': 'Μιχαίας',
      'Nah': 'Ναούμ', 'Hab': 'Ἀμβακούμ', 'Zeph': 'Σοφονίας', 'Hag': 'Ἀγγαῖος', 'Zech': 'Ζαχαρίας', 'Mal': 'Μαλαχίας', 'Wis': 'Σοφία_Σαλομῶντος',
      'Sir': 'Ἐκκλησιαστικός', 'Tob': 'Τωβίτ', 'Jdt': 'Ἰουδίθ', 'Bar': 'Βαρούχ', '1Macc': 'Μακκαβαίων_Αʹ', '2Macc': 'Μακκαβαίων_Βʹ', '4Macc': 'Μακκαβαίων_Δ΄'}
LXX = []
for fn in sorted(glob.glob(str(C / 'lxx-swete/text/*.txt'))):
    for line in open(fn, encoding='utf-8'):
        if '\t' in line:
            ref, t = line.rstrip('\n').split('\t', 1); LXX.append((ref, t, plain(t)))
def book_of(ref): return ref.rsplit(' ', 1)[0]
def cmd_show(b, rng):
    name = EN.get(b, b); m = re.match(r'(\d+):(\d+)(?:-(\d+))?', rng); c, a = int(m.group(1)), int(m.group(2)); z = int(m.group(3) or a)
    for ref, t, _ in LXX:
        bb, cv = ref.rsplit(' ', 1)
        if bb.replace(' ', '_') == name.replace(' ', '_') or bb == name:
            cc, vv = cv.split(':')
            if cc.isdigit() and vv.isdigit() and int(cc) == c and a <= int(vv) <= z: print(ref + '\t' + t)
def cmd_find(ws):
    ps = [plain(w) for w in ws]; n = 0
    for ref, t, p in LXX:
        toks = re.findall(r'\w+', p)
        if all(any(tok.startswith(w) for tok in toks) for w in ps):
            print(ref + '\t' + t); n += 1
            if n >= 60: print('... (first 60)'); break
NTB = {'GAL': 'GAL', 'REV': 'REV'}
def nt_text():
    V = collections.OrderedDict()
    for r in csv.DictReader(open(C / 'macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
        m = re.match(r'(\w+) (\d+):(\d+)', r['ref'])
        if m and m.group(1) in NTB: V.setdefault((m.group(1), int(m.group(2)), int(m.group(3))), []).append(r['text'] + r['after'])
    return V
def cmd_nt(b, rng):
    m = re.match(r'(\d+)(?::(\d+)(?:-(\d+))?)?', rng); c = int(m.group(1)); a = int(m.group(2) or 1); z = int(m.group(3) or (m.group(2) or 999))
    for (bb, cc, vv), w in nt_text().items():
        if bb == b and cc == c and a <= vv <= z: print(f'{b} {cc}:{vv}\t' + ''.join(w).strip())
def had(b, cv):
    c, v = map(int, cv.split(':')); out = []
    code = {'GAL': 'GAL', 'REV': 'REV'}[b]
    for r in json.load(open(MAP / 'map-WH.json', encoding='utf-8')):
        if r['nt'].startswith(code) and (r.get('nt_resolved') or r['nt']).split(' ')[1].startswith(f'{c}:') and (r.get('nt_resolved', '') == f'{code} {c}:{v}' or r['nt'] == f'{code} {c}:{v}'):
            out.append(('WH', r['ot_printed'], r.get('lxx')))
    layers = [('map-Swete1906.json', 'Swete 1906', 'REV'), ('map-Charles1920.json', 'Charles 1920', 'REV'), ('map-GalCommentators.json', 'Burton/Lightfoot', 'GAL'), ('map-Swete1900.json', 'Swete 1900', None)]
    for fn, lab, bk in layers:
        for r in json.load(open(MAP / fn, encoding='utf-8'))['rows']:
            if bk and bk != b: continue
            if bk is None and not r['nt'].startswith(code): continue
            vs = r.get('rev_verses') or ([r['gal']] if r.get('gal') else None) or [f"{r['nt'].split(' ')[1].split(':')[0]}:{x}" for x in r['nt'].split(':')[1].split(',')]
            if f'{c}:{v}' in vs or r.get('rev_resolved') == f'{c}:{v}': out.append((lab, r['ot_printed'], r.get('lxx')))
    return out
def cmd_had(b, cv):
    for x in had(b, cv): print('\t'.join(str(y) for y in x))
if __name__ == '__main__':
    a = sys.argv[1:]
    {'show': lambda: cmd_show(a[1], a[2]), 'find': lambda: cmd_find(a[1:]), 'nt': lambda: cmd_nt(a[1], a[2]), 'had': lambda: cmd_had(a[1], a[2])}[a[0]]()
