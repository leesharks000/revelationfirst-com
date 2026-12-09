// Integration checks on actual saved datasets; no historical experiment rerun.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {openMethods,selectMethods,methodRecord,mergeMethodsShard} from './methods.mjs';
const get=name=>JSON.parse(fs.readFileSync(new URL(name,import.meta.url),'utf8'));
const paths=new Map(['methods.json','methods-foreclosure-shard.json','methods-ranking-shard.json','methods-access-shard.json','methods-work-index.json'].map(x=>['/relations/api/v1/'+x,get(x)]));
let requests=[];
globalThis.fetch=async url=>{requests.push(url);assert(paths.has(url),url);return {ok:true,json:async()=>structuredClone(paths.get(url))};};
const combined=await openMethods();
assert.equal(combined.version,'0.12.20');assert.equal(combined.observations.length,5084);assert.equal(combined.experiments.length,37);
assert.equal(new Set(combined.observations.map(x=>x.id)).size,5084);
assert.equal(selectMethods(combined,{kind:'raw-access-metadata-observation'}).length,34);
assert.equal(selectMethods(combined,{kind:'raw-access-derived-pair'}).length,29);
assert.equal(selectMethods(combined,{kind:'cohort-metadata-family'}).length,123);
const unknown=selectMethods(combined,{kind:'raw-access-derived-pair'}).filter(x=>x.verification.queryDate==='unknown');assert.equal(unknown.length,6);
for(const row of unknown){const correction=methodRecord(combined,row.verification.existingCorrectionRecordId);assert(correction&&correction.provenance);}
const dss=get('dss-event-coverage.json');assert.equal(dss.rankProvenance.length,189);
for(const ref of dss.rankProvenance)assert(methodRecord(combined,ref.existingRecordId));
assert.throws(()=>mergeMethodsShard(combined,get('methods-access-shard.json')),/Duplicate experiment/);
assert.equal(requests.length,5);
requests=[];const custom='/relations/api/v1/custom.json';paths.set(custom,paths.get('/relations/api/v1/methods.json'));
const baseOnly=await openMethods(custom);assert.equal(baseOnly.observations.length,3286);assert.deepEqual(requests,[custom]);
console.log(JSON.stringify({status:'passed',combinedRecords:5084,datasetProjections:37,newTypedRows:186,dssExistingRankEntries:189,correctedUnknownPairs:6,customUrlBehaviorRetained:true}));
