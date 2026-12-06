"""The whole map: every pair of texts, every layer that relates them, no direction.

Ruling (the author, 5 Dec 2026, 22:38): "we were attempting to establish relations across the whole, so that dependencies could be
examined from the total relation map". Ruling of 14:50 kept: relations only; the order is to emerge as necessity among them.

Inputs are read, never written. One node per text (a book, a treatise, a work, a scroll), named in English. Layers:
  R1   the programme's rows (relations.jsonl), each resolved to its node by its locus where the label is a group
  RCV  received Septuagint-NT maps: WH 1881 (every NT book, one standard), Swete 1900 (formal citations, every NT book),
       Swete 1906 and Charles 1920 (Revelation only), Burton/Lightfoot (Galatians only)
  OURS our reading of Galatians and Revelation (map/reading/audit.json), by confidence
  CFG  CFG-02 configuration grain, 114 seated texts, every pair, observed and expected under its null
  PHR  PHR-02 phrase grain, every pair, observed and expected
  REL  REL-02 frame grain (NT books), observed and expected
  RELr REL-02 corrected after the run (post hoc, unsealed): proper names carry no rarity, one formula counts once; distinct relations
  RELn REL-02 with the name in its roles (post hoc, unsealed): names carry rarity in a structured slot, once per name-slot-act; replaces RELr
  TS3  MAP-TS-03, the scrolls against every Greek text (seal 7b120048), every pair with obs > 0: obs, exp (contingency), z (Pearson
       residual); tested = 1 where obs >= 5 and z >= 3 (a threshold set after the result, stated as such in MAP-TS-RESULTS.md section 4)
  THO3 THO-03, the Greek Thomas against every text, frame removed (seal 09680064), run D: obs, exp, excess, ratio; tested = 1 where
       excess >= 3 and obs >= 3 (the seal's entry rule)
A cell no layer can see is written as unseen, not as zero. Outputs in whole/: nodes.json, cells.jsonl, coverage.json.
"""
import json, re, collections, pathlib, math

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / 'whole'; OUT.mkdir(exist_ok=True)
CF = HERE / 'configs'; MP = HERE / 'map'

NT = {'MT': 'Matthew', 'MR': 'Mark', 'LU': 'Luke', 'JOH': 'John', 'AC': 'Acts', 'RO': 'Romans', '1CO': '1 Corinthians', '2CO': '2 Corinthians',
      'GA': 'Galatians', 'GAL': 'Galatians', 'EPH': 'Ephesians', 'PHP': 'Philippians', 'COL': 'Colossians', '1TH': '1 Thessalonians',
      '2TH': '2 Thessalonians', '1TI': '1 Timothy', '2TI': '2 Timothy', 'TIT': 'Titus', 'PHM': 'Philemon', 'HEB': 'Hebrews', 'JAS': 'James',
      '1PE': '1 Peter', '2PE': '2 Peter', '1JO': '1 John', '2JO': '2 John', '3JO': '3 John', 'JUDE': 'Jude', 'RE': 'Revelation', 'REV': 'Revelation'}
NTNAMES = set(NT.values())
LXX = {'The_Old_Testament_in_Greek': 'Joshua', 'Βαρούχ': 'Baruch', 'Βασιλειῶν_Αʹ': '1 Kingdoms', 'Βασιλειῶν_Βʹ': '2 Kingdoms', 'Βασιλειῶν_Γʹ': '3 Kingdoms',
       'Βασιλειῶν_Δʹ': '4 Kingdoms', 'Βὴλ_καὶ_Δράκων': 'Daniel', 'Βὴλ_καὶ_Δράκων_(Theodotionis_versio)': 'Daniel', 'Γένεσις': 'Genesis',
       'Δανιήλ_(Theodotionis_versio)': 'Daniel', 'Δανιήλ_(translatio_Graeca)': 'Daniel', 'Δανιήλ': 'Daniel', 'Δευτερονόμιον': 'Deuteronomy', 'Ζαχαρίας': 'Zechariah',
       'Θρῆνοι': 'Lamentations', 'Κριταί_(Cod._Alexandrinus)': 'Judges', 'Λευϊτικόν': 'Leviticus', 'Μακκαβαίων_Αʹ': '1 Maccabees', 'Μακκαβαίων_Βʹ': '2 Maccabees',
       'Μακκαβαίων_Γʹ': '3 Maccabees', 'Μακκαβαίων_Δ΄': '4 Maccabees', 'Μαλαχίας': 'Malachi', 'Μιχαίας': 'Micah', 'Ναούμ': 'Nahum',
       'Παραλειπομένων_Αʹ': '1 Paralipomena', 'Παραλειπομένων_Βʹ': '2 Paralipomena', 'Παροιμίαι': 'Proverbs', 'Σουζάννα_(Theodotionis_versio)': 'Daniel',
       'Σουζάννα_(translatio_Graeca)': 'Daniel', 'Σοφία_Σαλομῶντος': 'Wisdom', 'Σοφονίας': 'Zephaniah', 'Τωβίτ': 'Tobit', 'Ψαλμοί': 'Psalms',
       'Ψαλμοὶ_Σαλομῶντος': 'Psalms of Solomon', 'Ἀγγαῖος': 'Haggai', 'Ἀμβακούμ': 'Habakkuk', 'Ἀμώς': 'Amos', 'Ἀριθμοί': 'Numbers', 'Ἆσμα': 'Song of Songs',
       'Ἐκκλησιαστικός': 'Sirach', 'Ἐκκλησιαστής': 'Ecclesiastes', 'Ἐπιστολὴ_Ἰερεμίου': 'Epistle of Jeremiah', 'Ἐσθήρ': 'Esther', 'Ἔξοδος': 'Exodus',
       'Ἔσδρας_Αʹ': '1 Esdras', 'Ἔσδρας_Βʹ': '2 Esdras', 'Ἠσαΐας': 'Isaiah', 'Ἰεζεκιήλ': 'Ezekiel', 'Ἰουδίθ': 'Judith', 'Ἰωήλ': 'Joel', 'Ἰωνᾶς': 'Jonah',
       'Ἰώβ': 'Job', 'Ἱερεμίας': 'Jeremiah', 'Ὀβδιού': 'Obadiah', 'Ὠδαί': 'Odes', 'Ὡσηέ': 'Hosea', 'Ῥούθ': 'Ruth', 'Ἠσαίας': 'Isaiah', 'Λευιτικόν': 'Leviticus'}
LXXAB = {'Gen': 'Genesis', 'Exod': 'Exodus', 'Ex': 'Exodus', 'Lev': 'Leviticus', 'Num': 'Numbers', 'Deut': 'Deuteronomy', 'Isa': 'Isaiah', 'Is': 'Isaiah',
         'Jer': 'Jeremiah', 'Ezek': 'Ezekiel', 'Ez': 'Ezekiel', 'Dan': 'Daniel', 'Hos': 'Hosea', 'Mic': 'Micah', 'Zech': 'Zechariah', 'Mal': 'Malachi',
         'Ps': 'Psalms', 'Job': 'Job', 'Prov': 'Proverbs', 'Eccl': 'Ecclesiastes', 'Sir': 'Sirach', 'Wis': 'Wisdom', 'Tob': 'Tobit', 'Bar': 'Baruch',
         '4Kgdms': '4 Kingdoms', '4': '4 Maccabees', 'Hab': 'Habakkuk', 'Joel': 'Joel', 'Amos': 'Amos', 'Zeph': 'Zephaniah'}
ENGLXX = set(LXX.values())
PHILO = {'Conf': 'De confusione linguarum', 'Fug': 'De fuga et inventione', 'Cher': 'De Cherubim', 'Her': 'Quis rerum divinarum heres sit',
         'Leg': 'Legum allegoriarum', 'Mut': 'De mutatione nominum', 'Plant': 'De plantatione', 'Somn': 'De somniis', 'Spec': 'De specialibus legibus',
         'Decal': 'De decalogo', 'Opif': 'De opificio mundi', 'Mos': 'De vita Mosis', 'Abr': 'De Abrahamo', 'Gig': 'De gigantibus', 'Praem': 'De praemiis et poenis',
         'Deus': 'Quod deus sit immutabilis', 'Agr': 'De agricultura', 'Ebr': 'De ebrietate', 'Migr': 'De migratione Abrahami', 'Post': 'De posteritate Caini',
         'Sacr': 'De sacrificiis Abelis et Caini', 'Sobr': 'De sobrietate', 'Virt': 'De virtutibus', 'Contempl': 'De vita contemplativa', 'Flacc': 'In Flaccum',
         'Legat': 'Legatio ad Gaium', 'Prob': 'Quod omnis probus liber sit', 'Det': 'Quod deterius potiori insidiari soleat', 'Congr': 'De congressu eruditionis gratia',
         'Aet': 'De aeternitate mundi', 'Ios': 'De Josepho'}
PHSEAT = {'De_Abrahamo': 'De Abrahamo', 'De_Cherubim': 'De Cherubim', 'De_Josepho': 'De Josepho', 'De_Posteritate_Caini': 'De posteritate Caini',
          'De_aeternitate_mundi': 'De aeternitate mundi', 'De_agricultura': 'De agricultura', 'De_confusione_linguarum': 'De confusione linguarum',
          'De_congressu_eruditionis_gratia': 'De congressu eruditionis gratia', 'De_decalogo': 'De decalogo', 'De_ebrietate': 'De ebrietate',
          'De_fuga_et_inventione': 'De fuga et inventione', 'De_gigantibus': 'De gigantibus', 'De_migratione_Abrahami': 'De migratione Abrahami',
          'De_mutatione_nominum': 'De mutatione nominum', 'De_opificio_mundi': 'De opificio mundi', 'De_plantatione': 'De plantatione',
          'De_praemiis_et_poenis_et_De_exsecratio': 'De praemiis et poenis', 'De_sacrificiis_Abelis_et_Caini': 'De sacrificiis Abelis et Caini',
          'De_sobrietate': 'De sobrietate', 'De_somniis_lib_i_ii_': 'De somniis', 'De_specialibus_legibus_lib_i_iv_': 'De specialibus legibus',
          'De_virtutibus': 'De virtutibus', 'De_vita_Mosis_lib_i_ii_': 'De vita Mosis', 'De_vita_contemplativa': 'De vita contemplativa', 'In_Flaccum': 'In Flaccum',
          'Legatio_Ad_Gaium': 'Legatio ad Gaium', 'Legum_allegoriarum_libri_i_iii': 'Legum allegoriarum', 'Quis_rerum_divinarum_heres_sit': 'Quis rerum divinarum heres sit',
          'Quod_deterius_potiori_insidiari_soleat': 'Quod deterius potiori insidiari soleat', 'Quod_deus_sit_immutabilis': 'Quod deus sit immutabilis',
          'Quod_omnis_probus_liber_sit': 'Quod omnis probus liber sit'}
JOS = {'AJ': 'Antiquities', 'BJ': 'War', 'CA': 'Against Apion', 'Vita': 'Life'}
CATH = {'Jas': 'James', '1Pet': '1 Peter', '2Pet': '2 Peter', '1John': '1 John', '2John': '2 John', '3John': '3 John', 'Jude': 'Jude'}


def corpus(n):
    if n in NTNAMES: return 'NT'
    if n.startswith('LXX '): return 'LXX'
    if n.startswith('Philo '): return 'Philo'
    if n.startswith('Josephus '): return 'Josephus'
    if n.startswith('Scroll '): return 'Scrolls'
    if n == 'Thomas': return 'Thomas'
    return 'other'


def node_seat(s):
    """a seated text name (NT:MT, LXX:Ἠσαΐας, PHILO:..., JOS:AJ) to its node"""
    c, n = s.split(':', 1)
    if c == 'NT': return NT[n]
    if c == 'LXX': return 'LXX ' + (LXX[n] if n in LXX else n if n in ENGLXX else LXX[n])
    if c == 'PHILO': return 'Philo ' + PHSEAT[n]
    if c == 'JOS': return 'Josephus ' + JOS[n]
    raise KeyError(s)


def node_r1(t, locus):
    """an R1 text label, resolved by its locus where the label is a group; None when it cannot be placed"""
    loc = locus or ''
    if t in NTNAMES or t == 'Thomas': return t
    if t == 'Catholic letters':
        m = re.match(r'(\w+)\s', loc); return CATH.get(m.group(1)) if m else None
    if t.startswith('LXX:'):
        b = t[4:]
        if b in LXX: return 'LXX ' + LXX[b]
        if b in ENGLXX: return 'LXX ' + b
        if b in LXXAB:
            if b == '4' and '4 Macc' not in loc: return None
            return 'LXX ' + LXXAB[b]
        return None
    if t.startswith('Scrolls:'): return 'Scroll ' + t[8:]
    if t.startswith('Josephus:'): return 'Josephus ' + JOS.get(t[9:], t[9:])
    if t.startswith('Philo'):
        s = t[6:] if t.startswith('Philo:') else ''
        for cand in (s, loc):
            k = cand.replace(' ', '_')
            for seat, nm in PHSEAT.items():
                if k.startswith(seat) or cand.strip().startswith(nm): return 'Philo ' + nm
            m = re.match(r'(\w+)\.', cand.strip())
            if m and m.group(1) in PHILO: return 'Philo ' + PHILO[m.group(1)]
        return None
    if t == 'Plato:Republic': return 'Plato Republic'
    if t in ('Testaments (OCR)', 'Sibyllines (OCR)'): return t.replace(' (OCR)', '')
    return None



def main():
    global cells, unplaced, SEEN, SEATED
    cells = collections.defaultdict(lambda: collections.defaultdict(lambda: collections.Counter()))
    unplaced = collections.Counter()
    def key(a, b): return tuple(sorted((a, b)))
    def put(a, b, layer, field, v=1):
        if a and b and a != b: cells[key(a, b)][layer][field] += v

    # R1: programme rows
    for l in open(HERE / 'relations.jsonl', encoding='utf-8'):
        r = json.loads(l); ns = []
        for t in r['texts']:
            n = node_r1(t, r['loci'].get(t))
            if n is None: unplaced[t] += 1
            else: ns.append(n)
        ns = list(dict.fromkeys(ns))
        for i in range(len(ns)):
            for j in range(i + 1, len(ns)): put(ns[i], ns[j], 'R1', r['bucket'])

    # RCV: received maps
    def lxxnode(s):
        b = s.rsplit(' ', 1)[0]; return 'LXX ' + LXX[b] if b in LXX else None
    for r in json.load(open(MP / 'map-WH.json', encoding='utf-8')):
        a = NT[r['nt'].split()[0]]; b = lxxnode(r['lxx']) if r.get('lxx') else None
        if b is None:
            m = re.match(r'(\w+)', r['ot_printed']); b = 'LXX ' + LXXAB[m.group(1)] if m and m.group(1) in LXXAB else None
        if b: put(a, b, 'RCV', 'WH')
        else: unplaced['WH: ' + r['ot_printed']] += 1
    for fn, lab, ntf in (('map-Swete1906.json', 'Swete 1906', lambda r: 'Revelation'), ('map-Charles1920.json', 'Charles 1920', lambda r: 'Revelation'),
                         ('map-GalCommentators.json', 'Burton/Lightfoot', lambda r: 'Galatians'), ('map-Swete1900.json', 'Swete 1900', lambda r: NT[r['nt'].split()[0]])):
        for r in json.load(open(MP / fn, encoding='utf-8'))['rows']:
            b = lxxnode(r['lxx']) if r.get('lxx') else None
            if b: put(ntf(r), b, 'RCV', lab)
            else: unplaced[lab] += 1
    for r in json.load(open(MP / 'reading' / 'audit.json', encoding='utf-8')):
        a = 'Galatians' if r['nt'].startswith('GAL') else 'Revelation'; b = lxxnode(r['lxx'])
        if b: put(a, b, 'OURS', r['confidence'])
        else: unplaced['ours: ' + r['lxx']] += 1

    # instruments: pair tables with expectation
    SEEN = {}
    for name, fn in (('CFG', 'cfg04-multi.json'), ('PHR', 'phr02.json')):
        seen = set()
        for p in json.load(open(CF / fn, encoding='utf-8'))['pairs']:
            a, b = node_seat(p['X']), node_seat(p['Y']); seen |= {a, b}
            put(a, b, name, 'obs', p['obs']); put(a, b, name, 'exp', p['exp'])
        SEEN[name] = seen
    seen = set()
    for p in json.load(open(CF / 'rel02.json', encoding='utf-8'))['pairs']:
        x, y = p['pair'].split('-', 1); a, b = NT[x], NT[y]; seen |= {a, b}
        for f in ('obs', 'exp', 'KEEP', 'KEEP_exp', 'EXCHANGE', 'EXCHANGE_exp', 'TURN', 'TURN_exp', 'INVERT', 'INVERT_exp'): put(a, b, 'REL', f, p[f])
    SEEN['REL'] = seen
    # RELr: REL-02 corrected after the run (rel02_robust.py, post hoc, not sealed, same null and seed): proper names carry no rarity,
    # one formula counts once. REL-02-RESULTS 4.2-4.3: the name rule applies the two-Johns distinction as a cleaning rule; read RELr beside REL.
    for p in json.load(open(CF / 'rel02-robust.json', encoding='utf-8'))['pairs']:
        x, y = p['pair'].split('-', 1); a, b = NT[x], NT[y]
        o = sum(p[t] for t in ('KEEP', 'EXCHANGE', 'TURN', 'INVERT')); e = round(sum(p[t + '_exp'] for t in ('KEEP', 'EXCHANGE', 'TURN', 'INVERT')), 2)
        put(a, b, 'RELr', 'obs', o); put(a, b, 'RELr', 'exp', e)
        for t in ('KEEP', 'EXCHANGE', 'TURN', 'INVERT'): put(a, b, 'RELr', t, p[t]); put(a, b, 'RELr', t + '_exp', p[t + '_exp'])
    # RELn: REL-02 with the name in its roles (rel02_named.py, post hoc, not sealed, same null and seed; REL-02-RESULTS 4.4).
    # Names carry rarity in an agent or patient slot of a predicate frame, once per (name, slot, act); the bare name (copula) does not.
    # Replaces RELr as the corrected frame layer; RELr is kept as the record of the two-Johns cleaning rule (4.3).
    for p in json.load(open(CF / 'rel02-named.json', encoding='utf-8'))['pairs']:
        x, y = p['pair'].split('-', 1); a, b = NT[x], NT[y]; T = ('KEEP', 'EXCHANGE', 'TURN', 'INVERT', 'NAMED')
        put(a, b, 'RELn', 'obs', sum(p[t] for t in T)); put(a, b, 'RELn', 'exp', round(sum(p[t + '_exp'] for t in T), 2))
        for t in T: put(a, b, 'RELn', t, p[t]); put(a, b, 'RELn', t + '_exp', p[t + '_exp'])
    # TS3 and THO3: the two calibrated instruments for the scrolls and Thomas (6 December)
    seen = set()
    for p in json.load(open(CF / 'mapts03.json', encoding='utf-8'))['S']['pairs']:
        a, b = p['X'], p['Y']; seen |= {a, b}
        for f in ('obs', 'exp', 'z'): put(a, b, 'TS3', f, p[f])
        if p['obs'] >= 5 and p['z'] >= 3: put(a, b, 'TS3', 'tested')
    SEEN['TS3'] = seen
    seen = {'Thomas'}
    for p in json.load(open(CF / 'tho03.json', encoding='utf-8'))['D']['pairs']:
        a = p['X']; seen.add(a)
        for f in ('obs', 'exp', 'excess', 'ratio'): put('Thomas', a, 'THO3', f, p[f])
        if p['excess'] >= 3 and p['obs'] >= 3: put('Thomas', a, 'THO3', 'tested')
    SEEN['THO3'] = seen
    # a seated text an instrument read: CFG/PHR read every seated text; pairs absent from their tables were seen and found nothing
    SEATED = set()
    for p in json.load(open(CF / 'cfg04-multi.json', encoding='utf-8'))['pairs']: SEATED |= {node_seat(p['X']), node_seat(p['Y'])}

    nodes = sorted({n for k in cells for n in k} | SEATED, key=lambda n: (['NT', 'Thomas', 'LXX', 'Scrolls', 'Philo', 'Josephus', 'other'].index(corpus(n)), n))
    def seen_by(n):
        s = []
        if n in SEATED: s += ['CFG', 'PHR']
        if n in SEEN['REL']: s.append('REL')
        if n in SEEN['TS3'] and corpus(n) == 'Scrolls': s.append('TS3')
        if n == 'Thomas': s.append('THO3')
        if corpus(n) in ('NT', 'LXX'): s.append('RCV(NT×LXX)')
        return s
    json.dump([dict(node=n, corpus=corpus(n), seen_by_symmetric=seen_by(n)) for n in nodes], open(OUT / 'nodes.json', 'w'), ensure_ascii=False, indent=1)
    with open(OUT / 'cells.jsonl', 'w', encoding='utf-8') as f:
        for (a, b), L in sorted(cells.items()):
            f.write(json.dumps(dict(a=a, b=b, layers={k: dict(v) for k, v in L.items()}), ensure_ascii=False) + '\n')
    cov = dict(nodes=len(nodes), by_corpus=collections.Counter(corpus(n) for n in nodes), cells=len(cells),
               cells_by_layer={k: sum(1 for L in cells.values() if k in L) for k in ('R1', 'RCV', 'OURS', 'CFG', 'PHR', 'REL', 'RELr', 'RELn', 'TS3', 'THO3')},
               tested_by_layer={k: sum(1 for L in cells.values() if L.get(k, {}).get('tested')) for k in ('TS3', 'THO3')},
               not_in_any_symmetric_instrument=[n for n in nodes if not seen_by(n)], unplaced=dict(unplaced.most_common()))
    json.dump(cov, open(OUT / 'coverage.json', 'w'), ensure_ascii=False, indent=1, default=dict)
    print(json.dumps(cov, ensure_ascii=False, indent=1, default=dict)[:3000])


if __name__ == "__main__":
    main()
