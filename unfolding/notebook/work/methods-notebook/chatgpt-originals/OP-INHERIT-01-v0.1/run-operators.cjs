// OP-INHERIT-01 v0.1. Node.js standard runtime. node run-operators.cjs > reproduced.json
function run(){
 const seed=20261205;let st=seed;function rnd(){st^=st<<13;st^=st>>>17;st^=st<<5;return(st>>>0)/4294967296}
 const clone=x=>x.map(e=>e.slice()), key=JSON.stringify, equal=(a,b)=>key(a)===key(b);
 const ops=["reverse_order","swap_first_roles","invert_first_relation","exchange_first_two_relations","transfer_first_agent","delete_first","delete_last","join_first_two","copy_inverse_first","rotate_order"];
 function apply(name,src,ancestor){let x=clone(src);if(name==="restore_ancestor")return clone(ancestor);if(!x.length)return null;let a=x[0],b=x[1];switch(name){
 case "reverse_order":if(x.length<2)return null;return x.reverse();
 case "swap_first_roles":[a[0],a[2]]=[a[2],a[0]];return x;
 case "invert_first_relation":a[1]=(a[1]+1)%3;return x;
 case "exchange_first_two_relations":if(!b)return null;[a[1],b[1]]=[b[1],a[1]];return x;
 case "transfer_first_agent":if(!b)return null;b[0]=a[0];return x;
 case "delete_first":if(!b)return null;return x.slice(1);
 case "delete_last":if(!b)return null;return x.slice(0,-1);
 case "join_first_two":if(!b||a[2]!==b[0])return null;return [[a[0],(a[1]+b[1])%3,b[2]],...x.slice(2)];
 case "copy_inverse_first":if(x.length>=4)return null;return [...x,[a[2],a[1],a[0]]];
 case "rotate_order":if(!b)return null;return [...x.slice(1),x[0]];
 default:throw Error(name);
 }}
 function transform(rule,x,s){for(let name of rule){x=apply(name,x,s);if(x===null)return null}return x}
 function rules(names,max){let all=[[]],layer=[[]];for(let i=0;i<max;i++){layer=layer.flatMap(r=>names.map(n=>[...r,n]));all.push(...layer)}return all}
 const lib1=rules(ops,1),lib2=rules(ops,2),libR=rules([...ops,"restore_ancestor"],2);
 function source(){let ids=[0,1,2,3,4,5];for(let j=5;j>0;j--){let k=Math.floor(rnd()*(j+1));[ids[j],ids[k]]=[ids[k],ids[j]]}let labels=Array.from({length:3},()=>Math.floor(rnd()*3));return [[ids[0],labels[0],ids[1]],[ids[1],labels[1],ids[2]],[ids[2],labels[2],ids[3]]]}
 function fit(lib,rows,from,to){return lib.filter(r=>rows.every(x=>equal(transform(r,x[from],x.S),x[to])))}
 function check(lib,train,test,from,to){let r=fit(lib,train,from,to);return r.filter(z=>test.every(x=>equal(transform(z,x[from],x.S),x[to])))}
 const configurations=[],transfer=[],examples=[];
 for(let f of ops)for(let g of ops){
 let rows=[];for(let trial=0;trial<500&&rows.length<32;trial++){let S=source(),A=apply(f,S,S);if(!A||equal(A,S))continue;let B=apply(g,A,S);if(!B||equal(B,A)||equal(B,S))continue;rows.push({S,A,B})}
 if(rows.length<32)continue;
 const train=rows.slice(0,8),test=rows.slice(8);
 const paths={};for(let [label,lib] of [["one",lib1],["two",lib2],["two_restore",libR]]){
 const sa=check(lib,train,test,"S","A"),ab=check(lib,train,test,"A","B"),sb=check(lib,train,test,"S","B"),ba=check(lib,train,test,"B","A");
 paths[label]={forward:sa.length>0&&ab.length>0,reverse:sb.length>0&&ba.length>0,sibling:sa.length>0&&sb.length>0,local_forward:ab.length>0,local_reverse:ba.length>0,counts:{sa:sa.length,ab:ab.length,sb:sb.length,ba:ba.length},min_forward:sa.length&&ab.length?Math.min(...sa.map(x=>x.length))+Math.min(...ab.map(x=>x.length)):null,min_reverse:sb.length&&ba.length?Math.min(...sb.map(x=>x.length))+Math.min(...ba.map(x=>x.length)):null};
 }
 configurations.push({f,g,paths});
 for(let n of [1,4,8]){
 const rr=fit(lib1,rows.slice(0,n),"A","B");
 const hold=rows.slice(8);
 let unique=0,correct=0,contains=0;
 for(let x of hold){let z=[...new Set(rr.map(r=>key(transform(r,x.A,x.S))))];if(z.includes(key(x.B)))contains++;if(z.length===1){unique++;if(z[0]===key(x.B))correct++}}
 transfer.push({f,g,n,nfit:rr.length,unique,correct,contains,n_test:hold.length});
 }
 if(examples.length<3&&paths.one.forward&&!paths.one.reverse&&paths.two_restore.reverse)examples.push({f,g,row:rows[0],paths});
 }
 // Negative control: same A states, independently varying second operators.
 const randomRows=[];
 for(let rep=0;rep<400;rep++){
 let rows=[];for(let i=0;i<32;i++){let S=source(),A=apply("reverse_order",S,S);let choices=ops.map(g=>[g,apply(g,A,S)]).filter(([g,B])=>B&&!equal(B,A));let [g,B]=choices[Math.floor(rnd()*choices.length)];rows.push({S,A,B,g})}
 for(let n of [1,4,8]){let rr=fit(lib1,rows.slice(0,n),"A","B");let hold=rows.slice(8),unique=0,correct=0,contains=0;for(let x of hold){let z=[...new Set(rr.map(r=>key(transform(r,x.A,x.S))))];if(z.includes(key(x.B)))contains++;if(z.length===1){unique++;if(z[0]===key(x.B))correct++}}randomRows.push({rep,n,nfit:rr.length,unique,correct,contains,n_test:hold.length})}
 }
 const sum=(a,k)=>a.reduce((s,x)=>s+x[k],0);
 const summary={N:configurations.length,paths:Object.fromEntries(["one","two","two_restore"].map(l=>[l,{forward:configurations.filter(x=>x.paths[l].forward).length,reverse:configurations.filter(x=>x.paths[l].reverse).length,sibling:configurations.filter(x=>x.paths[l].sibling).length,local_reverse:configurations.filter(x=>x.paths[l].local_reverse).length,strictly_cheaper_forward:configurations.filter(x=>x.paths[l].min_reverse!==null&&x.paths[l].min_forward<x.paths[l].min_reverse).length}])),transfer:[["stable",transfer],["varying",randomRows]].flatMap(([type,rows])=>[1,4,8].map(n=>{let a=rows.filter(x=>x.n===n);return {type,n,cases:a.length,any_fit:a.filter(x=>x.nfit>0).length,unique:sum(a,"unique"),correct:sum(a,"correct"),contains:sum(a,"contains"),total:sum(a,"n_test")}}))};
 // Distinctive arbitrary inscription: exact collision probability under independent innovation versus shared-plan reuse.
 // For M markers and m independent loci, independent reproduction likelihood M^-m; shared plan and direct transmission both 1.
 const markerCases=[];for(let M of [2,8,32,256])for(let m of [1,2,4,8]){let hit=0,shared=0,reps=10000;for(let i=0;i<reps;i++){let ok=true;for(let j=0;j<m;j++){let a=Math.floor(rnd()*M),b=Math.floor(rnd()*M);if(a!==b)ok=false}hit+=+ok;shared++}markerCases.push({M,m,reps,independent_matches:hit,shared_matches:shared,exact_independent:M**(-m),exact_direct:1,exact_shared:1,log2_likelihood_ratio_vs_independent:m*Math.log2(M)})}
 return {seed,ops,configuration_count:configurations.length,possible_pairs:ops.length**2,summary,configurations,transfer,randomRows,examples,markerCases};
}
console.log(JSON.stringify(run(),null,2));
