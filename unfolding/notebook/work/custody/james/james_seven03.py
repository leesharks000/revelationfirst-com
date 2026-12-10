#!/usr/bin/env python3
"""JAMES-SEVEN-03: run pinned LINKS on James against all Revelation, without assignments.

The upstream scoring files are unmodified. items.TSV is set before importing
relations/links2 to adapt the input path. All scores are retrieval evidence,
not percentages of James mapped or independently validated literary relations.
"""
import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

PIN = 'a63cc2468f772fd1a99a8b986f386449f06a5b46'
MACULA_SHA = 'c7cf33b8273c0f549e3582d1610603c86210c18e1f245bb80a69281622385fa5'
SOURCE_HASHES = {
 'unfolding/notebook/work/instrument/links2.py':'602e61abd4fd3441f87fe5e44658941d5f13970622518f810e3e2d4adca21fc1',
 'unfolding/notebook/work/instrument/items.py':'29cbdccf19c48f5387487cdc3a33b9fa7b1ac5bd0c6e30544e7d2890f0821835',
 'unfolding/notebook/work/instrument/relations.py':'23bf1b9bfe00d478a702343750a037d78566a8f03c8c42f1ea5e5b4bc7cfc490',
 'unfolding/notebook/work/custody/root/root2.py':'694764f43bedca49e0af3e7339b8e54986007141b04b549c931582155d3501fa',
 'unfolding/notebook/scripts/rel.py':'6e2f8f213533de2cd422a908df38c7b2f4c2d81dc37bf4ec56bf4cb3cec9b1a6',
 'unfolding/notebook/work/paths.py':'6b73b3a9998f4484a6a6502d28f589e1711b2f4b8224270fcaf759dc0bfa40e7',
}
CHURCHES=[('Ephesus',(2,1),(2,7)),('Smyrna',(2,8),(2,11)),('Pergamum',(2,12),(2,17)),
          ('Thyatira',(2,18),(2,29)),('Sardis',(3,1),(3,6)),('Philadelphia',(3,7),(3,13)),
          ('Laodicea',(3,14),(3,22))]
CHECKS=[('crown','1:12','2:10'),('poor/rich','2:5','2:9'),('assembly','2:2','2:9'),
        ('feet','2:3','3:9'),('keeping/world','1:27','3:10'),('rich/wretched','5:1','3:17'),
        ('gold/fire','5:3','3:18'),('dead faith / name alive','2:17','3:1'),
        ('faith/works','2:22','2:19'),('complete work','1:4','3:2'),('claims','2:14','2:2'),
        ('mouth/tongue','3:6','2:16'),('rain, outside letters','5:17','11:6'),
        ('sweet/bitter, outside letters','3:11','10:9'),('bridles, outside letters','3:3','14:20')]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--macula',type=Path,required=True)
    ap.add_argument('--repo-root',type=Path,default=Path(__file__).resolve().parents[5])
    ap.add_argument('--output-dir',type=Path,default=Path(__file__).resolve().parent/'seven03')
    args=ap.parse_args();args.output_dir.mkdir(parents=True,exist_ok=True)
    if hashlib.sha256(args.macula.read_bytes()).hexdigest()!=MACULA_SHA:raise ValueError('Wrong MACULA input')
    for path,sha in SOURCE_HASHES.items():
        if hashlib.sha256((args.repo_root/path).read_bytes()).hexdigest()!=sha:raise ValueError('Changed upstream source: '+path)
    os.environ['MACULA_TSV']=str(args.macula.resolve())
    sys.path.insert(0,str(args.repo_root/'unfolding/notebook/work/instrument'))
    print('Verified pinned input and six upstream files; importing full LINKS matrices.',flush=True)
    start=time.monotonic()
    import items
    items.TSV=args.macula.resolve()  # path adaptation only, before either reader is called
    import links2 as L
    import numpy as np
    print(f'LINKS imported in {time.monotonic()-start:.1f}s; {L.N} NT verses, {len(L.RV)} Revelation.',flush=True)
    ji=[i for i,k in enumerate(L.NT) if k[0]=='JAS'];jkeys=[L.NT[i] for i in ji]
    groups=[['LEMMA','ROOT','OPP','FIELD','PAIR'],['F_SAME','F_NEGATE','F_EXCHANGE','F_VOICE','F_OPPOSE'],['RECIP']]
    balanced=sum(sum(L.B[k][ji] for k in g)/len(g) for g in groups)/3
    views={'upstream_direct':L.D[ji],'upstream_context':L.S[ji],'balanced_direct_no_span':balanced}
    np.savez_compressed(args.output_dir/'scores.npz',**views,
                        **{'kind_'+k:L.B[k][ji] for k in L.KINDS})
    scores={}
    selected=set()
    for label,M in views.items():
        scores[label]={}
        for name,lo,hi in CHURCHES:
            cols=[j for j,k in enumerate(L.RV) if lo<=L.key(k[1])<=hi]
            sub=M[:,cols]
            top=np.argsort(sub.ravel(),kind='stable')[-12:][::-1]
            top_pairs=[]
            for n in top:
                a,b=np.unravel_index(n,sub.shape);x=jkeys[a];y=L.RV[cols[b]];selected.add((x,y))
                top_pairs.append(dict(james=x[1],revelation=y[1],score=float(sub[a,b]),
                                      revelation_rank=int((M[a]>sub[a,b]).sum()+1)))
            scores[label][name]=dict(verses=len(cols),top_pairs=top_pairs)
    for _,a,b in CHECKS:selected.add((('JAS',a),('REV',b)))
    witness=[];greek=items.text({'JAS','REV'})
    print(f'Exporting {len(selected)} selected verse-pair witnesses.',flush=True)
    for x,y in sorted(selected,key=lambda z:(L.key(z[0][1]),L.key(z[1][1]))):
        i=jkeys.index(x);j=L.jx[y]
        witness.append(dict(james=x[1],revelation=y[1],james_greek=greek[x],revelation_greek=greek[y],
                            scores={n:float(M[i,j]) for n,M in views.items()},
                            evidence=L.witness(x,y),contributions=L.contributions(x,y)))
    checks=[]
    for name,a,b in CHECKS:
        i=jkeys.index(('JAS',a));j=L.jx[('REV',b)]
        checks.append(dict(name=name,james=a,revelation=b,
                           ranks={n:int((M[i]>M[i,j]).sum()+1) for n,M in views.items()},
                           nonzero_kinds=[k for k in L.KINDS if L.B[k][ji[i],j]>0]))
    meta=dict(id='JAMES-SEVEN-03',date='2026-12-10',source_commit=PIN,
              upstream_version=L.VERSION,source_hashes=SOURCE_HASHES,
              input=dict(path='data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv',
                         repository='leesharks000/alexanarch',commit='bb9ae0e293d08e107b0f12eb0b51258dabebc863',
                         sha256=MACULA_SHA,bytes=args.macula.stat().st_size,
                         license='CC BY 4.0, Clear-Bible/macula-greek; upstream attribution Biblica'),
              coverage=dict(kinds=L.KINDS,group=L.GROUP,upstream_limit='verse-address features and spans up to three verses; wider/discontinuous semantic relations and sequence are not encoded',
                            warning='FRAME roles and polarity are heuristic; roots and meaning domains are not independently adjudicated links'),
              views=dict(upstream_direct='Unmodified upstream weighted direct score; learned kind weights use true local verse order.',
                         upstream_context='Unmodified upstream direct plus bounded local/global terms.',
                         balanced_direct_no_span='Declared sensitivity/order view: equal average of LEX, FRM and REC groups; LEX omits SPAN; no learned weights or context terms. Not separately calibrated.'),
              james=[k[1] for k in jkeys],revelation=[k[1] for k in L.RV],
              kinds=L.KINDS,weights=L.history,global_lift=L.GLIFT,lambda_global=L.LAM_G,
              church_top_pairs=scores,development_checks=checks,
              selected_witnesses=witness,
              standing='Exploratory retrieval run, not a sealed validation, source-direction test or one-to-one assignment.',
              counts=dict(james_verses=len(ji),revelation_verses=len(L.RV),nt_verses=L.N,
                          selected_witness_pairs=len(witness)))
    (args.output_dir/'run.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2,default=str)+'\n')
    print(json.dumps(dict(counts=meta['counts'],checks=checks,weights=L.history[-1]['w']),ensure_ascii=False),flush=True)


if __name__=='__main__':main()
