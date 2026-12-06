function run(corpus,ablate=false){
const N=114,ids=Array.from({length:N},(_,i)=>i+1);
let seed=6012026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
const lex=s=>s.toLowerCase().replace(/[’‘]/g,"'").match(/[a-z]+(?:'[a-z]+)?/g)||[];
const specs=[
["question",/\?/g],["conditional",/\b(?:if|unless|whether|provided)\b/g],["temporal",/\b(?:when|then|before|after|until|while|once|during|already)\b/g],["negation",/\b(?:not|no|never|neither|nor|nothing|nobody|cannot|can't|won't|don't|doesn't|didn't|isn't|aren't|wasn't|weren't|without)\b/g],["alternatives",/\b(?:or|either|neither|nor)\b/g],["contrast",/\b(?:but|rather|instead|yet|although|though|however)\b/g],["cause",/\b(?:because|for|since|therefore|so that|so)\b/g],["analogy",/\b(?:like|likeness|compared|compare|as if|as though)\b/g],["reportedSpeech",/\b(?:said|asked|told|answered|replied|spoke|say|says)\b/g],["universal",/\b(?:whoever|anyone|everyone|every|all|each|whatever|wherever|whomever|whenever)\b/g],["modal",/\b(?:must|should|shall|will|would|could|can|may|might|can't|won't)\b/g],["number",/\b(?:one|two|three|four|five|six|seven|eight|nine|ten|twelve|hundred|thousand|million|billion|first|second|third|last|[0-9]+)\b/g],["firstPerson",/\b(?:i|me|my|mine|myself|we|our|us)\b/g],["secondPerson",/\b(?:you|your|yours|yourself|yourselves)\b/g],["thirdPerson",/\b(?:he|she|they|him|her|them|his|their|hers|himself|herself|themselves)\b/g],["imperativeMarker",/\b(?:let|look|listen|hear|seek|search|come|go|give|take|know|make|become|beware|blessed|woe)\b/g],["deictic",/\b(?:here|there|this|that|these|those)\b/g],["parallelLink",/\b(?:and|both|also|again|same|another|other)\b/g],["pluralCollective",/\b(?:disciples|followers|people|others|men|women|children|those)\b/g],["quotation",/[“"]/g],["exclamation",/!/g]];
let features=["logWords","logSentences","meanSentenceWords","repeatedTypeFraction","repeatedBigramFraction",...specs.map(x=>x[0])];
function feat(s){
 let t=s.toLowerCase().replace(/[’‘]/g,"'"),w=lex(t),ss=t.split(/[.!?]+/).filter(x=>lex(x).length),b=w.slice(1).map((x,i)=>w[i]+" "+x);
 return [Math.log1p(w.length),Math.log1p(ss.length),Math.log1p(w.length/Math.max(1,ss.length)),1-new Set(w).size/Math.max(1,w.length),1-new Set(b).size/Math.max(1,b.length),...specs.map(([k,re])=>Math.log1p((t.match(re)||[]).length))];
}
let F=Object.fromEntries(["Thomas","Antioch"].map(b=>[b,ids.map(i=>feat(corpus[b][i]))]));
if(ablate){let keep=features.map((x,i)=>({x,i})).filter(({x})=>!['logWords','logSentences','meanSentenceWords','repeatedTypeFraction','repeatedBigramFraction','reportedSpeech','quotation','question','exclamation'].includes(x)).map(x=>x.i);features=keep.map(i=>features[i]);for(let b of Object.keys(F))F[b]=F[b].map(row=>keep.map(i=>row[i]));} const D=features.length;
function avg(rows){return Array.from({length:D},(_,j)=>mean(rows.map(x=>x[j])))}
function standardize(rows,train){let mu=avg(train.map(i=>rows[i])),sd=mu.map((m,j)=>Math.max(.12,Math.sqrt(mean(train.map(i=>(rows[i][j]-m)**2)))));return {mu,sd,z:rows.map(row=>row.map((x,j)=>(x-mu[j])/sd[j]))}}
function solve(A,b){let m=A.map((r,i)=>[...r,b[i]]),n=m.length;for(let j=0;j<n;j++){let p=j;for(let i=j+1;i<n;i++)if(Math.abs(m[i][j])>Math.abs(m[p][j]))p=i;[m[j],m[p]]=[m[p],m[j]];let d=m[j][j];if(Math.abs(d)<1e-10)throw Error("singular");for(let k=j;k<=n;k++)m[j][k]/=d;for(let i=0;i<n;i++){if(i===j)continue;let f=m[i][j];for(let k=j;k<=n;k++)m[i][k]-=f*m[j][k]}}return m.map(r=>r[n])}
function fit(X,Y,train,lambda=20){let p=X[0].length, xx=Array.from({length:p},(_,j)=>Array.from({length:p},(_,k)=>train.reduce((s,i)=>s+X[i][j]*X[i][k],0)+(j===k&&j>0?lambda:0)));return Array.from({length:D},(_,j)=>solve(xx,Array.from({length:p},(_,k)=>train.reduce((s,i)=>s+X[i][k]*Y[i][j],0))))}
const predict=(beta,x)=>beta.map(b=>b.reduce((s,v,j)=>s+v*x[j],0));
const mse=(a,b)=>mean(a.map((x,j)=>(x-b[j])**2));
function rank(pred,targets,test,i){let a=test.map(j=>[j,mse(pred,targets[j])]),val=a.find(x=>x[0]===i)[1];let better=a.filter(x=>x[1]<val-1e-9).length,tie=a.filter(x=>Math.abs(x[1]-val)<=1e-9).length;return {rank:better+(tie+1)/2,hit1:better===0?1/tie:0,hit5:Math.max(0,Math.min(tie,5-better))/tie}}
let split=shuffle(ids.map(i=>i-1)),trainingSets=Array.from({length:6},(_,f)=>Array.from({length:20},(_,j)=>split[(f*20+j)%N]));
let law={};
for(let [src,dst]of [["Thomas","Antioch"],["Antioch","Thomas"]]){
let folds=[];for(let [f,tr]of trainingSets.entries()){
let test=ids.map(i=>i-1).filter(i=>!tr.includes(i));let a=standardize(F[src],tr),b=standardize(F[dst],tr);
let X=a.z.map(z=>[1,...z]),Y=b.z,R=Y.map((v,i)=>v.map((x,j)=>x-a.z[i][j])),beta=fit(X,R,tr,80),perm=shuffle(tr),badR=R.slice();tr.forEach((i,j)=>badR[i]=R[perm[j]]);let bad=fit(X,badR,tr,80);
let rows=test.map(i=>({i:i+1,identity:rank(a.z[i],Y,test,i),learned:rank(predict(beta,X[i]).map((x,j)=>x+a.z[i][j]),Y,test,i),shuffled:rank(predict(bad,X[i]).map((x,j)=>x+a.z[i][j]),Y,test,i),meanTarget:rank(Array(D).fill(0),Y,test,i)}));
folds.push({f,train:tr.map(i=>i+1),rows,metrics:Object.fromEntries(["identity","learned","shuffled","meanTarget"].map(k=>[k,{top1:mean(rows.map(x=>x[k].hit1)),top5:mean(rows.map(x=>x[k].hit5)),mrr:mean(rows.map(x=>1/x[k].rank)),meanRank:mean(rows.map(x=>x[k].rank))}]))})
}
law[src+"->"+dst]={folds,summary:Object.fromEntries(["identity","learned","shuffled","meanTarget"].map(k=>[k,Object.fromEntries(["top1","top5","mrr","meanRank"].map(metric=>[metric,mean(folds.map(f=>f.metrics[k][metric]))]))]))}
}
let lacuna={};
for(let [src,dst]of [["Thomas","Antioch"],["Antioch","Thomas"]]){
let rows=[];for(let f=0;f<5;f++){let test=ids.map(i=>i-1).filter(i=>i%5===f),tr=ids.map(i=>i-1).filter(i=>i%5!==f);let a=standardize(F[src],tr),b=standardize(F[dst],tr);
let C=ids.map(n=>{let i=n-1,near=[i-2,i-1,i+1,i+2].filter(j=>j>=0&&j<N&&!test.includes(j));return avg(near.map(j=>b.z[j]))});
let X0=C.map(c=>[1,...c]),X1=C.map((c,i)=>[1,...c,...a.z[i]]);let perm=shuffle(tr),badX=X1.slice();tr.forEach((i,j)=>badX[i]=[1,...C[i],...a.z[perm[j]]]);let B0=fit(X0,b.z,tr),B1=fit(X1,b.z,tr),bad=fit(badX,b.z,tr);let randomTest=shuffle(test);
for(let [j,i]of test.entries()){let p0=predict(B0,X0[i]),p1=predict(B1,X1[i]),ps=predict(B1,[1,...C[i],...a.z[randomTest[j]]]),pb=predict(bad,X1[i]);rows.push({i:i+1,fold:f,context:mse(p0,b.z[i]),key:mse(p1,b.z[i]),wrongKey:mse(ps,b.z[i]),shuffledTraining:mse(pb,b.z[i]),keyOnly:mse(a.z[i],b.z[i]),mean:mse(Array(D).fill(0),b.z[i]),featureSquaredErrors:{context:p0.map((v,j)=>(v-b.z[i][j])**2),key:p1.map((v,j)=>(v-b.z[i][j])**2)}})}
}
let metrics=Object.fromEntries(["context","key","wrongKey","shuffledTraining","keyOnly","mean"].map(k=>[k,mean(rows.map(r=>r[k]))]));lacuna[src+"->"+dst]={rows,metrics,relativeImprovement:(metrics.context-metrics.key)/metrics.context,improved:rows.filter(x=>x.key<x.context).length,featureGains:features.map((name,j)=>({name,gain:mean(rows.map(x=>x.featureSquaredErrors.context[j]-x.featureSquaredErrors.key[j]))}))}
}
return {features,law,lacuna,notes:"Surface-form structural features only. Same-number labels. Ridge lambda 20 fixed. LAW 6 overlapping heldout folds, no independent folds; chance top1 1/94. LACUNA 5 folds, test targets excluded from all neighborhood features; training target neighbors may include other training targets; no target at focal address in context. Wrong key test permutation allows occasional fixed points. No human or LLM reader results. No historical direction inference."}
}
const fs=require('fs');const c=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));console.log(JSON.stringify({residualAll:run(c,false),residualAblated:run(c,true)},null,2));
