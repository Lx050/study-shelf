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


def exercise_lab(page,slug):
    """Check the teaching result, not just whether an HTML page opened."""
    hit=lambda css: page.locator(css).click()
    read=lambda css: page.locator(css).inner_text()
    if slug=='uml':
        page.select_option('#owner1','0'); assert '结构：不通过' in read('#snap')
        hit('[data-ev="确认"]'); hit('[data-ev="到场"]'); assert '守卫为假' in read('#state')
        page.select_option('#mode','atomic'); hit('#next'); hit('#next')
        assert '只有一次成功' in read('#race') and page.locator('#next').is_disabled()
    elif slug=='computer-architecture':
        hit('#run'); assert '命中 2 次' in read('#msg')
        hit('#compare'); assert '命中 3 次' in read('#msg')
        assert '都占用X' in read('#trace')
        page.fill('#starts','0,2,5'); hit('#check'); assert '可行' in read('#trace')
    elif slug=='project-management':
        hit('#weight [data-v="0.5"]'); assert '两者同分' in read('#s-out')
        hit('#gate'); assert '选B' in read('#s-out')
        hit('#qty [data-v="24"]'); assert '两者等价' in read('#q-out')
        hit('#chance [data-v=".15"]'); assert '期望成本相同' in read('#r-out')
    elif slug=='mathematical-methods-physics':
        page.select_option('#model','heat'); page.select_option('#bc','dd')
        page.select_option('#mode','first'); hit('#t1'); assert '第一 0.5' in read('#value')
        page.select_option('#model','wave'); hit('#t2'); assert '第一 -1' in read('#value')
    elif slug=='optics':
        hit('#reset'); hit('#third'); assert '相对中心光强 0.000' in read('#values')
        hit('#one'); assert page.locator('#third').is_disabled() and '只开一条' in read('#values')
        page.fill('#guess','600'); hit('#grade'); assert '正确。' in read('#feedback')
    elif slug=='it-project-management':
        hit('[data-x="4"]'); assert '两条均是' in read('#pathOut')
        hit('[data-e="even"]'); assert 'SV=EV−PV=0元' in read('#evOut')
        hit('[data-r="few"]'); assert '样本不足' in read('#goOut')
    elif slug=='crowds-and-networks':
        hit('#reset'); hit('#step'); assert '新灯 A、B。' in read('#status')
        page.select_option('#tie','no'); hit('#step')
        assert '新灯 A。' in read('#status') and page.locator('#step').is_disabled()
    elif slug=='mineralogy':
        page.locator('#samples button').nth(5).click()
        for i in (1,0,2,3): page.locator('#reveal button').nth(i).click()
        assert page.locator('#candidates>.tag').count()==2
        page.select_option('#choice','5'); hit('#judge'); assert '完成：' in read('#feedback')
    elif slug=='heritage-environment':
        page.locator('#wb button').nth(1).click(); assert '55.6%' in read('#wetread')
        page.locator('#wb button').nth(3).click(); assert '停止换算' in read('#wetread')
        page.locator('#lx button').nth(2).click(); assert read('#lxread strong').startswith('292.5 ')
    elif slug=='modern-chinese-history':
        hit('#timelinecheck'); assert '逆序' in read('#timeout')
        for k in (1,3,2):
            page.locator('#deckitems .event').nth(k).get_by_role('button',name='上移',exact=False).click()
        hit('#timelinecheck'); assert '顺序正确' in read('#timeout')
        page.select_option('#cardpick','0'); page.locator('#choices button').nth(1).click()
        assert '判断正确' in read('#eout')
    elif slug=='computer-graphics':
        page.select_option('#height','3'); hit('#next')
        assert '当前 (1,1)' in read('#rline')
        page.select_option('#scan','2'); assert '填入列号：0、1、6、7' in read('#rfill')
        page.select_option('#handle','8'); assert '=(2.5,4)' in read('#rcurve')
    elif slug=='digital-image-processing':
        for operation,result in [('corr','60'),('conv','-60'),('sobel','240')]:
            page.select_option('#op',operation); assert read('#outgrid .sel')==result
        page.select_option('#preset','dot'); page.select_option('#op','median')
        assert read('#outgrid .sel')=='40'
    elif slug=='experimental-data-analysis':
        assert 'uA=s/√n=0.5774' in read('#repeatOut')
        hit('#equal'); assert 's=0.0000' in read('#repeatOut') and 'uc=0.0289' in read('#repeatOut')
        page.select_option('#resolution','1'); assert 'uc=0.2887' in read('#repeatOut')
        assert 'R²=0.9231' in read('#fitOut')
    elif slug=='mathematical-analysis':
        assert 'N=21' in read('#reading').replace(' ','')
        hit('[data-action=p0]'); assert '小于边界，合格' in read('#reading')
        hit('[data-mode=routes]'); hit('[data-action=k5]'); assert 'n=5 时' in read('#reading')
        hit('[data-mode=tail]'); hit('[data-action=n4]'); hit('[data-action=m2]')
        assert 'n=4，m=8' in read('#reading')
    elif slug=='software-testing':
        hit('#rep'); assert 'A 通过 3/3，B 通过 3/3' in read('#suite-out')
        hit('#bounds'); assert 'A 通过 5/6，B 通过 6/6' in read('#suite-out')
        hit('#book'); hit('#pick'); assert '已领 1 次' in read('#state-out')
    elif slug=='compiler-principles':
        for expression, result in [('2+3*4','14'),('(2+3)*4','20')]:
            hit(f'[data-demo="{expression}"]'); hit('#end'); assert result in read('#result')
        hit('[data-demo="2+*4"]'); hit('#end'); assert '3' in read('#status')
    elif slug=='java':
        page.locator('#den').fill('0'); hit('#calc')
        assert 'ArithmeticException' in read('#math') and 'Infinity' in read('#math')
        page.locator('#den').fill('2'); hit('#calc'); assert 'ArithmeticException' not in read('#math')
    elif slug=='human-computer-interaction':
        assert '280.0' in read('#modelOut'); hit('#small'); assert '380.0' in read('#modelOut')
        page.select_option('#case','lostYes'); hit('#submit'); page.locator('#resolve').wait_for()
        assert '结果未知' in read('#state'); hit('#resolve'); assert '5月18日' in read('#state')
    elif slug=='immovable-heritage-conservation':
        assert '各期可见区' in read('#grData'); hit('#common')
        assert '共同可见区' in read('#grData') and page.locator('#common').get_attribute('aria-pressed')=='true'
    elif slug=='economics-principles':
        hit('#reset'); hit('#ap'); hit('#ap'); hit('#bp'); hit('#bp')
        assert '累计 17 元' in read('#pr') and page.locator('#ap').is_disabled()
        hit('#t1'); assert page.locator('#tr').is_visible()
    elif slug=='cpp':
        hit('#next'); hit('#next')
        assert read('#orig')=='3' and read('#param')=='5'
        hit('[data-ref="1"]'); hit('#next'); hit('#next')
        assert read('#orig')=='5' and read('#param')=='5'
        hit('#next'); assert read('#orig')=='5' and read('#param')=='—'
    elif slug=='electrical-electronic-engineering':
        hit('[data-turns="60"]'); hit('[data-load="16"]')
        assert all(x in read('#xf-read') for x in ('6.00 V', '0.375 A', '2.25 W'))
        hit('[data-pulse="48"]')
        assert '720 r/min' in read('#tach-read') and '52.0%' in read('#tach-read') and '仍为 1440' in read('#tach-why')
        for a,expect in [('start',1),('release',1),('stop',0)]:
            hit(f'[data-action="{a}"]'); assert f'Q={expect}' in read('#relay-read')
    elif slug=='information-theory':
        hit('#ps [data-v=".125"]'); assert '3 bit' in read('#er') and '0.5436' in read('#er')
        for v,n in [('1',1),('.5',0)]:
            hit(f'#es [data-v="{v}"]'); assert f'C = {n} bit' in read('#cr')
        hit('#enc [data-code="110"]')
        for _ in range(3): hit('#read')
        assert '已译：雨' in read('#tree')
    elif slug=='database-systems':
        page.select_option('#join','LEFT'); assert '5 行' in read('#stats')
        page.select_option('#stage','group')
        for v,n in [('bid',0),('star',1)]:
            page.select_option('#count',v); assert f'舟的计数 = {n}' in read('#stats')
        page.select_option('#filter','WHERE'); assert '2 行' in read('#stats')
        hit('#start'); hit('#credit'); hit('#rollback'); assert (read('#a'),read('#b'))==('3','1')
        hit('#start'); hit('#credit'); hit('#commit'); assert (read('#a'),read('#b'))==('2','2')
    elif slug=='mao-gai':
        hit('[data-pair="2007,2012"]'); assert '写入党章' in read('#output')
        hit('#boundary'); assert '行动指南' in read('#output')
        hit('[data-pair="1978,1992"]'); assert '市场经济体制' in read('#output')
    elif slug=='archaeology':
        hit('[data-stage="2"]'); assert '第2步' in read('#stage')
        hit('[data-answer="depth"]'); assert '单靠深度' in read('#feedback1')
        hit('[data-answer="cut"]'); assert read('#feedback1').startswith('正确')
        hit('[data-sample="bean"]'); assert '校正结果仍是范围' in read('#feedback2')
        hit('[data-sample="wood"]'); assert '显著早于' in read('#feedback2')
    elif slug=='advanced-algebra':
        for preset,answer in [('2,4','唯一解：交点 (2, 1)'),('1,4','无解'),('1,3','无穷多解')]:
            hit(f'[data-preset="{preset}"]'); hit('#nextA'); hit('#nextA'); assert answer in read('#Astatus')
        hit('#switchB'); page.select_option('#a','2')
        for _ in range(4):hit('#nextB')
        assert '余数为 8' in read('#Bstatus')
    elif slug=='biochemistry':
        hit('[data-s="2"]')
        for mode,expect in [('base',('30','60','2 mM')),('comp',('15','60','6 mM')),('double',('60','120','2 mM'))]:
            hit(f'[data-mode="{mode}"]'); assert (read('#vel'),read('#vmax'),read('#km'))==expect
    elif slug=='artificial-intelligence':
        for alg,answer in [('bfs','2 段，9 分钟'),('ucs','3 段，6 分钟'),('astar','3 段，6 分钟')]:
            hit('#'+alg)
            for _ in range(12):
                if page.locator('#next').is_disabled():break
                hit('#next')
            assert answer in read('#answer'),(alg,read('#answer'))
        page.locator('#zero').check()
        assert '从门厅开始' in read('#answer')
    elif slug=='public-administration':
        hit('#even'); assert (read('#total'),read('#min'),read('#gap'))==('42 人','50%','0 个百分点')
        hit('#east');hit('#east');hit('#east')
        assert (read('#total'),read('#min'))==('60 人','0%')
    elif slug=='economics':
        hit('#machine'); assert 'GDP +0 万元' in read('#gdp strong')
        hit('#tax'); hit('#b75'); assert '均衡产出 +30 万元' in read('#multiplier strong')
        hit('#energy'); assert '产出 50 亿元，物价指数 110' in read('#equilibrium strong')
    elif slug=='marxism':
        hit('[data-preset="long"]'); assert '150%' in read('#ratio') and '剩余 6 小时' in read('#slabel')
        hit('[data-preset="short"]'); assert '166.7%' in read('#ratio')
        hit('[data-preset="base"]'); assert '100%' in read('#ratio')
    elif slug=='circuit-analysis':
        hit('[data-load="6"]'); assert read('#meter')=='6 V'
        hit('#pol'); assert read('#meter')=='-6 V'
        hit('[data-t="1"]'); assert '7.06 V' in read('#rcv')
    elif slug=='calculus':
        hit('#hs [data-val="0.5"]'); assert '2.5' in read('#sread')
        hit('#side [data-val="R"]'); hit('#ns [data-val="2"]'); assert '5/8' in read('#rread')
        hit('#orient [data-val="H"]'); hit('#val [data-val="1.5"]'); assert '长度 0.5' in read('#tread')
    elif slug=='digital-circuits':
        hit('[data-v="199"]'); assert '011' in read('#voltage')
        hit('#vplus'); assert '2.00 V' in read('#voltage') and '100' in read('#voltage')
        hit('#cr'); hit('#d'); assert 'Q = 0' in read('#values')
        hit('#cp'); assert 'Q = 1' in read('#values')
    elif slug=='communication-principles':
        hit('#sampling [data-v="16"]'); assert '两列立即分开' in read('#sread')
        hit('#pulse [data-v="-0.5"]'); assert '总和恰在零门限' in read('#pread')
        hit('#receiver [data-v="0.1"]'); assert '判负号' in read('#rread')
        hit('#receiver [data-v="1.4"]'); assert '判正号' in read('#rread')
    elif slug=='moral-cultivation':
        hit('#case-0'); hit('#answer-1'); assert '判断成立' in read('#verdict') and '居民' in read('#detail')
        hit('#case-1'); hit('#answer-0'); assert '再看证据' in read('#verdict')
        hit('#answer-2'); assert '判断成立' in read('#verdict')
        hit('#case-2'); hit('#answer-0'); assert '判断成立' in read('#verdict')
        hit('#retry'); assert '尚未作答' in read('#verdict')
    elif slug=='microcontrollers':
        assert read('#reg')=='FF FC'
        hit('#tick'); assert read('#reg')=='FF FD'
        hit('#overflow'); assert read('#reg')=='00 00' and all(x in read('#tstat') for x in ('累计 4 拍','TF0=1'))
        hit('#replay'); assert all(x in read('#kstat') for x in ('样本 10','计数 2'))
        page.fill('#ubyte','A5'); hit('#frame')
        assert ''.join(page.locator('#framebits b').all_text_contents())=='0101001011'
        assert '1.042 ms' in read('#ustat')
    elif slug=='operating-systems':
        hit('#fcfs'); hit('#finish'); assert '3.00 ms' in read('#mean')
        hit('#sjf'); hit('#finish'); assert '2.67 ms' in read('#mean')
        hit('#rr'); hit('#next'); assert 'P1 0–2' in read('#trace')
        hit('#finish'); assert '2.00 ms' in read('#mean')
    elif slug=='computer-organization':
        hit('[data-pair="5,4"]'); assert '1001' in read('#aluout') and '有符号溢出）= 1' in read('#aluout')
        hit('#load'); hit('#next'); assert '未命中' in read('#cacheout')
        hit('#next'); assert '命中：有效' in read('#cacheout')
        hit('#again'); hit('#advance'); assert '第 1 拍末' in read('#pipeout')


def main():
    from playwright.sync_api import sync_playwright
    root=Path(__file__).resolve().parents[1]
    class H(SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    h=ThreadingHTTPServer(('127.0.0.1',0),partial(H,directory=str(root)))
    Thread(target=h.serve_forever,daemon=True).start()
    url='http://127.0.0.1:%d'%h.server_port
    private=[]
    # Discover enhanced readers from their public inputs, not from a manually kept list.
    # Older standalone readers have their own distinct navigation.
    manifest=json.loads((root/'data/library-manifest.json').read_text())
    wanted={}
    for course in manifest['courses']:
        path=root/'courses'/course['slug']/'study.json'
        if not path.is_file():
            continue
        study=json.loads(path.read_text())
        if study.get('local_tools') and study.get('legacy_anchors'):
            wanted[course['slug']]=course['title']
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--slug',action='append',choices=wanted)
    cli.add_argument('--base-url',help='Optional deployed shelf URL to test instead of localhost.')
    cli.add_argument('--chromium',help='Existing Chromium binary; otherwise use Playwright’s installed Chromium.')
    args=cli.parse_args()
    if args.base_url:url=args.base_url.rstrip('/')
    if args.slug:wanted={s:wanted[s] for s in args.slug}
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=args.chromium,args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage'],headless=True)
        page=b.new_page(viewport={'width':1366,'height':900})
        page.set_default_timeout(9000)
        errors=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        page.on('request',lambda req:private.append(req.url) if req.url.startswith('http') and not req.url.startswith(url+'/') and req.url.rstrip('/')!=url else None)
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
                # Test a deep-link result from the real subject search shard, not only the course name.
                module=stud['modules'][0]
                page.goto(url+'/')
                page.locator('#query').fill(module['points'][0]['title'])
                match=page.locator(f'a.match[data-course="{slug}"][href$="guide.html#{module["id"]}"]')
                match.wait_for()
                match.click()
                assert page.locator(':target').get_attribute('id')==module['id'],(slug,'knowledge search jump')
                page.goto(url+'/');page.locator('#query').fill(term)
                enter=page.locator(f'a.enter[data-course="{slug}"]'); enter.wait_for()
                card=enter.locator('xpath=ancestor::*[contains(concat(" ",normalize-space(@class)," ")," card ")][1]')
                card.locator('a[href*="#rush"]').click()
                assert page.url.endswith('/guide.html#rush')
                assert page.locator('section#rush').is_visible()
                # The final shelf links arrive at a plan with real module jumps, not a file list.
                link=page.locator('#rush a[href^="#m"]').first
                link.click();mod=page.url.rsplit('#',1)[1]
                assert page.locator(f'article[id="{mod}"]').count()==1,mod
                page.locator(f'article[id="{mod}"] summary').first.click()
                assert page.locator(f'article[id="{mod}"] details[open]').count()>=1
                cite=page.locator(f'article[id="{mod}"] a[href^="#src-"]').first;cite.click()
                assert page.url.startswith(course_url+'guide.html#src-'),page.url
                assert page.locator(':target').is_visible()
                page.goto(url+'/');page.locator('#query').fill(term)
                entry=page.locator(f'a.enter[data-course="{slug}"]');entry.wait_for();entry.click()
                assert page.url==course_url+'guide.html'
                assert term in page.locator('h1').inner_text()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,slug,'guide')
                if stud.get('source_mode') != 'primary-web-original':
                    page.get_by_role('link',name='互动练习').click()
                page.locator('#local-tools a[href="%s"]'%lab).click()
                assert page.url==course_url+lab and page.locator('h1').is_visible()
                assert page.locator('button').count()>0,(slug,'no actionable lab controls')
                exercise_lab(page,slug)
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,slug,'lab')
                page.goto(course_url+'guide.html')
                if stud.get('practice_revision'):
                    # An old outline checklist used ordinal positions, unrelated to the new questions.
                    page.evaluate("s=>{localStorage.setItem('study-shelf:'+s+':practice','[true]');}",slug)
                page.get_by_role('link',name='闭卷自测',exact=True).first.click()
                assert page.url==course_url+'practice.html'
                count=len(stud['questions'])
                assert page.locator('.study-question').count()==count
                page.locator('.study-question summary').first.click()
                assert page.locator('.study-question details[open]').first.locator('p').count()>=2
                checkbox=page.locator('.study-question input[type=checkbox]').first
                if w==360 and stud.get('practice_revision'):
                    assert not checkbox.is_checked(),(slug,'old checklist carried into the new question bank')
                checkbox.set_checked(False);checkbox.check();page.reload();assert checkbox.is_checked()
                if stud.get('practice_revision'):
                    assert page.evaluate("s=>localStorage.getItem('study-shelf:'+s+':practice')",slug)=='[true]'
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
