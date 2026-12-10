#!/usr/bin/env python3
"""Exact-name discovery across separate historical collections; no evidence union."""
import argparse,collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
COLLECTIONS={
 'sappho-methods.json':['observations'],
 'august-methods-antecedents.json':['observations'],
 'august-ordered-stations.json':['sequences','alignment'],
 'august-control-history.json':['controlSections','transcriptPointers'],
 'august-research-history.json':['nodes','edges','bodyProjections','openTests'],
 'authorship-register.json':['sections','typedTableRows','numericTextBlocks','correctionIndex'],
 'authorship-notebook.json':['rounds','headings','standingReview','preregistrations'],
 'authorship-technical-report.json':['sections','paragraphs','numericBlocks','functionalAssignments','controls','unrunDesigns','citations','correctionOverlays'],
 'september-authorship.json':['sections','tableRows','notebookSubsections','codeAppendices','history','codeProbes','seatManifestChecks','openings']}
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def build():
 works=json.loads((ROOT/'relations/api/v1/works.json').read_text());labels={w['label']:w['id'] for w in works};records=[];sources={};bywork=collections.defaultdict(list)
 # Only literal registered names, case-sensitive, are discovery mentions. No fuzzy title or author-to-work expansion.
 patterns=[(name,wid,re.compile(r'(?<![\w])'+re.escape(name)+r'(?![\w])')) for name,wid in labels.items() if len(name)>=4 and name not in {'Life','War','John','Mark','Luke','Acts','James','Jude','Titus','Thomas'}]
 for name,keys in COLLECTIONS.items():
  path='relations/api/v1/'+name;raw=(ROOT/path).read_bytes();obj=json.loads(raw);sources[name]={'path':'/'+path,'gitBlob':blob(raw),'standing':obj.get('standing','Historical projection; not a new run'),'records':0}
  for key in keys:
   for i,row in enumerate(obj.get(key,[])):
    if not isinstance(row,dict):continue
    text=json.dumps(row,ensure_ascii=False);mentions=[{'workId':wid,'literal':label,'basis':'Exact registered work-name occurrence in historical record; discovery only, not a participant or aligned citation'} for label,wid,rx in patterns if rx.search(text)]
    rid='historical:'+name+':'+key+':'+str(i);title=row.get('heading') or row.get('title') or row.get('id') or row.get('kind') or key
    records.append({'id':rid,'collection':name,'pointer':'/'+key+'/'+str(i),'sourceId':row.get('id'),'title':str(title),'preview':str(row.get('text') or row.get('payload',{}))[:260],'standing':row.get('standing',obj.get('standing','Historical projection')),'workMentions':mentions})
    for wid in {x['workId'] for x in mentions}:bywork[wid].append(rid)
    sources[name]['records']+=1
 return {'schema':'RF-HISTORICAL-DISCOVERY/1','release':'0.13.0','sources':sources,'records':records,'byWork':dict(sorted(bywork.items())),'counts':{'collections':len(sources),'discoveryRecords':len(records),'workIdsWithLiteralMentions':len(bywork)},'standing':'Historical source projections overlap. Records, sections, headings and versions are separate discovery resources, not new experimental observations. Literal name mentions are not literary edges, verified loci or source consultation. Source payloads remain in their original collections.','unresolved':'Sappho and other unregistered named works remain searchable by collection/title; no work identity is invented.','newMethodsObservations':0,'newPassageRecords':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args();o=build();s=dump(o);p=ROOT/'relations/api/v1/historical-discovery.json'
 if a.check:assert p.read_text()==s
 else:p.write_text(s)
 print(json.dumps(o['counts']))
