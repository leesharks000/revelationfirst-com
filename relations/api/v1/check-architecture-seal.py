#!/usr/bin/env python3
"""Synthetic mathematics and packet gates only; no reader or empirical results."""
import copy,hashlib,importlib.util,itertools,json
from pathlib import Path
root=Path(__file__).resolve().parents[3];base=root/'relations/architecture-tests/v0.2'
spec=importlib.util.spec_from_file_location('frame_score',Path(__file__).with_name('score-frame-pair.py'));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
assert len(module.partitions([.2,.1,-.1,-.2]))==6
assert module.partitions([.2,.1,-.1,-.2])[0]['westIndices']==[0,1]
assert [module.sign(x) for x in [.1,.2,.3,.4]]==[1,1,1,1], 'unrestricted all-same must remain possible'
assert len(list(itertools.product([-1,1],repeat=4)))==16
for ids in [('A','B'),('A','A')]:
    templates=[json.loads((base/f'frame-return-template-{x}.json').read_text()) for x in ids]
    try:module.score(templates,{})
    except (AssertionError,KeyError):pass
    else:raise AssertionError('empty/unsealed returns accepted')
ad=json.loads((base/'ad-contract.json').read_text());assert 'not-sealed' in ad['executionStatus']
assert len(ad['sourceAnchors'])==5
seal=json.loads((base/'seal.json').read_text());assert seal['counts']['independentReaderReturns']==0
key=json.loads((base/'admin-key.json').read_text());texts=json.loads((base/'reader-texts.json').read_text())['texts'];bytext={t['id']:t for t in texts}
mapping={'schema':'RF-FRAME-FAMILY-MAP/2','synthetic':True,'sealedBeforeScoring':True,'independentCoderIds':['SYNTHETIC-1','SYNTHETIC-2'],'evidence':{}}
for i,g in enumerate(key['groups']):
    for j,t in enumerate(key['gospels']):
        eid=f'SYN-{i}-{j}';cell=g['id']+'-'+t['id']
        mapping['evidence'][eid]={'cellId':cell,'clusterId':f'SYN-FAMILY-{i}','familyEvidence':'Synthetic fixture only','sourceUnits':[bytext[g['texts'][0]]['units'][j]['id']],'targetUnits':[bytext[t['texts'][0]]['units'][i]['id']]}
family_hash=hashlib.sha256(json.dumps(mapping,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
returns=[]
for reader in ['A','B']:
    rows=[]
    for i,g in enumerate(key['groups']):
        for j,t in enumerate(key['gospels']):
            high=(g['side']=='west' and j<2) or (g['side']=='east' and j>=2)
            rows.append({'id':g['id']+'-'+t['id'],'searchedComplete':True,'evidence':[{'id':f'SYN-{i}-{j}','verbal':2 if high else 0,'roleSequence':2 if high else 0,'commonSource':0,'residue':'Synthetic fixture only'}]})
    returns.append({'schema':'RF-FRAME-RETURN/2','synthetic':True,'reader':reader,'declaration':{'independent':True,'didNotViewAdminOrOtherReturns':True,'priorExposure':'Synthetic fixture only','recognition':[]},'familyMapSealSha256':family_hash,'cells':rows})
baseline={'schema':'RF-FRAME-LEXICAL-BASELINE/2','sealSha256':hashlib.sha256((base/'seal.json').read_bytes()).hexdigest(),'synthetic':True}
scored=module.score(returns,mapping,allow_synthetic=True,baseline=baseline)
assert scored['synthetic'] and scored['decision']=='meets-sealed-exploratory-affinity-criteria'
assert scored['conditionedUnrestrictedSigns']==[1,1,-1,-1]
broken=copy.deepcopy(returns);broken[0]['cells'][0]['searchedComplete']=False
try:module.score(broken,mapping,allow_synthetic=True,baseline=baseline)
except AssertionError:pass
else:raise AssertionError('incomplete cell accepted')
unknown=copy.deepcopy(returns);unknown[0]['cells'][0]['evidence'][0]['commonSource']=None
assert module.score(unknown,mapping,allow_synthetic=True,baseline=baseline)['conditionedStatus']=='ineligible-common-source-unknown'
try:module.score(returns,mapping)
except AssertionError:pass
else:raise AssertionError('synthetic input accepted as real reader evidence')
print(json.dumps({'status':'passed','testKind':'synthetic-mathematics-and-gates-only','balancedPartitions':6,'unrestrictedAssignments':16,'emptyReturnsRejected':True,'prospectiveADClaimBlocked':True,'empiricalResults':0}))
