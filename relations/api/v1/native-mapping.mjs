// Edition-qualified native addressing. No verse conversion or historical direction inferred.
const cache=new Map();
const physicalIndexes=new WeakMap();
function physicalIndex(rows){if(!physicalIndexes.has(rows))physicalIndexes.set(rows,new Map(rows.map(r=>[r.line,r])));return physicalIndexes.get(rows);}
function interval(value,{zero=false}={}) {
 const m=String(value).trim().replace(/^§\s*/,'').match(/^(\d+)(?:\s*[-–—]\s*(\d+))?$/);
 if(!m)throw Error('Use a native section/line number or range.');
 const a=Number(m[1]),b=Number(m[2]||m[1]);
 if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<(zero?0:1)||b<a||b-a>10000)throw Error('Invalid native range.');
 return [a,b];
}
export function parseNativeRows(raw) {
 return raw.split(/\r?\n/).flatMap((line,i)=>{
  if(!line.trim())return [];
  const tab=line.indexOf('\t');if(tab<1||!line.slice(tab+1).trim())throw Error('Malformed native row '+(i+1));
  return [{line:i+1,ref:line.slice(0,tab),text:line.slice(tab+1)}];
 });
}
export function selectPhilo(rows,file,map,{book=null,range}={}) {
 const entry=map.files.find(f=>f.id===(typeof file==='string'?file:file.id));
 if(!entry)throw Error('Philo file not in this edition map.');
 if(typeof file==='object'&&file.sha256!==entry.sha256)throw Error('Philo edition/hash mismatch.');
 if(entry.books.length>1&&book===null)throw Error('Choose an explicit book; bare sections are ambiguous.');
 const part=entry.books.find(b=>b.xmlBook===(book===null?null:String(book)));
 if(!part)throw Error('No such book in the verified XML map.');
 const [a,b]=range?interval(range):[part.firstSection,part.lastSection];
 if(a<part.firstSection||b>part.lastSection)throw Error('Range lies outside the selected book.');
 const selected=rows.filter(r=>r.line>=part.firstLine&&r.line<=part.lastLine).flatMap(r=>{
  const m=r.ref.match(/ (\d+)$/);if(!m)throw Error('Unparsed Philo section.');const n=+m[1];
  return n<a||n>b?[]:[{...r,book:part.xmlBook,section:n,cts:entry.ctsEdition+':'+(part.xmlBook===null?'':part.xmlBook+'.')+n}];
 });
 if(selected.length!==b-a+1)throw Error('Native text does not match the complete mapped book range.');
 return {rows:selected,edition:entry.edition,license:entry.license,source:entry.url,book:part.xmlBook,standing:map.standing};
}
export function parseScrollAddress(ref) {
 const m=String(ref).match(/^(\S+) ([^:\s]+):(\d+)$/);if(!m)throw Error('Use exact document unit:line; preserve composite unit labels.');
 return {document:m[1],unit:m[2],nativeLine:Number(m[3])};
}
export function scrollCollections(index,{noncommercial=false}={}) {
 if(noncommercial!==true)throw Error('Enable noncommercial research access for this CC BY-NC corpus.');
 return index.collections;
}
export function selectScrolls(rows,collection,{document,unit,range}={}) {
 const doc=collection.documents.find(d=>d.label===document);if(!doc)throw Error('Exact document label not found in this collection.');
 const part=doc.units.find(u=>u.label===unit);if(!part)throw Error('Exact source-unit label not found; joined fragments are not interchangeable.');
 const desired=new Map();for(const [physical,native,length] of part.runs)for(let i=0;i<length;i++)desired.set(physical+i,native+i);
 const [a,b]=range?interval(range,{zero:true}):[Math.min(...desired.values()),Math.max(...desired.values())];
 const selected=[];const found=new Set();
 const physical=physicalIndex(rows);
 for(const [line,native] of desired)if(native>=a&&native<=b){
  const r=physical.get(line);if(!r)throw Error('Indexed native row missing from supplied text.');
  const addr=parseScrollAddress(r.ref);if(addr.document!==document||addr.unit!==unit||addr.nativeLine!==desired.get(r.line))throw Error('Native text/index address mismatch.');
  selected.push({...r,...addr,addressId:collection.id+'#line-'+r.line});found.add(addr.nativeLine);
 }
 const expected=[...desired.values()].filter(n=>n>=a&&n<=b);if(selected.length!==expected.length)throw Error('Indexed native rows missing from supplied text.');
 const missingNativeLines=[];if(range)for(let n=a;n<=b;n++)if(!found.has(n))missingNativeLines.push(n);
 return {rows:selected,collectionId:collection.id,sourceSha256:collection.sha256,document,unit,missingNativeLines,edition:collection.edition,license:collection.license,source:collection.url,standing:'Exact source-unit addressing; absent flat rows are not evidence of absent manuscript text. Reconstruction brackets retained; other TF annotation channels require original features.'};
}
export async function loadNativeFile(file,{noncommercial=false,fetchImpl=globalThis.fetch}={}) {
 const dss=file.id.startsWith('dss:');
 // Check before cache lookup as well as before any network access.
 if(dss&&noncommercial!==true)throw Error('Enable noncommercial research access for this CC BY-NC corpus.');
 if(!dss&&!file.id.startsWith('philo:'))throw Error('Unsupported native corpus.');
 const key=file.id+'|'+file.url+'|'+file.sha256+'|'+(file.gitBlob||'');
 if(!cache.has(key))cache.set(key,(async()=>{
  const r=await fetchImpl(file.url);if(!r.ok)throw Error('Native source HTTP '+r.status);
  const bytes=await r.arrayBuffer();if(!globalThis.crypto?.subtle)throw Error('Secure SHA verification unavailable.');
  const hex=buffer=>Array.from(new Uint8Array(buffer),x=>x.toString(16).padStart(2,'0')).join('');
  const sha=hex(await crypto.subtle.digest('SHA-256',bytes));if(sha!==file.sha256)throw Error('Pinned source SHA-256 mismatch.');
  if(file.gitBlob){const header=new TextEncoder().encode('blob '+bytes.byteLength+'\0'),framed=new Uint8Array(header.length+bytes.byteLength);framed.set(header);framed.set(new Uint8Array(bytes),header.length);if(hex(await crypto.subtle.digest('SHA-1',framed))!==file.gitBlob)throw Error('Pinned source Git blob mismatch.');}
  return parseNativeRows(new TextDecoder().decode(bytes));
 })().catch(e=>{cache.delete(key);throw e}));
 return cache.get(key);
}
