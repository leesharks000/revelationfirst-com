// Methods evidence is separate from passage relation counts.
export async function openMethods(url='/relations/api/v1/methods.json'){const r=await fetch(url);if(!r.ok)throw Error('Methods HTTP '+r.status);return r.json()}
export function selectMethods(m,{workId=null,experiment=null,kind=null,query=''}={}){
 const allowed=workId?new Set(m.byWork[workId]||[]):null;const q=query.trim().toLowerCase();
 return m.observations.filter(x=>(!allowed||allowed.has(x.id))&&(!experiment||x.experiment===experiment)&&(!kind||x.kind===kind)&&(!q||JSON.stringify(x).toLowerCase().includes(q)));
}
export function methodRecord(m,id){const x=m.observations.find(x=>x.id===id);return x?{...x,provenance:m.sourceFiles[x.source]}:null}
