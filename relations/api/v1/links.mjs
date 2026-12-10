/** Public access to unmodified LINKS replay. Ranking totals are original Float64;
 * witness extraction reproduces upstream features, not a second scoring model. */
export const VERSION='RF-LINKS-BROWSER/0.1.0';
export const LABELS={LEMMA:'Same word (names included)',ROOT:'Same root',OPP:'Opposed roots',FIELD:'Meaning subdomain',PAIR:'Two roots together',SPAN:'Roots across adjacent verses',RECIP:'Reciprocal construction',F_SAME:'Same verb–argument frame',F_NEGATE:'Frame: polarity changed',F_EXCHANGE:'Frame: role exchanged',F_VOICE:'Frame: voice changed',F_OPPOSE:'Frame: opposed verb'};
const json=x=>JSON.stringify(x),key=p=>json(p),cmp=(a,b)=>a<b?-1:a>b?1:0;
const sorted=s=>[...s].sort(cmp),inter=(a,b)=>new Set([...a].filter(x=>b.has(x))),union=(a,b)=>new Set([...a,...b]);
const round=(x,n)=>Math.round(x*10**n)/10**n;
export function addressValue(s){if(!/^\d+:\d+$/.test(s))throw Error('Use a chapter:verse address');const[c,v]=s.split(':').map(Number);return c*1000+v}
export function selectAddresses(available,input){
 const q=input.trim().replace(/[–—]/g,'-');if(!q||q.toLowerCase()==='all')return [...available];
 const result=new Set();for(const part of q.split(',')){
  const p=part.trim();if(/^\d+$/.test(p)){for(const x of available)if(x.split(':')[0]===String(Number(p)))result.add(x);continue}
  const ends=p.split('-');if(ends.length>2)throw Error('Use one verse, a range, chapter or all');
  const lo=addressValue(ends[0]),hi=ends.length===1?lo:addressValue(ends[1].includes(':')?ends[1]:ends[0].split(':')[0]+':'+ends[1]);
  if(hi<lo)throw Error('The end precedes the start');for(const x of available)if(addressValue(x)>=lo&&addressValue(x)<=hi)result.add(x);
 }
 if(!result.size)throw Error('No addressed verses in this source; edition omissions are not silently substituted');return available.filter(x=>result.has(x));
}
export async function sha256(bytes){return [...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))].map(x=>x.toString(16).padStart(2,'0')).join('')}
export async function unpack(meta,base=location.origin){
 const response=await fetch(new URL(meta.url,base));if(!response.ok)throw Error(`${response.status}: ${meta.url}`);const packed=await response.arrayBuffer();
 if(packed.byteLength!==meta.bytes||await sha256(packed)!==meta.sha256)throw Error('Packed source integrity failed: '+meta.url);
 if(!globalThis.DecompressionStream)throw Error('This browser needs gzip DecompressionStream support');
 const raw=await new Response(new Blob([packed]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
 if(raw.byteLength!==meta.decodedBytes||await sha256(raw)!==meta.decodedSha256)throw Error('Decoded source integrity failed: '+meta.url);return raw;
}
export function pairs(roots){const s=new Set();for(let i=0;i<roots.length;i++)for(let j=i+1;j<roots.length;j++)s.add(key([roots[i],roots[j]]));return s}
function spread(verses,i){const a=new Set(verses[i].lex.ROOT),b=new Set([...(verses[i-1]?.lex.ROOT||[]),...(verses[i+1]?.lex.ROOT||[])]),s=new Set();for(const x of a)for(const y of b)if(!a.has(y))s.add(key([x,y].sort(cmp)));return s}
export function witness(manifest,xbook,xi,ybook,yi){
 const x=xbook.verses[xi],y=ybook.verses[yi],out={};
 for(const kind of ['LEMMA','ROOT','FIELD']){const sh=sorted(inter(new Set(x.lex[kind]),new Set(y.lex[kind])));if(sh.length)out[kind]=sh.map(f=>({item:f,x:x.forms[kind][f],y:y.forms[kind][f],rarity:round(Math.log(manifest.featureVerseCount/manifest.featureDf[kind][f]),2)}))}
 const px=pairs(x.lex.ROOT),py=pairs(y.lex.ROOT),sx=spread(xbook.verses,xi),sy=spread(ybook.verses,yi),parse=s=>sorted(s).map(JSON.parse);
 const sh=inter(px,py);if(sh.size)out.PAIR=parse(sh);
 const xs=inter(sx,union(py,sy)),ys=inter(px,sy);if(xs.size||ys.size)out.SPAN={spread_in_x:parse(xs),spread_in_y:parse(ys)};
 const rc=[];for(const[v1,p1]of x.reciprocal)for(const[v2,p2]of y.reciprocal)if(v1===v2)rc.push({verb:v1,label:p1===p2?'same':'negated',x_negated:p1,y_negated:p2});if(rc.length)out.RECIP=rc;
 const op=[];for(const a of x.lex.ROOT)for(const b of y.lex.ROOT)if(manifest.opposition[a]?.includes(b))op.push({x:x.forms.ROOT[a],y:y.forms.ROOT[b],roots:[a,b]});if(op.length)out.OPP=op;
 const fr=[];for(const f of x.frames)for(const g of y.frames){const[v1,r1,a1,p1,z1]=f,[v2,r2,a2,p2,z2]=g;if(a1!==a2)continue;let t=null,changed=[];
 if(v1===v2&&r1===r2&&p1===p2&&z1===z2)t='F_SAME';
 else if(v1===v2&&r1===r2&&z1===z2&&p1!==p2){t='F_NEGATE';changed=['polarity']}
 else if(v1===v2&&r1!==r2&&p1===p2){t='F_EXCHANGE';changed=z1===z2?['role']:['role','voice']}
 else if(v1===v2&&r1===r2&&p1===p2&&z1!==z2){t='F_VOICE';changed=['voice']}
 else if(manifest.opposition[v1]?.includes(v2)&&r1===r2){t='F_OPPOSE';changed=['verb to its opposite']}
 if(t)fr.push({transform:t,x:f,y:g,kept:['verb','role','argument','polarity','voice'].filter((_,i)=>f[i]===g[i]),changed});
 }if(fr.length)out.FRAME=fr;return out;
}
export class LinksReader{
 constructor(manifest,base=location.origin){this.manifest=manifest;this.base=base;this.cache=new Map();this.used=new Map()}
 book(code){const b=this.manifest.books.find(x=>x.code===code);if(!b)throw Error('Book outside replay');return b}
 async payload(meta){if(!this.cache.has(meta.url))this.cache.set(meta.url,unpack(meta,this.base).then(b=>{this.used.set(meta.url,{url:meta.url,sha256:meta.sha256,decodedSha256:meta.decodedSha256});return b}).catch(e=>{this.cache.delete(meta.url);throw e}));return this.cache.get(meta.url)}
 async features(code){const b=this.book(code);return JSON.parse(new TextDecoder().decode(await this.payload(b.features)))}
 async row(code,ref){const b=this.book(code),index=b.verses.indexOf(ref);if(index<0)throw Error('Verse has no feature row in this edition');const c=b.chunks.find(c=>index>=c.first&&index<c.first+c.rows),raw=await this.payload(c),size=c.rows*c.columns,row=index-c.first;
 const channels={};c.float32Channels.forEach((k,i)=>channels[k]=new Float32Array(raw,i*size*4+row*c.columns*4,c.columns));
 c.float64Channels.forEach((k,i)=>channels[k]=new Float64Array(raw,c.float32Channels.length*size*4+i*size*8+row*c.columns*8,c.columns));channels.direct=channels.directRaw.map(x=>x/this.manifest.medianDirect);channels.context=channels.contextRaw.map(x=>x/this.manifest.medianDirect);return {code,ref,channels,chunk:c};}
 rank(row,j,mode='context'){const a=row.channels[mode+'Raw'];return 1+a.reduce((s,x)=>s+(x>a[j]?1:0),0)}
 candidates(row,mode='context',targets=this.manifest.revelationVerses,limit=20){const ids=new Set(targets);return this.manifest.revelationVerses.map((ref,j)=>({ref,j,score:row.channels[mode][j],rank:this.rank(row,j,mode)})).filter(x=>ids.has(x.ref)&&x.score>0).sort((a,b)=>row.channels[mode+'Raw'][b.j]-row.channels[mode+'Raw'][a.j]||a.j-b.j).slice(0,limit)}
 contributions(row,j){const d={};for(const k of this.manifest.kinds)if(row.channels[k][j]>0)d[k]=round(row.channels[k][j],3);return {direct:d,local_context:round(row.channels.local_context[j],3),global_context:round(row.channels.global_context[j],3),S_over_median_direct:round(row.channels.context[j],3)}}
 async inspect(code,ref,target){const [row,xb,yb]=await Promise.all([this.row(code,ref),this.features(code),this.features('REV')]),j=this.manifest.revelationVerses.indexOf(target);if(j<0)throw Error('Target outside Revelation feature verses');const xi=xb.verses.findIndex(v=>v.ref===ref),yi=yb.verses.findIndex(v=>v.ref===target);return {anchor:[code,ref],target,witness:witness(this.manifest,xb,xi,yb,yi),contributions:this.contributions(row,j),direct:row.channels.direct[j],context:row.channels.context[j],directRank:this.rank(row,j,'direct'),contextRank:this.rank(row,j,'context'),anchorText:xb.verses[xi].text,targetText:yb.verses[yi].text}}
}
