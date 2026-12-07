// IF-03 structured-field fixture audit. Run node fidelity-v0.3.mjs
const fields=["agent","action","scope","relation","chronology","modality"];
const makeFixtures=()=>["incumbent","challenge"].flatMap((arm)=>fields.flatMap((field,i)=>{
 const src={agent:arm==="incumbent"?"A":"B",action:"composed",scope:"individual_work",relation:"adapted_other_work",chronology:"before_third_work",modality:"possible"};
 const alternatives={agent:arm==="incumbent"?"B":"A",action:"collected",scope:"collection_only",relation:"common_inheritance",chronology:"after_third_work",modality:"certain"};
 return [false,true].map(changed=>({id:`${arm}-${i+1}-${changed?"changed":"faithful"}`,arm,target:field,source:src,summary:changed?{...src,[field]:alternatives[field]}:{...src},expected:changed?[field]:[]}));
}));
const compare=(source,summary)=>{const changes=[],unknown=[];for(const f of fields){if(source[f]==null||summary[f]==null)unknown.push(f);else if(source[f]!==summary[f])changes.push({field:f,source:source[f],summary:summary[f]});}return {changes,unknown,exact:changes.length?false:unknown.length?null:true}};
const cases=makeFixtures();
const result=cases.map(x=>({id:x.id,arm:x.arm,...compare(x.source,x.summary),pass:JSON.stringify(compare(x.source,x.summary).changes.map(y=>y.field))===JSON.stringify(x.expected)}));
const extra=[{name:"unknown is not false",pass:compare({agent:"A"},{agent:null}).exact===null},{name:"difference dominates unknown",pass:compare({agent:"A"},{agent:"B"}).exact===false},{name:"unknown fields kept",pass:compare({},{}).unknown.length===6}];
console.log(JSON.stringify({n:result.length,passed:result.filter(x=>x.pass).length,extra,results:result},null,2));
if(result.some(x=>!x.pass)||extra.some(x=>!x.pass))process.exitCode=1;
