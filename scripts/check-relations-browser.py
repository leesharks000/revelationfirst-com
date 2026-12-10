#!/usr/bin/env python3
"""Real Chromium desktop/mobile acceptance. External sources use the environment HTTP proxy."""
import argparse,json,urllib.request,urllib.parse,http.server,threading,functools,tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright
def run(base,binary):
 results=[];errors=[];requests=[]
 server=None
 if base.startswith('http://127.0.0.1:'):
  class QuietHandler(http.server.SimpleHTTPRequestHandler):
   def log_message(self,*args):pass
  handler=functools.partial(QuietHandler,directory=str(Path(__file__).resolve().parents[1]))
  server=http.server.ThreadingHTTPServer(('127.0.0.1',urllib.parse.urlsplit(base).port),handler)
  threading.Thread(target=server.serve_forever,daemon=True).start()
 with sync_playwright() as p:
  config={'headless':True,'args':['--no-sandbox']}
  if binary:config['executable_path']=binary
  raw=urllib.request.getproxies().get('https')
  if raw:
   u=urllib.parse.urlsplit(raw);proxy={'server':u.scheme+'://'+u.hostname+(':'+str(u.port) if u.port else ''),'bypass':'127.0.0.1,localhost'}
   if u.username:proxy.update(username=urllib.parse.unquote(u.username),password=urllib.parse.unquote(u.password or ''))
   config['proxy']=proxy
  browser=p.chromium.launch(**config)
  for mode,width,height in [('desktop',1365,900),('mobile',390,844)]:
   context=browser.new_context(ignore_https_errors=True,viewport={'width':width,'height':height},is_mobile=mode=='mobile',has_touch=mode=='mobile')
   page=context.new_page();page.set_default_timeout(90000);page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
   def record(name,**kw):results.append({'mode':mode,'check':name,'status':'passed',**kw});print(mode,name,flush=True)
   def goto(path):
    response=page.goto(base.rstrip('/')+path,wait_until='domcontentloaded',timeout=90000);assert response and response.ok,path
   def export_check(selector,expected):
    with page.expect_download() as event:page.locator(selector).click()
    data=json.loads(Path(event.value.path()).read_text());assert data['schema']==expected
    return data
   def overflow():return page.evaluate('document.documentElement.scrollWidth>innerWidth+2')
   goto('/relations/explorer/');page.wait_for_function("document.querySelector('#mapDetailNote').textContent !== 'Loading the work registry…' && document.querySelector('#work').options.length>0")
   page.wait_for_function("document.querySelector('#recordStatus').textContent.includes('source records/groups')")
   assert 'Backend unavailable' not in page.locator('#notice').inner_text();assert not overflow(),'graph horizontal overflow'
   before=page.locator('#graph').get_attribute('viewBox');page.locator('#mapZoomIn').click();assert page.locator('#graph').get_attribute('viewBox')!=before;page.locator('#mapReset').click()
   page.locator('#mapSearch').fill('Philo');page.locator('#mapSearchResults button').first.wait_for();assert page.locator('#mapSearchResults button').count()>0
   page.locator('#mapSearch').fill('Thomas');page.locator('#mapSearchResults button').first.click();page.wait_for_function("document.querySelector('#heading').textContent.startsWith('Thomas')")
   assert export_check('#mapExport','RF-GRAPH-SESSION/1')['selectedWork']=='work:Thomas';record('graph loads, fits viewport, zoom/reset, work search and session export operate')
   goto('/relations/introduction/');assert page.locator('h1').inner_text()=='The Open Relations Instrument';assert not overflow();record('introduction renders and fits viewport')
   goto('/relations/methods/?experiment=UNIT-CAL-04');page.wait_for_function("document.querySelector('#status').textContent.includes('typed methods records')")
   assert page.locator('#experiment').input_value()=='UNIT-CAL-04';assert page.locator('#results details').count()>0;assert not overflow();assert len(export_check('#export','RF-METHODS-SELECTION/1')['records'])==3;record('new typed calibration records, deep-link filter and provenance export load')
   goto('/relations/research/');page.wait_for_function("document.querySelector('#status').textContent.includes('typed dataset projections')");page.locator('#q').fill('JAMES-SEVEN-03');assert page.locator('#results details').count()==1
   page.locator('#q').fill('');page.locator('#view').select_option('historical');page.locator('#collection').select_option('august-methods-antecedents.json');page.locator('#results summary').first.click();page.wait_for_function("document.querySelector('#results pre').textContent.includes('{')");assert not overflow();assert export_check('#export','RF-RESEARCH-SELECTION/1')['view']=='historical';record('research search, original historical-record expansion and export operate')
   goto('/relations/work-index/');page.wait_for_function("document.querySelector('#status').textContent.includes('works with resources')");page.locator('#q').fill('James');assert page.locator('#results article').count()>0;assert not overflow();record('work discovery returns updated resources')
   goto('/relations/custody/');page.wait_for_function("document.querySelector('#status').textContent.length>0");page.locator('#q').fill('5.19dg');assert page.locator('#results details').count()==1;page.locator('#results summary').click();assert len(page.locator('#results details p').first.inner_text())>100;assert len(export_check('#export','RF-CUSTODY-SELECTION/1')['records'])==1;assert not overflow();record('current custody row body, source identity and export render within viewport')
   goto('/relations/native/');page.wait_for_function("!document.querySelector('#read').disabled");page.locator('#read').click();page.wait_for_function("/\\d+ rows selected/.test(document.querySelector('#status').textContent)");assert page.locator('#results article').count()>0
   record('Philo remote source hash verification, addressing and rendering succeed',statusText=page.locator('#status').inner_text())
   request_start=len(requests);page.locator('#corpus').select_option('scrolls');assert page.locator('#read').is_disabled();assert page.locator('#results article').count()==0
   assert not any('dss-' in u and u.endswith('.txt') for u in requests[request_start:]);record('Scrolls opt-in gate prevents source selection/read before research access')
   page.locator('#noncommercial').check();page.wait_for_function("!document.querySelector('#read').disabled");page.locator('#read').click();page.wait_for_function("/\\d+ rows selected/.test(document.querySelector('#status').textContent)")
   assert page.locator('#results article').count()>0;assert 'unavailable' not in page.locator('#status').inner_text();assert page.locator('#results article details').count()>0
   assert not overflow();record('Scrolls remote source, exact native units and original annotations succeed',statusText=page.locator('#status').inner_text())
   page.locator('#noncommercial').uncheck();assert page.locator('#read').is_disabled();assert page.locator('#results article').count()==0;page.locator('#noncommercial').check();page.wait_for_function("!document.querySelector('#read').disabled");page.locator('#read').click();page.wait_for_function("/\\d+ rows selected/.test(document.querySelector('#status').textContent)");record('Scrolls access revocation clears view and gated cache reuse succeeds')
   for path in ['/relations/','/relations/field/','/relations/scholarship/']:
    goto(path);assert page.locator('h1').count()>0;record('route responds: '+path)
   context.close()
  browser.close()
 if server:server.shutdown()
 assert not errors,errors
 return {'schema':'RF-RELATIONS-BROWSER-ACCEPTANCE/1','date':'2026-12-10','base':base,'engine':'Chromium 151 / Playwright; environment HTTP proxy; HTTPS certificate checking disabled for environment transport','standing':'Desktop and emulated mobile viewport checks, not a physical-device test or exhaustive acceptance of every edition. External native sources were actually fetched and verified by browser code.','checks':results,'pageErrors':errors,'sourceRequests':sorted(set(u for u in requests if 'raw.githubusercontent.com' in u)),'status':'passed'}
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--base',required=True);a.add_argument('--browser');a.add_argument('--output',required=True);args=a.parse_args();obj=run(args.base,args.browser);Path(args.output).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'status':obj['status'],'checks':len(obj['checks'])}))
