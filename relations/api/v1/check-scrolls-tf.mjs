import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import {webcrypto} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {parseNativeRows} from './native-mapping.mjs';
import {loadScrollsTF,attachScrollsTF} from './scrolls-tf.mjs';
if(!globalThis.crypto)globalThis.crypto=webcrypto;
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../../..'),args=process.argv.slice(2),at=args.indexOf('--flat-dir');assert(at>=0&&args[at+1]);const flatdir=path.resolve(args[at+1]);
const index=JSON.parse(fs.readFileSync(path.join(root,'relations/api/v1/scrolls-tf-bridge.json')));let network=0,rowsJoined=0,gates=0;const flags={rec:0,unc:0,cor:0,alt:0,rem:0};const nodes=new Set();
const fetchImpl=async url=>{network++;const b=fs.readFileSync(path.join(root,url));return {ok:true,arrayBuffer:async()=>b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength)};};
for(const c of index.collections){
 const before=network;await assert.rejects(loadScrollsTF(index,c.id,{fetchImpl}),/noncommercial/);assert.equal(network,before);gates++;
 const shard=await loadScrollsTF(index,c.id,{noncommercial:true,fetchImpl});const rows=parseNativeRows(fs.readFileSync(path.join(flatdir,path.basename(c.id)),'utf8'));
 const selection={collectionId:c.id,sourceSha256:c.sourceSha256,rows},result=attachScrollsTF(selection,shard,{noncommercial:true});assert.equal(result.rows.length,rows.length);
 result.rows.forEach((row,i)=>{assert.equal(row.text,rows[i].text);assert.equal(row.ref,rows[i].ref);assert.equal(row.line,rows[i].line);assert(!nodes.has(row.tf.lineNode));nodes.add(row.tf.lineNode);for(const [name,runs] of Object.entries(row.tf.features))for(const [a,b] of runs)flags[name]+=b-a+1;});rowsJoined+=rows.length;
 const warm=network;await assert.rejects(loadScrollsTF(index,c.id,{fetchImpl}),/noncommercial/);assert.equal(network,warm);gates++;
 assert.throws(()=>attachScrollsTF(selection,shard),/noncommercial/);assert.throws(()=>attachScrollsTF({...selection,sourceSha256:'wrong'},shard,{noncommercial:true}),/source differ/);gates+=2;
 const missing={...shard,rows:shard.rows.slice(1)};assert.throws(()=>attachScrollsTF({...selection,rows:[rows[0]]},missing,{noncommercial:true}),/absent/);gates++;
 const corrupted=structuredClone(shard);corrupted.rows[0][5]={rec:[[1430242,1430242,1]]};assert.throws(()=>attachScrollsTF({...selection,rows:[rows[0]]},corrupted,{noncommercial:true}),/outside/);gates++;
}
assert.equal(rowsJoined,52878);assert.deepEqual(flags,index.counts.directFlaggedSigns);assert.equal(index.omittedLines.length,17);assert(index.omittedLines.every(x=>x.state==='not-emitted-whitespace-only'));assert.equal(index.sharedFlatUnitLabels.length,3);assert.equal(Object.keys(index.reusedRawScrollLabels).length,4);
const bad=structuredClone(index);bad.collections[0].sha256='0'.repeat(64);await assert.rejects(loadScrollsTF(bad,bad.collections[0].id,{noncommercial:true,fetchImpl}),/SHA-256 mismatch/);gates++;
const result={schema:'RF-SCROLLS-TF-CONTROLS/1',release:'0.12.19',status:'passed',checks:{readableRowsJoined:rowsJoined,uniqueOriginalLineNodes:nodes.size,sourceFlaggedSignTotals:flags,whitespaceOnlyOriginalLinesRetained:17,sharedFlatUnitGroupsRetainingSeparateNodes:3,reusedRawScrollLabelsRetainingSeparateNodes:4,negativeAndConsentControls:gates,readableTextAndReferencesUnchanged:true},standing:'Actual pinned flat bytes and hash-verified annotation shards exercised through source loader and attachment API. No browser or manuscript-image verification; synthetic corruptions are rejection controls, not literary observations.',newPassageRecords:0,newMethodsObservations:0};const output=path.join(root,'relations/api/v1/scrolls-tf-controls.json'),text=JSON.stringify(result)+'\n';if(args.includes('--check'))assert.equal(fs.readFileSync(output,'utf8'),text);else fs.writeFileSync(output,text);console.log(text.trim());
