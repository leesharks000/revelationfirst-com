#!/usr/bin/env python3
"""Prepare hashed input/reader packets; this command does not score affinities."""
import argparse,hashlib,itertools,json,re,unicodedata
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DEST=ROOT/'relations/architecture-tests/v0.2'
SALT='RF-AD-FRAME-v0.2-20261209'


def digest(b):return hashlib.sha256(b).hexdigest()
def ordered(xs,key):return sorted(xs,key=lambda x:digest((SALT+'|'+key+'|'+str(x)).encode()))
def render(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))+'\n'
def words(s):
    s=''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn').replace('ς','σ')
    return re.findall(r'[\u0370-\u03ff\u1f00-\u1fff]+',s)


def build(source_dir):
    input_manifest=DEST/'corpus-inputs.json'
    inputs=json.loads((input_manifest if input_manifest.exists() else source_dir/'inputs.json').read_text());texts=[];admin=[];book_to_id={}
    catalog_bytes=(ROOT/'relations/api/v1/text-catalog.json').read_bytes()
    assert hashlib.sha1(f'blob {len(catalog_bytes)}\0'.encode()+catalog_bytes).hexdigest()=='7e0274bcf8536fbaf9a55eae42d72b701a17e824'
    known={f['id']:f for f in json.loads(catalog_bytes)['files'] if f['seat']=='gnt-nestle1904' or f['id']=='coptic-gnostic:text/thomas-gospel-cop.txt'}
    assert {f['id'] for f in inputs}==set(known) and len(inputs)==28
    for f in inputs:
        assert all(f[k]==known[f['id']][k] for k in ['sha256','url','edition','license','language'])
        b=(source_dir/f['cacheName']).read_bytes();assert digest(b)==f['sha256'],f['id']
        tid='X'+digest((SALT+'|'+f['id']).encode())[:12]
        units=[];addresses={}
        for line in b.decode().splitlines():
            if not line.strip():continue
            ref,text=line.split('\t',1);uid=f'{tid}:u{len(units)+1:04d}'
            units.append({'id':uid,'ordinal':len(units)+1,'text':text});addresses[uid]=ref
        assert units
        texts.append({'id':tid,'language':f['language'],'units':units,'exposureTokens':len(words(' '.join(u['text'] for u in units))) if f['language']=='grc' else len(' '.join(u['text'] for u in units).split())})
        admin.append({'textId':tid,'sourceId':f['id'],'url':f['url'],'sha256':f['sha256'],'gitBlob':f['gitBlob'],'bytes':f['bytes'],'edition':f['edition'],'license':f['license'],'nativeAddresses':addresses,'addressLimit':'Native row labels; Coptic physical numbering is not independently mapped to Thomas logia.'})
        if f['seat']=='gnt-nestle1904':book_to_id[Path(f['file']).stem]=tid
        else:book_to_id['Thomas-Coptic']=tid
    assert len(book_to_id)==28
    east={'James':['Jas'],'1Peter':['1Pet'],'2Peter':['2Pet'],'1John':['1John'],'2John':['2John'],'3John':['3John'],'Jude':['Jude']}
    west={'Corinth':['1Cor','2Cor'],'Ephesus':['Eph'],'Philippi':['Phil'],'Colossae':['Col'],'Galatia':['Gal'],'Thessalonica':['1Thess','2Thess'],'Rome':['Rom']}
    groups=[]
    for side,items in [('east',east),('west',west)]:
        for label,books in items.items():
            gid='P'+digest((SALT+'|group|'+label).encode())[:10]
            groups.append({'id':gid,'label':label,'side':side,'books':books,'texts':[book_to_id[b] for b in books]})
    gospels=[{'id':'G'+digest((SALT+'|gospel|'+book).encode())[:10],'book':book,'texts':[book_to_id[book]]} for book in ['Matt','Mark','Luke','John']]
    matrix=[{'id':g['id']+'-'+t['id'],'groupId':g['id'],'gospelId':t['id']} for g in groups for t in gospels]
    assert len(matrix)==56 and sum(len(g['books']) for g in groups)==16
    shared={'schema':'RF-ARCH-READER-TEXTS/1','standing':'Exact source text by opaque identifiers. No author/title redaction inside Greek/Coptic. Recognition must be reported; no claim of blindness to textual identity.','texts':texts}
    shared_content=render(shared);shared_hash=digest(shared_content.encode())
    contract={'schema':'RF-FRAME-PAIR-CONTRACT/2','id':'FRAME-PAIR-01','version':'0.2','standing':'Prospective scoring contract after exploratory discovery; no result. Input/matrix/packet preparation sealed now. Independent family-map seal and two reader returns still required.','priorExposure':'Admin knows the forecast and prior Mark/Luke vs Matthew/John suggestion. No independent reader returns exist here. Corpus and general literary identities are familiar; do not claim pristine target blindness.',
      'populations':{'primaryGroups':14,'easternWorkPositions':7,'westernAddressGroups':7,'individualEpistolaryTexts':16,'gospels':4,'primaryTexts':20,'sensitivityBooks':['Heb','1Tim','2Tim','Titus','Phlm'],'sensitivityRule':'Separate reports only; no reassignment into primary groups. Acts and Revelation are outside the FRAME primary population.'},
      'segmentation':'All native source rows, in source order, are the frozen candidate universe. Evidence may span contiguous rows within one text. All 56 group/Gospel cells require full review. Lexical seeds may guide discovery but cannot restrict role/sequence evidence to shared-word candidates.',
      'channels':{'verbal':{'range':[0,1,2],'0':'none','1':'shared but not distinctive configuration','2':'explicit distinctive verbal configuration, quoted at exact unit IDs'},'roleSequence':{'range':[0,1,2],'0':'none','1':'generic or uncertain role/sequence resemblance','2':'explicit multi-role or ordered transformation with exact source and target unit IDs'},'commonSource':{'range':[0,1,2,None],'0':'No common-source coverage found in the sealed search scope; not proof of independence','1':'partial common-source coverage','2':'configuration covered by an identified common source','null':'unknown/unreviewed; cannot enter conditioned inferential scoring'},'residue':'Free-text retained per evidence item, with no fitted penalty or reward. Null and ambiguous alternatives remain explicit.'},
      'evidenceRule':'Up to three non-overlapping evidence units per cell; each has exact unit IDs on both sides. Fewer than three receives zero filler only when the reader declares the entire cell reviewed; incomplete cells are missing, never zero. Evidence can have disjoint vocabulary. Each reader codes independently and reports identity recognition.',
      'aggregation':{'itemRaw':'(verbal + roleSequence) / 4','itemConditioned':'itemRaw * (1 - commonSource/2); unknown commonSource blocks conditioned inference','cell':'sum of at most 3 item scores / 3; two readers averaged with equal weight','density':'cell score * 1000000 / (source-group Greek tokens * Gospel Greek tokens); equal weight per group after address aggregation','gospelContrast':'(mean west density - mean east density) / (mean west density + mean east density); zero denominator means no evidence and is flagged. No normalization across Gospels that could force mixed signs.','lexicalBaseline':'Separate bag-only baseline over the same native-row universe, normalized by the same exposure rule. It cannot count as the role/sequence channel and has not been run here.'},
      'clusterGate':{'stage1':'Two independent family/episode codings are reconciled before affinity scoring or key disclosure. Seal a file mapping every scored evidence item to an independent family cluster and list union links. Until its bytes/hash are registered, inferential scoring is disabled.','unionRules':['Overlapping native source or Gospel rows are one cluster','Synoptic homologous episodes are unioned even with different wording','Shared LXX/Scrolls/Philo/Josephus or other common-source ancestry is one family','Unknown ancestry is not declared independent; report it separately'],'minimumEligibleClusters':8},
      'comparisons':{'balancedPartitions':[list(x) for x in itertools.combinations([g['id'] for g in gospels],2)],'unrestrictedAssignments':[list(x) for x in itertools.product([-1,1],repeat=4)],'noDifference':'All contrasts zero; never force a balanced partition','suggestedPairing':'Mark/Luke west, Matthew/John east: secondary, not adopted by author and not primary'},
      'null':{'unit':'Independent source-family cluster; preserve its entire four-Gospel contribution vector','statistic':'Maximum mean signed contrast over all six oriented balanced partitions; report best/runner-up margin','algorithm':'Sign-flip whole cluster vectors; enumerate all 2^F signs when F<=16, otherwise sample 10000 signs with seed 20261209. Use (b+1)/(N+1). Never derive p from the six partitions alone.','ineligible':'No independent-cluster claim or p-value when the cluster gate fails'},
      'decision':{'minimumAbsoluteContrast':0.10,'globalPermutationP':0.05,'interval':'2000 cluster-bootstrap resamples, seed 20261209; all four 95% contrast intervals must exclude zero','stability':'At least 80% agreement on the same winning partition and contrast signs under leave-one-family and leave-one-epistolary-group-out, both reported','balance':'Unrestricted solution must actually have two positive and two negative contrasts, each meeting threshold. All-same or ties do not confirm balance.','failure':'Any missing reader/cell, unresolved exposure or failed eligibility yields incomplete/unestimable, not evidence for the forecast','direction':'Affinity never licenses historical priority.'},
      'lexicalBaselineExact':'Full-row Greek token-set Jaccard, aggregating letters within each address group. Lowercase, remove diacritics, fold final sigma; no lemmatization or stop-word deletion. Apply the same token-exposure density and within-Gospel west/east contrast. Baseline is reported separately, not a reader or role score.',
      'normalizationLimit':'The three-evidence cap and exposure density are instrument choices, not validated measures of literary dependence. No general confirmatory claim without calibration or a newly sealed revision. Current thresholds govern exploratory descriptive acceptance only.',
      'executionStatus':'packet-preparation-sealed; lexical baseline, family-map seal and reader scoring pending'}
    ad={'schema':'RF-AD-PRED-CONTRACT/2','id':'AD-PRED-01','version':'0.2','standing':'Retrospective independent re-audit packet sealed; genuinely prospective directional prediction remains UNSEALED. No target-derived pattern promoted to a new forecast.','developmentDisclosure':['Thomas 22/37/114 versus Revelation 1/3/12 already known','115-unit generation and 22-member body pass already explored','Body/vesture, dispersed Laodicea, concentrated Thyatira and Synoptic-surplus findings already exposed'],
        'texts':[book_to_id['Rev'],book_to_id['Thomas-Coptic']],
        'inventoryRule':'Audit every body/vesture item, commission and eligible act in both complete texts, with exact native row IDs; do not restrict to the 22 prior member rows or three exemplars. Coptic/Greek alignment and recognition must be explicit.',
        'states':['unsearched','searched-no-match','ambiguous','internal-closure','candidate-occupied','independently-supported-loss'],
        'coding':['body','vesture','commission','withholding','closure','act','alternative-sense'],
        'sourceAnchors':[{'id':'AD-D01','locus':'Rev 1:19','role':'writing commission','multiplicity':None,'closure':'Test internal fulfillment first'},{'id':'AD-D02','locus':'Rev 2–3','role':'seven addressed messages','multiplicity':7,'closure':'Received seven addressed messages do not establish seven external author identities'},{'id':'AD-D03','locus':'Rev 10:4','role':'withheld seven thunders','multiplicity':7,'closure':'Explicitly unwritten; no inference that their contents survive elsewhere'},{'id':'AD-D04','locus':'Rev 10:11','role':'renewed prophecy commission','multiplicity':None,'closure':'Do not reward an unconstrained number of external occupants'},{'id':'AD-D05','locus':'Thomas 13','role':'withheld three words','multiplicity':3,'closure':'Development anchor; no numerical identity with seven thunders'}],
        'developmentSources':{'generationCommit':'d4517a5e46f137415f6f3d407ef4640261e0b746','bodyPassCommit':'104fb84e81d8f638cc239cec12f05abcd3a54ff7','collection':'/relations/api/v1/architecture-reading-v03.json','standing':'Already exposed exploratory readings, not held-out targets'},
        'unsealedProspectiveRequirements':['A target set withheld from position-generation readers','Positions/multiplicity/closure/operators and rival organizing books frozen before target release','Known-direction and reverse/retrospective controls under the same information budget','Calibrated false positives and historical-rival discrimination before any priority verdict'],
        'executionStatus':'retrospective-audit-packet-preparation-sealed; prospective-directional-test-not-sealed'}
    outputs={'corpus-inputs.json':render(inputs),'reader-texts.json':shared_content,'frame-contract.json':render(contract),'ad-contract.json':render(ad)}
    admin_map={'schema':'RF-ARCH-ADMIN-KEY/1','standing':'Administrator key; exclude from reader delivery. Public availability cannot establish compliance or blindness.','groups':groups,'gospels':gospels,'sourceProvenance':admin,'primaryMatrix':matrix}
    outputs['admin-key.json']=render(admin_map)
    for reader in ['A','B']:
        gp=ordered([g['id'] for g in groups],'groups-'+reader);gg=ordered([g['id'] for g in gospels],'gospels-'+reader)
        packet={'schema':'RF-FRAME-READER-PACKET/2','reader':reader,'stage':'family/episode coding before affinity scoring','textsFile':'reader-texts.json','textsSha256':shared_hash,'instructions':['Do not open admin-key, forecast, exploratory readings or another reader\'s return','Report recognized identities and prior exposure; do not assert blindness to identities','Read each source group and Gospel completely; vocabulary overlap is not the only channel','Return source-family/episode coding first; scoring remains disabled until that mapping is reconciled and hashed'],'sourceGroups':[{'id':g,'textIds':next(x['texts'] for x in groups if x['id']==g)} for g in gp],'gospelTexts':[{'id':g,'textIds':next(x['texts'] for x in gospels if x['id']==g)} for g in gg],'matrix':ordered(matrix,'matrix-'+reader)}
        outputs['frame-reader-'+reader+'.json']=render(packet)
        template={'schema':'RF-FRAME-RETURN/2','reader':reader,'declaration':{'independent':None,'didNotViewAdminOrOtherReturns':None,'recognition':[],'priorExposure':None},'familyMapSealSha256':None,'cells':[{'id':x['id'],'searchedComplete':None,'evidence':[],'nullOrAmbiguousNote':None} for x in packet['matrix']],'standing':'Empty template, not a reader return; no scores'}
        outputs['frame-return-template-'+reader+'.json']=render(template)
        outputs['ad-reader-'+reader+'.json']=render({'schema':'RF-AD-READER-PACKET/2','reader':reader,'textsFile':'reader-texts.json','textsSha256':shared_hash,'textIds':ordered(ad['texts'],'AD-'+reader),'instructions':['Independent full-text inventory using ad-contract coding and states','No prior 22-member classifications or 115-unit verdicts supplied','Use native rows only; do not equate Coptic physical lines with logia','Record all absences, alternate senses, internal closures and uncertain alignment','This is a retrospective audit, not a genuinely prospective direction test']})
        outputs['ad-return-template-'+reader+'.json']=render({'schema':'RF-AD-RETURN/2','reader':reader,'declaration':{'independent':None,'priorExposure':None,'recognition':[]},'completeTextAudit':None,'items':[],'standing':'Empty template; no observations or scores'})
    hashes={name:digest(text.encode()) for name,text in outputs.items()}
    machinery={name:digest((ROOT/name).read_bytes()) for name in ['relations/api/v1/build-architecture-seal.py','relations/api/v1/score-frame-pair.py','relations/api/v1/check-architecture-seal.py','relations/AD-PRED-01-FRAME-PAIR-01-PROTOCOL-v0.2.md']}
    seal={'schema':'RF-ARCH-PACKET-SEAL/2','release':'0.12.15','date':'2026-12-09','sourceCatalogBlob':'7e0274bcf8536fbaf9a55eae42d72b701a17e824','files':hashes,'machinery':machinery,'counts':{'verifiedCorpusFiles':28,'primaryTexts':20,'epistolaryTexts':16,'sourceGroups':14,'gospels':4,'primaryMatrixCells':56,'balancedPartitions':6,'unrestrictedAssignments':16,'readerPackets':4,'emptyReturnTemplates':4,'independentReaderReturns':0,'empiricalAffinityScores':0,'newMethodsObservations':0},'status':{'FRAME-PAIR-01':'contract/input/packet seal complete; independent family-map seal and two reader returns pending','AD-PRED-01':'retrospective packet seal complete; prospective held-out/calibrated test unsealed'},'legacyFrameExtractors':{'namespace':'FRAME-01/02/03 relation extraction; distinct from FRAME-PAIR-01','acceptance':{'precisionBoth':0.60,'recallBoth':0.40},'recordedResults':[{'id':'FRAME-01','agent':[0.541,0.143],'patient':[0.254,0.201]},{'id':'FRAME-02','agent':[0.286,0.170],'patient':[0.281,0.188]},{'id':'FRAME-03','agent':[0.350,0.173],'patient':[0.258,0.200]}],'standing':'All failed as recorded; do not apply to new corpora. Source chronology is reported, not independently authenticated; no extractor rerun here.'},'limitations':['Do not treat empty templates or new design files as experimental results','No empirical affinity analysis run before this packet seal','No independent reader messages sent or model-as-reader impersonation','Greek/Coptic source text identity is pinned; cross-edition alignment not inferred']}
    outputs['seal.json']=render(seal)
    return outputs


if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--source-dir',type=Path,required=True);ap.add_argument('--check',action='store_true');args=ap.parse_args()
    outputs=build(args.source_dir);DEST.mkdir(parents=True,exist_ok=True)
    for name,text in outputs.items():
        if args.check:assert (DEST/name).read_text()==text,name
        else:(DEST/name).write_text(text)
    seal=json.loads(outputs['seal.json']);assert len(seal['files'])==len(outputs)-1
    assert seal['counts']['primaryMatrixCells']==56 and seal['counts']['balancedPartitions']==6 and seal['counts']['unrestrictedAssignments']==16
    print(json.dumps({'status':'verified' if args.check else 'built','counts':seal['counts'],'execution':seal['status']}))
