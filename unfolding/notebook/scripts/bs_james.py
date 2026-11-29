import sys,collections,itertools
from rel import *
ROWS={'James':['JAS'],'Peter':['1PE','2PE'],'John':['1JO','2JO','3JO'],'Jude':['JUDE'],'Hebrews':['HEB'],'to persons':['1TI','2TI','TIT','PHM']}
COLS={'Corinthians':['1CO','2CO'],'Ephesians':['EPH'],'Philippians':['PHP'],'Colossians':['COL'],'Galatians':['GA'],'Thessalonians':['1TH','2TH'],'Romans':['RO']}
REV={'Ephesus':(2,1,2,7),'Smyrna':(2,8,2,11),'Pergamum':(2,12,2,17),'Thyatira':(2,18,2,29),'Sardis':(3,1,3,6),'Philadelphia':(3,7,3,13),'Laodicea':(3,14,3,22)}
keyl=collections.defaultdict(set)
for l in LEM:
    for f in FAM[l]: keyl[f].add(l)
def fid(l):
    c=[f for f in FAM[l] if len(keyl[f])>1 and len(f)>=3]
    return min(c,key=lambda f:(len(f),f)) if c else ST[l]
FID={l:fid(l) for l in LEM}
VF={v:sorted({FID[l] for l in ls}) for v,ls in V.items()}
vff=collections.Counter(f for v in VF for f in VF[v])
RARE=int(sys.argv[1]) if len(sys.argv)>1 else 60; EXC=int(sys.argv[2]) if len(sys.argv)>2 else 8
pairs=collections.defaultdict(set)
for v,F in VF.items():
    F=[f for f in F if vff[f]<=RARE]
    for a,b in itertools.combinations(F,2): pairs[(a,b)].add(v)
def inrev(v,r): return v[0]=='RE' and (r[0],r[1])<=v[1]<=(r[2],r[3])
def sel(spec): return (lambda v: v[0] in spec) if isinstance(spec,list) else (lambda v: inrev(v,spec))
def H(A,B):
    fa,fb=sel(A),sel(B); out=[]
    for p,vs in pairs.items():
        if len(vs)<=EXC and any(fa(v) for v in vs) and any(fb(v) for v in vs): out.append((p,sorted(vs)))
    return out
def table(rows):
    M={(r,c):len(H(rs,cs)) for r,rs in rows.items() for c,cs in COLS.items()}
    R={r:sum(M[r,c] for c in COLS) for r in rows}; C={c:sum(M[r,c] for r in rows) for c in COLS}; T=sum(R.values())
    print('%-13s'%''+''.join('%14s'%c for c in COLS))
    for r in rows:
        print('%-13s'%r+''.join('%7d %5.2f '%(M[r,c],(M[r,c]/(R[r]*C[c]/T)) if R[r]*C[c] else 0) for c in COLS))
    return M,R,C,T
print('RARE<=%d verses, pair in <=%d verses NT-wide'%(RARE,EXC)); print('OUTER positions x Paul\'s churches: count, ratio to expectation')
M1=table(ROWS); print('\nREVELATION\'s seven letters x Paul\'s churches'); M2=table(REV)
if len(sys.argv)<=3:
    for name,A in [('James',ROWS['James']),('Smyrna',REV['Smyrna'])]:
        for c in ['Romans','Galatians','Philippians']:
            h=H(A,COLS[c]); print('\n%s x %s: %d hooks'%(name,c,len(h)))
            for p,vs in sorted(h,key=lambda x:len(x[1]))[:14]: print('   ',p,[ '%s %d:%d'%(v[0],*v[1]) for v in vs])
