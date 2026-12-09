import numpy as np
from collections import Counter
def fw(ws,maxlen=5): return [w for w in ws if len(w)<=maxlen]
def tri(ws):
    o=[]
    for w in ws:
        s='_'+w+'_'; o+=[s[i:i+3] for i in range(len(s)-2)]
    return o
def end(ws): return [w[-2:] for w in ws if len(w)>=3]+['3:'+w[-3:] for w in ws if len(w)>=4]
FAM={'fw':(fw,120),'tri':(tri,400),'end':(end,300)}
def cut(T,size):
    B={}
    for k,v in T.items():
        B[k]=[v[i:i+size] for i in range(0,len(v)-size+1,size)]
    return B
def vecs(blocks,feature,vocab):
    idx={w:i for i,w in enumerate(vocab)}; out=[]
    for b in blocks:
        c=Counter(feature(b)); tot=sum(c.values()); v=np.zeros(len(vocab))
        for w,n in c.items():
            if w in idx: v[idx[w]]=n/tot
        out.append(v)
    return np.array(out)
def attribute_clean(T,group_of,fam='fw',size=1000,topk=None):
    """Leave-one-TEXT-out with vocabulary AND scaling fitted inside each fold."""
    feature,tk=FAM[fam]; topk=topk or tk
    B=cut(T,size); texts=[k for k in T if B[k]]
    per={}; blockhits=blockn=0; conf=Counter()
    for t in texts:
        tr=[k for k in texts if k!=t]
        gs=set(group_of(k) for k in tr)
        if len(gs)<2: continue
        cnt=Counter()
        for k in tr: 
            for b in B[k]: cnt.update(feature(b))
        vocab=[w for w,_ in cnt.most_common(topk)]
        Xtr=np.vstack([vecs(B[k],feature,vocab) for k in tr]); Ltr=np.concatenate([[k]*len(B[k]) for k in tr])
        mu=Xtr.mean(0); sd=Xtr.std(0)+1e-9; Ztr=(Xtr-mu)/sd
        G=np.array([group_of(k) for k in Ltr]); cent={g:Ztr[G==g].mean(0) for g in gs}
        Zte=(vecs(B[t],feature,vocab)-mu)/sd
        pred=[min(cent,key=lambda g:np.linalg.norm(z-cent[g])) for z in Zte]
        truth=group_of(t); per[t]=float(np.mean([p==truth for p in pred]))
        for p in pred: conf[(truth,p)]+=1
        blockhits+=sum(p==truth for p in pred); blockn+=len(pred)
    gs=sorted({group_of(t) for t in per})
    recall={g:(sum(conf[(g,g2)] for g2 in gs and [g]) )for g in gs}
    rec={g: conf[(g,g)]/max(1,sum(conf[(g,h)] for h in gs)) for g in gs}
    return {'block_acc':blockhits/max(1,blockn),'text_acc':float(np.mean(list(per.values()))),
            'per_text':per,'recalls':rec,'balanced':float(np.mean(list(rec.values()))),
            'confusion':{f'{a}->{b}':c for (a,b),c in conf.items()},'n_blocks':blockn}
def permutation_null(T,group_of,fam='fw',size=1000,n=200,seed=0):
    """Text-level label permutation preserving class counts. The honest comparator."""
    rng=np.random.default_rng(seed); texts=list(T); labs=[group_of(t) for t in texts]
    out=[]
    for _ in range(n):
        p=list(rng.permutation(labs)); m=dict(zip(texts,p))
        out.append(attribute_clean(T,lambda k:m[k],fam,size)['balanced'])
    return np.array(out)

def precompute(T,fam='fw',size=1000,topk=None):
    """Vocabulary by frequency uses NO labels, so it cannot bias a label-permutation
    comparison: every labeling sees the identical feature space. Scaling and centroids
    are still refit inside each fold."""
    feature,tk=FAM[fam]; topk=topk or tk
    B=cut(T,size); cnt=Counter()
    for k in B:
        for b in B[k]: cnt.update(feature(b))
    vocab=[w for w,_ in cnt.most_common(topk)]
    X={k:vecs(B[k],feature,vocab) for k in B if len(B[k])}
    return X
def attribute_fast(X,group_of):
    texts=list(X); per={}; conf=Counter()
    for t in texts:
        tr=[k for k in texts if k!=t]; gs={group_of(k) for k in tr}
        if len(gs)<2: continue
        Xtr=np.vstack([X[k] for k in tr]); Ltr=np.concatenate([[k]*len(X[k]) for k in tr])
        mu=Xtr.mean(0); sd=Xtr.std(0)+1e-9; Ztr=(Xtr-mu)/sd
        G=np.array([group_of(k) for k in Ltr]); cent={g:Ztr[G==g].mean(0) for g in gs}
        Z=(X[t]-mu)/sd
        pred=[min(cent,key=lambda g:np.linalg.norm(z-cent[g])) for z in Z]
        truth=group_of(t); per[t]=float(np.mean([p==truth for p in pred]))
        for p in pred: conf[(truth,p)]+=1
    gs=sorted({group_of(t) for t in per})
    rec={g: conf[(g,g)]/max(1,sum(conf[(g,h)] for h in gs)) for g in gs}
    return {'balanced':float(np.mean(list(rec.values()))),'recalls':rec,'per_text':per,
            'block_acc':sum(conf[(g,g)] for g in gs)/max(1,sum(conf.values())),'confusion':dict(conf)}
def perm_null(X,labels,n=200,seed=0):
    rng=np.random.default_rng(seed); texts=list(X); labs=[labels[t] for t in texts]; out=[]
    for _ in range(n):
        m=dict(zip(texts,rng.permutation(labs)))
        out.append(attribute_fast(X,lambda k:m[k])['balanced'])
    return np.array(out)
