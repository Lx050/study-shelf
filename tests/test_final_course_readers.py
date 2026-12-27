"""Exercise both final adapters using the normal shelf entry and native readers."""
import argparse, asyncio, functools, http.server, json, threading
from pathlib import Path
from playwright.async_api import async_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
ap=argparse.ArgumentParser();ap.add_argument('--chromium',required=True);ap.add_argument('--screens',type=Path);args=ap.parse_args()
if args.screens:args.screens.mkdir(parents=True,exist_ok=True)
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=ROOT))
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_port}/'
async def run():
    async with async_playwright() as pw:
        browser=await pw.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-dev-shm-usage'])
        async def route(slug,title,w,h):
            ctx=await browser.new_context(viewport={'width':w,'height':h}); p=await ctx.new_page();p.set_default_timeout(6500)
            errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
            root=base+'courses/'+slug+'/';s=json.loads((ROOT/'courses'/slug/'study.json').read_text());mao=slug=='mao-gai'
            async def shot(label):
                if args.screens:await p.screenshot(path=str(args.screens/f'{slug}-{w}-{label}.png'),animations='disabled')
            async def chrome():
                await expect(p.locator('#shelf-course-bar:visible')).to_have_count(1)
                assert await p.locator('.ss-tools>*').all_text_contents()==['复习书架','搜索','目录']
                assert await p.locator('.ss-primary-links a').all_text_contents()==['课程首页','入门','讲义','练习','30 分钟急救']
                assert await p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            async def home():
                await p.locator('.ss-brand').click();await p.wait_for_url(root+'index.html#overview')
            await p.goto(base);await p.locator('#query').fill(title);await p.get_by_role('link',name=title+' · 进入课程',exact=True).click()
            await p.wait_for_url(root+'index.html#overview');await chrome();await shot('home')
            await expect(p.locator('.mc-door')).to_have_count(9);await expect(p.locator('#chapters li')).to_have_count(8)
            await p.locator('#ss-hero-actions a').first.click();await p.wait_for_url('**/guide.html#m01');await chrome()
            await home();await p.locator('#ss-hero-actions a').last.click();await p.wait_for_url('**/guide.html#rush');await chrome()
            await home();await p.locator('#ss-learning-path a').first.click();await p.wait_for_url('**/guide.html#'+('foundation' if mao else 'm01'))
            await home();await p.locator('#ss-learning-path a').nth(1).click();await p.wait_for_url('**/guide.html#framework')
            await home();await p.locator('#ss-learning-path a').last.click();await p.wait_for_url('**/practice.html');await chrome()
            await p.get_by_role('button',name='搜索本课程').click();await p.locator('#ss-panel input').fill(s['questions'][5]['prompt'][:14]);await p.locator('#ss-panel a[href$="#q06"]').first.click()
            await p.wait_for_url('**/practice.html#q06');q=p.locator('#q06')
            if mao:
                await q.locator('textarea').fill('保留这一题的判断');await q.locator('[data-sf-answer]').click();await q.locator('[data-sf-review]').click();await q.locator('[data-sf-help]').click()
                y=await p.evaluate('scrollY');await p.locator('#sf-help .sf-outlink').click();await p.locator('.sf-return a').click()
                await expect(q.locator('textarea')).to_have_value('保留这一题的判断');await expect(q.locator('details')).to_have_attribute('open','')
                await expect(q.locator('[data-sf-review]')).to_have_attribute('aria-pressed','true');await p.wait_for_timeout(350);assert abs(y-await p.evaluate('scrollY'))<95
                await shot('return');await q.locator('[data-sf-next]').click();assert p.url.endswith('#q07')
                await home();await p.locator('a.mc-door[href*="mode=history"]').click();await expect(p.locator('.sf-question:visible')).to_have_count(3)
            else:
                await q.locator('input').check();await q.locator('details summary').click()
                a=q.locator('a[href="guide.html#m02"]');await a.scroll_into_view_if_needed();y=await p.evaluate('scrollY');await a.click()
                await p.wait_for_url('**/guide.html?sfticket=*#m02');await p.locator('.sf-return a').click();await expect(q.locator('input')).to_be_checked()
                await expect(q.locator('details')).to_have_attribute('open','');await p.wait_for_timeout(350);assert abs(y-await p.evaluate('scrollY'))<95
                await shot('return');await p.reload();await expect(q.locator('input')).to_be_checked()
                await home();await p.locator('a.mc-door[href="guide.html#resources"]').click();await expect(p.locator('.source-card')).to_have_count(10);await expect(p.locator('[data-resource]')).to_have_count(4)
                await p.locator('#resource-search').fill('不存在XYZ');await expect(p.locator('#resource-visible-count')).to_contain_text('0 / 4');await p.locator('#resource-search').fill('');await expect(p.locator('#resource-visible-count')).to_contain_text('4 / 4')
            await home();url=p.url;await p.get_by_role('button',name='打开课程目录').click();await expect(p.locator('#ss-panel')).to_be_visible();assert p.url==url
            await p.locator('#ss-panel').get_by_role('link',name='互动实验',exact=False).first.click();await p.wait_for_url('**/lab.html');await chrome()
            if mao:
                await p.locator('[data-pair="1978,1992"]').click();await p.locator('#boundary').click();await expect(p.locator('#output')).to_contain_text('不能推出');await shot('lab')
                await p.locator('main a[href="guide.html#m06"]').first.click();await p.locator('.sf-return a').click();await expect(p.locator('#left')).to_have_value('1978');await expect(p.locator('#right')).to_have_value('1992');await expect(p.locator('#boundary')).to_have_attribute('aria-expanded','true')
            else:
                await p.locator('#small').click();await expect(p.locator('#modelOut')).to_contain_text('380.0');await p.locator('#case').select_option('lostYes');await p.locator('#submit').click();await expect(p.locator('#state')).to_contain_text('结果未知');await p.locator('#resolve').click();await expect(p.locator('#state')).to_contain_text('已核实');await p.locator('#metric').select_option('final');await expect(p.locator('#stats')).to_contain_text('75%')
                await p.locator('#recovery').scroll_into_view_if_needed();await shot('lab')
                await p.locator('#recovery a[href="guide.html#m04"]').click();await p.locator('.sf-return a').click();await expect(p.locator('#state')).to_contain_text('5月18日');await expect(p.locator('#submit')).to_be_disabled();await expect(p.locator('#modelOut')).to_contain_text('380.0');await expect(p.locator('#stats')).to_contain_text('75%')
            await p.locator('.ss-tools>a').click();assert '/courses/' not in p.url
            assert not errors,errors;print(f'{slug} {w} PASS',flush=True);await ctx.close()
        for w,h in [(320,650),(390,844),(1440,900)]:
            await asyncio.gather(route('mao-gai','毛概',w,h),route('human-computer-interaction','人机交互',w,h))
        await browser.close()
asyncio.run(run());srv.shutdown()
