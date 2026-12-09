import csv, math, collections, itertools
csv.field_size_limit(10**8)
V=collections.defaultdict(set)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv',encoding='utf-8'),delimiter='\t'):
    if r['class'] not in ('noun','verb','adj','adv') or r['type']=='proper': continue
    bk,cv=r['ref'].split('!')[0].split()
    for d in r['ln'].split(): V[(bk,cv)].add(d)
NV=len(V); df=collections.Counter(x for s in V.values() for x in s); idf={x:math.log(NV/n) for x,n in df.items()}
key=lambda cv: tuple(map(int,cv.split(':')))
REV=sorted([k[1] for k in V if k[0]=='REV'],key=key)
OUT=[cv for cv in REV if not ((2,1)<=key(cv)<=(3,22))]
CH=[((2,1),(2,7)),((2,8),(2,11)),((2,12),(2,17)),((2,18),(2,29)),((3,1),(3,6)),((3,7),(3,13)),((3,14),(3,22))]
REFR={'2:29','3:6','3:13','3:22'}
SEV={'seals':[((6,1),(6,2)),((6,3),(6,4)),((6,5),(6,6)),((6,7),(6,8)),((6,9),(6,11)),((6,12),(7,17)),((8,1),(8,5))],
     'trumpets':[((8,7),(8,7)),((8,8),(8,9)),((8,10),(8,11)),((8,12),(8,13)),((9,1),(9,12)),((9,13),(11,14)),((11,15),(11,19))],
     'bowls':[((16,2),(16,2)),((16,3),(16,3)),((16,4),(16,7)),((16,8),(16,9)),((16,10),(16,11)),((16,12),(16,16)),((16,17),(16,21))]}
def top(cv,k=20):
    s={o:sum(idf[x] for x in V[('REV',cv)]&V[('REV',o)]) for o in OUT}
    return sorted(OUT,key=lambda o:(-s[o],key(o)))[:k]
chv=[[cv for cv in REV if lo<=key(cv)<=hi and cv not in REFR] for lo,hi in CH]
T={cv:top(cv) for vs in chv for cv in vs}
names=['Eph','Smy','Per','Thy','Sar','Phi','Lao']
for sname,units in SEV.items():
    def unit(o):
        for j,(lo,hi) in enumerate(units):
            if lo<=key(o)<=hi: return j
        return None
    cnt=[[0]*7 for _ in range(7)]
    for i,vs in enumerate(chv):
        for cv in vs:
            for o in T[cv]:
                j=unit(o)
                if j is not None: cnt[i][j]+=1
    G=sum(map(sum,cnt)); row=[sum(r) for r in cnt]; col=[sum(cnt[i][j] for i in range(7)) for j in range(7)]
    res=[[(cnt[i][j]-row[i]*col[j]/G)/math.sqrt(row[i]*col[j]/G) if row[i] and col[j] else 0 for j in range(7)] for i in range(7)]
    diag=sum(res[i][i] for i in range(7)); vals=sorted(sum(res[i][p[i]] for i in range(7)) for p in itertools.permutations(range(7)))
    rk=sum(1 for v in vals if v>=diag-1e-9)
    print(f'== churches x {sname}: hits {G}; diagonal {diag:.2f} rank {rk}/5040')
    print('      '+' '.join(f'{j+1:>6}' for j in range(7)))
    for i in range(7): print(f'{names[i]:>5} '+' '.join(f'{res[i][j]:6.2f}' for j in range(7)))
