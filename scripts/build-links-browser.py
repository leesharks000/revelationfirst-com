#!/usr/bin/env python3
"""Replay unmodified LINKS and package browser measurements with source witnesses.

Float64 direct/context totals preserve original ranking. Per-kind displays are
Float32 exports of the original contributions; no scorer or weight is changed.
"""
import argparse,collections,gzip,hashlib,json,os,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
MACULA_SHA='c7cf33b8273c0f549e3582d1610603c86210c18e1f245bb80a69281622385fa5'
SOURCES=['unfolding/notebook/work/instrument/links2.py','unfolding/notebook/work/instrument/items.py','unfolding/notebook/work/instrument/relations.py','unfolding/notebook/work/custody/root/root2.py','unfolding/notebook/scripts/rel.py','unfolding/notebook/work/paths.py']
NAMES=['Matthew','Mark','Luke','John','Acts','Romans','1 Corinthians','2 Corinthians','Galatians','Ephesians','Philippians','Colossians','1 Thessalonians','2 Thessalonians','1 Timothy','2 Timothy','Titus','Philemon','Hebrews','James','1 Peter','2 Peter','1 John','2 John','3 John','Jude','Revelation']
def sha(b):return hashlib.sha256(b).hexdigest()
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def build(macula,source_commit,chunk_rows=128):
 assert sha(macula.read_bytes())==MACULA_SHA,'Wrong MACULA source'
 hashes={p:sha((ROOT/p).read_bytes()) for p in SOURCES}
 os.environ['MACULA_TSV']=str(macula);sys.path.insert(0,str(ROOT/'unfolding/notebook/work/instrument'))
 import items
 items.TSV=macula
 start=time.monotonic();import links2 as L
 import numpy as np
 print('Unmodified LINKS replay',L.VERSION,L.N,len(L.RV),'seconds',round(time.monotonic()-start,1),flush=True)
 out=ROOT/'relations/measure/data';out.mkdir(parents=True,exist_ok=True)
 def packed(name,raw):
  b=gzip.compress(raw,compresslevel=7,mtime=0);p=out/name;p.write_bytes(b)
  return {'url':'/'+str(p.relative_to(ROOT)),'sha256':sha(b),'decodedSha256':sha(raw),'bytes':len(b),'decodedBytes':len(raw),'encoding':'gzip'}
 text=items.text(set(L.ORDER));f32=list(L.KINDS)+['local_context','global_context'];books=[];features={};max_error=0.0
 def feature(k):
  return {'ref':k[1],'text':text.get(k,''),'lex':{kind:sorted(L.lex[kind].get(k,())) for kind in ['LEMMA','ROOT','FIELD']},'forms':{kind:{str(item):forms for (typ,item),forms in L.form[k].items() if typ==kind} for kind in ['LEMMA','ROOT','FIELD']},'frames':[list(f) for f in sorted(L.R.FRAMES.get(k,()))],'reciprocal':[list(f) for f in sorted(L.RECIP.get(k,()))]}
 for bk,name in zip(L.ORDER,NAMES):
  indices=[i for i,k in enumerate(L.NT) if k[0]==bk];keys=[L.NT[i] for i in indices];chunks=[]
  for start_ in range(0,len(indices),chunk_rows):
   ii=indices[start_:start_+chunk_rows];count=len(ii)*len(L.RV);display=[(L.w[k]*L.B[k][ii]/L.scale).astype('<f4') for k in L.KINDS]+[(L.LAM_L*L.CL[ii]).astype('<f4'),(L.LAM_G*L.CG[ii]).astype('<f4')]
   totals=[L.D[ii].astype('<f8'),L.S[ii].astype('<f8')]
   approximate=sum(x.astype(float) for x in display[:len(L.KINDS)])
   max_error=max(max_error,float(np.max(np.abs(approximate-totals[0]/L.scale))))
   raw=b''.join(x.tobytes(order='C') for x in display+totals);meta=packed(bk+'-'+str(start_)+'.bin.gz',raw)
   meta.update(first=start_,rows=len(ii),columns=len(L.RV),float32Channels=f32,float64Channels=['directRaw','contextRaw']);chunks.append(meta)
  fs=[feature(k) for k in keys];f=packed(bk+'-features.json.gz',dump({'book':bk,'verses':fs,'allTextAddresses':sorted([k[1] for k in text if k[0]==bk],key=L.key)}).encode());features[bk]=fs
  books.append({'code':bk,'label':name,'workId':'work:'+__import__('urllib.parse',fromlist=['quote']).quote(name,safe=''),'verses':[k[1] for k in keys],'chunks':chunks,'features':f,'scoredVerses':len(keys),'downloadBytes':sum(c['bytes'] for c in chunks)+f['bytes']})
 print('Packed books',len(books),'max Float32 contribution sum error',max_error,flush=True)
 metadata={'schema':'RF-LINKS-BROWSER/1','version':'0.1.0','date':'2026-12-10','upstreamVersion':L.VERSION,'sourceCommit':source_commit,'sourceHashes':hashes,'macula':{'sha256':MACULA_SHA,'bytes':macula.stat().st_size,'edition':'Nestle 1904 via MACULA Greek','license':'CC BY 4.0','attribution':'Clear Bible / Biblica; MACULA Greek https://github.com/Clear-Bible/macula-greek'},'featureVerseCount':L.N,'revelationVerses':[k[1] for k in L.RV],'kinds':L.KINDS,'levels':L.LEVEL,'groups':L.GROUP,'weights':L.w,'weightHistory':L.history,'medianDirect':L.scale,'lambda':{'local':L.LAM_L,'global':L.LAM_G},'globalLift':L.GLIFT,'opposition':{k:sorted(v) for k,v in L.PART.items()},'books':books,'float32ContributionSumMaximumError':max_error,'precision':'Unscaled Float64 original totals for rankings; Float32 per-kind display contributions. All packed and decoded payloads carry SHA256.','coverage':L.__doc__.split('COVERAGE')[1].split('DEPENDENCY')[0].strip(),'standing':'Executable browser access to a replay of the existing exploratory scorer. No new historical calibration, independent readers, exclusive mapping or directional inference. Whole-unit output preserves each verse retrieval rather than averaging books.','limits':['Negation is a four-token pre-verb window, not full discourse scope','SPAN uses adjacent feature verses in the same book; this is not unrestricted long-range composition','Frames use MACULA argument/referent annotations and can miss foot/footstool or inactive opposition-root joins','Witness labels are upstream features; a transformed frame is not by itself an established literary derivation','Fixed context and emergent weights are development parameters, not independent significance']}
 metadata['featureDf']={kind:dict(collections.Counter(f for vs in features.values() for v in vs for f in v['lex'][kind])) for kind in ['LEMMA','ROOT','FIELD']}
 # Positive preservation and browser reproduction fixtures from the existing source, not new tests.
 pairs=[('EPH','1:1','2:1'),('COL','4:16','3:14'),('JAS','1:12','2:10'),('JAS','1:12','3:11'),('LUK','13:16','20:3'),('MAT','22:6','19:21'),('JHN','5:35','18:23'),('1TH','5:15','18:6')]
 fixtures=[]
 for bk,cv,rv in pairs:
  x=(bk,cv);y=('REV',rv);i=L.ix[x];j=L.jx[y]
  fixtures.append({'anchor':[bk,cv],'target':rv,'witness':L.witness(x,y),'contributions':L.contributions(x,y),'direct':float(L.D[i,j]/L.scale),'context':float(L.S[i,j]/L.scale),'directRank':L.rank(L.D,x,y),'contextRank':L.rank(L.S,x,y)})
 (ROOT/'relations/api/v1/links-browser.json').write_text(dump(metadata));(ROOT/'relations/api/v1/links-browser-fixtures.json').write_text(dump({'schema':'RF-LINKS-BROWSER-FIXTURES/1','fixtures':fixtures,'standing':'Engineering replay fixtures; already exposed reading examples, not blind validation.'}))
 output={'schema':'RF-LINKS-PACKAGING-CONTROLS/1','status':'passed','date':'2026-12-10','sourceCommit':source_commit,'sourceHashes':hashes,'maculaSha256':MACULA_SHA,'books':len(books),'featureVerseCount':L.N,'revelationVerses':len(L.RV),'files':sum(len(b['chunks'])+1 for b in books),'packedBytes':sum(b['downloadBytes'] for b in books),'maxFloat32ContributionSumError':max_error,'rankingPrecision':'Unscaled Float64 upstream D and S totals; no recalibrated score','newHistoricalExperiments':0,'newIndependentReaders':0}
 (ROOT/'relations/api/v1/links-packaging-controls.json').write_text(dump(output));print(json.dumps(output),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--macula',type=Path,required=True);p.add_argument('--source-commit',required=True);p.add_argument('--chunk-rows',type=int,default=128);a=p.parse_args();build(a.macula.resolve(),a.source_commit,a.chunk_rows)
