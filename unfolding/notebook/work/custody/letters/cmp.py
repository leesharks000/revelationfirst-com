"""CMP-01 (custody 5.19cg) — around each rare item shared by two texts, is one side's context a compression of the other's?

Lee, 2026-12-10 10:00: "lets do so" (on 5.19cf: test Lee's own criterion, that Revelation visibly compresses its sources, at the
shared rare items), preparing "On Whether the Standing Account of the Development of the New Testament Epistolary Genre Makes
Sense".

MEASURE. For an item (an adjacent content-lemma pair, HUB-01's definition and sets, hub.py unchanged) shared by texts X and Y:
take the window of eleven verses centred on the item's first occurrence in each text (content lemmas, in order). S = the content
lemmas both windows hold, the item's own two removed (at least three, or the item is skipped). In each text, the DISPERSION is
the mean distance from the item to the nearest occurrence of each lemma of S, over the window's length. A text that compresses
the other gathers the shared matter closer to the item: smaller dispersion.
SETS (HUB-01's): B Septuagint → Revelation; C Septuagint → one letter; A Revelation with one or two letters (Septuagint-free).
For B and C the Septuagint side is each Septuagint book holding the item, averaged.
CALIBRATION, sealed rule. The instrument must first see what is known: Revelation compressing its Septuagint sources. Required:
mean(dispersion Revelation − dispersion Septuagint) over B < 0 at p < 0.05 (sign-flip, 10,000, seed 56). If not, no reading.
C is reported to show how the letters treat what they take (sign s_C, with its p).
READING, fixed now (only if the calibration holds). For A, d = dispersion Revelation − dispersion letter.
  d < 0 at p < 0.05: Revelation compresses the letter's matter, as it compresses the Septuagint's — letter-first in shape.
  d > 0 at p < 0.05: the letter is the more compressed side; Revelation does not behave toward the letter as it behaves toward
  its sources — Revelation-first in shape; stronger if C shows the letters compressing what they take (s_C < 0, p < 0.05).
  otherwise: no direction from this measure.
Per-letter means reported, not tested. Output cmp-results.json. Breaches recorded, never fatal.
"""
import json, hashlib, pathlib, collections
import numpy as np
H = pathlib.Path(__file__).resolve().parent
src = open(H / 'hub.py', encoding='utf-8').read(); g = {'__file__': str(H / 'hub.py'), '__name__': 'hub_defs'}
exec(compile(src[:src.index("dB = [x['rev']")], str(H / 'hub.py'), 'exec'), g)   # hub.py's corpus, items and sets, unchanged
books, A, B, Cc, pairs, LETTERS = g['books'], g['A'], g['B'], g['Cc'], g['pairs'], g['LETTERS']
rng = np.random.default_rng(56)
res = {'design_sha256': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'breaches': []}
def window(bk, p, half=5):
    vs = books[bk]
    i = next((k for k, ls in enumerate(vs) if p in pairs(ls)), None)
    if i is None: return None
    lo, hi = max(0, i - half), min(len(vs), i + half + 1); seq = []; pos = None
    for k in range(lo, hi):
        if k == i:
            ls = vs[k]; j = next(j for j in range(len(ls) - 1) if tuple(sorted((ls[j], ls[j + 1]))) == p); pos = len(seq) + j
        seq += vs[k]
    return seq, pos
def disp(win, S):
    seq, pos = win; L = max(1, len(seq))
    return float(np.mean([min(abs(q - pos) for q, w in enumerate(seq) if w == s) / L for s in S]))
def pair_d(p, bx, bys):
    wx = window(bx, p)
    if wx is None: return None
    ds = []
    for by in bys:
        wy = window(by, p)
        if wy is None: continue
        S = (set(wx[0]) & set(wy[0])) - set(p)
        if len(S) < 3: continue
        ds.append((disp(wx, S), disp(wy, S)))
    if not ds: return None
    return float(np.mean([a for a, _ in ds])), float(np.mean([b for _, b in ds]))
def signflip(d, n=10000):
    d = np.array(d); obs = d.mean(); k = sum(abs((d * rng.choice([-1, 1], len(d))).mean()) >= abs(obs) for _ in range(n)); return round(float(obs), 4), round((k + 1) / (n + 1), 4)
dB, dC, dA, items = [], [], [], []
for x in B:
    r = pair_d(x['pair'], 'REV', x['lxx'])
    if r: dB.append(r[0] - r[1])
for x in Cc:
    r = pair_d(x['pair'], x['letter'], x['lxx'])
    if r: dC.append(r[0] - r[1])
for x in A:
    r = pair_d(x['pair'], 'REV', [x['letter']])
    if r: dA.append(r[0] - r[1]); items.append(dict(pair=list(x['pair']), letter=x['letter'], disp_rev=round(r[0], 4), disp_letter=round(r[1], 4)))
mB, pB = signflip(dB); mC, pC = signflip(dC); mA, pA = signflip(dA)
ok = bool(mB < 0 and pB < 0.05)
res['calibration'] = dict(LXX_to_REV=dict(n=len(dB), mean_rev_minus_lxx=mB, p=pB, sees_rev_compression=ok), LXX_to_LETTER=dict(n=len(dC), mean_letter_minus_lxx=mC, p=pC))
if not ok: reading = 'no reading: the instrument does not see Revelation compressing its Septuagint sources'
elif mA < 0 and pA < 0.05: reading = 'Revelation compresses the letter\'s matter, as it compresses the Septuagint: letter-first in shape'
elif mA > 0 and pA < 0.05: reading = 'the letter is the more compressed side: Revelation-first in shape' + (' (the letters compress what they take, C)' if (mC < 0 and pC < 0.05) else '')
else: reading = 'no direction from this measure'
res['A'] = dict(n=len(dA), mean_rev_minus_letter=mA, p=pA, reading=reading)
per = collections.defaultdict(list)
for it in items: per[it['letter']].append(it['disp_rev'] - it['disp_letter'])
res['per_letter'] = {L: dict(n=len(v), mean=round(float(np.mean(v)), 4)) for L, v in sorted(per.items(), key=lambda kv: -len(kv[1]))}
res['A_items'] = items
json.dump(res, open(H / 'cmp-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(json.dumps({k: v for k, v in res.items() if k != 'A_items'}, ensure_ascii=False, indent=1))
