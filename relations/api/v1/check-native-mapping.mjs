// Controls against actual pinned corpus bytes, not synthetic literary observations.
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {webcrypto} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {parseNativeRows,parseScrollAddress,selectPhilo,selectScrolls,scrollCollections,loadNativeFile} from './native-mapping.mjs';
if(!globalThis.crypto)globalThis.crypto=webcrypto;
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../../..'),args=process.argv.slice(2);
const option=name=>{const i=args.indexOf(name);assert(i>=0&&args[i+1],name+' required');return path.resolve(args[i+1]);};
const inputs=option('--input-dir'),philoDir=option('--philo-text-dir');
const map=JSON.parse(fs.readFileSync(path.join(root,'relations/api/v1/philo-book-map.json'))),index=JSON.parse(fs.readFileSync(path.join(root,'relations/api/v1/scrolls-native-index.json')));
const counters={philoFiles:0,philoFullBookSelections:0,philoEndpointSelections:0,philoRowsSelected:0,ambiguousBookRequestsRejected:0,scrollCollections:0,scrollSourceUnitsSelected:0,scrollEndpointSelections:0,scrollRowsSelected:0,complexUnitLabelsPreserved:0,negativeControls:0,hashVerifiedLoads:0};
let calls=0;
function fetcher(bytes){return async()=>{calls++;return {ok:true,arrayBuffer:async()=>bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength)}};}
for(const f of map.files){
 const bytes=fs.readFileSync(path.join(philoDir,path.basename(f.file))),rows=await loadNativeFile(f,{fetchImpl:fetcher(bytes)});counters.hashVerifiedLoads++;
 assert.deepEqual(rows,parseNativeRows(bytes.toString()));counters.philoFiles++;
 for(const b of f.books){
  const selected=selectPhilo(rows,f,map,{book:b.xmlBook});assert.equal(selected.rows.length,b.rows);assert.equal(selected.rows[0].line,b.firstLine);assert.equal(selected.rows.at(-1).line,b.lastLine);counters.philoFullBookSelections++;counters.philoRowsSelected+=selected.rows.length;
  for(const section of [b.firstSection,b.lastSection]){const got=selectPhilo(rows,f,map,{book:b.xmlBook,range:String(section)});assert.equal(got.rows.length,1);assert.equal(got.rows[0].cts,f.ctsEdition+':'+(b.xmlBook===null?'':b.xmlBook+'.')+section);counters.philoEndpointSelections++;}
 }
 if(f.books.length>1){assert.throws(()=>selectPhilo(rows,f,map,{range:'1'}),/explicit book/);counters.ambiguousBookRequestsRejected++;}
 assert.throws(()=>selectPhilo(rows,f,map,{book:'99',range:'1'}),/No such book/);assert.throws(()=>selectPhilo(rows,f,map,{book:f.books[0].xmlBook,range:'2-1'}),/Invalid native/);assert.throws(()=>selectPhilo(rows,{...f,sha256:'bad'},map,{book:f.books[0].xmlBook,range:'1'}),/edition\/hash mismatch/);counters.negativeControls+=3;
}
assert.throws(()=>scrollCollections(index),/noncommercial/);counters.negativeControls++;
for(const f of scrollCollections(index,{noncommercial:true})){
 const bytes=fs.readFileSync(path.join(inputs,'dss',path.basename(f.file))),before=calls;
 await assert.rejects(loadNativeFile(f,{fetchImpl:fetcher(bytes)}),/noncommercial/);assert.equal(calls,before);counters.negativeControls++;
 const rows=await loadNativeFile(f,{noncommercial:true,fetchImpl:fetcher(bytes)});counters.hashVerifiedLoads++;const selectedPhysical=new Set();
 for(const d of f.documents)for(const u of d.units){
  const got=selectScrolls(rows,f,{document:d.label,unit:u.label});assert.equal(got.rows.length,u.rows);for(const r of got.rows){assert(!selectedPhysical.has(r.line));selectedPhysical.add(r.line);const a=parseScrollAddress(r.ref);assert.equal(a.document,d.label);assert.equal(a.unit,u.label);assert.equal(a.nativeLine,r.nativeLine);}
  counters.scrollSourceUnitsSelected++;counters.scrollRowsSelected+=got.rows.length;if(!/^f?\d+$/.test(u.label))counters.complexUnitLabelsPreserved++;
  for(const r of [got.rows[0],got.rows.at(-1)]){const one=selectScrolls(rows,f,{document:d.label,unit:u.label,range:String(r.nativeLine)});assert.equal(one.rows.length,1);assert.equal(one.rows[0].line,r.line);counters.scrollEndpointSelections++;}
 }
 assert.equal(selectedPhysical.size,rows.length);assert.equal(rows.length,f.rows);counters.scrollCollections++;
 // A successful cache fill never removes the opt-in requirement.
 const warm=calls;await assert.rejects(loadNativeFile(f,{fetchImpl:fetcher(bytes)}),/noncommercial/);assert.equal(calls,warm);counters.negativeControls++;
 const first=f.documents[0];assert.throws(()=>selectScrolls(rows,f,{document:first.label,unit:'__not-a-source-unit__'}),/Exact source-unit/);counters.negativeControls++;
}
const fake={id:'dss:fixture',documents:[{label:'4Qfixture',units:[{label:'f1+2',rows:2,runs:[[1,0,1],[2,2,1]]}]}]};
const fixture=parseNativeRows('4Qfixture f1+2:0\t[א]\n4Qfixture f1+2:2\tב\n');
assert.deepEqual(selectScrolls(fixture,fake,{document:'4Qfixture',unit:'f1+2',range:'0-2'}).missingNativeLines,[1]);assert.throws(()=>selectScrolls(fixture,fake,{document:'4Qfixture',unit:'f1',range:'0'}),/Exact source-unit/);counters.negativeControls++;
await assert.rejects(loadNativeFile({...map.files[0],sha256:'0'.repeat(64)},{fetchImpl:fetcher(Buffer.from('corrupt'))}),/SHA-256 mismatch/);counters.negativeControls++;
assert.equal(counters.philoRowsSelected,7901);assert.equal(counters.scrollRowsSelected,52878);assert.equal(counters.scrollSourceUnitsSelected,index.counts.sourceUnits);
const result={schema:'RF-NATIVE-MAPPING-CONTROLS/1',release:'0.12.18',status:'passed',standing:'Actual pinned-file addressing, source-hash and access-gate engineering controls; the tiny gap fixture is synthetic and supplies no literary evidence. No live-browser or cross-edition acceptance claimed.',counters,newPassageRecords:0,newMethodsObservations:0};
const out=path.join(root,'relations/api/v1/native-mapping-controls.json'),text=JSON.stringify(result)+'\n';
if(args.includes('--check'))assert.equal(fs.readFileSync(out,'utf8'),text);else fs.writeFileSync(out,text);
console.log(JSON.stringify(result));
