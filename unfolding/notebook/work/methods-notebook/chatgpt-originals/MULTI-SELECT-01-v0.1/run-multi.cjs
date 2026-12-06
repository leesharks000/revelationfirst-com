// MULTI-01 / SELECT-01 v0.1. Run: node run-multi.cjs > results.json
function experiment(){
  const seed=20261205;let state=seed>>>0;function rng(){state^=state<<13;state^=state>>>17;state^=state<<5;return (state>>>0)/4294967296}
  function bin(n,k,q){let c=1;for(let i=1;i<=k;i++)c=c*(n-i+1)/i;return c*q**k*(1-q)**(n-k)}
  const ns=[3,5,10,20,50],ps=[.25,.65,.90],models=["fork","compiler_independent","compiler_shared","common_milieu"], sels=["all","variable","shared","hub","unusual"];
  const reps=200,m=300,rows=[],limits=[];
  function allowed(s,r,k,n){return s==="all"||s==="variable"&&(k+r>0&&k+r<n+1)||s==="shared"&&k+r>=2||s==="hub"&&r===1||s==="unusual"&&k+r>=2&&k+r<=Math.ceil((n+1)/2)}
  function normalize(a){let z=a.reduce((x,y)=>x+y,0);return a.map(x=>x/z)}
  function winner(scores){let top=Math.max(...scores);let inds=scores.map((s,i)=>Math.abs(s-top)<1e-9?i:-1).filter(i=>i>=0);return inds.length===1?inds[0]:-1}
  for(const n of ns)for(const p of ps){
    const points=[];const ds=models.map(()=>[]),reverse=[];
    for(let r=0;r<=1;r++)for(let k=0;k<=n;k++){
      points.push([r,k]);let a=(1-p)*bin(n,k,.10),b=p*bin(n,k,.70),marg=a+b,q=.10*(1-p)+.70*p;
      const or=k===0?.10:.90;
      ds[0].push(r?b:a);
      ds[1].push(bin(n,k,q)*(r?or:1-or));
      ds[2].push(marg*(r?or:1-or));
      ds[3].push(r?.15*a+.85*b:.85*a+.15*b);
      const posterior=b/marg;reverse.push(marg*(r?posterior:1-posterior));
    }
    const prob=ds.map(normalize),rev=normalize(reverse);
    limits.push({n,p,max_reverse_difference:Math.max(...prob[0].map((v,i)=>Math.abs(v-rev[i])))});
    for(const s of sels){
      const idx=points.map(([r,k],i)=>allowed(s,r,k,n)?i:-1).filter(i=>i>=0);
      const raw=prob.map(a=>idx.map(i=>a[i]));const mass=raw.map(a=>a.reduce((x,y)=>x+y,0));const cond=raw.map(normalize);
      const logsRaw=raw.map(a=>a.map(Math.log)),logs=cond.map(a=>a.map(Math.log));
      for(let t=0;t<models.length;t++){
        const cdf=[];cond[t].reduce((sum,v,i)=>(cdf[i]=sum+v,sum+v),0);cdf[cdf.length-1]=1;
        const scores=[[],[]];let correct=[0,0],abstain=[0,0],conf=[Array(models.length).fill(0),Array(models.length).fill(0)];
        for(let rep=0;rep<reps;rep++){let cnt=Array(idx.length).fill(0);for(let j=0;j<m;j++){let u=rng(),lo=0,hi=cdf.length-1;while(lo<hi){let mid=(lo+hi)>>1;if(u<cdf[mid])hi=mid;else lo=mid+1}cnt[lo]++}
          for(let mode=0;mode<2;mode++){let ls=mode?logs:logsRaw;let w=winner(ls.map(a=>a.reduce((sum,v,i)=>sum+cnt[i]*v,0)));if(w===t)correct[mode]++;if(w<0)abstain[mode]++;else conf[mode][w]++}
        }
        const kl=cond.map(a=>cond[t].reduce((z,v,i)=>z+v*Math.log2(v/a[i]),0));
        rows.push({n,p,selection:s,truth:models[t],retention:mass[t],naive_correct:correct[0],adjusted_correct:correct[1],naive_abstain:abstain[0],adjusted_abstain:abstain[1],naive_confusion:conf[0],adjusted_confusion:conf[1],kl_to_fork:kl[0],kl_to_independent_compiler:kl[1],kl_to_shared_compiler:kl[2],kl_to_common_milieu:kl[3]});
      }
    }
  }
  return {seed,reps,features_per_replicate:m,models,parameters:{p:ps,leaf_given_U0:.10,leaf_given_U1:.70,compiler_OR_flip:.10,milieu_hub_flip:.15},limits,rows};
}
console.log(JSON.stringify(experiment(),null,2));
