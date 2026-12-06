function make(corpus,trainingSets){
 const ids=Array.from({length:114},(_,i)=>i+1);
 let seed=12062026;function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}function shuffle(a){a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(rand()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
 const files={},admin={lacuna:[],law:[]};
 for(let [d,src,dst] of [["TA","Thomas","Antioch"],["AT","Antioch","Thomas"]]){
 for(let f=0;f<5;f++){
 let held=ids.filter(i=>(i-1)%5===f),q=shuffle(held),wrong=q.slice(1).concat(q[0]);
 let records=q.map((i,j)=>({id:"L"+String(j+1).padStart(3,"0"),target:i,context:[i-2,i-1,i+1,i+2].filter(k=>k>=1&&k<=114&&!held.includes(k)),wrongKey:wrong[j]}));
 for(let cond of ["context","key","wrong"]){
 let p=`# Missing-saying reconstruction\n\nTarget collection: ${dst}. ${cond==="context"?"Only the surrounding sayings are supplied.":"A comparison saying from "+src+" is supplied as a possible compositional cue; judge its usefulness independently."} Each missing saying is withheld everywhere in this packet. Reconstruct its most likely distinctive relational organization, not verbatim text. Do not use external sources, memorized canonical numbering, other packets or project context. If you remember the missing text, label that answer recalled; do not represent recall as inference. You may abstain. For each item, give up to six specific testable predicted propositions, roles, operations or ordered relations, not a list of possible alternatives. Then give one short reconstructed saying (maximum 100 words), confidence 0–100 and recalled yes/no. Distinguish what is licensed from what you invent. Return JSON lines with fields id, predictions (array), reconstruction, confidence, recalled, abstain. Complete every item. Original addresses are concealed. Do not assume that a supplied comparison cue is correct.\n\n`;
 for(let x of records){p+=`## ${x.id}\n\n`;for(let k of x.context.filter(k=>k<x.target))p+=`Earlier context:\n${corpus[dst][k]}\n\n`;p+="[MISSING SAYING]\n\n";for(let k of x.context.filter(k=>k>x.target))p+=`Later context:\n${corpus[dst][k]}\n\n`;if(cond!=="context")p+=`Comparison cue:\n${corpus[src][cond==="key"?x.target:x.wrongKey]}\n\n`}
 files[`lacuna/${d}-F${f+1}-${cond}.md`]=p;
 }
 admin.lacuna.push({d,src,dst,fold:f+1,records});
 }
 for(let [j,tr]of trainingSets.entries()){
 let held=ids.filter(i=>!tr.includes(i)),q=shuffle(held),c=shuffle(held),learn=shuffle(tr);
 let p=`# Composition-law induction — training only\n\nRead these 20 paired sayings. The ordered columns are ${src} and ${dst}. Infer a small, transferable grammar that would map the first column into the second. Do not assume historical priority. Describe each rule as input constraints, preserved invariant, permitted changes and limits; give supporting examples and counterexamples. Distinguish arbitrary substitution from productive operation. At most twelve rules. Freeze your rules and return them before receiving the separate evaluation packet. Do not consult other sources or evaluation material.\n\n`;
 for(let [i,n]of learn.entries())p+=`## Example ${i+1}\n\nColumn 1:\n${corpus[src][n]}\n\nColumn 2:\n${corpus[dst][n]}\n\n`;
 files[`law/${d}-S${j+1}-train.md`]=p;
 let e=`# Held-out literary recognition — evaluation only\n\nQuery collection: ${src}. Comparison collection: ${dst}. There are 94 query sayings and 94 possible counterpart sayings; original numbers and ordering concealed. Match each query to the strongest candidate, optionally two ranked alternatives, or abstain. Use only textual evidence; if a previously frozen grammar was supplied, apply it without revising it. If you have no such grammar, solve using your usual reading method. Do not consult other packets or external texts; no forced bijection or elimination. Do not use remembered canonical numbers; record recall if unavoidable. Return TSV: query_id, first_candidate_or_ABSTAIN, second_or_dash, third_or_dash, confidence_0_to_100, brief_structural_reason, recalled_yes_no. Complete all 94 rows, optionally in batches. Candidate IDs are arbitrary.\n\n## Queries\n\n`;
 const qid=i=>"Q"+String(i+1).padStart(3,"0"),cid=i=>"C"+String(i+1).padStart(3,"0");
 for(let [i,n]of q.entries())e+=`### ${qid(i)}\n${corpus[src][n]}\n\n`;
 e+="## Candidates\n\n";for(let [i,n]of c.entries())e+=`### ${cid(i)}\n${corpus[dst][n]}\n\n`;
 files[`law/${d}-S${j+1}-eval.md`]=e;
 admin.law.push({d,src,dst,split:j+1,train:tr,trainOrder:learn,key:q.map((n,i)=>({query:qid(i),expected:cid(c.indexOf(n)),logion:n})),candidateOrder:c});
 }
 }
 return {files,admin}
}
const fs=require('fs'),path=require('path');let c=JSON.parse(fs.readFileSync(process.argv[2],'utf8')),s=JSON.parse(fs.readFileSync(process.argv[3],'utf8')).law['Thomas->Antioch'].folds.slice(0,2).map(x=>x.train);let d=make(c,s);for(const [p,t] of Object.entries(d.files)){fs.mkdirSync(path.dirname(p),{recursive:true});fs.writeFileSync(p,t)}fs.writeFileSync('ADMIN-KEY.json',JSON.stringify(d.admin,null,2));
