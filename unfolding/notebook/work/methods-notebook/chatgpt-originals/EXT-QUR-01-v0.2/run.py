"""EXT-QUR-01 pilot. Python 3 + numpy. Does not use chronology as an input to scores."""
from pathlib import Path
import csv, json, math, collections
import numpy as np
ROOT=Path(__file__).resolve().parent
read=lambda name:list(csv.DictReader((ROOT/name).open()))
sample=read('sample.csv'); events=read('joseph.csv')
# Event order statistic: pairwise rank concordance, symmetric by construction.
a=np.array([int(r['genesis_order']) for r in events]); b=np.array([int(r['quran_order']) for r in events])
def order(x,y):
    z=[int(np.sign(x[i]-x[j])*np.sign(y[i]-y[j])) for i in range(len(x)) for j in range(i)]
    return dict(concordant=z.count(1),discordant=z.count(-1),ties=z.count(0),tau_a=sum(z)/len(z))
# Sensitivity: distinguish removal/sale from later acquisition into the household.
# In Genesis the removal/sale precedes the report; in Q12 it follows it.
# Insert this anchor without changing the others.
x=[1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,4]
y=[1,2,3,4,6,7,8,9,10,11,12,13,14,15,16,17,5]
fine_order=order(x,y)
# Synthetic identifiability stress test: three binary features, rows iid BY DESIGN.
# D = I(A;B) - I(A;B|R) = three-way co-information. Positive/negative not universal.
# These simulations are not empirical textual observations. No tuning on ancient data.
rng=np.random.default_rng(20261205)
def mi(x,y):
    n=len(x); counts=np.bincount(2*x+y,minlength=4).reshape(2,2)/n
    exp=counts.sum(1)[:,None]*counts.sum(0)[None,:]
    m=counts>0
    return float(np.sum(counts[m]*np.log2(counts[m]/exp[m])))
def score(a,b,r):
    return mi(a,b)-sum((r==k).mean()*mi(a[r==k],b[r==k]) for k in (0,1) if np.any(r==k))
def generate(model,n):
    bern=lambda p:rng.binomial(1,p,n)
    if model=='fork':
        r=bern(.5);a=r^bern(.15);b=r^bern(.15)
    elif model=='collider':
        a=bern(.5);b=bern(.5);r=(a|b)^bern(.1)
    elif model=='collider_shared_milieu':
        u=bern(.5);a=u^bern(.1);b=u^bern(.1);r=(a|b)^bern(.1)
    elif model=='common_milieu':
        u=bern(.5);a=u^bern(.15);b=u^bern(.15);r=u^bern(.15)
    else:
        a,b,r=bern(.5),bern(.5),bern(.5)
    return a,b,r
models=['fork','collider','collider_shared_milieu','common_milieu','independent']
# Descriptive sign, not a validated threshold or significance test.
results=[]
for n in (100,500,2000):
    for m in models:
        vals=[];selected=[]
        for _ in range(500):
            a,b,r=generate(m,n); vals.append(score(a,b,r))
            keep=r==1
            if np.any(keep):selected.append(score(a[keep],b[keep],r[keep]))
        v=np.array(vals)
        results.append(dict(n=n,model=m,mean_bits=float(v.mean()),median_bits=float(np.median(v)),positive_fraction=float((v>1e-12).mean()),negative_fraction=float((v< -1e-12).mean()),max_abs_hub_only=float(np.max(np.abs(selected)))))
output=dict(data_audit=dict(population=713,sample_n=len(sample),sha_matched=12,language_counts=dict(collections.Counter(r['language'] for r in sample)),explicit_Q_prefix_addresses=sum(int(r['explicit_Q_address_in_summary']) for r in sample),structured_link_relation_ptr_tags=sum(int(r['structured_link_relation_ptr_tags']) for r in sample),chronology_challenge_ids=[1100,1320]),order_test=dict(n=len(events),forward=order(np.array([int(r['genesis_order']) for r in events]),np.array([int(r['quran_order']) for r in events])),reverse=order(np.array([int(r['quran_order']) for r in events]),np.array([int(r['genesis_order']) for r in events]))),fine_order_test=dict(n=17,forward=fine_order,reverse=order(y,x),added_anchor={"genesis":"37:28","quran":"12:19-20","feature":"Removal from pit and sale"}),simulation=results)
(ROOT/'results.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps(output,indent=2))
