"""Reproducible lexical witnesses and declared relational/geometry constructions.
The lexical layer is not an all-links mapping instrument. Literary operations below
are authored readings, not scores inferred from lemma overlap.
"""
import csv,hashlib,io,itertools,json,unicodedata
from collections import defaultdict
from pathlib import Path

BOOKS=['Matthew','Mark','Luke','John']
POLES={'Matthew':(1,0),'Luke':(-1,0),'Mark':(0,1),'John':(0,-1)}
CORNERS={'Matthew':(1,1),'Luke':(-1,1),'Mark':(-1,-1),'John':(1,-1)}
PAIRINGS={
 'births-beginnings':{'label':'Births and beginnings','pairs':[('Matthew','Luke'),('Mark','John')]},
 'affiliations':{'label':'Affiliations','pairs':[('Luke','Mark'),('Matthew','John')]},
 'third':{'label':'Third pairing','pairs':[('Luke','John'),('Matthew','Mark')]}}

def geometry():
    def matching(pairs):return frozenset(frozenset(p) for p in pairs)
    def opposites(layout):
        return [p for p in itertools.combinations(BOOKS,2) if all(layout[p[0]][i]+layout[p[1]][i]==0 for i in (0,1))]
    enumerated=set()
    a,*rest=BOOKS
    for b in rest:
        others=[x for x in rest if x!=b]
        enumerated.add(matching([(a,b),others]))
    assert len(enumerated)==3 and enumerated=={matching(p['pairs']) for p in PAIRINGS.values()}
    po=opposites(POLES);co=opposites(CORNERS)
    assert matching(po)==matching(PAIRINGS['births-beginnings']['pairs'])
    assert matching(co)==matching(PAIRINGS['third']['pairs'])
    def relation(layout,a,b):
        x,y=layout[a],layout[b]
        dot=sum(x[i]*y[i] for i in (0,1))
        return 'opposite' if dot<0 else 'neighbour'
    transitions=[]
    for key,p in PAIRINGS.items():
        for a,b in p['pairs']:
            transitions.append({'pairing':key,'books':[a,b],'poles':relation(POLES,a,b),'corners':relation(CORNERS,a,b)})
    assert sum(t['poles']=='opposite' for t in transitions)==2
    assert sum(t['corners']=='opposite' for t in transitions)==2
    assert matching(po)!=matching(co)
    return {'kind':'finite construction on declared book-labelled coordinates',
            'coordinates':{'poles':POLES,'corners':CORNERS},'pairings':PAIRINGS,
            'perfect_matchings':len(enumerated),'opposite_pairs':{'poles':po,'corners':co},
            'pair_relation_changes':transitions,
            'rigid_rotation_possible_with_book_identities_fixed':False,
            'proof':'A rigid rotation preserves antipodal pairs. These labelled layouts have different antipodal pairs. Reflections and uniform rescaling cannot remove that mismatch either.',
            'orientation_assumption':'Mark north and John south is one displayed choice. Swapping them does not change the poles opposition matching; no unique ancient north/south assignment is recovered.',
            'two_front_count':{'fronts':2,'lateral_per_front':6,'shafts_per_front':1,'lateral_total':2*6,'shaft_total':2*1,'positions_total':2*(6+1)},
            'count_scope':'Twelve lateral positions follow conditionally from two six-plus-one fronts; an occupied-name inventory and apostolic identities are different questions.',
            'historical_bearing':'The construction verifies the specified relocation and count, not original design, Gospel dependence, maker number or historical direction.'}

def check(root):
    ss={x['id']:x for x in json.loads((root/'source-manifest.json').read_text())['sources']}
    def source(sid):
        b=(root/'sources'/ss[sid]['file']).read_bytes();assert hashlib.sha256(b).hexdigest()==ss[sid]['sha256']
        return b.decode()
    def norm(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    rows=list(csv.DictReader(io.StringIO(source('macula')),delimiter='\t'))
    bv=defaultdict(list)
    for n,row in enumerate(rows,2):bv[row['ref'].split('!')[0]].append(dict(row,physical_line=n))
    def verse(ref):
        rr=bv[ref];assert rr,ref
        return {'ref':ref,'text':''.join(r['text']+r['after'] for r in rr).strip(),'line_start':rr[0]['physical_line'],'line_end':rr[-1]['physical_line']}
    def hits(lemma):
        return [{'ref':r['ref'],'form':r['text'],'lemma':r['lemma'],'physical_line':i+2} for i,r in enumerate(rows) if norm(r['lemma'])==norm(lemma)]
    lemmas={k:hits(k) for k in ['πιστικός','Μάρθα','ἐκμάσσω','θρίξ','βορρᾶς','νότος','ἀνατολή','δυσμή','Κηφᾶς','διασπορά']}
    assert [x['ref'].split('!')[0] for x in lemmas['πιστικός']]==['MRK 14:3','JHN 12:3']
    assert len(lemmas['Μάρθα'])==13 and {x['ref'].split()[0] for x in lemmas['Μάρθα']}=={'LUK','JHN'}
    assert len(lemmas['ἐκμάσσω'])==5
    compass={norm(k) for k in ['ἀνατολή','δυσμή','βορρᾶς','νότος']}
    all_four=[verse(k) for k,rr in bv.items() if compass.issubset({norm(r['lemma']) for r in rr})]
    assert [x['ref'] for x in all_four]==['LUK 13:29','REV 21:13']
    price=[];hair=[]
    for k,rr in bv.items():
        ll=[norm(r['lemma']) for r in rr];ls=set(ll)
        if {'δηναριον','τριακοσιοι'}.issubset(ls):price.append(verse(k))
        if {'εκμασσω','θριξ'}.issubset(ls):hair.append(verse(k))
    assert [v['ref'] for v in price]==['MRK 14:5','JHN 12:5']
    assert [v['ref'] for v in hair]==['LUK 7:38','LUK 7:44','JHN 11:2','JHN 12:3']
    price_order={k:[norm(r['lemma']) for r in bv[k] if norm(r['lemma']) in {'δηναριον','τριακοσιοι'}] for k in ['MRK 14:5','JHN 12:5']}
    assert price_order['MRK 14:5']==list(reversed(price_order['JHN 12:5']))
    assert any(x['ref'].startswith('MAT 12:42!') for x in lemmas['νότος'])
    refs=['REV 4:6','REV 4:7','REV 5:5','REV 7:1','REV 7:5','REV 7:6','REV 7:7','REV 7:8','REV 21:12','REV 21:13','REV 21:14','REV 21:16',
          'GAL 2:7','GAL 2:8','GAL 2:9','PHM 1:24','2TI 4:11','COL 4:10','1PE 5:13','MAT 2:1','MAT 12:42','LUK 13:29','JHN 1:42','JHN 7:35',
          'MRK 1:1','JHN 1:1','MAT 1:1','MAT 1:2','MAT 1:6','LUK 3:23','LUK 3:31','LUK 3:38','MRK 14:3','MRK 14:5','MRK 14:8',
          'JHN 12:1','JHN 12:2','JHN 12:3','JHN 12:5','JHN 12:7','LUK 7:37','LUK 7:38','LUK 7:44','LUK 10:38','LUK 10:39','JHN 11:1','JHN 11:2','JHN 13:5',
          'MAT 10:2','MAT 10:3','MRK 3:18','LUK 6:16','ACT 1:13','MAT 17:5','MRK 9:7','LUK 9:35','2PE 1:17','JAS 5:12','MAT 5:37','JHN 13:34','2JN 1:5']
    def native(sid,label):
        out=[{'source_id':sid,'native_label':label,'line':i+1,'text':l.split('\t',1)[-1]} for i,l in enumerate(source(sid).splitlines()) if l.startswith(label+'\t')]
        assert len(out)==1,(sid,label);return out[0]
    lxx=[native('lxx-numbers','Ἀριθμοί 2:3'),native('lxx-numbers','Ἀριθμοί 2:10'),native('lxx-numbers','Ἀριθμοί 2:18'),native('lxx-numbers','Ἀριθμοί 2:25'),native('lxx-ezekiel','Ἰεζεκιήλ 1:16'),native('lxx-ezekiel','Ἰεζεκιήλ 10:10')]
    h=source('irenaeus-harvey2').splitlines()
    def span(a,b):return {'source_id':'irenaeus-harvey2','line_start':a,'line_end':b,'text':'\n'.join(h[a-1:b]),'state':'printed edition OCR; interleaved fragment, Latin and apparatus are not conflated'}
    assert 'quadriforme' in '\n'.join(h[4630:4639])
    irenaeus=[span(4512,4513),span(4597,4628),span(4631,4643),span(4662,4722),span(4747,4769)]
    return {'kind':'primary witness census plus authored relational descriptions and finite construction; not an all-links mapping test',
            'query_scope':'Complete pinned MACULA/Nestle 1904 annotation file, including any separately numbered alternate-ending units. Verses are units only for the expressly stated occurrence/co-occurrence queries; no mapping unit boundary is imposed.',
            'collected_link_kinds':['same annotated lemma','specified lemma co-occurrence','retained source word order','manually located narrative roles and transforms','declared geometric relation'],
            'not_computed':['semantic-domain search','root/opposition discovery','exhaustive relational mapping','dependence direction','independent recovery of Gospel assignments'],
            'lemma_occurrences':lemmas,'all_four_compass_verses':all_four,'three_hundred_denarii':price,'price_word_order':price_order,'wipe_with_hair':hair,
            'verses':{k:verse(k) for k in refs},'lxx_native':lxx,'irenaeus_native':irenaeus,'geometry':geometry(),
            'authored_relational_cases':[
              {'case':'Mark/John at Bethany','source_loci':['MRK 14:3–9','JHN 12:1–8'],'retained':'anointing with costly nard, objection in terms of three hundred denarii and the poor, burial interpretation','changed':'unnamed woman/identified Mary; head/feet; objectors/Judas; price word order','standing':'located comparative reading; neither shared source nor literary dependence is selected merely by the census'},
              {'case':'Luke/John wiping feet with hair','source_loci':['LUK 7:37–50','JHN 11:2','JHN 12:1–8'],'retained':'anointing and wiping feet with hair','changed':'unnamed woman called a sinner/Mary of Bethany; narrative setting and function','standing':'relational comparison; Luke’s unnamed anointer is not silently identified with Mary in Luke 10'},
              {'case':'Martha and Mary','source_loci':['LUK 10:38–42','JHN 11:1–12:3'],'retained':'named sisters and household/service relations','changed':'teaching/service scene; death/raising and subsequent supper','standing':'the sister identification is read in those scenes, not inferred by treating every NT Mary as the same person'},
              {'case':'births and genealogies','source_loci':['MAT 1–2','LUK 1–3'],'retained':'narrated infancy and genealogy','changed':'descending begetting chain from Abraham/ascending son-of chain to Adam and God; Solomon/Nathan','standing':'locatable textual form; placement as opposite poles and relative production history are additional claims'}],
            'review_findings':[
              {'target':'custody §5.17f, used by §6.4','finding':'The earlier notebook says Matthew never names north or south. Matthew 12:42 names the queen of the south. The narrower complete-compass claim in the deposited vision survives; the earlier negative statement does not.'},
              {'target':'note 22','finding':'The two verses share the price and its lemmas, but the word order is reversed: Mark has denarii/three hundred, John three hundred/denarii. An exact contiguous-string claim would have different coverage.'},
              {'target':'Numbers 2:3 source layer','finding':'The retained Swete transcription has both κατὰ νότον and κατ’ ἀνατολὰς, plus a split word. The east phrase is present, but a clean edition reading requires collation; the transcription is not silently emended.'},
              {'target':'§6.7 frontages','finding':'Received-letter threes and the current name-grouped eastern threes have different members. Earlier notebook rows retain failures to sort; these memberships cannot be transferred as a successful test of the current arrangement.'},
              {'target':'§7.1 twelve','finding':'The twelve counts lateral positions, including open positions. It is not a census of twelve recovered named books, nor independent evidence for the premises used to derive it.'}],
            'scope_entitlement':'Located words, scenes, testified interpretation and exact model relations can be inspected together. Their respective warrants are not interchangeable.'}

if __name__=='__main__':
    r=Path(__file__).resolve().parent
    (r/'output/gospel-checks.json').write_text(json.dumps(check(r),ensure_ascii=False,indent=2)+'\n')
