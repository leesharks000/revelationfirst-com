"""STRATUM-02b: phrase-level reuse. Stem stream = words >=4 letters, first five letters, accents dropped. A verse shares a phrase with a Septuagint verse
if they share an adjacent stem pair not common in the Septuagint (pair in <=50 LXX verses). Score = max over LXX verses of shared pairs.
Calibration: positives (quotation-formula verse + next, in Paul) recall; null: Aeschines cut to pieces of the same word-length distribution as Paul's verses."""
import re,json,unicodedata,pathlib,collections,random
C=pathlib.Path('/home/claude/repos/alexanarch/data/corpora')
def st(s):
    s=unicodedata.normalize('NFD',s);s=''.join(c for c in s if not unicodedata.combining(c)).lower().replace('ς','σ')
    return [w[:5] for w in re.findall(r'[α-ω]+',s) if len(w)>=4]
def pairs(s):
    t=st(s); return {(t[i],t[i+1]) for i in range(len(t)-1)}
def verses(p):
    for l in p.read_text(encoding='utf-8',errors='ignore').splitlines():
        if '\t' in l: r,t=l.split('\t',1); yield r,t
LXV=[]
for p in sorted((C/'lxx-swete/text').glob('*.txt')):
    for r,t in verses(p): LXV.append((p.stem+':'+r,pairs(t)))
df=collections.Counter(x for _,ps in LXV for x in ps)
inv=collections.defaultdict(list)
for i,(_,ps) in enumerate(LXV):
    for x in ps:
        if df[x]<=50: inv[x].append(i)
def best(ps):
    sc=collections.Counter()
    for x in ps:
        for i in inv.get(x,()): sc[i]+=1
    if not sc: return 0,None,[]
    i,v=sc.most_common(1)[0]; return v,LXV[i][0],sorted(' '.join(x) for x in ps&LXV[i][1])
PAUL=['Rom','1Cor','2Cor','Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm']
OTH=['Heb','Jas','1Pet','2Pet','1John','2John','3John','Jude']
rows={};lens=[]
for b in PAUL+OTH+['Rev']:
    for r,t in verses(C/'gnt-nestle1904/text'/(b+'.txt')):
        sc,ref,sh=best(pairs(t)); rows[r]={'book':b,'score':sc,'lxx':ref,'shared':sh,'text':t}
        if b in PAUL: lens.append(len(t.split()))
keys=list(rows);pos=set()
for k,r in enumerate(keys):
    if rows[r]['book'] in PAUL and re.search(r'γέγραπται|ἡ γραφή|γεγραμμένον|γεγραμμένος',rows[r]['text']):
        pos.add(r)
        if k+1<len(keys) and rows[keys[k+1]]['book']==rows[r]['book']: pos.add(keys[k+1])
words=[]
for p in sorted((C/'aeschines/text').glob('*.txt')): words+=re.findall(r'\S+',p.read_text(encoding='utf-8',errors='ignore'))
random.seed(1);null=[];i=0
while i<len(words)-60:
    L=random.choice(lens); null.append(best(pairs(' '.join(words[i:i+L])))[0]); i+=L
res={'null_pieces':len(null)}
for th in (1,2,3):
    fp=sum(s>=th for s in null)/len(null); rec=sum(rows[r]['score']>=th for r in pos)/len(pos)
    res[th]={'null_rate':round(fp,4),'quotation_recall':round(rec,3),
      'paul':[sum(rows[r]['score']>=th for r in rows if rows[r]['book'] in PAUL),2031],
      'others':[sum(rows[r]['score']>=th for r in rows if rows[r]['book'] in OTH),735],
      'rev':[sum(rows[r]['score']>=th for r in rows if rows[r]['book']=='Rev'),405],
      'by_book':{b:sum(rows[r]['score']>=th for r in rows if rows[r]['book']==b) for b in PAUL+OTH+['Rev']}}
res['positives']=len(pos);res['missed_at_1']=[r for r in sorted(pos) if rows[r]['score']<1]
res['verses']={r:{k:v for k,v in rows[r].items() if k!='text'} for r in rows if rows[r]['score']>=1}
json.dump(res,open('lxxstratum.json','w'),ensure_ascii=False,indent=0)
for th in (1,2,3): print(th,{k:v for k,v in res[th].items() if k!='by_book'}); print('  ',res[th]['by_book'])
print(len(pos),res['missed_at_1'][:40])
