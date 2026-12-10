#!/usr/bin/env python3
"""Pinned saved-result intake; exact pointers, unchanged source payloads, no new executions."""
import argparse,collections,hashlib,json,re,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def pointer(obj,p):
 for part in p.strip('/').split('/') if p else []:obj=obj[int(part)] if isinstance(obj,list) else obj[part.replace('~1','/').replace('~0','~')]
 return obj
def esc(x):return str(x).replace('~','~0').replace('/','~1')
def build():
 intake=json.loads((ROOT/'relations/sources/research/intake-v0.13.0.json').read_text());commit=intake['sourceCommit'];works=json.loads((ROOT/'relations/api/v1/works.json').read_text());labels={w['label']:w['id'] for w in works}
 sources={};experiments=[];obs=[];checks=[]
 for d in intake['datasets']:
  raw=(ROOT/d['path']).read_bytes();assert blob(raw)==d['gitBlob'];assert hashlib.sha256(raw).hexdigest()==d['sha256']
  sid=d['id']+'-source';sources[sid]={'path':d['path'],'blob':d['gitBlob'],'sha256':d['sha256'],'commit':commit,'url':'https://github.com/leesharks000/revelationfirst-com/blob/'+commit+'/'+d['path']}
  scope=[{'workId':labels[w],'role':'experiment-scope'} for w in d['scope'] if w in labels]
  experiments.append({'id':d['id'],'kind':d['kind'],'standing':d['standing'],'participants':[],'scopeParticipants':scope,'source':sid,'pointer':d['root'] or '/','report':'/'+d['report'] if d['report'] else None,'summary':{'standing':d['standing'],'sourceCommit':commit,'historicalExecutionRerun':False,'sourcePayloadUnchanged':True}})
  if d['path'].endswith('.md'):
   lines=raw.decode().splitlines();starts=[i for i,x in enumerate(lines) if x.startswith('## ')] or [0]
   units=[('lines:'+str(i+1)+'-'+str((starts[j+1] if j+1<len(starts) else len(lines))),{'text':'\n'.join(lines[i:starts[j+1] if j+1<len(starts) else len(lines)])}) for j,i in enumerate(starts)]
  else:
   obj=json.loads(raw);part=pointer(obj,d['root']);units=[]
   if isinstance(part,list):units=[((d['root'] or '')+'/'+str(i),v) for i,v in enumerate(part)]
   elif isinstance(part,dict):units=[((d['root'] or '')+'/'+esc(k),v) for k,v in part.items() if k not in {'sha256_of_this_file','design_sha256'}]
   else:units=[(d['root'] or '/',part)]
  for p,payload in units:
   participants=[]
   if isinstance(payload,dict) and isinstance(payload.get('ref'),str):
    code=payload['ref'].split()[0];name={'ROM':'Romans','1CO':'1 Corinthians','2CO':'2 Corinthians','GAL':'Galatians','EPH':'Ephesians','PHP':'Philippians','COL':'Colossians','1TH':'1 Thessalonians','2TH':'2 Thessalonians','1PE':'1 Peter','2PE':'2 Peter','REV':'Revelation'}.get(code)
    if name:participants=[{'workId':labels[name],'ref':payload['ref'],'role':'reported-locus'}]
   obs.append({'id':d['id']+':source:'+hashlib.sha256(p.encode()).hexdigest()[:12],'experiment':d['id'],'source':sid,'pointer':p,'kind':d['kind']+'-component','standing':d['standing'],'participants':participants,'payload':payload,'evidenceClass':'historical-source-projection','independence':'Components can overlap prior source summaries and other tests. No new execution, reader or independent sample is claimed.'})
  checks.append({'experiment':d['id'],'components':len(units),'gitBlobVerified':True,'sourceSha256Verified':True,'report':d['report']})
 assert len({x['id'] for x in experiments})==len(experiments);assert len({x['id'] for x in obs})==len(obs)
 bykind=collections.Counter(x['kind'] for x in obs)
 shard={'schema':'RF-METHODS-SHARD/1','version':'0.13.0','standing':intake['rule'],'sources':sources,'experiments':experiments,'observations':obs,'counts':{'experiments':len(experiments),'observations':len(obs),'byKind':dict(bykind)},'newHistoricalExecutions':0,'newIndependentReaders':0,'newPassageRecords':0}
 cal=json.loads((ROOT/'unfolding/notebook/work/custody/explore/cal01-results.json').read_text());families=cal['families'];audit=[]
 for k,v in families.items():
  rows=v['rows'];a=sum(bool(x['A_first_is_expected']) for x in rows);s=sum(bool(x['S1_first_is_expected']) for x in rows)
  assert len(rows)==v['windows'] and a==v['A_hits'] and s==v['S1_hits_diagnostic'];audit.append({'family':k,'windows':len(rows),'primaryHits':a,'diagnosticHits':s,'gate':v['PASS_A']})
 arithmetic={'schema':'RF-CALIBRATION-RECONCILIATION/1','sourceCommit':commit,'source':'/unfolding/notebook/work/custody/explore/cal01-results.json','savedRows':audit,'savedTotals':{'windows':sum(x['windows'] for x in audit),'primaryHits':sum(x['primaryHits'] for x in audit),'diagnosticHits':sum(x['diagnosticHits'] for x in audit)},'sourceReportedCalibrated':cal['CALIBRATED'],'standing':'Projection resolves its population by the saved rows: 21/16/18. Differing notebook totals (31/22) are preserved as an unresolved source-summary discrepancy; no source has been silently corrected and original failure stands.','action':'Saved result and differing summary are both available; typed intake uses exact JSON pointers.'}
 assert arithmetic['savedTotals']=={'windows':21,'primaryHits':16,'diagnosticHits':18} and not cal['CALIBRATED']
 # A complete file inventory is discovery, not a claim that every file has been semantically projected.
 baseline=json.loads((ROOT/'relations/sources/research/source-tree-v0.13.0.json').read_text());tree=baseline['tree'];files=[]
 for x in tree:
  if x['path'].startswith('unfolding/notebook/work/custody/'):
   datasets=[d['id'] for d in intake['datasets'] if x['path'] in {d['path'],d['report']}]
   files.append({'path':x['path'],'gitBlob':x['sha'],'bytes':x['size'],'url':'https://github.com/leesharks000/revelationfirst-com/blob/'+commit+'/'+x['path'],'kind':'textual-report-or-reading' if x['path'].endswith('.md') else 'machine-result-or-data' if x['path'].endswith(('.json','.npz')) else 'code' if x['path'].endswith(('.py','.mjs','.js')) else 'other-source-or-asset','projectedDatasets':datasets,'standing':'Typed source component projection' if datasets else 'Discoverable source; no additional observation inferred'})
 inventory={'schema':'RF-RESEARCH-SOURCES/1','release':'0.13.0','sourceCommit':commit,'files':files,'datasets':[{k:v for k,v in d.items() if k not in {'sha256'}} for d in intake['datasets']],'counts':{'sourceFiles':len(files),'typedDatasets':len(experiments),'typedComponents':len(obs)},'standing':'All custody sources at the pinned commit are discoverable; typed component intake is limited to the listed datasets. Reading reports, code, raw data and experimental results remain distinct.'}
 return {'relations/api/v1/methods-research-shard.json':shard,'relations/api/v1/calibration-reconciliation.json':arithmetic,'relations/api/v1/research-sources.json':inventory,'relations/api/v1/research-intake-controls.json':{'schema':'RF-RESEARCH-INTAKE-CONTROLS/1','release':'0.13.0','sourceCommit':commit,'status':'passed','datasets':checks,'counts':shard['counts'],'checks':['Every projected data file matches pinned Git blob and SHA256','Every record resolves to an exact JSON pointer or report line range','Dataset and component IDs are unique','Saved calibration-family arithmetic and failed gate preserved'],'newExecutions':0,'newIndependentReaders':0}}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
 for path,obj in build().items():
  s=dump(obj);p=ROOT/path
  if args.check:assert p.read_text()==s,path
  else:p.write_text(s)
  print(path,len(s))
