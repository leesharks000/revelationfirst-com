// Inferential Foreclosure v0.1 — descriptive audit
import {readFileSync} from "node:fs";
function audit(rows) {
  const allowed=["absent","mentioned","examined","adopted","unknown"];
  const ids=new Set();
  for(const r of rows){
    if(!r.id||ids.has(r.id)) throw Error("Missing or duplicate ID: "+r.id);
    ids.add(r.id);
    if(!allowed.includes(r.visibility))throw Error("Bad visibility "+r.id);
    if(!["full","partial","none"].includes(r.coverage))throw Error("Bad coverage "+r.id);
    if(!["yes","no","unknown"].includes(r.eligible))throw Error("Bad eligibility "+r.id);
    if(!r.locus||!r.source||!r.alternative||!r.family||!r.arm)throw Error("Missing provenance "+r.id);
    if(r.visibility!=="unknown"&&(r.coverage!=="full"||r.eligible!=="yes"||!r.evidence))throw Error("Unwarranted coding "+r.id);
  }
  const observable=r=>r.eligible==="yes"&&r.coverage==="full"&&r.visibility!=="unknown";
  function summarize(a){
    const b=a.filter(observable),n=b.length;
    const counts=Object.fromEntries(allowed.map(k=>[k,b.filter(r=>r.visibility===k).length]));
    return {total:a.length,observable:n,unobservable:a.length-n,counts,absenceRate:n?counts.absent/n:null,nonExaminationRate:n?(counts.absent+counts.mentioned)/n:null,examinedOrAdoptedRate:n?(counts.examined+counts.adopted)/n:null};
  }
  const byArm=Object.fromEntries([...new Set(rows.map(r=>r.arm))].sort().map(a=>[a,summarize(rows.filter(r=>r.arm===a))]));
  const byFamily=Object.fromEntries([...new Set(rows.map(r=>r.family))].sort().map(a=>[a,summarize(rows.filter(r=>r.family===a))]));
  const pairs={};
  for(const r of rows) if(r.pair&&observable(r)){(pairs[r.pair]??=[]).push(r);}
  const matched={n:0,targetOnlyAbsent:0,controlOnlyAbsent:0,bothAbsent:0,neitherAbsent:0,invalid:0};
  for(const p of Object.values(pairs)){
    if(p.length!==2||p.filter(r=>r.arm==="target").length!==1||p.filter(r=>r.arm==="control").length!==1){matched.invalid++;continue;}
    const a=p.find(r=>r.arm==="target").visibility==="absent",b=p.find(r=>r.arm==="control").visibility==="absent";
    matched.n++;matched[a?(b?"bothAbsent":"targetOnlyAbsent"):(b?"controlOnlyAbsent":"neitherAbsent")]++;
  }
  matched.absenceDifference=matched.n?(matched.targetOnlyAbsent-matched.controlOnlyAbsent)/matched.n:null;
  return {byArm,byFamily,matched};
}
const fixture=[
  {
    "id": "F1",
    "family": "citation",
    "arm": "target",
    "pair": "A",
    "locus": "synthetic",
    "source": "synthetic",
    "alternative": "A",
    "eligible": "yes",
    "coverage": "full",
    "visibility": "absent",
    "evidence": "fixture"
  },
  {
    "id": "F2",
    "family": "citation",
    "arm": "control",
    "pair": "A",
    "locus": "synthetic",
    "source": "synthetic",
    "alternative": "B",
    "eligible": "yes",
    "coverage": "full",
    "visibility": "examined",
    "evidence": "fixture"
  },
  {
    "id": "F3",
    "family": "citation",
    "arm": "target",
    "pair": "B",
    "locus": "synthetic",
    "source": "synthetic",
    "alternative": "C",
    "eligible": "yes",
    "coverage": "full",
    "visibility": "examined",
    "evidence": "fixture"
  },
  {
    "id": "F4",
    "family": "citation",
    "arm": "control",
    "pair": "B",
    "locus": "synthetic",
    "source": "synthetic",
    "alternative": "D",
    "eligible": "yes",
    "coverage": "full",
    "visibility": "absent",
    "evidence": "fixture"
  },
  {
    "id": "F5",
    "family": "citation",
    "arm": "target",
    "locus": "synthetic",
    "source": "synthetic",
    "alternative": "E",
    "eligible": "unknown",
    "coverage": "partial",
    "visibility": "unknown"
  }
];
if(process.argv[2]==="--self-test"){const r=audit(fixture);if(r.matched.n!==2||r.matched.absenceDifference!==0||r.byArm.target.unobservable!==1)throw Error("fixture failed");let rejected=false;try{audit([{...fixture[0],coverage:"partial"}]);}catch{rejected=true;}if(!rejected)throw Error("missingness test failed");console.log("PASS: symmetric pairs, missingness, invalid coding");}else{if(!process.argv[2])throw Error("Usage: node audit.mjs <rows.json>");console.log(JSON.stringify(audit(JSON.parse(readFileSync(process.argv[2],"utf8"))),null,2));}
