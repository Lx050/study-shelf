"""Run from normal library home. No external URLs or accounts.
python tests/test_shared_course_flow_browser.py --chromium /tmp/chromium --screens ../pilot-shots"""
import argparse, pathlib, json, threading, functools, http.server
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser()
parser.add_argument('--chromium',required=True)
parser.add_argument('--screens',type=pathlib.Path)
args=parser.parse_args()
if args.screens: args.screens.mkdir(parents=True,exist_ok=True)
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=ROOT))
threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
def shot(page,name):
    if args.screens:page.screenshot(path=str(args.screens/(name+'.png')),animations='disabled')
def wait(page):page.wait_for_timeout(350)
def width(page):
    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth+1"),(page.url,page.evaluate('document.documentElement.scrollWidth'))
def link(page,href):return page.locator('a[href="'+href+'"]').first
def y(page):return page.evaluate('window.scrollY')
def exercise(page,slug,title,m,question,nextq,answer):
    # normal entry via search and card.
    page.goto(base)
    page.locator('#query').fill(title)
    page.get_by_role('link',name=title+' · 进入课程',exact=True).click()
    page.wait_for_url('**/courses/'+slug+'/index.html#overview')
    width(page);shot(page,slug+'-'+str(page.viewport_size['width'])+'-portal')
    assert page.locator('.sf-resource').count()==6
    assert page.locator('.sf-resource[data-source-category="slides"] .sf-status').inner_text() in ('待补','部分覆盖','待整理')
    page.locator('.sf-primary').first.click()
    page.wait_for_url('**/guide.html#m01')
    width(page)
    # Choose target concept, read worked example, then exercise for that module.
    page.goto(base+'courses/'+slug+'/guide.html#example-m01')
    wait(page)
    assert page.locator('#example-m01').evaluate('(el)=>el.open')
    page.locator('#m01 .sf-module-actions a[href="#m02"]').click();wait(page)
    assert page.url.endswith('#m02')
    page.locator('.sf-brand').click()
    assert page.locator('#sf-resume').get_attribute('href').endswith('#m02')
    page.locator('#sf-resume').click();wait(page)
    assert page.url.endswith('#m02')
    page.goto(base+'courses/'+slug+'/guide.html#'+m)
    module=page.locator('#'+m)
    module.locator('summary').first.click()
    assert module.locator('details').first.evaluate('(el)=>el.open')
    shot(page,slug+'-'+str(page.viewport_size['width'])+'-example')
    module.get_by_role('link',name='练本节',exact=False).click()
    page.wait_for_url('**/practice.html?module='+m+'#*')
    assert page.locator('.sf-question:visible').count()>=1
    q=page.locator('#'+question);q.scroll_into_view_if_needed()
    assert q.is_visible()
    assert not q.locator('.sf-answer').evaluate('(el)=>el.open')
    q.locator('textarea').fill(answer)
    q.locator('[data-sf-help]').click();wait(page)
    loc=page.locator('#sf-help')
    assert loc.is_visible() and loc.locator('.sf-help-body h3').inner_text()==module_title[slug][m]
    width(page);shot(page,slug+'-'+str(page.viewport_size['width'])+'-helper')
    loc.locator('.sf-close').click();wait(page)
    assert not loc.is_visible()
    assert q.locator('textarea').input_value()==answer
    q.locator('[data-sf-answer]').click()
    assert q.locator('.sf-answer').evaluate('(el)=>el.open')
    q.locator('[data-sf-review]').click()
    q.locator('input[data-check]').check()
    q.locator('[data-sf-help]').click();wait(page)
    before=y(page)
    loc.locator('.sf-outlink').click()
    page.wait_for_url('**/guide.html?sfticket=*#'+m)
    assert page.locator('.sf-return a').is_visible()
    page.locator('.sf-return a').click()
    page.wait_for_url('**/practice.html?module='+m+'#'+question);wait(page)
    assert abs(y(page)-before)<=6,(before,y(page))
    q=page.locator('#'+question)
    assert q.locator('textarea').input_value()==answer and q.locator('input[data-check]').is_checked() and q.locator('.sf-answer').evaluate('(el)=>el.open')
    shot(page,slug+'-'+str(page.viewport_size['width'])+'-return')
    q.locator('[data-sf-next]').click();wait(page)
    assert page.url.endswith('#'+nextq),page.url
    page.reload();wait(page)
    assert page.url.endswith('#'+nextq)
    page.locator('.sf-brand').click()
    assert page.locator('#sf-resume').is_visible()
    page.locator('#sf-resume').click();wait(page)
    assert page.url.endswith('#'+nextq)
    # Review path only includes explicitly marked question.
    page.goto(base+'courses/'+slug+'/practice.html?mode=review')
    assert page.locator('.sf-question:visible').count()==1
    assert page.locator('#'+question).is_visible()
    # Historical bank has source-linked adapted questions.
    if history_count[slug]:
        page.goto(base+'courses/'+slug+'/practice.html?mode=history')
        assert page.locator('.sf-question:visible').count()==history_count[slug]
    else:
        page.goto(base+'courses/'+slug+'/practice.html')
        assert page.locator('#sf-mode option[value="history"]').count()==0
    # Direct 30 minute action from shelf; return from exact knowledge detour.
    page.goto(base+'?q='+title)
    page.get_by_role('link',name=title+' · 30 分钟急救',exact=True).click()
    page.wait_for_url('**/guide.html#rush');wait(page)
    stage=page.locator('#rush')
    stage.locator('a').first.click()
    page.wait_for_url('**/guide.html?sfticket=*#*')
    page.locator('.sf-return a').click()
    page.wait_for_url('**/guide.html#rush');wait(page)
    assert stage.is_visible()
    # Missing category and template downloads do not claim upload.
    page.goto(base+'courses/'+slug+'/index.html#resources')
    wait(page);shot(page,slug+'-'+str(page.viewport_size['width'])+'-categories')
    page.locator('[data-sf-contribute="slides"]').click()
    assert page.locator('#contribute').evaluate('(el)=>el.open')
    assert '教师 PPT' in page.locator('#sf-contrib').input_value()
    assert '未提交' in page.locator('#sf-contrib-feedback').inner_text()
    with page.expect_download() as dl:page.locator('#sf-download').click()
    assert dl.value.suggested_filename.endswith('.txt')
    assert '未提交' in page.locator('#sf-contrib-feedback').inner_text()
    page.locator('#sf-correction').click()
    assert '勘误（注明章节/题号）' in page.locator('#sf-contrib').input_value() and '未提交' in page.locator('#sf-contrib-feedback').inner_text()
    width(page);shot(page,slug+'-'+str(page.viewport_size['width'])+'-resources')
    # Source label remains internal; back follows originating context.
    source=page.locator('.sf-resource:has(a[href^="guide.html#src-"])').first
    source.locator('summary').click()
    source.locator('a').first.click()
    page.wait_for_url('**/guide.html?sfticket=*#src-*');wait(page)
    assert page.locator('.sf-return a').is_visible()
    page.locator('.sf-return a').click();page.wait_for_url('**/index.html#resources')
    # Existing bookmarks and search endpoints.
    search_name=first_source[slug]
    page.goto(base+'courses/'+slug+'/guide.html?resource='+search_name+'#resources')
    wait(page)
    assert page.locator('#resource-search').input_value()==search_name
    assert page.locator('[data-resource]:visible').count()>=1
    assert page.locator('[data-resource]:visible a').first.get_attribute('href').startswith('#src-')
    # The legacy library.js checkmark key and q-number order are unchanged.
    page.goto(base+'courses/'+slug+'/practice.html#check-1')
    page.evaluate("(k)=>localStorage.setItem(k,JSON.stringify([true]))",legacy_key[slug])
    page.reload()
    assert page.locator('#check-1').is_checked()
    assert not page.locator('#check-2').is_checked()
    for name,hashid in [('guide.html','m01'),('guide.html','rush'),('guide.html','resources'),('guide.html','ten_hour'),('practice.html','check-1')]:
        page.goto(base+'courses/'+slug+'/'+name+'#'+hashid)
        assert page.locator('#'+hashid).count()==1
    page.goto(base+'courses/'+slug+'/index.html#overview');wait(page)
    assert page.locator('.mc-door').count()==9
    page.locator('.mc-door').first.click();page.wait_for_url('**/guide.html#foundation');wait(page)
    assert page.locator('.mc-primer-grid article').count()>=3
    width(page);shot(page,slug+'-'+str(page.viewport_size['width'])+'-primer')
    page.goto(base+'courses/'+slug+'/'+labpath[slug]);wait(page)
    width(page)
    if slug=='digital-circuits':
        page.locator('#overlap').click();page.locator('[data-m="0"]').click();page.locator('[data-m="1"]').click();page.locator('#check').click()
        page.locator('#d').click();page.locator('#cp').click();page.locator('[data-v="399"]').click();page.locator('#vplus').click()
        assert 'Q = 1' in page.locator('#values').inner_text()
        watched=['#coverage','#values','#voltage']
    elif slug=='analog-electronics':
        page.locator('[data-d="4"]').click();page.locator('[data-q="35"]').click();page.locator('[data-f="10"]').click()
        watched=['#dout','#qout','#fout']
    elif slug=='circuit-analysis':
        page.locator('[data-load="6"]').click();page.locator('#pol').click();page.locator('[data-mode="down"]').click();page.locator('[data-t="1"]').click()
        watched=['#meter','#rcv','#rci']
    elif slug=='probability':
        page.locator('[data-b="2"]').click();page.locator('[data-a="2"]').click();page.locator('[data-n="16"]').click()
        watched=['#bmsg','#amsg','#nmsg']
    else:
        page.locator('[data-pair]').last.click();page.locator('#next').click();page.locator('#next').click()
        page.locator('#mode').select_option('1');page.locator('#advance').click();page.locator('#advance').click()
        watched=['#aluout','#pending','#pipeout']
    snapshot={i:page.locator(i).inner_text() for i in watched}
    assert all(snapshot.values())
    shot(page,slug+'-'+str(page.viewport_size['width'])+'-lab')
    ll=page.locator('main a[href*="guide.html#m"]').first
    if ll.count()==0: ll=page.locator('a[href*="guide.html#m"]').first
    ll.click();page.wait_for_url('**/guide.html?sfticket=*#m*')
    assert page.locator('.sf-return a').is_visible();page.locator('.sf-return a').click();page.wait_for_url('**/'+labpath[slug]);wait(page)
    assert {i:page.locator(i).inner_text() for i in watched}==snapshot,(slug,snapshot)
    page.reload();wait(page)
    assert {i:page.locator(i).inner_text() for i in watched}==snapshot,(slug,'reload')
    width(page)
module_title={};history_count={};first_source={};legacy_key={}
slugs=['digital-circuits','analog-electronics','circuit-analysis','probability','computer-organization']; labpath={}; cases=[]
for slug in slugs:
 s=json.loads((ROOT/'courses'/slug/'study.json').read_text());c=json.loads((ROOT/'data'/'course-flow.json').read_text())[slug]
 module_title[slug]={m['id']:m['title'] for m in s['modules']}
 first_source[slug]=json.loads((ROOT/'data'/'course-materials'/(slug+'.json')).read_text())['records'][0]['name']
 legacy_key[slug]='study-shelf:'+slug+':practice'+(':'+s['practice_revision'] if s.get('practice_revision') else '')
 labpath[slug]=s['local_tools'][0]['href']; qq=[q for q in s['questions'] if q['module_id']=='m03']; cases.append((slug,c['title'],'m03',qq[0]['id'],qq[1]['id'],'先核对条件'))
 history_count[slug]=sum(q['origin']=='adapted' and bool(set(q['source_ids'])&set(c['resources']['exams']['ids'])) for q in s['questions'])
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    for w,h in [(1440,900),(390,844),(320,650)]:
        for slug,title,m,question,nextq,answer in cases:
            context=browser.new_context(viewport={'width':w,'height':h},accept_downloads=True)
            page=context.new_page();errors=[]
            page.on('pageerror',lambda err:errors.append(str(err)))
            page.set_default_timeout(6000)
            exercise(page,slug,title,m,question,nextq,answer)
            assert not errors,errors
            print(w,slug,'PASS',flush=True)
            context.close()
    browser.close()
server.shutdown()
