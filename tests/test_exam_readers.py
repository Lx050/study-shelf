"""Chromium smoke test for both electronics course readers, including phone layouts."""
from argparse import ArgumentParser
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
import json

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
COURSES = {'communication-principles': 54, 'automatic-control': 44}


class Site(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def run(page, base, width):
    errors = []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.set_default_timeout(4000)
    page.set_viewport_size({'width': width, 'height': 844})

    def fit():
        overflow = page.evaluate('document.documentElement.scrollWidth - innerWidth')
        assert overflow <= 2, (page.url, width, overflow)
        assert not errors, errors

    def view(key):
        page.locator('main#' + key + ':visible').wait_for()
        assert page.locator('main:visible').count() == 1, (page.url, page.locator('main:visible').evaluate_all('els=>els.map(e=>e.id)'), errors)
        fit()

    def click(selector):
        page.locator(selector).first.click()

    for slug, total in COURSES.items():
        data = json.loads((ROOT/'courses'/slug/'review.json').read_text(encoding='utf-8'))
        page.goto(base)
        page.fill('#query', data['title'])
        link = f'a.enter[href*="{slug}"]'
        page.locator(link).first.wait_for()
        click(link)
        view('overview')
        classroom = slug == 'automatic-control'
        assert page.locator('.door:visible').count() == (13 if classroom else 14)
        assert page.locator('#tasks .row').count() == len(data['lessons']) == (64 if classroom else 47)
        click('#ss-hero-actions a[data-ss-hero="learn"]')
        view('start')
        click('#start a[href="#q1"]')
        view('q1')
        click('#shelf-course-bar .ss-brand')
        view('overview')
        click('#overview a[href="#past"]')
        view('past')
        target = page.locator('#past .jump').last
        q = target.get_attribute('href')[1:]
        target.evaluate("el => el.scrollIntoView({block:'center'})")
        at = page.evaluate('scrollY')
        target.click()
        view(q)
        click('main:visible .scratch summary')
        page.locator('main:visible textarea').fill('本机草稿' + slug)
        click('main:visible .proof summary')
        click('main:visible .return')
        view('past')
        assert abs(page.evaluate('scrollY') - at) <= 3, (slug, at, page.evaluate('scrollY'))
        target.click()
        view(q)
        page.reload()
        view(q)
        assert page.locator('#'+q+' textarea').input_value() == '本机草稿' + slug
        def go(key):
            page.evaluate('(k)=>{location.hash=k}',key)
            view(key)

        if classroom:
            go('class')
            click('#class a[href="#chapter-5"]')
            view('chapter-5')
            click('#chapter-5 .row[href="#q53"]')
            view('q53')
            click('main:visible .return')
            view('chapter-5')
            for name in ['plan', 'sources', 'audit'] + ['chapter-'+str(n) for n in range(1,7)]:
                go(name)
            go('homework')
            assert page.locator('#homework .row:visible').count() == 43
            page.fill('#hwfind','4-3（3）')
            assert page.locator('#homework .row:visible').count() == 1
            click('#homework .row:visible')
            view('q33')
            click('main:visible .return')
            view('homework')
            assert page.locator('#hwfind').input_value() == '4-3（3）'
            page.fill('#hwfind','')
            for k in range(19,25):
                go(f'q{k}')
                assert page.locator(f'#q{k} .task svg, #q{k} .proof svg').count()==1
            go('book')
            click('#book a[href="#sample-a"]:not([data-pick])')
            view('sample-a')
            assert page.locator('#sample-a [data-jump]').count()==40
            click('#sample-a [data-letter="A"]')
            click('#sample-a [data-action="check"]')
            assert '1/100 分' in page.locator('#sample-a .paper-bar').inner_text()
            click('#sample-a [data-core]')
            assert page.locator('#sample-a [data-jump]').count()==32
            go('book')
            click('#book [data-pick="39"]')
            view('sample-a')
            page.fill('#sample-a textarea','验算 A39')
            click('#sample-a [data-action="check"]')
            page.select_option('#sample-a .rating select','8')
            click('#sample-a .book-demo summary')
            page.locator('#sample-a .readout svg').wait_for()
            assert '68.4°' in page.locator('#sample-a .readout').inner_text()
            page.select_option('#sample-a .work select','14')
            assert '74.18°' in page.locator('#sample-a .readout').inner_text()
            fit()
            click('#sample-a .paper-spot a[href="#q49"]')
            view('q49')
            click('#q49 .return')
            view('sample-a')
            page.reload()
            view('sample-a')
            assert page.input_value('#sample-a textarea')=='验算 A39'
            assert page.input_value('#sample-a .rating select')=='8'
            go('sample-b')
            assert page.locator('#sample-b [data-jump]').count()==48
            click('#sample-b [data-jump="22"]')
            click('#sample-b [data-letter="C"]')
            click('#sample-b [data-action="check"]')
            assert '请选两项' in page.locator('#sample-b .paper-note').inner_text()
            click('#sample-b [data-letter="E"]')
            click('#sample-b [data-action="check"]')
            assert page.locator('#sample-b [data-jump="22"].good').count()==1
        if not classroom:
            go('class')
            assert page.locator('.comm-score b').count() == 4
            click('#class [data-card="24"]')
            view('oral')
            assert '24 / 28' in page.locator('#oral .deck-nav summary').inner_text()
            page.fill('#oral textarea', '复述草稿')
            click('#oral [data-do="show"]')
            page.locator('#oral [data-tick]').evaluate_all('xs=>xs.forEach(x=>x.click())')
            assert '掌握 1 / 28' in page.locator('#oral .deck-summary').inner_text()
            click('#oral .deck-tools a')
            view('q47')
            click('#q47 .return')
            view('oral')
            page.reload()
            view('oral')
            assert page.locator('#oral textarea').input_value() == '复述草稿'
            click('#oral [data-do="next"]')
            assert '25 / 28' in page.locator('#oral .deck-nav summary').inner_text()
            go('homework')
            assert page.locator('.hw-group .row').count() == 29
            page.fill('#hwfind','6-1')
            assert page.locator('.hw-group .row:visible').count() == 1
            page.fill('#hwfind','10-10')
            click('.hw-group .row:visible')
            view('q42')
            click('#q42 .return')
            view('homework')
            go('mock')
            click('#mock [data-pick="B"]')
            click('#mock [data-do="show"]')
            assert '已得 2 / 100' in page.locator('#mock .deck-summary').inner_text()
            click('#mock [data-do="next"]')
            click('#mock [data-pick="A"]')
            click('#mock [data-do="show"]')
            click('#mock [data-do="next"]')
            click('#mock [data-do="miss"]')
            assert '第 2 / 21' in page.locator('#mock .deck-nav summary').inner_text()
            click('#mock [data-do="retry"]')
            click('#mock .deck-nav summary')
            click('#mock [data-jump-to="20"]')
            click('#mock [data-do="show"]')
            page.locator('#mock [data-tick]').evaluate_all('xs=>xs.forEach(x=>x.click())')
            assert '已得 17 / 100' in page.locator('#mock .deck-summary').inner_text()
            fit()
        for i, t in enumerate(data['lessons'], 1):
            go('q'+str(i))
            assert page.locator('main:visible .proof .steps li').count() == len(t['steps'])
            page.locator('main:visible details').evaluate_all('els=>els.forEach(el=>el.open=true)')
            if t['lab']:
                page.locator('main:visible .work > *').first.wait_for()
            fit()
        for key, *_ in data['labs']:
            go('lab-'+key)
            readout = page.locator('main:visible .readout')
            if key in ('time','roots','freq'):
                model = page.locator('main:visible .choice select')
                initial = model.input_value()
                for i in range(model.locator('option').count()):
                    model.select_option(str(i))
                    assert all(s not in readout.inner_html() for s in ['NaN', 'Infinity', 'undefined'])
                    fit()
                model.select_option(initial)
            for preset in page.locator('main:visible [data-set]').all():
                preset.evaluate('el=>el.click()')
                assert all(s not in readout.inner_html() for s in ['NaN', 'Infinity', 'undefined'])
                fit()
            checks = {
                'pcm': [(0,'11100011'), (1,'01111010'), (2,'11100100'), (3,'11110011'), (4,'01010011'), (5,'10111100')],
                'ber': [(1,'1.2698e-10'), (3,'1.0000e-4')], 'fold': [(0,'840 Hz'), (1,'1200 Hz')],
                'line': [(1,'B+'), (1,'V−')],
                'capacity': [(0, '13.0196')], 'rate': [(1,'3000')],
                'wave': [(1,'100110')], 'loop': [(0,'0.299573')],
                'response': [(0,'16.303')], 'locus': [(1,'4/9'),(3,'+3j'),(4,'两个根')],
                'routh': [(1,'61 < K < 912'), (2,'未达到严格要求'), (3,'全零行')],
                'bode': [(0,'45°'), (1,'−80')], 'nyquist': [(1,'-0.5 + j0.5')],
                'time': [(0,'72.92%')], 'roots': [(2,'有虚轴根'), (1,'24.057279')],
                'freq': [(0,'3.94°'), (1,'1.584 dB')]
            }
            for idx, text in checks[key]:
                click(f'main:visible [data-set="{idx}"]')
                assert text in readout.inner_text(), (key, text, readout.inner_text())
        if slug == 'communication-principles':
            go('labs')
            click('#labs a[href="lab.html"]')
            page.locator('#splot').wait_for()
            fit()
            click('.jump a[href$="#labs"]')
            view('labs')
        go('cards')
        if slug == 'communication-principles':
            page.fill('#find','A律')
            assert page.locator('#cards .sheet:visible').count() >= 2
        else:
            page.fill('#find','Bode')
            assert page.locator('#cards .sheet:visible').count() >= 1
        page.fill('#find','zzzz_no_match')
        assert page.locator('#cards .sheet:visible').count() == 0
        page.fill('#find','')
        assert page.locator('#cards .sheet:visible').count() > 5
        go('quiz')
        assert '已答 0' in page.locator('#quiz .progress').inner_text()
        answer = int(data['lessons'][0]['test'][4])
        click(f'#quiz [data-choice="{answer%3+1}"]')
        assert '待重练 1' in page.locator('#quiz .progress').inner_text()
        click('#quiz a[href="#wrong"]')
        view('wrong')
        click('#wrong .jump')
        view('q1')
        assert page.locator('#q1 .proof[open]').count() == 1
        click('#q1 .return')
        view('wrong')
        click(f'#wrong [data-choice="{answer}"]')
        assert '待重练 0' in page.locator('#wrong .progress').inner_text()
        click('#wrong [data-finish]')
        click('#wrong [data-continue]')
        view('quiz')
        assert page.locator('#quiz [data-test="2"]').count() == 1
        page.reload()
        view('quiz')
        assert '答对 1' in page.locator('#quiz .progress').inner_text()
        go('wrong')
        assert '没有待重练' in page.locator('#wrong').inner_text()
        go('overview')
        click('#overview a[href="practice.html"]')
        page.locator('.study-question').first.wait_for()
        assert page.locator('.recap').count() == total
        click('.recap summary')
        fit()
        click('#shelf-course-bar .ss-brand')
        view('overview')
        click('#overview a[href="guide.html#framework"]')
        page.locator('#framework').wait_for()
        fit()
        click('#shelf-course-bar .ss-brand')
        view('overview')
        click('#shelf-course-bar .ss-tools a')
        click(f'a.rush[href*="{slug}"]')
        view('rush')
        assert page.locator('#rush .check').count() == 6
        print(width, slug, 'ok', flush=True)


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--chromium', required=True)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', 0), partial(Site, directory=str(ROOT))) as site:
        Thread(target=site.serve_forever, daemon=True).start()
        with sync_playwright() as pw:
            for width in [390, 320, 1280]:
                browser = pw.chromium.launch(executable_path=args.chromium, args=['--no-sandbox'])
                run(browser.new_page(), f'http://127.0.0.1:{site.server_port}/', width)
                browser.close()
        site.shutdown()
