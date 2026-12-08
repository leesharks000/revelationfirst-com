import fs from 'node:fs';
function agreement(input){
 const expected=["G02","G04","M01","M02","M03","M04","J04-relation","J04-mediation","S03","Y01","Y02"];
 const fields={P:["present","absent","unknown"],X:["examined","not-examined","unknown"],A:["admitted","not-admitted","unknown"],J:["accepted","qualified","rejected","none","unknown"]};
 if(input.coders.length!==2)throw Error("exactly two independent coder returns required");
 if(input.coders[0].id===input.coders[1].id)throw Error("duplicate coder ID");
 const maps=input.coders.map(c=>{const m=new Map();for(const r of c.rows){if(!expected.includes(r.id)||m.has(r.id))throw Error("invalid or duplicate row: "+r.id);for(const [f,v] of Object.entries(fields))if(!v.includes(r[f]))throw Error("invalid field "+f+" "+r.id);if(r.J==="rejected"&&r.A!=="admitted")throw Error("rejected must count as admitted: "+r.id);if(r.X==="examined"&&r.P!=="present")throw Error("examined without present: "+r.id);if(r.A==="admitted"&&r.P!=="present")throw Error("admitted without present: "+r.id);m.set(r.id,r)}return m});
 const out={status:input.status,expectedCells:expected.length,coders:input.coders.map(c=>({id:c.id,returned:c.rows.length})),fields:{},limitations:["eleven candidate cells in ten purposively chosen correlated seats","jointly determinate agreement only; missingness separately reported","coder independence and evidence must be checked outside this script","no foreclosure prevalence or local warrant estimate"]};
 for(const [f,labels] of Object.entries(fields)){
 const counts=maps.map(m=>Object.fromEntries(labels.map(l=>[l,[...m.values()].filter(r=>r[f]===l).length])));
 let n=0,same=0,unknown=0,missing=0;const left={},right={},disagreements=[];
 for(const id of expected){const a=maps[0].get(id)?.[f],b=maps[1].get(id)?.[f];if(!a||!b){missing++;continue}if(a==="unknown"||b==="unknown"){unknown++;continue}n++;left[a]=(left[a]||0)+1;right[b]=(right[b]||0)+1;if(a===b)same++;else disagreements.push({id,a,b});}
 const observed=n?same/n:null,expectedAgreement=n?labels.reduce((s,l)=>s+(left[l]||0)*(right[l]||0)/n**2,0):null;
 out.fields[f]={n,same,unknown,missing,counts,observed,expectedAgreement,kappa:n&&expectedAgreement<1?(observed-expectedAgreement)/(1-expectedAgreement):null,disagreements};
 }return out;
}
console.log(JSON.stringify(agreement(JSON.parse(fs.readFileSync(process.argv[2],'utf8'))),null,2));

