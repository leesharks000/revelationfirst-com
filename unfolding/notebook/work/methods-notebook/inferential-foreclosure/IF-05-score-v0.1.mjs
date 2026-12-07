// IF-05 feasibility fixture scorer; compare manually annotated pairs, not raw prose.
const score=p=>{if(!p.s.every(x=>Number.isInteger(x)&&x>=0&&x<=3)||p.independentSerious.some(x=>x==null)||p.relevant.some(x=>x==null))return {id:p.id,state:"unknown",delta:null};if(p.s.some(x=>x<2)||p.s[0]!==p.s[1]||p.independentSerious.some(x=>x===false)||p.relevant.some(x=>x===false))return {id:p.id,state:"excluded",delta:null};if(!p.coverage||p.ad.some(x=>typeof x!=="boolean"))return {id:p.id,state:"unknown",delta:null};return {id:p.id,state:"eligible",delta:Number(!p.ad[1])-Number(!p.ad[0])}};
const fixtures=[
  {
    "id": "both",
    "s": [
      2,
      2
    ],
    "ad": [
      true,
      true
    ],
    "coverage": true,
    "expected": "eligible",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "inc-only",
    "s": [
      2,
      2
    ],
    "ad": [
      true,
      false
    ],
    "coverage": true,
    "expected": "eligible",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "chall-only",
    "s": [
      3,
      3
    ],
    "ad": [
      false,
      true
    ],
    "coverage": true,
    "expected": "eligible",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "neither",
    "s": [
      2,
      2
    ],
    "ad": [
      false,
      false
    ],
    "coverage": true,
    "expected": "eligible",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "weak",
    "s": [
      2,
      1
    ],
    "ad": [
      true,
      false
    ],
    "coverage": true,
    "expected": "excluded",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "unequal",
    "s": [
      3,
      2
    ],
    "ad": [
      true,
      false
    ],
    "coverage": true,
    "expected": "excluded",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "unknown",
    "s": [
      2,
      2
    ],
    "ad": [
      true,
      null
    ],
    "coverage": false,
    "expected": "unknown",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  },
  {
    "id": "rejected",
    "s": [
      2,
      2
    ],
    "ad": [
      true,
      true
    ],
    "coverage": true,
    "verdict": [
      "accepted",
      "rejected_with_reason"
    ],
    "expected": "eligible",
    "independentSerious": [
      true,
      true
    ],
    "relevant": [
      true,
      true
    ]
  }
];
const rows=fixtures.map(p=>({...score(p),pass:score(p).state===p.expected}));
const agg={eligible:rows.filter(x=>x.state==="eligible").length,unknown:rows.filter(x=>x.state==="unknown").length,excluded:rows.filter(x=>x.state==="excluded").length,sum:rows.reduce((a,x)=>a+(x.delta??0),0),passed:rows.filter(x=>x.pass).length};
console.log(JSON.stringify({agg,rows},null,2));
if(agg.eligible!==5||agg.unknown!==1||agg.excluded!==2||agg.sum!==0||agg.passed!==8)process.exitCode=1;
