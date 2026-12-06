// COMP-AUDIT-01. node run-comp-audit.cjs <comp05.json> <verse-key.json> <coder-A.tsv> <coder-B.tsv>
function run(ep,keys,codes){
 const labels=["decisive: received + ours (probable, certain)","received + ours (all confidences)"],roles=["IMAGE","PROPOSITION","EVENT","ADDRESS"],out=[];
 const comb=(n,k)=>{if(k<0||k>n)return 0;let c=1;for(let i=1;i<=Math.min(k,n-k);i++)c=c*(n-i+1)/i;return c};
 const convolve=(a,b)=>{let z={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=+i+ +j;z[k]=(z[k]||0)+x*y}return z};
 const hyp=(N,a,b)=>{let d={};for(let k=Math.max(0,a+b-N);k<=Math.min(a,b);k++)d[k]=comb(a,k)*comb(N-a,b-k)/comb(N,b);return d};
 const moments=(d,obs)=>{let mean=0,v=0,pLow=0,pHigh=0;for(let [k,x] of Object.entries(d)){mean+=+k*x;if(+k<=obs)pLow+=x;if(+k>=obs)pHigh+=x}for(let [k,x] of Object.entries(d))v+=(+k-mean)**2*x;return {obs,mean,sd:Math.sqrt(v),z:v?(obs-mean)/Math.sqrt(v):null,pLow,pHigh,mass:Object.values(d).reduce((s,x)=>s+x,0)}};
 const sign=c=>c==="IMAGE"?1:c==="PROPOSITION"?-1:0;
 const count=(a,c)=>a.filter(x=>x===c).length;
 for(let label of labels)for(let coder of ["A","B"]){
 let map=new Map(),pool=new Map();for(let k of keys){let cv=k.ref.split(" ").at(-1).split(":").map(Number),v=`(${cv[0]}, ${cv[1]})`;let c=codes[coder][k.id];if(!roles.includes(c))throw Error("invalid code "+k.id);map.set(k.episode+"|"+v,c);if(!pool.has(k.episode))pool.set(k.episode,[]);pool.get(k.episode).push(c)}
 let rows=ep[label]["E1 within the episode"].main.rows.map(r=>{let a=r.A.map(v=>map.get(r.field+"|"+v)),b=r.B.map(v=>map.get(r.field+"|"+v)),all=pool.get(r.field);if([...a,...b].some(x=>!x)||all.length!==r.units)throw Error("join "+r.field);let exclusive=[...r.A.filter(x=>!r.B.includes(x)),...r.B.filter(x=>!r.A.includes(x))].map(v=>map.get(r.field+"|"+v));return {...r,a,b,all,exclusive,onlyA:r.A.filter(x=>!r.B.includes(x)).length,onlyAScore:r.A.filter(x=>!r.B.includes(x)).reduce((s,v)=>s+sign(map.get(r.field+"|"+v)),0),book:r.field.split("'")[1]}});
 function roleAudit(rr){let a=rr.flatMap(x=>x.a),b=rr.flatMap(x=>x.b),obs=rr.reduce((s,x)=>s+x.onlyAScore,0),d={0:1};for(let r of rr){let pos=count(r.exclusive,"IMAGE"),neg=count(r.exclusive,"PROPOSITION"),zero=r.exclusive.length-pos-neg,k=r.onlyA,z={};for(let i=0;i<=pos;i++)for(let j=0;j<=neg;j++){let h=k-i-j;if(h<0||h>zero)continue;z[i-j]=(z[i-j]||0)+comb(pos,i)*comb(neg,j)*comb(zero,h)/comb(r.exclusive.length,k)}d=convolve(d,z)}return {nA:a.length,nB:b.length,S:a.reduce((s,x)=>s+sign(x),0)/a.length-b.reduce((s,x)=>s+sign(x),0)/b.length,exactP:moments(d,obs).pHigh,obsExclusiveScore:obs,dist:d}}
 let un={0:1},strat={0:1},observed=0;let per=[];for(let r of rows){observed+=r.both.length;let u=hyp(r.units,r.a.length,r.b.length),s={0:1};for(let c of roles)s=convolve(s,hyp(count(r.all,c),count(r.a,c),count(r.b,c)));un=convolve(un,u);strat=convolve(strat,s);per.push({field:r.field,observed:r.both.length,unconditional:moments(u,r.both.length),roleConditional:moments(s,r.both.length),rolesA:Object.fromEntries(roles.map(c=>[c,count(r.a,c)])),rolesB:Object.fromEntries(roles.map(c=>[c,count(r.b,c)])),pool:Object.fromEntries(roles.map(c=>[c,count(r.all,c)]))})}
 let full=roleAudit(rows),loo=rows.map(x=>({excluded:x.field,...roleAudit(rows.filter(y=>y!==x))})),lob=[...new Set(rows.map(r=>r.book))].map(b=>({excluded:b,...roleAudit(rows.filter(y=>y.book!==b))}));
 out.push({label,coder,full,uniformOverlap:moments(un,observed),roleConditionedOverlap:moments(strat,observed),leaveOneEpisode:loo,leaveOneBook:lob,perEpisode:per})
 }
 return out
}
const fs=require('fs'); const [a,b,c,d]=process.argv.slice(2).map(x=>fs.readFileSync(x,'utf8'));const parse=s=>Object.fromEntries(s.trim().split(/\r?\n/).slice(1).map(l=>l.split('\t').slice(0,2)));console.log(JSON.stringify(run(JSON.parse(a),JSON.parse(b),{A:parse(c),B:parse(d)}),null,2));
