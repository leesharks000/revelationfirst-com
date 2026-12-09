// Work discovery links preserve the difference between literal participants and experiment scope.
export function reindexMethods(m,{recordLinks={},experimentLinks={}}={}){
 const byWork={},workLinks={};
 for(const o of m.observations){
  const links=[...(o.participants||[]).filter(p=>p.workId).map(p=>({...p,role:'explicit-participant',basis:'Source record participant'})),...(recordLinks[o.id]||[]),...(experimentLinks[o.experiment]||[])];
  workLinks[o.id]=links;for(const wid of new Set(links.map(p=>p.workId)))(byWork[wid]??=[]).push(o.id);
 }
 for(const ids of Object.values(byWork))ids.sort();
 return {...m,byWork,workLinks,counts:{...m.counts,worksLinked:Object.keys(byWork).length}};
}
export function applyMethodsWorkIndex(m,index){
 if(index.schema!=='RF-METHODS-WORK-INDEX/1'||m.observations.length!==index.expectedRecords||m.experiments.length!==index.expectedDatasetProjections)throw Error('Methods work index population mismatch.');
 const ids=new Set(m.observations.map(o=>o.id)),experiments=new Set(m.experiments.map(e=>e.id));
 for(const id of Object.keys(index.recordLinks))if(!ids.has(id))throw Error('Unknown work-index record '+id);
 for(const id of Object.keys(index.experimentLinks))if(!experiments.has(id))throw Error('Unknown work-index experiment '+id);
 for(const [id,expected] of Object.entries(index.sourceFingerprints)){const source=m.sourceFiles[id];if(!source||JSON.stringify([source.blob??null,source.path??null,source.commit||source.sourceCommit||null])!==JSON.stringify(expected))throw Error('Methods work index source mismatch '+id);}
 const out=reindexMethods(m,index);
 if(JSON.stringify(Object.fromEntries(Object.entries(out.byWork).sort(([a],[b])=>a<b?-1:a>b?1:0)))!==JSON.stringify(index.byWork))throw Error('Methods work index coverage mismatch.');
 return {...out,version:index.release,workIndexStanding:index.standing};
}
