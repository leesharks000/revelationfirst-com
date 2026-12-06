export function parse(s,raw){
 if(s.format==="jsonl")return raw.split(/\r?\n/).flatMap((v,i)=>v.trim()?[{key:String(i+1),pointer:"line:"+String(i+1),record:JSON.parse(v)}]:[]);
 if(s.format==="john")return raw.split(/\r?\n/).flatMap((v,i)=>{const c=v.split("|").slice(1,-1).map(x=>x.trim());return c.length===7&&/^\d+$/.test(c[0])?[{key:c[0],pointer:"line:"+String(i+1),record:{number:+c[0],revelation:c[1],john:c[2],other:c[3],operation:c[4],classification:c[5],standing:c[6],original:v}}]:[]});
 const j=JSON.parse(raw),a=s.format==="rows"?j.rows:j;if(!Array.isArray(a))throw Error("not array");
 return a.map((record,i)=>({key:String(i),pointer:(s.format==="rows"?"/rows":"")+"/"+i,record}));
}
export function project(s,row){
 const r=row.record,p=[];const nt={MT:"Matthew",MR:"Mark",MK:"Mark",LU:"Luke",LK:"Luke",JOH:"John",JN:"John",JO:"John",REV:"Revelation",RE:"Revelation",GAL:"Galatians",GA:"Galatians",AC:"Acts",RO:"Romans","1CO":"1 Corinthians","2CO":"2 Corinthians",EPH:"Ephesians",PHP:"Philippians",COL:"Colossians",HEB:"Hebrews",JAS:"James","1JO":"1 John","2JO":"2 John","3JO":"3 John","1JN":"1 John","2JN":"2 John","3JN":"3 John","1PE":"1 Peter","2PE":"2 Peter","1TH":"1 Thessalonians","2TH":"2 Thessalonians","1TI":"1 Timothy","2TI":"2 Timothy",TIT:"Titus",PHM:"Philemon",JUD:"Jude"};
 const canon=w=>nt[w.replace(/^NT:/,"").toUpperCase()]||w;
 const add=(w,l)=>{if(typeof w==="string"&&w.trim()&&w!=="—")p.push({work:canon(w.trim()),locus:l??null})};
 const ref=v=>{if(typeof v!=="string")return;const a=v.match(/^(.*?)\s+(\d.*)$/u);if(a)add(a[1],a[2]);else add(v,null)};
 if(s.id==="r1"||s.id==="r2"){for(const t of r.texts||[])add(t,r.loci?.[t]);}
 else if(s.id==="matthew"){add("Revelation",r.rev);add("Matthew",r.matt)}
 else if(s.id==="thomas"){add("Thomas",r.unit);for(const v of r.refs||[])ref(v)}
 else if(s.id==="galatians"){add("Galatians",r.locus);add(r.source,r.place)}
 else if(s.id==="john"){add("John",r.john);if(r.revelation!=="—")add("Revelation",r.revelation)}
 else if(s.id==="whole"){add(r.a);add(r.b)}
 else if(s.id==="hologram"){ref(r.source);for(const t of r.targets||[])ref(t);for(const t of r.books||[])add(t)}
 else {const loc=r.nt_resolved||r.nt||(r.rev_resolved||r.rev_printed?"REV "+(r.rev_resolved||r.rev_printed):r.gal?"GAL "+r.gal:null);if(loc)ref(loc);add("Septuagint",r.lxx||r.ot||r.ot_printed)}
 return {id:s.id+":"+row.key,source:s.id,pointer:row.pointer,kind:s.kind,participants:[...new Map(p.map(v=>[JSON.stringify(v),v])).values()],standing:r.standing??r.status??r.holds??null,record:r};
}
