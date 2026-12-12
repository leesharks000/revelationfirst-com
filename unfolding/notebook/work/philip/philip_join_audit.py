#!/usr/bin/env python3
"""E-AUDIT-01: the audit of rule E's eleven joins (custody 5.19gv), as rule R was audited in PHILIP-GREEK §3.1.

Asked by DeepSeek's report on The Epistle of Philip v0.1 (2026-12-12, pasted by Lee Sharks, who said "lets address"): "For each of the
eleven joins, what does the Coptic look like without the join, and what does the letter-reading need? If the Coptic has a
close-joining particle, the join is doing little. If the Coptic has no joining word but the sense runs on ... the join is doing more.
If the Coptic's sense does not run on and the edition joins it anyway, the join is doing all the work."

Two measures, both read off what the edition did not choose:
 (1) THE COPTIC'S OWN JOINING WORD at each unit's opening: a prepositive connective as the first bound group (ⲁⲩⲱ, ⲁⲗⲗⲁ, ⲇⲓⲁ, ⲉⲧⲃⲉ
     ⲡⲁⲓ/ⲡⲁⲉⲓ) or a postpositive one as the second (ⲇⲉ, ⲅⲁⲣ, ⲙⲉⲛ, ⲟⲩⲛ, ϭⲉ). A first-place ⲟⲩⲛ is the existential "there is" and is
     not counted. Reported for all 97 units.
 (2) LEXICAL RUN-ON across each boundary: the cosine of the two units' weighted content roots (w = ln(N/df), ROOT2 with PHIL-REL-01c's
     mends), in rendering C of PHIL-REL-01 (witnessed and read words; no rule-R words, no fills, no restorations; rule E's joins are
     particles and carry no root). Each boundary's cosine is set against the same unit's cosine with every non-adjacent unit (percentile).
     Joined boundaries are compared with the unjoined, and adjacent boundaries as a whole with non-adjacent pairs.
What it does not see: argument, reference (a pronoun's antecedent), contrast without shared words, order. Those are read, in the notes.
Sealed before it runs (the commit that adds this file)."""
import collections, json, math, pathlib, re, statistics, sys
H = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import philip_relations_01c as C          # the mended floor
T = C.T
import philip_units as PU, layers_v02 as L
JOINS = [2, 3, 7, 8, 10, 17, 20, 46, 47, 51, 63]
PRE = {'ⲁⲩⲱ', 'ⲁⲗⲗⲁ', 'ⲇⲓⲁ'}; POST = {'ⲇⲉ', 'ⲅⲁⲣ', 'ⲙⲉⲛ', 'ⲟⲩⲛ', 'ϭⲉ'}

def main():
    cop = PU.units(PU.load(T.ALEX, 'coptic'))
    conn = {}
    for n in range(1, 98):
        tk = L.coptic_plain(PU.running(cop[n - 1][3])).split()
        c = None
        if tk and tk[0] in PRE: c = tk[0]
        elif len(tk) > 1 and tk[0] == 'ⲉⲧⲃⲉ' and tk[1] in ('ⲡⲁⲓ', 'ⲡⲁⲉⲓ'): c = 'ⲉⲧⲃⲉ ⲡⲁⲓ'
        elif len(tk) > 1 and tk[1] in POST: c = tk[1]
        conn[n] = c
    V = collections.defaultdict(dict)
    for (n, si, wd, lay) in T.TOK:
        if lay not in ('witnessed', 'read'): continue
        for r in T.roots(T.lemma_of(wd)): V[n][r] = T.w(r)
    def cos(a, b):
        sh = set(V[a]) & set(V[b]); num = sum(V[a][r] * V[b][r] for r in sh)
        den = math.sqrt(sum(x * x for x in V[a].values()) * sum(x * x for x in V[b].values())) or 1
        return num / den, sorted(sh, key=lambda r: -V[a][r])
    adj = {}
    for n in range(2, 98):
        c, sh = cos(n - 1, n)
        others = [cos(n, m)[0] for m in range(1, 98) if abs(m - n) >= 2]
        pct = round(100 * sum(o < c for o in others) / len(others))
        adj[n] = {'cos': round(c, 3), 'pct_vs_nonadjacent': pct, 'shared_top': sh[:8], 'coptic_connective': conn[n], 'joined': n in JOINS}
    nonadj = [cos(a, b)[0] for a in range(1, 98) for b in range(a + 2, 98)]
    J = [adj[n]['cos'] for n in JOINS]; U = [adj[n]['cos'] for n in adj if n not in JOINS]
    out = {'joins': {n: adj[n] for n in JOINS}, 'all_boundaries': adj,
           'summary': {'units_with_coptic_connective': sorted(n for n in conn if conn[n]),
                       'joined_with_coptic_connective': [n for n in JOINS if conn[n]],
                       'median_cos_joined': round(statistics.median(J), 3), 'median_cos_unjoined_adjacent': round(statistics.median(U), 3),
                       'median_cos_nonadjacent': round(statistics.median(nonadj), 3),
                       'median_pct_joined': statistics.median(adj[n]['pct_vs_nonadjacent'] for n in JOINS),
                       'median_pct_unjoined': statistics.median(adj[n]['pct_vs_nonadjacent'] for n in adj if n not in JOINS)}}
    (H / 'E-AUDIT-01-results.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
    for n in JOINS: print(n, adj[n])
    print(out['summary'])

if __name__ == '__main__':
    main()
