// node score-full.cjs ADMIN-KEY.json responses.json
// responses.json = {A:[readerTSVstring or responseArray,...],B:[...]}; each reader must cover all 114 queries. Null adjusted agreement means marginal collapse, not perfect evidence.
function score(key,arms,perms=1000){
 let seed=112358;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
 const mean=x=>x.reduce((s,v)=>s+v,0)/x.length;
 function shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 function parse(reader,ks){
  if(typeof reader==="string")reader=reader.split(/\r?\n/).filter(l=>/^Q\d{3}\t/.test(l)).map(l=>{let [query,...fields]=l.split("\t");return {query,choices:fields.slice(0,3).filter(x=>x!=="-"&&x!=="ABSTAIN"&&x!=="").map(x=>x.trim()),confidence:fields[3],reason:fields.slice(4).join("\t")}});
  if(!Array.isArray(reader))throw Error("Invalid reader format");
  let map=new Map;
  for(let row of reader){if(!ks.some(k=>k.query===row.query)||map.has(row.query))throw Error("Unknown or duplicate query "+row.query);let choices=(row.abstain?[]:row.choices||[]).map(c=>typeof c==="string"?c:c.candidate);if(choices.length>3||new Set(choices).size!==choices.length||choices.some(c=>!/^C\d{3}$/.test(c)||+c.slice(1)<1||+c.slice(1)>114))throw Error("Invalid choice "+row.query);map.set(row.query,choices)}
  if(map.size!==114)throw Error("Incomplete reader: "+map.size+" of 114; explicit abstentions required");
  return ks.map(k=>map.get(k.query))
 }
 function one(arm,k){
  let ks=key[arm],rs=arms[arm];if(ks.length!==114||!Array.isArray(rs)||rs.length<2)throw Error("Need 114 queries and at least 2 readers per arm");
  let m=rs.map(r=>parse(r,ks)),n=m.length;
  const agreement=mm=>ks.map((_,i)=>{let sum=0,c=0;for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){sum+=mm[a][i].slice(0,k).filter(x=>mm[b][i].slice(0,k).includes(x)).length/k;c++}return sum/c});
  let obs=agreement(m),nulls=Array.from({length:perms},()=>mean(agreement(m.map(shuf)))),base=mean(nulls),adj=base<1-1e-12?(mean(obs)-base)/(1-base):null;
  let per=ks.map((x,i)=>({logion:x.logion,overlap:obs[i],hit:mean(m.map(r=>+r[i].slice(0,k).includes(x.expected))),coverage:mean(m.map(r=>+(r[i].length>0))),choices:mean(m.map(r=>Math.min(k,r[i].length))),firsts:m.map(r=>r[i][0]||null),selections:m.map(r=>r[i])})).sort((a,b)=>a.logion-b.logion);
  return {n,queryCount:ks.length,k,rawOverlap:mean(obs),nullOverlap:base,adjustedOverlap:adj,hit:mean(per.map(x=>x.hit)),coverage:mean(per.map(x=>x.coverage)),meanChoices:mean(per.map(x=>x.choices)),perLogion:per,perReader:m.map(r=>({hit:mean(r.map((x,i)=>+x.slice(0,k).includes(ks[i].expected))),coverage:mean(r.map(x=>+(x.length>0)))}))}
 }
 let results={};for(let k of [1,3]){let a=one("A",k),b=one("B",k);results[k]={A:a,B:b,deltaAdjusted:a.adjustedOverlap===null||b.adjustedOverlap===null?null:a.adjustedOverlap-b.adjustedOverlap,deltaHit:a.hit-b.hit,deltaRaw:a.rawOverlap-b.rawOverlap,perLogion:a.perLogion.map((x,i)=>({logion:x.logion,deltaHit:x.hit-b.perLogion[i].hit,deltaOverlap:x.overlap-b.perLogion[i].overlap}))}}
 return results
}
const fs=require('fs');console.log(JSON.stringify(score(...process.argv.slice(2).map(p=>JSON.parse(fs.readFileSync(p,'utf8')))),null,2));
