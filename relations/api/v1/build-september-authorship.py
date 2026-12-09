#!/usr/bin/env python3
"""Project historical sources and run bounded code probes, not corpus experiments."""
import argparse
import hashlib
import importlib.util
import json
import re
import unicodedata
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'relations/sources/september-authorship'
OUTPUT=ROOT/'relations/api/v1/september-authorship.json'


def build():
    manifest=json.loads((BASE/'manifest.json').read_text())
    context=json.loads((BASE/'context.json').read_text())
    sources={};texts={}
    for item in manifest['sources']:
        b=(ROOT/item['mirror']).read_bytes()
        assert len(b)==item['bytes']
        assert hashlib.sha256(b).hexdigest()==item['sha256']
        assert hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==item['blob']
        sources[item['id']]=item;texts[item['id']]=b.decode('utf-8')
    sections=[];tables=[];subsections=[];code=[]
    for key in ['axis','draft','draftMiddle','finalDraft','operationPaper','natural']:
        lines=texts[key].split('\n');heads=[];fence=None;fence_start=None;table=None
        for i,line in enumerate(lines,1):
            fm=re.match(r'^\s*(`{3,}|~{3,})',line)
            if fm:
                ch=fm.group(1)[0]
                if fence is None:
                    fence=ch;fence_start=i
                elif ch==fence:
                    code.append({'id':f'SEP-CODE-{key}-{fence_start}','source':key,'startLine':fence_start,'endLine':i,'standing':'verbatim-source-code-appendix'})
                    fence=None
                table=None
                continue
            if fence is not None:
                continue
            if re.match(r'^#{1,4} ',line):
                heads.append((i,line));table=None
            if re.match(r'^\*\*18\.\d+ ',line):
                subsections.append({'id':f'SEP-SUB-{key}-{i}','source':key,'line':i,'label':line.split('**')[1],'standing':'notebook-subsection-pointer'})
            if line.startswith('|'):
                cells=[x.strip() for x in line.strip().strip('|').split('|')]
                if all(re.match(r'^:?-+:?$',x.replace(' ','')) for x in cells):
                    continue
                if table is None:
                    table={'line':i,'header':cells}
                else:
                    tables.append({'id':f'SEP-ROW-{key}-{i}','source':key,'line':i,'tableStartLine':table['line'],'header':table['header'],'cells':cells,'raw':line,'standing':'historical-table-row; versions and summaries overlap; not a new observation'})
            else:
                table=None
        assert fence is None,('unclosed source fence',key)
        for n,(start,heading) in enumerate(heads):
            end=heads[n+1][0]-1 if n+1<len(heads) else len(lines)
            sections.append({'id':f'SEP-SEC-{key}-{start}','source':key,'startLine':start,'endLine':end,'heading':heading,'standing':'source-section-pointer; interpretation/design/result distinguished by curated history records'})
        for row in [x for x in tables if x['source']==key]:
            assert row['raw']==lines[row['line']-1]
    def locate(source,needle):
        found=[i+1 for i,line in enumerate(texts[source].split('\n')) if needle in line]
        assert found,('missing history anchor',source,needle)
        return {'source':source,'lines':found,'literalAnchor':needle}
    history=[
        {'id':'SEP-H-IDENTITY','kind':'file-identity-correction','standing':'erratum-retained','evidence':[locate('axis','Erratum applied to §7–7c'),locate('axis','The file erratum')],'finding':'Early Topics rows denote Problemata; early SE rows denote De coloribus. Original cells remain unchanged; corrected identities and later real-Topics/SE runs are separate.'},
        {'id':'SEP-H-BLIND','kind':'blind-label-control','standing':'original-shortfall-and-corrected-score-retained','evidence':[locate('axis','23/34'),locate('axis','25/34, 24/34, 26/34')],'finding':'Original blind-label scores 23/34,22/34,24/34; file correction yields 25/34,24/34,26/34. Analyst labels had prior exposure; source refinement and held-out testing remain distinct.'},
        {'id':'SEP-H-PREDICTION','kind':'held-out-prediction','standing':'reported-not-reproduced','evidence':[locate('axis','Fourteen texts not in any run')],'finding':'Source reports 11/12 across three families; its introduction says fourteen held-out texts while twelve titles are enumerated. Preserve the discrepancy; do not invent two extra rows.'},
        {'id':'SEP-H-NAMES','kind':'withdrawn-null-claim','standing':'superseded-by-supervised-rebuild','evidence':[locate('operationPaper','v0.2\'s claim that the names sit'),locate('finalDraft','D. Withdrawn, and to stay withdrawn')],'finding':'Names-at-chance is withdrawn as a general claim. Rebuilt supervised names=0.798 and operation=0.860; both exceed their own permutation nulls. Unsupervised axis agreement asks a different question.'},
        {'id':'SEP-H-GAP','kind':'invalid-difference-test','standing':'withdrawn-in-protocol-v0.5','evidence':[locate('operationPaper','The difference test was not a difference test'),locate('finalDraft','B. Stylometric, corrected')],'finding':'The notebook retains the earlier arbitrary-partition comparison. Protocol v0.5 withdraws it as a test of the difference. Ordering remains descriptive; bootstrap interval includes zero.'},
        {'id':'SEP-H-REMOVAL','kind':'matched-removal-control','standing':'suggestive-not-demonstrated-subject-dependence','evidence':[locate('operationPaper','The exclusion test needed a matched control')],'finding':'Real removal is at the lower 15% of count-matched removals, not an outlier; matching text counts does not match token counts or all task difficulty.'},
        {'id':'SEP-H-FORGERY','kind':'documented-single-maker-control','standing':'separation-does-not-count-makers','evidence':[locate('operationPaper','The controls, rebuilt on the same machinery'),locate('operationPaper','And v0.2\'s second claim is withdrawn')],'finding':'Chatterton personae separate at balanced accuracy 0.864; tragedy control 0.872 is numerically similar, not an equivalence test. Chatterton units are constructed samples, not independent works.'},
        {'id':'SEP-H-MATCHED','kind':'subject-and-operation-matched-comparison','standing':'reported-not-reproduced','evidence':[locate('finalDraft','The matched cell.'),locate('finalDraft','fused control, block 1200')],'finding':'Thirteen-text cell: name accuracy 0.532/0.643, p=0.27/0.09; externally calibrated length-profile controls 0.960/0.956. Matching length profiles does not establish identical difficulty; maker count remains unmeasured.'},
        {'id':'SEP-H-SEAT','kind':'edition-provenance-correction','standing':'numbering-is-not-edition-text','evidence':[locate('finalDraft','The paper\'s note says the Greek is from van Raalte')],'finding':'The seated fragment is First1KGreek with Usener numbering; it is not van Raalte\'s edited text. Published apparatus/Arabic collation and independent printed-edition checks remain owed.'},
        {'id':'SEP-H-CLOSE','kind':'research-state','standing':'acceptance-not-met','evidence':[locate('finalDraft','What is unresolved and is recorded as unresolved'),locate('finalDraft','The one thing to carry forward')],'finding':'Notebook closes with direction unresolved at every seam and the corpus-wide explanatory acceptance test unmet. Closed notebook does not mean completed research.'},
    ]
    mods={}
    for key in ['axisScript','axisScriptV2','rigorScript']:
        spec=importlib.util.spec_from_file_location('recovered_'+key,ROOT/sources[key]['mirror'])
        mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);mods[key]=mod
    old=mods['axisScript'];new=mods['axisScriptV2']
    probes=[
        {'id':'SEP-P-NFC','kind':'bounded-code-probe','original':old.tokenize(unicodedata.normalize('NFD','λόγος')),'v05':new.tokenize(unicodedata.normalize('NFD','λόγος')),'expectedV05':['λογοσ'],'status':'repair-reproduced'},
        {'id':'SEP-P-LONGS','kind':'bounded-code-probe','original':old.tokenize('ſein',script='latin'),'v05':new.tokenize('ſein',script='latin'),'expectedV05':['sein'],'status':'repair-reproduced'},
        {'id':'SEP-P-APP','kind':'bounded-code-probe','original':old.strip_tei('α<app><lem>β</lem><rdg>γ</rdg></app>δ'),'v05':new.strip_tei('α<app><lem>β</lem><rdg>γ</rdg></app>δ'),'expectedV05':'αβδ','status':'repair-reproduced'},
        {'id':'SEP-P-PVALUE','kind':'bounded-code-probe','v05':new.p_value([0.0,0.1,0.2],1.0),'expectedV05':0.25,'status':'repair-reproduced'},
        {'id':'SEP-P-KORONIS','kind':'bounded-code-probe','v05Elided':new.tokenize('δ᾽'),'v05Full':new.tokenize('δέ'),'status':'unresolved-normalization-defect','finding':'U+1FBD remains inside the Greek regex and prevents lookup of bare delta. The v0.5 source is preserved; this probe does not rerun any corpus figure.'},
    ]
    for probe in probes:
        if 'expectedV05' in probe:
            assert probe['v05']==probe['expectedV05']
    assert probes[-1]['v05Elided']!=probes[-1]['v05Full']
    seat=json.loads(texts['naturalSource']);entries=[]
    for line in texts['naturalManifest'].splitlines():
        digest,name=line.split(None,1)
        key={'source.json':'naturalSource','text/theophrastus-de-principiis.txt':'naturalGreek','text/aristotle-metaphysics-lambda.txt':'naturalLambda'}.get(name)
        checked=key is not None
        if checked:
            assert sources[key]['sha256']==digest
        entries.append({'path':name,'expectedSha256':digest,'verified':checked,'standing':'hash-checked' if checked else 'original-XML-not-retrieved-in-this-tranche'})
    def norm(s):return ' '.join(unicodedata.normalize('NFC',s).split())
    openings=[]
    for item in seat['openings']:
        checks=[]
        for side,key in [('fragment','naturalGreek'),('lambda','naturalLambda')]:
            for needle in item['verified_in'][side].split(' | '):
                if needle=='—':
                    checks.append({'side':side,'needle':needle,'status':'no-source-verification-needle'})
                    continue
                found=norm(needle) in norm(texts[key])
                checks.append({'side':side,'needle':needle,'found':found,'status':'literal-match' if found else 'unresolved-literal'})
        openings.append({'id':'SEP-OPEN-'+item['id'],'source':'naturalSource','sourcePointer':'/openings/'+str(len(openings)),'payload':item,'literalChecks':checks,'standing':'source-reported pairing; literal seats checked, edition-native loci not independently aligned; no historical arrow'})
    ids=[x['id'] for group in [sections,tables,subsections,code,history,probes,openings] for x in group]
    assert len(ids)==len(set(ids))
    return {'schema':'revelationfirst.september-authorship.v1','version':'0.1','release':'0.12.12',
            'standing':'Historical sources, overlapping versions and original source code. Table rows, sections and source summaries are overlapping projections, excluded from December methods and passage counts. Bounded code probes are current engineering checks, not replications of historical experiments.',
            'sources':manifest['sources'],'sourceDispositions':context['lookup'],'sourceDispositionProvenance':context['lookupSource'],
            'versionRelations':[{'earlier':'draft','later':'draftMiddle','relation':'reported-supersession'},{'earlier':'draftMiddle','later':'finalDraft','relation':'notebook-closure-version'}],
            'versionLimit':'Registry snapshot marks #1589, #1594 and #1605 SUPERSEDED. v1.0 FINAL means the source notebook closes; no claim is made that #1605 is currently the terminal active deposit. Successor resolution remains open.',
            'sections':sections,'tableRows':tables,'notebookSubsections':subsections,'codeAppendices':code,'history':history,
            'codeProbes':probes,'seatManifestChecks':entries,'openings':openings,
            'counts':{'sourceMirrors':len(sources),'documentMirrors':6,'codeMirrors':3,'sections':len(sections),'tableRows':len(tables),'notebookSubsectionPointers':len(subsections),'codeAppendices':len(code),'historyRecords':len(history),'codeProbes':len(probes),'repairsReproduced':4,'unresolvedCodeProbes':1,'seatManifestEntries':len(entries),'seatManifestEntriesVerified':sum(x['verified'] for x in entries),'openingRecords':len(openings),'historicalExperimentsIndependentlyRerun':0,'newDecemberMethodsObservations':0,'newPassageEvidenceRecords':0},
            'remaining':['Original feature matrices, run configuration and corpus extraction manifests for exact reproduction of the axis/protocol figures','61/23 Greek null pair datasets and leak execution script remain unrecovered; recovered operation code is a different instrument','Koronis normalization defect in the preserved v0.5 implementation','Independent printed-edition and Arabic witness collation for the facing corpus','Current successor resolution for registry-marked superseded notebook editions','Semantic ingestion of the later dependency/splice objects; discovery is not completed intake']}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    result=build();rendered=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.check:assert OUTPUT.read_text()==rendered,'saved projection differs'
    else:OUTPUT.write_text(rendered)
    print(json.dumps({'status':'verified' if args.check else 'built','counts':result['counts'],'literalOpeningChecks':[(x['id'],[c['status'] for c in x['literalChecks']]) for x in result['openings']]}))
