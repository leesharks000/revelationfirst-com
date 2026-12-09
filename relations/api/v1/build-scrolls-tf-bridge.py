#!/usr/bin/env python3
"""Join each emitted Scrolls row to original TF nodes and sign-feature runs, without text copies."""
import argparse,collections,hashlib,json
from array import array
from pathlib import Path
from tf_features import read_nodes,read_edges
ROOT=Path(__file__).resolve().parents[3]
PIN='bb9ae0e293d08e107b0f12eb0b51258dabebc863'
NAMES=['otype','oslots','scroll','fragment','line','glyph','punc','after','rec','unc','cor','alt','rem','biblical']
FLAGS=['rec','unc','cor','alt','rem']
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def ranges(numbers,values=None):
    out=[]
    for n in numbers:
        value=None if values is None else values[n]
        if out and out[-1][1]+1==n and (values is None or out[-1][2]==value):out[-1][1]=n
        else:out.append([n,n] if values is None else [n,n,value])
    return out
def build(tfdir,flatdir,manifest):
    hashes={v.split()[1].removeprefix('./'):v.split()[0] for v in manifest.read_text().splitlines() if v.strip()};inputs=[]
    for name in NAMES:
        p=tfdir/(name+'.tf');b=p.read_bytes();assert sha(b)==hashes['original/'+p.name],p.name
        inputs.append({'path':'data/corpora/dss/original/'+p.name,'sha256':sha(b),'gitBlob':blob(b),'bytes':len(b)})
    types,meta=read_nodes(tfdir/'otype.tf');type_counts=collections.Counter(types.values());assert type_counts['sign']==1430241
    feats={};feature_meta={}
    for name in NAMES:
        if name in {'otype','oslots'}:continue
        feats[name],feature_meta[name]=read_nodes(tfdir/(name+'.tf'))
        assert 'NonCommercial' in feature_meta[name]['license']
    for name in FLAGS:assert all(types[n]=='sign' for n in feats[name]),name+' non-slot annotations require another channel'
    edges=read_edges(tfdir/'oslots.tf',lambda n:types[n] in {'scroll','fragment','line'})
    maxslot=type_counts['sign'];parents={t:array('I',[0])*(maxslot+1) for t in ['scroll','fragment','line']}
    for node,slots in edges.items():
        parent=parents[types[node]]
        for slot in slots:
            assert 0<slot<=maxslot and parent[slot]==0,('overlapping or invalid native parent',node,slot)
            parent[slot]=node
    assert all(all(p[1:]) for p in parents.values()),'Every original sign must have a line, fragment and scroll parent'
    flat={};collection_meta={};rowdata={'biblical':[],'nonbiblical':[]};allflat=set()
    for name in rowdata:
        p=flatdir/(name+'.txt');b=p.read_bytes();assert sha(b)==hashes['text/'+p.name]
        inputs.append({'path':'data/corpora/dss/text/'+p.name,'sha256':sha(b),'gitBlob':blob(b),'bytes':len(b)})
        collection_meta[name]={'id':'dss:text/'+p.name,'sha256':sha(b),'gitBlob':blob(b)}
        for physical,v in enumerate(b.decode().splitlines(),1):
            ref,text=v.split('\t',1);assert ref not in flat,'Duplicate raw ref needs a multi-match channel';flat[ref]=(name,physical,text)
    omitted=[];exact=0;normal=0;by_scroll={};by_fragment={};flag_covered=collections.Counter();flags_flat=collections.Counter();unit_nodes=collections.defaultdict(set)
    for n,t in types.items():
        if t=='scroll':by_scroll[n]={'node':n,'label':feats['scroll'][n],'originalLines':0,'emittedRows':0,'collections':set()}
        if t=='fragment':by_fragment[n]={'node':n,'label':feats['fragment'][n],'scrollLabel':feats['scroll'][n],'originalLines':0,'emittedRows':0}
    for node in sorted(n for n,t in types.items() if t=='line'):
        slots=edges[node];assert slots
        scroll=parents['scroll'][slots[0]];fragment=parents['fragment'][slots[0]]
        assert all(parents['scroll'][s]==scroll and parents['fragment'][s]==fragment for s in slots)
        assert feats['scroll'][node]==feats['scroll'][scroll]==feats['scroll'][fragment]
        assert feats['fragment'][node]==feats['fragment'][fragment]
        by_scroll[scroll]['originalLines']+=1;by_fragment[fragment]['originalLines']+=1
        ref=feats['scroll'][node]+' '+feats['fragment'][node]+':'+str(feats['line'][node]);parts=[];rec=False
        for slot in slots:
            flag=feats['rec'].get(slot)==1
            if flag!=rec:parts.append('[' if flag else ']');rec=flag
            parts.extend([feats['glyph'].get(slot,''),feats['punc'].get(slot,''),feats['after'].get(slot,'')])
        if rec:parts.append(']')
        raw=''.join(parts);rendered=' '.join(raw.replace('[]','').split())
        annotations={}
        for flag in FLAGS:
            ns=[s for s in slots if s in feats[flag]]
            flag_covered[flag]+=len(ns)
            if ns:annotations[flag]=ranges(ns,feats[flag])
        native=[node,fragment,scroll,ranges(slots),annotations]
        if ref not in flat:
            assert not rendered,('Nonempty original line missing in flat',node,ref)
            omitted.append({'ref':ref,'state':'not-emitted-whitespace-only','native':native});continue
        name,physical,text=flat[ref];assert (name,physical) not in allflat;allflat.add((name,physical))
        assert rendered==text,('Reconstruction mismatch',node,ref)
        exact+=raw==text;normal+=1
        rowdata[name].append([physical,*native]);unit_nodes[(name,ref.rsplit(':',1)[0])].add(fragment);by_scroll[scroll]['emittedRows']+=1;by_scroll[scroll]['collections'].add(name);by_fragment[fragment]['emittedRows']+=1
        for flag,runs in annotations.items():flags_flat[flag]+=sum(b-a+1 for a,b,_ in runs)
    assert len(allflat)==len(flat)==52878 and normal==52878 and len(omitted)==17
    assert flag_covered==collections.Counter({f:len(feats[f]) for f in FLAGS})
    for n in by_scroll:by_scroll[n]['collections']=sorted(by_scroll[n]['collections'])
    no_scroll=[v for v in by_scroll.values() if not v['emittedRows']];no_fragment=[v for v in by_fragment.values() if not v['emittedRows']]
    reused=collections.defaultdict(list)
    for n,v in by_scroll.items():reused[v['label']].append(n)
    definitions={f:{k:v for k,v in feature_meta[f].items() if k in {'description','values','valueType','license','licenseUrl','createdBy','source'}} for f in FLAGS}
    outputs={}
    for name,rows in rowdata.items():
        rows.sort(key=lambda r:r[0]);assert [r[0] for r in rows]==list(range(1,len(rows)+1))
        outputs['scrolls-tf-'+name+'.json']={'schema':'RF-SCROLLS-TF-ROWS/1','release':'0.12.19','sourceCommit':PIN,'license':'CC BY-NC 4.0; Abegg–Bowley–Cook / ETCBC; source feature and payload attribution retained','collection':collection_meta[name],'rowEncoding':['physicalFileLine','lineNode','fragmentNode','scrollNode','signSlotRanges','directSignFeatures'],'rangeEncoding':['firstSlot','lastSlot'],'featureRunEncoding':['firstSlot','lastSlot','sourceValue'],'rows':rows}
    outputs['scrolls-tf-bridge.json']={'schema':'RF-SCROLLS-TF-BRIDGE/1','release':'0.12.19','sourceCommit':PIN,'standing':'All flat rows joined bijectively to original sign/line/fragment/scroll nodes and direct-sign feature values. Original parent links verified by complete slot containment; labels alone do not establish parents. No transcription text redistributed.','license':'CC BY-NC 4.0; Abegg–Bowley–Cook, Text-Fabric by Jacobs/Naaijer/Roorda (ETCBC/CACCHT)','attribution':'Source feature headers retain @createdBy=Abegg/Bowley/Cook and @source=Martin Abegg data files, personal communication.','parserReference':{'format':'https://annotation.github.io/text-fabric/tf/about/fileformats.html','implementationComparison':'annotation/text-fabric tf/core/data.py blob 4449aa4516a6e3324a1ac31862708e355c64b462','scope':'Independent node and valueless-edge subset; implicit nodes, ranges, escapes and last-value/edge-union semantics'},'inputFiles':inputs,'collections':[{**collection_meta[name],'rows':len(rows),'url':'/relations/api/v1/scrolls-tf-'+name+'.json','sha256':sha(compact(outputs['scrolls-tf-'+name+'.json']).encode())} for name,rows in rowdata.items()],'featureDefinitions':definitions,'counts':{'originalNodeTypes':dict(type_counts),'flatRowsJoined':normal,'originalLineNodes':type_counts['line'],'omittedWhitespaceOnlyLines':len(omitted),'originalScrollNodesWithoutFlatRows':len(no_scroll),'originalFragmentNodesWithoutFlatRows':len(no_fragment),'directFlaggedSigns':dict(flag_covered),'flaggedSignsOnEmittedRows':dict(flags_flat),'rawReconstructionExactBeforeNormalization':exact,'textMatchesAfterDeclaredNormalization':normal},'normalizationCheck':'Independent reproduction: concatenate glyph+punc+after in source slot order, bracket rec=1 runs, close at line end, remove empty [] runs, collapse whitespace. This rule was recovered by comparison and reproduces every emitted line; no original export script recovered. Exact original signs/flags remain linked even where the flat export normalizes them.','omittedLines':omitted,'scrollNodes':list(by_scroll.values()),'fragmentsWithoutFlatRows':no_fragment,'reusedRawScrollLabels':{k:v for k,v in reused.items() if len(v)>1},'limits':['Feature values are original sign annotations, not new textual verdicts','Global slot positions are not character offsets into the flat text; brackets/spacing and annotation overlays must not be conflated','Source fragment labels may encode joined pieces/columns; original TF parent does not independently verify a physical join','Independent source-edition and manuscript-image collation remains open'],'newMethodsObservations':0,'newPassageRecords':0}
    for collection in outputs['scrolls-tf-bridge.json']['collections']:
        name='nonbiblical' if 'nonbiblical' in collection['id'] else 'biblical'
        collection['sourceSha256']=collection_meta[name]['sha256']
        collection['sourceGitBlob']=collection.pop('gitBlob')
    outputs['scrolls-tf-bridge.json']['sharedFlatUnitLabels']=[{'collection':name,'documentAndUnit':label,'fragmentNodes':sorted(nodes)} for (name,label),nodes in unit_nodes.items() if len(nodes)>1]
    return outputs
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--tf-dir',type=Path,required=True);ap.add_argument('--flat-dir',type=Path,required=True);ap.add_argument('--manifest',type=Path,required=True);ap.add_argument('--check',action='store_true');a=ap.parse_args();outputs=build(a.tf_dir,a.flat_dir,a.manifest)
    for name,obj in outputs.items():
        p=ROOT/'relations/api/v1'/name;s=compact(obj)
        if a.check:assert p.read_text()==s,name
        else:p.write_text(s)
    print(json.dumps({'status':'verified' if a.check else 'built','counts':outputs['scrolls-tf-bridge.json']['counts']}))
