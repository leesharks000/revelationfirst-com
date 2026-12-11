// The arrangement expresses the working thesis. Membership is not an evidence edge.
export const MODEL={id:'RF-SPATIAL-2026-12-09',standing:'Author-directed working model',revision:2,candidateStanding:'Possible eastern epistles; connections to all three open eastern positions are tentative and assign no occupant.',
 center:['Revelation','Thomas'],
 west:[['Corinth','1 Corinthians','2 Corinthians'],['Ephesus','Ephesians'],['Philippi','Philippians'],['Colossae','Colossians'],['Galatia','Galatians'],['Thessalonica','1 Thessalonians','2 Thessalonians'],['Rome','Romans']],
 east:[['James','James'],['Peter','1 Peter','2 Peter'],['John','1 John','2 John','3 John'],['Jude','Jude']],
 candidates:[['Barnabas?','Epistle of Barnabas'],['Philip?','Gospel of Philip'],['Hebrews?','Hebrews']],
 corners:[['Mark',490,170],['Matthew',910,170],['Luke',490,830],['John',910,830]],
 note:'Four quadrant display; north/south placements are adjustable display choices, not sealed historical assignments. Three eastern occupants remain unassigned. Candidate names do not fill the open positions.'};
export function makeModel(works){
 const byLabel=new Map(works.map(w=>[w.label,w]));
 const ids=labels=>labels.map(l=>byLabel.get(l)?.id).filter(Boolean);
 const nodes=[{id:'center:revelation',label:'Revelation',kind:'center',x:700,y:500,r:146,workIds:ids(['Revelation']),note:'The enclosing center of the working model.'},{id:'center:thomas',label:'Thomas',kind:'nested',x:700,y:535,r:48,workIds:ids(['Thomas']),note:'Nested in the midst of Revelation.'}];
 for(const [side,groups,x] of [['west',MODEL.west,415],['east',MODEL.east,985]])groups.forEach(([label,...labels],i)=>nodes.push({id:side+':'+label,label,kind:side,x,y:260+i*80,r:21,workIds:ids(labels),note:side==='west'?'Pauline church-address group.':'Received Catholic author-name group.'}));
 for(let i=0;i<3;i++)nodes.push({id:'open:'+i,label:'Open position '+(i+1),kind:'open',x:985,y:580+i*80,r:21,workIds:[],note:'Proposed missing eastern position. No occupant assigned; missing data, not zero relations.'});
 MODEL.corners.forEach(([label,x,y])=>nodes.push({id:'gospel:'+label,label,kind:'gospel',x,y,r:28,workIds:ids([label]),note:'Gospel quadrant. North/south is a display choice; drag to explore another arrangement.'}));
 MODEL.candidates.forEach(([label,work],i)=>nodes.push({id:'candidate:'+work,label,kind:'candidate',x:550+i*150,y:948,r:21,workIds:ids([work]),note:'Named possibility, unassigned to any open position. '+(work==='Gospel of Philip'?'Coptic verification remains pending.':'')}));
 const assigned=new Set(nodes.flatMap(n=>n.workIds));
 const surrounds=[['Philo',['Philo'],180,160],['Dead Sea Scrolls',['Scrolls'],1220,160],['LXX',['LXX'],170,365],['Hebrew Bible',['Hebrew Bible'],1230,365],['Josephus',['Josephus'],170,605],['Second Temple',['Second Temple and related literature'],1230,605],['Greek literature',['Greek literature','Roman historiography'],175,835],['Nag Hammadi',['Nag Hammadi'],1225,835],['Apostolic / reception',['Apostolic Fathers','Reception of the Greek law'],350,1015],['Rabbinic tradition',['Rabbinic tradition'],1050,1015]];
 for(const [label,areas,x,y] of surrounds){const members=works.filter(w=>areas.includes(w.area)&&!assigned.has(w.id));members.forEach(w=>assigned.add(w.id));nodes.push({id:'tradition:'+label,label,kind:'tradition',x,y,r:29,workIds:members.map(w=>w.id),note:'Surrounding tradition. Select a work to inspect its recorded relations.'})}
 nodes.push({id:'other',label:'Further works',kind:'tradition',x:700,y:65,r:25,workIds:works.filter(w=>!assigned.has(w.id)).map(w=>w.id),note:'Other registered works, including texts outside the proposed frame.'});
 return nodes;
}
// Count each input neighbor once per rendered destination; never sum heterogeneous lenses.
export function projectNeighbors(nodes,works,list){
 const lookup=new Map();for(const n of nodes)for(const id of n.workIds)lookup.set(id,n.id);
 const registry=new Map();for(const w of works){registry.set(w.id,w);if(w.sourceLabel)registry.set(w.sourceLabel,w);registry.set(w.label,w)}
 const result=new Map();for(const item of list){const w=registry.get(item.workId)||registry.get(item.neighbor),id=w&&lookup.get(w.id);if(!id)continue;if(!result.has(id))result.set(id,[]);result.get(id).push({...item,workId:w.id})}return result;
}

// These are spatial hypotheses only. Every candidate remains possible at every open slot.
export function candidateLinks(nodes){return nodes.filter(n=>n.kind==='candidate').flatMap(source=>nodes.filter(n=>n.kind==='open').map(target=>({source,target,kind:'possible-eastern-epistle',standing:'tentative; no slot assignment'})))}
export function candidateLinkPath({source,target}){return `M ${source.x+15} ${source.y-15} C 1120 ${source.y-100}, 1120 ${target.y}, ${target.x+target.r} ${target.y}`}
