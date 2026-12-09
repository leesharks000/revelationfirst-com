import {nativeLocus,repairNativeBase} from './extended-corpus.mjs';
import {parse,project} from '../../inventory/core.mjs';
const fetchJson=async u=>{const r=await fetch(u);if(!r.ok)throw Error(r.status+' '+u);return r.json()};
export async function openCatalog(base='/relations/api/v1/'){const c=await fetchJson(base+'catalog.json');const [w,a,i]=await Promise.all([fetchJson(c.endpoints.works),fetchJson(c.endpoints.aliases),fetchJson(c.endpoints.rawWorkIndex)]);return {catalog:c,works:w,aliases:a,index:i}}
const cache=new Map();
async function load(s){if(!cache.has(s.id))cache.set(s.id,(async()=>{const r=await fetch(s.url);if(!r.ok)throw Error(r.status+' '+s.url);const rows=parse(s,await r.text());if(rows.length!==s.count)throw Error('source count mismatch '+s.id);return rows})().catch(e=>{cache.delete(s.id);throw e}));return cache.get(s.id)}
export function parseRange(v){if(typeof v!=='string')return null;let m=v.trim().match(/^(\d+):(\d+)(?:\s*[-–—]\s*(?:(\d+):)?(\d+))?$/);if(!m)return null;let a=[+m[1],+m[2]],b=m[4]?[+(m[3]||m[1]),+m[4]]:a;if(!a.every(x=>x>0)||!b.every(x=>x>0)||cmp(a,b)>0)return null;return [a,b]}
function cmp(a,b){return a[0]-b[0]||a[1]-b[1]}
function overlap(a,b){return cmp(a[0],b[1])<=0&&cmp(b[0],a[1])<=0}
// Conservative leading locus parser; complex, whole-book and prose locators remain unresolved.
export function locusRanges(v){if(typeof v!=='string')return null;let t=v.trim().replace(/^[A-Za-z0-9 ]+ (?=\d+:)/,'');let m=t.match(/^(\d+:\d+(?:\s*[-–—]\s*(?:\d+:)?\d+)?(?:\s*[,;]\s*(?:\d+:)?\d+(?:\s*[-–—]\s*(?:\d+:)?\d+)?)*)/);if(!m)return null;let rest=t.slice(m[1].length).trim();if(rest&&!/^[:(]/.test(rest))return null;let c=null,out=[];for(let z of m[1].split(/[,;]/)){z=z.trim();if(!/^\d+:/.test(z)){if(c===null)return null;z=c+':'+z}let a=parseRange(z);if(!a)return null;c=a[1][0];out.push(a)}return out}
export async function getRecords(ctx,workId,{sources=null,range=null,includeAggregate=false}={}){const w=ctx.works.find(x=>x.id===workId);if(!w)throw Error('unknown work');const wanted=range?parseRange(range):null;if(range&&!wanted)throw Error('Use a locus such as 1:1 or 1:1-14');const by={};for(const label of w.rawLabels)for(const [s,keys] of Object.entries(ctx.index.works[label]||{})){if(!includeAggregate&&s==='whole'||sources&&!sources.includes(s))continue;const k=by[s]??=new Set();for(const key of keys)k.add(key)}
const results=[],unresolved=[],errors=[];for(const [id,keys] of Object.entries(by)){const s=ctx.catalog.sources.find(x=>x.id===id);try{for(const row of await load(s)){if(!keys.has(row.key))continue;const p=project(s,row);p.provenance={source:id,blob:s.blob,sourceCommit:ctx.catalog.sourceCommit,sourceUrl:s.url,pointer:row.pointer};if(!wanted){results.push(p);continue}const loci=p.participants.filter(x=>ctx.aliases.rawToWork[x.work]===workId||w.rawLabels.includes(x.work)).map(x=>locusRanges(x.locus));if(loci.some(v=>v?.some(z=>overlap(z,wanted))))results.push(p);else if(!loci.length||loci.some(v=>v===null))unresolved.push(p)}}catch(e){errors.push({source:id,error:String(e)})}}
return {results,unresolved,errors,range,work:w.label}}
// UBS groups are preserved n-ary. Their references are not automatically aligned to other seats.
export async function getUbs(ctx,workId,range=null){const w=ctx.works.find(x=>x.id===workId);if(!w)throw Error('unknown work');const codes=new Set(w.ubsCodes);if(!codes.size)return {results:[],unresolved:[]};const wanted=range?parseRange(range):null;if(range&&!wanted)throw Error('invalid range');const r=await fetch(ctx.catalog.endpoints.ubsGroups);if(!r.ok)throw Error(r.status);const a=(await r.text()).trim().split('\n').map(JSON.parse),results=[],unresolved=[];for(const g of a){const pp=g.participants.filter(p=>codes.has(p.reference.split(' ')[0]));if(!pp.length)continue;if(!wanted){results.push(g);continue}const spans=pp.map(p=>locusRanges(p.reference.slice(p.reference.indexOf(' ')+1)));if(spans.some(x=>x?.some(z=>overlap(z,wanted))))results.push(g);else if(spans.some(x=>!x))unresolved.push(g)}return {results,unresolved}}
export async function neighborhood(ctx,workId,layers=[]){const w=ctx.works.find(x=>x.id===workId);if(!w||!w.sourceLabel)return [];const s=ctx.catalog.sources.find(x=>x.id==='whole');return (await load(s)).map(x=>x.record).filter(r=>r.a===w.sourceLabel||r.b===w.sourceLabel).map(r=>({neighbor:r.a===w.sourceLabel?r.b:r.a,layers:Object.fromEntries(Object.entries(r.layers).filter(([k])=>!layers.length||layers.includes(k)))})).filter(r=>Object.keys(r.layers).length)}

let indexPromise;
export async function openPassageIndex(ctx){
 if(!indexPromise)indexPromise=(async()=>{const base=await fetchJson(ctx.catalog.endpoints.passageIndex);repairNativeBase(base);base.details={};for(const url of ctx.catalog.endpoints.passageIndexExtensions||[]){const ext=await fetchJson(url);for(const id of Object.keys(ext.records))if(base.records[id])throw Error('Duplicate extension record '+id);Object.assign(base.records,ext.records);Object.assign(base.sourceFiles,ext.sourceFiles);Object.assign(base.details,ext.details);Object.assign(base.counts,ext.counts);if(ext.waltSections)base.waltSections=ext.waltSections;for(const [w,x] of Object.entries(ext.works)){const dest=base.works[w]??={addressed:[],unresolved:[]};dest.addressed.push(...x.addressed);dest.unresolved.push(...x.unresolved)}}return base})().catch(e=>{indexPromise=null;throw e});
 return indexPromise;
}
export function indexRange(workId,range,index){
 if(!range)return null;
 if(workId.startsWith('work:Philo%20')||workId.startsWith('work:Josephus%20')||workId.startsWith('work:Scroll%20')){const a=nativeLocus(workId,range);if(!a||a.ranges.length!==1)throw Error('Use a reported Philo section, Josephus book.section (Life: section), or Scroll column:line range. Complex manuscript fragments and ambiguous book assignments remain unresolved.');return {scheme:a.scheme,range:a.ranges[0]}}
 if(['work:Secret%20Book%20of%20Walt','work:Apocryphon%20of%20John'].includes(workId)){const sec=range.trim().match(/^(?:§|section\s+)([IVX]+)$/i);if(sec&&workId==='work:Secret%20Book%20of%20Walt'){const s=index?.waltSections?.find(x=>x.section===sec[1].toUpperCase());if(!s)throw Error('Unknown section');return {scheme:'file-line',range:[s.start,s.end]}}const m=range.trim().match(/^(?:file\s+)?line\s+(\d+)(?:\s*[-–—]\s*(\d+))?$/i);if(!m||+m[1]<1||+(m[2]||m[1])<+m[1])throw Error('Enter physical file lines (line N–M), or Walt section §I–§XIII. Witness-specific lines are not manuscript page:line.');return {scheme:'file-line',range:[+m[1],+(m[2]||m[1])]}}
 if(workId==='work:Thomas'||workId==='work:Gospel%20of%20Antioch'){const m=range.trim().match(/^(?:log(?:ion|ia)?\.?\s*)?(\d+)(?:\s*[-–—]\s*(\d+))?$/i);if(!m||+m[1]>+(m[2]??m[1])||+(m[2]??m[1])>114)throw Error('Enter a logion number or range (0–114).');return {scheme:'logion',range:[+m[1],+(m[2]??m[1])]} }
 const p=parseRange(range);if(!p)throw Error('Enter a chapter:verse or range, such as 1:1–14.');return {scheme:'chapter-verse',range:p.map(a=>a[0]*100000+a[1])}
}
export function selectIndex(index,workId,{range=null,sources=null,ubs=true}={}){
 const wanted=indexRange(workId,range,index),w=index.works[workId]??{addressed:[],unresolved:[]};
 const allowed=id=>{const r=index.records[id];return r&&(r[0]==='ubs'?ubs:(!sources||sources.includes(r[0])))};
 const ids=new Set(w.addressed.filter(([id,scheme,spans])=>allowed(id)&&(!wanted||(scheme===wanted.scheme&&spans.some(([a,b])=>a<=wanted.range[1]&&wanted.range[0]<=b)))).map(x=>x[0]));
 const unresolved=new Set(w.unresolved.filter(allowed));if(!wanted){for(const id of unresolved)ids.add(id);}
 for(const id of ids)unresolved.delete(id);
 const counts=new Map();for(const id of ids){const r=index.records[id];for(const other of new Set(r[2].map(p=>p[0]).filter(x=>x&&x!==workId))){let n=counts.get(other);if(!n){n={workId:other,layers:{},count:0};counts.set(other,n)}const label=r[0];n.layers[label]=(n.layers[label]||0)+1;n.count++}}
 return {ids:[...ids],unresolved:[...unresolved],neighbors:[...counts.values()].sort((a,b)=>b.count-a.count||a.workId.localeCompare(b.workId))};
}
export async function indexedSelection(ctx,workId,options={}){
 const i=await openPassageIndex(ctx),sel=selectIndex(i,workId,options),wanted=new Set([...sel.ids,...sel.unresolved]),data=new Map(),errors=[];
 const sourceIds=[...new Set([...wanted].map(id=>i.records[id][0]))];
 await Promise.all(sourceIds.map(async id=>{try{
 if(ctx.catalog.sources.find(x=>x.id===id)?.extension){for(const k of wanted)if(i.records[k][0]===id&&i.details[k])data.set(k,i.details[k]);return}
 if(id==='ubs'){const r=await fetch(ctx.catalog.endpoints.ubsGroups);if(!r.ok)throw Error(r.status);for(const g of (await r.text()).trim().split('\n').map(JSON.parse)){if(wanted.has(g.id))data.set(g.id,g)}return}
 const s=ctx.catalog.sources.find(x=>x.id===id);if(!s)throw Error('Unknown source '+id);
 for(const row of await load(s)){const k=s.id+':'+row.key;if(!wanted.has(k))continue;const p=project(s,row);p.provenance={source:s.id,blob:s.blob,sourceCommit:ctx.catalog.sourceCommit,sourceUrl:s.url,pointer:row.pointer};data.set(k,p)}
 }catch(e){errors.push({source:id,error:String(e)})}}));
 function get(id){const r=i.records[id],p=data.get(id);const participants=r[2].map(([workId,locus,scheme,ranges,rawLabel])=>({workId,locus,scheme,ranges,rawLabel}));const s=i.sourceFiles[r[0]];return {...(p||{id,kind:s.kind,standing:'Original record retrieval failed; source pointer retained.'}),indexedParticipants:participants,provenance:p?.provenance??{source:r[0],blob:s.blob,pointer:r[1],sourceUrl:r[0]==='ubs'?ctx.catalog.endpoints.ubsGroups:ctx.catalog.sources.find(x=>x.id===r[0])?.url}}}
 return {results:sel.ids.map(get),unresolved:sel.unresolved.map(get),neighbors:sel.neighbors.map(n=>({...n,neighbor:ctx.works.find(w=>w.id===n.workId)?.label||n.workId})),errors};
}
