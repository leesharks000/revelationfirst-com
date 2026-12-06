"""Descriptive recomputation from Cook (2006), pp. 126, 128.
Numerators and denominators are the two reported variant counts, not all words.
No inferred independent sampling or chronology; no p-values.
"""
from fractions import Fraction as F
from pathlib import Path
import json,csv
P=Path(__file__).resolve().parent
books=['Genesis','Exodus','Leviticus','Numbers','Deuteronomy']
counts={'ydk_vs_dk':[(20,61),(0,54),(0,15),(6,47),(1,40)],'initial_aleph_vs_no_aleph_other':[(9,5),(5,2),(1,6),(3,10),(1,10)]}
rows=[];summary={}
for feature,values in counts.items():
    for book,(a,b) in zip(books,values):rows.append(dict(feature=feature,book=book,marked=a,other=b,proportion=float(F(a,a+b))))
    e1,e0=map(sum,zip(*values[:2]));l1,l0=map(sum,zip(*values[2:]));summary[feature]={'early':[e1,e0],'late':[l1,l0],'early_rate':float(F(e1,e1+e0)),'late_rate':float(F(l1,l1+l0)),'odds_ratio_early_vs_late':float(F(e1*l0,e0*l1)),'monotone_nonincreasing':all(F(a,a+b)>=F(c,c+d) for (a,b),(c,d) in zip(values,values[1:]))}
with (P/'cook-counts.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
# Competing mechanisms with the same marginal profile. Constant probability of
# editing conditional on reaching position vs declining editing on a complete pass.
r=F(1,4);reach=[F(4,4),F(3,4),F(2,4),F(1,4)];exposure=[r*c for c in reach];fatigue=exposure.copy();assert exposure==fatigue
summary['positional_marginal_collision']={'reach_probabilities':list(map(str,reach)),'constant_edit_probability_if_reached':str(r),'marginal_edit_probability':list(map(str,exposure)),'complete_pass_declining_edit_probabilities':list(map(str,fatigue))}
(P/'cook-results.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
