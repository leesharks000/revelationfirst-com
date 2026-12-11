"""Final native routes, edition-operation counts and declared research clocks."""
from pathlib import Path
import csv,hashlib,io,json,re,unicodedata
from collections import defaultdict

def check(root):
 ss={s['id']:s for s in json.loads((root/'source-manifest.json').read_text())['sources']}
 def text(sid):
  b=(root/'sources'/ss[sid]['file']).read_bytes();assert hashlib.sha256(b).hexdigest()==ss[sid]['sha256'];return b.decode()
 def at(sid,label):
  h=[dict(source_id=sid,native_label=label,line=i+1,text=l.split('\t',1)[-1]) for i,l in enumerate(text(sid).splitlines()) if l.startswith(label+'\t')];assert len(h)==1,(sid,label);return h[0]
 native={
  'antiquities':[at('josephus-aj',f'AJ 20.{n}') for n in [97,98,99,100,101,102,169,170,171,172,267]],
  'war_egyptian':[at('josephus-bj',f'BJ 2.{n}') for n in [254,255,261,262,263]],
  'law_as_education':[at('josephus-ca','CA 2.175')]+[at('josephus-ca',f'CA 1.{n}') for n in range(37,44)],
  'roman_conditions':[at('josephus-vita',f'Vita {n}') for n in [423,424,425,428,429]],
  'gates':[at('dss-nonbib',f'4Q554 f1i:{n}') for n in [9,10,12,13,18,21]]+[at('dss-nonbib',f'4Q554 f1ii:{n}') for n in [7,9,12]],
  'melchizedek':[at('dss-nonbib',f'11Q13 2:{n}') for n in [2,3,4,5,6,9,13]],
  'lampstand':[at('lxx-exodus',f'Ἔξοδος 25:{n}') for n in [30,31,37]],
  'olive_trees':[at('lxx-zechariah',f'Ζαχαρίας 4:{n}') for n in [2,3,11,12,14]],
  'two_sided_roll':[at('lxx-ezekiel','Ἰεζεκιήλ 2:10')]}
 def span(sid,a,b):
  ls=text(sid).splitlines();return dict(source_id=sid,line_start=a,line_end=b,text='\n'.join(ls[a-1:b]),standing='edition transcription/OCR; original apparatus and noise retained')
 native['tertullian']=[span('tertullian-praesc',3115,3117),span('tertullian-praesc',7884,7893)]
 native['irenaeus_attribution']=[span('irenaeus-harvey2',6835,6842),span('irenaeus-harvey2',6930,7019)]
 rows=list(csv.DictReader(io.StringIO(text('macula')),delimiter='\t'));bv=defaultdict(list)
 for i,row in enumerate(rows,2):bv[row['ref'].split('!')[0]].append(dict(row,line=i))
 def verse(k):
  rr=bv[k];assert rr,k;return dict(ref=k,text=''.join(r['text']+r['after'] for r in rr).strip(),line_start=rr[0]['line'],line_end=rr[-1]['line'])
 refs=['REV 5:1','1CO 13:12','JAS 1:23','JAS 1:24','HEB 5:6','HEB 7:3','REV 21:12','REV 21:13','REV 21:14','ACT 1:1','ACT 16:10','ACT 5:36','ACT 5:37','ACT 21:38','ACT 19:19','2TI 4:11']
 sicarii=[dict(ref=r['ref'],form=r['text'],line=i+2) for i,r in enumerate(rows) if unicodedata.normalize('NFD',r['lemma']).startswith(unicodedata.normalize('NFD','σικάρι'))]
 assert len(sicarii)==1 and sicarii[0]['ref'].startswith('ACT 21:38!')
 printing={'rule':'word order preserved; glyph/line orientation reflected, implemented visually rather than reversing the character string',
  'Revelation_and_Thomas':dict(fronts=2,faces_per_leaf=2,impressions_per_source_page=4,plain=2,mirrored=2),
  'other_books':dict(fronts=1,faces_per_leaf=2,impressions_per_source_page=2,plain=1,mirrored=1),
  'standing':'conditional production arithmetic for the declared edition; no ancient binding recovered and no physical dummy manufactured'}
 assert printing['Revelation_and_Thomas']['impressions_per_source_page']==2*2
 steering=json.loads((root/'author-steering.json').read_text())
 return dict(local_input_files=[dict(path='author-steering.json',sha256=hashlib.sha256((root/'author-steering.json').read_bytes()).hexdigest())],kind='native witness/location and conditional edition checks, not a historical experiment',native=native,verses={k:verse(k) for k in refs},sicarii=sicarii,printing=printing,author_steering=steering,
  clocks=[{'clock':'events','object':'dates narrated by Acts','bridge':'narrated dating is not production dating'}, {'clock':'sources','object':'AJ, epistles, former account','bridge':'specific use of a text must be argued'}, {'clock':'composition','object':'Acts production','bridge':'after AJ only conditional on uptake'}, {'clock':'revision','object':'longer/shorter witnesses','bridge':'variant readings require collation, not a single blanket longer-text history'}, {'clock':'attribution','object':'Irenaeus and related receiving arguments','bridge':'attribution argument does not supply independent eyewitness credentials'}, {'clock':'oldest copy','object':'dated manuscript witnesses','bridge':'copy date supplies a terminus for the copied state, not a precise original composition date'}],
  licence_scopes={'DSS selected witnesses':'Abegg/Bowley/Cook via CACCHT, CC BY-NC 4.0; brackets and editorial reconstruction retained','Nag Hammadi':'seat metadata inspected; no full Coptic payload or tractate-level mapping republished'},
  unresolved_native_witnesses=['Thomas 22 Coptic/2 Clement/Cassian comparison beyond the selected edition quotation','Amphilochius and Jerome creature assignment','P46 and A/B manuscript placement collation','Chrysostom opening homily and pre-Irenaean Acts reception survey','Acts papyrus catalogues and Western text variants','Augustine/Bellarmine/Index/Calvin/Hutterite receiving cases at primary witnesses; dossier status retained'],
  scope='Native evidence, constructed edition, historical dependence and writer motive retain distinct warrants. The latest motive is author-proposed and linked to material terms; no private motive is read off patronage alone.')

if __name__=='__main__':
 r=Path(__file__).resolve().parent;(r/'output/completion-checks.json').write_text(json.dumps(check(r),ensure_ascii=False,indent=2)+'\n')
