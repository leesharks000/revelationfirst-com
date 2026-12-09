import {MODEL,makeModel,projectNeighbors} from './model.mjs';
const ns='http://www.w3.org/2000/svg';
const el=(tag,attrs={},text)=>{const n=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))n.setAttribute(k,v);if(text!==undefined)n.textContent=text;return n};
export function openSpatial({works,onSelect}){
 const $=id=>document.getElementById(id), svg=$('graph'),nodes=makeModel(works),byWork=new Map(works.map(w=>[w.id,w]));
 let active=nodes[0],selectedWork=works.find(w=>w.label==='Revelation'),neighbors=[],projected=new Map(),view=matchMedia('(max-width:760px)').matches?[280,150,840,680]:[0,0,1400,1080],drag=null,showEdges=true,mode='work cells',filter='';
 const frame=el('g'),edgeLayer=el('g',{'aria-label':'Recorded relations'}),nodeLayer=el('g');frame.append(edgeLayer,nodeLayer);svg.replaceChildren(frame);
 function label(text,x,y,cls='map-label'){nodeLayer.append(el('text',{x,y,'text-anchor':'middle',class:cls},text))}
 const groups=new Map();
 function draw(){nodeLayer.replaceChildren();groups.clear();
 label('WEST · PAULINE',350,210,'map-heading');label('Seven church addresses',350,234,'map-sub');label('EAST · CATHOLIC',1050,210,'map-heading');label('Seven proposed names',1050,234,'map-sub');label('UNASSIGNED POSSIBILITIES',700,902,'map-sub');
 for(const n of nodes){const g=el('g',{class:'map-node '+n.kind,'data-node':n.id,role:'button',tabindex:0,'aria-label':n.label+(n.kind==='open'?' · unassigned':''),'aria-pressed':String(n.id===active?.id),transform:`translate(${n.x} ${n.y})`});
 g.append(el('circle',{r:n.r}));const text=el('text',{y:n.kind==='center'?-70:n.r+25,'text-anchor':'middle'},n.label);g.append(text);if(n.kind==='center')g.append(el('text',{y:-43,'text-anchor':'middle',class:'map-sub'},'THE WORKING CENTER'));if(n.kind==='nested')text.setAttribute('y',6);
 const title=el('title',{},n.note);g.append(title);g.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();choose(n)}};
 nodeLayer.append(g);groups.set(n.id,g)}paintEdges();highlight();}
 function highlight(){const related=new Set(projected.keys());for(const n of nodes){const g=groups.get(n.id),matches=!filter||n.label.toLowerCase().includes(filter)||n.workIds.some(id=>byWork.get(id)?.label.toLowerCase().includes(filter));g.classList.toggle('selected',n.id===active?.id);g.classList.toggle('related',related.has(n.id));g.classList.toggle('dimmed',!matches);g.setAttribute('aria-pressed',String(n.id===active?.id))}}
 function paintEdges(){edgeLayer.replaceChildren();if(!showEdges||!selectedWork)return;const start=nodes.find(n=>n.workIds.includes(selectedWork.id));if(!start)return;
 for(const [id,items] of projected){const dest=nodes.find(n=>n.id===id);if(!dest||dest===start)continue;const line=el('path',{d:`M ${start.x} ${start.y} Q 700 500 ${dest.x} ${dest.y}`,class:'record-edge',tabindex:0,role:'button','aria-label':selectedWork.label+' to '+dest.label+' · '+items.length+' neighboring works'});line.append(el('title',{},items.map(n=>n.neighbor).join(', ')));const inspect=()=>{choose(dest,false);showConnections(items)};line.onclick=inspect;line.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();inspect()}};edgeLayer.append(line)}}
 function showConnections(items){const d=$('mapConnections');d.replaceChildren();for(const item of items){const b=document.createElement('button');b.textContent=byWork.get(item.workId)?.label||item.neighbor;b.onclick=()=>onSelect(byWork.get(item.workId));const p=document.createElement('p');p.append(b,document.createTextNode(item.count!==undefined?' · '+item.count+' source records': ' · '+Object.keys(item.layers||{}).join(', ')));d.append(p)}$('mapDetailStatus').textContent=mode+' · '+items.length+' neighboring works'+(active?.workIds.includes(selectedWork?.id)?' for '+selectedWork.label:' in this position or tradition')+'. Inspect a work for the full source records below.';}
 function choose(n,auto=true){active=n;$('mapDetailTitle').textContent=n.label;$('mapDetailNote').textContent=n.note;const members=n.workIds.map(id=>byWork.get(id)).filter(Boolean).sort((a,b)=>a.label.localeCompare(b.label));
 $('mapMemberCount').textContent=members.length?members.length+' registered '+(members.length===1?'work':'works'):'No occupant assigned';
 const selector=$('mapMemberSelect');selector.replaceChildren();for(const w of members)selector.add(new Option(w.label,w.id));$('mapMemberGo').disabled=!members.length;selector.disabled=!members.length;
 $('mapMemberGo').onclick=()=>onSelect(byWork.get(selector.value));
 showConnections(n.workIds.includes(selectedWork?.id)?neighbors:(projected.get(n.id)||[]));highlight();
 if(auto&&members.length===1)onSelect(members[0]);}
 function setView(){svg.setAttribute('viewBox',view.join(' '));$('mapZoomLevel').textContent=Math.round(1400/view[2]*100)+'%'}
 function zoom(factor,cx=view[0]+view[2]/2,cy=view[1]+view[3]/2){const width=Math.max(240,Math.min(2800,view[2]*factor)),ratio=width/view[2];view=[cx-(cx-view[0])*ratio,cy-(cy-view[1])*ratio,width,view[3]*ratio];setView()}
 function point(e){const p=svg.createSVGPoint();p.x=e.clientX;p.y=e.clientY;return p.matrixTransform(svg.getScreenCTM().inverse())}
 svg.onpointerdown=e=>{if(e.button!==0||e.target.closest('.record-edge'))return;const p=point(e),node=nodes.find(n=>n.id===e.target.closest('[data-node]')?.dataset.node);drag={id:e.pointerId,p,client:[e.clientX,e.clientY],node,origin:node?[node.x,node.y]:view.slice(),moved:false};svg.setPointerCapture(e.pointerId)};
 svg.onpointermove=e=>{if(!drag||e.pointerId!==drag.id)return;if(Math.hypot(e.clientX-drag.client[0],e.clientY-drag.client[1])<6&&!drag.moved)return;drag.moved=true;const p=point(e);if(drag.node){drag.node.x=drag.origin[0]+p.x-drag.p.x;drag.node.y=drag.origin[1]+p.y-drag.p.y;groups.get(drag.node.id).setAttribute('transform',`translate(${drag.node.x} ${drag.node.y})`);paintEdges()}else{const rect=svg.getBoundingClientRect();const scale=Math.min(rect.width/drag.origin[2],rect.height/drag.origin[3]);view=[drag.origin[0]-(e.clientX-drag.client[0])/scale,drag.origin[1]-(e.clientY-drag.client[1])/scale,drag.origin[2],drag.origin[3]];setView()}};
 svg.onpointerup=e=>{if(!drag||e.pointerId!==drag.id)return;const d=drag;svg.releasePointerCapture(e.pointerId);if(!d.moved&&d.node)choose(d.node);setTimeout(()=>{if(drag===d)drag=null},0)};svg.onpointercancel=()=>{drag=null};
 // Touch keeps page scrolling available outside the canvas; zoom buttons work on all devices.
 svg.addEventListener('wheel',e=>{if(!e.ctrlKey&&!e.metaKey)return;e.preventDefault();const p=point(e);zoom(e.deltaY>0?1.15:1/1.15,p.x,p.y)},{passive:false});
 $('mapZoomIn').onclick=()=>zoom(1/1.3);$('mapZoomOut').onclick=()=>zoom(1.3);
 $('mapReset').onclick=()=>{const fresh=makeModel(works);nodes.forEach((n,i)=>{n.x=fresh[i].x;n.y=fresh[i].y});view=[0,0,1400,1080];setView();draw()};
 $('mapCenter').onclick=()=>{view=[300,190,800,620];setView()};
 $('mapEdges').onchange=e=>{showEdges=e.target.checked;paintEdges()};
 const stage=$('mapStage'),fullButton=$('mapFullscreen');
 function fullLabel(){fullButton.textContent=(document.fullscreenElement||stage.classList.contains('is-expanded'))?'Exit fullscreen':'Fullscreen'}
 document.addEventListener('fullscreenchange',fullLabel);
 fullButton.onclick=async()=>{if(stage.classList.contains('is-expanded')){stage.classList.remove('is-expanded');document.body.classList.remove('map-expanded');fullLabel();return}try{if(document.fullscreenElement)await document.exitFullscreen();else await stage.requestFullscreen()}catch(e){stage.classList.add('is-expanded');document.body.classList.add('map-expanded')}fullLabel()};
 document.addEventListener('keydown',e=>{if(e.key==='Escape'&&stage.classList.contains('is-expanded')){stage.classList.remove('is-expanded');document.body.classList.remove('map-expanded');fullLabel()}});
 const search=$('mapSearch'),results=$('mapSearchResults');search.oninput=()=>{filter=search.value.trim().toLowerCase();highlight();results.replaceChildren();if(!filter)return;const matches=works.filter(w=>w.label.toLowerCase().includes(filter));for(const w of matches.slice(0,25)){const b=document.createElement('button');b.textContent=w.label;b.onclick=()=>{onSelect(w);search.value='';filter='';results.replaceChildren();highlight()};results.append(b)}if(matches.length>25){const p=document.createElement('p');p.textContent=matches.length+' matches; refine to narrow the list.';results.append(p)}};
 draw();setView();choose(nodes[0],false);
 return {update(w,list,{kind='work cells'}={}){selectedWork=w;neighbors=list;mode=kind;projected=projectNeighbors(nodes,works,neighbors);const n=nodes.find(n=>n.workIds.includes(w.id));if(n){choose(n,false);$('mapMemberSelect').value=w.id}paintEdges();highlight();$('mapSelection').textContent=w.label+' · '+list.length+' neighbors · '+kind;},model:MODEL};
}
