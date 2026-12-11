#!/usr/bin/env python3
"""Check the actual two-file edition, including offline witness/result/code viewing."""
from pathlib import Path
import argparse,hashlib,json,re
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parent;A=R/'assembled';O=R/'output'
args=argparse.ArgumentParser();args.add_argument('--browser');args=args.parse_args()
d=json.loads((A/'TALOS-EVIDENCE-v1.0.json').read_text());assert len(d['record']['commentary'])==119
assert len(d['record']['supplemental_reviews'])==74
assert len(d['record']['block_review_index'])==287
assert len(d['original_plates'])==8
for n,x in {**d['programs'],**d['authored_inputs']}.items():assert hashlib.sha256(x['text'].encode()).hexdigest()==x['sha256'],n
for sid,x in d['source_payloads'].items():
 if 'text' in x:assert hashlib.sha256(x['text'].encode()).hexdigest()==x['sha256'],sid
assert d['author_steering']['statement'].endswith('that is why josephus did it.')
res=[]
with sync_playwright() as p:
 opts={'headless':True,'args':['--no-sandbox']}
 if args.browser:opts['executable_path']=args.browser
 browser=p.chromium.launch(**opts)
 for w,h in [(1366,900),(390,844)]:
  page=browser.new_page(viewport={'width':w,'height':h});errors=[];network=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda q:network.append(q.url) if q.url.startswith(('http:','https:')) else None)
  page.goto((A/'TALOS-COMMENTARY-v1.0.html').as_uri(),wait_until='load')
  assert page.locator('.card').count()==119
  assert page.locator('.comparison').count()==119
  assert page.locator('.passage-review').count()==74
  assert page.locator('.unit').count()==270
  assert page.locator('img.original-plate').count()==8
  assert page.locator('img.original-plate').evaluate_all('(xs)=>xs.every(x=>x.complete&&x.naturalWidth>0)')
  assert page.evaluate('document.documentElement.scrollWidth')<=w,('overflow',w,page.evaluate('document.documentElement.scrollWidth'))
  linkcheck=page.evaluate("""() => {let results=0,witnesses=0;const errors=[];for(const a of document.querySelectorAll('a[data-evidence],a[data-source]')){try{a.click();if(!document.querySelector('#evidence-dialog').open)throw Error('dialog not open');if(!document.querySelector('#evidence-content').textContent.trim())throw Error('empty');document.querySelector('#evidence-dialog').close();if(a.dataset.source)witnesses++;else results++;}catch(e){errors.push(a.outerHTML.slice(0,180)+String(e));}}return {results,witnesses,errors};}""")
  assert not linkcheck['errors'],linkcheck['errors']
  results=linkcheck['results'];witness_count=linkcheck['witnesses']
  page.locator('#find').fill('a writer wants to write');assert page.locator('.unit:not(.hidden)').count()>=1
  page.locator('#find').fill('');page.locator('#book-only').check();assert not page.locator('#v12-11-3 aside').is_visible();page.locator('#book-only').uncheck()
  page.locator('nav a[href="#v12-6-9"]').click();figure=page.locator('#v12-6-9 .axis-explorer')
  for key in ['third','affiliations','births-beginnings']:
   figure.locator(f'button[data-axis="{key}"]').click();assert figure.locator(f'.axis-pair[data-pairing="{key}"]:not(.hidden)').count()==2
  assert 'neighbours at the corners' in figure.locator('#axis-readout').inner_text()
  figure.screenshot(path=str(O/f'assembled-geometry-{w}.png'))
  page.locator('a.noteref').first.evaluate('(x)=>x.click()');assert 'v12-note-' in page.url
  page.locator('nav a[href="#v12-A-8"]').click();assert page.locator('.book-table').count()==1
  assert page.evaluate('document.documentElement.scrollWidth')<=w
  page.locator('nav a[href="#v12-0-1"]').click();page.screenshot(path=str(O/f'assembled-preview-{w}.png'))
  assert not errors,errors;assert not network,network
  res.append(dict(width=w,height=h,cards=119,passage_reviews=74,original_plates=8,embedded_result_or_code_links_opened=results,offline_witness_links_opened=witness_count,book_only_search_notes_and_geometry='passed',horizontal_overflow=False,page_errors=errors,automatic_http_requests=network))
  page.close()
 browser.close()
(O/'assembled-reader-checks.json').write_text(json.dumps(dict(kind='actual assembled HTML; local Chromium desktop and emulated-phone verification',results=res),indent=2)+'\n')
print(json.dumps(res))
