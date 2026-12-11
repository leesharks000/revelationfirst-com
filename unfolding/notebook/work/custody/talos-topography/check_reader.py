from pathlib import Path
import json
import argparse
from urllib.parse import urlparse,unquote
from playwright.sync_api import sync_playwright
r=Path(__file__).resolve().parent
args=argparse.ArgumentParser()
args.add_argument('--browser',help='Optional Chromium executable; otherwise use Playwright default')
args=args.parse_args()
data=json.loads((r/'output/topography.json').read_text())
expected_cards=len(data['commentary'])
with sync_playwright() as p:
    options={'headless':True,'args':['--no-sandbox']}
    if args.browser: options['executable_path']=args.browser
    browser=p.chromium.launch(**options)
    results=[]
    for width,height in [(1366,900),(390,844)]:
        page=browser.new_page(viewport={'width':width,'height':height})
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.goto((r/'output/reader.html').as_uri())
        assert page.locator('.card').count()==expected_cards
        assert page.locator('.comparison').count()==expected_cards
        computation_links=page.locator('.computations a').evaluate_all('(xs)=>xs.map(x=>x.href)')
        for href in computation_links:
            assert Path(unquote(urlparse(href).path)).is_file(),href
        assert page.locator('.unit').count()==270
        assert page.evaluate('document.documentElement.scrollWidth')<=width
        page.locator('#find').fill('TM-12')
        assert page.locator('.unit:not(.hidden)').count()==1
        page.locator('#find').fill('')
        page.locator('nav a[href="#v12-9-11"]').click()
        assert page.url.endswith('#v12-9-11')
        assert page.locator('#entry-TM-12').is_visible()
        assert page.locator('#entry-TM-12 .comparison').inner_text().find('received chronology')>=0
        page.locator('a.noteref').first.click()
        assert '#v12-note-' in page.url
        assert not errors,errors
        page.screenshot(path=str(r/'output'/f'preview-{width}.png'))
        page.locator('#find').fill('')
        page.locator('nav a[href="#v12-2-2"]').click()
        primary=page.locator('#v12-2-2 details')
        primary.locator('summary').click()
        assert 'ποδήρης' in primary.inner_text()
        page.locator('nav a[href="#v12-4-4"]').click()
        assert page.locator('#v12-4-4 details').count()==1
        page.locator('nav a[href="#v12-5-9"]').click()
        assert page.locator('#v12-5-9 .inventory tbody tr').count()==6
        assert 'grouped Hebrews/Barnabas plus Philip' in page.locator('#v12-5-9 .inventory').inner_text()
        assert page.locator('#v12-5-9 .inventory tbody tr').last.locator('td').last.inner_text()=='1'
        assert page.locator('#v12-5-9').evaluate('(el) => el.scrollWidth <= el.clientWidth')
        page.locator('#v12-5-9 details summary').click()
        assert 'editorial matter' in page.locator('#v12-5-9 details').inner_text()
        page.locator('nav a[href="#v12-5-5"]').click()
        page.locator('#v12-5-5 details summary').click()
        assert 'HEB 10:29' in page.locator('#v12-5-5 details').inner_text()
        page.locator('nav a[href="#v12-6-9"]').click()
        figure=page.locator('#v12-6-9 .axis-explorer')
        assert figure.locator('svg').count()==2
        assert page.locator('#v12-6-9 .computations a[href="gospel-checks.json#/geometry"]').count()==1
        assert figure.locator('.axis-pair:not(.hidden)').count()==2
        for key in ['third','affiliations','births-beginnings']:
            figure.locator(f'button[data-axis="{key}"]').click()
            assert figure.locator(f'.axis-pair[data-pairing="{key}"]:not(.hidden)').count()==2
            assert figure.locator('button[aria-pressed="true"]').count()==1
        assert 'opposite at the poles; neighbours at the corners' in figure.locator('#axis-readout').inner_text()
        assert page.evaluate('document.documentElement.scrollWidth')<=width
        figure.screenshot(path=str(r/'output'/f'gospel-geometry-{width}.png'))
        page.locator('nav a[href="#v12-7-1"]').click()
        page.locator('#v12-7-1 details summary').click()
        assert 'positions_total' in page.locator('#v12-7-1 details').inner_text()
        page.locator('nav a[href="#v12-9-8"]').click()
        assert page.locator('#v12-9-8 .evidence-table').count()==2
        assert page.locator('#v12-9-8 .evidence-table').first.locator('tbody tr').count()==8
        assert 'interval includes baseline' in page.locator('#v12-9-8 .evidence-table').first.inner_text()
        page.locator('nav a[href="#v12-10-12"]').click()
        assert page.locator('#v12-10-12 .web-evidence a').count()==4
        assert page.locator('#v12-10-12 .evidence-table tbody tr').count()==4
        assert 'Pauline letters including Hebrews' in page.locator('#v12-10-12 .evidence-table').inner_text()
        assert page.evaluate('document.documentElement.scrollWidth')<=width
        page.locator('#v12-10-12 .evidence-table').screenshot(path=str(r/'output'/f'custody-orders-{width}.png'))
        assert not errors,errors
        results.append({'width':width,'height':height,'cards':expected_cards,'paired_accounts':expected_cards,'primary_details':'passed','east_inventory_table':'six scenarios; grouped Barnabas plus Philip leaves one open','east_primary_and_editorial_boundaries':'passed','gospel_geometry':'three selectable matchings in two layouts; active states and twelve-position details passed','computation_and_producer_links':len(computation_links),'search':'passed','internal_navigation':'passed','horizontal_overflow':False,'page_errors':errors})
        page.close()
    browser.close()
(r/'output/reader-checks.json').write_text(json.dumps({'kind':'local Chromium desktop and emulated-phone checks; not live-site acceptance','results':results},indent=2)+'\n')
print(json.dumps(results))
