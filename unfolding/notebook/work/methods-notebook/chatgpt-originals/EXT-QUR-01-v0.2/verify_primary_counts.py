"""Optional online verification of counts against the exact Git blobs fetched in-session.
Uses public GitHub Git blob API; may be rate limited. No dependencies beyond Python 3.
No primary text redistributed here. The local run02.py reproduces all analyses offline.
"""
import base64,csv,hashlib,json,re,urllib.request
from pathlib import Path
P=Path(__file__).resolve().parent

def blob(repo,sha):
    req=urllib.request.Request(f'https://api.github.com/repos/{repo}/git/blobs/{sha}',headers={'Accept':'application/vnd.github+json','User-Agent':'EXT-QUR-01-reproduction'})
    with urllib.request.urlopen(req) as r: d=json.load(r)
    raw=base64.b64decode(d['content'])
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==sha
    return raw.decode('utf-8')
h=blob('openscriptures/morphhb','09ac9cab0a47c5fae8d747c2868f1cf50d6d1131')
q=blob('risan/quran-json','0af4d1da0d2d43e7c7b865f5e42c4097cba31e98')
hv={}
for m in re.finditer(r'<verse\b[^>]*osisID="Gen\.(\d+)\.(\d+)"[^>]*>([\s\S]*?)</verse>',h):
    s=re.sub(r'<note\b[^>]*>[\s\S]*?</note>','',m[3]); w=re.findall(r'<w\b[^>]*>([\s\S]*?)</w>',s)
    hv[f'{m[1]}:{m[2]}']=(len(w),sum(len(x.split('/')) for x in w))
allq=[v for ch in json.loads(q).values() for v in ch]
qv={f"{v['chapter']}:{v['verse']}":len(v['text'].split()) for v in allq if v['chapter']==12}
assert len(hv)==1533 and len(qv)==111 and len(allq)==6236

def expand(s):
    result=[]
    for z in s.split(';'):
        c,vs=z.split(':'); a,*b=map(int,vs.split('-'));result.extend(f'{c}:{i}' for i in range(a,(b[0] if b else a)+1))
    return result
for row in csv.DictReader((P/'joseph_lengths.csv').open()):
    a,b=expand(row['genesis']),expand(row['quran'])
    got=[sum(hv[k][0] for k in a),sum(hv[k][1] for k in a),sum(qv[k] for k in b),len(a),len(b)]
    assert got==[int(row[k]) for k in ('hebrew_w','hebrew_morph_segments','arabic_space_words','hebrew_verses','arabic_verses')],row
whole=[k for k in hv if 37<=int(k.split(':')[0])<=46 and not k.startswith('38:')]
assert [sum(hv[k][0] for k in whole),sum(hv[k][1] for k in whole),sum(qv[k] for k in expand('12:4-100')),len(whole)]==[4208,6633,1597,307]
for phrase,expected in [('سمعنا وعصينا',['2:93','4:46']),('سمعنا وأطعنا',['2:285','4:46','5:7','24:51'])]:
    hits=[f"{v['chapter']}:{v['verse']}" for v in allq if phrase in v['text']]; assert hits==expected,(phrase,hits)
print('All original-language counts and formula addresses verified.')
