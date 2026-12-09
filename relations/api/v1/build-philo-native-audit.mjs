// Full pinned Philo-seat audit. Source files are inputs, not newly authored texts.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';
import { nativeTextSelection } from './native-text.mjs';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../../..');
const args=process.argv.slice(2),check=args.includes('--check');
const where=args.indexOf('--source-dir');
if(where<0||!args[where+1])throw Error('Pass --source-dir with the 31 pinned Philo text files (basename filenames).');
const sourceDir=path.resolve(args[where+1]);
const sha=(data,kind='sha256')=>crypto.createHash(kind).update(data).digest('hex');
const blob=data=>sha(Buffer.concat([Buffer.from(`blob ${data.length}\0`),data]),'sha1');
const catalogPath='relations/api/v1/text-catalog.json',selectorPath='relations/api/v1/native-text.mjs';
assert.equal(blob(fs.readFileSync(path.join(root,catalogPath))),'7e0274bcf8536fbaf9a55eae42d72b701a17e824');
assert.equal(blob(fs.readFileSync(path.join(root,selectorPath))),'a18c3fa793e94dc11191add87423a6f564182dd1');
const catalog=JSON.parse(fs.readFileSync(path.join(root,catalogPath),'utf8'));
const files=catalog.files.filter(x=>x.seat==='philo');assert.equal(files.length,31);
const results=[],controls=[];
for(const file of files){
 const raw=fs.readFileSync(path.join(sourceDir,path.basename(file.file)));
 assert.equal(sha(raw),file.sha256,file.id+' SHA256');
 const physical=raw.toString('utf8').split('\n'),rows=[],bad=[];
 for(let i=0;i<physical.length;i++){
  if(!physical[i].trim())continue;
  const tab=physical[i].indexOf('\t');
  if(tab<1){bad.push({line:i+1,raw:physical[i],reason:'missing-tab'});continue;}
  const ref=physical[i].slice(0,tab),text=physical[i].slice(tab+1),m=ref.match(/\s(\d+)$/);
  if(!m||!text.trim()){bad.push({line:i+1,ref,reason:'unparsed-section-or-empty-text'});continue;}
  rows.push({line:i+1,ref,text,number:+m[1]});
 }
 assert.equal(bad.length,0,file.id+' rejected native rows');assert(rows.length>0);
 let segment=0,previous=null;const segments=[],byNumber=new Map(),byRaw=new Map();
 for(const row of rows){
  if(previous===null||row.number<previous){segment++;segments.push({ordinal:segment,startLine:row.line,firstSection:row.number,lastSection:row.number,endLine:row.line,rows:0});}
  row.segment=segment;previous=row.number;const s=segments.at(-1);s.lastSection=row.number;s.endLine=row.line;s.rows++;
  if(!byNumber.has(row.number))byNumber.set(row.number,[]);byNumber.get(row.number).push(row);
  if(!byRaw.has(row.ref))byRaw.set(row.ref,[]);byRaw.get(row.ref).push(row);
 }
 const duplicateLabels=[...byRaw].filter(([,rs])=>rs.length>1).map(([ref,rs])=>({ref,occurrences:rs.map(r=>({line:r.line,segment:r.segment}))}));
 const ambiguousSections=[...byNumber].filter(([,rs])=>rs.length>1).map(([number,rs])=>({number,occurrences:rs.map(r=>({line:r.line,segment:r.segment,ref:r.ref}))}));
 const segmentControls=[];
 for(const s of segments){
  const query=`segment ${s.ordinal}:${s.firstSection}-${s.lastSection}`;
  const selected=nativeTextSelection(rows,file,query);
  const expected=rows.filter(r=>r.segment===s.ordinal&&r.number>=s.firstSection&&r.number<=s.lastSection);
  assert.deepEqual(selected.map(r=>r.line),expected.map(r=>r.line),file.id+' '+query);
  assert.equal(selected.length,s.rows);
  const one=`segment ${s.ordinal}:${s.firstSection}`;
  const first=nativeTextSelection(rows,file,one);assert(first.length>=1&&first.every(r=>r.segment===s.ordinal&&r.number===s.firstSection));
  segmentControls.push({query,selectedRows:selected.length,firstLine:selected[0].line,lastLine:selected.at(-1).line,firstSectionQuery:one,status:'passed'});
 }
 const sample=ambiguousSections[0];
 if(sample){
  const selected=nativeTextSelection(rows,file,String(sample.number));
  assert.deepEqual(selected.map(r=>r.line),sample.occurrences.map(r=>r.line));
  controls.push({fileId:file.id,kind:'ambiguous-bare-section',query:String(sample.number),returnedRows:selected.map(r=>({line:r.line,segment:r.segment})),status:'ambiguity-retained-not-silently-collapsed'});
 }
 const n=rows[0].number;
 assert.throws(()=>nativeTextSelection(rows,file,`${n+1}-${n}`),/Invalid section range/);
 results.push({id:file.id,workId:file.workId,file:file.file,url:file.url,gitBlob:blob(raw),sha256:sha(raw),bytes:raw.length,rows:rows.length,parsedRows:rows.length,rejectedRows:bad.length,distinctRawRefs:byRaw.size,segments,duplicateLabels,ambiguousSections,segmentControls,standing:'Observed physical segments, not independently established canonical book identities. Section labels are from the pinned seat; no cross-edition alignment inferred.'});
}
const summary={files:results.length,rows:results.reduce((a,x)=>a+x.rows,0),sha256VerifiedFiles:results.length,gitBlobComputedFiles:results.length,physicalSegments:results.reduce((a,x)=>a+x.segments.length,0),multiSegmentFiles:results.filter(x=>x.segments.length>1).length,filesWithDuplicateRawLabels:results.filter(x=>x.duplicateLabels.length).length,duplicateRawLabels:results.reduce((a,x)=>a+x.duplicateLabels.length,0),ambiguousBareSectionNumbers:results.reduce((a,x)=>a+x.ambiguousSections.length,0),rejectedRows:results.reduce((a,x)=>a+x.rejectedRows,0),fullSegmentSelectionControls:results.reduce((a,x)=>a+x.segmentControls.length,0),firstSectionSelectionControls:results.reduce((a,x)=>a+x.segmentControls.length,0),invalidRangeControls:results.length};
const result={schema:'revelationfirst.philo-native-audit.v1',release:'0.12.13',sourceCommit:catalog.sourceCommit,catalogBlob:'7e0274bcf8536fbaf9a55eae42d72b701a17e824',selectorBlob:'a18c3fa793e94dc11191add87423a6f564182dd1',standing:'All 31 catalogued Philo files audited against pinned SHA256 values and the actual native selector. This closes the file-audit tranche, not canonical book/edition mapping, passage evidence or live browser acceptance. No source text is redistributed in this result.',files:results,ambiguityControls:controls,summary,remaining:['Canonical book identity behind physical segment ordinals','Independent edition/manuscript crosswalks and unresolved relation loci','Live browser/hash/mobile native passage and source retrieval','Scrolls fragment-native addressing and noncommercial route remain separate tasks']};
const output=path.join(root,'relations/api/v1/philo-native-audit.json');const rendered=JSON.stringify(result)+'\n';
if(check)assert.equal(fs.readFileSync(output,'utf8'),rendered,'saved audit differs');else fs.writeFileSync(output,rendered);
console.log(JSON.stringify({status:check?'verified':'built',summary}));
