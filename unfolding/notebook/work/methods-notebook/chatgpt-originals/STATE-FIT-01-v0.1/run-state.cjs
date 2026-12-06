// STATE-01 v0.1. node run-state.cjs > state-results.json
function run(){
 const seed=20261207;let st=seed;function rng(){st^=st<<13;st^=st>>>17;st^=st<<5;return(st>>>0)/4294967296}
 const draw=n=>Math.floor(rng()*n), M=32, reps=500, truths=["A_direct","C_direct","S_reactivation","independent","shared_plan","reverse_A","switch"];
 const rows=[],models=["A","C","S","null"];
 function sample(K,e,truth){let a=draw(M),c=draw(M),s=draw(M),y;const noisy=x=>rng()<e?draw(K):x%K;
 if(truth==="reverse_A"){y=draw(K);a=rng()<e?draw(M):y+K*draw(M/K)}
 else if(truth==="A_direct"||truth==="shared_plan")y=noisy(a);
 else if(truth==="C_direct")y=noisy(c);
 else if(truth==="S_reactivation")y=noisy(s);
 else if(truth==="switch")y=noisy(rng()<.5?a:c);
 else y=draw(K);
 return {a,c,s,y};}
 function classify(K,e,samples,mult){let scores=[0,0,0],match=1-e+e/K,miss=e/K;
 for(let x of samples)for(let j=0;j<3;j++){let hit=x[["a","c","s"][j]]%K===x.y;scores[j]+=mult*Math.log((hit?match:miss)*K)}
 scores.push(0);let order=[0,1,2].sort((i,j)=>scores[j]-scores[i]);let best=order[0];if(scores[best]<Math.log(20))return scores[best]<Math.log(3)?"null":"abstain";if(scores[best]-scores[order[1]]<Math.log(3))return "abstain";return models[best]}
 for(const K of [2,8])for(const e of [.05,.25])for(const m of [4,16,64])for(const block of [1,4])for(const truth of truths){let raw=Object.fromEntries([...models,"abstain"].map(x=>[x,0])),corrected={...raw};for(let rep=0;rep<reps;rep++){let samples=Array.from({length:m/block},()=>sample(K,e,truth));raw[classify(K,e,samples,block)]++;corrected[classify(K,e,samples,1)]++}rows.push({K,e,m,block,truth,raw,corrected})}
 return {seed,M,reps,thresholds:{bf_vs_null:20,bf_vs_runner:3,null_if_best_bf_below:3},truths,rows}
}
console.log(JSON.stringify(run(),null,2));
