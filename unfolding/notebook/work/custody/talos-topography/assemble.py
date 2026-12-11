#!/usr/bin/env python3
"""Assemble two inspectable files; external corpus requirements stay explicit."""
from pathlib import Path
from collections import Counter,defaultdict
import base64,hashlib,html,json,mimetypes,re
from lxml import html as LH, etree as ET
R=Path(__file__).resolve().parent;O=R/'output';A=R/'assembled';A.mkdir(exist_ok=True)
def read(p):return json.loads(p.read_text())
def h(b):return hashlib.sha256(b).hexdigest()
def compact(x):return json.dumps(x,ensure_ascii=False,separators=(',',':'))
D=read(O/'topography.json');S=read(R/'supplemental-reviews.json');B={b['id']:b for b in D['blocks']}
assert len(D['commentary'])==119 and not D['coverage']['remaining_numbered_targets']
assert Counter(x['category'] for x in S)==dict(note=49,caption=8,coda=14,**{'front matter':3})
assert all(s['block_id'] in B for s in S)
manifest=read(R/'source-manifest.json');ss={s['id']:s for s in manifest['sources']}
program_names=['build.py','audit_rules.py','fetch_sources.py','verify_primary.py','east_checks.py','gospel_checks.py','gospel_visual.py','custody_checks.py','completion_checks.py','supplement.py','assemble.py','check_reader.py','check_assembled.py','unpack.py']
programs={n:dict(sha256=h((R/n).read_bytes()),text=(R/n).read_text()) for n in program_names if (R/n).exists()}
input_names=['source-manifest.json','entries.json','comparisons.json','web-observations.json','author-steering.json','plate-meta.json','supplemental-reviews.json']
inputs={n:dict(sha256=h((R/n).read_bytes()),text=(R/n).read_text()) for n in input_names}
result_names=['validation.json','primary-checks.json','east-checks.json','gospel-checks.json','custody-checks.json','completion-checks.json']
results={n:read(O/n) for n in result_names}
# Keep every exact routed window available offline without claiming full corpus payloads.
windows=defaultdict(set)
for e in D['commentary']:
 for c in e['routes']+[e['comparison']['route']]:windows[c['source_id']].add((c['line_start'],c['line_end']))
for c in D['method_routes']:windows[c['source_id']].add((c['line_start'],c['line_end']))
source_payloads={};witnesses={}
for sid,s in ss.items():
 raw=(R/'sources'/s['file']).read_bytes();assert h(raw)==s['sha256'];t=raw.decode();ls=t.splitlines()
 if len(raw)<=500000:
  source_payloads[sid]=dict(mode='full pinned file',file=s['file'],sha256=s['sha256'],text=t)
 else:
  source_payloads[sid]=dict(mode='routed excerpts plus immutable full-source identity',file=s['file'],sha256=s['sha256'],full_source_url=s['url'],full_source_required_for_full_corpus_reproduction=True)
 # Keep separate windows so exact link ranges remain directly identifiable.
 ww=[dict(line_start=a,line_end=b,text='\n'.join(ls[a-1:b])) for a,b in sorted(windows[sid])]
 witnesses[sid]=ww
 if 'text' not in source_payloads[sid]:source_payloads[sid]['excerpts']=ww
plates=[]
for meta in read(R/'plate-meta.json'):
 p=R/'plates'/Path(meta['path']).name;b=p.read_bytes()
 assert len(b)==meta['size'] and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==meta['sha']
 plates.append(dict(**meta,sha256=h(b),repository='leesharks000/alexanarch',commit=ss['vision']['commit'],mime=mimetypes.guess_type(p.name)[0],encoding='base64',data=base64.b64encode(b).decode()))
# Each block gets an appropriate route, including explicit open historical work.
sm={s['block_id']:s for s in S};block_reviews=[]
for b in D['blocks']:
 if b['id'] in sm:kind='supplemental passage review';routes=[sm[b['id']]['id']]
 elif b['commentary']:kind='paragraph route or continuation';routes=b['commentary']
 elif b['kind']=='plate-link':kind='original plate identity; caption reviewed separately';routes=[]
 elif b['kind'] in ['heading','separator']:kind='navigation or separator, not an additional evidence claim';routes=[]
 elif b['kind']=='provenance' or b['text'].startswith('*This section of The Unfinished Original'):kind='deposited section attribution metadata, not an independent witness';routes=[]
 elif b['id'] in ['v12-block-133','v12-block-218','v12-block-237']:kind='declared section transition or attributed voice, not an independent witness';routes=[]
 else:raise AssertionError(('unclassified substantive block',b['id'],b['kind'],b['text'][:90]))
 block_reviews.append(dict(block_id=b['id'],kind=kind,routes=routes,sha256=b['sha256']))
D['coverage'].update(supplemental_passage_reviews=len(S),note_reviews=49,caption_reviews=8,coda_reviews=14,front_matter_reviews=3,all_body_blocks_have_typed_routes=True,clause_level_grounding_complete=False)
D['supplemental_reviews']=S;D['block_review_index']=block_reviews
all_sources=sorted(source_payloads)
license_note='Rights remain source-specific. The authored book is Lee Sharks’s CC BY 4.0 work; source editions and transcriptions keep the licences and attribution in the source manifest. DSS excerpts are CC BY-NC 4.0. This combined record has no blanket licence overriding its components. Original plates are retained as deposited, not newly generated.'
record=dict(schema='talos-evidence/1.0',title='The Ground Under the Building',commentator='Talos Morrow',author='Lee Sharks',assembled_date='2026-12-11',subject='#1842, The Unfinished Original, v1.2',record=D,authored_inputs=inputs,results=results,programs=programs,source_payloads=source_payloads,original_plates=plates,licensing=license_note,reproduction=dict(status='Local textual/finite checks executed; historical experiments not rerun',instructions=['Run the embedded unpack.py against this JSON to restore inputs, scripts, full retained sources and plates.','Run fetch_sources.py to retrieve the remaining full corpora by immutable commit; all identities are checked.','Run build.py and supplement.py, then assemble.py. The browser verification additionally needs Playwright and Chromium.'],full_sources_embedded=sum(v['mode']=='full pinned file' for v in source_payloads.values()),source_identities=len(ss),omitted_large_full_sources=[sid for sid,v in source_payloads.items() if 'text' not in v],dependencies=['Python 3 standard library for textual checks; lxml for assembly','Playwright and Chromium for interface checks'],scope='Pinned full corpus files are externally retrievable; selected excerpts and results are offline. This file does not claim an offline rerun of historical experiments.'),author_steering=read(R/'author-steering.json'))
# Structured HTML editing preserves the exact text strings in the machine record.
root=LH.fromstring((O/'reader.html').read_text())
if root.find('body') is None:
 body=ET.SubElement(root,'body');head=root.find('head')
 for child in list(head):
  if child.tag not in ['meta','title','style','link']:head.remove(child);body.append(child)
def element(markup):return LH.fragment_fromstring(markup)
root.find('head/title').text='The Ground Under the Building · Talos Morrow · complete first edition'
header=root.xpath('//header')[0];hp=header.xpath('./p')
hp[0].text='Talos Morrow · commentary for inferential honesty · first edition 1.0'
hp[1].text='The Unfinished Original (#1842 v1.2), by Lee Sharks: complete deposited body, notes, coda, appendix and eight original plates. All 119 numbered paragraphs have paired commentary routes; 49 notes, eight captions, the coda and front matter have additional passage reviews.'
hp[2].text='Read a claim beside its grounds, the received account’s grounds and limits, the inferential operation, the exact results and the open step. Navigation completeness is not blanket historical proof. Original claims and their corrections remain visible together.'
header.insert(4,element('<p class="small">This reader works offline. “Read here” opens retained witness windows; result and code links open embedded records. Links to full editions and institutional pages remain external. The companion JSON preserves the complete evidence graph, input identities, scripts and original plates. Large full corpora remain pinned external reproduction inputs.</p>'))
header.append(element('<p><label><input type="checkbox" id="book-only" style="width:auto"> Book only</label> · <a href="#evidence-library">Evidence and reproduction</a></p>'))
for s in S:
 sec=root.xpath(f'//section[@id="{s["block_id"]}"]')[0];aside=sec.find('aside');aside.clear()
 snippet='<article class="passage-review" id="'+s['id']+'"><h3>'+html.escape(s['category'].capitalize())+' · grounds and operation</h3><p>'+html.escape(s['reading'])+'</p><p><strong>Received transition requiring warrant.</strong> '+html.escape(s['received_limit'])+'</p><p>Follow '+', '.join('<a href="#entry-'+eid+'">'+eid+'</a>' for eid in s['entry_ids'])+'.</p>'
 if s['computation_routes']:
  snippet+='<ul>'+''.join('<li><a href="'+html.escape(c['artifact'].split('/')[-1]+'#'+c['json_pointer'])+'">'+html.escape(c['result_kind'])+' · '+html.escape(c['json_pointer'])+'</a></li>' for c in s['computation_routes'])+'</ul>'
 if s['web_evidence']:
  seen=set();snippet+='<ul>'
  for w in s['web_evidence']:
   if w['id'] in seen:continue
   seen.add(w['id']);snippet+='<li><a href="'+html.escape(w['url'])+'">'+html.escape(w['locator'])+'</a></li>'
  snippet+='</ul>'
 aside.append(element(snippet+'</article>'))
plate_blocks=[b for b in D['blocks'] if b['kind']=='plate-link'];assert len(plate_blocks)==len(plates)
for b,plate in zip(plate_blocks,plates):
 sec=root.xpath('//section[@id="'+b['id']+'"]')[0];container=sec.find('div');shown=container.find('div');shown.clear()
 alt=re.match(r'!\[([^]]*)\]',b['text']).group(1)
 img=LH.Element('img',src='data:'+plate['mime']+';base64,'+plate['data'],alt=alt,**{'class':'original-plate','data-git-blob':plate['sha']});shown.append(img)
 aside=sec.find('aside');aside.clear();aside.append(element('<p class="small">Original deposited plate · byte identity checked. The next caption has its own review.</p>'))
# Repair markdown tables in the deposited text without changing any cell.
for b in D['blocks']:
 if b['kind']!='table':continue
 sec=root.xpath('//section[@id="'+b['id']+'"]')[0];shown=sec.find('div').find('div');shown.clear()
 rows=[[c.strip() for c in ln.strip().strip('|').split('|')] for ln in b['text'].splitlines()]
 table=LH.Element('table',**{'class':'book-table'});thead=ET.SubElement(table,'thead');tr=ET.SubElement(thead,'tr')
 for c in rows[0]:ET.SubElement(tr,'th').text=c
 tbody=ET.SubElement(table,'tbody')
 for row in rows[2:]:
  tr=ET.SubElement(tbody,'tr')
  for c in row:ET.SubElement(tr,'td').text=c
 shown.append(table)
# Result and producer links resolve to embedded content; external witness links retain both options.
for a in list(root.xpath('//a[@href]')):
 href=a.get('href');bare=href.split('#',1)[0];pointer=href.split('#',1)[1] if '#' in href else ''
 if bare in results or bare.removeprefix('../') in programs:
  name=bare if bare in results else bare.removeprefix('../')
  a.set('href','#evidence-dialog');a.set('data-evidence',name);a.set('data-pointer',pointer)
 elif href.startswith('https://github.com/') and '#L' in href:
  base,lines=href.split('#L',1);sid=next((sid for sid,s in ss.items() if s['url']==base),None)
  if sid:
   m=re.fullmatch(r'(\d+)-L(\d+)',lines)
   if m and (int(m[1]),int(m[2])) in windows[sid]:
    button=LH.Element('a',href='#evidence-dialog',**{'class':'read-here','data-source':sid,'data-lines':f'{m[1]}:{m[2]}'})
    button.text='Read here';button.tail=' ';a.addnext(button)
# Provide a stable home for every navigation/result target.
footer=element('<section id="evidence-library"><h2>Evidence and reproduction</h2><p>'+html.escape(license_note)+'</p><p>119 paired paragraph routes · 74 additional passage reviews · 53 pinned source identities. Every result is typed: a native location, literal census, conditional count, retained experiment, or authored interpretation.</p><div id="library-links"></div><p>Open witnesses remain explicit in the closing result record. The received text is retained alongside corrections; no historical experiment was rerun for this edition.</p></section>')
root.find('body').append(footer);lib=footer.xpath('.//*[@id="library-links"]')[0]
for name in results:
 p=ET.SubElement(lib,'p');a=ET.SubElement(p,'a',href='#evidence-dialog',**{'data-evidence':name,'data-pointer':''});a.text=name
for name in ['source-manifest.json','author-steering.json']:
 p=ET.SubElement(lib,'p');a=ET.SubElement(p,'a',href='#evidence-dialog',**{'data-evidence':name,'data-pointer':''});a.text=name
root.find('body').append(element('<dialog id="evidence-dialog" aria-labelledby="evidence-title"><button id="close-evidence" type="button">Close</button><h2 id="evidence-title"></h2><p id="evidence-meta" class="small"></p><pre id="evidence-content"></pre></dialog>'))
payload={'results':results,'programs':programs,'inputs':inputs,'witnesses':witnesses,'source_manifest':manifest}
jsdata=LH.Element('script',id='embedded-evidence',type='application/json');jsdata.text=compact(payload).replace('</','<\\/');root.find('body').append(jsdata)
js=LH.Element('script');js.text=r'''
const evidence=JSON.parse(document.querySelector('#embedded-evidence').textContent);
const dialog=document.querySelector('#evidence-dialog');
function pointer(obj,p){for(const raw of p.split('/').slice(1)){const k=raw.replace(/~1/g,'/').replace(/~0/g,'~');obj=obj[k];}return obj;}
document.addEventListener('click',ev=>{const a=ev.target.closest('a[data-evidence],a[data-source]');if(!a)return;ev.preventDefault();let title,body,meta='';
 if(a.dataset.source){const [start,end]=a.dataset.lines.split(':').map(Number);const w=evidence.witnesses[a.dataset.source].find(x=>x.line_start===start&&x.line_end===end);title=a.dataset.source+' · lines '+start+'–'+end;body=w.text;const s=evidence.source_manifest.sources.find(x=>x.id===a.dataset.source);meta='Pinned source SHA-256 '+s.sha256+' · '+s.read_scope;}
 else{const name=a.dataset.evidence;title=name+(a.dataset.pointer||'');if(evidence.results[name])body=JSON.stringify(pointer(evidence.results[name],a.dataset.pointer||''),null,2);else if(evidence.programs[name]){body=evidence.programs[name].text;meta='Producer SHA-256 '+evidence.programs[name].sha256;}else body=evidence.inputs[name].text;}
 document.querySelector('#evidence-title').textContent=title;document.querySelector('#evidence-meta').textContent=meta;document.querySelector('#evidence-content').textContent=body;dialog.showModal();
});document.querySelector('#close-evidence').addEventListener('click',()=>dialog.close());
document.querySelector('#book-only').addEventListener('change',ev=>document.body.classList.toggle('book-only',ev.target.checked));
document.addEventListener('click',ev=>{const a=ev.target.closest('a[href^="#"]');if(a&&!a.dataset.evidence&&!a.dataset.source&&document.querySelector('#find').value){document.querySelector('#find').value='';document.querySelector('#find').dispatchEvent(new Event('input'));}});
''';root.find('body').append(js)
style=LH.Element('style');style.text='''.original-plate{display:block;max-width:100%;height:auto;background:#fbf8f1}.read-here{font:.8rem system-ui;margin-left:.5rem;white-space:nowrap}.passage-review{border-left:2px solid #8a7050;padding-left:1rem}dialog{max-width:min(92vw,1080px);max-height:85vh;border:1px solid #8a7050;border-radius:8px;padding:1rem;box-sizing:border-box}dialog pre{white-space:pre-wrap;overflow-wrap:anywhere;font: .85rem/1.5 ui-monospace,monospace}dialog::backdrop{background:#0008}.book-only .unit{grid-template-columns:minmax(0,1fr);max-width:900px;margin:auto}.book-only .unit>aside{display:none}.book-table{width:100%;table-layout:fixed;border-collapse:collapse;font:.85rem/1.5 system-ui}.book-table th,.book-table td{padding:.5rem;border:1px solid #8886;overflow-wrap:anywhere}body,aside,article,section,pre{min-width:0;overflow-wrap:anywhere}a{overflow-wrap:anywhere}.book>div{white-space:normal}#evidence-library{border-top:2px solid #8a7050;padding-top:1rem;margin-top:2rem}''';root.find('head').append(style)
# Book prose has real emphasis while exact source text remains in the machine record.
for div in root.xpath('//section[contains(@class,"unit")]/div[@class="book"]/div'):
 if len(div)==0 and div.text:
  t=div.text
  if t.startswith('```'):div.set('class','small');continue
  # Existing strong and links stay intact; this case covers plain bylines only.
  if t.startswith('*') and t.endswith('*') and t.count('*')==2:
   div.text=None;ET.SubElement(div,'em').text=t[1:-1]
page='<!doctype html>\n'+LH.tostring(root,encoding='unicode',method='html')
# All local source/result dependencies have become inline evidence; remaining links are explicit web navigation.
assert not re.search(r'href="(?:\.\./|(?:primary|east|gospel|custody|completion)-checks\.json)',page)
ids=re.findall(r'\bid="([^"\s]+)"',page);assert len(ids)==len(set(ids))
assert all(a in ids for a in re.findall(r'href="#([^"\s]+)"',page))
(A/'TALOS-COMMENTARY-v1.0.html').write_text(page)
(A/'TALOS-EVIDENCE-v1.0.json').write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')
report=dict(numbered_routes=119,supplemental_reviews=74,body_blocks=287,plates=8,pinned_sources=len(ss),result_routes=D['checks']['exact_computation_routes'],retained_full_source_files=record['reproduction']['full_sources_embedded'],external_large_full_sources=record['reproduction']['omitted_large_full_sources'],historical_experiment_reruns=0,files=[dict(name=p.name,bytes=p.stat().st_size,sha256=h(p.read_bytes())) for p in sorted(A.glob('TALOS-*'))])
(O/'assembly-checks.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
