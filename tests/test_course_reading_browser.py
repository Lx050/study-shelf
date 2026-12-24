"""Run against the real static site locally. Requires Playwright and compatible Chromium.
Usage: python tests/test_course_reading_browser.py [--chromium /path/to/chromium] [--slug probability]
No original course documents, login or network services are needed.
"""
import argparse
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from threading import Thread
from functools import partial
from pathlib import Path
import json


def main():
    from playwright.sync_api import sync_playwright
    root=Path(__file__).resolve().parents[1]
    class H(SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    h=ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=str(root)))
    Thread(target=h.serve_forever,daemon=True).start()
    url='http://127.0.0.1:%d'%h.server_port
    private=[]
    wanted={'analog-electronics':'模拟电子电路','c-language':'C 语言程序设计','electromagnetic-fields-waves':'电磁场与电磁波','probability':'概率论','microeconomics':'微观经济学'}
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--slug',action='append',choices=wanted)
    cli.add_argument('--chromium',help='Existing Chromium binary; otherwise use Playwright’s installed Chromium.')
    args=cli.parse_args()
    if args.slug:wanted={s:wanted[s] for s in args.slug}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],headless=True)
        page=b.new_page(viewport={'width':1366,'height':900})
        page.set_default_timeout(9000)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.on('request',lambda req:private.append(req.url) if req.url.startswith('http') and not req.url.startswith(url+'/') else None)
        page.goto(url+'/tests/shelf.html')
        page.wait_for_function("!/正在/.test(document.querySelector('#status').innerText)",timeout=60000)
        assert '项检查通过' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
        print('shelf:',page.locator('#status').inner_text(),flush=True)
        stats=[]
        for w in (360,1366):
            page.set_viewport_size({'width':w,'height':810})
            for slug,term in wanted.items():
                stud=json.loads((root/'courses'/slug/'study.json').read_text()); lab=stud['local_tools'][0]['href']
                course_url=url+'/courses/'+slug+'/'
                page.goto(url);page.locator('#query').fill(term)
                enter=page.locator(f'a.enter[data-course="{slug}"]'); enter.wait_for()
                card=enter.locator('xpath=ancestor::*[contains(concat(" ",normalize-space(@class)," ")," card ")][1]')
                card.locator('a[href*="#rush"]').click()
                assert page.url.endswith('/guide.html#rush')
                assert page.locator('section#rush').is_visible()
                # The final shelf links arrive at a plan with real module jumps, not a file list.
                link=page.locator('#rush tbody a').first
                link.click();mod=page.url.rsplit('#',1)[1]
                assert page.locator(f'article[id="{mod}"]').count()==1,mod
                page.locator(f'article[id="{mod}"] summary').first.click()
                assert page.locator(f'article[id="{mod}"] details[open]').count()>=1
                cite=page.locator(f'article[id="{mod}"] .source-cite').first;cite.click()
                assert page.url.startswith(course_url+'guide.html#src-'),page.url
                assert page.locator(':target').is_visible()
                page.goto(url);page.locator('#query').fill(term)
                entry=page.locator(f'a.enter[data-course="{slug}"]');entry.wait_for();entry.click()
                assert page.url==course_url+'guide.html'
                assert term in page.locator('h1').inner_text()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,slug,'guide')
                page.get_by_role('link',name='互动练习').click()
                page.locator('#local-tools a[href="%s"]'%lab).click()
                assert page.url==course_url+lab and page.locator('h1').is_visible()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,slug,'lab')
                page.goto(course_url+'guide.html')
                page.get_by_role('link',name='闭卷自测',exact=True).first.click()
                assert page.url==course_url+'practice.html'
                count=len(stud['questions'])
                assert page.locator('.study-question').count()==count
                page.locator('.study-question summary').first.click()
                assert page.locator('.study-question details[open]').first.locator('p').count()>=2
                checkbox=page.locator('.study-question input[type=checkbox]').first
                checkbox.set_checked(False);checkbox.check();page.reload();assert checkbox.is_checked()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,slug,'practice')
                for old,new in stud['legacy_anchors'].items():
                    page.goto(course_url+'guide.html#'+old)
                    assert page.evaluate("([a,b])=>document.getElementById(a)?.closest('section,article')?.id===b",[old,new]),(slug,old,new)
                entry={'slug':slug,'width':w,'questions':count,'aliases':len(stud.get('legacy_anchors',{}))}
                stats.append(entry);print('PASS',entry,flush=True)
        assert not errors,errors
        assert not private,private
        print('ALL',len(stats),'zero off-site requests, zero JS/console errors.',flush=True)
        b.close()


if __name__ == '__main__':
    main()
