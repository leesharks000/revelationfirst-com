// node score-readers.cjs ADMIN-KEY.json arms.json
// arms.json = {A:[reader1ResponseArray,reader2ResponseArray,...],B:[...]}
// Explicit abstentions, no automatic semantic adjudication. No inferential p-values.
function score(key,arms){
let seed=20261206;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}const mean=a=>a.length?a.reduce((s,x)=>s+x,0)/a.length:null;
function shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const J=(a,b,k)=>a.slice(0,k).filter(x=>b.slice(0,k).includes(x)).length/k;
function one(arm,k){
let ks=key[arm],n=ks.length,readers=arms[arm];if(!Array.isArray(readers)||readers.length<2)throw Error("Need at least two independent readers in arm "+arm);
let m=readers.map((reader,i)=>{if(!Array.isArray(reader))throw Error("Reader "+i+" not an array");let by=new Map;for(let row of reader){if(by.has(row.query))throw Error("Duplicate query "+row.query);if(!ks.some(x=>x.query===row.query))throw Error("Unknown query "+row.query);let cs=row.abstain?[]:(row.choices||[]).map(c=>typeof c==="string"?c:c.candidate);if(cs.length>3||new Set(cs).size!==cs.length||cs.some(x=>!/^C\d\d$/.test(x)||+x.slice(1)<1||+x.slice(1)>n))throw Error("Invalid choices "+row.query);by.set(row.query,cs)}if(by.size!==n)throw Error("Missing query; explicit abstention required");return ks.map(x=>by.get(x.query))});
function stats(mm){return ks.map((x,i)=>{let a=[];for(let u=0;u<mm.length;u++)for(let v=u+1;v<mm.length;v++)a.push(J(mm[u][i],mm[v][i],k));return {complex:x.complex,overlap:mean(a),hit:mean(mm.map(r=>+r[i].slice(0,k).includes(x.expected))),coverage:mean(mm.map(r=>+(r[i].length>0))),choices:mean(mm.map(r=>Math.min(k,r[i].length)))}})}
let observed=stats(m),nulls=[];for(let t=0;t<1000;t++)nulls.push(mean(stats(m.map(shuf)).map(x=>x.overlap)));let base=mean(nulls),obs=mean(observed.map(x=>x.overlap));return {readers:m.length,n,k,overlap:obs,adjusted:base<1?(obs-base)/(1-base):null,nullMean:base,hit:mean(observed.map(x=>x.hit)),coverage:mean(observed.map(x=>x.coverage)),perComplex:observed.map(x=>({...x,adjusted:base<1?(x.overlap-base)/(1-base):null}))}
}
let out={};for(let k of [1,3]){let a=one("A",k),b=one("B",k);out[k]={A:a,B:b,delta:a.adjusted===null||b.adjusted===null?null:a.adjusted-b.adjusted,hitDelta:a.hit-b.hit,paired:a.perComplex.map(x=>({complex:x.complex,delta:x.adjusted===null||b.perComplex.find(y=>y.complex===x.complex).adjusted===null?null:x.adjusted-b.perComplex.find(y=>y.complex===x.complex).adjusted}))}}return out;
}
const fs=require('fs');console.log(JSON.stringify(score(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
