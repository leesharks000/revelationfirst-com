"""Native custody witnesses and arithmetic on saved results.
No ancient-production experiment is rerun. Literary transforms remain authored
comparisons, not discoveries made by an exact-lemma census.
"""
import csv,hashlib,io,json,math,re,unicodedata
from collections import defaultdict
from pathlib import Path

def check(root):
    sources={x['id']:x for x in json.loads((root/'source-manifest.json').read_text())['sources']}
    def source(sid):
        b=(root/'sources'/sources[sid]['file']).read_bytes();assert hashlib.sha256(b).hexdigest()==sources[sid]['sha256']
        return b.decode()
    def native(sid,label):
        hh=[{'source_id':sid,'native_label':label,'line':i+1,'text':l.split('\t',1)[-1]} for i,l in enumerate(source(sid).splitlines()) if l.startswith(label+'\t')]
        assert len(hh)==1,(sid,label);return hh[0]
    def divisions(sid,wanted):
        result={};state={}
        for n,line in enumerate(source(sid).splitlines(),1):
            m=re.fullmatch(r'=== (book|chapter|section) ([^= ]+) ===',line)
            if m:
                state[m[1]]=m[2]
                if m[1]=='book':state.pop('chapter',None);state.pop('section',None)
                if m[1]=='chapter':state.pop('section',None)
            else:
                for key,filters in wanted.items():
                    if all(state.get(k)==str(v) for k,v in filters.items()) and line.strip():
                        result.setdefault(key,[]).append({'line':n,'text':line})
        assert set(result)==set(wanted),(sid,set(wanted)-set(result));return result
    josephus=[native('josephus-bj',f'BJ 6.{i}') for i in range(288,316)]
    credential=[native('josephus-bj',f'BJ 3.{i}') for i in range(351,354)]
    tacitus=divisions('tacitus-hist',{'Hist 5.13':{'book':5,'chapter':13}})
    eusebius=divisions('eusebius',{
        'HE 3.25.2':{'book':3,'chapter':25,'section':2},'HE 3.25.4':{'book':3,'chapter':25,'section':4},'HE 3.25.6':{'book':3,'chapter':25,'section':6},
        **{f'HE 7.25.{i}':{'book':7,'chapter':25,'section':i} for i in [4,5,6,7,22,25,26]}})
    hh=source('hippolytus').splitlines()
    hip=[{'line':i+1,'text':l} for i,l in enumerate(hh) if 'κατὰ Θωμ' in l]
    assert len(hip)==1
    hip += [{'line':i+1,'text':l} for i,l in enumerate(hh) if i==hip[0]['line']+1]
    norm=lambda s:''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    rows=list(csv.DictReader(io.StringIO(source('macula')),delimiter='\t'));bv=defaultdict(list)
    for i,row in enumerate(rows,2):bv[row['ref'].split('!')[0]].append(dict(row,physical_line=i))
    def verse(k):
        rr=bv[k];assert rr,k
        return {'ref':k,'text':''.join(r['text']+r['after'] for r in rr).strip(),'line_start':rr[0]['physical_line'],'line_end':rr[-1]['physical_line']}
    refs=['1TI 5:18','LUK 10:7','2PE 3:15','2PE 3:16','ROM 3:28','JAS 2:24','1CO 2:10','REV 2:24','REV 2:2','ROM 2:28','ROM 2:29',
          'REV 2:10','REV 3:11','JAS 1:12','1CO 4:8','ROM 2:17','ROM 7:24','JAS 4:9','REV 1:1','GAL 1:12',
          'REV 1:16','REV 4:1','REV 5:6','REV 7:1','REV 8:1','REV 8:13','REV 11:7','REV 11:8','REV 18:23','REV 19:14','REV 21:16',
          'GAL 1:16','2CO 11:32','2CO 11:33','ACT 9:3','ACT 9:23','ACT 9:24','ACT 9:25']
    square=[{'ref':row['ref'],'form':row['text'],'physical_line':i+2} for i,row in enumerate(rows) if norm(row['lemma'])==norm('τετράγωνος')]
    assert len(square)==1 and square[0]['ref'].startswith('REV 21:16!')
    phrases=json.loads(source('phr-data'))
    content_rev={row['ref'].split('!')[0] for row in rows if row['ref'].startswith('REV ') and row['class'] in {'noun','verb','adj','adv'} and row['type']!='proper'}
    outside_letters={k for k in content_rev if not ((2,1)<=tuple(map(int,k.split()[1].split(':')))<=(3,22))}
    assert len(content_rev)==405 and len(outside_letters)==354
    assert phrases['sha256_of_this_file']==sources['phr-code']['sha256']
    assert phrases['CALIBRATED'] and all(phrases['part1'][k]['PASS'] for k in ['PT','PP','PD','PS'])
    exact_p={name:phrases['part2'][name]['rank_of_5040']/math.factorial(7) for name in ['seals','trumpets','bowls']}
    for name,p in exact_p.items():assert abs(p-phrases['part2'][name]['p'])<0.000051
    chi=-2*sum(math.log(p) for p in exact_p.values());fisher=math.exp(-chi/2)*(1+chi/2+(chi/2)**2/2)
    assert abs(chi-phrases['part2']['fisher_chi2'])<0.00051
    assert abs(fisher-phrases['part2']['combined_p'])<0.000051
    constrain=json.loads(source('constrain-data'));u=constrain['units']
    cath=['James','1 Peter','2 Peter','1 John','2 John','3 John','Jude'];paul=['Corinth','Ephesus','Philippi','Colossae','Galatia','Thessalonica','Rome']
    def standing(x):
        lo,hi=x['seven_share_ratio']['ci90']
        return 'above baseline' if lo>1 else 'below baseline' if hi<1 else 'interval includes baseline'
    distribution=[{'unit':name,**u[name]['seven_share_ratio'],'standing_from_saved_interval':standing(u[name]),'book_spread_KL':u[name]['book_spread_KL'],'size_control':constrain['size_control'][name]} for name in cath+['Hebrews']]
    assert {x['unit'] for x in distribution if x['standing_from_saved_interval']=='above baseline'}=={'1 John','2 John','3 John'}
    reaggregated=[]
    for label,east in [('catholic seven',cath),('catholic seven + Hebrews',cath+['Hebrews'])]:
        for metric in ['seven_share_ratio','focus_KL','book_spread_KL']:
            delta=sum(u[n][metric]['value'] for n in east)/len(east)-sum(u[n][metric]['value'] for n in paul)/len(paul)
            saved=constrain['comparison'][label+'|'+metric]
            assert abs(delta-saved['east_minus_paul'])<0.0011
            reaggregated.append({'group':label,'measure':metric,'difference_from_rounded_unit_values':delta,'saved':saved})
    frames=json.loads(source('frame-data'))
    fr=[{'letter':bk,'target':'Revelation own frame',**v['book frame'],'empirical_p_display':'0/200 exceedances; not zero probability' if v['book frame']['p']==0 else str(v['book frame']['p'])} for bk,v in frames['open_close_vs_body'].items()]
    fr_hits=[x['letter'] for x in fr if x['p']<.05 and x['ratio_open_close_over_body']>1]
    assert len(fr_hits)==7 and set(frames['open_close_vs_body'])-set(fr_hits)=={'GAL','2TH'}
    web_path=root/'web-observations.json';web=json.loads(web_path.read_text());wr={x['id']:x for x in web['records']}
    assert wr['trent-order']['document_counts']==wr['catechism-order']['document_counts']
    assert wr['trent-order']['catholic_author_sequence']!=wr['catechism-order']['catholic_author_sequence']
    transformations=[
      {'name':'sword','Josephus':['BJ 6.289'],'Revelation':['REV 1:16'],'retained':'sword image','changed':'star compared to sword / sword proceeding from mouth','kinds':['same word','changed bearer']},
      {'name':'half hour','Josephus':['BJ 6.290'],'Revelation':['REV 8:1'],'retained':'specified duration','changed':'light around altar / silence in heaven','kinds':['same duration','changed event and location']},
      {'name':'lamb in midst','Josephus':['BJ 6.292'],'Revelation':['REV 5:6'],'retained':'lamb in central sanctuary scene','changed':'cow gives birth / slain-standing Lamb; ἀρήν / ἀρνίον','kinds':['cognate/meaning','spatial relation','changed predicate']},
      {'name':'opened threshold','Josephus':['BJ 6.293'],'Revelation':['REV 4:1'],'retained':'an opened threshold','changed':'eastern sanctuary gate / heavenly door','kinds':['meaning','changed location']},
      {'name':'foursquare','Josephus':['BJ 6.311'],'Revelation':['REV 21:16'],'retained':'square form','changed':'sanctuary as capture sign / city of fulfillment','kinds':['same word','changed bearer and outcome']},
      {'name':'depths','Paul':['1CO 2:10'],'Revelation':['REV 2:24'],'retained':'deep things known/searched','changed':'God / Satan; noun βάθη / substantival adjective βαθέα','kinds':['same root','opposed possessors','predicate relation']},
      {'name':'crown of life','James':['JAS 1:12'],'Revelation':['REV 2:10','REV 3:11'],'retained':'crown and testing/endurance promise','changed':'full life-title at Smyrna; crown retained at Philadelphia without the life modifier','kinds':['same words','promise/receiver relation','distributed comparison']}
    ]
    return {'kind':'native witness extraction and arithmetic on saved outputs; no historical experiment rerun',
       'collected_kinds':['literal witnesses','declared co-presence and source order','authored relation/transform descriptions','reported statistical evidence with scope','institutional catalogue inspection'],
       'not_computed':['all-links remapping','historical direction','single-maker identity','intent behind each receiving action','global probability of architecture'],
       'native_josephus_portents':josephus,'native_josephus_credential':credential,'native_tacitus':tacitus,'native_hippolytus':hip,'native_eusebius':eusebius,
       'verses':{k:verse(k) for k in refs},'square_word':square,'authored_transformations':transformations,
       'distribution':distribution,'group_reaggregation':reaggregated,
       'phrase_order':{'calibration':phrases['part1'],'outside_letter_candidates':len(outside_letters),'candidate_count_note':'The producer docstring says 365; its implemented corpus/filter yields 354. This checks the candidate count without replaying the scoring experiment.','rank_probabilities':exact_p,'fisher_from_saved_ranks':{'chi2':chi,'p':fisher},'saved_combined_p':phrases['part2']['combined_p'],
         'scope':'Unordered co-occurring content lemmas, pair-rarity weighted, inside Revelation. Internal order evidence, not an epistle-to-church assignment or direction test. Fisher arithmetic is reproduced; an appropriate joint-null calibration under the shared inputs is not independently supplied by this reaggregation.'},
       'frame_enrichment':{'letters':fr,'above_baseline_p_below_05':fr_hits,'scope':'Exploratory first/last-seven versus body query using links2 v0.3.1. Seven nominal per-letter results; no family-level significance, raw matrix replay or direction inferred. Saved zero means zero exceedances in 200 shuffles.'},
       'link_instrument':'links2 v0.3.1 declares lemma, root, opposition, field, pair, frames and labelled transforms, span and reciprocity. PHR-SEV-01 is the narrower pair-only test. These are not interchangeable collection kinds.',
       'web_observations':web,'local_input_files':[{'file':'web-observations.json','sha256':hashlib.sha256(web_path.read_bytes()).hexdigest()}],
       'review_findings':[
         {'target':'9.8','finding':'CONSTRAIN-01 is a links2 instrument, of the class that sees a fraction of the rewriting (CR 5.19cv). Its saved seven-share intervals record where its visible links fall: 1–3 John above baseline, James and Jude at it, 1–2 Peter and Hebrews below. What it found, it found: the east held more tightly than Paul, Paul closest to the whole book. The intervals are not a measure of how far a letter reworks the book, and they do not correct the vision. The v0.5 finding that they did is withdrawn (CR 5.19el); the degree of the reworking is owed to each eastern letter traced by reading.'},
         {'target':'10.6','finding':'The portent constellation, identification of the oracle with Revelation, textual direction, date of composition and identity of Josephus with the seer are separate inferential edges. Portents §7 explicitly defers the latter bridges; Josephus Thesis argues a larger conjunction.'},
         {'target':'10.7','finding':'Dionysius at HE 7.25.4–7 declines to reject what he does not understand and affirms an inspired John, while disputing identification with the apostle. Author differentiation is not itself book rejection.'},
         {'target':'10.12','finding':'Sinaiticus places Paul before Acts and the catholic letters. It supplies further variation, not support for an unqualified assertion that every great Greek codex puts the east before Paul.'},
         {'target':'8.3 / 8.5','finding':'Generation of a new text from a declared grammar is an operative production, not evidence that its output once existed. Canon boundaries can constrain that operation without each boundary judgment independently proving a coordinated intention to stop it.'}]
       }

if __name__=='__main__':
    r=Path(__file__).resolve().parent
    (r/'output/custody-checks.json').write_text(json.dumps(check(r),ensure_ascii=False,indent=2)+'\n')
