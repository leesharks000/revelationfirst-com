#!/usr/bin/env python3
"""Project frozen access metadata; verify overlap and existing DSS coverage."""
import argparse,hashlib,json
from collections import Counter,defaultdict
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
INPUTS=ROOT/'relations/api/v1/methods-access-inputs.json'


def build():
    manifest=json.loads(INPUTS.read_text());bykey={};meta={}
    for entry in manifest['inputs']:
        raw=(ROOT/entry['path']).read_bytes()
        assert hashlib.sha256(raw).hexdigest()==entry['sha256'],entry['key']
        assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==entry['blob'],entry['key']
        meta[entry['key']]=entry
        bykey[entry['key']]=json.loads(raw) if entry['path'].endswith('.json') else raw.decode()
    base=bykey['methods'];oldshards=[bykey['foreclosure'],bykey['ranking']]
    previous=base['observations']+[o for shard in oldshards for o in shard['observations']]
    previous_experiments=base['experiments']+[e for shard in oldshards for e in shard['experiments']]
    assert len(previous)==4898 and len({o['id'] for o in previous})==4898
    assert len(previous_experiments)==34
    frozen={x['path']:x['blob'] for x in base['inventory']}
    for key,entry in meta.items():
        if key not in ['methods','foreclosure','ranking']:
            assert frozen[entry['path']]==entry['blob'],('frozen inventory mismatch',key)
    def pointer(value,p):
        for part in p.strip('/').split('/') if p else []:
            part=part.replace('~1','/').replace('~0','~')
            value=value[int(part)] if isinstance(value,list) else value[part]
        return value
    srcids={k:'IF06-ACCESS-SOURCE-'+k for k in ['pilot','access0607','access0810','access1114']}
    srcids.update({'cohort01':'IF06-COHORT-METADATA-v0.1','cohort02':'IF06-COHORT-METADATA-v0.2','cumulative':'IF06-ACCESS-METADATA'})
    sources={srcids[k]:{'path':meta[k]['path'],'blob':meta[k]['blob'],'sha256':meta[k]['sha256'],'commit':manifest['sourceCommit'],'url':f"https://github.com/leesharks000/revelationfirst-com/blob/{manifest['sourceCommit']}/{meta[k]['path']}"} for k in srcids}
    observations=[];experiments=[]
    for key in ['cohort01','cohort02']:
        v=bykey[key];eid=srcids[key]
        snapshot={k:x for k,x in v.items() if k!='families'}
        experiments.append({'id':eid,'kind':'cohort-metadata-snapshot','summary':{'status':'historical metadata frame; no answer-outcome scoring','snapshot':snapshot,'populationOverlap':'Same frozen capture index; versions are not independent samples.'}})
        for i,family in enumerate(v['families']):
            observations.append({'id':f'{eid}:family:{i}','experiment':eid,'source':eid,'pointer':f'/families/{i}','kind':'cohort-metadata-family','payload':family,'evidenceClass':'design-and-selection-metadata','independence':'Cohort versions overlap; nested observations are metadata candidates, not additional captures.'})
    cumulative=bykey['cumulative'];correction_lookup={tuple(sorted([x['a'],x['b']])):i for i,x in enumerate(cumulative['corrections'])}
    existing_correction_ids={}
    for old in bykey['foreclosure']['observations']:
        p=old.get('payload',{})
        if isinstance(p,dict) and 'a' in p and 'b' in p and 'reason' in p:
            existing_correction_ids[tuple(sorted([p['a'],p['b']]))]=old['id']
    rawobs=[];rawpairs=[];families=[]
    eid='IF06-ACCESS-METADATA'
    experiments.append({'id':eid,'kind':'raw-access-metadata','summary':{'status':'metadata and access verification only; historical retrieval batches','batchKeys':list(srcids[k] for k in ['pilot','access0607','access0810','access1114']),'cumulativeCounts':cumulative['counts'],'limitations':cumulative['limitations'],'independence':'Derived pairs share observations and families; 34 observation rows refer to 33 record-content hashes. No new capture or reader return.'}})
    for key in ['pilot','access0607','access0810','access1114']:
        v=bykey[key]
        for i,family in enumerate(v['rows']):
            family_ordinal=family.get('family',i+1)
            families.append({'batch':key,'ordinal':family_ordinal,'query':family['q'],'date':family['date'],'source':srcids[key],'pointer':f'/rows/{i}','observationIds':[]})
            for j,obs in enumerate(family['observations']):
                item={'id':f'IF06-ACCESS-OBS:{obs["slug"]}','experiment':eid,'source':srcids[key],'pointer':f'/rows/{i}/observations/{j}','kind':'raw-access-metadata-observation','payload':obs,'evidenceClass':'source-reported-access-metadata','familyContext':{'ordinal':family_ordinal,'query':family['q'],'date':family['date'],'contextPointer':f'/rows/{i}'},'independence':'Observation row preserved; same record hash may recur and does not prove a separate captured answer.'}
                rawobs.append(item);observations.append(item);families[-1]['observationIds'].append(item['id'])
        for i,pair in enumerate(v['pairs']):
            pairkey=tuple(sorted([pair['a'],pair['b']]))
            verified=pair.get('verifiedQueryDate') is True or pair.get('queryDate')=='verified'
            if pairkey in correction_lookup:
                status='unknown'
            elif verified:status='verified'
            elif pair.get('queryDate')=='unknown':status='unknown'
            else:status='unresolved'
            correction=correction_lookup.get(pairkey)
            item={'id':'IF06-ACCESS-PAIR:'+pairkey[0]+'::'+pairkey[1],'experiment':eid,'source':srcids[key],'pointer':f'/pairs/{i}','kind':'raw-access-derived-pair','payload':pair,'evidenceClass':'derived-comparison-metadata','observationIds':['IF06-ACCESS-OBS:'+pair['a'],'IF06-ACCESS-OBS:'+pair['b']],'verification':{'queryDate':status,'rawFlagRetained':True,'correctionSource':'IF06-ACCESS-METADATA' if correction is not None else None,'correctionPointer':f'/corrections/{correction}' if correction is not None else None,'existingCorrectionRecordId':existing_correction_ids.get(pairkey)},'independence':'Pair is derived from linked observation rows; pairs cluster within query/date families and are not independent samples.'}
            rawpairs.append(item);observations.append(item)
    by_slug={x['payload']['slug']:x for x in rawobs}
    assert len(by_slug)==len(rawobs)==34
    assert len(rawpairs)==29 and len(families)==14
    groups=defaultdict(list)
    for o in rawobs:groups[o['payload']['record_sha256']].append(o['id'])
    assert len(groups)==33
    for o in rawobs:
        o['recordContentGroup']={'sha256':o['payload']['record_sha256'],'observationIds':groups[o['payload']['record_sha256']],'standing':'shared record identity; distinct observation identity not independently established' if len(groups[o['payload']['record_sha256']])>1 else 'one raw observation row for this record hash in these batches'}
    statuses=Counter(x['verification']['queryDate'] for x in rawpairs)
    assert dict(statuses)=={'verified':23,'unknown':6},statuses
    totals={'pairs':len(rawpairs),'verified':statuses['verified'],'unknown':statuses['unknown'],'mismatch':0,'verifiedSameAuth':0,'verifiedBothTranscripts':0,'verifiedBothUrls':0,'verifiedSharedUrl':0,'verifiedSharedTitleKnown':0,'verifiedUnknownUrl':0}
    for row in rawpairs:
        a,b=(by_slug[row['payload'][k]]['payload'] for k in ['a','b'])
        pair=row['payload'];assert all(x in by_slug for x in [pair['a'],pair['b']])
        if row['verification']['queryDate']!='verified':continue
        both=bool(a.get('sourceUrls')) and bool(b.get('sourceUrls'))
        totals['verifiedSameAuth']+=pair.get('auth')=='same_reported'
        totals['verifiedBothTranscripts']+=pair.get('transcripts')=='both_present'
        totals['verifiedBothUrls']+=both
        totals['verifiedUnknownUrl']+=not both
        totals['verifiedSharedUrl']+=bool(pair.get('sharedSourceUrls'))
        totals['verifiedSharedTitleKnown']+=bool(pair.get('sharedCardTitles'))
    for k,v in totals.items():assert v==cumulative['counts'][k],(k,v,cumulative['counts'][k])
    assert all(tuple(sorted([p['payload']['a'],p['payload']['b']])) in existing_correction_ids for p in rawpairs if p['verification']['queryDate']=='unknown')
    allids={x['id'] for x in previous}
    assert not allids.intersection(x['id'] for x in observations)
    assert len({x['id'] for x in observations})==len(observations)==186
    assert not {x['id'] for x in previous_experiments}.intersection(x['id'] for x in experiments)
    for row in observations:
        key=next(k for k,v in srcids.items() if v==row['source'])
        assert pointer(bykey[key],row['pointer'])==row['payload'],row['id']
    cohort_old={x['q'] for x in bykey['cohort01']['families']};cohort_new={x['q'] for x in bykey['cohort02']['families']}
    assert len(cohort_old)==63 and len(cohort_new)==60 and cohort_new.issubset(cohort_old)
    selected_queries=bykey['cohort02']['selected']
    assert len(selected_queries)==60
    assert [x['query'] for x in families]==selected_queries[:14]
    dss=bykey['dssEvents'];old_dss={ (x['payload']['source']['id'],x['payload']['target']['id']):x for x in base['observations'] if x['kind']=='event-graph-comparison'}
    assert len(old_dss)==63
    rank_links=[]
    for mode,source_rows in dss['modes'].items():
        assert len(source_rows)==7
        for i,source_row in enumerate(source_rows):
            assert len(source_row['ranked'])==9
            for j,entry in enumerate(source_row['ranked']):
                old=old_dss[(source_row['source'],entry['target'])]
                assert old['payload']['source']==next(s for s in dss['sources'] if s['id']==source_row['source'])
                assert old['payload']['target']==next(t for t in dss['targets'] if t['id']==entry['target'])
                expected={'rank':j+1,**entry}
                assert old['payload']['modes'][mode]==expected,(old['id'],mode)
                rank_links.append({'id':f'DSS-RANK-PROV-{mode}-{i}-{j}','existingRecordId':old['id'],'mode':mode,'rank':j+1,'rankStanding':'array order, not tie-adjusted','sourcePointer':f'/modes/{mode}/{i}/ranked/{j}','existingPayloadPointer':'/payload/modes/'+mode})
    assert len(rank_links)==189
    shard={'schema':'RF-METHODS-SHARD/1','version':'0.12.14','standing':'Frozen metadata intake, not outcome scoring. 123 cohort-family rows, 34 raw metadata observations and 29 derived pairs overlap the same capture population. No newly collected captures, independent reader returns or historical experiment rerun. No passage evidence additions.','sources':sources,'experiments':experiments,'observations':observations,'counts':{'experiments':3,'records':186,'cohortFamilyRows':123,'rawAccessObservationRows':34,'rawRecordContentGroups':33,'derivedPairRows':29,'independentlyNewCaptures':0},'normalizationRule':'Keep original flags in payload; cumulative correction qualifies six unknown query/date pairs, rather than manufacturing mismatches.'}
    dss_audit={'schema':'RF-DSS-EVENT-COVERAGE/1','version':'0.12.14','source':{'path':meta['dssEvents']['path'],'blob':meta['dssEvents']['blob'],'commit':manifest['sourceCommit']},'standing':'Coverage/provenance audit of already seated development results, not a new experiment or additional observations. Source/target event coding and Hebrew witnesses not independently re-adjudicated.','counts':{'sources':7,'targets':9,'existingComparisons':63,'rankingModes':3,'rankEntriesVerified':189,'newObservationRecords':0},'rankProvenance':rank_links}
    audit={'schema':'RF-ACCESS-INTAKE-AUDIT/1','version':'0.12.14','standing':'Metadata/candidate frame and existing raw-access-batch intake completed. Same URL does not prove same passage exposure; missing URLs are unknown, and same reported auth is not equivalent session state. No fidelity outcomes scored.','inputs':manifest['inputs'],'rawFamilies':families,'recomputedCumulative':totals,'cohortOverlap':{'v01Families':63,'v02Families':60,'sharedFamilies':60,'v01OnlyQueries':sorted(cohort_old-cohort_new),'rawBatchFamilies':14,'v02FamiliesWithoutRawBatchInThisInventory':46},'recordContentOverlap':[{'sha256':k,'observationIds':v,'standing':'two projected observation rows share one source-record hash; do not count as two independent captured answers'} for k,v in groups.items() if len(v)>1],'counts':{'previousMethodsRecords':4898,'addedTypedRecords':186,'combinedMethodsRecords':5084,'previousDatasetProjections':34,'addedDatasetProjections':3,'combinedDatasetProjections':37,'rawObservationRows':34,'rawRecordContentGroups':33,'derivedPairRows':29,'queryDateVerifiedPairs':23,'queryDateUnknownPairs':6,'queryDateMismatchPairs':0,'cohortMetadataRows':123,'dssComparisonsRechecked':63,'dssRankEntriesRechecked':189,'newDssObservationRecords':0,'newCaptures':0,'historicalExperimentsRerun':0},'closed':['Both frozen cohort metadata versions projected with overlap retained','All four existing raw access batches projected','Six cumulative query/date corrections linked to their already seated correction records','All 189 DSS event ranking entries verified against 63 existing comparisons'], 'remaining':['46 of the 60 v0.2 families have no raw-access batch in this inspected inventory; not proof that no raw captures exist elsewhere','First-turn vs later-turn and complete-as-pasted vs complete-at-source review','Shared source-proposition eligibility and independent blind fidelity scoring remain unrun','Participant/work indexing for new metadata-only records is not implemented','AD/FRAME execution seals, native manuscript/NC route and live/mobile checks remain separate tasks']}
    return {'relations/api/v1/methods-access-shard.json':shard,'relations/api/v1/methods-access-audit.json':audit,'relations/api/v1/dss-event-coverage.json':dss_audit}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    outputs=build()
    for p,value in outputs.items():
        rendered=json.dumps(value,ensure_ascii=False,separators=(',',':'))+'\n';target=ROOT/p
        if args.check:assert target.read_text()==rendered,p
        else:target.write_text(rendered)
    print(json.dumps({'status':'verified' if args.check else 'built','counts':outputs['relations/api/v1/methods-access-audit.json']['counts']}))
