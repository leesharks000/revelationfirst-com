"""LETTERS-01 (custody 5.19bx) — the letters internal to the Septuagint's books, read for form, against Revelation's letters.

Lee, 2026-12-10 08:57: "and then lets look more carefully at epistled internal to septuagint books and revelation, maybe i am
not understanding how revelation itself is adapting the genre".

INVENTORY. Every letter, edict or written dispatch quoted inside a Septuagint book, located by its markers in the seated
cleaned text (ledger/frames/lxx-clean.json: ἐπιστολή, ἀντίγραφον, χαίρειν, ἔρρωσθε, τάδε λέγει / τάδε γράφει, ἐν γραφῇ,
ἔγραψεν βιβλίον) and bounded by reading. Four kinds, by how the document opens:
  PROPHETIC  a written oracle: the prophet's document carries τάδε λέγει κύριος / οὕτως εἶπεν κύριος.
  EDICT      a king's word sent by messenger or proclamation under τάδε λέγει + the king's titles.
  HELLENIC   the Hellenistic letter: A to B χαίρειν, closing ἔρρωσθε; often introduced as ἀντίγραφον, a copy.
  DISPATCH   a sealed or carried document reported in the narrative (Jezebel's in Ahab's name, Jehu's, Hezekiah's).
FEATURES, counted on the normalized text (accents off): the opening formula; χαρις / ειρηνη / πληθυνθ (greeting); σφραγ (seal);
οιδα; ιδου; repentance (μετανο, επιστρεψ); threat (παταξ, αποκτεν, πολεμ, ολεθρ); promise (δωσω); hearing (ακου); the messenger
formula followed by a participle or title (τάδε λέγει ὁ + participle / adjective). The same counts for Revelation's seven
letters (E-L1..7) and for Revelation's own frame (1:1–8; 22:6–21).
Output letters.json and the table printed. Reading is done in LXX-LETTERS.md; this script only locates and counts.
"""
import json, re, unicodedata, pathlib
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
LXX = json.load(open(W / 'ledger/frames/lxx-clean.json', encoding='utf-8'))
n = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower().replace('ς', 'σ')
INV = [  # (id, kind, book, first, last, description)
    ('P1', 'PROPHETIC', 'Παραλειπομένων_Βʹ', '21:12', '21:15', 'Elijah to Jehoram, "in writing"'),
    ('P2', 'PROPHETIC', 'Ἱερεμίας', '36:1', '36:23', 'Jeremiah to the exiles (MT 29)'),
    ('P3', 'PROPHETIC', 'Ἱερεμίας', '36:24', '36:32', 'Jeremiah against Samaias and his letters'),
    ('P4', 'PROPHETIC', 'Ἐπιστολὴ_Ἰερεμίου', '?:1', '?:72', 'Epistle of Jeremiah'),
    ('P5', 'PROPHETIC', 'Βαρούχ', '1:1', '1:14', "Baruch's book sent to Jerusalem"),
    ('D1', 'DISPATCH', 'Παραλειπομένων_Βʹ', '30:6', '30:9', "Hezekiah's letters, city to city: return"),
    ('E1', 'EDICT', 'Παραλειπομένων_Βʹ', '36:23', '36:23', 'Cyrus (Chronicles)'),
    ('E2', 'EDICT', 'Ἔσδρας_Αʹ', '2:3', '2:7', 'Cyrus (1 Esdras)'),
    ('E3', 'EDICT', 'Ἔσδρας_Βʹ', '1:2', '1:4', 'Cyrus (2 Esdras)'),
    ('E4', 'EDICT', 'Βασιλειῶν_Δʹ', '18:19', '18:35', 'the great king of Assyria by Rabshakeh'),
    ('E5', 'EDICT', 'Βασιλειῶν_Δʹ', '19:9', '19:14', "Sennacherib's letter, spread before the Lord"),
    ('E6', 'EDICT', 'Ἰουδίθ', '2:5', '2:13', "Nebuchadnezzar's commission"),
    ('D2', 'DISPATCH', 'Βασιλειῶν_Γʹ', '20:8', '20:10', "Jezebel's letters in Ahab's name, sealed with his seal"),
    ('D3', 'DISPATCH', 'Βασιλειῶν_Δʹ', '10:1', '10:7', "Jehu's letters to Samaria"),
    ('D4', 'DISPATCH', 'Βασιλειῶν_Δʹ', '5:5', '5:7', "the king of Syria's letter for Naaman"),
    ('H1', 'HELLENIC', 'Ἔσδρας_Αʹ', '2:16', '2:20', 'to Artaxerxes against Jerusalem'),
    ('H2', 'HELLENIC', 'Ἔσδρας_Αʹ', '2:21', '2:24', "Artaxerxes' reply"),
    ('H3', 'HELLENIC', 'Ἔσδρας_Αʹ', '6:7', '6:21', 'Sisinnes to Darius'),
    ('H4', 'HELLENIC', 'Ἔσδρας_Αʹ', '6:23', '6:33', "Cyrus' memorandum and Darius' decree"),
    ('H5', 'HELLENIC', 'Ἔσδρας_Αʹ', '8:9', '8:24', 'Artaxerxes to Ezra'),
    ('H6', 'HELLENIC', 'Ἐσθήρ', '3:1a', '3:7a', "Addition B: the king's decree against the Jews"),
    ('H7', 'HELLENIC', 'Ἐσθήρ', '8:1a', '8:24a', 'Addition E: the counter-decree'),
    ('H8', 'HELLENIC', 'Δανιήλ_(translatio_Graeca)', '4:34b', '4:34c', "Nebuchadnezzar's encyclical (Old Greek)"),
    ('H9', 'HELLENIC', 'Δανιήλ_(Theodotionis_versio)', '3:98', '3:100', "Nebuchadnezzar's encyclical (Theodotion)"),
    ('M1', 'HELLENIC', 'Μακκαβαίων_Αʹ', '5:10', '5:13', 'from Gilead'),
    ('M2', 'HELLENIC', 'Μακκαβαίων_Αʹ', '8:23', '8:32', 'the Roman treaty'),
    ('M3', 'HELLENIC', 'Μακκαβαίων_Αʹ', '10:18', '10:20', 'Alexander to Jonathan'),
    ('M4', 'HELLENIC', 'Μακκαβαίων_Αʹ', '10:25', '10:45', 'Demetrius to the nation'),
    ('M5', 'HELLENIC', 'Μακκαβαίων_Αʹ', '11:30', '11:37', 'Demetrius to Jonathan'),
    ('M6', 'HELLENIC', 'Μακκαβαίων_Αʹ', '12:6', '12:18', 'Jonathan to the Spartans'),
    ('M7', 'HELLENIC', 'Μακκαβαίων_Αʹ', '12:20', '12:23', 'Arius to Onias'),
    ('M8', 'HELLENIC', 'Μακκαβαίων_Αʹ', '13:36', '13:40', 'Demetrius to Simon'),
    ('M9', 'HELLENIC', 'Μακκαβαίων_Αʹ', '14:20', '14:23', 'the Spartans to Simon'),
    ('M10', 'HELLENIC', 'Μακκαβαίων_Αʹ', '15:2', '15:9', 'Antiochus to Simon'),
    ('M11', 'HELLENIC', 'Μακκαβαίων_Αʹ', '15:16', '15:21', 'Lucius to Ptolemy'),
    ('M12', 'HELLENIC', 'Μακκαβαίων_Βʹ', '1:1', '1:9', 'to the Jews in Egypt (I)'),
    ('M13', 'HELLENIC', 'Μακκαβαίων_Βʹ', '1:10', '2:18', 'to the Jews in Egypt (II)'),
    ('M14', 'HELLENIC', 'Μακκαβαίων_Βʹ', '9:19', '9:27', 'Antiochus dying, to the Jews'),
    ('M15', 'HELLENIC', 'Μακκαβαίων_Βʹ', '11:16', '11:21', 'Lysias to the Jews'),
    ('M16', 'HELLENIC', 'Μακκαβαίων_Βʹ', '11:22', '11:26', 'the king to Lysias'),
    ('M17', 'HELLENIC', 'Μακκαβαίων_Βʹ', '11:27', '11:33', 'the king to the senate'),
    ('M18', 'HELLENIC', 'Μακκαβαίων_Βʹ', '11:34', '11:38', 'the Romans to the Jews'),
    ('M19', 'HELLENIC', 'Μακκαβαίων_Γʹ', '3:12', '3:29', 'Ptolemy against the Jews'),
    ('M20', 'HELLENIC', 'Μακκαβαίων_Γʹ', '7:1', '7:9', "Ptolemy's reversal"),
]
FEAT = {'chairein': r'\bχαιρειν\b', 'errosthe': r'\bερρωσ', 'antigraphon': r'\bαντιγραφ', 'charis': r'\bχαρι[στ]', 'eirene': r'\bειρην',
        'plethyntheie': r'\bπληθυνθ', 'seal': r'σφραγ', 'oida': r'\bοιδα', 'idou': r'\bιδου\b', 'repent': r'\bμετανο|\bεπιστρεψ',
        'threat': r'παταξ|αποκτεν|πολεμ|ολεθρ', 'promise': r'\bδωσω\b', 'hear': r'\bακου', 'tade': r'\bταδε (λεγει|γραφει)|\bουτωσ ειπεν'}
TITLED = r'\bταδε λεγει (ο|η) [^\s,·.]+(ων|ουσ|ασ|μενοσ|θεισ|ων,)?'
def span(book, a, b):
    keys = [r for r, _ in LXX[book]]; i, j = keys.index(a), keys.index(b)
    return [(r, t) for r, t in LXX[book][i:j + 1]]
def feats(text, opening):
    t, o = n(text), n(opening)
    f = {k: len(re.findall(p, t)) for k, p in FEAT.items()}
    f['opens'] = ('tade' if re.search(FEAT['tade'], o) else 'chairein' if 'χαιρειν' in o else 'greeting' if re.search(r'ειρην|χαρι', o) else 'narrative')
    f['tade_titled'] = len(re.findall(r'\bταδε λεγει (ο|η) ', t))
    return f
out = {'design': __doc__.split('\n')[0], 'letters': [], 'revelation': []}
for lid, kind, bk, a, b, desc in INV:
    try:
        s = span(bk, a, b); text = ' '.join(t for _, t in s)
        out['letters'].append(dict(id=lid, kind=kind, book=bk, range=f'{a}–{b}', verses=len(s), words=len(text.split()), what=desc,
                                   opening=s[0][1][:220], features=feats(text, ' '.join(t for _, t in s[:2]))))
    except Exception as e:
        out['letters'].append(dict(id=lid, kind=kind, book=bk, range=f'{a}–{b}', what=desc, error=f'{type(e).__name__}: {e}'))
PK = H.parent / 'blind' / 'packets'
CH = ['Ephesus', 'Smyrna', 'Pergamum', 'Thyatira', 'Sardis', 'Philadelphia', 'Laodicea']
rows = [l.rstrip('\n').split('\t') for l in open(PK / 'REV-store.txt', encoding='utf-8') if '\t' in l]
rv = {r: t for r, t in rows}
def rspan(a, b):
    keys = [r for r, _ in rows]; return ' '.join(t for _, t in rows[keys.index(a):keys.index(b) + 1])
for i, c in enumerate(CH, 1):
    text = ' '.join(l.rstrip('\n').split('\t')[1] for l in open(PK / f'E-L{i}.txt', encoding='utf-8') if '\t' in l)
    out['revelation'].append(dict(id=f'R{i}', what=f'to {c}', words=len(text.split()), features=feats(text, text[:200])))
for rid, a, b, desc in [('RF1', 'REV 1:1', 'REV 1:8', 'prologue and prescript'), ('RF2', 'REV 22:6', 'REV 22:21', 'epilogue and benediction')]:
    text = rspan(a, b); out['revelation'].append(dict(id=rid, what=desc, words=len(text.split()), features=feats(text, rspan('REV 1:4', 'REV 1:5'))))
json.dump(out, open(H / 'letters.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
cols = ['opens', 'tade', 'tade_titled', 'chairein', 'errosthe', 'antigraphon', 'charis', 'eirene', 'plethyntheie', 'seal', 'oida', 'idou', 'repent', 'threat', 'promise', 'hear']
print('id   kind       words ' + ' '.join(c[:6] for c in cols))
for L in out['letters'] + out['revelation']:
    if 'error' in L: print(L['id'], 'ERROR', L['error']); continue
    f = L['features']; print(f"{L['id']:4} {L.get('kind', 'REV'):10} {L['words']:5} " + ' '.join(f'{str(f[c])[:6]:>6}' for c in cols))
