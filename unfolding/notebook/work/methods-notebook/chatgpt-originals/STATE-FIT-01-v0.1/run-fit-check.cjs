// FIT-CHECK-01 v0.1. node run-fit-check.cjs ../GENRE-01-v0.1/results.json > fit-results.json
function run(fitData){
 const seed=20261208;let st=seed;function rng(){st^=st<<13;st^=st>>>17;st^=st<<5;return(st>>>0)/4294967296}
 const models=fitData.models,truths=[...models,"reverse_fork","mixed"],testReps=100,rowsPer=240,standard=80,reference=199,alpha=.05;
 const clip=x=>Math.max(.015,Math.min(.985,x)),jitter=(x,d)=>clip(x+d*(2*rng()-1)),logistic=x=>1/(1+Math.exp(-x));
 function params(regime){let shifted=regime==="shifted";return {p:Array.from({length:3},()=>jitter(shifted?.78:.55,.14)),q0:Array.from({length:3},()=>Array.from({length:3},()=>jitter(shifted?.19:.10,.07))),q1:Array.from({length:3},(_,t)=>Array.from({length:3},(_,g)=>jitter(t===g?(shifted?.63:.84):(shifted?.42:.32),.10))),noise:jitter(shifted?.20:.10,.04),milieu:jitter(shifted?.25:.12,.04)}}
 function decision(kind,k,t,n){return kind==="union"?+(k.reduce((s,x)=>s+x,0)>0):+(k[t]>=Math.ceil(n/2)&&k.reduce((s,x,g)=>s+(g===t?0:x),0)>=Math.ceil(n*.35))}
 function binDraw(n,p){let k=0;for(let i=0;i<n;i++)k+=+(rng()<p);return k}
 function generate(n,kind,par){let t=Math.floor(3*rng()),u=+(rng()<par.p[t]),k=Array.from({length:3},(_,g)=>binDraw(n,(u?par.q1:par.q0)[t][g])),r;if(kind==="mixed")kind=rng()<.5?"fork":"complement";
 if(kind==="fork")r=u;else if(kind==="reverse_fork"){let odds=Math.log(par.p[t]/(1-par.p[t]));for(let g=0;g<3;g++){let a=par.q1[t][g],b=par.q0[t][g];odds+=k[g]*Math.log(a/b)+(n-k[g])*Math.log((1-a)/(1-b))}r=+(rng()<logistic(odds))}
 else if(kind==="milieu")r=u^+(rng()<par.milieu);else r=decision(kind,k,t,n)^+(rng()<par.noise);return {t,k,r}}
 function bin(n,k,p){let c=1;for(let i=1;i<=k;i++)c=c*(n-i+1)/i;return c*p**k*(1-p)**(n-k)}
 function joint(x,n,kind,fit){let v=fit[x.t],a=1-v.p,b=v.p;for(let g=0;g<3;g++){a*=bin(n,x.k[g],v.q0[g]);b*=bin(n,x.k[g],v.q1[g])}if(kind==="fork")return (x.r?b:a)/3;if(kind==="milieu")return (a*(x.r?v.h0:1-v.h0)+b*(x.r?v.h1:1-v.h1))/3;let c=v.c[decision(kind,x.k,x.t,n)];return (a+b)*(x.r?c:1-c)/3}
 const cells=[],calInfo=[];
 for(let n of [4,8]){let fits=fitData.fits.find(x=>x.n===n).fits,tab={},mass=Array(4).fill(0);for(let t=0;t<3;t++)for(let a=0;a<=n;a++)for(let b=0;b<=n;b++)for(let c=0;c<=n;c++)for(let r=0;r<=1;r++){let x={t,k:[a,b,c],r},p=models.map((m,i)=>joint(x,n,m,fits[i]));tab[[t,a,b,c,r].join(",")]=p.map(Math.log2);if(r)p.forEach((v,i)=>mass[i]+=v)}
 for(let sel of ["all","hub"]){
 function summary(kind,regime){let par=params(regime),v=Array(36).fill(0),ll=Array(4).fill(0);for(let j=0;j<rowsPer;){let x=generate(n,kind,par);if(sel==="hub"&&!x.r)continue;j++;let [a,b,c]=x.k.map(z=>z/n),r=x.r,off=12*x.t;let v0=[1,r,a,b,c,a*a,b*b,c*c,a*b,a*c,b*c,r*(a+b+c)/3];v0.forEach((z,i)=>v[off+i]+=z/rowsPer);let z=tab[[x.t,...x.k,r].join(",")];z.forEach((y,i)=>ll[i]+=(y-(sel==="hub"?Math.log2(mass[i]):0))/rowsPer)}
 return {v,ll}}
 let calibrations=models.map((m,i)=>{let v=Array.from({length:standard},()=>{let a=summary(m,"matched");return [...a.v,a.ll[i]]});let means=v[0].map((_,j)=>v.reduce((s,x)=>s+x[j],0)/standard),sds=means.map((mu,j)=>Math.max(.005,Math.sqrt(v.reduce((s,x)=>s+(x[j]-mu)**2,0)/(standard-1))));let score=a=>Math.max(...[...a.v,a.ll[i]].map((x,j)=>Math.abs(x-means[j])/sds[j]));let refs=Array.from({length:reference},()=>score(summary(m,"matched")));calInfo.push({n,sel,model:m,means,sds,refs});return {score,refs}})
 for(let reg of ["matched","shifted"])for(let truth of truths){let counts={rejected_all:0,single:0,multiple:0,accepted_true_family:0,relative_correct:0,relative_abstain:0,relative_wrong:0,relative_winner_rejected:0,single_correct:0,single_wrong:0},sets={};for(let rep=0;rep<testReps;rep++){let a=summary(truth,reg),p=calibrations.map(c=>(1+c.refs.filter(z=>z>=c.score(a)).length)/(reference+1)),accept=models.filter((_,i)=>p[i]>alpha),key=accept.join("+")||"NONE";sets[key]=(sets[key]||0)+1;let target=truth==="reverse_fork"?"fork":truth;if(accept.includes(target))counts.accepted_true_family++;if(!accept.length)counts.rejected_all++;else if(accept.length===1){counts.single++;if(accept[0]===target)counts.single_correct++;else counts.single_wrong++}else counts.multiple++;let ix=[0,1,2,3].sort((i,j)=>a.ll[j]-a.ll[i]);if(a.ll[ix[0]]-a.ll[ix[1]]<.03)counts.relative_abstain++;else if(models[ix[0]]===target)counts.relative_correct++;else counts.relative_wrong++;if(!accept.includes(models[ix[0]]))counts.relative_winner_rejected++}cells.push({n,works:3*n,sel,reg,truth,counts,sets})}
 }}
 return {seed,models,truths,testReps,rowsPer,standard,reference,alpha,calInfo,cells};
}
console.log(JSON.stringify(run(JSON.parse(require('fs').readFileSync(process.argv[2] || '../GENRE-01-v0.1/results.json','utf8'))),null,2));
