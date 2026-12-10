#!/usr/bin/env python3
"""Maintain an evidence-linked workplan checkpoint; no overall completion percentage."""
import argparse,json,importlib.util
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]


def build():
    context=json.loads((ROOT/'relations/sources/september-authorship/context.json').read_text())
    september=json.loads((ROOT/'relations/api/v1/september-authorship.json').read_text())
    philo=json.loads((ROOT/'relations/api/v1/philo-native-audit.json').read_text())
    access=json.loads((ROOT/'relations/api/v1/methods-access-audit.json').read_text())
    dss=json.loads((ROOT/'relations/api/v1/dss-event-coverage.json').read_text())
    assert philo['summary']['files']==31 and philo['summary']['rejectedRows']==0
    c=dict(context['catalogCounts']);s=september['counts']
    c['methodsObservations']=access['counts']['combinedMethodsRecords']
    c['methodsExperiments']=access['counts']['combinedDatasetProjections']
    assert dss['counts']['rankEntriesVerified']==189 and dss['counts']['newObservationRecords']==0
    rows=[
      {'id':'WP1','area':'Inventory and provenance','state':'baseline-inventory-established; ongoing-intake',
       'verifiedOrSeated':[f"{c['ingestionCandidateFiles']} candidate files in baseline inventory",f"{c['methodsInventoryFiles']} pinned methods files",'September source mirrors and distinct code versions hash-checked'],
       'openAcceptance':['Refresh inventories as new sources enter','Resolve current successor of registry-marked superseded notebook editions','Preserve source, projection, design, outcome and interpretation distinctions'],
       'evidence':['/relations/inventory/ingestion-v0.8.json','/relations/api/v1/september-authorship.json'],
       'thisTranche':'Frozen raw-access/cohort inputs match their inventory blobs; overlap and existing DSS coverage checked'},
      {'id':'WP2','area':'Public derivation layers','state':'projected; coverage-review-open',
       'verifiedOrSeated':['Separate public-derivations layer listed in the catalog','Passage union retains 11,348 source records'],
       'openAcceptance':['Check source-specific coverage and retained negative/residue rows','Do not treat whole-map aggregate cells as granular literary edges'],
       'evidence':['/relations/api/v1/public-derivations.json','/relations/api/v1/catalog.json'],
       'thisTranche':'No passage additions; count unchanged'},
      {'id':'WP3','area':'Scholarship and exact source links','state':'registry-and-tags-implemented; exact-locus-review-open',
       'verifiedOrSeated':[f"{c['scholarshipRegistryEntries']} scholarship entries",f"{c['scholarlyRecordTags']} record tags",'Technical report has 69 resolved register/notebook citation occurrences'],
       'openAcceptance':['Connect new classical sources and consultation standing to scholarship records','Verify edition-specific loci before stronger alignment claims','Preserve unavailable/named-not-consulted scholarship and contrary readings'],
       'evidence':['/relations/api/v1/scholarship.json','/relations/api/v1/authorship-technical-report.json'],
       'thisTranche':'Unchanged; September seat provenance and literal checks retained'},
      {'id':'WP4','area':'Native texts: Philo, Josephus, Scrolls','state':'Philo-and-Josephus-file-audits-complete; alignment-and-Scrolls-open',
       'verifiedOrSeated':['31 of 31 Philo files audited; 7,901 rows and 38 physical segments','4 of 4 Josephus files audited',f"{c['scrollDocumentLabels']} registered Scrolls raw document/witness labels",'Three of five Natural Order manifest entries SHA256-checked'],
       'openAcceptance':['Map physical Philo segments to independently verified canonical books','Complete manuscript/fragment/column/line addressing and explicit NC route for Scrolls','Validate cross-edition loci and end-to-end native passage/source retrieval','Check two remaining Natural Order original-XML manifest entries and printed editions'],
       'evidence':['/relations/api/v1/philo-native-audit.json','/relations/api/v1/native-seat-audit-multibook-josephus.json','/relations/api/v1/scrolls-document-audit.json','/relations/api/v1/september-authorship.json'],
       'thisTranche':'Unchanged; full Philo file audit retained, canonical-book/edition and Scrolls acceptance still open'},
      {'id':'WP5','area':'Methods and research history','state':'substantial-ingestion; raw-data-and-reruns-open',
       'verifiedOrSeated':[f"{c['methodsObservations']} December typed methods records / {c['methodsExperiments']} dataset projections",'August register, notebook, original registrations and September technical report seated','All four existing raw-access batches and both cohort versions projected with overlap','All 189 DSS event rank entries verified inside 63 existing comparisons'],
       'openAcceptance':['46 of 60 cohort-v0.2 families have no raw-access batch in the inspected inventory; source bodies and exposures still require review','First-turn/source-proposition eligibility and independent blind outcome scoring remain unrun','Recover 61 cross-author and 23 within-author null pairs and leak script','Recover manifests/configurations needed to reproduce historical axis/battery figures','Continue semantic ingestion of dependency and splice instruments','Complete architectural frame scoring/seals; designs are not execution'],
       'evidence':['/relations/api/v1/methods.json','/relations/api/v1/methods-foreclosure-shard.json','/relations/api/v1/methods-ranking-shard.json','/relations/api/v1/methods-access-shard.json','/relations/api/v1/methods-access-audit.json','/relations/api/v1/dss-event-coverage.json','/relations/api/v1/september-authorship.json'],
       'thisTranche':'Closed existing frozen-batch/cohort intake and DSS ranking coverage; 186 typed metadata/derived rows added, six unknown pairs corrected in view, no new captures or duplicate DSS observations'},
      {'id':'WP6','area':'Comparative composition workspace','state':'field-and-coverage-tools-implemented; calibration-open',
       'verifiedOrSeated':['Field, coverage and MACULA modules listed in catalog','Historical seams and competing explanations retained without forced arrows'],
       'openAcceptance':['Extend multi-anchor role/event transformations and ambiguity handling','Complete heterogeneous calibration, candidate overlap and ablation controls','Integrate work-level structural roles and competing histories'],
       'evidence':['/relations/api/v1/field.mjs','/relations/api/v1/coverage.mjs','/relations/api/v1/macula.mjs'],
       'thisTranche':'Unchanged; no new workspace behavior claimed'},
      {'id':'WP7','area':'Public browsing and verification','state':'data-and-navigation-present; live-mobile-verification-open',
       'verifiedOrSeated':['Catalog and methods landing page expose separate historical collections','Durable workplan progress JSON and Markdown added'],
       'openAcceptance':['Work/participant indexing for later method shards and historical collections','Integrate source/edition/structural browsing and exports','Verify deployed resources, browser network hashes and mobile interactions','Publish omissions and licensing limits'],
       'evidence':['/relations/methods/','/relations/api/v1/catalog.json','/relations/WORKPLAN-PROGRESS.md'],
       'thisTranche':'Combined loader serves the access shard; integration checks pass. Work indexing and live/browser acceptance remain open'},
    ]
    checkpoint={'schema':'revelationfirst.workplan-progress.v1','release':'0.12.14','date':'2026-12-09',
      'plan':'/relations/RESEARCH-PLAN-v0.8.md','planBlobAtCheckpoint':context['planBlob'],
      'baselineCommit':context['baselineCommit'],
      'rule':'Update this checkpoint at each completed tranche: what closed, what advanced, what remains, evidence and verification level. No overall completion percentage: the plan is expansible and file/row counts do not measure acceptance.',
      'verificationLevels':['discovered','source-seated','projection-verified','code-probed','historical-experiment-reproduced','live-browser-verified'],
      'areas':rows,
      'counts':{'decemberMethodsRecords':c['methodsObservations'],'decemberDatasetProjections':c['methodsExperiments'],'passageEvidenceRecords':c['totalIndexedRecords'],'indexedWorkNodes':c['totalIndexedWorks'],'septemberSourceMirrors':s['sourceMirrors'],'septemberHistoricalTableRows':s['tableRows'],'codeRepairsReproduced':4,'unresolvedCodeProbes':1,'philoFilesAudited':31,'philoNativeRows':7901,'philoPhysicalSegments':38,'philoDuplicateRawLabels':918,'rawAccessMetadataRows':34,'rawAccessRecordContentGroups':33,'rawAccessDerivedPairs':29,'cohortMetadataFamilyRows':123,'dssRankEntriesCoverageVerified':189,'historicalExperimentsReproducedThisTranche':0},
      'completedTranches':[{'release':'0.12.12','completed':['September source/section/table intake and version history','Original code-version checks and four repair probes','Seven-area progress checkpoint']},{'release':'0.12.13','completed':['All 31 Philo files audited by pinned hash','All 7,901 rows parsed','38 full-segment, 38 first-section and 31 invalid-range native-selector controls passed']},{'release':'0.12.14','completed':['All four existing frozen raw-access batches and both cohort frames projected','Cumulative correction and duplicate-content controls pass','189 DSS ranking entries verified inside 63 existing records; no duplicate ingestion','Actual combined loader integration passes at 5,084 typed records / 37 dataset projections']}],
      'tranche':{'release':'0.12.14','completed':['Existing frozen raw-access/cohort artifact intake closed','DSS event ranking coverage closed by verifying already seated payloads','Progress and loader updated; no new captures, readers or experimental reruns'],'advanced':['WP1','WP5','WP7'],'unchanged':['WP2','WP3','WP4','WP6'],'stillOpen':['46 cohort families without raw batch in inspected inventory','Source-exposure and blind outcome study acceptance','Full plan acceptance','Canonical book/edition alignment','Historical experiment reproduction','Live browser/mobile verification']},
      'nextQueue':[{'task':'Finish AD/FRAME execution seals and scoring','areas':['WP5','WP6']},{'task':'Scrolls fragment-native addresses and noncommercial route; Philo canonical-book mapping','areas':['WP4','WP7']},{'task':'Work indexing, source traversal and live/mobile checks','areas':['WP3','WP7']},{'task':'Further raw access/exposure recovery and blind source-fidelity study; remaining historical inputs','areas':['WP5']} ]}
    pack=ROOT/'relations/architecture-tests/v0.2'
    seal=json.loads((pack/'seal.json').read_text())
    baseline_path=pack/'lexical-baseline.json'
    has_baseline=baseline_path.exists()
    if has_baseline:
      baseline=json.loads(baseline_path.read_text())
      assert baseline['schema']=='RF-FRAME-LEXICAL-BASELINE/2' and len(baseline['cells'])==56
    release='0.12.16' if has_baseline else '0.12.15'
    checkpoint['release']=release
    checkpoint['counts'].update(architectureCorpusFiles=28,architectureMatrixCells=56,architectureReaderPackets=4,independentArchitectureReaderReturns=0,lexicalBaselineCells=56 if has_baseline else 0)
    rows[0]['verifiedOrSeated'].append('28 pinned Greek/Coptic source files verified for architecture packets')
    rows[0]['thisTranche']='Architecture corpus provenance and exact reader text bytes verified; design artifacts remain distinct from observations'
    rows[4]['verifiedOrSeated'].append('AD/FRAME v0.2 input, contract and four reader packets sealed; empty templates are not results')
    rows[4]['openAcceptance'][-1]='Independent FRAME family-map seal and two complete reader returns; prospective AD held-out/calibrated directional design remains unsealed'
    rows[4]['evidence'].append('/relations/architecture-tests/v0.2/seal.json')
    rows[4]['thisTranche']='Legacy FRAME extraction failures distinguished from FRAME-PAIR; executable exploratory scoring prepared, with no independent reader results'
    rows[5]['verifiedOrSeated'].append('56-cell FRAME contract, six balanced partitions and 16 unrestricted assignments sealed with scorer')
    rows[5]['evidence'].append('/relations/AD-PRED-01-FRAME-PAIR-01-PROTOCOL-v0.2.md')
    rows[5]['thisTranche']='Scoring gates and synthetic controls pass; no actual affinity returns. '+('Registered 56-cell lexical baseline executed separately; no historical direction verdict.' if has_baseline else 'Lexical baseline not yet run; commit packet seal first.')
    rows[6]['thisTranche']='Catalog and methods navigation expose packet seal and protocol; live/mobile acceptance remains open'
    preparation=['28 exact corpus inputs and native reader-row mappings verified','56-cell FRAME contract and four reader packets sealed with scorer','Retrospective AD audit packet prepared; prospective direction test explicitly unsealed','Synthetic scoring/gate checks pass; no independent returns or new methods observations']
    checkpoint['completedTranches'].append({'release':'0.12.15','completed':preparation})
    if has_baseline:
      checkpoint['completedTranches'].append({'release':'0.12.16','completed':['Executed registered lexical baseline after packet-seal commit','All 56 baseline cells and six balanced comparisons retained; unrestricted signs reported without forcing balance']})
    checkpoint['tranche']={'release':release,'completed':checkpoint['completedTranches'][-1]['completed'],'advanced':['WP1','WP5','WP6','WP7'],'unchanged':['WP2','WP3','WP4'],'stillOpen':['Independent FRAME source-family map and two complete reader returns','Prospective AD held-out targets and calibrated rival-history controls','Full plan acceptance','Canonical book/edition alignment and Scrolls fragment-native addresses','Historical experiment reproduction','Live browser/mobile verification']}
    checkpoint['nextQueue']=[{'task':'Scrolls fragment-native addresses and noncommercial route; Philo canonical-book mapping','areas':['WP4','WP7']},{'task':'Work indexing, source traversal and live/mobile checks','areas':['WP3','WP7']},{'task':'Independent FRAME family-map/reader execution and prospective AD calibration; await real inputs','areas':['WP5','WP6']},{'task':'Further raw access/exposure recovery and blind source-fidelity study; remaining historical inputs','areas':['WP5']}]
    if not has_baseline:checkpoint['nextQueue'].insert(0,{'task':'Run registered lexical baseline only after committing the input/contract seal','areas':['WP5','WP6']})
    checkpoint['architectureStatus']=seal['status']
    if has_baseline:checkpoint['architectureStatus']['FRAME-PAIR-01']+='; lexical baseline completed separately, no independent reader result'
    review=ROOT/'relations/architecture-tests/v0.2/SCOPE-REVIEW.md'
    if review.exists():
      checkpoint['release']='0.12.17'
      completed=['Expanded custody ledger read at pinned blob d5bbc659d0a617fd3eec414b4592e25a49e75f05','Eastern author-name versus letter-position mismatch and affinity/orientation distinction recorded','v0.2 reader execution held for scope revision; original seal and numerical baseline preserved']
      checkpoint['completedTranches'].append({'release':'0.12.17','completed':completed})
      checkpoint['tranche']={'release':'0.12.17','completed':completed,'advanced':['WP1','WP5','WP6'],'unchanged':['WP2','WP3','WP4','WP7'],'stillOpen':['Expanded custody projection and stable revision/row correspondence','Architecture population/outcome revision before another execution seal','Independent readers, source-family coding and calibrated prospective AD','Canonical-book and Scrolls native alignment','Live browser/mobile verification']}
      checkpoint['architectureStatus']['FRAME-PAIR-01']='v0.2 preparation retained; reader execution held for author-name population/outcome scope revision; lexical baseline is descriptive only'
      rows[0]['thisTranche']='Expanded custody notebook inspected; existing 69-record projection remains pinned to an older edition and is not current coverage'
      rows[4]['openAcceptance'][-1]='Revise FRAME author-name population and outcome scope before reader execution; independent inputs and prospective AD calibration remain absent'
      rows[4]['thisTranche']='Custody scope review records mismatch with v0.2; no reader work or new methods observations'
      rows[5]['thisTranche']='Distinguish author-name architecture, Gospel orientation and literary affinity; original sealed baseline retained without a forecast verdict'
      rows[5]['evidence'].append('/relations/architecture-tests/v0.2/SCOPE-REVIEW.md')
      checkpoint['nextQueue'].insert(0,{'task':'Refresh expanded custody projection with revision correspondence; revise architecture author-name population and outcome scope before new scoring','areas':['WP1','WP5','WP6']})
    native_path=ROOT/'relations/api/v1/native-mapping-controls.json'
    if native_path.exists():
      native=json.loads(native_path.read_text());assert native['status']=='passed'
      counts=native['counters'];assert counts['philoRowsSelected']==7901 and counts['scrollRowsSelected']==52878
      mapping=json.loads((ROOT/'relations/api/v1/philo-book-map.json').read_text())
      scrolls=json.loads((ROOT/'relations/api/v1/scrolls-native-index.json').read_text())
      checkpoint['release']='0.12.18'
      completed=['All 31 original Philo XML files verified and every one of 7901 repaired rows text-matched','All 38 physical Philo segments mapped to explicit XML books or section-only works','52878 Scrolls rows indexed under 11179 exact source-unit labels; joins and letters preserved','Native retrieval, SHA/Git hashes and cold/warm-cache noncommercial access gates pass','Native reader and source/license documentation implemented; browser launch blocked by absent executable']
      checkpoint['completedTranches'].append({'release':'0.12.18','completed':completed})
      checkpoint['tranche']={'release':'0.12.18','completed':completed,'advanced':['WP1','WP4','WP6','WP7'],'unchanged':['WP2','WP3','WP5'],'stillOpen':['Original Text-Fabric parent/node hierarchy and annotation channels','Independent printed and cross-edition collation; historically ambiguous relation loci','Live/mobile browser and remote-source CORS verification','Expanded custody projection and architecture scope revision','Historical experiment reproduction and independent readers']}
      checkpoint['counts'].update(philoRowsXmlTextMatched=7901,philoMappedSourceSegments=38,philoExplicitSourceBooks=11,scrollNativeRows=52878,scrollNativeSourceUnits=scrolls['counts']['sourceUnits'],scrollComplexUnitLabels=scrolls['counts']['complexUnitLabels'])
      rows[0]['thisTranche']='64 source inputs verified against two pinned manifests; no new passage or methods observations'
      rows[3]['state']='edition-qualified-Philo-book-map-and-Scrolls-flat-addressing-verified; original-node-and-live-acceptance-open'
      rows[3]['verifiedOrSeated'].extend(['31 original Philo XML / repaired-text pairs verified; 7901 exact section-text matches','38 source segments mapped: 11 explicit books and 27 section-only works','52878 Scrolls native rows / 11179 opaque source units indexed','Explicit noncommercial native-reader route implemented with verified source loader'])
      rows[3]['openAcceptance']=['Recover original Text-Fabric parent/fragment/column nodes and full uncertainty/correction/alternate/removal channels','Independently collate printed and other editions; resolve ambiguous historical relation citations','Verify deployed/native reader, remote CORS and mobile interactions','Check two remaining Natural Order original-XML manifest entries and printed editions']
      rows[3]['evidence'].extend(['/relations/api/v1/philo-book-map.json','/relations/api/v1/scrolls-native-index.json','/relations/api/v1/native-mapping-audit.json','/relations/api/v1/native-mapping-controls.json','/relations/native/'])
      rows[3]['thisTranche']='Edition-qualified book mapping and exact flat-source addressing closed; original-node hierarchy, other annotation channels and live/cross-edition checks remain open'
      rows[4]['thisTranche']='No new methods records or independent reader results; architecture scope-review hold remains in force'
      rows[5]['verifiedOrSeated'].append('Native Philo/Scrolls loader and selectors verify hashes and preserve source-unit identity')
      rows[5]['thisTranche']='Native retrieval module added; literary affinity, historical direction and work-level architecture remain separate'
      rows[6]['verifiedOrSeated'].append('Native passage reader linked from atlas, with source terms and explicit Scrolls opt-in')
      rows[6]['thisTranche']='Page implemented and module syntax/core controls pass; browser could not launch because executable is absent, so no live/mobile acceptance'
      rows[6]['evidence'].extend(['/relations/NATIVE-ADDRESSING.md','/relations/api/v1/native-browser-controls.json'])
      checkpoint['nextQueue']=[q for q in checkpoint['nextQueue'] if q['task']!='Scrolls fragment-native addresses and noncommercial route; Philo canonical-book mapping']
      checkpoint['nextQueue'].append({'task':'Original Scrolls Text-Fabric hierarchy/annotations, historical Philo locus disambiguation and independent edition collation','areas':['WP3','WP4']})
    bridge_path=ROOT/'relations/api/v1/scrolls-tf-controls.json'
    if bridge_path.exists():
      bridge=json.loads((ROOT/'relations/api/v1/scrolls-tf-bridge.json').read_text())
      controls=json.loads(bridge_path.read_text());assert controls['status']=='passed' and controls['checks']['readableRowsJoined']==52878
      loci=json.loads((ROOT/'relations/api/v1/philo-locus-resolution.json').read_text())
      checkpoint['release']='0.12.19'
      completed=['14 original TF features and both flat source files verified against manifest hashes','All 52878 emitted rows joined to original line/fragment/scroll/sign nodes and five annotation channels','17 whitespace-only original lines retained; four reused raw scroll labels and three shared flat-unit groups retain separate original nodes','Independent source-feature rendering reproduces every flat line under declared normalization','1371 existing Philo participant loci reviewed: 946 unique current-edition candidates and 425 ambiguous books retained','Consent/hash/source-identity/feature-scope controls pass; native page exposes optional original annotation details']
      checkpoint['completedTranches'].append({'release':'0.12.19','completed':completed})
      checkpoint['tranche']={'release':'0.12.19','completed':completed,'advanced':['WP1','WP3','WP4','WP6'],'unchanged':['WP2','WP5','WP7'],'stillOpen':['425 ambiguous Philo participant citations need original quotation/context evidence','Other relation collections and nonstandard citation coverage','Independent printed/manuscript-image collation and physical fragment joins','Live/mobile/deployed browser verification','Expanded custody projection and architecture scope revision','Historical reruns and independent readers']}
      checkpoint['counts'].update(scrollRowsOriginalNodesJoined=52878,scrollOriginalLineNodes=52895,scrollOmittedWhitespaceLines=17,scrollOriginalFragmentNodes=11182,scrollOriginalScrollNodes=1001,philoReportedParticipantsReviewed=1371,philoUniqueCurrentEditionCandidates=946,philoAmbiguousParticipantsRetained=425)
      rows[0]['thisTranche']='Original TF source and flat export reconciled; omitted blank lines and reused node labels recorded without new evidence records'
      rows[2]['thisTranche']='Existing Philo citation participants now have explicit edition-qualified candidate loci; 425 ambiguous cases remain open'
      rows[2]['evidence'].append('/relations/api/v1/philo-locus-resolution.json')
      rows[3]['state']='original-TF-node-and-five-sign-annotation-bridge-verified; historical-locus-and-independent-collation-open'
      rows[3]['verifiedOrSeated'].extend(['All 52878 emitted Scrolls rows linked to original sign/line/fragment/scroll nodes','All direct reconstruction/uncertainty/correction/alternate/removal sign flags linked','17 whitespace-only original line nodes retained outside flat export','1371 Philo reported participants enumerated against verified book map'])
      rows[3]['openAcceptance']=['Adjudicate 425 ambiguous Philo citations from original quotation/context; audit other relation collections','Independently collate printed editions/manuscript images and verify physical joins; original TF has no separate column node type','Verify deployed/native reader, remote CORS and mobile interactions','Check two remaining Natural Order original-XML manifest entries and printed editions']
      rows[3]['thisTranche']='Original-node hierarchy and five direct-sign annotation channels closed within the pinned TF model; source normalization fully reproduced, physical/cross-edition claims remain open'
      rows[3]['evidence'].extend(['/relations/api/v1/scrolls-tf-bridge.json','/relations/api/v1/scrolls-tf-controls.json','/relations/api/v1/philo-locus-resolution.json'])
      rows[5]['thisTranche']='Optional source-node/annotation attachment added with separate slot coordinates, hash/source identity checks and cold/warm-cache noncommercial gates'
      rows[6]['thisTranche']='Original-node details implemented in native reader; browser/mobile/deployed behavior still unverified'
      checkpoint['nextQueue']=[q for q in checkpoint['nextQueue'] if q['task']!='Original Scrolls Text-Fabric hierarchy/annotations, historical Philo locus disambiguation and independent edition collation']
      checkpoint['nextQueue'].append({'task':'Resolve 425 ambiguous Philo participant citations from source quotations/context; extend coverage and collate independent editions/images','areas':['WP3','WP4']})
    custody_check=ROOT/'relations/api/v1/custody-scope-indexing-controls.json'
    if custody_check.exists():
      control=json.loads(custody_check.read_text());assert control['status']=='passed'
      ledger=json.loads((ROOT/'relations/api/v1/custody-ledger.json').read_text());methods_work=json.loads((ROOT/'relations/api/v1/methods-work-index.json').read_text());resources=json.loads((ROOT/'relations/api/v1/work-resource-index.json').read_text())
      checkpoint['release']='0.12.20'
      completed=['Current custody source census: 112 relation rows, seven reported count summaries, 54 prose blocks and three dated session interpretations','All 69 legacy projected rows correspond to exact current bodies; no duplicate passage ingestion','Architecture entity/outcome scope revised: four received eastern names, seven letters, three unrecovered positions; no new execution seal','Methods participant preservation repaired and work index rebuilt over all 5084 combined records; direct/locus/scope links distinguished','65-work resource browser connects custody, methods and provisional architecture; exact-data and frozen-seal controls pass']
      checkpoint['completedTranches'].append({'release':'0.12.20','completed':completed})
      checkpoint['tranche']={'release':'0.12.20','completed':completed,'advanced':['WP1','WP3','WP5','WP6','WP7'],'unchanged':['WP2','WP4'],'stillOpen':['Primary-source reinspection and atomic relation extraction beyond the notebook table census','Architecture measurement, calibration, missing texts and independent execution inputs','Historical-collection indexing outside combined methods base/shards','Unregistered named classical sources and exact edition loci','Live/mobile/deployed browsing verification','Historical reruns and independent readers']}
      checkpoint['counts'].update(custodyNotebookTableRows=112,custodyBrowseRecords=122,custodyLegacyCorrespondences=69,custodyWorkIds=51,methodsWorkIdsLinked=16,methodsRecordsWithWorkLinks=2599,workResourceIds=65,architectureReceivedEasternNames=4,architectureUnrecoveredPositions=3)
      checkpoint['architectureStatus']['FRAME-PAIR-01']='Entity/outcome scope revised; old v0.2 seal retained and reader execution held; revised measurement/calibration/execution seal still outstanding'
      rows[0]['thisTranche']='Exact old/current source mirrors and complete table/prose coverage; 69 old projected rows map without duplicate ingestion'
      rows[0]['evidence'].append('/relations/api/v1/custody-ledger.json')
      rows[2]['thisTranche']='Work discussion tags and unresolved named-source queue exposed; source statuses preserved and no new scholarship verification inferred'
      rows[4]['verifiedOrSeated'].append('Combined methods records now indexed by explicit participant, reported locus or declared experiment scope; source payloads unchanged')
      rows[4]['thisTranche']='Repaired shard participant preservation and rebuilt all work links; counts remain 5084 records / 37 dataset projections'
      rows[4]['openAcceptance'][-1]='Architecture entity/outcome revision complete; revised measurement, calibration, independent family coding/reader execution and prospective AD still outstanding'
      rows[4]['evidence'].append('/relations/api/v1/methods-work-index.json')
      rows[5]['verifiedOrSeated'].append('Typed current architecture preserves four received eastern name groups, missing positions, work populations and distinct outcome channels')
      rows[5]['thisTranche']='Entity/outcome scope closed as a revision; 44-cell partial and 56-cell sensitivity populations distinguished without a new run'
      rows[5]['evidence'].append('/relations/api/v1/architecture-scope.json')
      rows[6]['verifiedOrSeated'].append('Current custody browser and 65-work resource index implemented; methods scope links can be excluded')
      rows[6]['openAcceptance'][0]='Extend indexing to historical collections outside combined methods and resolve unregistered named-source identities'
      rows[6]['thisTranche']='Actual-data index and source/provenance controls pass; new page syntax/element checks pass, browser/mobile/deployed acceptance remains open'
      rows[6]['evidence'].extend(['/relations/custody/','/relations/work-index/','/relations/api/v1/custody-scope-indexing-controls.json'])
      checkpoint['nextQueue']=[{'task':'Extend historical-collection work indexing and exact classical-source links; retain unresolved identities','areas':['WP3','WP5','WP7']},{'task':'Verify deployed readers, network/source hashes and mobile interactions','areas':['WP7']},{'task':'Develop and calibrate outcome-specific architecture measurement before a new execution seal; independent inputs remain required','areas':['WP5','WP6']},{'task':'Adjudicate Philo historical loci and new custody source claims; continue independent edition/image checks','areas':['WP3','WP4']},{'task':'Further raw access/exposure recovery, source-fidelity study and missing historical rerun inputs','areas':['WP5']}]
    review_path=ROOT/'relations/sources/research/instrument-review-2026-12-09.json'
    if review_path.exists():
      review=json.loads(review_path.read_text())
      assert review['counts']['uniquePassageRecords']==checkpoint['counts']['passageEvidenceRecords']
      assert review['counts']['combinedMethodsRecords']==checkpoint['counts']['decemberMethodsRecords']
      checkpoint['latestReview']={k:review[k] for k in ['date','version','sourceCommit','dataRelease','introduction','report','sourceDrift','architectureDrift','verification','calibrationUpdate']}
      checkpoint['latestReview']['machineReview']='/relations/api/v1/instrument-review.json'
      checkpoint['latestReview']['researchIntake']=[{'id':r['id'],'indexedInCombinedMethods':r['indexedInCombinedMethods'],'standing':r['standing']} for r in review['newResearch']]
      checkpoint['interfaceProgressMarkdown']=review.get('interfaceProgressMarkdown','')
      checkpoint['nextQueue']=review['nextQueue']
      rows[0]['openAcceptance'].append('Current custody source has advanced beyond its pinned projection; refresh with exact revision correspondence')
      rows[4]['openAcceptance'].insert(0,'Reconcile UNIT-CAL-01 summary counts and ingest all six new E6/calibration identities; retain distinct gates, target-calibration failure, verse recovery and corrected church-test scope')
      rows[4]['evidence'].append('/relations/api/v1/instrument-review.json')
      rows[6]['state']='live-desktop-graph-verified; native-mobile-and-all-route-acceptance-open'
      rows[6]['verifiedOrSeated'].append('Graph-first interface and dedicated home/nav entrance; recorded live desktop checks for search/selection, zoom, drag/reset, source layers and fullscreen fallback')
      rows[6]['verifiedOrSeated'].append('Standalone instrument introduction and dated source/data review implemented')
      rows[6]['evidence'].extend(['/relations/introduction/','/relations/INTRODUCTION.md','/relations/explorer/WORKING-MODEL.md','/relations/INSTRUMENT-REVIEW-2026-12-09.md'])
      rows[6]['thisTranche']='Latest review distinguishes indexed release, live desktop interface checks, newer source/tests awaiting intake and open native/mobile acceptance'
    spec=importlib.util.spec_from_file_location('workplan_current',ROOT/'relations/api/v1/workplan-current.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module.apply_current_refresh(checkpoint,ROOT)


def markdown(p):
    out=['# Relations workplan progress','',f"Checkpoint: v{p['release']} · {p['date']}",'',
      '[Workplan](RESEARCH-PLAN-v0.8.md) · [Machine-readable checkpoint](api/v1/workplan-progress.json)','',p['rule'],'',
      '| Plan area | Established / advancing | Acceptance still open |','|---|---|---|']
    for r in p['areas']:
      out.append('| '+r['id']+' — '+r['area']+' | '+'; '.join(r['verifiedOrSeated'])+' | '+'; '.join(r['openAcceptance'])+' |')
    out+=['','## Current tranche','',f"v{p['release']}: "+'; '.join(p['tranche']['completed'])+'.','',
      f"December methods: **{p['counts']['decemberMethodsRecords']:,} typed records / {p['counts']['decemberDatasetProjections']} dataset projections**. Passage evidence: **11,348 records across 198 indexed nodes**. The 186 added access/cohort rows are metadata or derived pairs, not new captures or independent samples. September historical projections remain separate.",'',
      'Four bounded code repairs reproduced; one unresolved koronis normalization probe. These are engineering checks, not historical corpus reruns. Three of five facing-seat manifest entries verified; two original XML entries and printed-edition checks remain open.','',
      '## Next queue','']
    out += [f"{i}. {x['task']} ({', '.join(x['areas'])})." for i,x in enumerate(p['nextQueue'],1)]
    if p.get('interfaceProgressMarkdown'):
      out+=['',p['interfaceProgressMarkdown'].strip()]
    if p.get('latestReview'):
      r=p['latestReview']
      out+=['','## Latest instrument review — '+r['date'],'',
        '[Read the introduction]('+r['introduction']+') · [Dated status review]('+r['report']+') · [Machine review]('+r['machineReview']+')','',
        'The indexed data release remains v'+r['dataRelease']+'. The newer custody notebook and formulation are ahead of that projection. All six E6/calibration identities remain outside the combined methods records; source-summary arithmetic must be reconciled before intake. UNIT-CAL-02 passes its own revised gate, but UNIT-CAL-03 fails to recover the known Galatians–Revelation relation. E6-CH-01 and E6-CH-02 retain their failed numerical gates as vocabulary results and are set aside as tests of the frame. UNIT-CAL-04 recovers supplied partners at verse grain under all three scores. The [calibration development brief]('+r['calibrationUpdate']['brief']+') defines the target, transfer checks and queue 28.','',
        'Live desktop checks for the graph are recorded separately from open native-reader, remote-source, mobile and all-route acceptance. The revised next queue above is the instrument development queue; the working formulation keeps its own research sequence.']
    return '\n'.join(out)+'\n'


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');args=parser.parse_args()
    p=build();spec=importlib.util.spec_from_file_location('workplan_current',ROOT/'relations/api/v1/workplan-current.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);outputs={'relations/api/v1/workplan-progress.json':json.dumps(p,ensure_ascii=False,indent=2)+'\n','relations/WORKPLAN-PROGRESS.md':module.current_markdown(p)}
    assert [x['id'] for x in p['areas']]==[f'WP{i}' for i in range(1,8)]
    assert p['counts']['decemberMethodsRecords']==5410 and p['counts']['passageEvidenceRecords']==11348
    for path,text in outputs.items():
      if args.check:assert (ROOT/path).read_text()==text,path
      else:(ROOT/path).write_text(text)
    print(json.dumps({'status':'verified' if args.check else 'built','areas':7,'counts':p['counts']}))
