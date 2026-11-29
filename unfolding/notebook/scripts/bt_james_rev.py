import sys,collections,itertools,json,re
from rel import *
SEC=[('ch.1',(1,1,1,20)),('Ephesus',(2,1,2,7)),('Smyrna',(2,8,2,11)),('Pergamum',(2,12,2,17)),('Thyatira',(2,18,2,29)),('Sardis',(3,1,3,6)),('Philadelphia',(3,7,3,13)),('Laodicea',(3,14,3,22)),('4-5',(4,1,5,14)),('6-7',(6,1,7,17)),('8-9',(8,1,9,21)),('10-11',(10,1,11,19)),('12-14',(12,1,14,20)),('15-16',(15,1,16,21)),('17-18',(17,1,18,24)),('19-20',(19,1,20,15)),('21-22',(21,1,22,21))]
def sec(k):
    for n,r in SEC:
        if (r[0],r[1])<=k<=(r[2],r[3]): return n
EPI=['JAS','1PE','2PE','1JO','JUDE','HEB','RO','1CO','2CO','GA','EPH','PHP','COL','1TH','2TH','1TI','2TI','TIT']
keyl=collections.defaultdict(set)
for l in LEM:
    for f in FAM[l]: keyl[f].add(l)
def fid(l):
    c=[f for f in FAM[l] if len(keyl[f])>1 and len(f)>=3]
    return min(c,key=lambda f:(len(f),f)) if c else ST[l]
FID={l:fid(l) for l in LEM}
VF={v:sorted({FID[l] for l in ls}) for v,ls in V.items()}
vff=collections.Counter(f for v in VF for f in VF[v])
pairs=collections.defaultdict(set); occ=collections.defaultdict(set)
for v,F in VF.items():
    for f in F: occ[f].add(v)
    R=[f for f in F if vff[f]<=60]
    for a,b in itertools.combinations(R,2): pairs[(a,b)].add(v)
def hooksA(b):
    return [(p,sorted(vs)) for p,vs in pairs.items() if len(vs)<=8 and any(v[0]==b for v in vs) and any(v[0]=='RE' for v in vs)]
def hooksB(b):
    return [((f,),sorted(vs)) for f,vs in occ.items() if len(vs)<=8 and any(v[0]==b for v in vs) and any(v[0]=='RE' for v in vs)]
def table(fn,label):
    M=collections.Counter()
    for b in EPI:
        for p,vs in fn(b):
            for s in {sec(v[1]) for v in vs if v[0]=='RE'}: M[b,s]+=1
    R={b:sum(M[b,s] for s,_ in SEC) for b in EPI}; C={s:sum(M[b,s] for b in EPI) for s,_ in SEC}; T=sum(R.values())
    print(label,'James row: count, ratio to expectation; and verses in section')
    for s,r in SEC:
        nv=len([v for v in VF if v[0]=='RE' and sec(v[1])==s])
        print('  %-13s %3d  %5.2f   (%d verses; all epistles %d)'%(s,M['JAS',s],(M['JAS',s]/(R['JAS']*C[s]/T)) if R['JAS']*C[s] else 0,nv,C[s]))
    print('  James total',R['JAS'],'; in the seven letters',sum(M['JAS',s] for s,_ in SEC[1:8]),'; in Smyrna',M['JAS','Smyrna'])
    return M
MA=table(hooksA,'A pairs.'); MB=table(hooksB,'B singles.')
d=json.load(open('../../james/derivation.json'))
def rng(s):
    out=set()
    for part in re.split(r'[;,]\s*',s.replace('Jas ','')):
        m=re.match(r'(\d+):(\d+)(?:[–-](\d+))?',part.strip())
        if m:
            c,a=int(m.group(1)),int(m.group(2)); b=int(m.group(3) or a); out|={(c,k) for k in range(a,b+1)}
    return out
RES={x['topic']:rng(x['ref']) for x in d['residue']['items']}; DER=set().union(*[rng(x) for x in d['coverage']['derived_pericopes']])
print('\nALL hooks James x Revelation (A then B), with James verse class')
got=collections.defaultdict(list)
for kind,fn in (('A',hooksA),('B',hooksB)):
    for p,vs in sorted(fn('JAS'),key=lambda x:(len(x[1]),x[0])):
        jv=[v[1] for v in vs if v[0]=='JAS']; rv=[v[1] for v in vs if v[0]=='RE']; others=[v for v in vs if v[0] not in('JAS','RE')]
        cls=[t for t,S in RES.items() if any(v in S for v in jv)]; c='RESIDUE:'+cls[0] if cls else ('derived' if any(v in DER for v in jv) else 'neither')
        outside=[k for k in rv if sec(k)!='Smyrna']
        if cls and outside: got[cls[0]].append((p,jv,outside))
        print(' ',kind,p,['%d:%d'%k for k in jv],'| Rev',['%d:%d'%k for k in rv],'|',['%s %d:%d'%(v[0],*v[1]) for v in others],'|',c)
print('\nresidue items with a hook outside Smyrna:',{k:len(v) for k,v in got.items()},'of',list(RES))
