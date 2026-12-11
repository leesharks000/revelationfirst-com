#!/usr/bin/env python3
"""Usage: python unpack.py TALOS-EVIDENCE-v1.0.json [empty-output-directory]."""
from pathlib import Path
import base64,hashlib,json,sys
p=Path(sys.argv[1]);d=json.loads(p.read_text());out=Path(sys.argv[2] if len(sys.argv)>2 else 'talos-reproduction');out.mkdir(exist_ok=True)
def save(name,b,sha=None):
 dest=out/name;assert not dest.exists(),f'Refusing to overwrite {dest}';dest.parent.mkdir(parents=True,exist_ok=True)
 if sha:assert hashlib.sha256(b).hexdigest()==sha,name
 dest.write_bytes(b)
for n,x in {**d['programs'],**d['authored_inputs']}.items():save(n,x['text'].encode(),x['sha256'])
for sid,x in d['source_payloads'].items():
 if 'text' in x:save('sources/'+x['file'],x['text'].encode(),x['sha256'])
for x in d['original_plates']:save('plates/'+Path(x['path']).name,base64.b64decode(x['data']),x['sha256'])
for n,x in d['results'].items():save('output/'+n,(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode())
print('Restored files to',out.resolve());print('Fetch remaining pinned full corpora with fetch_sources.py, then run build.py, supplement.py and assemble.py. Historical experiments remain retained results, not reruns.')
