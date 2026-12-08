// Scholarship is a distinct evidence layer, never a dependence edge.
let pending;
export function openScholarship(url='/relations/api/v1/scholarship.json'){
 if(!pending)pending=fetch(url).then(r=>{if(!r.ok)throw Error('Scholarship '+r.status);return r.json()}).catch(e=>{pending=null;throw e});
 return pending;
}
export function scholarshipForRecord(data,id){const tag=data.recordTags[id];return tag?{...tag,source:data.sources[tag.sourceId]}:null}
export function scholarshipForWork(data,workId){return {topics:data.tags.filter(t=>t.workIds.includes(workId)).map(t=>({...t,source:data.sources[t.sourceId]})),reception:data.reception.filter(t=>t.workIds.includes(workId)).map(t=>({...t,source:data.sources[t.sourceId]}))}}
export function searchScholarship(data,{query='',kind='',topic='',workId='',sourceId=''}={}){
 const words=query.toLowerCase().trim().split(/\s+/).filter(Boolean),tagMap=new Map();
 for(const t of data.tags){const l=tagMap.get(t.sourceId)||[];l.push(t);tagMap.set(t.sourceId,l)}
 for(const t of data.reception){const l=tagMap.get(t.sourceId)||[];l.push(t);tagMap.set(t.sourceId,l)}
 return Object.values(data.sources).filter(s=>{
  if(sourceId&&s.id!==sourceId)return false;if(kind&&s.kind!==kind)return false;
  const tags=tagMap.get(s.id)||[];
  if(topic&&!tags.some(t=>t.topics?.includes(topic)))return false;
  if(workId&&!tags.some(t=>t.workIds?.includes(workId)))return false;
  const text=JSON.stringify([s,tags]).toLowerCase();return words.every(w=>text.includes(w));
 }).map(s=>({...s,tags:tagMap.get(s.id)||[]}));
}
