from pathlib import Path
import json
import argparse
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
        results.append({'width':width,'height':height,'cards':expected_cards,'paired_accounts':expected_cards,'primary_details':'passed','search':'passed','internal_navigation':'passed','horizontal_overflow':False,'page_errors':errors})
        page.close()
    browser.close()
(r/'output/reader-checks.json').write_text(json.dumps({'kind':'local Chromium desktop and emulated-phone checks; not live-site acceptance','results':results},indent=2)+'\n')
print(json.dumps(results))
