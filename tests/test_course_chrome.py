import pathlib, threading, functools, http.server, json, asyncio, sys, re, os
from playwright.async_api import async_playwright
from tempfile import TemporaryDirectory
run_tmp=TemporaryDirectory();root=pathlib.Path(run_tmp.name);repo=pathlib.Path(__file__).resolve().parents[1];cat=json.loads((repo/'catalog.js').read_text().split('=',1)[1].strip(' ;\n'))['courses']
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*x):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=repo));threading.Thread(target=srv.serve_forever,daemon=True).start()
base='http://127.0.0.1:%d/'%srv.server_port
async def run():
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(executable_path=os.environ.get('CHROMIUM','/tmp/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
  sem=asyncio.Semaphore(4); totals={};errors=[]
  async def check(slug,f):
   async with sem:
    p=await browser.new_page(viewport={'width':390,'height':844});p.set_default_timeout(4000)
    try:
     await p.goto(base+'courses/'+slug+'/'+f.name,wait_until='domcontentloaded')
     b=p.locator('#shelf-course-bar');await b.wait_for();assert await b.locator('.ss-tools>*').all_text_contents()==['复习书架','搜索','目录'];assert await b.locator('.ss-primary-links a').all_text_contents()==['课程首页','入门','讲义','练习','30 分钟急救']
     u=p.url;await b.get_by_role('button',name='打开课程目录').click();await p.locator('#ss-panel[open]').wait_for();assert await p.locator('#ss-panel .ssp-list a').count()>=5
     await p.keyboard.press('Escape');assert p.url==u
     await b.get_by_role('button',name='搜索本课程').click();assert await p.locator('dialog[open]').count() or await p.locator('input[type=search]:visible').count()
     await p.keyboard.press('Escape');await p.locator('#ss-panel').evaluate("(e)=> { if(e.open)e.close() }")
     assert await b.locator('.ss-primary-links a').evaluate_all("(a)=>a.every(e=>new URL(e.href).origin===location.origin)")
     assert await p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), 'Horizontal overflow'
     totals.setdefault(slug,[]).append(f.name)
    except Exception as ex:errors.append([slug,f.name,str(ex)[:420]])
    finally:await p.close()
  jobs=[check(c['id'],f) for c in cat for f in (repo/'courses'/c['id']).glob('*.html') if 'assets/course-chrome.js' in f.read_text()]
  await asyncio.gather(*jobs);print('pages',sum(map(len,totals.values())),len(totals),'errors',errors,flush=True);(root/'verification.json').write_text(json.dumps({'pages':totals,'errors':errors},ensure_ascii=False))
  # Real navigation via standard actions and old route/return tickets, at three widths.
  for w in [320,390,1440]:
   for slug in ['communication-principles','sensors','dsp','linear-algebra']:
    c=next(c for c in cat if c['id']==slug); p=await browser.new_page(viewport={'width':w,'height':800});p.set_default_timeout(5000)
    try:
     u=base+'courses/'+slug+'/'+c['overview']
     for selector in ['#ss-hero-actions a:first-child','#ss-hero-actions a:last-child','#ss-learning-path a:nth-child(3)']:
      await p.goto(u);await p.locator(selector).click();await p.wait_for_timeout(120);assert p.url!=u;await p.locator('#shelf-course-bar').wait_for(state='visible')
      await p.locator('.ss-brand').click();await p.locator('#ss-hero-actions a:visible').first.wait_for()
     await p.locator('.ss-tools>a').click();assert not '/courses/' in p.url
     print('roundtrips',w,slug,flush=True)
    finally:await p.close()
   p=await browser.new_page(viewport={'width':w,'height':800})
   await p.goto(base+'courses/linear-algebra/practice.html#q01');q=p.locator('.sf-question').first;await q.locator('textarea').fill('保留：甲乙');await q.locator('[data-sf-help]').click();await p.locator('#sf-help .sf-outlink').click();await p.locator('.sf-return a').click();await p.wait_for_timeout(200);assert await p.locator('.sf-question').first.locator('textarea').input_value()=='保留：甲乙';await p.close();print('original-question',w,flush=True)
  await browser.close()
  if errors:sys.exit(1)
asyncio.run(run())
