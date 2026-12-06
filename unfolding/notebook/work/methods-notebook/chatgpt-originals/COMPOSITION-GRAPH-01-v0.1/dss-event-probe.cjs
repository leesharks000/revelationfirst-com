// DSS transfer probe; separate event reification prototype, not independent validation.
const sources=[
  {
    "id": "S1",
    "ref": "1QS VI 4–6",
    "mode": "rule",
    "events": [
      [
        "a",
        "sit",
        "assembly",
        "meal"
      ],
      [
        "b",
        "access",
        "priest",
        "bread"
      ],
      [
        "c",
        "bless",
        "priest",
        "bread"
      ],
      [
        "d",
        "bless",
        "priest",
        "wine"
      ]
    ],
    "order": [],
    "note": "hand first to bless bread and new wine; no separate order imposed on reach vs bless"
  },
  {
    "id": "S2",
    "ref": "1QSa II 11–22",
    "mode": "rule",
    "events": [
      [
        "a",
        "sit",
        "priest",
        "meal"
      ],
      [
        "b",
        "sit",
        "messiah",
        "meal"
      ],
      [
        "c",
        "sit",
        "assembly",
        "meal"
      ],
      [
        "d",
        "bless",
        "priest",
        "bread"
      ],
      [
        "e",
        "bless",
        "priest",
        "wine"
      ],
      [
        "f",
        "access",
        "priest",
        "bread"
      ],
      [
        "g",
        "access",
        "messiah",
        "bread"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ],
      [
        "f",
        "g"
      ],
      [
        "d",
        "g"
      ]
    ],
    "note": "priest before messiah; ranked seating; restored portions, including hand"
  },
  {
    "id": "S3",
    "ref": "11Q19 XXI 4–10",
    "mode": "rule",
    "events": [
      [
        "a",
        "drink",
        "priests",
        "wine"
      ],
      [
        "b",
        "drink",
        "levites",
        "wine"
      ],
      [
        "c",
        "drink",
        "heads",
        "wine"
      ],
      [
        "d",
        "drink",
        "people",
        "wine"
      ],
      [
        "e",
        "abstain",
        "people",
        "vine"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ],
      [
        "c",
        "d"
      ],
      [
        "e",
        "d"
      ]
    ],
    "note": "some restoration; rank and abstention"
  },
  {
    "id": "S4",
    "ref": "1QS V 24–VI 1",
    "mode": "rule",
    "events": [
      [
        "a",
        "reprove",
        "member",
        "offender"
      ],
      [
        "b",
        "witness",
        "witnesses",
        "offender"
      ],
      [
        "c",
        "report",
        "member",
        "assembly"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ]
    ],
    "note": "coded from working paper's row; full scroll passage not independently reopened"
  },
  {
    "id": "S5",
    "ref": "CD XI 13–14",
    "mode": "rule",
    "events": [
      [
        "a",
        "fall",
        "animal",
        "pit"
      ],
      [
        "b",
        "!rescue",
        "person",
        "animal"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ]
    ],
    "note": "Sabbath prohibition"
  },
  {
    "id": "S6",
    "ref": "1QS I 9–10",
    "mode": "rule",
    "events": [
      [
        "a",
        "love",
        "member",
        "in_group"
      ],
      [
        "b",
        "hate",
        "member",
        "out_group"
      ]
    ],
    "order": [],
    "note": "love sons of light, hate sons of darkness"
  },
  {
    "id": "S7",
    "ref": "1QS VI 8–9",
    "mode": "rule",
    "events": [
      [
        "a",
        "sit",
        "priests",
        "assembly"
      ],
      [
        "b",
        "sit",
        "elders",
        "assembly"
      ],
      [
        "c",
        "sit",
        "people",
        "assembly"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ]
    ],
    "note": "ranked seating"
  }
];
const targets=[
  {
    "id": "T1",
    "ref": "Mt 26:20–29",
    "mode": "narrative+promise",
    "events": [
      [
        "a",
        "sit",
        "jesus",
        "meal"
      ],
      [
        "b",
        "sit",
        "disciples",
        "meal"
      ],
      [
        "c",
        "access",
        "jesus",
        "bread"
      ],
      [
        "d",
        "bless",
        "jesus",
        "bread"
      ],
      [
        "e",
        "break",
        "jesus",
        "bread"
      ],
      [
        "f",
        "give",
        "jesus",
        "bread"
      ],
      [
        "g",
        "thank",
        "jesus",
        "wine"
      ],
      [
        "h",
        "give",
        "jesus",
        "wine"
      ],
      [
        "i",
        "abstain",
        "jesus",
        "vine"
      ],
      [
        "j",
        "drink",
        "jesus",
        "wine"
      ],
      [
        "k",
        "drink",
        "disciples",
        "wine"
      ]
    ],
    "order": [
      [
        "c",
        "d"
      ],
      [
        "d",
        "e"
      ],
      [
        "e",
        "f"
      ],
      [
        "g",
        "h"
      ],
      [
        "i",
        "j"
      ]
    ],
    "note": "Jesus and disciples recline together; no explicit rank; cup thanksgiving not same act as blessing; future communal drinking"
  },
  {
    "id": "T2",
    "ref": "Mt 14:19",
    "mode": "narrative",
    "events": [
      [
        "a",
        "sit",
        "crowd",
        "meal"
      ],
      [
        "b",
        "access",
        "jesus",
        "bread"
      ],
      [
        "c",
        "bless",
        "jesus",
        "bread"
      ],
      [
        "d",
        "break",
        "jesus",
        "bread"
      ],
      [
        "e",
        "give",
        "jesus",
        "bread"
      ],
      [
        "f",
        "give",
        "disciples",
        "bread"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ],
      [
        "c",
        "d"
      ],
      [
        "d",
        "e"
      ],
      [
        "e",
        "f"
      ]
    ],
    "note": "feeding five thousand"
  },
  {
    "id": "T3",
    "ref": "Mt 15:36",
    "mode": "narrative",
    "events": [
      [
        "a",
        "access",
        "jesus",
        "bread"
      ],
      [
        "b",
        "thank",
        "jesus",
        "bread"
      ],
      [
        "c",
        "break",
        "jesus",
        "bread"
      ],
      [
        "d",
        "give",
        "jesus",
        "bread"
      ],
      [
        "e",
        "give",
        "disciples",
        "bread"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ],
      [
        "c",
        "d"
      ],
      [
        "d",
        "e"
      ]
    ],
    "note": "feeding four thousand"
  },
  {
    "id": "T4",
    "ref": "Mt 18:15–17",
    "mode": "rule",
    "events": [
      [
        "a",
        "reprove",
        "member",
        "offender"
      ],
      [
        "b",
        "witness",
        "witnesses",
        "offender"
      ],
      [
        "c",
        "report",
        "member",
        "assembly"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ],
      [
        "b",
        "c"
      ]
    ],
    "note": "conditional escalation"
  },
  {
    "id": "T5",
    "ref": "Mt 12:11",
    "mode": "hypothetical",
    "events": [
      [
        "a",
        "fall",
        "animal",
        "pit"
      ],
      [
        "b",
        "rescue",
        "person",
        "animal"
      ]
    ],
    "order": [
      [
        "a",
        "b"
      ]
    ],
    "note": "rhetorical question on Sabbath"
  },
  {
    "id": "T6",
    "ref": "Mt 5:43–44",
    "mode": "rule",
    "events": [
      [
        "a",
        "love",
        "member",
        "in_group"
      ],
      [
        "b",
        "hate",
        "member",
        "out_group"
      ],
      [
        "c",
        "love",
        "member",
        "out_group"
      ]
    ],
    "order": [],
    "note": "a,b reported rule; c Jesus's replacement; not co-endorsed"
  },
  {
    "id": "T7",
    "ref": "Mt 23:6",
    "mode": "rebuke",
    "events": [
      [
        "a",
        "prefer",
        "scribes",
        "first_seats"
      ],
      [
        "b",
        "sit",
        "scribes",
        "meal"
      ],
      [
        "c",
        "sit",
        "scribes",
        "assembly"
      ]
    ],
    "order": [],
    "note": "seating preference criticized; sitting inferred"
  },
  {
    "id": "T8",
    "ref": "Mt 20:21–26",
    "mode": "request+refusal",
    "events": [
      [
        "a",
        "request",
        "mother",
        "rank"
      ],
      [
        "b",
        "sit",
        "sons",
        "kingdom"
      ],
      [
        "c",
        "!grant",
        "jesus",
        "rank"
      ],
      [
        "d",
        "serve",
        "great",
        "community"
      ]
    ],
    "order": [],
    "note": "sitting requested, not enacted"
  },
  {
    "id": "T9",
    "ref": "Mt 19:28",
    "mode": "promise",
    "events": [
      [
        "a",
        "sit",
        "son_of_man",
        "throne"
      ],
      [
        "b",
        "sit",
        "followers",
        "thrones"
      ],
      [
        "c",
        "judge",
        "followers",
        "tribes"
      ]
    ],
    "order": [],
    "note": "when Son of Man sits, followers sit; no before relation asserted"
  }
];
function run(sources,targets){
const root=p=>p.replace(/^!/,"");const family=p=>({bless:"thanksgiving",thank:"thanksgiving",hate:"affect",love:"affect"}[root(p)]||root(p));
const paths=(order)=>{let p=new Set(order.map(e=>e.join(">")));let more=true;while(more){more=false;for(let a of [...p])for(let b of [...p]){let [x,y]=a.split(">"),[u,v]=b.split(">");if(y===u&&!p.has(x+">"+v)){p.add(x+">"+v);more=true}}}return p};
function match(s,t,mode){
 const op=paths(s.order),tp=paths(t.order),a=s.events,b=t.events;
 let best={score:-1};const options=a.map(e=>b.flatMap((f,j)=>{if(family(e[1])!==family(f[1])||e[3]!==f[3])return [];let flip=(e[1].startsWith("!")!==f[1].startsWith("!"))||((root(e[1])==="hate"&&root(f[1])==="love")||(root(e[1])==="love"&&root(f[1])==="hate"));return [{j,w:flip?.8:root(e[1])===root(f[1])?1:.8,flip}]}));
 function dfs(i,used,actors,reverse,align,edgeScore){
 if(i===a.length){
 let orders={keep:0,reverse:0,missing:0},byId=new Map(align.map(x=>[a[x.i][0],b[x.j][0]]));
 for(let [x,y]of s.order){if(!byId.has(x)||!byId.has(y))continue;let u=byId.get(x),v=byId.get(y);if(tp.has(u+">"+v))orders.keep++;else if(tp.has(v+">"+u))orders.reverse++;else orders.missing++}
 let score=(edgeScore+(mode==="bag"?0:.5*orders.keep-.35*orders.reverse-.15*orders.missing))/Math.sqrt((a.length+(mode==="bag"?0:.5*s.order.length))*(b.length+(mode==="bag"?0:.5*t.order.length)));
 if(score>best.score+1e-10)best={score,align:align.map(x=>({source:a[x.i],target:b[x.j],flip:x.flip})),actors,orders,modeChange:s.mode!==t.mode};return;
 }
 dfs(i+1,used,actors,reverse,align,edgeScore);
 for(let o of options[i]){if(used.has(o.j))continue;let x=a[i][2],y=b[o.j][2];if(mode!=="bag"&&((x in actors&&actors[x]!==y)||(mode==="injective"&&y in reverse&&reverse[y]!==x)))continue;let z=new Set(used);z.add(o.j);dfs(i+1,z,{...actors,[x]:y},{...reverse,[y]:x},[...align,{i,...o}],edgeScore+o.w)}
 }
 dfs(0,new Set,{}, {},[],0);return best;
}
let modes={};for(let mode of ["bag","injective","fusion"]){modes[mode]=sources.map(s=>({source:s.id,ranked:targets.map(t=>({target:t.id,...match(s,t,mode)})).sort((a,b)=>b.score-a.score)}))}
return {sources,targets,modes};
}
console.log(JSON.stringify(run(sources,targets),null,2));
