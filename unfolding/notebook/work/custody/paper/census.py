"""CENSUS-01 (custody 5.19ci) — every use of ἀποκαλύπτω / ἀποκάλυψις in the New Testament letters: construction, writing and
reading beside it, and what the standing account must do to exclude a citation reading.

Lee, 2026-12-10 10:14: "we start with a census of the citation, and every use and transform of writing and reading mediated
revelation etc in the epistles, esp paul, on the question is it a citation or not - it takes a lot of work to not admit the
citation reading, and the gosl is to show just how much work it takes."

EXTRACTED (MACULA Nestle 1904): every verse of the 21 letters holding a lemma in ἀποκαλυπ- / ἀποκαλυψ-; its Greek; the
preposition governing the noun where there is one; writing or reading lemmas (γραφή, γράφω, γράμμα, ἀναγινώσκω, ἐπιστολή,
βιβλίον, βίβλος, προγράφω, ἐπιστέλλω) in the verse or the two either side.
READ (Claude's reading, for Lee's review; marked as such in the output): the WORK an exclusion of the citation reading needs at
each locus, from a fixed list —
  W1 Acts imported: the locus read through Acts' narrated events, which Galatians and the letters do not narrate.
  W2 experience against text: "revelation" taken as an inner event, excluding a written or read revelation, with nothing in
     the locus requiring it.
  W3 chronology assumed: the book excluded as a referent because the letters are dated before it.
  W4 the genitive turned: Ἰησοῦ Χριστοῦ read as objective against the subjective genitive of Revelation's own incipit, or the
     incipit's exact wording read as coincidence.
  W5 the norm formula split: κατὰ ἀποκάλυψιν read otherwise than κατὰ τὰς γραφάς, the same construction of conformity to a text.
  W6 writing beside it set aside: writing, reading or a citation formula in the same sentence or the next held apart from the
     revelation it accompanies.
  W7 the configuration discounted: the opening sequence shared with Rev 1:1–6 read as coincidence.
  W8 a lost text preferred: an unknown written source posited where a known book would serve.
  W9 the genre discounted: an account in the apocalypse's own form read as a private report.
  NONE an event reading the locus itself supports (temporal ἐν, ἡμέρα, a future infinitive): no work, and no claim made.
Output census.json and CENSUS.md.
"""
import csv, collections, unicodedata, json, pathlib
n = lambda t: ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower()
MAC = '/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
V, L, T = collections.OrderedDict(), collections.OrderedDict(), collections.OrderedDict()
with open(MAC, encoding='utf-8') as fh:
    for r in csv.DictReader(fh, delimiter='\t'):
        k = r['ref'].split('!')[0]; V.setdefault(k, []).append(r['text'] + r.get('after', '')); L.setdefault(k, []).append(n(r['lemma'])); T.setdefault(k, []).append(n(r['text']))
keys = list(V)
LET = ['ROM', '1CO', '2CO', 'GAL', 'EPH', 'PHP', 'COL', '1TH', '2TH', '1TI', '2TI', 'TIT', 'PHM', 'HEB', 'JAS', '1PE', '2PE', '1JN', '2JN', '3JN', 'JUD']
WR = {'γραφη', 'γραφω', 'γραμμα', 'αναγινωσκω', 'επιστολη', 'βιβλιον', 'βιβλοσ', 'βιβλος', 'προγραφω', 'επιστελλω'}
PREP = {'δια', 'δι', 'κατα', 'κατ', 'εν', 'εισ', 'εις', 'απο', 'επι'}
WORK = {  # Claude's reading, for Lee's review
 'ROM 1:17': (['W6'], 'revelation "in it" bound to καθὼς γέγραπται in the same verse'),
 'ROM 1:18': (['W3'], "wrath revealed from heaven: the book's own matter (the day of wrath, the bowls)"),
 'ROM 2:5': (['NONE'], 'ἐν ἡμέρᾳ ὀργῆς: a day'),
 'ROM 8:18': (['NONE'], 'future glory to be revealed'),
 'ROM 8:19': (['NONE'], 'the revealing of the sons of God awaited'),
 'ROM 16:25': (['W5', 'W6'], 'κατὰ ἀποκάλυψιν, then made manifest διὰ γραφῶν προφητικῶν (16:26); Tertius ὁ γράψας τὴν ἐπιστολήν (16:22)'),
 '1CO 1:7': (['NONE'], 'awaited, as 1 Pet 1:7, 13'),
 '1CO 2:10': (['W6', 'W8'], 'follows καθὼς γέγραπται (2:9) quoting a text the Septuagint does not hold; the standing account posits a lost apocryphon'),
 '1CO 3:13': (['NONE'], 'the day revealed in fire'),
 '1CO 14:6': (['W2'], 'speaking ἐν ἀποκαλύψει beside knowledge, prophecy, teaching'),
 '1CO 14:26': (['W2'], 'brought to the assembly beside a psalm and a teaching'),
 '1CO 14:30': (['W2'], 'revealed to one seated, in the order of the assembly'),
 '2CO 12:1': (['W2', 'W9'], 'a dated ascent to the third heaven and Paradise, unspeakable words: the apocalypse form'),
 '2CO 12:7': (['W2', 'W9'], 'the surpassing revelations of the same account'),
 'GAL 1:12': (['W1', 'W2', 'W3', 'W4', 'W7'], "δι' ἀποκαλύψεως Ἰησοῦ Χριστοῦ: Revelation's incipit in the case its preposition requires, against human reception and teaching"),
 'GAL 1:16': (['W1', 'W2'], 'to reveal the Son "in me", so that I might proclaim him: no vision narrated'),
 'GAL 2:2': (['W1', 'W5'], 'ἀνέβην κατὰ ἀποκάλυψιν: the construction of κατὰ τὰς γραφάς'),
 'GAL 3:23': (['NONE'], 'faith to be revealed, after ἡ γραφή shut all under sin (3:22); kept as an event reading'),
 'EPH 1:17': (['W2'], 'a spirit of wisdom and revelation in knowledge of him'),
 'EPH 3:3': (['W5', 'W6'], 'κατὰ ἀποκάλυψιν the mystery made known, καθὼς προέγραψα, πρὸς ὃ … ἀναγινώσκοντες νοῆσαι (3:4)'),
 'EPH 3:5': (['W6'], 'revealed now to apostles and prophets, in the sentence that began with writing and reading'),
 'PHP 3:15': (['NONE'], 'God will reveal this too'),
 '2TH 1:7': (['W3'], "the Lord revealed from heaven with the angels of his power in flaming fire: the book's scene"),
 '2TH 2:3': (['W3', 'W6'], 'the man of lawlessness revealed, after a letter "as if from us" (2:2)'),
 '2TH 2:6': (['W3'], 'revealed in his time'),
 '2TH 2:8': (['W3'], 'the lawless one slain by the breath of the Lord\'s mouth: the rider\'s weapon'),
 '1PE 1:5': (['NONE'], 'salvation ready to be revealed in the last time'),
 '1PE 1:7': (['W4'], 'ἐν ἀποκαλύψει Ἰησοῦ Χριστοῦ: the incipit, anarthrous'),
 '1PE 1:12': (['W6'], 'revealed to the prophets who searched (1:10–11)'),
 '1PE 1:13': (['W4'], 'grace brought to you ἐν ἀποκαλύψει Ἰησοῦ Χριστοῦ: the incipit, anarthrous'),
 '1PE 4:13': (['NONE'], 'the revealing of his glory'),
 '1PE 5:1': (['NONE'], 'the glory about to be revealed'),
}
rows = []
for i, k in enumerate(keys):
    if k.split()[0] in LET and any(l.startswith('αποκαλυπ') or l.startswith('αποκαλυψ') for l in L[k]):
        prep = None
        for j, (tx, lm) in enumerate(zip(T[k], L[k])):
            if lm.startswith('αποκαλυψ') and j > 0 and T[k][j - 1].replace('’', '') in PREP: prep = T[k][j - 1].replace('’', '')
        near = [keys[j] for j in range(max(0, i - 2), min(len(keys), i + 3)) if keys[j].split()[0] == k.split()[0] and set(L[keys[j]]) & WR]
        w, note = WORK.get(k, (['UNREAD'], ''))
        rows.append(dict(ref=k, greek=''.join(V[k]).strip(), preposition=prep, writing_near=near, work=w, note=note))
P = pathlib.Path(__file__).parent
json.dump(dict(design=__doc__.split('\n')[0], rows=rows), open(P / 'census.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
c = collections.Counter(x for r in rows for x in r['work'])
md = ['# CENSUS-01 — revelation in the letters', '', 'Custody notebook §5.19ci. Built by `census.py` from MACULA (Nestle 1904). The WORK column is Claude\'s reading, for Lee\'s review: what an exclusion of the citation reading needs at each locus (codes in `census.py`).', '',
      f'**{len(rows)} loci** in {len({r["ref"].split()[0] for r in rows})} letters. Loci needing no work (an event reading the locus supports): {sum(1 for r in rows if r["work"] == ["NONE"])}. Loci needing work: {sum(1 for r in rows if r["work"] != ["NONE"])}, with {sum(len(r["work"]) for r in rows if r["work"] != ["NONE"])} units of work.', '',
      'Work by kind: ' + '; '.join(f'{k} {v}' for k, v in sorted(c.items())) + '.', '',
      '| Locus | Greek | Prep. | Writing within two verses | Work to exclude citation | Note |', '|---|---|---|---|---|---|']
for r in rows: md.append(f"| {r['ref']} | {r['greek']} | {r['preposition'] or ''} | {', '.join(r['writing_near'])} | {' '.join(r['work'])} | {r['note']} |")
open(P / 'CENSUS.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
print(len(rows), dict(c))
