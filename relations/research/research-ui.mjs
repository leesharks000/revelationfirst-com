import {downloadJson} from '../api/v1/export.mjs';
const $=id=>document.getElementById(id),el=(tag,text)=>{const x=document.createElement(tag);if(text!==undefined)x.textContent=text;return x};
const get=async url=>{const r=await fetch(url);if(!r.ok)throw Error('HTTP '+r.status+' '+url);return r.json()};
const at=(x,p)=>p.split('/').slice(1).reduce((a,k)=>a[k.replaceAll('~1','/').replaceAll('~0','~')],x);
let recent,historical,rows=[],shown=0;const cache=new Map();
function link(parent,label,url){const a=el('a',label);a.href=url;parent.append(a,document.createTextNode(' · '))}
function render(){for(const r of rows.slice(shown,shown+30)){
 const d=el('details'),title=r.id||r.path||r.title;d.append(el('summary',title));
 d.append(el('p',r.standing||r.kind||''));
 if($('view').value==='datasets'){
  link(d,'Typed result components','/relations/methods/?experiment='+encodeURIComponent(r.id));if(r.report)link(d,'Reading/report','/'+r.report);link(d,'Pinned raw source','https://github.com/leesharks000/revelationfirst-com/blob/'+recent.sourceCommit+'/'+r.path);
 }else if($('view').value==='files'){link(d,'Pinned source',r.url);d.append(el('p',r.kind+' · '+r.bytes+' bytes · '+(r.projectedDatasets.join(', ')||'Not promoted into typed observations')))}
 else{
  const source=historical.sources[r.collection];link(d,'Original historical collection',source.path);const body=el('pre','Open to load the original source record.');d.append(el('p',r.collection+' · '+r.pointer),body);
  d.addEventListener('toggle',async()=>{if(!d.open||body.dataset.loaded)return;try{if(!cache.has(source.path))cache.set(source.path,get(source.path));body.textContent=JSON.stringify(at(await cache.get(source.path),r.pointer),null,2);body.dataset.loaded='1'}catch(e){body.textContent=String(e)}});
 }
 $('results').append(d);
 }shown+=30;$('more').hidden=shown>=rows.length}
function refresh(){const mode=$('view').value,q=$('q').value.trim().toLowerCase(),params=new URLSearchParams(location.search),work=params.get('work');$('collection-label').hidden=mode!=='historical';let list=mode==='datasets'?recent.datasets:mode==='files'?recent.files:historical.records;
 if(mode==='historical'&&$('collection').value)list=list.filter(r=>r.collection===$('collection').value);
 if(mode==='historical'&&work){const ids=new Set(historical.byWork[work]||[]);list=list.filter(r=>ids.has(r.id))}
 rows=list.filter(r=>!q||JSON.stringify(r).toLowerCase().includes(q));shown=0;$('results').replaceChildren();$('status').textContent=rows.length+' '+(mode==='datasets'?'typed dataset projections':mode==='files'?'pinned source files':'historical discovery records')+' · source standing retained';render()}
try{[recent,historical]=await Promise.all([get('/relations/api/v1/research-sources.json'),get('/relations/api/v1/historical-discovery.json')]);for(const k of Object.keys(historical.sources))$('collection').add(new Option(k,k));const p=new URLSearchParams(location.search);if(p.get('view'))$('view').value=p.get('view');if(p.get('q'))$('q').value=p.get('q');for(const k of ['view','collection'])$(k).onchange=refresh;$('q').oninput=refresh;$('more').onclick=render;refresh()}catch(e){$('status').textContent=String(e)}

$('export').onclick=()=>downloadJson('relations-research-selection.json',{schema:'RF-RESEARCH-SELECTION/1',view:$('view').value,release:recent?.release,sourceCommit:recent?.sourceCommit,standing:'Discovery metadata only. Source file availability, historical projections and typed datasets have distinct standing.',records:rows});
