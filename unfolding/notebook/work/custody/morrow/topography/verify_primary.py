"""Bounded, reproducible textual checks. No literary direction is computed."""
import csv,hashlib,io,json,re,unicodedata
from collections import defaultdict
from pathlib import Path

def check(root):
    manifest=json.loads((root/'source-manifest.json').read_text())
    ss={x['id']:x for x in manifest['sources']}
    def source(sid):
        s=ss[sid];b=(root/'sources'/s['file']).read_bytes()
        assert hashlib.sha256(b).hexdigest()==s['sha256']
        return b.decode()
    rows=list(csv.DictReader(io.StringIO(source('macula')),delimiter='\t'))
    assert len({r['ref'].split()[0] for r in rows})==27
    def clean(s):return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
    def hits(lemma,book=None):
        return [{'ref':r['ref'],'form':r['text'],'lemma':r['lemma'],'word_id':r['xml:id'],'physical_line':n+2}
                for n,r in enumerate(rows) if clean(r['lemma'])==clean(lemma) and (book is None or r['ref'].startswith(book+' '))]
    robe=hits('ποδήρης');assert len(robe)==1 and robe[0]['ref'].startswith('REV 1:13!')
    stands=hits('λυχνία','REV');lamps=hits('λύχνος','REV')
    assert len(stands)==7 and len(lamps)==3
    byverse=defaultdict(list)
    for r in rows:byverse[r['ref'].split('!')[0]].append(r)
    references=['REV 1:11','REV 1:19','REV 10:4','REV 10:11','REV 22:10','REV 22:18','REV 22:19','REV 1:20','REV 2:1','REV 4:6','REV 5:6','COL 4:10','COL 4:14','COL 4:16','COL 1:15','COL 1:18','ROM 7:24','REV 3:17','JAS 4:9','JAS 5:1']
    verses={k:''.join(r['text']+r['after'] for r in byverse[k]).strip() for k in references}
    assert all(verses.values())
    cohorts={'Corinth':['1CO','2CO'],'Ephesus':['EPH'],'Philippi':['PHP'],'Colossae':['COL'],'Galatia':['GAL'],'Thessalonica':['1TH','2TH'],'Rome':['ROM']}
    marks=hits('Μᾶρκος');lukes=hits('Λουκᾶς')
    books=lambda hh:{x['ref'].split()[0] for x in hh}
    all_both=books(marks)&books(lukes)
    western_both=all_both&{b for group in cohorts.values() for b in group}
    assert western_both=={'COL'}
    philo={}
    requested={'philo-heres':['ἓξ καλαμίσκους ἔχουσα','ἑβδόμου λόγου διῄρηται','ὁ ἱερὸς καὶ θεῖος λόγος','ἀπειρομεγέθης'],
               'philo-moses':['ὁ γὰρ ἥλιος, ὥσπερ ἡ λυχνία']}
    for sid,needles in requested.items():
        ll=source(sid).splitlines();found=[]
        for needle in needles:
            match=[{'line':i+1,'native_label':line.split('\t')[0],'text':line.split('\t',1)[-1],'needle':needle}
                   for i,line in enumerate(ll) if needle in line]
            assert len(match)==1,(sid,needle,len(match))
            found.extend(match)
        philo[sid]=found
    return {'kind':'literal edition/annotation checks; no semantic classifier or historical experiment',
            'source_ids':['macula','philo-heres','philo-moses'],
            'robe':{'lemma':'ποδήρης','scope':'complete MACULA NT','hits':robe},
            'lampstands':{'lemma':'λυχνία','scope':'Revelation','hits':stands},
            'lamps':{'lemma':'λύχνος','scope':'Revelation','hits':lamps},
            'verse_texts':verses,
            'names':{'western_cohort':cohorts,'western_letters':sum(map(len,cohorts.values())),
                     'both_names_in_western_cohort':sorted(western_both),
                     'both_names_across_complete_NT':sorted(all_both),'Mark':marks,'Luke':lukes},
            'philo':philo,
            'scope_entitlement':'Exact occurrence, native text and cohort membership checks. They do not establish a source relationship, a Gospel author identity, authorial intent or composition order.'}

if __name__=='__main__':
    root=Path(__file__).resolve().parent
    (root/'output').mkdir(exist_ok=True)
    (root/'output/primary-checks.json').write_text(json.dumps(check(root),ensure_ascii=False,indent=2)+'\n')
