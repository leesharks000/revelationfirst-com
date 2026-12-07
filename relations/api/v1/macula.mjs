// Independent annotation seat. No inferred lemma substitution for other corpora.
import {tokens} from './text.mjs';
export const SEAT={
  "schema": "RF-ANNOTATION-SEAT/1",
  "id": "macula-greek-nestle1904",
  "sourceCommit": "bb9ae0e293d08e107b0f12eb0b51258dabebc863",
  "sourceRepository": "leesharks000/alexanarch",
  "file": "data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv",
  "sha256": "c7cf33b8273c0f549e3582d1610603c86210c18e1f245bb80a69281622385fa5",
  "url": "https://raw.githubusercontent.com/leesharks000/alexanarch/bb9ae0e293d08e107b0f12eb0b51258dabebc863/data/corpora/macula-greek-nestle1904/original/macula-greek-Nestle1904.tsv",
  "upstream": "https://github.com/Clear-Bible/macula-greek/tree/8423afe47b9e8f24b7772e808af45c7159a6fe7e",
  "license": "MACULA Greek Linguistic Datasets © 2022–2024 Biblica, Inc., CC BY 4.0",
  "licenseUrl": "https://creativecommons.org/licenses/by/4.0/",
  "language": "grc",
  "edition": "Nestle 1904; separate annotation seat; word ids and morphology retained",
  "standing": "Adapter for NT only; explicit MACULA token coordinates. Full source hash verification required for browser ingestion."
};
const nt=Array.from({length:27},(_,i)=>String(i+40));
const names=['Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians','2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon','Hebrews','James','1 Peter','2 Peter','1 John','2 John','3 John','Jude','Revelation'];
export const bookCodes=Object.fromEntries(names.map((n,i)=>['work:'+encodeURIComponent(n),nt[i]]));
export function parseMacula(raw){const lines=raw.split(/\r?\n/),header=lines[0].replace(/^\uFEFF/,'').split('\t'),ix=Object.fromEntries(header.map((k,i)=>[k,i]));for(const k of ['xml:id','ref','text','lemma','morph','role','class'])if(ix[k]===undefined)throw Error('Missing MACULA column '+k);const out=new Map(),seen=new Set(),bad=[],codeMap=new Map();for(let i=1;i<lines.length;i++){if(!lines[i].trim())continue;const a=lines[i].split('\t'),g=k=>a[ix[k]]||'',m=g('ref').match(/^(\S+) (\d+):(\d+)!(\d+)$/);const idBook=g('xml:id').match(/^n(\d{2})\d+$/)?.[1];if(!m||!nt.includes(idBook)||seen.has(g('xml:id'))||(codeMap.has(idBook)&&codeMap.get(idBook)!==m[1])){bad.push(i+1);continue}seen.add(g('xml:id'));codeMap.set(idBook,m[1]);const form=tokens(g('text')),lemma=tokens(g('lemma'));const t={tokenId:g('xml:id'),ref:m[1]+' '+m[2]+':'+m[3],line:i+1,ordinal:+m[4],coord:+m[2]*100000+(+m[3]),form:form.length===1?form[0]:null,lemma:lemma.length===1?lemma[0]:null,morph:g('morph'),role:g('role'),class:g('class')};if(!out.has(idBook))out.set(idBook,[]);out.get(idBook).push(t)}return {books:out,bookLabels:Object.fromEntries(codeMap),badRows:bad,rows:seen.size,columns:header}}
function range(s){const m=s?.trim().match(/^(\d+):(\d+)(?:\s*[-–—]\s*(?:(\d+):)?(\d+))?$/);if(!m)throw Error('MACULA requires explicit chapter:verse address');const a=+m[1]*100000+(+m[2]),b=+(m[3]||m[1])*100000+(+(m[4]||m[2]));if(b<a)throw Error('Reversed range');return [a,b]}
export function selectMacula(data,workId,address){const b=bookCodes[workId];if(!b)throw Error('No MACULA annotation seat for this work');const [a,z]=range(address),rows=(data.books.get(b)||[]).filter(t=>t.coord>=a&&t.coord<=z);if(!rows.length)throw Error('MACULA address not found: '+workId+' '+address);return rows.map((t,index)=>({...t,index}))}
let pending;
export async function loadMacula(){if(!pending)pending=(async()=>{const r=await fetch(SEAT.url);if(!r.ok)throw Error('MACULA HTTP '+r.status);const bytes=await r.arrayBuffer();if(!globalThis.crypto?.subtle)throw Error('Secure context required');const sha=Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',bytes)),x=>x.toString(16).padStart(2,'0')).join('');if(sha!==SEAT.sha256)throw Error('MACULA source hash mismatch');const d=parseMacula(new TextDecoder().decode(bytes));if(d.badRows.length)throw Error('Unparsed or duplicate MACULA rows: '+d.badRows.length);if(d.books.size!==27)throw Error('Expected 27 annotation books; got '+d.books.size);return d})().catch(e=>{pending=null;throw e});return pending}
export function annotationIdentity(){return {...SEAT}}
