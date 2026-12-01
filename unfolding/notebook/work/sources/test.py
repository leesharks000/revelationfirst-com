"""The v3.0 test, run on the first coder's codes against PREDICTION.sealed.md (sha256 in PREDICTION.seal.txt). Writes result.json."""
import json, random, collections, hashlib, pathlib, re
H = pathlib.Path(__file__).resolve().parent
seal = (H / 'PREDICTION.seal.txt').read_text(); assert hashlib.sha256((H / 'PREDICTION.sealed.md').read_bytes()).hexdigest() in seal
from codes import F, EXCL, M3_REVERSED
inv = {r['id']: r for r in json.load(open(H / 'rows.inventory.json'))}
missing = [i for i in inv if i not in F and i not in EXCL]; extra = [i for i in F if i not in inv or i in EXCL]
assert not missing and not extra, (missing, extra)
def rng(s):
    out = set()
    for p in s.split(','):
        p = p.strip()
        if p: c, vs = p.split(':'); a, _, b = vs.partition('-'); out |= {(int(c), v) for v in range(int(a), int(b or a) + 1)}
    return out
JMT, JREV = rng((H / 'jmt.txt').read_text()), rng((H / 'jrev.txt').read_text())
def verses(s):
    out = []
    for part in re.split(r'[;,]\s*', s):
        m = re.match(r'\s*(\d+):(\d+)(?:[-–](\d+))?', part)
        if m: c, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2)); out += [(c, v) for v in range(a, b + 1)]
    return out
SRC = ['Septuagint, named', 'Septuagint, tacit', 'Revelation', 'Philo, with Revelation', 'letters', 'Josephus', 'scrolls']
PRED = {'Septuagint, named': [5,0,0,0,70,10,15], 'Septuagint, tacit': [20,10,0,5,10,20,35], 'Revelation': [40,5,0,5,5,20,25],
        'Philo, with Revelation': [30,0,0,0,0,60,10], 'letters': [45,35,0,10,0,0,10], 'Josephus': [0,15,50,0,0,0,35], 'scrolls': [25,0,0,55,0,10,10]}
rows = [(i, inv[i]['source'], F[i]) for i in F]
tab = {s: collections.Counter(f for _, src, f in rows if src == s) for s in SRC}
n = {s: sum(tab[s].values()) for s in SRC}
share = {s: [round(100 * tab[s][k] / n[s], 1) for k in range(1, 8)] for s in SRC}
modal = {s: 'F' + str(max(range(1, 8), key=lambda k: (tab[s][k], -k))) for s in SRC}
pmodal = {s: 'F' + str(1 + max(range(7), key=lambda k: PRED[s][k])) for s in SRC}
match = sum(modal[s] == pmodal[s] for s in SRC)
def chi(labels):
    t = collections.defaultdict(collections.Counter)
    for (i, _, f), s in zip(rows, labels): t[s][f] += 1
    col = collections.Counter(f for *_, f in rows); N = len(rows); x = 0
    for s in t:
        rs = sum(t[s].values())
        for k in range(1, 8):
            e = rs * col[k] / N
            if e: x += (t[s][k] - e) ** 2 / e
    return x
obs = chi([s for _, s, _ in rows]); random.seed(20261130); lab = [s for _, s, _ in rows]; ge = 0; R = 10000
for _ in range(R):
    random.shuffle(lab); ge += chi(lab) >= obs
p = (ge + 1) / (R + 1)
tvd = lambda a, b: round(sum(abs(x - y) for x, y in zip(share[a], share[b])) / 200, 3)
pairs = [(a, b, tvd(a, b)) for i, a in enumerate(SRC) for b in SRC[i + 1:] if pmodal[a] != pmodal[b]]
close = [x for x in pairs if x[2] < 0.15]
holds = match >= 5 and p < 0.01 and not close; fails = match <= 3 or p >= 0.01 or bool(close)
verdict = 'HOLDS' if holds else ('FAILS' if fails else 'PARTIAL')
# measures
def m6(i):
    vs = verses(inv[i]['matt']); return sum(v in JMT for v in vs) * 2 >= len(vs) if vs else False
def m5(i):
    if inv[i]['source'] != 'Revelation': return False
    vs = verses(inv[i]['src_ref'][4:]); return any(v in JREV for v in vs)
meas = {}
for s in SRC:
    ids = [i for i, src, _ in rows if src == s]
    meas[s] = {'n': len(ids), 'M4_named_%': 100.0 if s == 'Septuagint, named' else 0.0,
               'M5_figure_voice_%': round(100 * sum(m5(i) for i in ids) / len(ids), 1),
               'M6_jesus_speech_%': round(100 * sum(m6(i) for i in ids) / len(ids), 1),
               'M3_reversed_%': round(100 * sum(i in M3_REVERSED for i in ids) / len(ids), 1)}
out = {'n_rows': len(rows), 'excluded': collections.Counter(EXCL.values()), 'counts': {s: [tab[s][k] for k in range(1, 8)] for s in SRC}, 'shares': share,
       'modal_observed': modal, 'modal_predicted': pmodal, 'modal_matches': match, 'chi2': round(obs, 2), 'perm_p': round(p, 5), 'perm_draws': R,
       'tvd_pairs_predicted_different': pairs, 'within_0.15': close, 'verdict': verdict, 'measures': meas}
json.dump(out, open(H / 'result.json', 'w'), ensure_ascii=False, indent=1)
print(f"rows coded {len(rows)}; excluded {dict(out['excluded'])}")
print(f"{'source':24} {'n':>4}  " + ' '.join(f'F{k:<5}' for k in range(1, 8)) + '  obs  pred')
for s in SRC: print(f"{s:24} {n[s]:4}  " + ' '.join(f'{x:5.1f} ' for x in share[s]) + f'  {modal[s]}   {pmodal[s]}')
print('modal matches', match, 'of 7 | chi2', round(obs, 1), 'perm p', p, '| pairs within 0.15:', close, '| VERDICT', verdict)
for s in SRC: print(' ', s, meas[s])
