"""PAUL x SEVEN, the candidate grid (custody 5.19bl). Lee, 2026-12-09 18:24: "look for material from all seven of revelation in
each of pauls and see how its treated / developed/ drawn on differently". For every Pauline unit and every church letter, the
strongest links by links2 v0.3 (all kinds; coverage as declared there), each with its witness. Candidates for the reading;
the reading decides. Top 4 per cell, each Paul verse and each Revelation verse used once in a cell."""
import sys, pathlib, json
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H.parents[1] / 'instrument'))
import links2 as L
key = lambda cv: tuple(map(int, cv.split(':')))
CH = {'Ephesus': ('2:1', '2:7'), 'Smyrna': ('2:8', '2:11'), 'Pergamum': ('2:12', '2:17'), 'Thyatira': ('2:18', '2:29'),
      'Sardis': ('3:1', '3:6'), 'Philadelphia': ('3:7', '3:13'), 'Laodicea': ('3:14', '3:22')}
U = {'Corinth': ['1CO', '2CO'], 'Ephesus': ['EPH'], 'Philippi': ['PHP'], 'Colossae': ['COL'], 'Galatia': ['GAL'], 'Thessalonica': ['1TH', '2TH'], 'Rome': ['ROM']}
text = L.items.text(set(b for bs in U.values() for b in bs) | {'REV'})
out = {}
for u, bks in U.items():
    rows = [L.ix[k] for k in L.NT if k[0] in bks]
    for c, (lo, hi) in CH.items():
        cols = [L.jx[k] for k in L.RV if key(lo) <= key(k[1]) <= key(hi)]
        cells = sorted(((float(L.S[i, j]), i, j) for i in rows for j in cols), reverse=True)
        used_i, used_j, pick = set(), set(), []
        for s, i, j in cells:
            if i in used_i or j in used_j: continue
            x, y = L.NT[i], L.RV[j]; wv = L.witness(x, y)
            pick.append({'paul': f'{x[0]} {x[1]}', 'rev': y[1], 'score': round(s / L.scale, 2),
                         'kinds': sorted(L.contributions(x, y)['direct']),
                         'shared': sorted({w_['item'] for w_ in wv.get('LEMMA', [])}),
                         'frames': [(f['transform'], f['changed']) for f in wv.get('FRAME', [])],
                         'recip': wv.get('RECIP'), 'opp': [o['roots'] for o in wv.get('OPP', [])],
                         'paul_text': text.get(x, ''), 'rev_text': text.get(y, '')})
            used_i.add(i); used_j.add(j)
            if len(pick) == 4: break
        out[f'{u}|{c}'] = pick
json.dump({'version': L.VERSION, 'cells': out}, open(H / 'grid.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('cells', len(out))
