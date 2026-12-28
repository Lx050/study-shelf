"""Check the real shelf search > course > evidence > inline supplemental exercises on three screens."""
import argparse, functools, http.server, json, pathlib, threading
from fractions import Fraction as F
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parents[1]
data = json.loads((ROOT/'data/public-learning-sources.json').read_text())
cfg = json.loads((ROOT/'data/course-flow.json').read_text())
parser = argparse.ArgumentParser()
parser.add_argument('--chromium', required=True)
args = parser.parse_args()
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args): pass
server = http.server.ThreadingHTTPServer(('127.0.0.1',0), functools.partial(Handler, directory=ROOT))
threading.Thread(target=server.serve_forever,daemon=True).start()
base = f'http://127.0.0.1:{server.server_port}/'

def width(p):
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), p.url

def math_check():
    assert F(6,6+8) == F(3,7)
    assert F(8,20) == F(16,40) == F(24,60)
    assert F(8,20) != F(18,60)
    assert [x+2*y for x,y in [(5,0),(3,1),(1,2)]] == [5]*3
    assert (1**2+4,3**2+4)==(5,13)
    assert F(2**3,6) == 2**2 - F(2**3,3) == F(4,3)

math_check()
cases = 0
with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-dev-shm-usage'])
    for media in (320,390,1440):
        for slug, row in data['courses'].items():
            p = browser.new_page(viewport={'width':media,'height':844})
            p.set_default_timeout(6000)
            errs = []
            p.on('pageerror',lambda exc:errs.append(str(exc)))
            p.goto(base)
            p.locator('#query').fill(cfg[slug]['title'])
            p.get_by_role('link',name=cfg[slug]['title']+' · 进入课程',exact=True).click()
            p.wait_for_url('**/courses/'+slug+'/index.html#overview')
            p.locator('a[href="#resources"]').filter(has_text='资料与出处').first.click()
            p.locator('a[href="#open-sources"]').click()
            panel = p.locator('#open-sources')
            assert panel.locator('li[id^="open-ref-"]').count() == len(row['refs'])
            assert p.locator('[data-source-category]').count() == 6
            width(p)
            for u in row['units']:
                anchor='open-unit-'+u['module']
                panel.locator(f'a[href="guide.html#{anchor}"]').click()
                p.wait_for_url('**/guide.html#'+anchor)
                box=p.locator('#'+anchor)
                assert box.get_by_text(u['question'],exact=False).count()==1
                ans=box.locator('details').first
                assert not ans.evaluate('e=>e.open')
                ans.locator('summary').click()
                assert box.get_by_text(u['answer'],exact=False).is_visible()
                refs=box.locator('details').nth(1)
                refs.locator('summary').click()
                assert refs.locator('a').count()==len(u['refs'])
                width(p)
                bar=p.locator('#shelf-course-bar')
                bar.get_by_role('button',name='打开课程目录').click()
                assert p.locator('#ss-panel[open]').is_visible()
                p.keyboard.press('Escape')
                assert p.url.endswith('#'+anchor)
                p.go_back()
                p.wait_for_url('**/index.html#open-sources')
                cases+=1
            assert not errs, errs
            p.close()
        print('verified viewport',media,flush=True)
    browser.close()
server.shutdown()
print(cases,'inline practice paths OK')
