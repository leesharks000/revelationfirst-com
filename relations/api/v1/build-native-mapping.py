#!/usr/bin/env python3
"""Verify original Philo books against seated rows; index exact Scrolls addresses without text."""
import argparse,collections,hashlib,json,re,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
NS={'t':'http://www.tei-c.org/ns/1.0'}
SOURCE='bb9ae0e293d08e107b0f12eb0b51258dabebc863'
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
def manifest(path):return {v.split()[1].removeprefix('./'):v.split()[0] for v in path.read_text().splitlines() if v.strip()}
def chunks(e):
    if e.text:yield e.text
    for c in e:
        if c.tag.rsplit('}',1)[-1]!='note':yield from chunks(c)
        if c.tail:yield c.tail
def render(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def build(inputs,philo_text):
    catbytes=(ROOT/'relations/api/v1/text-catalog.json').read_bytes()
    assert blob(catbytes)=='7e0274bcf8536fbaf9a55eae42d72b701a17e824'
    cat=json.loads(catbytes);pm=manifest(inputs/'philo-MANIFEST.sha256');dm=manifest(inputs/'dss-MANIFEST.sha256')
    catalog={f['id']:f for f in cat['files']};provenance=[];files=[];matched=0
    for f in [f for f in cat['files'] if f['seat']=='philo']:
        name=Path(f['file']).name;number=re.match(r'tlg(\d+)-',name)[1];xmlname='tlg0018.tlg'+number+'.xml'
        xb=(inputs/'philo-original'/xmlname).read_bytes();tb=(philo_text/name).read_bytes()
        assert sha(xb)==pm['original/'+xmlname] and sha(tb)==pm[f['file']]==f['sha256']
        xml=ET.fromstring(xb);parents={c:p for p in xml.iter() for c in p};edition=xml.find('./t:text/t:body/t:div',NS)
        urn=edition.get('n');assert urn.startswith('urn:cts:greekLit:tlg0018.')
        sections=edition.findall('.//t:div[@subtype="section"]',NS)
        rows=[(i+1,*v.split('\t',1)) for i,v in enumerate(tb.decode().splitlines()) if v.strip()]
        assert len(sections)==len(rows)
        books=[];previous=None;seen=set()
        for sec,(line,ref,text) in zip(sections,rows):
            section=int(sec.get('n'));assert ref.rsplit(' ',1)[1]==str(section)
            assert ' '.join(' '.join(chunks(sec)).split())==' '.join(text.split()),(name,ref,'XML/text mismatch')
            book=None;p=parents[sec]
            while p is not edition:
                if p.get('subtype')=='book':book=p.get('n');break
                p=parents[p]
            assert (book,section) not in seen;seen.add((book,section));matched+=1
            if previous!=book or not books:
                books.append({'segment':len(books)+1,'xmlBook':book,'firstSection':section,'lastSection':section,'firstLine':line,'lastLine':line,'rows':0});previous=book
            b=books[-1];b['lastSection']=section;b['lastLine']=line;b['rows']+=1
        assert all(b['rows']==b['lastSection']-b['firstSection']+1 for b in books)
        title=' '.join(xml.find('./t:teiHeader/t:fileDesc/t:titleStmt/t:title',NS).itertext())
        source_desc=xml.find('./t:teiHeader/t:fileDesc/t:sourceDesc',NS)
        edition_note={'title':title,'printDates':[d.text for d in source_desc.findall('.//t:imprint/t:date',NS)],'volumes':[d.text for d in source_desc.findall('.//t:biblScope[@unit="volume"]',NS)],'scanLinks':[d.get('target') for d in source_desc.findall('.//t:ref',NS)]}
        original={'path':'data/corpora/philo/original/'+xmlname,'url':'https://raw.githubusercontent.com/leesharks000/alexanarch/'+SOURCE+'/data/corpora/philo/original/'+xmlname,'sha256':sha(xb),'gitBlob':blob(xb)}
        files.append({'id':f['id'],'workId':f['workId'],'file':f['file'],'url':f['url'],'sha256':f['sha256'],'gitBlob':blob(tb),'edition':f['edition'],'license':f['license'],'ctsEdition':urn,'original':original,'editionMetadata':edition_note,'books':books,'rowsVerified':len(rows)})
        provenance.extend([{'kind':'philo-original',**original},{'kind':'philo-flat','path':'data/corpora/philo/'+f['file'],'sha256':sha(tb),'gitBlob':blob(tb)}])
    assert len(files)==31 and matched==7901 and sum(len(f['books']) for f in files)==38
    philo={'schema':'RF-PHILO-BOOK-MAP/1','release':'0.12.18','sourceCommit':SOURCE,'standing':'Edition-qualified book/section map recovered from the seat original TEI and matched row by row to all repaired flat texts. No independent printed-page collation or cross-edition equivalence inferred.','method':'Section order and labels match; text matches after excluding TEI notes, joining retained text chunks with spaces and collapsing whitespace. Explicit ancestor book n supplies book identity; a missing book ancestor remains null, not an invented book I.','files':files,'counts':{'files':31,'xmlFilesVerified':31,'rowsTextMatched':matched,'sourceSegmentsMapped':38,'multiBookFiles':4,'explicitBooks':11,'singleBooklessFiles':27},'remaining':['Independent printed-edition and cross-edition collation','Resolve relation-specific ambiguous historical citations without silently choosing a book']}
    collections_out=[];labels=set();total=0;units=0;special=0
    for name in ['biblical','nonbiblical']:
        f=catalog['dss:text/'+name+'.txt'];raw=(inputs/'dss'/ (name+'.txt')).read_bytes();assert sha(raw)==dm['text/'+name+'.txt']==f['sha256']
        docs={};seen=set();count=0
        for physical,line in enumerate(raw.decode().splitlines(),1):
            if not line.strip():continue
            ref,text=line.split('\t',1);m=re.fullmatch(r'(\S+) ([^:\s]+):(\d+)',ref);assert m and text.strip(),(name,physical)
            doc,unit,number=m[1],m[2],int(m[3]);assert ref not in seen;seen.add(ref);count+=1
            d=docs.setdefault(doc,{});u=d.setdefault(unit,{'label':unit,'kind':'fragment-prefixed' if unit.startswith('f') else 'unprefixed-source-unit','rows':0,'runs':[]});u['rows']+=1
            runs=u['runs']
            if runs and runs[-1][0]+runs[-1][2]==physical and runs[-1][1]+runs[-1][2]==number:runs[-1][2]+=1
            else:runs.append([physical,number,1])
        expected=16286 if name=='biblical' else 36592;assert count==expected
        docrows=[{'label':d,'units':list(us.values())} for d,us in docs.items()]
        collections_out.append({'id':f['id'],'file':f['file'],'url':f['url'],'sha256':sha(raw),'gitBlob':blob(raw),'edition':f['edition'],'license':f['license'],'rows':count,'documents':docrows})
        total+=count;labels.update(docs);units+=sum(len(us) for us in docs.values());special+=sum(not re.fullmatch(r'f?\d+',unit) for us in docs.values() for unit in us)
        provenance.append({'kind':'dss-flat','path':'data/corpora/dss/'+f['file'],'sha256':sha(raw),'gitBlob':blob(raw)})
    assert total==52878 and len(labels)==997
    scrolls={'schema':'RF-SCROLLS-NATIVE-INDEX/1','release':'0.12.18','sourceCommit':SOURCE,'standing':'Exact native-address metadata over all emitted flat rows. Source-unit labels are opaque, including joined fragments and lettered columns. Not a biblical verse crosswalk or independent reconstruction/manuscript census. No transcription text included.','license':'Derived from Abegg–Bowley–Cook / ETCBC DSS; retain CC BY-NC 4.0 and attribution. Corpus access requires explicit noncommercial opt-in.','runEncoding':['physicalFileLineStart','nativeLineStart','length'],'collections':collections_out,'counts':{'rows':total,'collectionDocumentEntries':1000,'distinctRawDocumentLabels':len(labels),'sourceUnits':units,'complexUnitLabels':special,'duplicateFullReferencesWithinCollection':0},'remaining':['Original Text-Fabric parent/node ancestry and uncertainty/correction/alternate/removal flags are not recovered from flat rows','Do not treat a composite label as an independently verified fragment/column hierarchy','Source reports 1001 scroll nodes; 997 distinct emitted raw labels is a different measure, not a correction of that census']}
    audit={'schema':'RF-NATIVE-MAPPING-AUDIT/1','release':'0.12.18','sourceCommit':SOURCE,'catalogBlob':blob(catbytes),'manifests':{seat:sha((inputs/(seat+'-MANIFEST.sha256')).read_bytes()) for seat in ['philo','dss']},'inputs':provenance,'checks':{'allInputSha256Verified':64,'philoXmlTextPairsMatched':7901,'philoExplicitBookSegments':11,'philoSingleBooklessSegments':27,'scrollRowsAddressed':52878,'scrollDuplicateFullRefs':0},'newPassageRecords':0,'newMethodsObservations':0}
    return {'philo-book-map.json':philo,'scrolls-native-index.json':scrolls,'native-mapping-audit.json':audit}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--input-dir',type=Path,required=True);ap.add_argument('--philo-text-dir',type=Path,required=True);ap.add_argument('--check',action='store_true');a=ap.parse_args()
    outputs=build(a.input_dir,a.philo_text_dir)
    for name,obj in outputs.items():
        p=ROOT/'relations/api/v1'/name;s=render(obj)
        if a.check:assert p.read_text()==s,name
        else:p.write_text(s)
    print(json.dumps({'status':'verified' if a.check else 'built','philo':outputs['philo-book-map.json']['counts'],'scrolls':outputs['scrolls-native-index.json']['counts']}))
