import xml.etree.ElementTree as ET, json, collections, re
t=ET.parse('/home/claude/repos/alexanarch/data/corpora/coptic-gnostic/original/thomas_gospel.tei.xml')
ns={'t':'http://www.tei-c.org/ns/1.0'}
root=t.getroot()
def tag(e): return e.tag.split('}')[-1]
out=[]
for d in root.iter():
    if tag(d)=='div1':
        n=d.get('n'); ws=[]
        for w in d.iter():
            if tag(w)=='w':
                ws.append((w.get('lemma'),w.get('type'),''.join(w.itertext()).strip()))
        out.append((n,ws))
json.dump(out,open('work/body/thomas_words.json','w'),ensure_ascii=False)
c=collections.Counter(l for n,ws in out for l,ty,f in ws if ty=='N')
print(len(out), [o[0] for o in out][:3], [o[0] for o in out][-3:])
print(' '.join(f'{l}:{k}' for l,k in c.most_common(400)))
