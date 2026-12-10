#!/usr/bin/env python3
"""Verify packaged payloads and untouched scorer dependencies without a second replay."""
import collections,gzip,hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];api=ROOT/'relations/api/v1'
def sha(b):return hashlib.sha256(b).hexdigest()
m=json.loads((api/'links-browser.json').read_text());baseline=json.loads((ROOT/'ENGINE-BASELINE.json').read_text()) if (ROOT/'ENGINE-BASELINE.json').exists() else None
source_blobs={p['path']:p['sha'] for p in baseline['tree']} if baseline else {}
for p,h in m['sourceHashes'].items():
 b=(ROOT/p).read_bytes();assert sha(b)==h,p
 if source_blobs:assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==source_blobs[p],p
count=0;frames=0;features=[]
for book in m['books']:
 offset=0
 for d in book['chunks']+[book['features']]:
  b=(ROOT/d['url'].lstrip('/')).read_bytes();assert len(b)==d['bytes'] and sha(b)==d['sha256'],d['url'];raw=gzip.decompress(b);assert len(raw)==d['decodedBytes'] and sha(raw)==d['decodedSha256'],d['url'];count+=1
  if 'rows' in d:
   assert d['first']==offset;offset+=d['rows'];assert len(raw)==d['rows']*405*(4*len(d['float32Channels'])+8*len(d['float64Channels']))
  else:
   f=json.loads(raw);assert [v['ref'] for v in f['verses']]==book['verses'];features+=f['verses'];frames+=sum(len(v['frames']) for v in f['verses'])
 assert offset==book['scoredVerses']
for kind in ['LEMMA','ROOT','FIELD']:assert dict(collections.Counter(x for v in features for x in v['lex'][kind]))==m['featureDf'][kind]
assert count==102 and len(features)==7943 and len(m['revelationVerses'])==405 and len(m['kinds'])==12
c=json.loads((api/'links-packaging-controls.json').read_text());c.update(payloadHashesVerified=count,decodedHashesVerified=count,featureRowsVerified=len(features),sourceDependencyHashesVerified=len(m['sourceHashes']),sourceDependenciesUnchangedFromPinnedTree=bool(baseline),witnessFeatureFrequenciesVerified=True,sourceFramesPreserved=frames)
(api/'links-packaging-controls.json').write_text(json.dumps(c,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in c.items() if k.endswith('Verified') or k in ['status','sourceFramesPreserved']}))
