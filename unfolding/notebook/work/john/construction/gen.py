import re,json,collections
exec(open('construction/rows.py').read())
JV={}
for l in open('../../../../../alexanarch/data/corpora/gnt-nestle1904/text/John.txt'):
    if '\t' in l:
        r=l.split('\t')[0][5:]; c,v=map(int,r.split(':')); JV.setdefault(c,[]).append(v)
def expand(s):
    out=set(); cur=None
    for part in re.split(r'[,;]\s*',s):
        part=part.strip()
        m=re.match(r'(?:(\d+):)?(\d+)(?:–(?:(\d+):)?(\d+))?$',part)
        if not m: continue
        c=int(m.group(1)) if m.group(1) else cur; cur=c
        v1=int(m.group(2))
        if m.group(4):
            c2=int(m.group(3)) if m.group(3) else c; v2=int(m.group(4))
            if c2==c: out|={(c,v) for v in range(v1,v2+1)}
            else:
                out|={(c,v) for v in JV[c] if v>=v1}; out|={(c2,v) for v in range(1,v2+1)}
        else: out.add((c,v1))
    return out
der=set(); bycls=collections.defaultdict(set)
for r in R:
    e=expand(r[2]); der|=e; bycls[r[7]]|=e
inst=set()
for k,locs in json.load(open('construction/johnre.json')).items():
    for j,_ in locs:
        c,v=map(int,j.split(':')); inst.add((c,v))
total=sum(len(v) for v in JV.values())
res={'total':total,'der':len(der),'inst':len(inst),'union':len(der|inst),
 'cls':{k:len(v) for k,v in bycls.items()},
 'Rreach':len(bycls['R']),'GAreach':len(bycls['G']|bycls['A']),
 'bych':{c:(len(JV[c]),len({x for x in der if x[0]==c}),len({x for x in der|inst if x[0]==c})) for c in JV}}
json.dump(res,open('construction/reach.json','w'))
print(json.dumps(res))
# tables
CL={'G':'Generable','A':'Synoptic analogue','S':'Synoptic-assisted','R':'Synoptic-required'}
units=[]; 
for r in R:
    if not units or units[-1][0]!=r[0]: units.append((r[0],[]))
    units[-1][1].append(r)
md=[]
n=0
for u,rows in units:
    md.append(f"@@UNIT {u}@@\n\n| # | Revelation | John | Thomas, layer, Synoptic | Move | Class | Standing |\n|---|---|---|---|---|---|---|")
    for r in rows:
        n+=1
        rv=f"{r[1]}: {r[3]}" if r[1]!='—' else '—'
        md.append(f"| {n} | {rv} | {r[2]}: {r[4]} | {r[5]} | {r[6]} | {CL[r[7]]} | {r[8]} |")
    md.append('')
open('construction/units.md','w').write('\n'.join(md))
