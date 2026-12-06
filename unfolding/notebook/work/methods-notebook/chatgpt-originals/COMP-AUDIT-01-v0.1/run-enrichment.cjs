// Exact episode-conditioned role enrichment; node run-enrichment.cjs results.json
function run(data){
 const comb=(n,k)=>{if(k<0||k>n)return 0;let c=1;for(let i=1;i<=Math.min(k,n-k);i++)c=c*(n-i+1)/i;return c};
 const convolve=(a,b)=>{let z={};for(let [i,x] of Object.entries(a))for(let [j,y] of Object.entries(b)){let k=+i+ +j;z[k]=(z[k]||0)+x*y}return z};
 function test(rows,side,role){let d={0:1},obs=0,n=0,mean=0;for(let r of rows){let pool=Object.values(r.pool).reduce((s,x)=>s+x,0),m=r.pool[role],a=r["roles"+side],k=Object.values(a).reduce((s,x)=>s+x,0),z={};for(let i=Math.max(0,k-(pool-m));i<=Math.min(k,m);i++)z[i]=comb(m,i)*comb(pool-m,k-i)/comb(pool,k);d=convolve(d,z);obs+=a[role];n+=k;mean+=k*m/pool}return {side,role,obs,n,mean,pHigh:Object.entries(d).filter(([k])=>+k>=obs).reduce((s,[k,v])=>s+v,0),distribution:d}}
 return data.results.map(x=>({label:x.label,coder:x.coder,tests:[test(x.perEpisode,"A","IMAGE"),test(x.perEpisode,"B","PROPOSITION"),test(x.perEpisode,"B","ADDRESS")]}))
}
console.log(JSON.stringify(run(JSON.parse(require('fs').readFileSync(process.argv[2]||'results.json','utf8'))),null,2));
