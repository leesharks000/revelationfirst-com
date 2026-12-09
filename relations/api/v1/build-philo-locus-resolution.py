#!/usr/bin/env python3
"""Enumerate current-edition candidates for existing reported Philo loci; never choose an ambiguous book."""
import argparse,collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
PROJECTION_BLOB='d410cf8eaa710c463d249de9dc150f69a059282c'
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
def build(path):
    raw=path.read_bytes();assert blob(raw)==PROJECTION_BLOB
    source=json.loads(raw);mapping=json.loads((ROOT/'relations/api/v1/philo-book-map.json').read_text())
    names={re.sub(r'^tlg\d+-','',Path(f['file']).stem):f for f in mapping['files']};rows=[];counts=collections.Counter()
    for record_id,record in source['records'].items():
        for i,participant in enumerate(record[2]):
            if not participant[0].startswith('work:Philo%20'):continue
            locus=participant[1];m=re.fullmatch(r'(\S+) (\d+)(?:[-–—](\d+))?',locus or '');candidates=[];file=None
            if m and m[1] in names:
                file=names[m[1]];a=int(m[2]);b=int(m[3] or m[2])
                if b>=a:
                    for book in file['books']:
                        if book['firstSection']<=a<=b<=book['lastSection']:
                            pre=file['ctsEdition']+':'+('' if book['xmlBook'] is None else book['xmlBook']+'.')
                            candidates.append({'book':book['xmlBook'],'ctsStart':pre+str(a),'ctsEnd':pre+str(b),'physicalLines':[book['firstLine']+a-book['firstSection'],book['firstLine']+b-book['firstSection']]})
            status='unique-current-edition-candidate' if len(candidates)==1 else 'ambiguous-book-retained' if len(candidates)>1 else 'unresolved-reported-locus'
            counts[status]+=1
            rows.append({'recordId':record_id,'participant':i,'reportedWorkId':participant[0],'reportedLocus':locus,'fileId':file['id'] if file else None,'status':status,'candidates':candidates})
    assert len(rows)==1371
    return {'schema':'RF-PHILO-LOCUS-RESOLUTION/1','release':'0.12.19','sourceProjection':{'path':'relations/api/v1/extended-lexical.json','commit':'28b0d5a5f5512b48b8d8d6ec36b30eef5ec2d0ca','gitBlob':PROJECTION_BLOB},'mapping':'/relations/api/v1/philo-book-map.json','standing':'Candidate addresses for already projected Philo participants only. Exact reported raw work tokens are matched to the mapped seat; each compatible book is retained. Unique current-edition retrieval is not authentication of a historical citation, quotation, relation or direction. No historical apparatus-contaminated experiment rerun.','rows':rows,'counts':{'participantsReviewed':len(rows),**counts},'remaining':['Ambiguous source citations need original passage/quotation evidence; do not select the first book','Other relation collections and nonstandard Philo citation forms need separate coverage review','No cross-edition or printed-image collation performed'],'newPassageRecords':0,'newMethodsObservations':0}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--projection',type=Path,required=True);ap.add_argument('--check',action='store_true');a=ap.parse_args();result=build(a.projection);text=json.dumps(result,ensure_ascii=False,separators=(',',':'))+'\n';out=ROOT/'relations/api/v1/philo-locus-resolution.json'
    if a.check:assert out.read_text()==text
    else:out.write_text(text)
    print(json.dumps({'status':'verified' if a.check else 'built','counts':result['counts']}))
