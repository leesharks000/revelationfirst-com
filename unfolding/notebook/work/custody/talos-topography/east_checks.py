"""Declared inventory arithmetic and native-source locators, not inferred lost books."""
import csv, hashlib, io, json, re, unicodedata
from collections import defaultdict
from pathlib import Path

def check(root):
    ss={x['id']:x for x in json.loads((root/'source-manifest.json').read_text())['sources']}
    def source(sid):
        b=(root/'sources'/ss[sid]['file']).read_bytes()
        assert hashlib.sha256(b).hexdigest()==ss[sid]['sha256']
        return b.decode()
    def norm(s):
        return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    rows=list(csv.DictReader(io.StringIO(source('macula')),delimiter='\t'))
    byverse=defaultdict(list)
    for n,r in enumerate(rows,2):
        byverse[r['ref'].split('!')[0]].append(dict(r,physical_line=n))
    def verse(k):
        rr=byverse[k];assert rr,k
        return {'ref':k,'text':''.join(r['text']+r['after'] for r in rr).strip(),
                'physical_line_start':rr[0]['physical_line'],'physical_line_end':rr[-1]['physical_line']}
    title_hits={}
    for book in ['HEB','REV']:
        found=[]
        for k,rr in byverse.items():
            if not k.startswith(book+' '):continue
            lem=[norm(r['lemma']) for r in rr]
            for i in range(len(lem)-2):
                if lem[i:i+3]==['υιος','ο','θεος']:found.append(verse(k))
        title_hits[book]=found
    assert [x['ref'] for x in title_hits['HEB']]==['HEB 4:14','HEB 6:6','HEB 7:3','HEB 10:29']
    assert [x['ref'] for x in title_hits['REV']]==['REV 2:18']
    refs=['GAL 2:9','JUD 1:1','HEB 1:1','HEB 1:2','HEB 1:3','HEB 1:5','HEB 2:12','HEB 4:12','HEB 4:13','HEB 6:4','HEB 6:5','HEB 6:6','HEB 9:2','HEB 10:1','HEB 12:17','HEB 13:22','HEB 13:23','HEB 13:24','HEB 13:25','REV 2:18','REV 2:21','REV 2:22','REV 2:23','REV 2:26','REV 2:27','1JN 1:1','2JN 1:1','3JN 1:1','3JN 1:9','JUD 1:3','1CO 5:9','COL 4:16','2PE 3:1','ACT 21:8','ACT 21:9']
    # An author name is a grouping key here, not a certified personal identity.
    received=[('James','James'),('1 Peter','Peter'),('2 Peter','Peter'),('1 John','John'),('2 John','John'),('3 John','John'),('Jude','Jude')]
    base=received+[('Hebrews','unnamed shaft')]
    def scenario(name,items,merge=False):
        grouped=defaultdict(list)
        for work,branch in items:
            grouped['Barnabas' if merge and branch=='unnamed shaft' else branch].append(work)
        assert sum(map(len,grouped.values()))==len(items)
        return {'name':name,'documents':len(items),'occupied_branches':len(grouped),'vacancies_if_seven':7-len(grouped),
                'groups':dict(grouped),'premise':'Seven branch positions are stipulated from the architecture, not inferred by this count.'}
    scenarios=[scenario('received seven documents',received),scenario('four names plus unnamed Hebrews',base),
               scenario('add Epistle of Barnabas, distinct from Hebrews',base+[('Epistle of Barnabas','Barnabas')]),
               scenario('add Philip and distinct Barnabas',base+[('Gospel of Philip','Philip'),('Epistle of Barnabas','Barnabas')]),
               scenario('Hebrews/Barnabas grouped by Tertullian attribution',base+[('Epistle of Barnabas','Barnabas')],True),
               scenario('grouped Hebrews/Barnabas plus Philip',base+[('Epistle of Barnabas','Barnabas'),('Gospel of Philip','Philip')],True)]
    assert [s['occupied_branches'] for s in scenarios]==[4,5,6,7,5,6]
    # Preserve native book/chapter/section markers: edition sectioning differs from vision notes.
    native={};b=c=s=None
    wanted={(2,23,24),(2,23,25),(3,25,2),(3,25,3),(3,25,4),(3,31,2),(3,31,3),(3,31,4),(6,14,1),(6,14,2),(6,14,3),(6,25,11),(6,25,12),(6,25,13),(6,25,14)}
    for n,line in enumerate(source('eusebius').splitlines(),1):
        m=re.fullmatch(r'=== (book|chapter|section) (\d+) ===',line)
        if m:
            if m[1]=='book':b=int(m[2]);c=s=None
            elif m[1]=='chapter':c=int(m[2]);s=None
            else:s=int(m[2])
        elif (b,c,s) in wanted and line.strip():
            native.setdefault(f'HE {b}.{c}.{s}',[]).append({'line':n,'text':line})
    assert len(native)==len(wanted)
    assert 'Φι' in native['HE 3.31.2'][0]['text']
    def exact(sid,needle):
        out=[{'line':i,'text':line} for i,line in enumerate(source(sid).splitlines(),1) if needle in line]
        assert len(out)==1,(sid,needle,len(out))
        return {'source_id':sid,'needle':needle,'matches':out}
    selected=[exact('barnabas','ὁ καινὸς νόμος'),exact('barnabas','τὸν ποδήρη ἔχοντα'),exact('barnabas','Ἐπιστολὴ Βαρνάβα'),
              exact('tertullian-pud','extat enim et Barnabae titulus ad Hebraeos'),exact('polycarp','ὃς καὶ ἀπὼν ὑμῖν ἔγραψεν ἐπιστολάς'),
              exact('muratorian','cruit epistola sane lude et superscrictio'),exact('muratorian','Iohannis duas In catholica habentur'),exact('muratorian','tris legi In eclesia nolunt Pastorem uero')]
    return {'kind':'native-location checks and explicitly assumed grouping arithmetic; no historical mapping scored',
            'son_of_God':{'query':'three adjacent normalized lemmas: υἱός, ὁ, θεός; full Hebrews and Revelation','hits':title_hits},
            'verses':{k:verse(k) for k in refs},'east_inventory_scenarios':scenarios,
            'native_eusebius':native,'other_native_loci':selected,
            'absence_records':[
                {'ref':'COL 4:16','type':'referred writing; identity unresolved','limit':'A letter from Laodicea is named; loss is not proved if it survives under a different title.'},
                {'ref':'1CO 5:9','type':'referred writing','limit':'An earlier writing on the ordinary retrospective reading; an epistolary aorist/current-letter reading is a separately testable alternative.'},
                {'ref':'3JN 1:9','type':'unidentified referred writing','limit':'It is not identified here with a surviving letter or with an excavated missing branch.'},
                {'ref':'JUD 1:3','type':'writing intention/changed occasion','limit':'The clause does not establish that the intended different work was completed.'},
                {'ref':'Polycarp Phil 3.2','type':'plural epistolary reference','limit':'The plural is literal; the number of distinct lost documents needs a separate argument.'},
                {'ref':'2PE 3:1','type':'numbered-letter reference','limit':'The conventional identification with 1 Peter is available; this does not independently certify a shared writer.'}],
            'review_findings':[
                {'target':'5.8 / note 16','finding':'The Polycrates quotation is at HE 3.31.2 in retained Dindorf sectioning, continuing at 3.31.3; note 16 cites 3.31.3. Native marker and physical line are retained instead of silently substituting a line number from another extraction.'},
                {'target':'5.9','finding':'The retained Barnabas text has a printed Rev. 1, 7. 13 cross-reference inside 7.9, plus variant apparatus. It is editorial matter, not an explicit ancient citation of Revelation.'},
                {'target':'5.9 / Plate 3','finding':'The separate-Barnabas candidate shown below Jude cannot be counted again as a second author branch when Hebrews is grouped under Barnabas at the shaft. These are alternative assignments, not simultaneous seats for one name.'},
                {'target':'5.12','finding':'Witnesses document variable inclusion and attribution. The historical transition from a seven-name architecture to seven documents still needs its own time-indexed evidence; the received seven-document boundary supplies no contrary original-completeness proof.'}],
            'scope':'Text, testimony, attribution, model assignments and historical transformations are distinct. No original seven-name inventory or mechanism of suppression is generated by arithmetic.'}

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    (root/'output/east-checks.json').write_text(json.dumps(check(root),ensure_ascii=False,indent=2)+'\n')
