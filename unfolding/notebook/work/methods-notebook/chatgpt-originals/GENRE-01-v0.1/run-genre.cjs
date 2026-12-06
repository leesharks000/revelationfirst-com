// GENRE-01 v0.1. Node.js, no dependencies. node run-genre.cjs > reproduced.json
function run(){
 const seed=20261206;let st=seed;function rng(){st^=st<<13;st^=st>>>17;st^=st<<5;return(st>>>0)/4294967296}
 const clip=x=>Math.max(.015,Math.min(.985,x));const jitter=(x,d)=>clip(x+d*(2*rng()-1));
 const models=["fork","union","complement","milieu"], truths=[...models,"reverse_fork","mixed"], regimes=["matched","shifted"];
 const log=x=>Math.log(Math.max(x,1e-300)),logistic=x=>1/(1+Math.exp(-x));
 function params(regime){let shifted=regime==="shifted";return {p:Array.from({length:3},()=>jitter(shifted?.78:.55,.14)),q0:Array.from({length:3},(_,t)=>Array.from({length:3},(_,g)=>jitter(shifted?.19:.10,.07))),q1:Array.from({length:3},(_,t)=>Array.from({length:3},(_,g)=>jitter(t===g?(shifted?.63:.84):(shifted?.42:.32),.10))),noise:jitter(shifted?.20:.10,.04),milieu:jitter(shifted?.25:.12,.04)}}
 function decision(kind,k,t,n){return kind==="union"?+(k.reduce((s,x)=>s+x,0)>0):+(k[t]>=Math.ceil(n/2)&&k.reduce((s,x,g)=>s+(g===t?0:x),0)>=Math.ceil(n*.35))}
 function binDraw(n,p){let k=0;for(let i=0;i<n;i++)k+=+(rng()<p);return k}
 function generate(n,kind,par){let t=Math.floor(3*rng());let u=+(rng()<par.p[t]);let k=Array.from({length:3},(_,g)=>binDraw(n,(u?par.q1:par.q0)[t][g]));let r;
 if(kind==="mixed")kind=rng()<.5?"fork":"complement";
 if(kind==="fork")r=u;else if(kind==="reverse_fork"){
 let odds=log(par.p[t]/(1-par.p[t]));for(let g=0;g<3;g++){let a=par.q1[t][g],b=par.q0[t][g];odds+=k[g]*log(a/b)+(n-k[g])*log((1-a)/(1-b))}r=+(rng()<logistic(odds));
 }else if(kind==="milieu")r=u^+(rng()<par.milieu);else r=decision(kind,k,t,n)^+(rng()<par.noise);return {t,k,r}}
 function fitFork(data,n){return Array.from({length:3},(_,t)=>{let d=data.filter(x=>x.t===t),b=d.filter(x=>x.r===1),a=d.filter(x=>x.r===0);return {p:(b.length+.5)/(d.length+1),q0:Array.from({length:3},(_,g)=>(a.reduce((s,x)=>s+x.k[g],0)+.5)/(a.length*n+1)),q1:Array.from({length:3},(_,g)=>(b.reduce((s,x)=>s+x.k[g],0)+.5)/(b.length*n+1))}})}
 function fitMix(data,n,kind){return Array.from({length:3},(_,t)=>{let d=data.filter(x=>x.t===t),hub=kind==="milieu";let p=.5,q0=[.12,.12,.12],q1=[.5,.5,.5],h0=.15,h1=.85;
 for(let it=0;it<65;it++){let z=0,s0=[0,0,0],s1=[0,0,0],r0=0,r1=0;for(let x of d){let o=log(p/(1-p));for(let g=0;g<3;g++)o+=x.k[g]*log(q1[g]/q0[g])+(n-x.k[g])*log((1-q1[g])/(1-q0[g]));if(hub)o+=x.r?log(h1/h0):log((1-h1)/(1-h0));let w=logistic(o);z+=w;for(let g=0;g<3;g++){s0[g]+=(1-w)*x.k[g];s1[g]+=w*x.k[g]}r0+=(1-w)*x.r;r1+=w*x.r}
 p=(z+.5)/(d.length+1);q0=s0.map(s=>(s+.5)/((d.length-z)*n+1));q1=s1.map(s=>(s+.5)/(z*n+1));h0=(r0+.5)/(d.length-z+1);h1=(r1+.5)/(z+1);
 }
 let c=[.5,.5],m=[1,1];if(!hub)for(let x of d){let b=decision(kind,x.k,t,n);c[b]+=x.r;m[b]++}return {p,q0,q1,h0,h1,c:c.map((v,i)=>v/m[i])}})}
 function bin(n,k,p){let c=1;for(let i=1;i<=k;i++)c=c*(n-i+1)/i;return c*p**k*(1-p)**(n-k)}
 function joint(x,n,kind,fit){let v=fit[x.t];let a=(1-v.p),b=v.p;for(let g=0;g<3;g++){a*=bin(n,x.k[g],v.q0[g]);b*=bin(n,x.k[g],v.q1[g])}if(kind==="fork")return (x.r?b:a)/3;if(kind==="milieu")return (a*(x.r?v.h0:1-v.h0)+b*(x.r?v.h1:1-v.h1))/3;let c=v.c[decision(kind,x.k,x.t,n)];return (a+b)*(x.r?c:1-c)/3}
 const cells=[],fits=[],reverseChecks=[];
 for(const n of [2,4,8]){
 const f=models.map(kind=>{let data=[];for(let i=0;i<30;i++){let par=params("matched");for(let j=0;j<400;j++)data.push(generate(n,kind,par))}return kind==="fork"?fitFork(data,n):fitMix(data,n,kind)});fits.push({n,models,fits:f});
 let tables=[{},{}],mass=[0,0,0,0];let maxReverse=0;
 for(let t=0;t<3;t++)for(let a=0;a<=n;a++)for(let b=0;b<=n;b++)for(let c=0;c<=n;c++)for(let r=0;r<=1;r++){let x={t,k:[a,b,c],r},key=[t,a,b,c,r].join(",");let ps=models.map((m,i)=>joint(x,n,m,f[i]));tables[0][key]=ps.map(log);if(r)ps.forEach((p,i)=>mass[i]+=p);
 let v=f[0][t],aa=1-v.p,bb=v.p,odds=log(v.p/(1-v.p));for(let g=0;g<3;g++){let k=x.k[g],q0=v.q0[g],q1=v.q1[g];aa*=bin(n,k,q0);bb*=bin(n,k,q1);odds+=k*log(q1/q0)+(n-k)*log((1-q1)/(1-q0))}
 let reverse=(aa+bb)*(r?logistic(odds):logistic(-odds))/3;maxReverse=Math.max(maxReverse,Math.abs(reverse-ps[0]));
 }
 reverseChecks.push({n,maxReverse,hubRetention:mass});for(let key of Object.keys(tables[0]))tables[1][key]=tables[0][key].map((v,i)=>v-log(mass[i]));
 for(let regime of regimes)for(let truth of truths)for(let selection of ["all","hub"]){let counts=Object.fromEntries([...models,"abstain"].map(m=>[m,0])),mean=Array(4).fill(0),gaps=0,tries=0;for(let rep=0;rep<80;rep++){let par=params(regime),scores=Array(4).fill(0);for(let j=0;j<240;){let x=generate(n,truth,par);tries++;if(selection==="hub"&&!x.r)continue;j++;let key=[x.t,...x.k,x.r].join(",");let vals=tables[selection==="hub"?1:0][key];for(let i=0;i<4;i++)scores[i]+=vals[i]}
 scores=scores.map(s=>s/(240*Math.LN2));scores.forEach((s,i)=>mean[i]+=s/80);let ix=[0,1,2,3].sort((a,b)=>scores[b]-scores[a]);let gap=scores[ix[0]]-scores[ix[1]];gaps+=gap/80;counts[gap<.03?"abstain":models[ix[0]]]++;
 }cells.push({n_per_genre:n,works:3*n,regime,truth,selection,counts,mean_log2_per_feature:mean,mean_top_gap_bits:gaps,attempted_features:tries})}
 }
 return {seed,train_traditions_per_model_size:30,train_rows_per_tradition:400,test_traditions_per_cell:80,test_rows_per_tradition:240,abstain_margin_bits:.03,models,regimes,truths,fits,reverseChecks,cells};
}
console.log(JSON.stringify(run(),null,2));
