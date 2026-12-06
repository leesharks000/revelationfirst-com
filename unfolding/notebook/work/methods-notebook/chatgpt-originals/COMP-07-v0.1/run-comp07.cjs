// COMP-07 exploratory conditional subset likelihood. Node.js.
function run(ep,keys,codes,wh){
 const roles=["IMAGE","PROPOSITION","ADDRESS"], labels=["decisive: received + ours (probable, certain)","received + ours (all confidences)"];
 const booksByRef=new Map();for(let r of wh){if(!r.lxx||!r.nt_resolved)continue;let b=r.nt.split(" ")[0];if(["REV","GAL"].includes(b))continue;if(!booksByRef.has(r.lxx))booksByRef.set(r.lxx,new Set());booksByRef.get(r.lxx).add(b)}
 const keyByEpisode=new Map();for(let k of keys){if(!keyByEpisode.has(k.episode))keyByEpisode.set(k.episode,[]);keyByEpisode.get(k.episode).push(k)}
 function lz(w,k){let d=Array(k+1).fill(0);d[0]=1;for(let v of w)for(let j=k;j>0;j--)d[j]+=v*d[j-1];return Math.log(d[k])}
 function ll(x,beta,offset,first,second,role,sal){let weights=x.v.map(v=>{let z=sal?beta[offset]*v.sal:0;if(role)for(let j=0;j<3;j++)z+=beta[offset+j+1]*(v.role===roles[j]);if(first&&v[first])z+=beta[8];return z});let k=x.v.filter(v=>v[second]).length;return weights.reduce((s,w,i)=>s+(x.v[i][second]?w:0),0)-lz(weights.map(Math.exp),k)}
 const specs=[{name:"uniform",role:false,sal:false},{name:"salience",role:false,sal:true},{name:"role",role:true,sal:false},{name:"combined",role:true,sal:true},{name:"R_first",role:true,sal:true,first:"a"},{name:"G_first",role:true,sal:true,first:"b"},{name:"R_first_free",role:true,sal:true,first:"a",free:true},{name:"G_first_free",role:true,sal:true,first:"b",free:true}];
 function score(x,b,s){return ll(x,b,0,s.first==="b"?"b":null,"a",s.role,s.sal)+ll(x,b,4,s.first==="a"?"a":null,"b",s.role,s.sal)}
 function fit(rows,s){let b=Array(9).fill(0),active=[];for(let o of [0,4]){if(s.sal)active.push(o);if(s.role)active.push(o+1,o+2,o+3)}if(s.first)active.push(8);const objective=v=>rows.reduce((a,x)=>a+score(x,v,s),0)-.5*v.reduce((a,x)=>a+x*x,0);let best=objective(b);for(let step of [1,.5,.25,.125,.0625])for(let it=0;it<12;it++){let change=false;for(let j of active){let cand=b,top=best;for(let dir of [-1,1]){let z=b.slice();z[j]=Math.max(-4,Math.min(j===8&&!s.free?0:4,z[j]+dir*step));let q=objective(z);if(q>top+1e-10){top=q;cand=z}}if(cand!==b){b=cand;best=top;change=true}}if(!change)break}return {b,objective:best}}
 let results=[],pairs=[];
 for(let label of labels)for(let coder of ["A","B"]){
 let rows=ep[label]["E1 within the episode"].main.rows.map(r=>({field:r.field,book:r.field.split("'")[1],v:keyByEpisode.get(r.field).map(k=>{let [c,v]=k.ref.split(" ").at(-1).split(":").map(Number),cv=`(${c}, ${v})`;return {ref:k.ref,role:codes[coder][k.id],sal:Math.log1p(booksByRef.get(k.ref)?.size||0),a:r.A.includes(cv),b:r.B.includes(cv),others:[...(booksByRef.get(k.ref)||[])]}})}));
 for(let x of rows){if(x.v.length!==ep[label]["E1 within the episode"].main.rows.find(r=>r.field===x.field).units)throw Error("pool")}
 let books=[...new Set(rows.map(r=>r.book))];let modelResults=specs.map(s=>{let folds=books.map(book=>{let tr=rows.filter(x=>x.book!==book),te=rows.filter(x=>x.book===book),f=fit(tr,s);return {book,train:tr.length,test:te.length,coeff:f.b,logScore:te.reduce((z,x)=>z+score(x,f.b,s),0)}});return {name:s.name,logScore:folds.reduce((z,x)=>z+x.logScore,0),folds,full:fit(rows,s)}});results.push({label,coder,episodes:rows.length,books:books.length,modelResults,rows});
 // WH-only book-against-book comparisons on identical coded episode subset (selected on RE/GA).
 // Avoid using asymmetrically expanded R/G attachments: WH resolved rows only.
 }
 const whSet=new Map();for(let r of wh){if(!r.lxx||!r.nt_resolved)continue;let b=r.nt.split(" ")[0];if(!whSet.has(b))whSet.set(b,new Set());whSet.get(b).add(r.lxx)}
 const allE=[...keyByEpisode.entries()];for(let [b,set] of whSet){if(b==="REV")continue;let shared=allE.map(([e,ks])=>({e,ks,a:ks.filter(k=>whSet.get("REV").has(k.ref)),b:ks.filter(k=>set.has(k.ref))})).filter(x=>x.a.length&&x.b.length);let obs=0,mean=0,varr=0;for(let x of shared){let N=x.ks.length,a=x.a.length,b=x.b.length;obs+=x.a.filter(k=>set.has(k.ref)).length;mean+=a*b/N;if(N>1)varr+=a*b*(N-a)*(N-b)/(N*N*(N-1))}pairs.push({book:b,fields:shared.length,obs,mean,z:varr?(obs-mean)/Math.sqrt(varr):null})}
 return {specs,results,pairs}
}
const fs=require('fs');const [a,b,c,d,e]=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));const parse=s=>Object.fromEntries(s.trim().split(/\r?\n/).slice(1).map(l=>l.split('\t').slice(0,2)));console.log(JSON.stringify(run(JSON.parse(a),JSON.parse(b),{A:parse(c),B:parse(d)},JSON.parse(e)),null,2));
