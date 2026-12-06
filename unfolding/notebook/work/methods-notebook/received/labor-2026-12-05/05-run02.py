"""EXT-QUR-01 v0.2: original-language size audit and exact identifiability stress test.
Standard library only. No chronology as input to any score; label only for evaluation.
"""
import csv, json, itertools
from pathlib import Path
from fractions import Fraction as F
P=Path(__file__).resolve().parent
rows=list(csv.DictReader((P/'joseph_lengths.csv').open()))
length={}
for h in ['hebrew_w','hebrew_morph_segments','hebrew_verses']:
    q='arabic_verses' if h=='hebrew_verses' else 'arabic_space_words'
    a=[int(r[h]) for r in rows]; b=[int(r[q]) for r in rows]
    length[h]={'quran_shorter':sum(y<x for x,y in zip(a,b)), 'genesis_shorter':sum(x<y for x,y in zip(a,b)), 'ties':sum(x==y for x,y in zip(a,b)), 'genesis_total':sum(a),'quran_total':sum(b),'n':len(rows)}
# Exact finite probability model. Each locus has a polarized external state 0.
# p = prevalence of derived marker in earlier work A, g = probability of gaining it,
# l = probability of losing it. B is generated from A by a binary noisy channel.
# Test an uncalibrated accumulation heuristic: if B has more derived markers,
# classify B as later. Equal grid weights are a stress-design choice, not a prior.
ps=[F(x,10) for x in (1,3,5,7,9)]
rates=[F(x,100) for x in (1,5,10,20,40)]
grid=[]
for p,g,l in itertools.product(ps,rates,rates):
    j=[(1-p)*(1-g),(1-p)*g,p*l,p*(1-l)] # 00,01,10,11
    b=j[1]+j[3]; rev_g=j[2]/(1-b); rev_l=j[1]/b
    # exact reverse factorization, checked rationally
    assert [(1-b)*(1-rev_g), b*rev_l, (1-b)*rev_g,b*(1-rev_l)]==j
    d=j[1]-j[2]
    grid.append(dict(p=float(p),gain=float(g),loss=float(l),D=float(d),outcome='correct' if d>0 else 'wrong' if d<0 else 'abstain',reverse_gain=float(rev_g),reverse_loss=float(rev_l)))
from collections import Counter
# independent bounds on gain and loss, applied symmetrically to BOTH orientations.
# Demonstration only: bounds are supplied by synthetic design, not textual calibration.
bounds=[]
for max_rate in (.10,.20,.40):
    eligible=[r for r in grid if max(r['gain'],r['loss'])<=max_rate]
    forced=sum(max(r['reverse_gain'],r['reverse_loss'])>max_rate for r in eligible)
    bounds.append(dict(max_rate=max_rate,eligible=len(eligible),forward_only=forced,both=len(eligible)-forced))
# Example table with all probabilities strictly positive. Same population distribution,
# opposite causal order, exactly equal likelihood for any counts under the two specified models.
j=[F(40,100),F(5,100),F(15,100),F(40,100)]
p=j[2]+j[3]; b=j[1]+j[3]; g=j[1]/(1-p); l=j[2]/p; rg=j[2]/(1-b); rl=j[1]/b
assert [(1-p)*(1-g),(1-p)*g,p*l,p*(1-l)]==j
assert [(1-b)*(1-rg),b*rl,(1-b)*rg,b*(1-rl)]==j
example={k:str(v) for k,v in dict(pA=p,pB=b,gain_forward=g,loss_forward=l,gain_reverse=rg,loss_reverse=rl).items()}
result=dict(length_audit=length,whole_counts=dict(genesis_scope='37,39-46',quran_scope='12:4-100',hebrew_w=4208,hebrew_morph_segments=6633,arabic_space_words=1597,hebrew_verses=307,arabic_verses=97),grid_n=len(grid),grid_outcomes=dict(Counter(r['outcome'] for r in grid)),grid_by_p={str(float(p)):dict(Counter(r['outcome'] for r in grid if r['p']==float(p))) for p in ps},bounded_examples=bounds,exact_joint=[float(x) for x in j],exact_factorizations=example)
(P/'results-v0.2.json').write_text(json.dumps(result,indent=2)+'\n')
with (P/'innovation-grid.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=grid[0].keys());w.writeheader();w.writerows(grid)
print(json.dumps(result,indent=2))
