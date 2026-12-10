import {reindexMethods,applyMethodsWorkIndex} from './methods-work.mjs';
// Methods evidence is separate from passage relation counts.
export async function openMethods(url='/relations/api/v1/methods.json'){
 const r=await fetch(url);if(!r.ok)throw Error('Methods HTTP '+r.status);
 let merged=await r.json();if(url!=='/relations/api/v1/methods.json')return merged;
 for(const shardUrl of ['/relations/api/v1/methods-foreclosure-shard.json','/relations/api/v1/methods-ranking-shard.json','/relations/api/v1/methods-access-shard.json','/relations/api/v1/methods-research-shard.json']){
  const response=await fetch(shardUrl);if(!response.ok)throw Error('Methods shard HTTP '+response.status+' '+shardUrl);
  merged=mergeMethodsShard(merged,await response.json());
 }
 const indexResponse=await fetch('/relations/api/v1/methods-work-index.json');if(!indexResponse.ok)throw Error('Methods work index HTTP '+indexResponse.status);
 return applyMethodsWorkIndex(merged,await indexResponse.json());
}
export function selectMethods(m,{workId=null,experiment=null,kind=null,query='',includeScope=true}={}){
 const allowed=workId?new Set((m.byWork[workId]||[]).filter(id=>includeScope||!m.workLinks||m.workLinks[id].some(p=>p.workId===workId&&p.role!=='experiment-scope'))):null;const q=query.trim().toLowerCase();
 return m.observations.filter(x=>(!allowed||allowed.has(x.id))&&(!experiment||x.experiment===experiment)&&(!kind||x.kind===kind)&&(!q||JSON.stringify(x).toLowerCase().includes(q)));
}
export function methodRecord(m,id){const x=m.observations.find(x=>x.id===id);return x?{...x,workDiscoveryLinks:m.workLinks?.[id]||[],provenance:m.sourceFiles[x.source]}:null}

export function mergeMethodsShard(base,shard){
 if(shard.schema!=='RF-METHODS-SHARD/1')throw Error('Unknown methods shard schema');
 const ids=new Set(base.observations.map(x=>x.id)), ex=new Set(base.experiments.map(x=>x.id));
 const m={...base,version:shard.version,sourceFiles:{...base.sourceFiles,...shard.sources},experiments:[...base.experiments],observations:[...base.observations],counts:{...base.counts,byKind:{...base.counts.byKind}}};
 for(const e of shard.experiments){if(ex.has(e.id))throw Error('Duplicate experiment '+e.id);ex.add(e.id);m.experiments.push({...e,source:e.source??e.id,pointer:e.pointer??'/',standing:e.standing??e.kind,participants:e.participants||[]})}
 for(const o of shard.observations){if(ids.has(o.id)||!ex.has(o.experiment)||!m.sourceFiles[o.source])throw Error('Invalid shard record '+o.id);ids.add(o.id);m.observations.push({...o,standing:o.standing??o.kind,participants:o.participants||[]});m.counts.byKind[o.kind]=(m.counts.byKind[o.kind]||0)+1}
 m.counts.experiments=m.experiments.length;m.counts.observations=m.observations.length;return reindexMethods(m);
}

