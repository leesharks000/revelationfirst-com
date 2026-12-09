// Native source-reported address projection. No cross-edition alignment.
function nativeLocus(workId,locus){
 if(typeof locus!=="string"||!workId)return null;
 let t=locus.trim().replace(/[–—]/g,"-"); const point=(scheme,a,b=a)=>Number.isSafeInteger(a)&&Number.isSafeInteger(b)&&a>0&&a<=b?{scheme,ranges:[[a,b]]}:null;
 if(workId.startsWith("work:Philo%20")){
  t=t.replace(/^(?:\S+_)+\S*\s+(?=\d)/,"").replace(/^§\s*/,"");
  const m=t.match(/^(\d+)(?:\s*-\s*(\d+))?$/);
  return m?point("philo-reported-section",+m[1],+(m[2]||m[1])):null;
 }
 if(workId.startsWith("work:Josephus%20")){
  t=t.replace(/^(?:AJ|BJ|CA|Vita)\s+/,"").replace(/^§\s*/,"");
  if(workId==="work:Josephus%20Life"){const m=t.match(/^(\d+)(?:\s*-\s*(\d+))?$/);return m?point("josephus-life-section",+m[1],+(m[2]||m[1])):null}
  const rr=[]; for(const p of t.split(/\s*[;,]\s*/)){const m=p.match(/^(\d+)\.(\d+)(?:\s*-\s*(?:(\d+)\.)?(\d+))?$/);if(!m||+m[2]>=100000||+(m[4]||m[2])>=100000)return null;const a=+m[1]*100000+ +m[2],b=+(m[3]||m[1])*100000+ +(m[4]||m[2]);if(+m[1]<1||+m[2]<1||+(m[4]||m[2])<1||a>b)return null;rr.push([a,b])} return {scheme:"josephus-niese-section",ranges:rr};
 }
 if(workId.startsWith("work:Scroll%20")){
  const doc=decodeURIComponent(workId.slice("work:Scroll%20".length));
  if(t.startsWith(doc+" "))t=t.slice(doc.length+1);
  const m=t.match(/^(\d+):(\d+)(?:\s*-\s*(?:(\d+):)?(\d+))?$/);
  if(!m||+m[1]<1||+m[2]<1||+(m[4]||m[2])<1||+m[2]>=100000||+(m[4]||m[2])>=100000)return null;
  return point("scroll-reported-column-line",+m[1]*100000+ +m[2],+(m[3]||m[1])*100000+ +(m[4]||m[2]));
 }
 return null;
}
function repairNativeBase(index){
 const affected=id=>id?.startsWith("work:Philo%20")||id?.startsWith("work:Josephus%20")||id?.startsWith("work:Scroll%20");
 for(const id of Object.keys(index.works))if(affected(id))index.works[id]={addressed:[],unresolved:[]};
 for(const [id,r] of Object.entries(index.records))for(const p of r[2])if(affected(p[0])){
   const a=nativeLocus(p[0],p[1]);p[2]=a?.scheme??null;p[3]=a?.ranges??null;const w=index.works[p[0]]??={addressed:[],unresolved:[]};if(a)w.addressed.push([id,a.scheme,a.ranges]);else if(!w.unresolved.includes(id))w.unresolved.push(id);
 }
 return index;
}
function buildExtended(inputs,works,texts,commit,repo){
 const ids=new Set(works.map(w=>w.id)),byLabel=new Map(works.map(w=>[w.label,w.id]));
 const philo=new Map(texts.files.filter(x=>x.seat==="philo").map(f=>[f.file.replace(/^text\/tlg\d+-/,"").replace(/\.txt$/,"").toLowerCase(),f.workId]));
 const josephus={AJ:"Antiquities",BJ:"War",CA:"Against Apion",Vita:"Life"};
 const known=id=>ids.has(id)?id:null, nt=(work,locus)=>{let r=[];for(const t of String(locus||"").split(/\s*[;,]\s*/)){let m=t.match(/^(\d+):(\d+)(?:[-–—](?:(\d+):)?(\d+))?$/);if(!m){r=[];break}r.push([+m[1]*100000+ +m[2],+(m[3]||m[1])*100000+ +(m[4]||m[2])])}return [byLabel.get(work),locus,r.length?"chapter-verse":null,r.length?r:null,work]};
 const native=(id,locus,raw)=>{const a=nativeLocus(id,locus);return [id,locus,a?.scheme??null,a?.ranges??null,raw]};
 const make=()=>({schema:"RF-PASSAGE-EXTENSION/1",standing:"Source-record projections; reported addresses, not verified edition alignment. No historical direction or independent corroboration implied.",sourceFiles:{},records:{},details:{},works:{},counts:{}});
 const lexical=make(),dss=make(),empty={philo:[],josephus:[]},unknown=[];
 function source(out,id,key,kind){const s=inputs[key];return out.sourceFiles[id]={path:s.path,blob:s.blob,commit,url:`https://raw.githubusercontent.com/${repo}/${commit}/${s.path}`,kind}}
 function add(out,id,s,pointer,participants,detail){
  if(out.records[id])throw Error("duplicate "+id);
  out.records[id]=[s,pointer,participants];const f=out.sourceFiles[s];out.details[id]={id,kind:f.kind,...detail,provenance:{source:s,blob:f.blob,sourceCommit:commit,sourceUrl:f.url,pointer}};
  out.counts[s]=(out.counts[s]||0)+1;
  for(const p of participants){const [w,l,scheme,ranges]=p;if(!w)continue;const dest=out.works[w]??={addressed:[],unresolved:[]};if(ranges)dest.addressed.push([id,scheme,ranges]);else if(!dest.unresolved.includes(id))dest.unresolved.push(id)}
 }
 for(const [domain,i] of [["philo",0],["josephus",1]]){
  const s=domain==="philo"?"philoPairDiscovery":"josephusPairDiscovery";
  source(lexical,s,"pairs","historical rare-stem pair discovery (not a literary assertion)");
  for(const [verse,groups] of Object.entries(inputs.pairs.data)){
   if(!groups[i].length)empty[domain].push(verse);
   for(const [k,g] of groups[i].entries()){
    const [a,b,loci]=g, pp=[nt("Matthew",verse)];
    for(const l of loci){const m=l.match(/^(.+?)\s+(\d+(?:\.\d+)?)$/);let wid=m?(i===0?philo.get(m[1].toLowerCase()):byLabel.get("Josephus "+josephus[m[1]])):null;wid=known(wid);if(!wid)unknown.push([domain,l]);pp.push(native(wid,l,l))}
    const pointer=`/${verse}/${i}/${k}`;
    add(lexical,`${s}:${verse}:${k}`,s,pointer,pp,{standing:"Discovery output: co-occurring five-character Greek stems; pair absent in the original run's LXX index, <=60 NT units per stem, at most three target rows retained. Original run input versions not established here; no revalidation on repaired seats.",stems:[a,b],reportedTargetLocators:loci,anchor:verse});
   }
  }
 }
 lexical.emptyAnchorVerses=empty;lexical.unresolvedTargetLabels=unknown;
 for(const [key,s,work] of [["matt1","dssMatthewCheck","Matthew"],["matt2","dssMatthewCheck2","Matthew"],["rev","dssRevelationCheck","Revelation"],["revCorr","dssRevelationCorrection","Revelation"]]){
  const kind=key==="revCorr"?"post-seal correction and named-place reading":"original recorded scroll check and separate corrections";
  source(dss,s,key,kind);
  const data=inputs[key].data;
  for(const field of ["rows","corrections","read_down"])for(const [k,row] of (data[field]||[]).entries()){
    const anchor=row.matt||row.rev, wid=known(byLabel.get("Scroll "+row.scroll));
    const pp=[nt(work,anchor)];
    if(!wid)unknown.push(["dss",row.scroll]);
    const locs=field==="rows"?[["proposed named place",row.named],["observed window",row.hebrew_at],["extant-only window",row.hebrew_extant_at]]:[["post-seal reported place",row.at||row["named place"]]];
    for(const [role,loc] of locs)if(loc)pp.push(native(wid,loc,`${row.scroll} · ${role}`));
    if(pp.length===1)pp.push(native(wid,null,row.scroll));
    add(dss,`${s}:${field}:${k}`,s,`/${field}/${k}`,pp,{standing:field==="rows"?"Original recorded check; proposed and observed windows kept distinct. Null and false retained. Source-reported outcome, not rerun.":"Post-seal correction or named-place reading, not original sealed result.",recordClass:field,observation:row});
  }
  dss.summaries??={};dss.summaries[s]=Object.fromEntries(Object.entries(data).filter(([k])=>!["rows","corrections","read_down"].includes(k)));
 }
 return {lexical,dss,unknown};
}
export {nativeLocus,repairNativeBase,buildExtended};
