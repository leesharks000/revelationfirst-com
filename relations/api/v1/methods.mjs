// Methods evidence is separate from passage relation counts.
export async function openMethods(url='/relations/api/v1/methods.json'){const r=await fetch(url);if(!r.ok)throw Error('Methods HTTP '+r.status);const base=await r.json();if(url!=='/relations/api/v1/methods.json')return base;const s=await fetch('/relations/api/v1/methods-foreclosure-shard.json');if(!s.ok)throw Error('Methods shard HTTP '+s.status);const merged=mergeMethodsShard(base,await s.json());const t=await fetch('/relations/api/v1/methods-ranking-shard.json');if(!t.ok)throw Error('Methods ranking shard HTTP '+t.status);return mergeMethodsShard(merged,await t.json())}
export function selectMethods(m,{workId=null,experiment=null,kind=null,query=''}={}){
 const allowed=workId?new Set(m.byWork[workId]||[]):null;const q=query.trim().toLowerCase();
 return m.observations.filter(x=>(!allowed||allowed.has(x.id))&&(!experiment||x.experiment===experiment)&&(!kind||x.kind===kind)&&(!q||JSON.stringify(x).toLowerCase().includes(q)));
}
export function methodRecord(m,id){const x=m.observations.find(x=>x.id===id);return x?{...x,provenance:m.sourceFiles[x.source]}:null}

export function mergeMethodsShard(base,shard){
 if(shard.schema!=='RF-METHODS-SHARD/1')throw Error('Unknown methods shard schema');
 const ids=new Set(base.observations.map(x=>x.id)), ex=new Set(base.experiments.map(x=>x.id));
 const m={...base,version:shard.version,sourceFiles:{...base.sourceFiles,...shard.sources},experiments:[...base.experiments],observations:[...base.observations],counts:{...base.counts,byKind:{...base.counts.byKind}}};
 for(const e of shard.experiments){if(ex.has(e.id))throw Error('Duplicate experiment '+e.id);ex.add(e.id);m.experiments.push({...e,source:e.id,pointer:'/',standing:e.kind,participants:[]})}
 for(const o of shard.observations){if(ids.has(o.id)||!ex.has(o.experiment)||!m.sourceFiles[o.source])throw Error('Invalid shard record '+o.id);ids.add(o.id);m.observations.push({...o,standing:o.kind,participants:[]});m.counts.byKind[o.kind]=(m.counts.byKind[o.kind]||0)+1}
 m.counts.experiments=m.experiments.length;m.counts.observations=m.observations.length;return m;
}
