"""REL-CAL-01 (custody 5.19bh): calibration of the relation layer (relations.py) on transforms the work has already read,
and on PHR-SEV-01's tests inside Revelation. Written and committed BEFORE the run; the commit is the seal.
Lee, 2026-12-09 17:39: "it must also cover reversals and other transforms. weve already covered this - blessing to cursing,
if the relations hold, is way stronger than exact matches withoit the relations".

VARIANTS (relations.score kinds): V0 ROOT pairs, identity only ('PAIR','NOOPP'); V1 + OPPOSE in pairs ('PAIR',);
V2 + FRAME relations: SAME, NEGATE, EXCHANGE, OPPOSE ('PAIR','FRAME'); V3 + FIELD inside a held pair ('PAIR','FRAME','FIELD').

TEST T, the transforms already read (each a NT verse and its Revelation place, from the work's own records, before this run):
  the Unfolding Map 2A.3 (John's undoings of Revelation's judgments): John 3:29, 5:35 -> 18:23; 11:41 -> 18:21; 6:53 -> 19:18;
    7:34 -> 9:6; 2:9 -> 16:3-4; 11:43 -> 16:17; 6:35 -> 7:16.
  the Unfolding Map 2A.5 and 2J (Luke and Matthew: doer reversed, negative set or removed, opposite act, voice turned):
    Luke 13:16 -> 20:2-3; 8:31 -> 20:3; 19:17 -> 17:12; 22:69 -> 14:14; 22:36 -> 13:17; 10:19 -> 9:3-5; Matt 28:2 -> 20:3; 22:6 -> 19:21.
  custody 5.19be (1 Thessalonians, the INVERT and TURN rows): 1:8 -> 3:17; 1:9 -> 9:20; 4:3 -> 2:21; 4:12 -> 16:15; 5:2 -> 3:3;
    5:4 -> 3:3; 5:15 -> 18:6.
  For each: the rank of its best listed Revelation verse among all 405 (ties against). Reported per variant: hits in the top 10,
  hits in the top 3, median rank.
TEST C, PHR-SEV-01's calibration inside Revelation, unchanged (PT, PP, PD, PS and their thresholds), per variant.
DECISION, fixed now: among the variants that pass C, the floor takes the one with the most T hits in the top 10 (ties: more in
the top 3, then the lower median). If V2 or V3 is not ahead of V0 on T, that is recorded: the transforms as built do not yet add,
and the floor's relation layer stays at the best variant that does."""
import sys, json, hashlib, pathlib, statistics, collections
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H)); import relations as R
key = lambda cv: tuple(map(int, cv.split(':')))
REV = sorted([k[1] for k in R._items if k[0] == 'REV'], key=key)
V = {'V0': ('PAIR', 'NOOPP'), 'V1': ('PAIR',), 'V2': ('PAIR', 'FRAME'), 'V3': ('PAIR', 'FRAME', 'FIELD')}
def span(a, b): return [cv for cv in REV if key(a) <= key(cv) <= key(b)]
T = [('JHN', '3:29', ['18:23']), ('JHN', '5:35', ['18:23']), ('JHN', '11:41', ['18:21']), ('JHN', '6:53', ['19:18']), ('JHN', '7:34', ['9:6']),
     ('JHN', '2:9', ['16:3', '16:4']), ('JHN', '11:43', ['16:17']), ('JHN', '6:35', ['7:16']),
     ('LUK', '13:16', ['20:2', '20:3']), ('LUK', '8:31', ['20:3']), ('LUK', '19:17', ['17:12']), ('LUK', '22:69', ['14:14']), ('LUK', '22:36', ['13:17']),
     ('LUK', '10:19', span('9:3', '9:5')), ('MAT', '28:2', ['20:3']), ('MAT', '22:6', ['19:21']),
     ('1TH', '1:8', ['3:17']), ('1TH', '1:9', ['9:20']), ('1TH', '4:3', ['2:21']), ('1TH', '4:12', ['16:15']), ('1TH', '5:2', ['3:3']),
     ('1TH', '5:4', ['3:3']), ('1TH', '5:15', ['18:6'])]
def rank(q, targets, kinds, cands):
    s = {cv: R.score(q, ('REV', cv), kinds)[0] for cv in cands}
    return min(sum(1 for o in cands if s[o] >= s[t]) if s[t] > 0 else len(cands) for t in targets)
OUTT = {}
for v, kinds in V.items():
    r = {f'{b} {cv}': rank((b, cv), tg, kinds, REV) for b, cv, tg in T}
    OUTT[v] = {'ranks': r, 'top10': sum(x <= 10 for x in r.values()), 'top3': sum(x <= 3 for x in r.values()), 'median': statistics.median(r.values())}
    print('T', v, OUTT[v]['top10'], 'in top 10;', OUTT[v]['top3'], 'in top 3; median', OUTT[v]['median'])
names = ["Ephesus", "Smyrna", "Pergamum", "Thyatira", "Sardis", "Philadelphia", "Laodicea"]
TIT = {"Ephesus": (["2:1"], {"1:13", "1:16", "1:20"}), "Smyrna": (["2:8"], {"1:17", "1:18"}), "Pergamum": (["2:12"], {"1:16"}),
       "Thyatira": (["2:18"], {"1:14", "1:15"}), "Sardis": (["3:1"], {"1:4", "1:16", "1:20"}), "Philadelphia": (["3:7"], {"1:18"}),
       "Laodicea": (["3:14"], {"1:5"})}
PRO = {"Ephesus": (["2:7"], {"22:2", "22:14", "22:19"}), "Smyrna": (["2:10", "2:11"], {"20:6", "20:14", "21:8"}),
       "Pergamum": (["2:17"], {"19:12"}), "Thyatira": (["2:26", "2:27", "2:28"], {"12:5", "19:15", "20:4", "22:16"}),
       "Sardis": (["3:5"], {"7:9", "7:13", "7:14", "20:12", "20:15", "21:27"}), "Philadelphia": (["3:12"], {"14:1", "21:2", "21:10", "22:4"}),
       "Laodicea": (["3:21"], {"20:4", "22:1", "22:3"})}
inl = lambda cv: (2, 1) <= key(cv) <= (3, 22)
OUT = [cv for cv in REV if not inl(cv)]
OUTC = {}
for v, kinds in V.items():
    RK = {}
    def rk(q, cands):
        s = {o: R.score(('REV', q), ('REV', o), kinds)[0] for o in cands}
        return {o: sum(1 for x in cands if s[x] >= s[o]) for o in cands}
    def best(vs, tg):
        for q in vs:
            if q not in RK: RK[q] = rk(q, OUT)
        return min(RK[q][t] for q in vs for t in tg)
    pt = {c: best(*TIT[c]) for c in names}; pp = {c: best(*PRO[c]) for c in names}
    M = {c: [best(PRO[c][0], PRO[d][1]) for d in names] for c in names}
    pd = sum(all(M[c][i] < M[c][j] for j in range(7) if j != i) for i, c in enumerate(names))
    r16 = rk('16:15', [cv for cv in REV if cv != '16:15'])
    ps = min(r16[cv] for cv in REV if (3, 1) <= key(cv) <= (3, 6) or (3, 14) <= key(cv) <= (3, 22))
    c = {'PT': sum(x <= 20 for x in pt.values()), 'PP': sum(x <= 20 for x in pp.values()), 'PD': pd, 'PS': ps}
    c['PASS'] = c['PT'] >= 6 and c['PP'] >= 6 and c['PD'] >= 5 and c['PS'] <= 5
    OUTC[v] = c; print('C', v, c)
ok = [v for v in V if OUTC[v]['PASS']]
chosen = max(ok, key=lambda v: (OUTT[v]['top10'], OUTT[v]['top3'], -OUTT[v]['median'])) if ok else None
print('chosen for the floor:', chosen)
json.dump({'sha256_of_this_file': hashlib.sha256(open(__file__, 'rb').read()).hexdigest(), 'T': OUTT, 'C': OUTC, 'chosen': chosen},
          open(H / 'rel_cal01-results.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
