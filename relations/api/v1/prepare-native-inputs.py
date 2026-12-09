#!/usr/bin/env python3
"""Fetch exact public source inputs named by native-mapping-audit.json; retain upstream terms."""
import argparse,concurrent.futures,hashlib,json,urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def fetch(url):
    with urllib.request.urlopen(url,timeout=45) as r:return r.read()
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--directory',type=Path,required=True);ap.add_argument('--noncommercial',action='store_true',help='Explicitly enable the CC BY-NC Scrolls input download for noncommercial use');a=ap.parse_args()
    audit=json.loads((ROOT/'relations/api/v1/native-mapping-audit.json').read_text());base='https://raw.githubusercontent.com/leesharks000/alexanarch/'+audit['sourceCommit']+'/'
    tasks=[]
    for x in audit['inputs']:
        if x['kind']=='dss-flat' and not a.noncommercial:continue
        folder={'philo-original':'philo-original','philo-flat':'philo-text','dss-flat':'dss'}[x['kind']]
        tasks.append((base+x['path'],a.directory/folder/Path(x['path']).name,x['sha256']))
    for seat,digest in audit['manifests'].items():
        if seat=='dss' and not a.noncommercial:continue
        tasks.append((base+'data/corpora/'+seat+'/MANIFEST.sha256',a.directory/(seat+'-MANIFEST.sha256'),digest))
    def one(t):
        url,p,digest=t
        b=p.read_bytes() if p.exists() else fetch(url)
        assert hashlib.sha256(b).hexdigest()==digest,'SHA256 mismatch: '+url
        p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
        return 1
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:count=sum(pool.map(one,tasks))
    print(json.dumps({'verifiedInputsIncludingManifests':count,'scrollsDownloaded':a.noncommercial,'directory':str(a.directory)}))
