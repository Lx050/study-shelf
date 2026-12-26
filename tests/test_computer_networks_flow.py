"""Run the real computer-network learning workflow with Playwright.
Usage: python tests/test_computer_networks_flow.py --chromium /path/to/chromium
       [--root /path/to/full/site] [--screenshots /path/to/output].
No network services or private course originals needed.
"""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
import sys,json,re,argparse,tempfile
class Q(SimpleHTTPRequestHandler):
 def log_message(self,*x):pass
cli=argparse.ArgumentParser(description='Run computer networks student workflow against full local Study Shelf checkout')
cli.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[1])
cli.add_argument('--chromium',required=True)
cli.add_argument('--screenshots',type=Path)
opts=cli.parse_args()
if opts.screenshots: opts.screenshots.mkdir(parents=True,exist_ok=True)
s=ThreadingHTTPServer(('127.0.0.1',0),partial(Q,directory=str(opts.root.resolve())));Thread(target=s.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{s.server_port}/';course=base+'courses/computer-networks/'
entries=['homework.html#start/learn','homework.html#tasks','homework.html#quiz','guide.html#framework','past-exams.html#historical-questions','practice.html','homework.html#labs','protocol-lab.html#scenario','protocol-lab.html#all-topics','source-audit.html']
tasks=['a11','a20','a10','b11','b12','b16','b10','b11p','c1','c3','c37','c46','d3','d21','d16','d19']
learn=['start','units','core','a11','a20','a10','pipes','apps','b11','b12','b16','http','b10','b11p','c1','c3','rdt','tcp','c37','cong','c46','d3','d21','dijkstra','ip','d16','d19','config','parity','crc','aloha','arp','wifi']
with sync_playwright() as w:
 for name,width,height in [('desk',1440,900),('mobile',390,844),('small',320,650)]:
  b=w.chromium.launch(executable_path=opts.chromium,args=['--no-sandbox','--disable-dev-shm-usage','--disable-gpu','--single-process'])
  p=b.new_page(viewport={'width':width,'height':height},has_touch=name!='desk');p.set_default_timeout(12000)
  errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
  def cur(id):
   p.locator('#'+id+'.visible').wait_for();p.wait_for_timeout(45)
  def fit():
   assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+3'),(name,p.url,p.evaluate('document.documentElement.scrollWidth'))
  def go(path):
   r=p.goto(course+path,wait_until='domcontentloaded');assert r is None or r.status==200,(path,r.status);fit()
  def click(loc):loc.click();p.wait_for_timeout(40)
  def full(id):
   click(p.locator('#'+id+' .flow-next'))
  def home():
   p.locator('a[aria-label="计算机网络课程总目录"]').click();p.locator('#learn-start').wait_for()
  def snapshot(n):
   if opts.screenshots:p.screenshot(path=str(opts.screenshots/('flow-'+name+'-'+n+'.png')))
  p.goto(base);click(p.locator('a[aria-label="计算机网络 · 进入课程"]'));p.locator('#learn-start').wait_for();fit();assert p.locator('.door:visible').count()==10
  snapshot('portal')
  # Every main portal card reachable without hovering; all modes route independently.
  for href in entries:
   click(p.locator('.door[href="'+href+'"]'));fit();home()
  # Systematic sequence, use previous/next as a student. Check order across all 33 chapters.
  click(p.locator('#learn-start'));cur('start')
  for i,id in enumerate(learn):
   cur(id);assert '系统学习' in p.locator('#'+id+' .flow-path').inner_text();assert str(i+1)+' / 33' in p.locator('#'+id+' .flow-path').inner_text()
   fit();full(id)
  cur('quiz')
  # Separate 16-question session: no hidden prerequisite changes the next question.
  click(p.locator('.flow-tabs a[href="#tasks"]'));cur('tasks');click(p.locator('#tasks .flow-start-button'))
  for i,id in enumerate(tasks):
   cur(id);assert str(i+1)+' / 16' in p.locator('#'+id+' .flow-path').inner_text()
   assert not p.locator('#'+id+' .solution').is_visible(), id
   pop=p.locator('#'+id+' .question-prereq a').first
   click(pop);assert p.locator('#cn-helper').is_visible();assert '返回原题' in p.locator('#cn-helper-return').inner_text()
   assert p.url.endswith('#'+id+'/tasks');click(p.locator('#cn-helper-return'));cur(id)
   click(p.locator('#'+id+' [data-fold]'));assert p.locator('#'+id+' .solution').is_visible()
   if id=='d16':snapshot('question')
   fit();full(id)
  cur('quiz')
  # Quiz feedback retains exact item and score after helper, explicit full detour, and browser reload.
  click(p.locator('#quiz .quiz-filter summary'));click(p.locator('#quiz [data-act=filter][data-arg="1"]'))
  click(p.locator('#quiz [data-act=choose]').first)
  p.locator('#quiz .cn-quiz-review').scroll_into_view_if_needed();p.wait_for_timeout(150)
  y=p.evaluate('scrollY');click(p.locator('#quiz .cn-quiz-review'));assert '自测第 1 题' in p.locator('#cn-helper-return').inner_text();snapshot('quiz-help')
  click(p.locator('#cn-helper-full'));p.locator('.cn-return').wait_for();assert '本期自测' in p.locator('.cn-return').inner_text()
  click(p.locator('.cn-return'));cur('quiz');p.wait_for_timeout(180);assert '01 / 50' in p.locator('#quiz .qcard .kicker').inner_text();assert p.locator('#quiz .call').is_visible();assert abs(p.evaluate('scrollY')-y)<30,(name,y,p.evaluate('scrollY'))
  p.reload(wait_until='domcontentloaded');cur('quiz');assert p.locator('#quiz .call').is_visible()
  click(p.locator('#quiz [data-act=jump].primary'));assert '02 / 50' in p.locator('#quiz .qcard .kicker').inner_text()
  # All twelve lab entry points preserve route and primary action, step state is saved on reload.
  click(p.locator('.flow-tabs a[href="#tasks"]'));click(p.locator('#nav a[href="#labs"]') if name=='desk' else p.locator('#menu'))
  if name!='desk':click(p.locator('#nav a[href="#labs"]'))
  cur('labs');links=p.locator('#labs a.entry').all();assert len(links)==12
  hrefs=[a.get_attribute('href') for a in links]
  for href in hrefs:
   click(p.locator('#labs a[href="'+href+'"]'));id=href[1:].split('/')[0];cur(id);assert p.locator('#'+id+' .lab').is_visible();fit()
   if id=='c37':
    box=p.locator('#lab-loss');click(box.locator('[data-st="1"]'));click(box.locator('[data-st="1"]'))
    prev=box.locator('.counter').inner_text()
    p.reload(wait_until='domcontentloaded');cur(id);assert box.locator('.counter').inner_text()==prev
   click(p.locator('#'+id+' .flow-path a'));cur('labs')
  # Three rush stages preserve state, no detour into another mode.
  click(p.locator('.flow-tabs a[href="#rush"]'));cur('rush')
  for id in ['rush','rush2','rush3']:
   cur(id);a=p.locator('#'+id+' .read a').first;click(a);assert '急救' in p.locator('#cn-helper-return').inner_text();click(p.locator('#cn-helper-return'));cur(id);fit();full(id)
  cur('quiz')
  # Historical problem -> lecture -> source note -> lecture -> historical issue.
  go('past-exams.html#H03');p.locator('#H03 details summary').click()
  click(p.locator('#H03 a[href^="guide.html#"]').first);p.locator('.cn-return').wait_for()
  assert 'H03' in p.locator('.cn-return').inner_text()
  click(p.locator('#m05 a.source-cite').first)
  p.locator('.cn-return').wait_for();assert 'M05' in p.locator('.cn-return').inner_text().upper()
  click(p.locator('.cn-return'));p.wait_for_url('**/guide.html?cnctx=*#m05');click(p.locator('.cn-return'));p.wait_for_url('**/past-exams.html#H03')
  assert p.locator('#H03 details').get_attribute('open') is not None;click(p.locator('#H03 .cn-historic-next'));p.wait_for_url('**#H04')
  # Source ledger -> protocol -> step -> related module -> return to same animation step.
  go('source-audit.html#audit-12c5bbbddd454301');click(p.locator('#audit-12c5bbbddd454301 a[href^="protocol-lab"]').first)
  assert 'DHCP' in p.locator('#scene-title').inner_text();click(p.locator('#next-step'));step=p.locator('#step-count').inner_text()
  click(p.locator('#module-link'));p.locator('.cn-return').wait_for();click(p.locator('.cn-return'));p.wait_for_url('**/protocol-lab.html?cnctx=*#sim-12c5bbbddd454301');p.wait_for_timeout(150)
  assert p.locator('#step-count').inner_text()==step,(name,p.locator('#step-count').inner_text(),step)
  click(p.locator('.cn-return'));p.wait_for_url('**/source-audit.html#audit-12c5bbbddd454301')
  # Retain all older public links and accessible past buttons.
  for path,sel in [('guide.html#rush','#rush'),('guide.html#sprint','#rush'),('guide.html#m05','#m05'),('practice.html#check-45','#check-45'),('homework.html#a11','#a11.visible'),('homework.html#a10/live','#a10.visible'),('protocol-lab.html#sim-12c5bbbddd454301','#scene-title')]:
   go(path);p.locator(sel).wait_for();fit()
  assert not errors,errors
  print(name,'PASS 10 entry cards, 33 sequential lessons, all16 independent questions/helper/solutions, 12 labs/reload, quiz return+state, 3 rush stages, nested historical and source/protocol return, 7 legacy paths',flush=True)
  b.close()
s.shutdown()
