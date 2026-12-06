"""Reproduce normalized-group pilot, Python 3 stdlib, internet required.
Read collation-summary.json for pinned original source identities.
Git blob fetch and SHA1 validation; no text redistributed.
"""
import json,base64,hashlib,urllib.request,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).resolve().parent
d=json.loads((p/'collation-summary.json').read_text())
ns={'t':'http://www.tei-c.org/ns/1.0'}
idkey='{http://www.w3.org/XML/1998/namespace}id'
rows=[]
for f in d['totals']:
    url='https://api.github.com/repos/FrankensteinVariorum/fv-data/git/blobs/'+f['sha']
    with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'OP-INHERIT-01'})) as r:
        obj=json.load(r)
    raw=base64.b64decode(obj['content'])
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==f['sha']
    local=[]
    for app in ET.fromstring(raw).findall('.//t:app',ns):
        groups={}
        for group in app.findall('t:rdgGrp',ns):
            for rdg in group.findall('t:rdg',ns):
                for w in rdg.get('wit','').split():
                    assert w not in groups
                    groups[w]=group.get(idkey)
        keys=['#f1818','#fThomas','#f1823','#f1831']
        if all(w in groups for w in keys):
            local.append(dict(zip(['id','a','b','c','d'],[app.get(idkey)]+[groups[w] for w in keys])))
    rows.extend(local)
    counts=dict(n=len(local),thomasChanged=sum(x['b']!=x['a'] for x in local),bothChanged=sum(x['b']!=x['a'] and x['d']!=x['a'] for x in local),agreement=sum(x['b']==x['d'] and x['b']!=x['a'] for x in local),novelAgreement=sum(x['b']==x['d'] and x['b']!=x['a'] and x['c']==x['a'] for x in local))
    assert all(f[k]==v for k,v in counts.items()), (f,counts)
assert rows==d['rows']
print('All 233 normalized group rows and counts verified against pinned blobs.')
