"""CONTROL-01 (sealed design; Lee 2026-12-10 10:36 "yes, lets run it").
Question: is the separation of experiential from literary reference applied to revelation and not to the rest of Paul's Septuagint rewriting?
Reader of record: Henry Alford, The Greek Testament, vols 2-4 (1856-1874; public domain; alexanarch corpus alford-greek-testament, OCR). One commentator,
covering all 21 letters; chosen because seated, public, verse-by-verse, and standard in the English tradition. Other commentators not run (declared).

Sets (Paul's 13 letters only; catholic loci reported separately):
  REV  = the census loci (census.json) in Paul.
  CTRL = Paul verses with STRATUM-02 score >= 2 (lxxstratum.json; shared rare stem pairs with one Septuagint verse, null 1.1%) that also carry an
         experience lemma (MACULA): ἐπαγγέλλομαι ἐπαγγελία λογίζομαι καλέω κλῆσις λέγω εἶπον φημί ῥῆμα χρηματίζω ὁράω ἀκούω φανερόω γνωρίζω;
         plus the Abraham passages Rom 4:1-25, Gal 3:6-18, Gal 4:21-31 entire. REV loci removed from CTRL.
  REV-RW = REV loci whose verse or a neighbour (±1) has STRATUM-02 score >= 2 (revelation where rewriting is detectable).
Note extraction: verse-note markers "N.]" in the OCR, aligned to the expected verse sequence of each volume (from the Nestle 1904 text) by longest
  common subsequence; the note for a verse is every segment opened by a marker bearing its number, between its matched marker and the next
  matched marker, each segment running to the next marker of any kind (max 6,000 characters). Unaligned verses: no note.
  Alignment validated on one known point before the run (Gal 1:12 note at vol. 3 line ~7603).
Codes per note (case-insensitive regex; counted as present/absent):
  OT   (written source named): an OT book abbreviation followed by a roman-numeral chapter (Gen. Exod. Lev. Num. Deut. Josh. Judg. Sam. Kings Chron.
       Ezra Neh. Job Ps. Psa. Prov. Eccl. Isa. Jer. Lam. Ezek. Dan. Hos. Joel Amos Obad. Jonah Mic. Nah. Hab. Zeph. Hagg. Zech. Mal. Sir. Wisd. Macc.),
       or LXX / Sept. / O. T. / Old Test / quoted / quotation / citation / cited / Scripture / written.
  EXP  (experience): vision, ecsta, trance, conversion, converted, Damascus, Arabia, inward, inner, immediate, direct(ly), personal, experience,
       appearance, appeared, spiritual communication, heaven opened.
  ACTS: "Acts" followed by a roman numeral.   CHRON: "A.D." with a number, or "Chron".
Measures: for each set, share of notes with OT; with EXP; with EXP and no OT; with ACTS; with CHRON. Contrast REV vs CTRL and REV-RW vs CTRL:
  difference in shares, Fisher exact two-sided p. Prediction (from Lee's ruling): CTRL notes name the written source far more often than REV notes,
  and EXP-without-OT is concentrated in REV, including REV-RW. Reported whatever the result; the note excerpts are saved with line numbers for reading.
"""
import re,json,csv,math,pathlib,collections,sys
A=pathlib.Path('/home/claude/repos/alexanarch/data/corpora/alford-greek-testament/text')
G=pathlib.Path('/home/claude/repos/alexanarch/data/corpora/gnt-nestle1904/text')
M='/home/claude/repos/alexanarch/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv'
P=pathlib.Path(__file__).resolve().parent.parent
VOL={'greektestamentwi02alfo.ocr.txt':['Acts','Rom','1Cor','2Cor'],
     'greektestamentwi03alfo.ocr.txt':['Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm'],
     'greektestamentwi04alfo.ocr.txt':['Heb','Jas','1Pet','2Pet','1John','2John','3John','Jude','Rev']}
PAUL=['Rom','1Cor','2Cor','Gal','Eph','Phil','Col','1Thess','2Thess','1Tim','2Tim','Titus','Phlm']
MAC={'ROM':'Rom','1CO':'1Cor','2CO':'2Cor','GAL':'Gal','EPH':'Eph','PHP':'Phil','COL':'Col','1TH':'1Thess','2TH':'2Thess','1TI':'1Tim','2TI':'2Tim','TIT':'Titus','PHM':'Phlm',
     'HEB':'Heb','JAS':'Jas','1PE':'1Pet','2PE':'2Pet','1JN':'1John','2JN':'2John','3JN':'3John','JUD':'Jude'}
def expected(books):
    out=[]
    for b in books:
        for l in (G/(b+'.txt')).read_text(encoding='utf-8').splitlines():
            if '\t' in l:
                r=l.split('\t')[0]; c,v=r.split(' ',1)[1].split(':'); out.append((b,int(c),int(v)))
    return out
def lcs(obs,exp):
    n,m=len(obs),len(exp); prev=[0]*(m+1); back=[]
    for i in range(1,n+1):
        cur=[0]*(m+1); o=obs[i-1][1]; row=bytearray(m+1)
        for j in range(1,m+1):
            if o==exp[j-1][2] and prev[j-1]+1>=max(prev[j],cur[j-1]): cur[j]=prev[j-1]+1; row[j]=0
            elif prev[j]>=cur[j-1]: cur[j]=prev[j]; row[j]=1
            else: cur[j]=cur[j-1]; row[j]=2
        back.append(row); prev=cur
    i,j=n,m; pairs=[]
    while i>0 and j>0:
        d=back[i-1][j]
        if d==0 and obs[i-1][1]==exp[j-1][2]: pairs.append((obs[i-1],exp[j-1])); i-=1; j-=1
        elif d==1: i-=1
        else: j-=1
    return pairs[::-1]
NOTES={}
for f,books in VOL.items():
    L=(A/f).read_text(encoding='utf-8',errors='ignore').split('\n')
    obs=[(i,int(m.group(1))) for i,l in enumerate(L) for m in re.finditer(r'(?<![\d\w.,])(\d{1,2})\s?\.\s?\]',l)]
    ex=expected(books); pr=lcs(obs,ex)
    starts=sorted({i for i,_ in obs}); nxt=lambda i: next((j for j in starts if j>i),min(len(L),i+150))
    for k,((li,_),(b,c,v)) in enumerate(pr):
        lim=pr[k+1][0][0] if k+1<len(pr) else min(len(L),li+150)
        segs=[i for i,n in obs if li<=i<lim and n==v] or [li]
        txt='\n'.join('\n'.join(L[i:max(nxt(i),i+1)]) for i in sorted(set(segs)))[:6000]
        NOTES[f'{b} {c}:{v}']={'file':f,'line':li+1,'end':lim,'segments':[i+1 for i in sorted(set(segs))],'text':txt}
if len(sys.argv)>1 and sys.argv[1]=='--check':
    n=NOTES.get('Gal 1:12'); print('Gal 1:12', n and (n['file'],n['segments'])); print(n['text'][:300]); print({b:sum(1 for k in NOTES if k.startswith(b+' ')) for books in VOL.values() for b in books}); sys.exit()
EXPL={'ἐπαγγέλλομαι','ἐπαγγελία','λογίζομαι','καλέω','κλῆσις','λέγω','εἶπον','φημί','ῥῆμα','χρηματίζω','ὁράω','ἀκούω','φανερόω','γνωρίζω'}
csv.field_size_limit(10**9); exp=collections.defaultdict(bool)
for r in csv.DictReader(open(M),delimiter='\t'):
    b=r['ref'].split()[0]
    if b in MAC and r['lemma'] in EXPL: exp[MAC[b]+' '+r['ref'].split()[1].split('!')[0]]=True
S=json.load(open(P/'lxxstratum.json'))['verses']; sc=lambda k: S.get(k,{}).get('score',0)
C=json.load(open(P/'census.json'))
rows=C if isinstance(C,list) else C.get('loci',C.get('rows',[]))
def norm(ref):
    b,cv=ref.split(' ',1); return MAC.get(b,b)+' '+cv
REV=sorted({norm(r['ref']) for r in rows})
def nb(k,d):
    b,cv=k.split(' ',1); c,v=cv.split(':'); return f'{b} {c}:{int(v)+d}'
CTRL={k for k in S if k.split(' ')[0] in PAUL and S[k]['score']>=2 and exp[k]}
for b,c,lo,hi in [('Rom',4,1,25),('Gal',3,6,18),('Gal',4,21,31)]:
    CTRL|={f'{b} {c}:{v}' for v in range(lo,hi+1)}
CTRL-=set(REV)
REVP=[k for k in REV if k.split(' ')[0] in PAUL]; REVC=[k for k in REV if k.split(' ')[0] not in PAUL]
REVRW=[k for k in REVP if max(sc(k),sc(nb(k,-1)),sc(nb(k,1)))>=2]
PAT={'OT':re.compile(r"\b(Gen|Exod|Ex|Lev|Num|Deut|Josh|Judg|Sam|Kings|Chron|Ezra|Neh|Job|Ps|Psa|Prov|Eccl|Isa|Jer|Lam|Ezek|Dan|Hos|Joel|Amos|Obad|Jonah|Mic|Nah|Hab|Zeph|Hagg|Zech|Mal|Sir|Wisd|Macc)\.?\s+[ivxlcl]+\.|\bLXX\b|\bSept\b|\bO\.\s?T\.|Old\s+Test|\bquot(ed|ation)|\bcit(ed|ation)|Scripture|\bwritten\b",re.I),
     'EXP':re.compile(r"vision|ecsta|trance|conver(sion|ted)|Damascus|Arabia|inward|\binner\b|immediate|\bdirect(ly)?\b|personal|experience|appear(ance|ed)|spiritual communication|heaven opened",re.I),
     'ACTS':re.compile(r"\bActs\s+[ivxlc]+\b",re.I),'CHRON':re.compile(r"\bA\.\s?D\.\s?\d|\bChron\b",re.I)}
def code(k):
    n=NOTES.get(k)
    if not n: return None
    t=n['text']; d={c:bool(p.search(t)) for c,p in PAT.items()}; d['EXPnoOT']=d['EXP'] and not d['OT']; return d
def fisher(a,b,c,d):
    from math import comb
    n=a+b+c+d; r1=a+b; c1=a+c; p0=comb(r1,a)*comb(n-r1,c1-a)
    return min(1.0,sum(comb(r1,x)*comb(n-r1,c1-x) for x in range(max(0,c1-(n-r1)),min(r1,c1)+1) if comb(r1,x)*comb(n-r1,c1-x)<=p0*(1+1e-9))/comb(n,c1))
def summ(keys):
    cs=[code(k) for k in keys]; cs=[c for c in cs if c]; out={'loci':len(keys),'with_note':len(cs)}
    for c in ['OT','EXP','EXPnoOT','ACTS','CHRON']: out[c]=[sum(x[c] for x in cs),len(cs)]
    return out
R={'sets':{'REV_paul':summ(REVP),'REV_rewriting':summ(REVRW),'CTRL':summ(sorted(CTRL)),'REV_catholic':summ(REVC)},'contrasts':{}}
for a in ['REV_paul','REV_rewriting']:
    for c in ['OT','EXP','EXPnoOT','ACTS','CHRON']:
        x=R['sets'][a][c]; y=R['sets']['CTRL'][c]
        R['contrasts'][f'{a} vs CTRL {c}']={'a':x,'ctrl':y,'diff':round(x[0]/max(1,x[1])-y[0]/max(1,y[1]),3),'p':round(fisher(x[0],x[1]-x[0],y[0],y[1]-y[0]),4)}
R['loci']={k:{'set':('REV' if k in REV else 'CTRL'),'rewriting':(k in REVRW),'stratum':sc(k),'code':code(k),'note':(NOTES[k]['file']+':'+str(NOTES[k]['line'])+'-'+str(NOTES[k]['end'])) if k in NOTES else None} for k in REV+sorted(CTRL)}
json.dump(R,open(pathlib.Path(__file__).parent/'control-results.json','w'),ensure_ascii=False,indent=1)
with open(pathlib.Path(__file__).parent/'control-notes.txt','w') as fo:
    for k in REV+sorted(CTRL):
        if k in NOTES: fo.write(f"==== {k} [{'REV' if k in REV else 'CTRL'}] {NOTES[k]['file']}:{NOTES[k]['line']}\n{NOTES[k]['text'][:2500]}\n\n")
print(json.dumps(R['sets'],indent=1)); print(json.dumps(R['contrasts'],indent=1,ensure_ascii=False))
