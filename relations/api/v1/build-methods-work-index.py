#!/usr/bin/env python3
"""Index direct participants, exact reported loci and declared parent-experiment scope separately."""
import argparse,collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
INPUTS={'methods.json':'3f00b7bb8b71747a53a83d70c706116992052329','methods-foreclosure-shard.json':'cb700cca1543a2cf45c2f13c8591c9e5d86201e9','methods-ranking-shard.json':'0ed792cb7a41b44313aa5c0f9116e3c8010735a9','methods-access-shard.json':'b5efdf1ef5b5b0e12959890321333d38352bf7e5'}
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
def signature(s):return [s.get('blob'),s.get('path'),s.get('commit') or s.get('sourceCommit')]
def build():
    inputs=dict(INPUTS)
    research_raw=(ROOT/'relations/api/v1/methods-research-shard.json').read_bytes();research=json.loads(research_raw);inputs['methods-research-shard.json']=blob(research_raw)
    expected_records=5084+len(research['observations']);expected_datasets=37+len(research['experiments'])
    datasets=[]
    for name,digest in inputs.items():
        raw=(ROOT/'relations/api/v1'/name).read_bytes();assert blob(raw)==digest,name;datasets.append(json.loads(raw))
    observations=[o for d in datasets for o in d['observations']];assert len(observations)==len({o['id'] for o in observations})==expected_records
    sources=dict(datasets[0]['sourceFiles'])
    for d in datasets[1:]:sources.update(d['sources'])
    works=json.loads((ROOT/'relations/api/v1/works.json').read_text());ids={w['id'] for w in works};bylabel={w['label']:w['id'] for w in works}
    experiment_links={name:[{'workId':bylabel[w],'role':'experiment-scope','basis':'Declared comparison population inherited from parent experiment; not a row-level literary participant','parentExperiment':parent} for w in ['Revelation','Galatians']] for name,parent in [('COMPOSITION-GRAPH-RANK-MATRICES','COMPOSITION-GRAPH-01-v0.1'),('REL-RECOVER-RANKS-v0.1','REL-RECOVER-01-v0.1'),('REL-RECOVER-RANKS-v0.2','REL-RECOVER-01-v0.2')]}
    experiment_links.update({e['id']:[{**p,'role':'experiment-scope','basis':'Declared intake discovery scope; not a row-level participant or independently verified test population','parentExperiment':e['id']} for p in e.get('scopeParticipants',[])] for e in research['experiments']})
    record_links={}
    # Only explicit work tokens in the source's locus field are used here. Page-only references stay unlinked.
    patterns=[('Galatians',r'\bGal\s+\d'),('Revelation',r'\bRev\s+\d'),('Mark',r'\bMark\b'),('Matthew',r'\bMatthew\b'),('Muratorian Fragment',r'\bMuratorian Fragment\b'),('4 Ezra',r'\b4 Ezra\b')]
    for o in observations:
        if o['experiment']!='RF-HISTORICAL-EXPANSION':continue
        locus=o.get('payload',{}).get('locus');links=[]
        if isinstance(locus,str):
            for label,pattern in patterns:
                if re.search(pattern,locus):links.append({'workId':bylabel[label],'role':'reported-locus','basis':'Exact work token in reported historical reception locus; no edition alignment inferred','pointer':o['pointer']+'/locus','reportedLocus':locus})
        if links:record_links[o['id']]=links
    bywork=collections.defaultdict(list);counts=collections.Counter();unlinked=[]
    for o in observations:
        direct=[{'workId':p['workId'],'role':'explicit-participant'} for p in o.get('participants',[]) if p.get('workId')]
        annotated=record_links.get(o['id'],[]);scope=experiment_links.get(o['experiment'],[]);alllinks=direct+annotated+scope
        assert all(p['workId'] in ids for p in alllinks)
        if not alllinks:unlinked.append(o['id'])
        counts['recordsWithExplicitParticipants']+=bool(direct);counts['recordsWithReportedLocusLinks']+=bool(annotated);counts['recordsWithExperimentScope']+=bool(scope)
        for wid in sorted({p['workId'] for p in alllinks}):bywork[wid].append(o['id'])
    for wid in bywork:bywork[wid].sort()
    return {'schema':'RF-METHODS-WORK-INDEX/1','release':'0.13.0','standing':'Discovery index over existing typed methods records. Explicit participant, reported-locus and experiment-scope links are distinct; scope links do not assert a literary relation, matched passage or independent sample. Unlinked records are unresolved/outside these narrow rules, not proven irrelevant.','inputBlobs':inputs,'expectedRecords':expected_records,'expectedDatasetProjections':expected_datasets,'sourceFingerprints':{k:signature(v) for k,v in sorted(sources.items())},'experimentLinks':experiment_links,'recordLinks':record_links,'byWork':dict(sorted(bywork.items())),'noKnownWorkLinks':unlinked,'counts':{'records':expected_records,'workIdsLinked':len(bywork),'recordsWithAnyWorkLink':expected_records-len(unlinked),'recordsWithoutKnownWorkLink':len(unlinked),**counts},'limitations':['Historical collections outside methods base/shards remain separate; this is not a claim of complete historical work indexing','No free-text fuzzy matching of arbitrary answer bodies, query slugs, company names or author names','The historical source locus may be general rather than a verified passage'],'newMethodsObservations':0,'newPassageRecords':0}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args();obj=build();out=ROOT/'relations/api/v1/methods-work-index.json';text=json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n'
    if a.check:assert out.read_text()==text
    else:out.write_text(text)
    print(json.dumps({'status':'verified' if a.check else 'built','counts':obj['counts']}))
