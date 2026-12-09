"""Says what scripts can see. Lists scripts under notebook/work/ that read MACULA's lemma column directly and do not go through instrument/items.py
(or root2/rel), excepting those INSTRUMENT-FLOOR.md already records as exact-match only. Nothing is blocked (custody 5.19bg, revised 5.19bi)."""
import pathlib, re
W = pathlib.Path(__file__).resolve().parents[1]
SUPERSEDED = {'custody/explore', 'custody/corinth/candidates.py', 'custody/thessalonica/candidates.py', 'ledger/configs/rel02.py', 'paul/form.py', 'rel/rel.py'}
bad = []
for p in sorted(W.rglob('*.py')):
    rel_ = p.relative_to(W).as_posix()
    if any(rel_.startswith(s) for s in SUPERSEDED) or rel_.startswith('instrument/'): continue
    s = p.read_text(encoding='utf-8', errors='ignore')
    if 'macula' in s.lower() and re.search(r"\[\s*['\"]lemma['\"]\s*\]", s) and not re.search(r"(import\s+(items|root2|rel)\b|from\s+(items|root2|rel)\s+import)", s):
        bad.append(rel_)
print('exact matches only (no roots, opposites or relations), not already recorded as such:' if bad else 'every script that sees exact matches only is recorded as such')
for b in bad: print('  ', b)
