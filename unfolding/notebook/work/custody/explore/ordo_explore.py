import csv, math, collections, itertools, json, random
csv.field_size_limit(10**8)
V = collections.defaultdict(set)
for r in csv.DictReader(open('/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv', encoding='utf-8'), delimiter='\t'):
    if r['class'] not in ('noun','verb','adj','adv') or r['type']=='proper': continue
    bk, cv = r['ref'].split('!')[0].split()
    for d in r['ln'].split(): V[(bk,cv)].add(d)
NV=len(V); df=collections.Counter(x for s in V.values() for x in s); idf={x:math.log(NV/n) for x,n in df.items()}
REV=sorted([k for k in V if k[0]=='REV'], key=lambda k: tuple(map(int,k[1].split(':'))))
def seg(k):
    c,v=map(int,k[1].split(':'))
    CH=[(2,1,2,7),(2,8,2,11),(2,12,2,17),(2,18,2,29),(3,1,3,6),(3,7,3,13),(3,14,3,22)]
    for i,(a,b,cc,d) in enumerate(CH):
        if (a,b)<=(c,v)<=(cc,d): return i
    return 7  # outside the seven letters
segs=[seg(k) for k in REV]
# inverted index for speed
inv=collections.defaultdict(list)
for j,k in enumerate(REV):
    for x in V[k]: inv[x].append(j)
UNITS={'Corinth':['1CO','2CO'],'Ephesus':['EPH'],'Philippi':['PHP'],'Colossae':['COL'],'Galatia':['GAL'],'Thessalonica':['1TH','2TH'],'Rome':['ROM'],
 'James':['JAS'],'Peter':['1PE','2PE'],'John':['1JN','2JN','3JN'],'Jude':['JUD'],'Hebrews':['HEB'],
 'Matthew':['MAT'],'Mark':['MRK'],'Luke':['LUK'],'GJohn':['JHN'],'Acts':['ACT'],'Pastorals+Phm':['1TI','2TI','TIT','PHM']}
rows={}
for u,bs in UNITS.items():
    cnt=[0]*8
    for k in V:
        if k[0] not in bs: continue
        sc=collections.Counter()
        for x in V[k]:
            for j in inv[x]: sc[j]+=idf[x]
        for j,_ in sc.most_common(20): cnt[segs[j]]+=1
    rows[u]=cnt
G=sum(sum(r) for r in rows.values()); col=[sum(rows[u][i] for u in rows) for i in range(8)]
res={u:[(rows[u][i]-sum(rows[u])*col[i]/G)/math.sqrt(sum(rows[u])*col[i]/G) for i in range(8)] for u in rows}
CH=['Eph','Smy','Per','Thy','Sar','Phi','Lao','out']
print('unit'.ljust(14),' '.join(c.rjust(6) for c in CH))
for u in rows: print(u.ljust(14),' '.join(f'{x:6.2f}' for x in res[u]),' n',sum(rows[u]))
W=['Corinth','Ephesus','Philippi','Colossae','Galatia','Thessalonica','Rome']
M=[[res[w][i] for i in range(7)] for w in W]
diag=sum(M[i][i] for i in range(7)); anti=sum(M[i][6-i] for i in range(7))
perms=list(itertools.permutations(range(7)))
vals=sorted(sum(M[i][p[i]] for i in range(7)) for p in perms)
rk=lambda v: sum(1 for x in vals if x>=v-1e-9)
print('diagonal',round(diag,2),'rank',rk(diag),'of',len(vals),'| anti-diagonal',round(anti,2),'rank',rk(anti))
best=max(perms,key=lambda p: sum(M[i][p[i]] for i in range(7))); print('best',[ (W[i],CH[best[i]]) for i in range(7)])
json.dump({'rows':rows,'res':res},open('/tmp/ex/ordo.json','w'))
