"""Build the two exam readers. Keep all explanation and review routes usable offline."""
import json
import math
from html import escape as e
from pathlib import Path

from computer_networks_portal import ARROW

BASE = Path(__file__).resolve().parents[1] / 'courses'
SLUGS = {'communication-principles': '现代通信原理', 'automatic-control': '自动控制原理'}
VERSION = 'comm-2'
HOME = f'index.html?v={VERSION}#overview'
SPRINT = f'index.html?v={VERSION}#rush'
NAV_STYLE = '<link rel="stylesheet" href="../computer-networks/course-nav.css?v=network-flow-3">'


def version(slug):
    return 'control-3' if slug == 'automatic-control' else VERSION


def path_for(slug, anchor):
    return f'index.html?v={version(slug)}#{anchor}'


def data(slug):
    return json.loads((BASE / slug / 'review.json').read_text(encoding='utf-8'))


def search_topics(slug):
    d = data(slug)
    items = [[lesson['title'], f'#q{i}'] for i, lesson in enumerate(d['lessons'], 1)]
    items += [[name, '#lab-' + key] for key, name, _ in d['labs']]
    items += [['零基础入门', '#start'], ['历年考点与题型', '#past'], ['逐题精讲', '#tasks'],
              ['自测与错题重练', '#quiz']]
    if d.get('chapters'):
        items.append(['资料覆盖','#sources'])
        items.extend([[title, '#'+key] for title,key in [('教材样卷 A B','book'),('教材样卷 A','sample-a'),('教材样卷 B','sample-b'),('六章课件精读','class'),('本课作业','homework'),('核算说明','audit'),('系统复习计划','plan')]])
        items.extend([ch['title'],f'#chapter-{n}'] for n,ch in enumerate(d['chapters'],1))
    elif slug == 'communication-principles':
        from communication_reader import TOPICS
        items.extend([title, '#'+key] for title,key in TOPICS)
    return [[label, path_for(slug,path[1:])] for label,path in items]


def icon(slug):
    line = ('M5 21 Q9 5 13 21 T21 21 T29 21 T37 21' if slug == 'communication-principles'
            else 'M5 31H10C12 31 12 7 19 8S23 23 29 18L35 16')
    return ('<svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true">'
            '<rect width="40" height="40" rx="11" fill="#135e50"/>'
            '<path d="M5 20H35" stroke="#9cd6be" stroke-dasharray="2 3"/>'
            f'<path d="{line}" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>'
            '<circle cx="30" cy="11" r="2.6" fill="#f7c283"/></svg>')


def nav(slug):
    HOME, SPRINT = path_for(slug, 'overview'), path_for(slug, 'rush')
    return f'''<a class="skip-link" href="#main">跳到正文</a><nav class="site-nav cn-nav" aria-label="课程导航"><div class="nav-inner"><a class="brand cn-brand" href="{HOME}" aria-label="返回{SLUGS[slug]}课程总目录">{icon(slug)}<strong>{SLUGS[slug]}</strong></a><div class="nav-links"><a href="{HOME}">课程总目录</a><a href="{SPRINT}">30 分钟急救</a><a href="../../">复习书架</a></div></div></nav>'''


def art(slug):
    pic = ['<svg class="network-graph" viewBox="0 0 550 240" fill="none" aria-hidden="true">']
    for x in range(30, 550, 44):
        pic.append(f'<path stroke="#baf7d6" opacity=".12" d="M{x} 26V216"/>')
    for y in range(32, 220, 36):
        pic.append(f'<path stroke="#baf7d6" opacity=".12" d="M5 {y}H550"/>')
    comm = slug == 'communication-principles'
    for i in [2, 1, 0]:
        points = []
        for x in range(551):
            t = (x - 35) / 48
            if comm:
                y = 120 - (52 + 28 * math.sin(x / 55)) * math.sin((x + i * 9) / 12)
            else:
                w = (2.6, 2.0, 3.4)[i]
                k = (0.41, 0.85, 0.21)[i]
                y = 193 if t <= 0 else 106 + 87 * math.exp(-k*t)*(math.cos(w*t)+k/w*math.sin(w*t))
            points.append(f'{x},{y:.1f}')
            if x in range(90, 530, 66) and not i:
                pic.append(f'<circle r="4" fill="#fcd196" cx="{x}" cy="{y:.1f}"/>')
        line = ' '.join(points[::3])
        pic.append(f'<polyline stroke="{["#fff2cf","#90e7c5","#77c3b1"][i]}" opacity="{[0.95,0.45,0.38][i]}" stroke-width="{[2.2,1.6,1.4][i]}" points="{line}"/>')
    return ''.join(pic)+'</svg>'


def portal(c):
    slug = c['slug']
    d, s = data(slug), c['study']
    title, lessons, labs = d['title'], d['lessons'], d['labs']
    total = len(lessons)
    classroom = bool(d.get('chapters'))
    rev = version(slug)
    extra_style = extra_code = ''
    if classroom:
        import control_reader as control
        extra_style = f'<link rel="stylesheet" href="class.css?v={rev}">'
        extra_code = f'<script src="class.js?v={rev}"></script><script src="sample.js?v={rev}"></script>'
    else:
        import communication_reader as comm
        extra_style = f'<link rel="stylesheet" href="final.css?v={rev}">'
        extra_code = f'<script src="final.js?v={rev}"></script>'
    if classroom:
        records = json.loads((BASE.parent / 'data/course-materials' / (slug + '.json')).read_text())['records']
        assert [r[0] for r in d['sources']] == list(range(1, len(records)+1))
    assert sum(row[0] for row in d['rush']) == 30 and len(labs) == len(set(x[0] for x in labs))
    assert all(1 <= t['module'] <= len(s['modules']) and len(t['test']) == 6 and
               t['test'][4] in '123' for t in lessons)
    assert all(t['lab'] in {key for key, *_ in labs} | {'', 'disturb'} for t in lessons)
    def door(route, mark, name, note, tone='green'):
        return f'<a class="door" data-tone="{tone}" href="{route}"><span class="door-mark" aria-hidden="true">{mark}</span><span class="door-copy"><strong>{e(name)}</strong><small>{e(note)}</small></span>{ARROW}</a>'
    groups = [
        ('按顺序学', [door('#start','入门','零基础入门',d['intro']),door('#tasks',total,'逐题精讲',f'{total} 道例题 · 逐步推导'),
                       door('#quiz',total,'闭卷小测',f'{total} 道变式 · 自动判分与重练')]),
        ('系统复习与历年题', [door('guide.html#framework',len(s['modules']),'完整讲义',f"{len(s['modules'])} 个模块 · {sum(len(t['points']) for t in s['modules'])} 个要点",'blue'),
                       door('#past','卷','历年考点与题型',('同名卷与早期题型对照' if len(records)>1 else '西大旧卷 · 按六部分练习') if classroom else '分四组补练常见题型','amber'),
                       door('practice.html',len(s['questions']),'全课程综合自测',f"{len(s['questions'])} 道 · 自评与解析",'blue')]),
        ('动手演算与查漏补缺', [door('#labs',len(labs),'动手演算','改参数，读图核对'),door('#wrong','错','错题重练','只练尚未做对的题','amber'),
                       door('#cards','记','公式与术语','先看条件，再套公式','blue'),door('#sources',len(records),'资料与出处',f'{len(records)} 项校内资料 · {len(d["extra"])} 项补充','neutral') if classroom else door('#plan','时','复习计划','6 小时和 10 小时两种进度','neutral')])]
    if classroom:
        groups = control.menus(d, groups, door)
    else:
        groups = comm.menus(d, groups, door)
    menu = ''.join(f'<section class="door-group"><h2><span>{i:02d}</span>{h}</h2><div class="doors">{"".join(items)}</div></section>' for i,(h,items) in enumerate(groups,1))
    shortcuts = ''.join(f'<a href="{href}">{name}</a>' for href,name in [('guide.html#six_hour','6 小时计划'),('guide.html#ten_hour','10 小时计划'),('guide.html#formulas','公式速查'),('guide.html#glossary','术语速查'),('guide.html#resources','原资料索引')])
    home = f'''<main id="overview" data-page="课程总目录" tabindex="-1"><div class="portal-note"><span>电子信息 / 课程总目录</span><div><a href="guide.html#six_hour">6 小时</a> · <a href="guide.html#ten_hour">10 小时计划</a></div></div>
<section class="door-hero"><div><span class="hero-label">{d['english']}</span><h1>{title}</h1><p>{d['lead']}</p><div class="hero-actions"><a class="learn-banner" id="learn-start" href="#start"><strong>从头开始学习</strong>{ARROW}</a><a class="rush-banner" href="#rush"><span aria-hidden="true">◷</span><strong>30 分钟急救</strong>{ARROW}</a></div></div>{art(slug)}</section>
<section class="path-intro"><div><strong>建议顺序</strong><small>也可以直接挑一道题练。</small></div><ol><li>先懂概念</li><li>逐题推导</li><li>闭卷小测</li><li>按卷补强</li></ol></section>
<div class="resume-card" id="resume-card" hidden><div><b>继续上次学习</b><small id="resume-title"></small></div><a href="#start" id="resume-link">继续 →</a></div>{menu}
<div class="portal-utils">{shortcuts}</div><p class="portal-foot">{d['scope']} 题目为自编或按旧卷改写，未核实本学期考试范围。学习记录仅保存在当前浏览器。</p></main>'''
    if classroom:
        home = home.replace('先懂概念','课件精读').replace('逐题推导','按题号练')
        home = home.replace('题目为自编或按旧卷改写，未核实本学期考试范围。','题目按所列条件改写或自编，考试范围以课堂通知为准。')
        home = home.replace('guide.html#six_hour','#plan').replace('guide.html#ten_hour','#plan')
        home = home.replace('原资料索引','旧卷索引')
    else:
        home = home.replace('题目为自编或按旧卷改写，未核实本学期考试范围。','习题按条件重述，模拟卷用于自测。')
        home = home.replace('guide.html#six_hour','#plan').replace('guide.html#ten_hour','#plan').replace('guide.html#resources','#class').replace('原资料索引','本期串讲')
    views = []
    def panel(key, label, h, desc, body, dest='overview', back='课程总目录'):
        views.append(f'''<main hidden id="{key}" tabindex="-1" data-page="{e(label)}" class="reader">
<div class="context"><a class="return" href="#{dest}">‹ {back}</a><a href="#overview">课程总目录</a></div>
<div class="heading"><span>{e(label)}</span><h1>{e(h)}</h1><p>{e(desc)}</p></div>{body}</main>''')
    def go(href,name,cls='primary'):
        return f'<a class="act {cls}" href="{href}">{e(name)}</a>'
    def qlink(i):
        return f'<a class="jump" href="#q{i}"><span>{i:02d}</span>{e(lessons[i-1]["title"])}</a>'
    def card(h,body):
        return f'<article class="sheet"><h2>{e(h)}</h2>{body}</article>'
    def block(h,body):
        return f'<details class="sheet"><summary>{e(h)}</summary>{body}</details>'
    def lab(key,preset=None):
        attr=f' data-preset="{preset}"' if preset is not None else ''
        return f'<div data-lab="{key}"{attr} class="work"></div>'
    if classroom:
        extra_sources = control.build(d,panel,card,go,qlink)
    else:
        additions = comm.build(d,panel,card,go,qlink)
        # Older bookmarks now lead to a set of exercises, with no file index.
        panel('sources','分题型练习','按题型挑一道题','先独立作答，再核对步骤。',
              card('波形与判决',qlink(22)+qlink(30)+qlink(47))+
              card('带宽与误码率',qlink(26)+qlink(33)+qlink(38))+
              card('编码与译码',qlink(46)+qlink(42)+qlink(43))+go('#class','本期串讲'))
        s = {**s,'formulas':[*s['formulas'], *additions]}
    first = ''.join(card(f'{i:02d}  {h}',f'<p>{e(p)}</p>') for i,(h,p) in enumerate(d['start'],1))
    panel('start','零基础入门',d['intro'],'先把符号读成一句话，再写等式。',first+(go('#chapter-1','进入第 1 章 →') if classroom else go('#class','先看期末串讲'))+go('#q1','从第 1 题开始 →')+go('#tasks','挑选题目',''))
    table = ''
    for i,t in enumerate(lessons,1):
        table += f'<a class="row" data-row="{i}" href="#q{i}"><span>{i:02d}</span><div><b>{e(t["title"])}</b><small>{e(t["source"])}</small></div><em>›</em></a>'
    if classroom:
        table = '</div>'+go('#homework','按作业题号练')+go('#class','回到课件','')+'<h2 class="divider">基础与旧卷</h2><div class="list">'+table
        for n in range(2,7):
            i = next(i for i,x in enumerate(lessons,1) if x.get('chapter')==n)
            marker = f'<a class="row" data-row="{i}"'
            table=table.replace(marker,'</div><h2 class="divider">'+e(d['chapters'][n-1]['title'])+'</h2><div class="list">'+marker)
    else:
        table = comm.task_list(table,go)
    panel('tasks','逐题精讲','从题干到最后一步','例题按知识先后排列。先自己算，再展开推导、验算和同类小测。', '<div class="progress"></div><div class="list">'+table+'</div>'+go('#quiz','进入闭卷小测 →'))
    for i,t in enumerate(lessons,1):
        module = s['modules'][t['module']-1]
        theory = ''.join(f'<p><b>{e(p["title"])}</b>　{e(p["detail"])}</p>' for p in module['points'])
        steps = ''.join(f'<li>{e(p)}</li>' for p in t['steps'])
        diagram = lab('disturb') if t['lab']=='disturb' else ''
        fig = t.get('fig','')
        after = ''
        if not classroom:
            diagram += comm.figure(t.get('given'))
            after += comm.figure(t.get('art'))
        if fig:
            if fig.startswith('routh') or fig=='fromeq':
                after = control.figure(fig)
            else:
                diagram += control.figure(fig)
        if fig=='ny14':
            after += control.figure('arcs')
        if t.get('check'):
            after += '<p class="hint"><b>参考值核算</b>　'+e(t['check'])+'</p>'
        work = block('改参数，动手验算',lab(t['lab'],t.get('preset'))) if t['lab'] and t['lab']!='disturb' else ''
        extra = ''
        draft = i
        if t.get('bonus'):
            b=t['bonus']
            draft=f'book{i}'
            original = '<p>'+e(b['ask'])+'</p>'+control.figure(b['fig'])
            original += f'<details class="scratch"><summary>方法题草稿</summary><textarea data-note="{i}" aria-label="方法题 {i} 草稿"></textarea></details>'
            original += '<details><summary>展开方法题推导</summary><ol class="steps">'+''.join('<li>'+e(x)+'</li>' for x in b['steps'])+'</ol></details>'
            extra=block('再练一道 · 课件同类例题',original)
        content = f'''<article class="sheet task"><h2>先自己做</h2><p>{e(t["ask"])}</p>{diagram}<details class="scratch"><summary>写下自己的思路</summary><textarea data-note="{draft}" aria-label="第 {i} 题草稿" placeholder="草稿只保存在本机"></textarea></details></article>
<details class="sheet proof"><summary>看逐步解析</summary><p class="hint">{e(t["key"])}</p><ol class="steps">{steps}</ol>{after}<p class="warn"><b>易错点</b>　{e(t["tip"])}</p></details>'''
        content += work+block('回看知识点 · '+module['title'],theory)+f'<article class="sheet"><h2>换个条件再试</h2><div data-test="{i}"></div></article>'
        content+=extra
        chapter=t.get('chapter')
        dest,caption=('homework','作业目录') if (chapter and chapter<6) or t.get('exercise') or t.get('art') else ('tasks','题目目录')
        content += '<div class="pair">'+go('#q'+str(i-1) if i>1 else '#start','‹ 上一题' if i>1 else '‹ 入门','')+go('#'+dest,caption,'')+go('#q'+str(i+1) if i<total else '#quiz','下一题 ›' if i<total else '去小测 ›')+'</div>'
        panel(f'q{i}',f'精讲 {i:02d} / {total}',t['title'],t['source']+' · '+t.get('kind','自编练习' if '补充' in t['source'] else '考点改写'),content,dest,caption)
    rush,minute='',0
    for duration,i,h,recap,test,answer in d['rush']:
        rush+=card(f'{minute:02d}–{minute+duration:02d} 分钟　{h}',f'<p>{e(recap)}</p><details class="check"><summary>自问　{e(test)}</summary><p>{e(answer)}</p></details>'+qlink(i))
        minute+=duration
    if not classroom:
        rush += go('#oral','复述简答','')+go('#mock','百分模拟卷','')
    panel('rush','30 分钟急救','按这六步走完一轮','每段先读做法，试着口算自问，再点开核对。点题名可补看完整过程。',rush+go('#quiz','闭卷检查 →'))
    papers=''
    for name,desc,lines in d['papers']:
        sections=''.join(f'<div class="portion"><h3>{e(label)}</h3><p>{e(note)}</p><div class="jumps">{"".join(qlink(i) for i in ids)}</div></div>' for label,ids,note in lines)
        papers+=card(name, f'<p>{e(desc)}</p>'+sections)
    if classroom:
        papers=go('#book','教材 A、B 卷 · 分题练习','')+'<h2 class="divider">校内旧卷</h2>'+papers
    else:
        papers=go('#class','先看本期范围','')+go('#mock','按本期分值练')+papers
    panel('past','按卷复习','历年考点与题型',d['overview'],papers+(go('#sources','查阅资料出处','') if classroom else go('#plan','复习计划','')))
    lablist=''
    for i,(key,h,note) in enumerate(labs,1):
        lablist+=door('#lab-'+key, f'{i:02d}', h,note)
        links=''.join(qlink(j) for j,t in enumerate(lessons,1) if t['lab']==key)
        panel('lab-'+key,'动手演算',h,note, '<div class="sheet">'+lab(key)+'</div>'+card('对应精讲',links),'labs','演算目录')
    if slug=='communication-principles':
        lablist+=door('lab.html','+3','波形工作台','采样混叠、脉冲叠加和接收判决','blue')
    panel('labs','动手演算','改一个数，观察结果','每个实验都配有数值与对应例题。','<div class="doors">'+lablist+'</div>')
    if classroom:
        sources=extra_sources
        for i,name,detail,q in d['sources']:
            url=records[i-1]['source_page']
            sources+=card(f'{i:02d}  {name}',f'<p>{e(detail)}</p>'+qlink(q)+f'<a class="outside" target="_blank" rel="noopener noreferrer" href="{e(url)}">NWU.icu 资料页 ↗</a>')
        sources+='<h2 class="divider">外校公开课程与练习</h2>'
        for label,url,note,q in d['extra']:
            sources+=card(label,f'<p>{e(note)}</p>'+qlink(q)+f'<a class="outside" target="_blank" rel="noopener noreferrer" href="{e(url)}">查看外校来源 ↗</a>')
        panel('sources','资料与出处','哪些材料用在了哪道题',d['overview'],sources)
    panel('quiz','闭卷小测','换一组条件，还会做吗？',f'共 {total} 道单选，与精讲末尾的小测共用记录。选完即判，答错可以原题重练。','<div class="quizbody"></div>')
    panel('wrong','错题重练','再做一遍没答对的题','重做答对后自动移出错题。可以留在本题看完解释再继续。','<div class="quizbody"></div>')
    forms=''.join(card(f['name'],f'<p class="formula">{e(f["expression"])}</p><p>{e(f["meaning"])}</p><small>{e(f["conditions"])}</small>') for f in s['formulas'])
    terms=''.join(block(g['term'],'<p>'+e(g['definition'])+'</p>') for g in s['glossary'])
    methods = ''.join(block(t['title'], '<p>'+e(t['key'])+'</p><p class="warn">'+e(t['tip'])+'</p>'+qlink(i))
                      for i,t in enumerate(lessons,1))
    panel('cards','公式与术语','先看符号，再看条件','输入关键词筛选公式、解题方法和术语。展开题名可回到对应例题。','<input id="find" type="search" aria-label="查找公式与术语" placeholder="查找公式与术语"><p id="matches"></p>'+forms+methods+terms)
    tests=json.dumps([[t['title'],*t['test']] for t in lessons],ensure_ascii=False).replace('<','\\u003c')
    page = f'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{title} · 课程总目录</title><meta name="description" content="{d['lead']}{d['scope']}">
<meta name="theme-color" content="#f6f7f3"><link rel="canonical" href="https://maniforld.com/study-shelf/courses/{slug}/index.html"><link rel="icon" href="../../assets/favicon.svg">{NAV_STYLE}<link rel="stylesheet" href="../computer-networks/portal.css?v=network-flow-3"><link rel="stylesheet" href="../../assets/exam.css?v={rev}">{extra_style}</head>
<body class="course-portal" data-course="{slug}"><a class="skip-link" href="#overview">课程总目录</a>
<header class="portal-header"><div><a class="cn-brand" href="#overview" aria-label="{title}课程总目录">{icon(slug)}<strong>{title}</strong></a><span class="portal-current">课程总目录</span><a class="shelf-link" href="../../">‹ 复习书架</a></div></header>
<noscript>浏览器未启用脚本，可直接读<a href="guide.html">完整讲义</a>和<a href="practice.html">综合自测</a>。</noscript>
{home}
{chr(10).join(views)}
<script id="testdata" type="application/json">{tests}</script><script src="../../assets/exam-labs.js?v={rev}"></script>{extra_code}<script src="../../assets/exam.js?v={rev}"></script></body></html>
'''
    return page if classroom else comm.check_page(page)
