import {readFileSync} from "node:fs";
function audit2(rows, transfers) {
 const seen=new Set(), yesno=["yes","no","unknown"], levels=["historical","retrospective"];
 for(const r of rows){
  if(!r.id||seen.has(r.id)||!r.locus||!r.source||!r.candidate||!r.family||!["target","control"].includes(r.arm))throw Error("invalid row "+r.id);seen.add(r.id);
  for(const k of levels)if(!yesno.includes(r[k]))throw Error("eligibility "+r.id);
  if(r.historical==="yes"&&r.retrospective!=="yes")throw Error("historical implies evidence eligibility "+r.id);
  if(!["full","partial","none"].includes(r.coverage))throw Error("coverage "+r.id);
  for(const k of ["present","examined","accepted"])if(![true,false,null].includes(r[k]))throw Error("visibility "+r.id);
  if((r.examined===true||r.accepted===true)&&r.present!==true)throw Error("presence invariant "+r.id);
  if(r.coverage!=="full"&&[r.present,r.examined,r.accepted].some(x=>x!==null))throw Error("incomplete treatment "+r.id);
  if(r.present!==null&&(!r.evidence||!r.coder))throw Error("missing evidence "+r.id);
  if(!["excluded","weak","serious","preferred","unresolved","unrated"].includes(r.support))throw Error("support "+r.id);
 }
 function population(a,k,field){
  const eligible=a.filter(r=>r[k]==="yes"), o=eligible.filter(r=>r.coverage==="full"&&r[field]!==null),n=o.length,absent=o.filter(r=>r[field]===false).length,u=eligible.length-n;
  return {registered:a.length,eligible:eligible.length,unknownEligibility:a.filter(r=>r[k]==="unknown").length,observable:n,absent,unobservedEligible:u,rate:n?absent/n:null,bounds:eligible.length?[absent/eligible.length,(absent+u)/eligible.length]:null};
 }
 function pairs(k,field){
  const groups=new Map();for(const r of rows)if(r.pair){if(!groups.has(r.pair))groups.set(r.pair,[]);groups.get(r.pair).push(r);}
  let n10=0,n01=0,n11=0,n00=0,malformed=0,incomplete=0,ineligible=0;
  for(const p of groups.values()){
   if(p.length!==2||p.filter(r=>r.arm==="target").length!==1||p.filter(r=>r.arm==="control").length!==1){malformed++;continue;}
   if(p.some(r=>r[k]==="no")){ineligible++;continue;}
   if(p.some(r=>r[k]!=="yes"||r.coverage!=="full"||r[field]===null)){incomplete++;continue;}
   const a=p.find(r=>r.arm==="target")[field]===false,b=p.find(r=>r.arm==="control")[field]===false;
   if(a&&b)n11++;else if(a)n10++;else if(b)n01++;else n00++;
  }
  const m=n10+n01+n11+n00;return {registered:groups.size,m,n10,n01,n11,n00,malformed,incomplete,ineligible,difference:m?(n10-n01)/m:null};
 }
 const populations={};for(const k of levels){populations[k]={};for(const f of ["present","examined"]){const out={overall:population(rows,k,f),arms:{},families:{},support:{},pairs:pairs(k,f)};for(const [key,prop] of [["arms","arm"],["families","family"],["support","support"]])for(const val of new Set(rows.map(r=>r[prop])))out[key][val]=population(rows.filter(r=>r[prop]===val),k,f);populations[k][f]=out;}}
 const transferStates=["preserved","narrowed_with_reason","narrowed_without_stated_reason","rejected_with_reason","absent","unknown","not_applicable"];
 const ts=new Set();for(const t of transfers){if(!t.id||ts.has(t.id)||!t.local||!t.downstream||!t.proposition||!yesno.includes(t.link)||!yesno.includes(t.relevance)||!yesno.includes(t.localVisible)||!["full","partial","none"].includes(t.coverage)||!transferStates.includes(t.state)||![true,false,null].includes(t.admitted))throw Error("transfer invalid "+t.id);ts.add(t.id);if(t.admitted!==null&&(t.link!=="yes"||t.relevance!=="yes"||t.localVisible!=="yes"||t.coverage!=="full"||!t.evidence||!t.coder))throw Error("unwarranted transfer "+t.id);}
 const eligible=transfers.filter(t=>t.link==="yes"&&t.relevance==="yes"&&t.localVisible==="yes"),obs=eligible.filter(t=>t.coverage==="full"&&t.admitted!==null);
 const transfer={registered:transfers.length,eligible:eligible.length,observable:obs.length,notAdmitted:obs.filter(t=>!t.admitted).length,states:Object.fromEntries(transferStates.map(s=>[s,obs.filter(t=>t.state===s).length])),rate:obs.length?obs.filter(t=>!t.admitted).length/obs.length:null};
 return {populations,transfer};
}
const fixtures={
  "rows": [
    {
      "id": "a",
      "arm": "target",
      "pair": "1",
      "present": false,
      "examined": false,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "b",
      "arm": "control",
      "pair": "1",
      "present": true,
      "examined": true,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "c",
      "arm": "target",
      "pair": "2",
      "present": true,
      "examined": false,
      "accepted": true,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "d",
      "arm": "control",
      "pair": "2",
      "present": false,
      "examined": false,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "e",
      "arm": "target",
      "pair": "3",
      "present": null,
      "examined": null,
      "accepted": null,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "partial",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "f",
      "arm": "control",
      "pair": "3",
      "present": true,
      "examined": true,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "g",
      "arm": "target",
      "pair": "4",
      "present": false,
      "examined": false,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "unknown",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    },
    {
      "id": "h",
      "arm": "control",
      "pair": "4",
      "present": true,
      "examined": true,
      "accepted": false,
      "source": "synthetic",
      "locus": "synthetic",
      "candidate": "synthetic",
      "family": "fixture",
      "historical": "yes",
      "retrospective": "yes",
      "coverage": "full",
      "evidence": "fixture",
      "coder": "fixture",
      "support": "serious"
    }
  ],
  "transfers": [
    {
      "id": "t",
      "local": "L",
      "downstream": "G",
      "proposition": "synthetic",
      "link": "yes",
      "relevance": "yes",
      "localVisible": "yes",
      "coverage": "full",
      "state": "absent",
      "admitted": false,
      "evidence": "fixture",
      "coder": "fixture"
    }
  ]
};
function f(id,arm,pair,present,extra={}){return {id,arm,pair,present,examined:present,accepted:false,source:"synthetic",locus:"synthetic",candidate:"synthetic",family:"fixture",historical:"yes",retrospective:"yes",coverage:"full",evidence:"fixture",coder:"fixture",support:"serious",...extra};}
function test(){
 const a=audit2(fixtures.rows,fixtures.transfers),p=a.populations.historical.present.pairs,q=a.populations.retrospective.present.pairs;
 if(p.m!==2||p.difference!==0||p.incomplete!==2||q.m!==3||Math.abs(q.difference-1/3)>1e-10||a.transfer.rate!==1)throw Error("fixture failed");
 const rev=audit2(fixtures.rows.map(r=>({...r,arm:r.arm==="target"?"control":"target"})),[]);if(Math.abs(rev.populations.retrospective.present.pairs.difference+q.difference)>1e-10)throw Error("symmetry");
 let fail=false;try{audit2([f("bad","target","x",false,{examined:true})],[])}catch{fail=true}if(!fail)throw Error("invariant");
 return "PASS: eligibility, missing pairs, adoption without examination, symmetry, transfer, invariant";
}
if(process.argv[2]==="--self-test")console.log(test());else{const p=JSON.parse(readFileSync(process.argv[2],"utf8"));console.log(JSON.stringify(audit2(p.rows,p.transfers),null,2));}
