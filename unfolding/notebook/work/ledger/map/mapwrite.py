"""Write MAP-LXX-GAL-REV.md from map-WH.json, with the programme's own Galatians rows (relations.jsonl) set against it."""
import json, re, collections, pathlib
HERE = pathlib.Path(__file__).resolve().parent
W = json.load(open(HERE / 'map-WH.json'))
SWD = json.load(open(HERE / 'map-Swete1906.json')); SW = SWD['rows']
CHD = json.load(open(HERE / 'map-Charles1920.json')); CHR = CHD['rows']
GCD = json.load(open(HERE / 'map-GalCommentators.json')); GCR = GCD['rows']
S0D = json.load(open(HERE / 'map-Swete1900.json')); S0R = S0D['rows']
OUR = json.load(open(HERE / 'reading' / 'audit.json'))
GR = {'Γένεσις': 'Gen', 'Ἔξοδος': 'Ex', 'Λευϊτικόν': 'Lev', 'Ἀριθμοί': 'Num', 'Δευτερονόμιον': 'Deut', 'The_Old_Testament_in_Greek': 'Josh',
      'Κριταί_(Cod._Alexandrinus)': 'Judg', 'Βασιλειῶν_Αʹ': '1 Kgdms', 'Βασιλειῶν_Βʹ': '2 Kgdms', 'Βασιλειῶν_Γʹ': '3 Kgdms', 'Βασιλειῶν_Δʹ': '4 Kgdms',
      'Παραλειπομένων_Βʹ': '2 Chr', 'Ἔσδρας_Βʹ': '2 Esd', 'Ἰώβ': 'Job', 'Ψαλμοί': 'Ps', 'Παροιμίαι': 'Prov', 'Ἠσαΐας': 'Isa', 'Ἱερεμίας': 'Jer',
      'Ἰεζεκιήλ': 'Ezek', 'Δανιήλ_(translatio_Graeca)': 'Dan OG', 'Δανιήλ_(Theodotionis_versio)': 'Dan Th', 'Δανιήλ': 'Dan', 'Ὡσηέ': 'Hos', 'Ἰωήλ': 'Joel',
      'Ἀμώς': 'Amos', 'Ὀβδιού': 'Obad', 'Ἀμβακούμ': 'Hab', 'Σοφονίας': 'Zeph', 'Ζαχαρίας': 'Zech', 'Μαλαχίας': 'Mal',
      'Μακκαβαίων_Δ΄': '4 Macc', 'Ἰωνᾶς': 'Jonah'}
def eng(lxx):
    if not lxx: return ''
    b, cv = lxx.rsplit(' ', 1); return f'{GR.get(b, b)} {cv}'
SHORT = {'verified: shared wording': 'verified', 'partly verified: one shared word': 'one word', }
def st(s):
    if s.startswith('unresolved: book'): return 'book not in the seat'
    if s.startswith('not verified'): return 'no shared word'
    if s.startswith('unresolved: absent'): return 'not in the Greek (WH: Heb.)'
    if s.startswith('unresolved: missing'): return 'missing from the seat'
    return SHORT.get(s, s)
def how(r):
    h = r.get('lxx_how', '') or ''
    out = []
    if 'versification' in h: out.append('verse shifted (Greek versification)')
    if 'bracket' in h: out.append("WH's Greek number")
    if 'misprint' in h: out.append('WH bracket misprint corrected')
    if 'no shared word' in h: out.append('printed locus kept')
    if r.get('nt_how', '').startswith('dash'): out.append("WH dash → verse by wording")
    if r.get('flags'): out.append('WH: ' + ', '.join(r['flags']))
    if r.get('recheck'): out.append('recheck: ' + r['recheck'].split(';')[0])
    return '; '.join(out)

# programme rows (Galatians–Septuagint), from the Paul notebook
EN = {'Gen': 'Gen', 'Exod': 'Ex', 'Lev': 'Lev', 'Deut': 'Deut', 'Isa': 'Isa', 'Hab': 'Hab', 'Ps': 'Ps', 'Hos': 'Hos', 'Jer': 'Jer', 'Mic': 'Mic', 'Zech': 'Zech'}
def norm_prog(book, loc):
    out = []
    loc = loc or ''
    for m in re.finditer(r'([^\W\d][\wʹ΄]*)?\s*(\d+):(\d+)', loc):
        b = m.group(1) or book
        b = GR.get(b, b); b = {'Exod': 'Ex', 'Γένεσις': 'Gen'}.get(b, b)
        out.append((b, int(m.group(2)), int(m.group(3))))
    return out
wh_gal = set()
for r in W:
    if r['nt'].startswith('GAL') and r.get('lxx'):
        b, cv = eng(r['lxx']).rsplit(' ', 1); c, v = map(int, cv.split(':')); wh_gal.add((b, c, v))
prog = []
for l in open(HERE.parent / 'relations.jsonl'):
    x = json.loads(l)
    if 'Galatians' not in x['texts']: continue
    lx = [t for t in x['texts'] if t.startswith('LXX')]
    if not lx: continue
    t = lx[0]; bk = t.split(':', 1)[1]
    bk = {'Isa': 'Isa', 'Ps': 'Ps', 'Gen': 'Gen', 'Deut': 'Deut', 'Lev': 'Lev', 'Hab': 'Hab', '4': '4 Macc'}.get(bk, GR.get(bk, bk))
    locs = norm_prog(bk, x['loci'].get(t))
    hit = [l_ for l_ in locs if any(b == l_[0] and c == l_[1] and abs(v - l_[2]) <= 1 for (b, c, v) in wh_gal)]
    prog.append(dict(gal=x['loci'].get('Galatians'), lxx=x['loci'].get(t), bucket=x['bucket'], record=x['record'], op=(x['operation'] or '')[:40],
                     status='also in WH' if hit else 'programme only'))

L = []
A = L.append
c = collections.Counter(st(r['status']) for r in W)
A('# The Septuagint in the New Testament: the map (working file v0.7)')
A('')
A('Working file, opened 5 December 2026, 18:45. It is not a deposit. The author\'s words are quoted with spelling corrected.')
A('')
A('- 18:45: "we first need a comprehensive and accurate map of septuagint galatians and Septuagint revelation relations"')
A('- 18:46: "but note the status, where those relations came from"')
A("- 19:01: \"let's just build the whole Septuagint map of the nt while we're at it. we're going to need it\"")
A('- 19:50 (after the Secret Works II page): "and then let\'s proceed to Swete"')
A('- 20:21: "let\'s proceed" (to Charles)')
A('- 20:31: "let\'s proceed — we can run for a while" (to Burton and Lightfoot)')
A('- 20:47: "let\'s first read Galatians and Revelation ourselves for Septuagint uses they missed. I\'m sure there are more"')
A('')
A('## Where each row comes from')
A('')
A('**Layer 1, received (this version).** Westcott and Hort, *The New Testament in the Original Greek*, vol. I (Cambridge, 1881; reprinted December 1881), "Quotations from the Old Testament", pp. 582–595, the whole list, Matthew to the Apocalypse.')
A('- Read from the scan archive.org `newtestamentinor01westuoft` (PDF pp. 590–603).')
A('- Transcribed by eye from 220-dpi page images:')
A('  - Galatians and the Apocalypse by me, checked against a Tesseract reading (`WH-1881-transcription.txt`);')
A('  - the rest by three readers working page by page, each line zoomed where doubtful (`wh-pages/reader-A.txt` pp. 582–584, `reader-B.txt` pp. 585–587, `reader-C.txt` pp. 588–590).')
A('- Every row records which file it was transcribed in. A reading a reader could not settle is marked "reading doubtful [?]" in the note column.')
A('- Spot-checked against the page: Mt 21:15 is printed "Ps cxviii (cxvii) 5" (so on the page, though 25 is the verse of the hosanna). It is kept as printed.')
A('- John\'s letters and Philemon have no entries in WH\'s list.')
A('- WH list both formal quotations and what they set in small uncials as taken from the Old Testament. They do not separate the two in this list.')
A('- Swete (1906, seated) built his table of Revelation\'s uses on this list.')
A('')
A('**Layer 2, received: Swete 1906 for the Apocalypse (this version).** H. B. Swete, *The Apocalypse of St John* (London, 1906), §XIII "Use of the Old Testament and other literature", the table, pp. cxxxv–cxlviii. Set against layer 1 in §4.')
A('- Read by me from the page images of the scan archive.org `apocalypseofstj00swet` (PDF pp. 151–164); the seat\'s text layer (EA-CORPORA-47/19) interleaves the two columns and was not used. Only the references are transcribed (`Swete-1906-transcription.txt`); Swete\'s Greek stays on the page.')
A('- Swete says what the table is: built on WH\'s list ("of the 404 verses of the Apocalypse there are 278 which contain references"), and "not exhaustive". It adds what WH do not print: the Greek of both sides, the version quoted where it is not the LXX (θ\' Theodotion, α\' Aquila, σ\' Symmachus), and loci introduced with Cf.')
A('- Swete\'s count of his own list (p. cxlviii n. 1): Psalms 27, Isaiah 46, Ezekiel 29, Daniel 31. Counting the Revelation rows whose main loci include each book, the transcription gives Psalms 27, Ezekiel 29, Daniel 32, Isaiah 50.')
A('')
A('**Layer 3, received: Charles 1920 for the Apocalypse (this version).** R. H. Charles, *A Critical and Exegetical Commentary on the Revelation of St. John* (ICC; Edinburgh, 1920), vol. I, Introduction ch. VII §§3–6, pp. lxviii–lxxxii. Set against WH and Swete in §5.')
A('- Read by me from the page images of the scan archive.org `criticalexegetic661char` (PDF pp. 72–86); the seat\'s text layer (revelation-criticism-1886-1920, charles-1920-i) interleaves the columns and was not used. Only the references are transcribed (`Charles-1920-transcription.txt`), with Charles\'s notes where they bear on a row.')
A('- What this layer adds is a judgement on the text the seer worked from, carried on every row as Charles\'s section: §3 the Hebrew directly; §4 the Hebrew, influenced by ο\' (the LXX); §5 the Hebrew, influenced by a later form of ο\' preserved in Theodotion; §6 phrases echoing the Old Testament. His view of the whole (§2): John "did not quote from any Greek Version, though he was often influenced in his renderings by the LXX and another later Greek Version".')
A('- §7 (the Pseudepigrapha) and §8 (earlier books of the New Testament: in his judgement "Matthew, Luke, 1 Thessalonians, 1 and 2 Corinthians, Colossians, Ephesians and possibly Galatians, 1 Peter and James") are not layers of this map; they are left for the relations ledger.')
A('')
A('**Layer 4, received: Burton 1920 and Lightfoot 1890 for Galatians (this version).** E. D. Burton, *A Critical and Exegetical Commentary on the Epistle to the Galatians* (ICC; Edinburgh, 1920); J. B. Lightfoot, *St Paul\'s Epistle to the Galatians*, 10th ed. (London, 1890). Set out in §6.')
A('- Neither has a table of the Old Testament\'s use. Their indexes (Burton\'s Index III, Lightfoot\'s general index) list only the passages they comment on, and those are the formal quotations, which WH already carries. What they add is a judgement, quotation by quotation, on which text Paul\'s words stand on: the Septuagint, the Hebrew, or neither as it stands.')
A('- Read from the seated text layers (the notes are prose and read cleanly; the Greek in the OCR is garbled and is not used). Pages come from the running heads and agree with each index wherever the index names the passage (`Galatians-commentators-transcription.txt`).')
A('')
A('**Layer 5, received: Swete 1900 for the whole New Testament (this version).** H. B. Swete, *An Introduction to the Old Testament in Greek* (Cambridge, 1900), Part III ch. II, the table of passages formally cited, by New Testament book, pp. 386–391. Set out in §7.')
A('- Read by me from the page images of the scan archive.org `introductiontool00swet` (PDF pp. 402–411); not seated in the archive (`Swete-1900-transcription.txt`). Swete gives the same passages twice, by the Old Testament (pp. 382–386) and by the New (pp. 386–391); the second is transcribed whole and the first kept for checking.')
A('- What it adds is the line WH do not draw. Swete: WH\'s list "does not enable the student to distinguish direct citations from mere allusions and reminiscences"; his table holds the passages "cited with an introductory formula" and those that "appear from the context to be intended as quotations, or agree verbatim". With it every WH row outside the Apocalypse can be marked formal citation or allusion.')
A('')
A('**Layer 6, our own reading (this version): Galatians and Revelation read verse by verse in Greek against Swete\'s Septuagint.** Set out in §8.')
A('- Five readers (TACHYON, Claude Opus 5.5, 5 December 2026), one range each: Galatians 1–6; Revelation 1–5, 6–11, 12–17, 18–22. Every verse read; for each verse the readers saw what the six received lists already give, and recorded only what none of them gives at that verse and chapter. Brief: `reading/BRIEF.md`; tools: `reading/lxx.py`; files: `reading/reader-*.tsv`.')
A('- Each row carries both quotations copied from the seat and the Nestle text, a kind (verbal: two or more words shared in the same sense; figure: the same image or scene in common words; sequence: the same order of events; name: a name or title only the Septuagint supplies) and the reader\'s confidence (certain, probable, possible).')
A('- Audit (`reading/audit.py`, `reading/audit.json`), before any row entered the map: both quotations stand verbatim at the verses cited (accents and punctuation aside); the row repeats no received row at that verse and chapter; the shared rare roots are counted by script, so that a row called verbal can be told from one that only shares common words; rows the received lists give at a neighbouring verse are marked. I read the certain rows myself, both quotations side by side.')
A('- The readers were not told the hypothesis the map serves, and no reader read both texts.')
A('')
A('**Layer 7, the programme\'s own (Galatians so far).** These are the Galatians–Septuagint rows of the relations kernel. They come from the Paul notebook: the Galatians generation (`paul/ord.json`) and the operations map (`paul/ops_map.json`). They are set against layer 1 in §3. The kernel has no Revelation–Septuagint rows of its own.')
A('')
A('**Layers to come.**')
A('- Each will be entered as its own layer with page numbers, and rows will be marked where the sources agree or differ.')
A('')
A('## How each row was checked')
A('')
A('Each Septuagint locus was found in Swete\'s seat (`lxx-swete`):')
A('- in Swete\'s numbering, using WH\'s bracketed Greek number where WH give one;')
A('- Psalms moved one or two verses where Swete counts the title as a verse;')
A('- WH\'s dash ("—", no verse number printed) read as the printed verse or the next, whichever shares more wording across the whole printed line.')
A('')
A('Then the wording of the two verses was compared by root, setting aside the commonest words:')
A('- **verified**: two or more shared words;')
A('- **one word**: a single shared word;')
A('- **no shared word**: the reference is WH\'s and is kept. It may be an allusion by idea (Isa 53:7, the lamb led to slaughter, for Rev 5:6, where the Greek has ἀμνός and Revelation ἀρνίον), or a verse to recheck;')
A('- **not in the Greek**: WH mark the reference Heb. and the verse is absent from the Septuagint (Jer 10:7, 10:10);')
A('- **recheck** (in the note): another verse of the same Septuagint chapter shares more words. Most are common words; the printed verse stands unless the page shows otherwise;')
A('- **missing from the seat**: the verse is not in Swete\'s seat as cut. This is a seat defect, like Deut 21:22–23 (already recorded at P21 of the Paul notebook), or a verse the Greek lacks. It is to be checked on the seat\'s page.')
A('')
A('The check confirms the transcription and the locus. It does not judge WH\'s reference.')
A('')
A('Since v0.3 the score is the same on every build. Before, when two roots of the same verse shared a stem, the one shown was whichever Python\'s set gave last, and that order changes from run to run; now the rarer root stands for the stem. No row\'s status or Septuagint locus changed; only the shared word shown and the score can differ from v0.2.')
A('')
A(f'**Counts.** {len(W)} rows: Galatians {sum(1 for r in W if r["nt"].startswith("GAL"))}, Revelation {sum(1 for r in W if r["nt"].startswith("REV"))}. ' + ', '.join(f'{k} {v}' for k, v in c.most_common()) + '.')
A('')
A('**Corrections made in reading WH.**')
A('- Ps cxv 7 is printed with the Greek number "(cxiv 15)". The verse is Swete\'s 113:15, since Swete\'s Psalm 113 holds Heb. 114–115. WH\'s own pattern elsewhere is "cxv 13 (cxiii 21)".')
A('- Ex xl 34 is Swete\'s 40:28, by WH\'s own bracket at Rev 15:8.')
A('')
ORDER = 'MT MR LU JOH AC RO 1CO 2CO GA GAL EPH PHP COL 1TH 2TH 1TI 2TI TIT PHM HEB JAS 1PE 2PE 1JO 2JO 3JO JUDE RE REV'.split()
NAMES = {'MT': 'Matthew', 'MR': 'Mark', 'LU': 'Luke', 'JOH': 'John', 'AC': 'Acts', 'RO': 'Romans', '1CO': '1 Corinthians', '2CO': '2 Corinthians',
         'GA': 'Galatians', 'GAL': 'Galatians', 'EPH': 'Ephesians', 'PHP': 'Philippians', 'COL': 'Colossians', '1TH': '1 Thessalonians',
         '2TH': '2 Thessalonians', '1TI': '1 Timothy', '2TI': '2 Timothy', 'TIT': 'Titus', 'PHM': 'Philemon', 'HEB': 'Hebrews', 'JAS': 'James',
         '1PE': '1 Peter', '2PE': '2 Peter', '1JO': '1 John', '2JO': '2 John', '3JO': '3 John', 'JUDE': 'Jude', 'RE': 'Revelation', 'REV': 'Revelation'}
A('## 1. By book: how much of each is mapped')
A('')
A('| book | WH pages | rows | verses | Septuagint places | verified | one word | no shared word | unresolved |')
A('|---|---|---|---|---|---|---|---|---|')
for code in ORDER:
    xs = [r for r in W if r['nt'].split()[0] == code]
    if not xs: continue
    cc = collections.Counter(st(r['status']) for r in xs)
    pages = sorted({r['page'] for r in xs})
    A(f"| {NAMES[code]} | {pages[0]}{'–' + str(pages[-1]) if len(pages) > 1 else ''} | {len(xs)} | {len({r.get('nt_resolved') for r in xs if r.get('nt_resolved')})} | {len({r.get('lxx') for r in xs if r.get('lxx')})} | {cc['verified']} | {cc['one word']} | {cc['no shared word']} | {sum(v for k, v in cc.items() if k not in ('verified', 'one word', 'no shared word'))} |")
A('')
A('## 2. The rows')
for code in ORDER:
    xs = [r for r in W if r['nt'].split()[0] == code]
    if not xs: continue
    A('')
    A(f"### {NAMES[code]}")
    A('')
    A('| verse | WH as printed | Septuagint (Swete) | status | shared words | note |')
    A('|---|---|---|---|---|---|')
    for r in xs:
        A(f"| {r.get('nt_resolved', r['nt']).split(' ', 1)[1]} | {r['ot_printed']} | {eng(r.get('lxx'))} | {st(r['status'])} | {' '.join(r.get('shared', [])[:5])} | {how(r)} |")
A('')
A('## 3. The programme\'s own Galatians–Septuagint rows against WH')
A('')
cp = collections.Counter(p['status'] for p in prog)
A(f"{len(prog)} rows: also in WH {cp['also in WH']}, programme only {cp['programme only']}. A programme row counts as also in WH when one of its Septuagint places is within a verse of a WH place for Galatians.")
A('')
A('| Galatians | Septuagint, as the row gives it | where from | operation | against WH |')
A('|---|---|---|---|---|')
for p in prog:
    A(f"| {p['gal']} | {p['lxx']} | {p['record']} ({p['bucket']}) | {p['op']} | {p['status']} |")
A('')
A('## 4. Swete 1906 against WH: the Apocalypse')
A('')
cs = collections.Counter(r.get('wh', 'not resolved') for r in SW); cm = collections.Counter(r.get('wh', 'not resolved') for r in SW if 'cf' not in r['flags'])
swst = lambda r: 'whole chapter' if r['status'].startswith('a whole') else ('not in the Greek' if 'absent from the Septuagint' in r['status'] else st(r['status']))
cst = collections.Counter(swst(r) for r in SW)
A(f"{len(SW)} rows, one for each Old Testament locus Swete prints ({sum(1 for r in SW if 'cf' not in r['flags'])} main, {sum(1 for r in SW if 'cf' in r['flags'])} introduced with Cf.). Checked against the seat: " + ', '.join(f'{k} {v}' for k, v in cst.most_common()) + '.')
A('')
A('Against WH, all rows: ' + ', '.join(f'{k} {v}' for k, v in cs.most_common()) + '. Main loci only: ' + ', '.join(f'{k} {v}' for k, v in cm.most_common()) + '.')
A('- **agrees with WH**: WH print the same Septuagint verse, or the next or previous one, at the same Revelation verse. Where WH print a dash for the Revelation verse, the row counts at either verse the dash can mean (the WH layer had to choose one); WH\'s ranges ("xxi 23-26") count at every verse in them.')
A('- **agrees at a parallel**: WH print it at one of the parallel verses Swete names in brackets.')
A('- **same chapter in WH**: WH cite that Septuagint chapter at that Revelation verse, at another verse.')
A('- **not in WH**: no WH row joins that Revelation verse to that Septuagint chapter. Checked against WH\'s page where it looked unlikely: at Rev 1:16 WH print only Jud v 31, so Isa 49:2 (the sword from the mouth) is Swete\'s alone.')
A(f"- WH rows for the Apocalypse that Swete\'s table does not carry (no Swete row joins that Revelation verse to that Septuagint chapter): {len(SWD['wh_only'])} of {sum(1 for r in W if r['nt'].startswith('REV'))}.")
A('')
A('**Swete\'s misprints and the versions he quotes, as read.**')
A('- Rev xxii.13 is printed for "ὁ μισθός μου μετ\' ἐμοῦ", whose words stand at xxii.12. The row is joined to xxii.12; the page was rechecked, and the shared wording (μισθ, εργ, ερχ) confirms it.')
A('- At Rev xii.9b the parallel is printed "xx. 12"; the words are at xx.2. Kept as printed (a parallel only).')
A('- At Rev xiii.2 Swete prints "Dan. vii. 6 ... 16 ἄρκου, 4 ὡσεὶ λέαινα"; the bear is at vii.5. Kept as printed; the row has no shared word.')
A('- Three loci are verses the Septuagint lacks, which is why Swete quotes another version there: Ez x.14 (α\' θ\'), Jer x.7 (M.T., θ\'), Jer li (xxviii) 45 (θ\', with Swete\'s own query). Two (Ez viii.2, Zeph iii.13) are missing from the seat as cut, to be checked on the seat\'s page.')
A('- The seat\'s 2 Esdr xviii.12 (Neh 8:12) is a run of merged verses; Swete\'s row at Rev xi.10 is kept as printed with no shared word.')
A('')
A('| Revelation | parallels Swete gives | Swete as printed | p. | Septuagint (Swete\'s seat) | status | shared words | against WH |')
A('|---|---|---|---|---|---|---|---|')
for r in SW:
    st_ = swst(r)
    A(f"| {r.get('rev_resolved', ', '.join(r['rev_verses']))} | {', '.join(r['rev_parallels'])} | {r['ot_printed']} | {r['page']} | {eng(r.get('lxx'))} | {st_} | {' '.join(r.get('shared', [])[:5])} | {r.get('wh', '')}{(' — ' + r['wh_row']) if r.get('wh_row') and r.get('wh') != 'agrees with WH' else ''} |")
A('')
A('## 5. Charles 1920: the text the seer worked from, set against WH and Swete')
A('')
swk = collections.defaultdict(set)
for r in SW:
    if r.get('lxx'):
        b_, cv_s = r['lxx'].rsplit(' ', 1); c_, v_ = map(int, cv_s.split(':')); b_ = 'Δανιήλ' if b_.startswith('Δανιήλ') else b_
        for rv in r['rev_verses'] + ([r['rev_resolved']] if r.get('rev_resolved') else []): swk[rv].add((b_, c_, v_))
def sw_rel(r):
    if not r.get('lxx'): return ''
    b, cv = r['lxx'].rsplit(' ', 1); c, v = map(int, cv.split(':')); b = 'Δανιήλ' if b.startswith('Δανιήλ') else b
    for rv in r['rev_verses'] + [r['rev_resolved']]:
        if any(bb == b and cc == c and abs(vv - v) <= 1 for (bb, cc, vv) in swk.get(rv, ())): return 'in Swete'
    return 'not in Swete'
chst = lambda r: ('outside the LXX (Pseudepigrapha)' if r['status'].startswith('outside') else ('not in the Greek' if 'absent from the Septuagint' in r['status'] else st(r['status'])))
for r in CHR: r['swete'] = sw_rel(r)
cs = collections.Counter(chst(r) for r in CHR); cw = collections.Counter(r.get('wh', 'not resolved') for r in CHR); cv_ = collections.Counter(r['swete'] or 'not resolved' for r in CHR)
A(f"{len(CHR)} rows, one for each locus Charles gives ({sum(1 for r in CHR if 'cf' not in r['flags'])} main, {sum(1 for r in CHR if 'cf' in r['flags'])} with Cf.). Checked against the Septuagint: " + ', '.join(f'{k} {v}' for k, v in cs.most_common()) + '.')
A('')
A('Against WH: ' + ', '.join(f'{k} {v}' for k, v in cw.most_common()) + f". WH rows for the Apocalypse that Charles does not carry: {len(CHD['wh_only'])} of {sum(1 for r in W if r['nt'].startswith('REV'))}. Against Swete (the same Septuagint verse or its neighbour at the same Revelation verse): " + ', '.join(f'{k} {v}' for k, v in cv_.most_common()) + '.')
A('')
A('**Charles\'s sections against the Septuagint wording.** Main loci resolved in the seat:')
A('')
A('| section | Charles\'s judgement | rows | two or more shared words | one | none | median score |')
A('|---|---|---|---|---|---|---|')
import statistics as _S
for sec in ('§3', '§4', '§5', '§6'):
    xs = [r for r in CHR if r['section'] == sec and r.get('lxx') and 'cf' not in r['flags']]
    c_ = collections.Counter(st(r['status']) for r in xs)
    A(f"| {sec} | {xs[0]['base']} | {len(xs)} | {c_['verified']} ({round(100 * c_['verified'] / len(xs))}%) | {c_['one word']} | {c_['no shared word']} | {_S.median(r['score'] for r in xs):.1f} |")
A('')
A('The rows Charles judges influenced by ο\' (§4) reach two shared words more often than those he judges taken from the Hebrew directly (§3): 39 of 44 against 125 of 175, one-sided Fisher p ≈ 0.012. The difference in mean score is within chance (permutation, 20,000 shuffles, p ≈ 0.17). Two limits stand on this. Charles made his sort partly by comparing the same Greek, so agreement here is partly built in. And seven in ten of his "Hebrew directly" rows still share two Septuagint roots: translating the same Hebrew into Greek reaches for the same words. Shared roots alone do not separate a rendering made from the Greek from one made from the Hebrew; a test that does must look at the places where the Greek versions and the Hebrew part (Charles names them row by row: Is 60:14, where ο\' omits the clause the seer has; Ezek 47:12, where "the LXX has missed the sense"; Dan 7:13, μετά against ἐπί).')
A('')
A('**Charles\'s misprints, as read.** At 10:2 the words of Hos 11:10 (ὥσπερ λέων μυκᾶται) stand at 10:3; the row is joined to 10:3 on the page reading and the shared λεων. At 9:20 (§5) the page prints "9³⁰" and at 22:12 (§4) "21¹²"; both are entered at the verse whose words Charles quotes, with the printed number in the note. At 16:7 the superscript is blurred; Charles\'s own entry at 19:2, to which 16:7 points, prints Ps 18 (19)¹⁰.')
A('')
A('**Direction notes Charles makes in passing** (kept for the relations ledger, not acted on here): at 1:7 Matt 24:30 combines Zech 12:10 and Dan 7:13 as the seer does, so "our author was acquainted with Matt 24:30, or ... our author and Matt 24:30 drew here upon an independent source"; at 1:7 (§5 n. 1) Rev 1:7 and Mark 14:62 have μετά (עם, as θ\'), Matt 24:30, 26:64 ἐπί (ο\'); at 6:16 "Contrast Luke 23:30 which is drawn from ο\'"; at 22:12 Clement of Rome "is a mosaic of the ο\' of these three passages, but not so our author"; at 19:15 Is 11:4 and Ps 2:9 "have already been combined in Pss. Sol 17".')
A('')
A('| § | Revelation | parallels | Charles as printed | p. | Septuagint (Swete\'s seat) | status | shared words | against WH | in Swete |')
A('|---|---|---|---|---|---|---|---|---|---|')
for r in CHR:
    A(f"| {r['section']} | {r.get('rev_resolved', ', '.join(r['rev_verses']))} | {', '.join(r['rev_parallels'])} | {r['ot_printed']} | {r['page']} | {eng(r.get('lxx'))} | {chst(r)} | {' '.join(r.get('shared', [])[:5])} | {r.get('wh', '')} | {r['swete']} |")
A('')
A('## 6. Burton and Lightfoot: the text of the Galatians quotations')
A('')
gst = collections.Counter(st(r['status']) for r in GCR); gwh = collections.Counter(r.get('wh', 'not resolved') for r in GCR); gpr = collections.Counter((r.get('programme') or 'not resolved').split(' (')[0] for r in GCR)
A(f"{len(GCR)} rows (Burton {sum(1 for r in GCR if r['source'].startswith('Burton'))}, Lightfoot {sum(1 for r in GCR if r['source'].startswith('Lightfoot'))}) on the {len(GCD['pairs'])} quotation-loci. Checked against the Septuagint: " + ', '.join(f'{k} {v}' for k, v in gst.most_common()) + '. Against WH: ' + ', '.join(f'{k} {v}' for k, v in gwh.most_common()) + '. Against the programme\'s own rows at the same Galatians verse: ' + ', '.join(f'{k} {v}' for k, v in gpr.most_common()) + '.')
A('')
A('- **Ex 12:40 at Gal 3:17** is in no WH row. Both commentators set it out as Paul on the Septuagint against the Hebrew: the 430 years run from Abraham only in the Greek (and the Samaritan), which adds "and in the land of Canaan"; the Hebrew gives the whole term to Egypt. The programme\'s own Galatians generation carries it (`paul/ord.json`).')
A('- **Deut 21:23 at Gal 3:13** is missing from Swete\'s seat as cut, the defect already recorded at P21 of the Paul notebook; both commentators set out the Septuagint\'s κεκατηραμένος ὑπὸ θεοῦ, and Burton, on one of the readings he weighs, takes Paul\'s omission of ὑπὸ θεοῦ to carry forward a reference to the law.')
both_ = [p_ for p_ in GCD['pairs'] if 'no judgement' not in p_['burton'] and 'no judgement' not in p_['lightfoot'] and '—' not in (p_['burton'], p_['lightfoot'])]
A(f"- Both commentators judge the text at {len(both_)} of the {len(GCD['pairs'])} loci, and give the same judgement at {sum(1 for p_ in both_ if p_['agree'] == 'agree')} (Ex 12:40 at 3:17, Gen 21:10 at 4:30). The other differences are of degree (Septuagint adapted, or a free citation; the Septuagint, or its text uncertain). The one opposed judgement is Gen 12:3 / 18:18 at 3:8: Burton holds that Paul, following the Septuagint\'s passive, \"has probably missed the meaning of the Hebrew\"; Lightfoot that in both passages \"the Lxx agrees with the Hebrew\".")
A('- Septuagint against the Hebrew, in at least one commentator\'s judgement: 3:6 (Lightfoot), 3:8 (Burton), 3:10 (Lightfoot: πᾶς and πᾶσιν are not in the Hebrew but are in the Peshitta and the Samaritan), 3:17 (both), 4:27 (Burton: the Septuagint leaves the Hebrew\'s "singing" untranslated). That is five of the ten quotations, and in none does either commentator find Paul with the Hebrew against the Greek.')
A('')
A('| Galatians | Old Testament | Burton | Lightfoot |')
A('|---|---|---|---|')
for p_ in GCD['pairs']:
    A(f"| {p_['gal']} | {p_['ot']} | {p_['burton']} | {p_['lightfoot']} |")
A('')
A('| Galatians | commentator | pp. | Old Testament | Septuagint (Swete\'s seat) | status | shared words | judgement | the commentator\'s words | against WH | programme |')
A('|---|---|---|---|---|---|---|---|---|---|---|')
for r in GCR:
    A(f"| {r['gal']} | {r['source'].split()[0]} | {r['pages']} | {r['ot_printed']} | {eng(r.get('lxx'))} | {st(r['status'])} | {' '.join(r.get('shared', [])[:4])} | {r['judgement']} | {r['words']} | {r.get('wh', '')} | {r.get('programme', '')} |")
A('')
A('## 7. Swete 1900: the formal citations, the whole New Testament')
A('')
s0 = collections.Counter(st(r['status']) for r in S0R); s0w = collections.Counter(r.get('wh', 'not resolved') for r in S0R)
mk = S0D['wh_marks']; fm = sum(m['formal'] for m in mk)
A(f"{len(S0R)} rows, one for each New Testament place × Old Testament place Swete gives (a row of the Synoptic table naming Mt, Mc and Lc gives three). Checked against the Septuagint: " + ', '.join(f'{k} {v}' for k, v in s0.most_common()) + '. Against WH: ' + ', '.join(f'{k} {v}' for k, v in s0w.most_common()) + '.')
A('')
A(f"**WH\'s rows sorted by Swete\'s line.** Of the {len(mk)} WH rows outside the Apocalypse that resolve in the seat, {fm} fall on a formal citation in Swete\'s table and {len(mk) - fm} do not: on Swete\'s judgement those {len(mk) - fm} are allusions or reminiscences. In the Apocalypse none is formal, by everyone\'s account (Swete 1906: \"an entire absence of the formal quotations\"). By book:")
A('')
A('| book | WH rows | formal in Swete | allusion |')
A('|---|---|---|---|')
for code in ORDER:
    xs = [m for m in mk if m['nt'].split()[0] == code]
    if not xs: continue
    f_ = sum(m['formal'] for m in xs)
    A(f"| {NAMES[code]} | {len(xs)} | {f_} | {len(xs) - f_} |")
A('')
A('**What the seat check turns up.**')
A('- Formal citations with no Septuagint word in common, where the New Testament stands with the Hebrew or apart from the Greek: Matt 8:17 (Isa 53:4), John 19:37 (Zech 12:10, ἐξεκέντησαν, Theodotion\'s word and the Hebrew\'s sense, which Rev 1:7 shares; the Septuagint has κατωρχήσαντο), John 10:34 (Ps 81:6), Mark 12:32 (Deut 4:35), 2 Pet 2:22 (Prov 26:11).')
A('- Matt 5:21, 27 and Jas 2:11 (Exod 20:13–14) show no shared word because the seat\'s Exodus 20 follows Codex B\'s order of the commandments (adultery, theft, murder: 20:13–15) and its verses there are cut to a fragment each; not a finding about the citations.')
A('- Six rows WH do not carry: the second text of a combined citation (Luke 4:18 f. Isa 58:6, verified; Matt 19:5 f. Gen 1:27; Acts 3:25 Gen 12:3 beside 22:18; 1 Cor 2:9 Isa 65:17, Swete\'s own query) and two parallels Swete names in brackets (Rom 10:15 Nah 1:15; Rom 15:9 2 Regn 22:50), both verified.')
A('- Two loci are missing from the seat as cut: Deut 21:23 (Gal 3:13, known, P21) and Exod 25:40 (Heb 8:5), the second new.')
A('- At Eph 4:8 Swete prints "lxviii. 19", the Hebrew number in a table that otherwise numbers the Psalms as the Greek; the row is read as Greek 67:19.')
A('')
A('| New Testament | Swete as printed (NT) | Old Testament | p. | Septuagint (Swete\'s seat) | status | shared words | against WH |')
A('|---|---|---|---|---|---|---|---|')
for r in S0R:
    A(f"| {r.get('nt_resolved', r['nt'])} | {r['nt_printed']} | {r['ot_printed']} | {r['page']} | {eng(r.get('lxx'))} | {st(r['status'])} | {' '.join(r.get('shared', [])[:4])} | {r.get('wh', '')} |")
A('')
A('## 8. Our own reading: what the received lists missed')
A('')
oc = collections.Counter((r['nt'][:3], r['confidence']) for r in OUR)
A(f"{len(OUR)} rows, all passing the audit: Galatians {sum(1 for r in OUR if r['nt'].startswith('GAL'))} (certain {oc[('GAL','certain')]}, probable {oc[('GAL','probable')]}, possible {oc[('GAL','possible')]}), Revelation {sum(1 for r in OUR if r['nt'].startswith('REV'))} (certain {oc[('REV','certain')]}, probable {oc[('REV','probable')]}, possible {oc[('REV','possible')]}). By kind: " + ', '.join(f'{k} {v}' for k, v in collections.Counter(r['kind'] for r in OUR).most_common()) + f". Of the rows called verbal, {sum(1 for r in OUR if r['kind']=='verbal' and r['verbal_by_count'])} share two or more rare roots by count; the rest share their words in phrases of common vocabulary (Deut 6:4 at Gal 3:20, κύριος εἷς ἐστιν). {sum(1 for r in OUR if r['near_received'])} rows are given by a received list at a neighbouring verse; they are marked, not dropped.")
A('')
A('**How much the received lists missed.** The received lists join Galatians to 19 Septuagint chapters; our reading adds rows in 81 chapters they never join to Galatians. For Revelation the received lists hold 230 chapters; our reading adds 108. Galatians\' Septuagint is not the dozen quotations: it reaches into Maccabees (Ἰουδαϊσμός at 1:13–14, found only in 2 and 4 Maccabees; ζηλωτὴν τῶν νόμων, 2 Macc 4:2), Esther (ἰουδαΐζειν at 2:14, its one Septuagint place, Esth 8:17), Wisdom (the double sending of 4:4–6, Wis 9:10, 17), Sirach (the Abraham of 44:20–21 that Gal 3 argues against), Jeremiah\'s call (1:15–16, Jer 1:5) and Elijah at Horeb and Damascus (1:17, 3 Kgdms 19).')
A('')
A('**Strongest new uses, read side by side** (the certain rows; all are in the table):')
A('- Revelation: the seven golden lampstands from Zechariah\'s lampstand of seven lamps (1:12, Zech 4:2); Jezebel\'s πορνεῖαι from Jehu\'s words (2:20, 4 Kgdms 9:22); the prayers of the saints carried up, Raphael\'s office (5:8, Tob 12:15; and the seven angels before the glory, 8:2, Tob 12:15); the woman clothed with sun and moon from Joseph\'s dream (12:1, Gen 37:9); the eagle\'s wings of the exodus (12:14, Exod 19:4); the earth opening its mouth and swallowing (12:16, Num 16:30, 26:10, Deut 11:6); her seed (12:17, Gen 3:15); fire from heaven (13:13, 4 Kgdms 1:10, 3 Kgdms 18:38); the temple the priests cannot enter for the glory (15:8, 3 Kgdms 8:11, 2 Chr 5:14); king of kings and lord of lords together, Old Greek Daniel (19:16, Dan OG 4:34); the fountain of the water of life (21:6, Jer 2:13); the city\'s foundations as the high priest\'s breastplate, eight of twelve stones (21:19–20, Exod 28:17–20) and the twelve tribes\' names (21:12, Exod 28:21); Tobit\'s Jerusalem of gold and precious stone (21:18, Tob 13:16); the Lord God of the spirits (22:6, Num 27:16).')
A('- Galatians: the curses "written in the book" spliced into Deut 27:26 (3:10, Deut 29:20); "God is one" (3:20, Deut 6:4); "male and female" keeping Genesis\'s καί (3:28, Gen 1:27); the narrative of Hagar and Sarah Paul argues from without quoting (4:22–29, Gen 16:1, 16:15, 21:2, 21:9, 21:12).')
A('')
A('**The two texts\' shared fields, before and after.** Counted by chapter, without a test: the received lists give Galatians and Revelation 4 shared Septuagint chapters and no shared verse. With our reading they share 45 chapters (25 if the possible rows are set aside), and within those 45 they take the same verse 9 times. The partition COMP-02 could not test for want of fields now has fields to test on. That test is not run here; it needs its own seal, and it must face that this layer is our reading.')
A('')
A('**Seat defects the readers met** (recorded, not repaired): Wisdom is numbered one chapter ahead in places (the seat\'s 17:13 is Wis 16:13, 19:15–16 is Wis 18:15–16); Zeph 2:15 stands at Σοφονίας 3:1, 3 Kgdms 6:20 at 6:19, Exod 28:36–38 at 28:34; Lev 21:9\'s last clause is printed at 21:10; Isa 47:9 is cut short; Theodotion\'s Daniel 12 is partly missing; some books (Exodus, Leviticus, Numbers, 4 Kingdoms, Sirach) store their accents in a decomposed form, so text copied from the screen does not match the seat byte for byte.')
A('')
A('| text | verse | Septuagint (the seat) | kind | confidence | the NT words | the Septuagint words | shared rare roots | received nearby | note | reader |')
A('|---|---|---|---|---|---|---|---|---|---|---|')
key_ = lambda r: (r['nt'][:3], int(r['nt'].split(' ')[1].split(':')[0]), int(r['nt'].split(':')[1]))
for r in sorted(OUR, key=key_):
    cell = lambda x: str(x).replace('|', '/').replace('\n', ' ')
    A(f"| {r['nt'][:3]} | {r['nt'][4:]} | {cell(r['lxx'])} | {r['kind']} | {r['confidence']} | {cell(r['nt_words'])} | {cell(r['lxx_words'])} | {r.get('shared', '')} | {'; '.join(r['near_received'])} | {cell(r.get('note', ''))} | {r['reader'][7:-4]} |")
A('')
open(HERE / 'MAP-LXX-NT.md', 'w').write('\n'.join(L) + '\n')
print('written', len(L), 'lines;', dict(c), dict(cp))
