"""OWN-PART-01 (custody 5.19cc; queue 55) — where the Septuagint carries the seven's own part, outside its documents.

Lee, 2026-12-10 09:33: "yup. lets check" (on queue 55, LETTERS-03, 5.19cb).
LETTERS-03 found four slots of the seven that no Septuagint document carries: the speaker's "I know", the call to repent, the
hearing formula, the promise to the one who conquers. This is a locator, not a test: it slides a seven-verse window through
every Septuagint book (the seated ledger/frames/lxx-clean.json) and counts which of the seven's slots fall inside, to find the
passages that carry them together. Nothing is concluded from counts; the passages found are read.

SLOTS (surface, accents off): TADE (τάδε λέγει, οὕτως εἶπεν, λέγει κύριος); KNOW (οἶδα, ἔγνων, ἐπίσταμαι, ἐτάζων καρδίας /
νεφρούς); WORKS (ἔργα); REPENT (μετανο-, ἐπιστρέψατε, ἐπιστράφητε, ἀποστρέψατε); HEAR (ἀκούσατε, ἀκουσάτω, ἀκουέτω,
ὁ ἀκούων, ὦτα); CONQUER (νικ-); PROMISE (δώσω); THREAT (ἔρχομαι, ἥξω, κινήσω, πολεμ-, ἀποκτεν-, παταξ-, ἐκτρίψ-).
The OWN score counts the four own slots present (KNOW, REPENT, HEAR, CONQUER); FULL counts all eight. Windows are ranked by
OWN, then FULL; overlapping windows in the same book are merged to the best. Output own-part.json and the top windows.
"""
import json, re, unicodedata, pathlib
H = pathlib.Path(__file__).resolve().parent; W = H.parents[1]
LXX = json.load(open(W / 'ledger/frames/lxx-clean.json', encoding='utf-8'))
n = lambda t: ' '.join(re.sub(r'[^\w\s]', ' ', ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).lower().replace('ς', 'σ').replace('’', ' ')).split())
S = {'TADE': r'\bταδε λεγει\b|\bουτωσ ειπεν\b|\bλεγει κυριοσ\b', 'KNOW': r'\bοιδα\b|\bεγνων\b|\bεπισταμαι\b|\bεταζων καρδιασ|\bεταζων νεφρουσ',
     'WORKS': r'\bεργα\b', 'REPENT': r'\bμετανο|\bεπιστρεψατε\b|\bεπιστραφητε\b|\bαποστρεψατε\b',
     'HEAR': r'\bακουσατε\b|\bακουσατω\b|\bακουετω\b|\bο ακουων\b|\bωτα\b', 'CONQUER': r'\bνικ', 'PROMISE': r'\bδωσω\b',
     'THREAT': r'\bερχομαι\b|\bηξω\b|\bκινησω\b|\bπολεμ|\bαποκτεν|\bπαταξ|\bεκτριψ'}
OWN = ['KNOW', 'REPENT', 'HEAR', 'CONQUER']; WIN = 7
hits = []
for bk, vs in LXX.items():
    vs = [(r, n(t)) for r, t in vs]
    for i in range(0, max(1, len(vs) - WIN + 1)):
        seg = ' '.join(t for _, t in vs[i:i + WIN]); present = [k for k, p in S.items() if re.search(p, seg)]
        own = sum(k in present for k in OWN)
        if own >= 2: hits.append(dict(book=bk, start=vs[i][0], end=vs[min(i + WIN, len(vs)) - 1][0], i=i, own=own, full=len(present), slots=present))
hits.sort(key=lambda h: (-h['own'], -h['full']))
kept = []
for h in hits:
    if any(k['book'] == h['book'] and abs(k['i'] - h['i']) < WIN for k in kept): continue
    kept.append(h)
json.dump(dict(design=__doc__.split('\n')[0], window=WIN, windows=kept), open(H / 'own-part.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(hits), 'windows with two or more own slots;', len(kept), 'after merging')
for h in kept[:30]: print(h['own'], h['full'], h['book'], h['start'], '–', h['end'], h['slots'])
