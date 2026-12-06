"""Optional online re-fetch and check of the systematic TEI sample, pinned by Git tree/blob SHA.
Requires Python 3, internet; optional GITHUB_TOKEN for API limits. Does not alter run inputs.
"""
import os, re, hashlib, json, csv, xml.etree.ElementTree as ET
from urllib.request import urlopen, Request
from pathlib import Path
ROOT=Path(__file__).resolve().parent
BASE='https://api.github.com/repos/telota/corpus-coranicum-tei'
TREE='d2fba50884384eb3b6ddc276f9a8ddd23101f390'
HEADERS={'Accept':'application/vnd.github+json','User-Agent':'EXT-QUR-01'}
if os.getenv('GITHUB_TOKEN'): HEADERS['Authorization']='Bearer '+os.environ['GITHUB_TOKEN']
def get(url):
    return json.loads(urlopen(Request(url,headers=HEADERS),timeout=60).read())
import base64
tree=get(BASE+'/git/trees/'+TREE); assert not tree['truncated']
entries=sorted((x for x in tree['tree'] if re.fullmatch(r'intertext-\d+\.xml',x['path'])),key=lambda x:x['path'])
assert len(entries)==713
selected=[entries[int((i+.5)*len(entries)/12)] for i in range(12)]
expected=list(csv.DictReader((ROOT/'sample.csv').open()))
ns={'t':'http://www.tei-c.org/ns/1.0'}
rows=[]
for e,old in zip(selected,expected):
    blob=get(e['url']); data=base64.b64decode(blob['content']); sha=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
    assert sha==e['sha']==old['blob_sha']; root=ET.fromstring(data)
    summary=' '.join(''.join(root.find('.//t:summary',ns).itertext()).split())
    # Explicit Q prefix only; not total verse addresses, and not a dependence count.
    q=int(bool(re.search(r'\bQ\s+\d+\s*:\s*\d+',summary)))
    links=sum(1 for x in root.iter() if x.tag.split('}')[-1] in {'link','linkGrp','relation','ptr'})
    row=dict(path=e['path'],sha=sha,title=root.find('.//t:titleStmt/t:title',ns).text,language=root.find('.//t:textLang',ns).attrib.get('mainLang'),explicit_Q_prefix=q,link_tags=links)
    rows.append(row)
    assert q==int(old['explicit_Q_address_in_summary']),row
    assert links==int(old['structured_link_relation_ptr_tags']),row
print(json.dumps(rows,ensure_ascii=False,indent=2))
