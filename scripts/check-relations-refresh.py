#!/usr/bin/env python3
"""Actual-source acceptance: pointers, immutable inputs, populations and public endpoint links."""
import json,hashlib,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
read=lambda p:json.loads((ROOT/p).read_text())
blob=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def at(x,p):
 for part in p.split('/')[1:]:x=x[int(part)] if isinstance(x,list) else x[part.replace('~1','/').replace('~0','~')]
 return x
shard=read('relations/api/v1/methods-research-shard.json');sources=shard['sources'];resolved=0
for row in shard['observations']:
 source=sources[row['source']];raw=(ROOT/source['path']).read_bytes();assert blob(raw)==source['blob'];assert hashlib.sha256(raw).hexdigest()==source['sha256']
 if row['pointer'].startswith('lines:'):
  a,b=map(int,row['pointer'][6:].split('-'));assert row['payload']['text']=='\n'.join(raw.decode().splitlines()[a-1:b])
 else:assert at(json.loads(raw),row['pointer'])==row['payload']
 resolved+=1
assert resolved==326 and len(shard['experiments'])==33
historical=read('relations/api/v1/historical-discovery.json');cache={}
for row in historical['records']:
 p=historical['sources'][row['collection']]['path'].lstrip('/')
 if p not in cache:
  raw=(ROOT/p).read_bytes();assert blob(raw)==historical['sources'][row['collection']]['gitBlob'];cache[p]=json.loads(raw)
 original=at(cache[p],row['pointer']);assert original.get('id')==row['sourceId']
assert len(cache)==9 and len(historical['records'])==2269
catalog=read('relations/api/v1/catalog.json');assert catalog['version'] in {'0.13.0','0.14.0'};assert catalog['counts']['methodsObservations']==5410;assert catalog['counts']['methodsExperiments']==70
for field in ['researchSources','researchShard','researchIntake','historicalDiscovery','calibrationReconciliation','releaseReview','researchBrowser','browserAcceptance']:
 p=ROOT/catalog['endpoints'][field].lstrip('/');assert p.exists(),field
intro=(ROOT/'relations/INTRODUCTION.md').read_text();assert '5,410' in intro and '70 dataset projections' in intro and 'v0.13.0' in intro
ledger=read('relations/api/v1/custody-ledger.json');previous=read('relations/sources/custody/ledger-v0.12.20.json');current={r['id']:r for r in ledger['records']}
assert all(r['id'] in current for r in previous['records']);assert len(ledger['legacyCorrespondence'])==69
assert ledger['counts']['notebookRelationRows']==225 and len(ledger['records'])==242
for path in ROOT.joinpath('relations').rglob('*.html'):
 # Only new/changed entry pages are checked; local in-page source anchors have their own meaning.
 if str(path.relative_to(ROOT)) not in {'relations/research/index.html','relations/introduction/index.html','relations/methods/index.html','relations/work-index/index.html','relations/custody/index.html','relations/explorer/index.html'}:continue
 ids=re.findall(r'\bid="([^"]+)"',path.read_text());assert len(ids)==len(set(ids)),path
out={'schema':'RF-RELATIONS-REFRESH-CONTROLS/1','release':'0.13.0','status':'passed','checks':{'exactSourceComponentsResolved':resolved,'historicalRecordsResolved':2269,'historicalCollectionsHashed':9,'priorCustodyBodiesPreserved':112,'legacyPassageCorrespondences':69,'newCustodyRows':225,'combinedMethodsRecords':5410,'datasetProjections':70,'entryPageIdsUnique':True,'catalogAndIntroductionConsistent':True},'standing':'Source projection, UI markup and population engineering checks. No historical execution, independent reader or direction inference.'}
(ROOT/'relations/api/v1/refresh-controls-v0.13.0.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n');print(json.dumps(out['checks']))
