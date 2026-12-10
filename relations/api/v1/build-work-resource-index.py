#!/usr/bin/env python3
"""A work discovery layer for custody, methods and provisional architecture; no evidence union."""
import argparse,json
from pathlib import Path
from urllib.parse import quote
ROOT=Path(__file__).resolve().parents[3]
def build():
    api=ROOT/'relations/api/v1';ledger=json.loads((api/'custody-ledger.json').read_text());methods=json.loads((api/'methods-work-index.json').read_text());scope=json.loads((api/'architecture-scope.json').read_text());works=json.loads((api/'works.json').read_text());known={w['id']:w for w in works};roles={};historical=json.loads((api/'historical-discovery.json').read_text())
    def role(wid,label):roles.setdefault(wid,[]).append(label)
    model=scope['currentModel']
    for item in model['center']:role(item['workId'],'provisional center: '+item['role'])
    for a in model['east']['receivedAuthorityGroups']:
        for wid in a['receivedWorks']:role(wid,'received attribution: '+a['name'])
    for a in model['west']['addressGroups']:
        for wid in a['receivedWorks']:role(wid,'western address group: '+a['name'])
    for item in model['east']['candidateOccupants']:role(item['workId'],'unassigned candidate occupant; '+item['status'])
    for wid in model['corners']['gospels']:role(wid,'Gospel corner remains individually unassigned')
    role(model['Hermas']['workId'],model['Hermas']['role']);role('work:Acts',model['Acts']);role('work:Hebrews',model['Hebrews'])
    records={}
    for wid in sorted(set(ledger['byWork'])|set(methods['byWork'])|set(roles)|set(historical['byWork'])):
        assert wid in known;w=known[wid];counts={'custodyBrowseRecords':len(ledger['byWork'].get(wid,[])),'typedMethodsRecords':len(methods['byWork'].get(wid,[])),'provisionalArchitectureRoles':len(roles.get(wid,[])),'historicalDiscoveryMentions':len(historical['byWork'].get(wid,[]))};q=quote(wid,safe='')
        records[wid]={'workId':wid,'label':w['label'],'area':w.get('area'),'counts':counts,'architectureRoles':roles.get(wid,[]),'links':{'custody':'/relations/custody/?work='+q if counts['custodyBrowseRecords'] else None,'methods':'/relations/methods/?work='+q if counts['typedMethodsRecords'] else None,'architecture':'/relations/api/v1/architecture-scope.json' if counts['provisionalArchitectureRoles'] else None,'historical':'/relations/research/?view=historical&work='+q if counts['historicalDiscoveryMentions'] else None},'standing':'Discovery counts across different resource types; do not sum as literary relations or independent observations.'}
    return {'schema':'RF-WORK-RESOURCE-INDEX/1','release':'0.13.0','standing':'Additional work discovery over current custody rows, all combined methods base/shards, separately held historical collections and provisional architecture. Existing 11348-record passage index and 198 passage-indexed nodes are unchanged. This is not a replacement or expanded passage-evidence count.','sources':{'custody':'/relations/api/v1/custody-ledger.json','methods':'/relations/api/v1/methods-work-index.json','architecture':'/relations/api/v1/architecture-scope.json','registry':'/relations/api/v1/works.json','historical':'/relations/api/v1/historical-discovery.json'},'records':records,'counts':{'workIdsWithResources':len(records),'custodyWorkIds':len(ledger['byWork']),'methodsWorkIds':len(methods['byWork']),'architectureWorkIds':len(roles),'historicalWorkIds':len(historical['byWork'])},'unregisteredNamedSources':sorted({name for r in ledger['records'] for name in r.get('unregisteredSourceMentions',[])}),'newPassageRecords':0,'newMethodsObservations':0}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args();obj=build();text=json.dumps(obj,ensure_ascii=False,indent=2)+'\n';out=ROOT/'relations/api/v1/work-resource-index.json'
    if a.check:assert out.read_text()==text
    else:out.write_text(text)
    print(json.dumps({'status':'verified' if a.check else 'built','counts':obj['counts']}))
