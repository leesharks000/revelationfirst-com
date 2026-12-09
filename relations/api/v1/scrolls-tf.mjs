// Original-node/annotation bridge. Slot positions are not character offsets into readable text.
const cache=new Map(),lookups=new WeakMap();
function consent(noncommercial){if(noncommercial!==true)throw Error('Enable noncommercial research access for the CC BY-NC original annotation bridge.');}
export async function loadScrollsTF(index,collectionId,{noncommercial=false,fetchImpl=globalThis.fetch}={}){
 consent(noncommercial);const file=index.collections.find(c=>c.id===collectionId);if(!file)throw Error('Collection absent from TF bridge.');
 const key=file.id+'|'+file.sha256+'|'+file.url;
 if(!cache.has(key))cache.set(key,(async()=>{const r=await fetchImpl(file.url);if(!r.ok)throw Error('TF bridge HTTP '+r.status);const bytes=await r.arrayBuffer();if(!globalThis.crypto?.subtle)throw Error('Secure SHA verification unavailable.');const hex=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');if(hex!==file.sha256)throw Error('TF bridge SHA-256 mismatch.');const data=JSON.parse(new TextDecoder().decode(bytes));if(data.schema!=='RF-SCROLLS-TF-ROWS/1'||data.collection.id!==file.id||data.collection.sha256!==file.sourceSha256)throw Error('TF collection/source identity mismatch.');return data;})().catch(e=>{cache.delete(key);throw e}));
 return cache.get(key);
}
export function attachScrollsTF(selection,shard,{noncommercial=false}={}){
 consent(noncommercial);
 if(selection.collectionId!==shard.collection.id||selection.sourceSha256!==shard.collection.sha256)throw Error('Readable text and TF bridge source differ.');
 if(!lookups.has(shard)){
  const map=new Map();for(const row of shard.rows){if(!Array.isArray(row)||row.length!==6||map.has(row[0]))throw Error('Malformed/duplicate TF row.');map.set(row[0],row);}lookups.set(shard,map);
 }
 const byLine=lookups.get(shard);
 const rows=selection.rows.map(row=>{
  const native=byLine.get(row.line);if(!native)throw Error('Readable row absent from original-node bridge.');
  const [physical,lineNode,fragmentNode,scrollNode,slots,features]=native;
  const members=new Set();for(const [a,b] of slots){if(!Number.isSafeInteger(a)||a<1||b<a||b-a>100000)throw Error('Invalid original slot range.');for(let s=a;s<=b;s++)members.add(s);}
  for(const [feature,runs] of Object.entries(features)){
   if(!['rec','unc','cor','alt','rem'].includes(feature))throw Error('Unknown sign annotation channel.');
   for(const [a,b,value] of runs){if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<1||!({rec:[1],unc:[1,2,3,4],cor:[1,2,3],alt:[1],rem:[1,2]})[feature].includes(value)||b<a||b-a>100000)throw Error('Invalid feature run.');for(let s=a;s<=b;s++)if(!members.has(s))throw Error('Annotation is outside the original line slots.');}
  }
  return {...row,tf:{lineNode,fragmentNode,scrollNode,signSlotRanges:slots,features,standing:'Direct original sign flags; absolute TF slots, not readable-text character offsets.'}};
 });
 return {...selection,rows,annotationStanding:'Original sign flags and verified TF parent nodes attached; source labels and readable text remain unchanged.'};
}
