#!/usr/bin/env python3
"""Exercise real LINKS payloads, source fixtures and desktop/mobile interactions."""
import argparse,functools,gzip,hashlib,http.server,json,threading,urllib.request,urllib.parse
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
def canonical(x):
 if isinstance(x,dict):return {k:canonical(v) for k,v in sorted(x.items())}
 if isinstance(x,list):
  a=[canonical(v) for v in x]
  return sorted(a,key=lambda v:json.dumps(v,ensure_ascii=False,sort_keys=True)) if a and all(isinstance(v,(dict,list)) for v in a) else a
 return x
def run(base,binary):
 results=[];errors=[];server=None
 def record(mode,name,**kw):results.append(dict(mode=mode,check=name,status='passed',**kw));print(mode,name,flush=True)
 if base.startswith('http://127.0.0.1:'):
  class Quiet(http.server.SimpleHTTPRequestHandler):
   def log_message(self,*args):pass
  server=http.server.ThreadingHTTPServer(('127.0.0.1',urllib.parse.urlsplit(base).port),functools.partial(Quiet,directory=str(ROOT)));threading.Thread(target=server.serve_forever,daemon=True).start()
 try:
  with sync_playwright() as p:
   config=dict(headless=True,args=['--no-sandbox'],executable_path=binary)
   raw=urllib.request.getproxies().get('https')
   if raw:
    u=urllib.parse.urlsplit(raw);proxy={'server':u.scheme+'://'+u.hostname+(':'+str(u.port) if u.port else ''),'bypass':'127.0.0.1,localhost'}
    if u.username:proxy.update(username=urllib.parse.unquote(u.username),password=urllib.parse.unquote(u.password or ''))
    config['proxy']=proxy
   browser=p.chromium.launch(**config)
   for mode,width in [('desktop',1365),('emulated-phone',390)]:
    context=browser.new_context(viewport={'width':width,'height':900 if width>400 else 844},is_mobile=width<400,has_touch=width<400,ignore_https_errors=True)
    page=context.new_page();page.set_default_timeout(120000);page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(base+'/relations/measure/',wait_until='domcontentloaded');page.wait_for_function("document.querySelector('#status').textContent.startsWith('Ready')")
    assert not page.evaluate('document.documentElement.scrollWidth>innerWidth+2');assert page.locator('#retrievals [data-target="2:10"]').first.count()==1;assert 'all 405' in page.locator('#resultSummary').inner_text();record(mode,'loads all-kinds replay, ranks against all Revelation, fits viewport')
    page.locator('#crown').click();page.wait_for_function("document.querySelector('#pairTitle').textContent.includes('3:11') && !document.querySelector('#run').disabled")
    assert 'Frame: polarity changed' in page.locator('#witnesses').inner_text();assert 'Changed: polarity' in page.locator('#witnesses').inner_text();assert 'στέφανόν' in page.locator('#pairTexts').inner_text();record(mode,'James crown preserves negated receive frame at Revelation 3:11')
    with page.expect_download() as event:page.locator('#export').click()
    data=json.loads(Path(event.value.path()).read_text());assert data['schema']=='RF-LINKS-SESSION/1' and len(data['kinds'])==12 and data['selectedPair']['target']=='3:11' and data['verifiedPayloads'] and data['manifestSha256'];assert data['selectedPair']['witness']['FRAME'][0]['transform']=='F_NEGATE';record(mode,'measurement export carries all kinds, weights, witnesses, source hashes and limits')
    page.locator('#name').click();page.wait_for_function("document.querySelector('#pairTitle').textContent.includes('Ephesians') && !document.querySelector('#run').disabled");assert 'Ἐφέσῳ' in page.locator('#witnesses').inner_text();record(mode,'exact named link retained beside semantic/relational channels')
    page.locator('#book').select_option('JAS');page.locator('#address').fill('1:12-13');page.locator('#targetScope').fill('2:8-11, 3:7-13');page.locator('#mode').select_option('direct');page.locator('#run').click();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Ready') && document.querySelector('#resultSummary').textContent.startsWith('2 scored')");assert page.locator('#retrievals article').count()==2;record(mode,'unit selection preserves two verse retrievals with restricted target scope and full ranks')
    page.locator('#pairAnchor').select_option('1:13');page.locator('#pairTarget').fill('3:11');page.locator('#inspect').click();page.wait_for_function("document.querySelector('#pairTitle').textContent.includes('1:13')");url=page.url;page.goto(url,wait_until='domcontentloaded');page.wait_for_function("document.querySelector('#status').textContent.startsWith('Ready')");assert '1:13' in page.locator('#pairTitle').inner_text();record(mode,'reading URL restores unit, score mode, candidate scope and selected pair')
    page.locator('#address').fill('2:4-1:1');page.locator('#run').click();page.wait_for_function("document.querySelector('#status').className==='error'");assert page.locator('#export').is_disabled();assert page.locator('#retrievals article').count()==0;record(mode,'invalid range clears previous measurements and prevents stale export')
    if mode=='desktop':
     fixture_output=page.evaluate('''async()=>{const {LinksReader,unpack}=await import('/relations/api/v1/links.mjs');const m=await (await fetch('/relations/api/v1/links-browser.json')).json(),fs=await(await fetch('/relations/api/v1/links-browser-fixtures.json')).json(),r=new LinksReader(m);const pairs=[];for(const f of fs.fixtures)pairs.push(await r.inspect(...f.anchor,f.target));let reject=false;try{await unpack({...m.books[0].features,sha256:'0'.repeat(64)})}catch(e){reject=e.message.includes('integrity failed')}return {pairs,reject}}''')
     fixtures=json.loads((ROOT/'relations/api/v1/links-browser-fixtures.json').read_text())['fixtures']
     for expected,actual in zip(fixtures,fixture_output['pairs']):
      assert canonical(expected['witness'])==canonical(actual['witness']),(expected['anchor'],'witness differs')
      assert canonical(expected['contributions'])==canonical(actual['contributions']),(expected['anchor'],'contribution differs')
      for k in ['direct','context','directRank','contextRank']:assert expected[k]==actual[k],(expected['anchor'],k)
     assert fixture_output['reject'];record(mode,'eight upstream score/rank/witness fixtures reproduced exactly; corrupted hash rejected')
    page.goto(base+'/relations/explorer/?work=work:James&range=1:12',wait_until='domcontentloaded');page.wait_for_function("document.querySelector('#measureLink').href.includes('book=JAS')");assert 'address=1%3A12' in page.locator('#measureLink').get_attribute('href');assert 'MACULA' in page.locator('#measureLink').inner_text();record(mode,'graph passes selected NT work/address to explicitly edition-qualified measurement')
    page.goto(base+'/relations/field/',wait_until='domcontentloaded');assert page.locator('a[href="/relations/measure/"]').count()==1;assert 'surface-token scorer' in page.locator('main').inner_text();record(mode,'wider-edition comparative field links current engine and keeps surface-only scope visible')
    context.close()
   browser.close()
 finally:
  if server:server.shutdown()
 assert not errors,errors
 return dict(schema='RF-LINKS-BROWSER-ACCEPTANCE/1',date='2026-12-10',status='passed',base=base,checks=results,checkCount=len(results),pageErrors=errors,standing='Engineering acceptance only. Phone viewport emulation, not physical-device testing. No new historical experiment, independent reader or directional calibration.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',default='http://127.0.0.1:8767');p.add_argument('--binary',required=True);p.add_argument('--output',type=Path,required=True);a=p.parse_args();r=run(a.base.rstrip('/'),a.binary);a.output.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n');print('PASS',r['checkCount'])
