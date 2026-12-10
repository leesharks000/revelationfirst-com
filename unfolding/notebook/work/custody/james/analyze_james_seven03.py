#!/usr/bin/env python3
"""Size-matched retrieval profiles and assignment-free order diagnostics.

See JAMES-SEVEN-03-PROTOCOL.md. Percentiles and order tails are conditional on
an exploratory instrument, not probabilities that a literary hypothesis is true.
"""
import argparse
import itertools
import json
import math
from pathlib import Path
import numpy as np

CHURCHES=[('Ephesus',(2,1),(2,7)),('Smyrna',(2,8),(2,11)),('Pergamum',(2,12),(2,17)),
          ('Thyatira',(2,18),(2,29)),('Sardis',(3,1),(3,6)),('Philadelphia',(3,7),(3,13)),
          ('Laodicea',(3,14),(3,22))]


def key(x):return tuple(map(int,x.split(':')))


def midrank(value,values):
    return float((np.sum(values<value-1e-12)+0.5*np.sum(np.abs(values-value)<=1e-12))/len(values))


def order_stats(A):
    n=A.shape[0];H=np.zeros((7,7));J=np.zeros((7,7))
    for u in range(n):
        for v in range(u+1,n):H+=np.outer(A[u],A[v])
        if u+1<n:J+=np.outer(A[u],A[u+1])
    np.fill_diagonal(H,0);np.fill_diagonal(J,0)
    perms=np.array(list(itertools.permutations(range(7))))
    pos=np.argsort(perms,axis=1)
    diff=pos[:,None,:]-pos[:,:,None]
    linear=(np.sign(diff)*H[None]).sum(axis=(1,2))/max(H.sum(),1e-30)
    d=np.abs(diff);distance=np.minimum(d,7-d)
    ring=(distance*J[None]).sum(axis=(1,2))/max(J.sum(),1e-30)
    actual=np.flatnonzero((perms==np.arange(7)).all(axis=1))[0]
    best=int(np.argmax(linear));best_ring=int(np.argmin(ring))
    return dict(section_count=n,source_order_count=len(perms),
                canonical_linear=float(linear[actual]),
                canonical_forward_rank=int(np.sum(linear>linear[actual]+1e-12)+1),
                linear_two_direction_tail=float(np.mean(np.abs(linear)>=abs(linear[actual])-1e-12)),
                canonical_ring_distance=float(ring[actual]),
                ring_tail=float(np.mean(ring<=ring[actual]+1e-12)),
                best_linear_order=[CHURCHES[i][0] for i in perms[best]],
                best_linear=float(linear[best]),
                best_ring_order=[CHURCHES[i][0] for i in perms[best_ring]],
                best_ring_distance=float(ring[best_ring]),
                warning='Best orders are retrospective descriptions and are not adopted; tails are conditional on the retrieval matrix. Upstream views have order-trained weights and/or context; balanced_direct_no_span is primary for this diagnostic.')


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--run-dir',type=Path,default=Path(__file__).resolve().parent/'seven03')
    ap.add_argument('--inventory',type=Path,default=Path(__file__).with_name('JAMES-SMYRNA-01.json'))
    args=ap.parse_args();run=json.loads((args.run_dir/'run.json').read_text())
    inventory=json.loads(args.inventory.read_text())['continuous_james_inventory']
    data=np.load(args.run_dir/'scores.npz')
    jr=run['james'];rr=run['revelation'];n=len(rr);budget=math.ceil(.05*n)
    groups=[[i for i,cv in enumerate(jr) if cv in s['addresses']] for s in inventory]
    if sorted(i for g in groups for i in g)!=list(range(len(jr))):raise ValueError('Inventory is not an exact partition')
    columns=[[i for i,cv in enumerate(rr) if lo<=key(cv)<=hi] for _,lo,hi in CHURCHES]
    results={}
    for view in run['views']:
        M=data[view]
        cut=np.sort(M,axis=1)[:,-budget]
        hits=(M>=cut[:,None])&(M>0)
        P=np.zeros((len(groups),7));whole=[]
        for c,((name,_,_),cols) in enumerate(zip(CHURCHES,columns)):
            L=len(cols);win=np.lib.stride_tricks.sliding_window_view(hits,L,axis=1).any(axis=2)
            actual=hits[:,cols].any(axis=1)
            rates=win.mean(axis=0);rate=float(actual.mean());pc=midrank(rate,rates)
            whole.append(dict(church=name,source_verses=L,
                              james_verses_with_top5_candidate=int(actual.sum()),
                              james_verse_retrieval_fraction=rate,
                              same_length_window_midrank_percentile=pc,
                              size_matched_window_count=len(rates)))
            for u,g in enumerate(groups):
                P[u,c]=midrank(float(actual[g].mean()),win[g].mean(axis=0))
        A=np.maximum(P-.5,0)
        top=[]
        for u,s in enumerate(inventory):
            top.append(dict(james=s['ref'],
                            church_window_percentiles={CHURCHES[c][0]:round(float(P[u,c]),6) for c in range(7)},
                            above_median_churches=[CHURCHES[c][0] for c in np.argsort(-P[u],kind='stable') if P[u,c]>.5],
                            original_inventory_standing=s['standing']))
        whole.sort(key=lambda x:-x['same_length_window_midrank_percentile'])
        results[view]=dict(whole_james=whole,sections=top,order=order_stats(A),
                          retrieval_budget=dict(nominal_per_verse=budget,
                                                actual_min=int(hits.sum(1).min()),actual_max=int(hits.sum(1).max()),
                                                ties_included=True),
                          top5_pair_count_in_letters=int(hits[:,np.concatenate(columns)].sum()),
                          top5_pair_count_outside_letters=int(hits[:,[j for j in range(n) if j not in set(np.concatenate(columns))]].sum()),
                          percentile_matrix=P.tolist())
    out=dict(id='JAMES-SEVEN-03',date='2026-12-10',
             source_commit=run['source_commit'],instrument=run['upstream_version'],
             standing='Exploratory computed retrieval/order diagnostics; no exclusive assignments or validated mapping coverage.',
             protocol='../JAMES-SEVEN-03-PROTOCOL.md',
             primary_order_view='balanced_direct_no_span',views=results,
             calibration_checks=run['development_checks'],
             caveats=['Top-5% retrieval is a forced relative search budget, not proof of a relation.',
                      'Same-length-window percentiles rank target opportunities across Revelation; they are not p-values.',
                      'Source-label permutation tails test order conditional on an instrument-derived matrix, not historical architecture.',
                      'The manual James inventory supplies reporting sections; neighboring sections are not independent observations.',
                      'Known James relations were exposed before this run; they are development diagnostics, not held-out validation.',
                      'The unweighted group-balanced sensitivity view is newly specified, not independently calibrated.'])
    (args.run_dir/'analysis.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({view:dict(ranking=[(x['church'],x['james_verses_with_top5_candidate'],round(x['same_length_window_midrank_percentile'],3)) for x in r['whole_james']],order=r['order'],letters=r['top5_pair_count_in_letters'],outside=r['top5_pair_count_outside_letters']) for view,r in results.items()},ensure_ascii=False,indent=2))
    try:
        import matplotlib
        matplotlib.use('Agg')
        import matplotlib.pyplot as plt
        fig,axes=plt.subplots(1,2,figsize=(11,10),sharey=True,layout='constrained')
        for ax,view,title in zip(axes,['upstream_direct','balanced_direct_no_span'],['Upstream direct score','Balanced direct: no SPAN or context']):
            P=np.array(results[view]['percentile_matrix'])
            im=ax.imshow(P,vmin=0,vmax=1,cmap='RdBu_r',aspect='auto')
            ax.set_xticks(range(7),[x[0] for x in CHURCHES],rotation=55,ha='right');ax.set_title(title,fontsize=11)
            ax.set_yticks(range(len(inventory)),['James '+s['ref'] for s in inventory])
            for u in range(P.shape[0]):
                for c in range(7):ax.text(c,u,f'{100*P[u,c]:.0f}',ha='center',va='center',fontsize=7,color='white' if abs(P[u,c]-.5)>.30 else 'black')
        fig.colorbar(im,ax=axes,label='Midrank percentile among same-length Revelation windows',shrink=.65)
        fig.suptitle('James against all seven: many-to-many retrieval profile\nPercentiles describe retrieval; they are not mapped coverage or independent significance.',fontsize=12)
        fig.savefig(args.run_dir/'james-seven-profile.png',dpi=150)
        plt.close(fig)
    except ImportError:print('matplotlib unavailable; exact matrix remains in analysis.json')


if __name__=='__main__':main()
