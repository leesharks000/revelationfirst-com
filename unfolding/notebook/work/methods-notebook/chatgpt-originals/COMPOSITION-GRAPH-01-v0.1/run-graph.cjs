// COMPOSITION-GRAPH-01; manually coded development scenes, not independent evidence.
const rows=[
  [
    "A01",
    "1:1;2:8;1:18",
    "1:1;1:10–12",
    "authorization chain and nonhuman commission",
    "god>authorize>christ;christ>authorize>angel;angel>transmit>seer;seer>transmit>message",
    "god>authorize>apostle;christ>authorize>apostle;apostle>transmit>message;human>!authorize>apostle",
    "source chain is indirect; target denies human mediation, not angelic mediation explicitly"
  ],
  [
    "A02",
    "1:4–6",
    "1:2–5",
    "epistolary sequence",
    "sender>address>churches;sender>greet>churches;christ>rescue>churches;sender>praise>god;address>before>greet;greet>before>rescue;rescue>before>praise",
    "sender>address>churches;sender>greet>churches;christ>rescue>churches;sender>praise>god;address>before>greet;greet>before>rescue;rescue>before>praise",
    "conventional letter frame is a competing source"
  ],
  [
    "A03",
    "2:4–5",
    "1:6;5:4;5:7",
    "abandonment of approved initial condition",
    "church>abandon>initial_good;lord>rebuke>church;initial_good>before>abandonment;lord>command>return",
    "church>abandon>initial_good;apostle>rebuke>church;initial_good>before>abandonment",
    "target does not explicitly command return in these loci"
  ],
  [
    "A04",
    "14:6;22:18–19",
    "1:8–9",
    "authorized message protected by sanction",
    "angel>transmit>message;alterer>modify>message;god>sanction>alterer;modification>condition>sanction",
    "angel>transmit>message;alterer>modify>message;god>sanction>alterer;modification>condition>sanction",
    "Gal angel hypothetical; sanction divine agent implicit in curse; Deut 12–13 alternative"
  ],
  [
    "A05",
    "12:13;12:17",
    "1:13;1:23",
    "persecuting role and its turn",
    "dragon>persecute>woman;dragon>persecute>offspring",
    "apostle>persecute>church;apostle>transmit>faith;persecution>before>transmission",
    "conversion is new, not preserved source event"
  ],
  [
    "A06",
    "10:9–11;12:2–5",
    "1:15–16",
    "birth and commission to nations",
    "mother>bear>son;seer>ingest>book;god>commission>seer;seer>address>nations",
    "mother>bear>apostle;god>commission>apostle;apostle>address>nations;god>reveal>son",
    "Isa 49 and Jer 1 explicit competing sources"
  ],
  [
    "A07",
    "4:1;11:12",
    "2:1–2",
    "revelation prompts ascent",
    "voice>command>ascent;seer>ascend>heaven;command>before>ascent",
    "revelation>prompt>ascent;apostle>ascend>jerusalem;revelation>before>ascent",
    "Gal 2:2 says according to revelation, not command"
  ],
  [
    "A08",
    "7:4–9;21:12–14",
    "2:7–9",
    "two constituencies and paired representation",
    "israel>distinguish>nations;seal>identify>israel;tribes>represent>israel;apostles>represent>city",
    "circumcised>distinguish>nations;peter>commission_for>circumcised;paul>commission_for>nations;peter>recognize>paul",
    "representation-to-jurisdiction hypothesis; source lacks paired commissions"
  ],
  [
    "A09",
    "2:14;2:20",
    "2:11–14",
    "leader rebuked over table practice",
    "lord>rebuke>leader;leader>permit>forbidden_meal;meal>occasion>rebuke",
    "apostle>rebuke>leader;leader>withdraw>permitted_meal;meal>occasion>rebuke",
    "permission and withdrawal not simple antonyms; different normative object"
  ],
  [
    "A10",
    "3:9;2:9",
    "2:14–15",
    "claimed identity conflicts with reality or conduct",
    "claimants>claim>identity;claimants>!possess>identity;claim>contradict>reality",
    "leader>possess>identity;leader>act_as>other_identity;conduct>contradict>identity;leader>compel>others",
    "different kinds of mismatch: status vs conduct"
  ],
  [
    "A11",
    "20:12–13;2:23",
    "2:16",
    "works as criterion of judgment",
    "judge>evaluate>people;works>criterion>evaluation",
    "judge>justify>people;law_works>!criterion>justification;faith>criterion>justification",
    "qualified works of law, not works simpliciter"
  ],
  [
    "A12",
    "11:8–11",
    "2:19–20",
    "death and indwelling life",
    "lord>undergo>crucifixion;witnesses>undergo>death;spirit>enter>witnesses;death>before>entry;entry>cause>life",
    "apostle>undergo>crucifixion;apostle>undergo>death;christ>inhabit>apostle;death>before>indwelling;indwelling>cause>life",
    "source crucifixion belongs to Lord, not witnesses"
  ],
  [
    "A13",
    "3:7–8;22:15",
    "4:17",
    "access controlled by authority",
    "lord>open>door;others>!close>door;door>delimit>access",
    "rivals>exclude>community;exclusion>delimit>access",
    "no explicit door in Gal; access abstraction"
  ],
  [
    "A14",
    "22:2–3",
    "3:8–14",
    "tree, nations and curse",
    "tree>benefit>nations;city>!contain>curse;tree>locate_in>city",
    "christ>bear>curse;tree>locate>christ;christ>benefit>nations;christ>redeem>community",
    "source tree itself not cursed; Deut 21 and Genesis explicit"
  ],
  [
    "A15",
    "22:18–19",
    "3:15;5:3",
    "protected object and reciprocal addition",
    "person>modify>book;god>impose>sanction;modification>condition>sanction",
    "person>!modify>covenant;person>adopt>circumcision;person>incur>obligation;adoption>condition>obligation",
    "Gal 3:15 prohibits addition; 5:3 imposes whole law"
  ],
  [
    "A16",
    "12:5;12:17",
    "3:16;3:29",
    "one and many offspring",
    "mother>bear>son;mother>bear>offspring;son>distinguish>offspring",
    "abraham>ancestor_of>christ;abraham>ancestor_of>community;christ>distinguish>community;community>belong_to>christ",
    "Genesis explicitly cited; source distinguishes son and rest"
  ],
  [
    "A17",
    "20:3",
    "3:22–25",
    "confinement until threshold",
    "authority>confine>satan;satan>confined_in>abyss;confinement>until>term;term>enable>release",
    "scripture>confine>everyone;everyone>confined_in>sin;confinement>until>faith;faith>enable>release",
    "different subjects, container and term; Gal release inferred from context"
  ],
  [
    "A18",
    "21:7",
    "3:26;4:5–7",
    "sonship entails inheritance",
    "god>grant>sonship;conqueror>receive>sonship;conqueror>receive>inheritance",
    "god>grant>sonship;believer>receive>sonship;believer>receive>inheritance;sonship>cause>inheritance",
    "source juxtaposes inheritance and sonship; causation explicit only in Gal"
  ],
  [
    "A19",
    "7:9;7:14;3:4–5",
    "3:27",
    "changed apparel signifies affiliation",
    "people>wear>robes;robes>purified_by>blood;people>belong_to>lamb",
    "people>wear>christ;people>undergo>baptism;people>belong_to>christ",
    "belonging in Rev context; Christ clothing metaphor"
  ],
  [
    "A20",
    "13:16;19:18;6:15",
    "3:28",
    "enumerated distinctions under a common status",
    "free>distinguish>slave;rich>distinguish>poor;status>apply_to>free;status>apply_to>slave",
    "free>!distinguish>slave;jew>!distinguish>greek;status>apply_to>free;status>apply_to>slave",
    "Rev all receive mark or fate, Gal unity negates distinction"
  ],
  [
    "A21",
    "12:1–5",
    "4:4–6;4:19",
    "birth and transferred cry",
    "woman>bear>son;woman>cry>pain;son>ascend>god",
    "woman>bear>son;spirit>cry>father;apostle>labor_for>christ;christ>form_in>community",
    "cry transferred across actors; apostolic labor distinct"
  ],
  [
    "A22",
    "22:8–9",
    "4:14",
    "messenger receives honor with opposite response",
    "seer>honor>angel;angel>refuse>honor;angel>identify_as>servant",
    "community>honor>apostle;apostle>accept>honor;apostle>likened_to>angel",
    "acceptance inferred from positive report; not explicit act"
  ],
  [
    "A23",
    "11:8;21:2;21:10;12:1",
    "4:24–26",
    "place receives figural identity, celestial counterpart",
    "city>figured_as>egypt;city>figured_as>sodom;heavenly_city>descend>earth;woman>locate_in>heaven",
    "city>figured_as>hagar;city>figured_as>sinai;heavenly_city>locate_in>heaven;heavenly_city>figured_as>mother",
    "Rev 12 woman not explicitly identified with heavenly city"
  ],
  [
    "A24",
    "12:9;12:13;21:7",
    "4:29–30",
    "persecutor excluded; inheritance contrast",
    "dragon>persecute>woman;authority>exclude>dragon;exclusion>before>persecution;conqueror>receive>inheritance",
    "child>persecute>other_child;authority>exclude>child;persecution>before>exclusion;other_child>receive>inheritance",
    "Rev inheritance is elsewhere, Gal exclusion commanded; Gen 21 cited"
  ],
  [
    "A25",
    "1:10;4:2;17:3;21:10",
    "3:3;5:16–18",
    "Spirit as medium of action",
    "seer>act_in>spirit;spirit>guide>seer",
    "community>act_in>spirit;spirit>guide>community",
    "visionary state to communal conduct"
  ],
  [
    "A26",
    "21:7–8;22:15",
    "5:19–21",
    "conduct disqualifies inheritance",
    "conqueror>receive>inheritance;wrongdoers>!receive>inheritance;conduct>criterion>exclusion;promise>before>vice_list",
    "wrongdoers>!receive>inheritance;conduct>criterion>exclusion;vice_list>before>warning",
    "Rev negative inheritance inferred from contrasted fate"
  ],
  [
    "A27",
    "22:2",
    "5:22–23",
    "productive source yields multiple fruit",
    "tree>produce>fruit;fruit>has_members>many;fruit>benefit>nations",
    "spirit>produce>fruit;fruit>has_members>many",
    "fruit metaphor common; beneficiaries not explicit in Gal"
  ],
  [
    "A28",
    "2:2–3;2:24;22:12",
    "5:10;6:2;6:5;6:17",
    "burdens allocated to bearers",
    "community>bear>burden;lord>!impose>additional_burden;lord>allocate>recompense",
    "community>bear>burden;individual>bear>own_burden;troubler>bear>judgment;apostle>bear>marks",
    "distributed realization; distinct duties and burdens"
  ],
  [
    "A29",
    "3:17;3:1",
    "6:3",
    "self-estimate contradicts actual condition",
    "church>claim>status;church>!possess>status;claim>contradict>reality;lord>correct>church",
    "person>claim>status;person>!possess>status;claim>contradict>reality;person>deceive>self",
    "conditional target, particular source"
  ],
  [
    "A30",
    "2:23;22:12",
    "6:4–5",
    "evaluation of individual works",
    "lord>evaluate>works;lord>allocate>recompense;works>criterion>recompense",
    "person>evaluate>own_works;person>bear>own_load;works>criterion>self_assessment",
    "Gal self-assessment not divine recompense"
  ],
  [
    "A31",
    "14:14–19",
    "6:7–9",
    "appointed harvest and consequences",
    "reaper>harvest>earth;term>enable>harvest;harvest>cause>judgment",
    "person>harvest>crop;term>enable>harvest;sowing>cause>harvest;harvest>cause>outcome",
    "Joel versus Proverbs/Job/Hosea competing antecedents"
  ],
  [
    "A32",
    "11:1–2;7:4",
    "6:16",
    "measure defines sacred membership",
    "measure>delimit>temple;measure>delimit>worshippers;outside>exclude_from>measure",
    "rule>delimit>community;community>identify_as>israel",
    "Gal rule followed and blessing invoked; delimitation is interpretation"
  ],
  [
    "A33",
    "7:3–4;13:16–17;14:9–13",
    "6:12–17",
    "mark identifies allegiance with consequences",
    "seal>identify>servants;mark>identify>beast_followers;mark>condition>sanction;servants>receive>rest",
    "circumcision>identify>group;marks>identify>apostle;circumcision>avoid>persecution;marks>condition>appeal",
    "different marks, some role bindings inferred"
  ],
  [
    "A34",
    "1:11;22:16",
    "6:11",
    "writing to churches and self-identification",
    "lord>command>writing;seer>write>message;seer>send>churches",
    "apostle>write>message;apostle>send>churches",
    "Gal self-written letters; command not preserved"
  ],
  [
    "A35",
    "12:2",
    "4:19",
    "labor until formation of Christ",
    "woman>labor_for>son;labor>until>birth",
    "apostle>labor_for>christ;labor>until>formation",
    "birth-to-formation and woman-to-apostle"
  ],
  [
    "A36",
    "11:5;12:4;20:9",
    "5:15",
    "external devouring becomes internal conflict",
    "enemy>devour>opponent;devouring>cause>destruction",
    "community>devour>community;devouring>cause>destruction",
    "subject and object collapse; source events have distinct participants"
  ]
];
function run(rows){
const parse=s=>s.split(";").map(x=>x.split(">"));const cases=rows.map(([id,r,g,n,s,t,qual])=>({id,r,g,n,s:parse(s),t:parse(t),qual}));
const families={authorize:"authority",commission:"authority",commission_for:"authority",transmit:"communication",address:"communication",send:"communication",write:"communication",command:"directive",prompt:"directive",greet:"greet",rescue:"rescue",redeem:"rescue",praise:"praise",abandon:"abandon",rebuke:"rebuke",correct:"rebuke",modify:"modify",adopt:"modify",sanction:"consequence",impose:"consequence",incur:"consequence",persecute:"persecute",bear:"bear",ancestor_of:"bear",ingest:"ingest",reveal:"reveal",ascend:"ascend",descend:"descend",distinguish:"distinguish",identify:"identify",represent:"representation",permit:"table_action",withdraw:"table_action",claim:"claim",possess:"possess",act_as:"act_as",contradict:"contradict",compel:"compel",evaluate:"evaluate",justify:"evaluate",criterion:"criterion",undergo:"undergo",enter:"indwell",inhabit:"indwell",open:"open",close:"close",exclude:"exclude",delimit:"delimit",benefit:"benefit",contain:"contain",locate_in:"locate",locate:"locate",belong_to:"belong",confine:"confine",confined_in:"confined_in",until:"until",enable:"enable",grant:"grant",receive:"receive",wear:"wear",purified_by:"purify",apply_to:"apply",cry:"cry",labor_for:"labor_for",form_in:"form",honor:"honor",refuse:"response",accept:"response",identify_as:"identify",likened_to:"identify",figured_as:"figured_as",act_in:"act_in",guide:"guide",produce:"produce",has_members:"has_members",allocate:"allocate",deceive:"deceive",harvest:"harvest",exclude_from:"exclude",avoid:"avoid",devour:"devour",before:"before",condition:"condition",cause:"cause",occasion:"occasion"};
const rel=p=>p.replace(/^!/,"");const fam=p=>families[rel(p)]||rel(p);
const df=new Map;for(let c of cases)for(let side of [c.s,c.t])for(let p of new Set(side.map(e=>fam(e[1]))))df.set(p,(df.get(p)||0)+1);
const weight=p=>Math.log((2*cases.length+1)/(1+df.get(fam(p))))+1;
function match(a,b,mode){
 const opts=a.map(([u,p,v],i)=>b.flatMap(([x,q,y],j)=>{
 if(fam(p)!==fam(q))return [];
 const polarity=p.startsWith("!")!==q.startsWith("!");
 const cost=(rel(p)===rel(q)?1:.8)*(polarity?.8:1);
 const out=[{j,pairs:[[u,x],[v,y]],w:weight(p)*cost,kind:polarity?"polarity":rel(p)===rel(q)?"keep":"family"}];
 if(fam(p)==="before")out.push({j,pairs:[[u,y],[v,x]],w:weight(p)*.8,kind:"order_reverse"});
 return out;}));
 let best={w:0,edges:[],map:{}};
 function dfs(i,used,map,rev,edges,w){
  if(i===a.length){if(w>best.w+1e-9)best={w,edges:[...edges],map:{...map}};return;}
  dfs(i+1,used,map,rev,edges,w);
  for(let o of opts[i]){
   if(used.has(o.j))continue;let m={...map},r={...rev},ok=true;
   if(mode!=="bag")for(let [u,v] of o.pairs){if((u in m&&m[u]!==v)||(mode==="injective"&&v in r&&r[v]!==u)){ok=false;break;}m[u]=v;r[v]=u;}
   if(!ok)continue;let z=new Set(used);z.add(o.j);dfs(i+1,z,m,r,[...edges,{a:i,b:o.j,kind:o.kind}],w+o.w);
  }
 }
 dfs(0,new Set,{}, {},[],0);
 let denom=Math.sqrt(a.reduce((z,e)=>z+weight(e[1]),0)*b.reduce((z,e)=>z+weight(e[1]),0));
 return {...best,score:best.w/denom};
}
let all={},summary={};for(let mode of ["bag","injective","coalesce"]){
 let matrix=cases.map(c=>cases.map(d=>match(c.s,d.t,mode)));
 let rank=matrix.map((row,i)=>{let s=row[i].score,gt=row.filter(x=>x.score>s+1e-9).length,eq=row.filter(x=>Math.abs(x.score-s)<1e-9).length;return {id:cases[i].id,rank:gt+(eq+1)/2,gt,eq,score:s,edges:row[i].edges,map:row[i].map,top:row.map((m,j)=>({id:cases[j].id,score:m.score,edges:m.edges.length})).sort((a,b)=>b.score-a.score).slice(0,5)}});
 summary[mode]={n:rank.length,uniqueFirst:rank.filter(x=>x.gt===0&&x.eq===1).length,top5_midrank:rank.filter(x=>x.rank<=5).length,mrr:rank.reduce((s,x)=>s+1/x.rank,0)/rank.length,medianRank:rank.map(x=>x.rank).sort((a,b)=>a-b)[Math.floor(rank.length/2)],matchedAtLeast2:rank.filter(x=>x.edges.length>=2).length};
 all[mode]={rank,matrix:matrix.map(row=>row.map(m=>m.score))};
}
return {summary,cases,families,all};
}
console.log(JSON.stringify(run(rows),null,2));
