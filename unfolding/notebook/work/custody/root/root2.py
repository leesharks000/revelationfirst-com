"""ROOT2 (custody 5.19bf): the root transform of rel.py (ROOT, 2026-12-02) with a second, symmetric pass for the splits the
Thessalonica reading met (5.19be): φίλημα/φιλέω, κοπιάω/κόπος, μεθύσκω/μεθύω, εὐσχημόνως/ἀσχημοσύνη.
Second pass: each lemma gets keys (itself; its ROOT id; its stem; its form with one ending and/or one prefix dropped,
length >= 3); two lemmas sharing a key are joined when they share a Louw–Nida subdomain, or share a domain and the key
has five letters or more. Lee, 2026-12-09 17:31:
"how in the world are we still using the instrument that isnt sensitive to changes of part of speech and form?" / "root transform".
Usage: from root2 import R2, rid   (rid(lemma) takes the MACULA lemma as printed, e.g. 'δοῦλος (II)')."""
import sys, pathlib, collections
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / 'scripts'))
import rel
END = ['ημοσυνη', 'οσυνη', 'ημονωσ', 'ονωσ', 'ονεω', 'ημων', 'ημα', 'μα', 'ιαζω', 'ιαω', 'σκω', 'ωσ', 'ων', 'οσ', 'ον', 'α', 'η', 'εω', 'ω']
PFX = ['δυσ', 'ευ', 'αν', 'α']
def keys(l):
    """a lemma's root keys: itself, its ROOT id, its stem, and each form with one ending and/or one prefix dropped (length >= 3)."""
    out = {rel.ROOT[l], rel.ST[l]}
    for e in [''] + END:
        if e and not l.endswith(e): continue
        b = l[:-len(e)] if e else l
        for p in [''] + PFX:
            if p and not b.startswith(p): continue
            c = b[len(p):] if p else b
            if len(c) >= 3: out.add(c)
    return {k for k in out if len(k) >= 3}
STOP = {'καλ', 'τυχ'}   # three-letter keys shared by unrelated roots (καλέω/καλός; τυγχάνω/εὐτυχ-), seen in the join list
def ok(a, b, k):
    """(keys in STOP never join) joined when the two share a Louw-Nida subdomain, or share a domain and the key is five letters or more."""
    if k in STOP: return False
    return bool(rel.sub(a) & rel.sub(b)) or (bool(rel.dom3(a) & rel.dom3(b)) and len(k) >= 5)
par = {l: l for l in rel.LEM}
def f(x):
    while par[x] != x: par[x] = par[par[x]]; x = par[x]
    return x
grp = collections.defaultdict(set)
for l in rel.LEM: grp[rel.ROOT[l]].add(l)
for g in grp.values():
    g = sorted(g)
    for x in g[1:]: par[f(x)] = f(g[0])
R2 = dict(rel.ROOT); JOINS = []
byk = collections.defaultdict(set)
for l in rel.LEM:
    for k in keys(l): byk[k].add(l)
for k, ls in byk.items():
    if len(k) < 3: continue
    ls = sorted(ls)
    for i, a in enumerate(ls):
        for m in ls[i + 1:]:
            if f(a) != f(m) and ok(a, m, k): JOINS.append((a, m, k)); par[f(a)] = f(m)
G = collections.defaultdict(set)
for l in rel.LEM: G[f(l)].add(l)
for g in G.values():
    i = min((rel.ROOT[x] for x in g), key=lambda s: (len(s), s))
    for x in g: R2[x] = i
def rid(lemma):
    n = rel.norm(lemma)
    return R2.get(n, rel.ROOT.get(n, n))
if __name__ == '__main__':
    print('lemmas', len(rel.LEM), 'ROOT ids', len(set(rel.ROOT.values())), 'ROOT2 ids', len(set(R2.values())), 'second-pass joins', len(JOINS))
    for a, b in [('φίλημα', 'φιλέω'), ('κοπιάω', 'κόπος'), ('μεθύσκω', 'μεθύω'), ('εὐσχημόνως', 'ἀσχημοσύνη'), ('δουλεύω', 'δοῦλος (II)'),
                 ('ὠδίν', 'ὠδίνω'), ('θλίβω', 'θλῖψις'), ('προσευχή', 'προσεύχομαι'), ('εὐχαριστέω', 'εὐχαριστία'), ('εἴδωλον', 'εἰδωλολάτρης')]:
        print(f'  {a} {rid(a)} | {b} {rid(b)} {"JOINED" if rid(a) == rid(b) else "split"}')
_BYST = rel.byst
def rids(lemma):
    """the root ids a word carries: its ROOT2 id, and for a compound the ids of each family it is built from (rel.FAM),
    so εἰδωλολάτρης carries εἴδωλον's root and λατρεύω's."""
    n = rel.norm(lemma)
    out = {R2.get(n, rel.ROOT.get(n, n))}
    for f_ in rel.FAM.get(n, ()):
        for m in _BYST.get(f_, ()): out.add(R2[m])
    return out
