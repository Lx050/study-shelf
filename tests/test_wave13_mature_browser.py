"""Exercise actual unified-shell actions, draft and laboratory round trips on three screens."""
from pathlib import Path
import argparse,functools,http.server,threading,json,asyncio
from playwright.async_api import async_playwright
from urllib.parse import quote
parser=argparse.ArgumentParser();parser.add_argument('--chromium',default='/usr/bin/chromium');parser.add_argument('--screens',type=Path);args=parser.parse_args()
if args.screens:args.screens.mkdir(parents=True,exist_ok=True)
ROOT=Path(__file__).resolve().parents[1]
subjects=['advanced-operating-systems','computer-basics','graduation-thesis','microcomputer-interface','web-development']
class H(http.server.SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=ROOT));threading.Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}/'
async def run():
 async with async_playwright() as pw:
  browser=await pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-dev-shm-usage']);sem=asyncio.Semaphore(3);results=[]
  async def one(slug,w,h):
   async with sem:
    ctx=await browser.new_context(viewport={'width':w,'height':h});p=await ctx.new_page();p.set_default_timeout(6500);errs=[];p.on('pageerror',lambda e:errs.append(str(e)))
    title=json.loads((ROOT/'data/course-flow.json').read_text())[slug]['title']
    s=json.loads((ROOT/'courses'/slug/'study.json').read_text());q0=s['questions'][0];m=s['modules'][0];brand=p.locator('.ss-brand');tabs=p.locator('.ss-primary-links a');root=base+'courses/'+slug+'/';site=p.locator('.ss-tools>a')
    async def checkbar():
     assert await p.locator('#shelf-course-bar:visible').count()==1 and not await p.locator('.sf-nav:visible').count()
     assert await p.locator('.ss-tools>*').all_text_contents()==['复习书架','搜索','目录'];assert await tabs.all_text_contents()==['课程首页','入门','讲义','练习','30 分钟急救'];assert await p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
    async def shot(tag):
     if args.screens:await p.screenshot(path=str(args.screens/f'{slug}-{w}-{tag}.png'),animations='disabled')
    try:
     await p.goto(base);await p.locator('#query').fill(title);await p.get_by_role('link',name=title+' · 进入课程',exact=True).click();await p.wait_for_url(root+'index.html#overview');await checkbar();await shot('home')
     assert await p.locator('.mc-door').count()==9 and await p.locator('.sf-resource').count()==6 and not await p.locator('.mc-path:visible').count()
     await site.click();assert '/courses/' not in p.url;await p.go_back();await brand.wait_for()
     await p.locator('#ss-hero-actions a').first.click();await p.wait_for_url('**/guide.html#m01');await tabs.nth(1).click();await p.wait_for_url('**/guide.html#foundation');await checkbar();assert await p.locator('.mc-primer-grid article').count()==3
     await brand.click();await p.locator('#ss-hero-actions a').last.click();await p.wait_for_url('**/guide.html#rush');await p.locator('#rush a').first.click();await p.locator('.sf-return a').click();await p.wait_for_url('**/guide.html#rush')
     await brand.click();await p.locator('#ss-learning-path a').nth(1).click();await p.wait_for_url('**/guide.html#framework');await brand.click()
     await p.locator('a.mc-door[href="guide.html#formulas"]').click();await p.wait_for_url('**/guide.html#formulas');assert await p.locator('#formulas').is_visible()
     await p.goto(root+'practice.html?findq='+s['questions'][2]['id']);await p.wait_for_url('**/practice.html?findq=*#'+s['questions'][2]['id'])
     await p.goto(root+'practice.html#find-'+s['questions'][3]['id']);await p.wait_for_url('**/practice.html#'+s['questions'][3]['id'])
     await brand.click();await p.locator('#ss-learning-path a').nth(2).click();await p.wait_for_url('**/practice.html');await checkbar()
     await p.get_by_role('button',name='搜索本课程').click();inp=p.locator('#ss-panel input');await inp.fill(q0['prompt'][:12]);qs=p.locator('#ss-panel a[href*="practice.html#'+q0['id']+'"], #ss-panel a[href="#'+q0['id']+'"]');await qs.first.click();await p.wait_for_url('**/practice.html#'+q0['id'])
     q=p.locator('#'+q0['id']);await q.locator('textarea').fill('保留我的计算');await q.locator('[data-sf-answer]').click();await q.locator('[data-sf-help]').click();origin_y=await p.evaluate('scrollY');await p.locator('#sf-help .sf-outlink').click();await p.locator('.sf-return a').click();await p.wait_for_timeout(220);assert abs(await p.evaluate('scrollY')-origin_y)<90,(origin_y,await p.evaluate('scrollY'));assert await q.locator('textarea').input_value()=='保留我的计算';assert await q.locator('.sf-answer').evaluate('el=>el.open');await shot('return');await q.locator('[data-sf-next]').click();assert p.url.endswith('#'+s['questions'][1]['id'])
     await p.get_by_role('button',name='打开课程目录').click();await p.locator('#ss-panel').get_by_role('link',name='互动实验',exact=False).first.click();await p.wait_for_url(root+'lab.html');await checkbar()
     spec=json.loads((ROOT/'tests/wave13-labspec.json').read_text())['labs'][slug]
     for case in range(3):
      await p.locator('[data-case]').nth(case).click()
      assert spec['presetReadings'][case] in await p.locator('#lab-readings').inner_text()
      await p.locator('[data-answer]').nth((case+1)%3).click();assert '再想一步' in await p.locator('#lab-answer').inner_text()
      await p.locator('[data-answer]').nth(case).click();assert '判断正确' in await p.locator('#lab-answer').inner_text()
     for action in spec['setup']+([{'readingsContain':v} for v in spec['expectedReadings']])+[{'click':spec['correctAnswer']},{'feedback':'判断正确'}]+spec['further']:
      if 'click' in action:await p.locator(action['click']).click()
      elif 'select' in action:await p.locator(action['select']).select_option(action['value'])
      elif 'feedback' in action:assert action['feedback'] in await p.locator('#lab-answer').inner_text()
      else:assert action['readingsContain'] in await p.locator('#lab-readings').inner_text(), action
     await p.locator('[data-case]').nth(2).click();await p.locator('[data-answer]').nth(2).click()
     ids=['#lab-readings','#lab-answer']
     before=[await p.locator(k).text_content() for k in ids];await shot('lab');await p.locator('main a[href^="guide.html#m"]').first.click();await p.locator('.sf-return a').click();await p.wait_for_url('**/lab.html');await p.wait_for_timeout(210);assert before==[await p.locator(k).text_content() for k in ids];await p.reload();await p.wait_for_timeout(150);assert before==[await p.locator(k).text_content() for k in ids]
     assert await p.locator('fieldset button[aria-pressed=true]').all_text_contents()==[await p.locator('fieldset button').nth(2).text_content()];assert not errs,errs;print(slug,w,'PASS',flush=True)
    except Exception as e:
     import traceback;traceback.print_exc();results.append((slug,w,p.url,repr(e)));print(results[-1],flush=True)
    finally:await ctx.close()
  await asyncio.gather(*(one(slug,w,h) for w,h in [(320,650),(390,844),(1440,900)] for slug in subjects));await browser.close();assert not results,results
asyncio.run(run())
