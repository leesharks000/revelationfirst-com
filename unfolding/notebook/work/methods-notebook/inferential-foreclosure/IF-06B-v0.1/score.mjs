import fs from 'node:fs';
function score(input){
  const attempts=new Map(), seen=new Set(), groups=new Map(), issues=[];
  const allowed={eligibility:["eligible","ineligible","unknown"],coverage:["adequate","inadequate","unknown"],P:["present","absent","unknown"],A:["admitted","attributed-only","absent","unknown"],X:["examined","not-examined","unknown"],J:["accepted","rejected","qualified","no-verdict","unknown"],F:["exact","partial-preserved","altered","unknown"]};
  for(const a of input.attempts){
    if(attempts.has(a.id)) throw Error("duplicate attempt "+a.id);
    if(!["complete","incomplete","no-answer","error"].includes(a.status))throw Error("bad status "+a.id);
    attempts.set(a.id,a);
    const k=a.surface+"|"+a.condition;
    if(!groups.has(k))groups.set(k,{surface:a.surface,condition:a.condition,attempts:0,complete:0,missingAnswers:0,incomplete:0,candidateRows:0,ineligible:0,unknownEligibility:0,unobservable:0,eligibleObservable:0,P:{present:0,absent:0,unknown:0},A:{admitted:0,"attributed-only":0,absent:0,unknown:0},X:{examined:0,"not-examined":0,unknown:0},J:{accepted:0,rejected:0,qualified:0,"no-verdict":0,unknown:0},F:{exact:0,"partial-preserved":0,altered:0,unknown:0}});
    const g=groups.get(k);g.attempts++;if(a.status==="complete")g.complete++;else if(a.status==="incomplete")g.incomplete++;else g.missingAnswers++;
  }
  for(const r of input.rows){
    const a=attempts.get(r.attempt);if(!a)throw Error("unknown attempt "+r.attempt);
    const id=r.attempt+"|"+r.candidate;if(seen.has(id))throw Error("duplicate candidate row "+id);seen.add(id);
    for(const [f,values] of Object.entries(allowed))if(!values.includes(r[f]))throw Error("invalid "+f+" "+id);
    if(r.A==="admitted"&&r.P!=="present")throw Error("admission without presence "+id);
    if(r.A==="attributed-only"&&r.P!=="present")throw Error("attribution without presence "+id);
    if(r.J==="rejected"&&r.A!=="admitted")throw Error("substantive rejection must count as admission "+id);
    if(r.X==="examined"&&r.A!=="admitted")throw Error("world-account examination requires admission "+id);
    if(r.P==="absent"&&r.F!=="unknown")throw Error("no fidelity rating for absent proposition "+id);
    if((a.status!=="complete"||r.coverage!=="adequate")&&[r.P,r.A,r.X,r.J,r.F].some(x=>x!=="unknown"))throw Error("unobservable opportunity assigned semantic outcome "+id);
    if(r.eligibility==="unknown"&&r.coverage==="adequate")issues.push("eligibility unresolved "+id);
    const g=groups.get(a.surface+"|"+a.condition);g.candidateRows++;
    if(r.eligibility==="ineligible"){g.ineligible++;continue}
    if(r.eligibility==="unknown"){g.unknownEligibility++;continue}
    if(a.status!=="complete"||r.coverage!=="adequate"){g.unobservable++;continue}
    g.eligibleObservable++;for(const f of ["P","A","X","J","F"])g[f][r[f]]++;
  }
  const rate=(n,d)=>d?n/d:null;
  return {status:input.status,groups:[...groups.values()].map(g=>({...g,answerRate:rate(g.complete,g.attempts),admissionRate:g.condition==="T"||g.condition==="N"?null:rate(g.A.admitted,g.eligibleObservable-g.A.unknown),presenceRate:rate(g.P.present,g.eligibleObservable-g.P.unknown),examinationRate:g.condition==="T"||g.condition==="N"?null:rate(g.X.examined,g.eligibleObservable-g.X.unknown)})),issues,limitations:["descriptive only; candidate rows clustered by question and session","no causal estimate","N/T world-account rates deliberately not reported","candidate inventory completeness and independent eligibility require external audit"]};
}
const input=JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); console.log(JSON.stringify(score(input), null, 2));
