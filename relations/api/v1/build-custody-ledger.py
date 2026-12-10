#!/usr/bin/env python3
"""Versioned custody table census; exact legacy correspondence, no new passage assertions."""
import argparse,collections,hashlib,json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
def dump(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def sha(s):return hashlib.sha256(s.encode()).hexdigest()
def blob(b):return hashlib.sha1(('blob '+str(len(b))+'\0').encode()+b).hexdigest()
def parse(s):
    rows=[];measure=[];section='';subsection='';covered=set();prose=[];pending=[]
    def flush():
        if pending:
            prose.append({'startLine':pending[0][0],'endLine':pending[-1][0],'text':'\n'.join(v for _,v in pending)});pending.clear()
    for n,line in enumerate(s.splitlines(),1):
        if line.startswith('## '):section=line[3:];subsection=''
        if line.startswith('### '):subsection=line[4:]
        if line.startswith('|'):
            flush();covered.add(n);cells=[v.strip() for v in line.strip().strip('|').split('|')]
            if cells[0] in {'#','Church','Book'} or re.fullmatch(r'[- :]+',cells[0]):continue
            row={'line':n,'section':section,'subsection':subsection,'printedRef':cells[0],'cells':cells,'raw':line}
            if re.match(r'^\d+\.',cells[0]) or re.match(r'^(Ephesus|Smyrna|Pergamum|Thyatira|Sardis|Philadelphia|Laodicea) ',cells[0]):
                row['bodyHash']=sha(dump(cells[1:]));rows.append(row)
            else:measure.append(row)
        elif line.strip():pending.append((n,line));covered.add(n)
        else:flush()
    flush();assert covered=={n for n,line in enumerate(s.splitlines(),1) if line.strip()}
    return rows,measure,prose
def build():
    context=json.loads((ROOT/'relations/sources/custody/context.json').read_text())
    for v in ['old','current']:
        x=context[v];assert blob((ROOT/x['mirror']).read_bytes())==x['blob']
    for name in ['legacyProjection','workRegistry','aliases','legacyArchitecture']:
        x=context[name];assert blob((ROOT/x['path']).read_bytes())==x['blob']
    current=(ROOT/context['current']['mirror']).read_text();old=(ROOT/context['old']['mirror']).read_text()
    cr,cm,prose=parse(current);oldrows,_,_=parse(old);assert len(cr)>=112
    cm=[r for r in cm if r['printedRef']!='Paul']
    works=json.loads((ROOT/context['workRegistry']['path']).read_text());ids={w['id'] for w in works};labels={w['label']:w['id'] for w in works}
    legacy=json.loads((ROOT/context['legacyProjection']['path']).read_text());tags=json.loads((ROOT/'relations/sources/custody/row-work-tags.json').read_text())
    oldbyline={r['line']:r for r in oldrows};currentbyhash={r['bodyHash']:r for r in cr};legacybyhash=collections.defaultdict(list)
    for rid,detail in legacy['details'].items():
        if not rid.startswith('custodyNotebook:'):continue
        n=int(detail['provenance']['pointer'].split(':')[1].split('-')[0]);row=oldbyline[n];assert row['bodyHash'] in currentbyhash
        legacybyhash[row['bodyHash']].append(rid)
    records=[];bywork=collections.defaultdict(list);mapped=[];usedkeys=set()
    source={'path':context['sourcePath'],'commit':context['current']['commit'],'gitBlob':context['current']['blob'],'mirror':'/'+context['current']['mirror'],'url':'https://github.com/leesharks000/revelationfirst-com/blob/'+context['current']['commit']+'/'+context['sourcePath']}
    oldhashes={r['bodyHash'] for r in oldrows}
    for r in cr:
        section=re.match(r'(\d+)\.',r['section'])[1];key='section'+section+'/'+r['printedRef'];assert key not in usedkeys;usedkeys.add(key)
        rid='custody:'+r['bodyHash'][:20];links=[];seen=set()
        for legacyid in legacybyhash.get(r['bodyHash'],[]):
            for p in legacy['records'][legacyid][2]:
                if p[0] and p[0] not in seen:
                    assert p[0] in ids;seen.add(p[0]);links.append({'workId':p[0],'basis':'exact-body legacy curated participant scope','legacyRecord':legacyid})
            mapped.append({'legacyRecordId':legacyid,'currentRecordId':rid,'bodyIdentical':True,'oldPointer':legacy['records'][legacyid][1],'currentPointer':'lines:'+str(r['line'])+'-'+str(r['line'])})
        for label in tags['rowWorks'].get(key,[]):
            wid=labels[label]
            if wid not in seen:links.append({'workId':wid,'basis':tags.get('rowLinkBasis',{}).get(key,'manual discussion-scope tag; not a literary relation')});seen.add(wid)
        assert links or key in tags['rowWorks'],('Row lacks an explicit work-scope decision',key)
        issue='Printed 6.1-series inside section 5 conflicts with top concordance; keep section-qualified identity. Suggested reference is 5.18'+r['printedRef'][3:]+'.' if section=='5' and r['printedRef'].startswith('6.1') else None
        status=r['cells'][-1];flags=re.findall(r'(?<![\w])(?:V|M|T)(?![\w])',status)
        rec={'id':rid,'source':'notebook-current','kind':'notebook-table-row','referenceKey':key,'printedRef':r['printedRef'],'section':r['section'],'subsection':r['subsection'],'cells':r['cells'],'raw':r['raw'],'sourceReportedStatus':status,'statusCodes':sorted(set(flags)),'verification':'Source-reported standing only; no primary text independently checked in this projection','bodySha256':r['bodyHash'],'revisionClass':'body-present-in-old-notebook' if r['bodyHash'] in oldhashes else 'new-or-revised-body-since-old-notebook','workLinks':links,'unregisteredSourceMentions':tags['unregisteredSourceMentions'].get(key,[]),'referenceIssue':issue,'provenance':{**source,'pointer':'lines:'+str(r['line'])+'-'+str(r['line'])}}
        records.append(rec)
    for r in cm:
        label={'1 Tim':'1 Timothy','2 Tim':'2 Timothy','1 Cor':'1 Corinthians'}.get(r['printedRef'],r['printedRef']);wid=labels.get(label)
        if wid is None:
            group={'Corinth':['1 Corinthians','2 Corinthians'],'Ephesus':['Ephesians'],'Philippi':['Philippians'],'Colossae':['Colossians'],'Galatia':['Galatians'],'Thessalonica':['1 Thessalonians','2 Thessalonians'],'Rome':['Romans']}
            links=[{'workId':labels[w],'basis':'Explicit western address label in a comparative assignment table; not a new mapping'} for w in group.get(label,[])]
            records.append({'id':'custody-comparison:'+sha(r['raw'])[:20],'source':'notebook-current','kind':'reported-comparative-assignment','printedRef':r['printedRef'],'section':r['section'],'cells':r['cells'],'raw':r['raw'],'sourceReportedStatus':'Competing historical and exploratory assignments; neither adopted nor independently verified by intake','verification':'Source projection only','workLinks':links,'provenance':{**source,'pointer':'lines:'+str(r['line'])+'-'+str(r['line'])}})
            continue
        records.append({'id':'custody-stems:'+sha(r['raw'])[:20],'source':'notebook-current','kind':'reported-measurement-summary','printedRef':r['printedRef'],'section':r['section'],'cells':r['cells'],'sourceReportedStatus':'V as stated in the surrounding stem-count section; not instance-by-instance reviewed','verification':'Historical reported count, not a new experiment or rerun','workLinks':[{'workId':wid,'basis':'explicit counted work label'}],'provenance':{**source,'pointer':'lines:'+str(r['line'])+'-'+str(r['line'])}})
    session_path='relations/sources/custody/SESSION-2026-12-09.md';session=(ROOT/session_path).read_text();session_blob=blob((ROOT/session_path).read_bytes())
    sessiontags=[['Titus'],['Titus','Galatians','2 Corinthians'],['Galatians','Titus']]
    starts=list(re.finditer(r'^## (C-TITUS-0[1-3]) .+$',session,re.M))
    for i,m in enumerate(starts):
        text=session[m.end():starts[i+1].start() if i+1<len(starts) else len(session)].strip();records.append({'id':m[1],'source':'session-2026-12-09','kind':'authorial-interpretation-with-analyst-qualification','section':'Session continuation: Titus','text':text,'sourceReportedStatus':'Working interpretation; conditional identities and administrative deployment remain unestablished','workLinks':[{'workId':labels[l],'basis':'explicit session discussion scope'} for l in sessiontags[i]],'provenance':{'path':session_path,'gitBlob':session_blob,'sourceCommit':None,'introducedInRelease':'0.12.20','pointer':m[1],'url':'/'+session_path}})
    assert len(mapped)==69 and len({r['id'] for r in records})==len(records)
    for r in records:
        for link in r['workLinks']:bywork[link['workId']].append(r['id'])
    allmatches=[r for r in cr if r['bodyHash'] in oldhashes]
    result={'schema':'RF-CUSTODY-LEDGER/1','release':'0.13.0','standing':'Current notebook table census and dated session continuation. Work tags locate discussion, not passage relations. Full prose retained by source pointers. All V/M/T/reading/ruling distinctions remain source-reported; no blanket independent verification.','sources':{'notebook-current':source,'notebook-old':context['old'],'session-2026-12-09':{'path':session_path,'gitBlob':session_blob}},'identityRule':'Content-addressed table-body IDs exclude printed labels, so exact row moves keep identity. Body changes create a distinct revision; section-qualified reference keys retain the printed numbering defect.','records':records,'proseBlocks':prose,'byWork':dict(sorted(bywork.items())),'legacyCorrespondence':mapped,'revisionSummary':{'oldNotebookRelationRows':len(oldrows),'currentNotebookRelationRows':len(cr),'currentBodiesPresentInOldNotebook':len(allmatches),'newOrRevisedBodies':len(cr)-len(allmatches),'legacyProjectedRowsMappedWithoutDuplication':69},'counts':{'notebookRelationRows':len(cr),'reportedMeasurementSummaries':sum(r['kind']=='reported-measurement-summary' for r in records),'reportedComparativeRows':sum(r['kind']=='reported-comparative-assignment' for r in records),'sessionInterpretations':3,'totalBrowseRecords':len(records),'proseBlocksRetained':len(prose),'workIdsLinked':len(bywork),'numberingConflictsRetained':sum(bool(r.get('referenceIssue')) for r in records)},'nonemptySourceLineCoverage':'Every nonempty current source line accounted for as table/header or retained prose; this is not a census of every atomic claim embedded in prose.','newPassageRecords':0,'newMethodsObservations':0}
    return result
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');a=ap.parse_args();result=build();out=ROOT/'relations/api/v1/custody-ledger.json';s=dump(result)
    if a.check:assert out.read_text()==s
    else:out.write_text(s)
    print(json.dumps({'status':'verified' if a.check else 'built','counts':result['counts'],'revision':result['revisionSummary']}))
