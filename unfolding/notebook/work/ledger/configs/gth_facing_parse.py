import re,sys,collections
D='.'
greek=collections.OrderedDict()
for i in range(1,7):
    t=open(f'{D}/GTH-RECON-0{i}.md').read()
    for m in re.finditer(r'^## \d+\. (Prologue|Subscript|Logion (\d+)[^\n]*)\n(.*?)(?=^## |\Z)',t,re.M|re.S):
        head,num,body=m.group(1),m.group(2),m.group(3)
        key='Prologue' if head=='Prologue' else 'Subscript' if head=='Subscript' else num
        if head.startswith('Logion 30'): key='30'
        paras=[]
        for p in body.strip().split('\n\n'):
            p=p.strip()
            if not p or p.startswith('-') or p.startswith('|') or p.startswith('**') and not re.search(r'[Ͱ-Ͽἀ-῿]',p[:40]): 
                if paras: break
                continue
            if not re.search(r'[Ͱ-Ͽἀ-῿]',p): 
                if paras: break
                continue
            paras.append(p)
        if key in greek: print('DUP',key,i,file=sys.stderr); continue
        greek[key]=(paras,i)
eng={}
t=open(f'{D}/GTH-ENG-01.md').read()
sec=t.split('## 1. The text')[1].split('## 2.')[0]
for m in re.finditer(r'^\*\*(Prologue|Subscript|\d+)\*\* \(([^)]*)\)\. (.*?)(?=^\*\*(?:Prologue|Subscript|\d+)\*\* \(|\Z)',sec,re.M|re.S):
    eng[m.group(1)]=(m.group(2),m.group(3).strip())
order=['Prologue']+[str(n) for n in range(1,115)]+['Subscript']
miss=[k for k in order if k not in greek or k not in eng]
print('greek',len(greek),'eng',len(eng),'missing',miss,file=sys.stderr)
for k in order:
    if k in greek and len(greek[k][0])!=1: print('multi',k,len(greek[k][0]),file=sys.stderr)
import json;json.dump({'greek':greek,'eng':eng,'order':order},open('gth-facing-parsed.json','w'),ensure_ascii=False)
