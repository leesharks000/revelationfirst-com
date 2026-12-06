import re,unicodedata,glob,collections,json
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn').replace('ς','σ')
V=[]
for f in sorted(glob.glob('*.txt')):
    for l in open(f):
        if '\t' in l:
            r,t=l.rstrip('\n').split('\t',1); b=r.rsplit(' ',1)[0]
            V.append((b,r,re.findall(r'[α-ω]+',strip(t))))
freq=collections.Counter(w for _,_,ws in V for w in ws); top={w for w,_ in freq.most_common(150)}
where=collections.defaultdict(set); loc=collections.defaultdict(list)
for b,r,ws in V:
    for i in range(len(ws)-2):
        g=tuple(ws[i:i+3])
        if any(w not in top for w in g): where[g].add(b); loc[g].append(r)
SYN={'Matt','Mark','Luke'}
out=collections.defaultdict(list)
for g,bs in where.items():
    if 'John' in bs and bs<= SYN|{'John'} and len(bs)>1:
        for r in loc[g]:
            if r.startswith('John'): out[r].append(' '.join(g))
    if bs=={'John','Rev'}:
        for r in loc[g]:
            if r.startswith('John'): out['RE:'+r].append(' '.join(g))
syn={r:v for r,v in out.items() if not r.startswith('RE:')}
re_={r[3:]:v for r,v in out.items() if r.startswith('RE:')}
bych=collections.Counter(int(r.split()[1].split(':')[0]) for r in syn)
rech=collections.Counter(int(r.split()[1].split(':')[0]) for r in re_)
print('John verses with a rare 3-gram shared only with the Synoptics:',len(syn))
print('John verses with a rare 3-gram shared only with Revelation:',len(re_))
print('ch syn re'); [print(c,bych[c],rech[c]) for c in range(1,22)]
json.dump({'syn':syn,'re':re_},open('construction/synshared.json','w'),ensure_ascii=False,indent=0)
for r in sorted(syn,key=lambda x:(int(x.split()[1].split(':')[0]),int(x.split(':')[1]))): print(r,'|',' / '.join(syn[r][:3]))
