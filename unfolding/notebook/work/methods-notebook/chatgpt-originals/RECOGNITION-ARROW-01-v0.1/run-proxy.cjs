// RECOGNITION-ARROW-01 computational proxy, not independent human/model readers.
function run(graph){
let mats=Object.values(graph.all).map(x=>x.matrix),N=mats[0].length;
let seed=891037;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}function shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
function metrics(mats,k=1){let n=mats[0].length;let queries=[];for(let i=0;i<n;i++){let choices=mats.map(m=>m[i].map((s,j)=>[s,j,rand()]).sort((a,b)=>b[0]-a[0]||a[2]-b[2]).slice(0,k).map(a=>a[1]));let agreement=[],acc=choices.map(a=>a.includes(i)?1:0);for(let a=0;a<choices.length;a++)for(let b=a+1;b<choices.length;b++)agreement.push(choices[a].filter(x=>choices[b].includes(x)).length/k);queries.push({i,agreement:mean(agreement),accuracy:mean(acc),choices})}return {agreement:mean(queries.map(x=>x.agreement)),accuracy:mean(queries.map(x=>x.accuracy)),adjusted:(mean(queries.map(x=>x.agreement))-k/n)/(1-k/n),queries}}
const tr=m=>m[0].map((_,j)=>m.map(row=>row[j]));
let graphRuns={};for(let k of [1,3,5]){let revToGal=metrics(mats,k),galToRev=metrics(mats.map(tr),k);graphRuns[k]={revToGal,galToRev,delta:galToRev.adjusted-revToGal.adjusted,accDelta:galToRev.accuracy-revToGal.accuracy}}
let sample=(n,V)=>shuf(Array.from({length:V},(_,i)=>i)).slice(0,n);
let controls={};
for(let type of ["retain_add","delete","balanced_rewrite","identity","repeated_source","repeated_target"]){
 let runs=[];for(let rep=0;rep<240;rep++){let n=24,V=96,base=Array.from({length:n},()=>sample(12,V)),target=base.map((a,i)=>{if(type==="identity")return a.slice();if(type==="delete")return shuf(a).slice(0,5);if(type==="retain_add")return [...a,...sample(10,V).filter(x=>!a.includes(x))];if(type==="balanced_rewrite")return [...new Set([...shuf(a).slice(0,6),...sample(6,V)])];if(type==="repeated_source")return [...new Set([...a.slice(0,5),...sample(8,V)])];if(type==="repeated_target")return [...new Set([...a.slice(0,5),...sample(3,12)])];});
 if(type==="repeated_source"){for(let i=0;i<n;i+=2){base[i+1]=base[i].slice();target[i+1]=[...new Set([...base[i].slice(0,5),...sample(8,V)])]}}
 if(type==="repeated_target"){for(let i=0;i<n;i+=2){target[i+1]=target[i].slice();}}
 let ms=Array.from({length:8},()=>{let w=Array.from({length:V},()=>.4+rand()*1.2);return base.map(a=>target.map(b=>{let common=a.filter(x=>b.includes(x)).reduce((s,x)=>s+w[x],0);let norm=Math.sqrt(a.reduce((s,x)=>s+w[x],0)*b.reduce((s,x)=>s+w[x],0));return common/norm}))});
 let a=metrics(ms.map(tr)),b=metrics(ms);runs.push({delta:a.adjusted-b.adjusted,accDelta:a.accuracy-b.accuracy,a:a.adjusted,b:b.adjusted,accA:a.accuracy,accB:b.accuracy})}
 controls[type]={n:runs.length,meanDelta:mean(runs.map(x=>x.delta)),meanAccDelta:mean(runs.map(x=>x.accDelta)),positive:runs.filter(x=>x.delta>1e-9).length,negative:runs.filter(x=>x.delta< -1e-9).length,tie:runs.filter(x=>Math.abs(x.delta)<=1e-9).length,meanA:mean(runs.map(x=>x.a)),meanB:mean(runs.map(x=>x.b)),meanAccA:mean(runs.map(x=>x.accA)),meanAccB:mean(runs.map(x=>x.accB)),runs}}
return {graphRuns,controls};
}
console.log(JSON.stringify(run(JSON.parse(require('fs').readFileSync(process.argv[2],'utf8'))),null,2));
