#!/usr/bin/env python3
"""Project the pinned public report; --check verifies a saved projection offline."""
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCE = 'relations/sources/authorship/EA-MEASURES-REPORT-01.md'
OUTPUT = 'relations/api/v1/authorship-technical-report.json'
PINNED = {
    SOURCE: '705732ac75b68e3f4865429a5d348a2407942e72',
    'relations/sources/authorship/EA-AUTHORSHIP-MEASURES-01.md': 'd97c7ea6c0f13a8b81940d8ffaa88dbaee3c89d6',
    'relations/api/v1/authorship-register.json': '6161368039139b930fde0eb92051cd3260d2e15f',
    'relations/api/v1/authorship-notebook.json': 'b78a6bdcdc030b12a9fa31e9e774077619eab2d2',
}


def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode() + data).hexdigest()


def build():
    inputs = {}
    for path, expected in PINNED.items():
        raw = (ROOT / path).read_bytes()
        assert blob(raw) == expected, ('input changed; restore pinned bytes', path)
        inputs[path] = raw
    raw = inputs[SOURCE]
    lines = raw.decode('utf-8').split('\n')
    register = json.loads(inputs['relations/api/v1/authorship-register.json'])
    notebook = json.loads(inputs['relations/api/v1/authorship-notebook.json'])

    def namespace(line):
        if line < 29:
            return 'front'
        if line < 419:
            return 'part-I'
        if line < 505:
            return 'comparative-apparatus'
        if line < 875:
            return 'part-II'
        if line < 906:
            return 'notes'
        if line < 924:
            return 'unrun'
        return 'companion-relation'

    def span(start, end):
        assert 1 <= start <= end <= len(lines)
        return {'startLine': start, 'endLine': end, 'text': '\n'.join(lines[start-1:end])}

    heading_lines = [i+1 for i, text in enumerate(lines) if re.match(r'^#{1,3} ', text)]
    semantic = {
        13: ('scope-and-provenance', 'source-reported'),
        39: ('declared-partition-result', 'descriptive'),
        57: ('object-conditioning', 'descriptive-with-unrun-base-rate'),
        121: ('doctrinal-interpretation', 'interpretation-not-maker-evidence'),
        166: ('functional-coverage', 'positive-source-reported'),
        205: ('device-correspondence', 'source-reading'),
        243: ('cross-work-completion', 'source-reading-with-comparison-limits'),
        292: ('rival-and-assignment-controls', 'source-reported'),
        322: ('competing-explanations-and-limits', 'school-rival-retained'),
        371: ('functional-result-conclusion', 'not-maker-identification'),
        423: ('heteronymic-model-specification', 'architecture-not-one-family'),
        460: ('scholastic-control-correction', 'person-distinctness-vs-transmission'),
        486: ('comparative-pair-inventory', 'source-reported'),
        521: ('instrument-scope', 'lexical-distributional-only'),
        535: ('instrument-failures-and-validation', 'register-correction-overlay-required'),
        580: ('mixed-results-and-model-cost', 'register-correction-overlay-required'),
        634: ('controls-failed-after-reliance', 'source-reported'),
        660: ('identifiability-argument', 'argument-not-historical-verdict'),
        675: ('conditional-non-null-result', 'band-depends-on-downstream-member'),
        699: ('school-comparisons', 'one-pair-with-language-and-genre-limits'),
        755: ('falsifier-not-triggered', 'not-confirmation'),
        770: ('partition-recovery-ranking', 'descriptive'),
        797: ('withdrawn-proof-step-and-scope', 'epistemic-not-metaphysical'),
        835: ('distributional-conclusion', 'tested-instruments-only'),
        875: ('bibliographic-notes', 'consultation-status-preserved'),
        906: ('unrun-designs', 'not-executed-in-report'),
        924: ('companion-relation', 'companion-title-withheld'),
    }
    sections = []
    for n, start in enumerate(heading_lines):
        end = heading_lines[n+1]-1 if n+1 < len(heading_lines) else len(lines)
        kind, standing = semantic.get(start, ('section-framing', 'source-reported'))
        sections.append({'id': f'ATR-S{start:04d}', 'namespace': namespace(start),
                         'heading': lines[start-1], 'kind': kind, 'standing': standing,
                         **span(start, end)})

    marker = re.compile(r'^\*\*(?:(\d+[a-z]?)\.\*\*|\[([^\]]+)\])')
    markers = [(i+1, marker.match(text)) for i, text in enumerate(lines) if marker.match(text)]
    paragraphs = []
    for n, (start, match) in enumerate(markers):
        boundaries = [len(lines)+1] + [x for x in heading_lines if x > start]
        if n+1 < len(markers):
            boundaries.append(markers[n+1][0])
        label = match.group(1) or '[' + match.group(2) + ']'
        paragraphs.append({'id': f'ATR-P{start:04d}', 'namespace': namespace(start),
                           'sourceLabel': label, **span(start, min(boundaries)-1)})

    numeric_blocks = []
    i = 0
    while i < len(lines):
        if lines[i].startswith('    '):
            start = i+1
            while i < len(lines) and (lines[i].startswith('    ') or not lines[i].strip()):
                i += 1
            end = i
            if re.search(r'\d', '\n'.join(lines[start-1:end])):
                numeric_blocks.append({'id': f'ATR-N{start:04d}', 'kind': 'verbatim-numeric-block', **span(start, end)})
        else:
            i += 1

    assignments = []
    work_data = [
        (184,184,'Plato','T1','encoding','Phaedrus','274b–278b'),
        (185,185,'Plato','T2','substrate','Theaetetus','191c–196b'),
        (186,186,'Plato','T3','decommissioning','Phaedo',None),
        (187,187,'Plato','T4','withholding','Parmenides',None),
        (188,188,'Plato','T5','recovery','Meno','80d–86c'),
        (189,189,'Plato','T6','verification','Sophist','231b–236d'),
        (193,194,'Aristotle','T1','encoding','De interpretatione','16a'),
        (195,196,'Aristotle','T2','substrate','De anima','424a'),
        (197,197,'Aristotle','T3','decommissioning','De anima','III.5'),
        (198,198,'Aristotle','T4','withholding','Metaphysics','B'),
        (199,199,'Aristotle','T5','recovery','De memoria',None),
        (200,201,'Aristotle','T6','verification','Sophistici Elenchi','164a'),
    ]
    for start,end,corpus,slot,function,work,locus in work_data:
        assert lines[start-1].strip().startswith(slot + ' ')
        assignments.append({'id': 'ATR-A-' + corpus.upper() + '-' + slot,
                            'kind': 'source-reported-functional-assignment', 'corpusLabel': corpus,
                            'slot': slot, 'function': function, 'workLabel': work, 'locus': locus,
                            'registeredWorkId': None, 'addressStanding': 'unverified-source-locus',
                            'standing': 'Historical assignment under received-characterisation rule; not a new literary edge or direction judgment.',
                            **span(start,end)})

    def bounded_records(specs, kind):
        return [{'id': id, 'kind': kind, 'standing': standing, **span(start,end)}
                for id,start,end,standing in specs]

    controls = bounded_records([
        ('ATR-C-R1',297,297,'rival-four-causes'),
        ('ATR-C-R2',298,299,'nominal-coverage-with-zero-sharpness'),
        ('ATR-C-R3',300,300,'nominal-coverage-with-work-concentration'),
        ('ATR-C-R4',301,301,'random-control'),
        ('ATR-C-JOHANNINE',307,318,'assignment-rule-ablation-0-of-6-vs-6-of-6'),
        ('ATR-C-SCHOOL',335,355,'school-rival-and-nonblind-specification-retained'),
        ('ATR-C-DIRECT-INHERITANCE',675,695,'conditional-non-null-band-depends-on-one-downstream-member'),
    ], 'historical-control-or-comparison')
    completions = bounded_records([
        ('ATR-X-WAX',245,266,'source-reading-of-unannounced-completion; distinct authorship remains compatible'),
        ('ATR-X-REGRESS',268,276,'source-reading-of-second-argument-shape case; not a calibrated phenomenon'),
    ], 'source-reported-cross-work-completion')
    unrun = [dict(p, kind='unrun-design', standing='explicitly-unrun-in-report')
             for p in paragraphs if p['namespace']=='unrun']

    refs = []
    for i,text in enumerate(lines,1):
        for match in re.finditer(r'\bM(\d+)(?:\s*[–-]\s*M?(\d+))?',text):
            first=int(match.group(1));last=int(match.group(2) or first)
            for number in range(first,last+1):
                targets=[{'id':a['id'],'pointer':f'/measurementAnchors/{j}', 'startLine':a['startLine'],'endLine':a['endLine']}
                         for j,a in enumerate(register['measurementAnchors']) if a['label']==f'M{number}']
                refs.append({'id':f'ATR-REF-M-{i}-{match.start()}-{number}', 'kind':'explicit-measurement-citation',
                             'sourceLine':i,'literal':match.group(0),'label':f'M{number}',
                             'targetCollection':'/relations/api/v1/authorship-register.json','targets':targets,
                             'resolution':'resolved' if targets else 'unresolved'})
    round_occurrences=[]
    for i,text in enumerate(lines,1):
        source_list=re.search(r'EA-NOTEBOOK-01 \(Rounds ([^)]+)\)',text)
        if source_list:
            for item in source_list.group(1).split(','):
                nums=[int(n) for n in re.findall(r'\d+',item)]
                for n in range(nums[0],nums[-1]+1):
                    round_occurrences.append((i,n,source_list.group(0)))
        else:
            for m in re.finditer(r'\bRounds? (\d+)(?:[–-](\d+))?',text):
                for n in range(int(m.group(1)),int(m.group(2) or m.group(1))+1):
                    round_occurrences.append((i,n,m.group(0)))
    for ordinal,(line,n,literal) in enumerate(round_occurrences):
        targets=[{'id':a['id'],'pointer':f'/rounds/{j}','startLine':a['lineStart'],'endLine':a['lineEnd']}
                 for j,a in enumerate(notebook['rounds']) if n in a['rounds']]
        refs.append({'id':f'ATR-REF-R-{line}-{ordinal}','kind':'explicit-notebook-round-citation','sourceLine':line,
                     'literal':literal,'round':n,'targetCollection':'/relations/api/v1/authorship-notebook.json',
                     'targets':targets,'resolution':'resolved' if targets else 'unresolved'})

    overlays = [
        {'id':'ATR-AUDIT-M30','kind':'withdrawn-inference-repeated', 'reportLines':[582,587],
         'finding':'The report repeats 9.4×, P≈0. The register retains 9.4× as token-level description but withdraws the token-independent Poisson inference; its work-level table reports 16/32 vs 1/21, ratio 10.5, Fisher p=0.0007. School transmission remains a live alternative. This is a source correction, not a new rerun.',
         'correctionSource':'/relations/sources/authorship/EA-AUTHORSHIP-MEASURES-01.md','correctionLines':[978,1038]},
        {'id':'ATR-AUDIT-M33','kind':'invalid-validation-panel-repeated','reportLines':[568,578],
         'finding':'The report treats Plato|Xenophon as a known-different truth and cites 1-of-3 agreement. M33 marks the panel invalid because within-cluster pair identities cannot be assumed in either direction. Preserve the historical validation attempt without treating that accuracy as a calibrated result.',
         'correctionSource':'/relations/sources/authorship/EA-AUTHORSHIP-MEASURES-01.md','correctionLines':[277,321]},
        {'id':'ATR-AUDIT-SCOPE','kind':'summary-scope-ambiguity','reportLines':[373,376],
         'finding':'The summary says separation is entirely accounted for by object. The earlier report explicitly limits 0.0571 vs 0.0570 to parity of residual and total dispersions and retains declared-partition Z=+39.18. Preserve the distinction; the parity does not remove the declared corpus separation.',
         'qualificationSource':'self','qualificationLines':[72,93]},
        {'id':'ATR-AUDIT-PREDICTION','kind':'internal-withdrawal','reportLines':[507,517],
         'finding':'The opening calls the failures a predicted result; the later section explicitly withdraws the metaphysical prediction as a proof-step and limits the conclusion to epistemic insufficiency of tested instruments.',
         'qualificationSource':'self','qualificationLines':[797,831]},
    ]
    for collection in [sections,paragraphs,numeric_blocks,assignments,controls,completions,unrun]:
        assert len({x['id'] for x in collection})==len(collection)
        for x in collection:
            assert x['text']=='\n'.join(lines[x['startLine']-1:x['endLine']])
    assert len(assignments)==12 and len(unrun)==7
    assert not [r for r in refs if r['resolution']=='unresolved']
    assert len({p['namespace']+':'+p['sourceLabel'] for p in paragraphs})==len(paragraphs)
    for x in overlays:
        assert 1<=x['reportLines'][0]<=x['reportLines'][1]<=len(lines)
        if 'correctionSource' in x:
            correction_path = x['correctionSource'].lstrip('/')
            correction_lines = inputs[correction_path].decode('utf-8').split('\n')
            start,end = x['correctionLines']
            assert 1 <= start <= end <= len(correction_lines)
            x['correctionSourceBlob'] = PINNED[correction_path]
            x['correctionText'] = '\n'.join(correction_lines[start-1:end])
    assert 'p = 0.0007' in overlays[0]['correctionText']
    assert 'invalid panel' in overlays[1]['correctionText']
    return {
        'schema':'revelationfirst.authorship-technical-report.v1','version':'0.1','release':'0.12.11',
        'standing':'Historical synthesis of already seated research. All section/paragraph/block/assignment projections overlap. No new experiment, independent replication, maker-count verdict, or passage-index addition. Correction overlays qualify source claims without editing the frozen report.',
        'source':{'repository':'leesharks000/alexanarch','commit':'22be1f7a50b99f6f1918a6c41555a2a3def8880b',
                  'path':'data/attachments/ea-measures-report-01/EA-MEASURES-REPORT-01.md','blob':PINNED[SOURCE],
                  'sha256':hashlib.sha256(raw).hexdigest(),'bytes':len(raw),'lines':len(lines),
                  'mirror':'/'+SOURCE,'license':'CC BY 4.0','documentVersion':'v1.0, 2026-08-31',
                  'publicAttachmentDate':'2026-09-01','deposit':'1572','axn':'0664',
                  'publicationCommit':'f63297a9d45f04ab0f96103935879db37ebf2656'},
        'projectionInputs':[{'path':p,'blob':b,'atRelationsCommit':'f15f7c55a774000339aa81b0ae0bd3dc90b4db6f'} for p,b in PINNED.items() if p!=SOURCE],
        'sections':sections,'paragraphs':paragraphs,'numericBlocks':numeric_blocks,
        'functionalAssignments':assignments,'controls':controls,'completions':completions,
        'unrunDesigns':unrun,'citations':refs,'correctionOverlays':overlays,
        'scriptClassification':{
            'path':'data/attachments/ea-measures-report-01/collapse_diagnostic.py',
            'blob':'2286319fbd38584cc2f5a704e078d55cdaa81034',
            'classification':'different-instrument-sibling',
            'evidence':'Header identifies a reference-free model-collapse self-diagnostic and EA-LO-COLLAPSE-DIAGNOSTIC-01 Part II; this file is not recovered execution code for the Greek prose null or the authorship battery.',
            'executionStanding':'not run; not counted as authorship execution code'},
        'unrecovered':['61 individual cross-author Greek null pairs and original leak script','23 within-author pair identities and values','Raw matrices and independent execution environment for reported battery','Any later execution of the seven designs explicitly unrun here'],
        'counts':{'sourceLines':len(lines),'sections':len(sections),'paragraphs':len(paragraphs),
                  'numericBlocks':len(numeric_blocks),'functionalAssignments':len(assignments),'controls':len(controls),
                  'completions':len(completions),'unrunDesigns':len(unrun),'citationOccurrences':len(refs),
                  'measurementCitationOccurrences':sum(r['kind']=='explicit-measurement-citation' for r in refs),
                  'roundCitationOccurrences':sum(r['kind']=='explicit-notebook-round-citation' for r in refs),
                  'correctionOverlays':len(overlays),'newExperimentalObservations':0,'newPassageEvidenceRecords':0},
    }


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    result=build();rendered=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    path=ROOT/OUTPUT
    if args.check:
        assert path.read_text(encoding='utf-8')==rendered,'projection differs; rebuild from pinned sources'
    else:
        path.write_text(rendered,encoding='utf-8')
    print(json.dumps({'status':'verified' if args.check else 'built','counts':result['counts']}))
