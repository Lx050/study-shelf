"""Opt-in shared course UX. Course content stays in study.json; source coverage
is explicitly reviewed, never inferred from a filename. No new raw uploads."""
from __future__ import annotations
import html, json
from functools import lru_cache
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = (('slides','教师 PPT'),('homework','作业与课后习题'),('textbook','教材与教辅'),('exams','历年试卷'),('labs','实验与实训'),('notes','讲义、笔记与复习提纲'))
STATES = {'已整理','部分覆盖','待整理','待补'}
OVERVIEW='index.html#overview'
SPRINT='guide.html#rush'
def e(value): return html.escape(str(value),quote=True)
@lru_cache(maxsize=1)
def configurations():
    return json.loads((ROOT/'data/course-flow.json').read_text())
def enabled(slug): return slug in configurations()

def mature_design(slug):
    if configurations().get(slug,{}).get('visual_theme')!='mature': return None
    # Each course must provide subject-specific portal groups, artwork and primer.
    if slug=='mao-gai':
        from final_course_design import Mao
        return Mao()
    if slug=='linear-algebra':
        import linear_algebra_design
        return linear_algebra_design
    from wave1_design import CourseDesign, SLUGS
    if slug in SLUGS:
        return CourseDesign(slug)
    raise ValueError(f'No mature visual content registered for {slug}')

def checked(course):
    cfg=configurations()[course['slug']]
    data=json.loads((ROOT/'data/course-materials'/f'{course["slug"]}.json').read_text())
    records={r['id']:r for r in data['records']}
    if set(cfg['resources'])!={k for k,_ in CATEGORIES}: raise ValueError('Expect six source categories')
    used=[]
    for key,_ in CATEGORIES:
        item=cfg['resources'][key]
        if item['status'] not in STATES or not item['note']: raise ValueError('Unreviewed coverage')
        if item['status']=='待补' and item['ids']: raise ValueError('Missing category has evidence')
        if item['status']!='待补' and not item['ids']: raise ValueError('Evidence expected')
        used+=item['ids']
    # Some mixed archives genuinely support several categories; opt in by exact ID.
    shared=set(cfg.get('multi_category_sources',[]))
    omitted=cfg.get('excluded_sources',{})
    if {i for i in used if used.count(i)>1}!=shared or set(used)&set(omitted) or set(used)|set(omitted)!=set(records) or not all(omitted.values()): raise ValueError('Source ledger and explicit category exceptions disagree')
    if cfg['title'] != course['title']: raise ValueError('Course coverage title must match catalog')
    if any(not (r.get('sha256') and len(r['sha256'])==64) for k,_ in CATEGORIES if cfg['resources'][k]['status'] in {'部分覆盖','已整理'} for r in (records[i] for i in cfg['resources'][k]['ids'])): raise ValueError('Reviewed categories require recorded content hash')
    aliases=cfg.get('display_names',{})
    if not set(aliases)<=set(records): raise ValueError('Unknown public display-name alias')
    for key,label in aliases.items(): records[key]=dict(records[key],name=label)
    return cfg,records

def nav(slug):
    title=configurations()[slug]['title']
    design=mature_design(slug)
    if design:
        return design.navigation(configurations()[slug])
    return f'<a class="skip-link" href="#main">跳到正文</a><nav class="sf-nav" aria-label="课程导航"><div><a class="sf-brand" href="{OVERVIEW}"><span>复习书架 /</span> {e(title)}</a><a class="sf-back-shelf" href="../../">全部学科</a></div><div class="sf-tabs"><a href="{OVERVIEW}">总目录</a><a href="guide.html#framework">学习</a><a href="practice.html">练习</a><a href="{SPRINT}">30 分钟</a><a href="index.html#resources">资料</a></div></nav>'

def nav_assets(slug=''):
    common='<link rel="stylesheet" href="../../assets/course-flow.css?v=1">'
    if slug and mature_design(slug):
        return common+'<link rel="stylesheet" href="../../assets/course-mature.css?v=1">'
    return common
def js_asset(slug=''):
    ver='mature-1' if slug and mature_design(slug) else '1'
    return f'<script defer src="../../assets/course-flow.js?v={ver}"></script>'

def helpers(study):
    blocks=[]
    for m in study['modules']:
        pts=''.join(f'<li><strong>{e(x["title"])}</strong>：{e(x["detail"])}</li>' for x in m['points'])
        ex=m['worked_example']
        blocks.append(f'<template data-sf-template="{e(m["id"])}"><h3>{e(m["title"])}</h3><p>{e(m["summary"])}</p><ul>{pts}</ul><details><summary>查看例题与解法</summary><p>{e(ex["prompt"])}</p><p>{e(ex["solution"])}</p><p><b>答案：</b>{e(ex["answer"])}</p></details><details><summary>易错点</summary><ul>{"".join("<li>"+e(x)+"</li>" for x in m["pitfalls"])}</ul></details></template>')
    return ''.join(blocks)+'''<dialog class="sf-help" id="sf-help" aria-labelledby="sf-help-title"><div class="sf-help-head"><p id="sf-help-title">原位补知识</p><button type="button" class="sf-close">返回原题 / 原位置 ×</button></div><div class="sf-help-body"></div><div class="sf-help-foot"><a class="sf-outlink" href="guide.html">打开完整讲义（可返回）</a></div></dialog>'''

def resource_section(course):
    from public_learning import index_section, ledger as public_ledger
    cfg,records=checked(course)
    jump = '<p><a class="sf-quiet" href="#open-sources">新增：公开资料与两道站内自测 →</a></p>' if course["slug"] in public_ledger()[0]["courses"] else ""
    cards=[]
    for key,label in CATEGORIES:
        item=cfg['resources'][key]
        st={'已整理':'ready','部分覆盖':'partial','待整理':'review','待补':'missing'}[item['status']]
        links=''.join(f'<li><a href="guide.html#src-{e(i)}">{e(records[i]["name"])} · 核验说明</a></li>' for i in item['ids'])
        proof=f'<details><summary>查看 {len(item["ids"])} 条站内来源记录</summary><ul>{links}</ul></details>' if links else '<p class="sf-empty">暂无可核实的原件</p>'
        fill=f'<button type="button" class="sf-secondary" data-sf-contribute="{key}">复制缺项登记</button>' if st!='ready' else ''
        cards.append(f'<article class="sf-resource" data-source-category="{key}"><div class="sf-resource-head"><h3>{e(label)}</h3><span class="sf-status {st}">{e(item["status"])}</span></div><p>{e(item["note"])}</p>{proof}{fill}</article>')
    excl=cfg.get('excluded_sources',{})
    excluded=('<details><summary>'+e(cfg.get('exclusion_label','目录误收：已排除'))+' '+str(len(excl))+' 条</summary><ul>'+''.join(f'<li><a href="guide.html#src-{e(i)}">{e(records[i]["name"])}</a>：{e(n)}</li>' for i,n in excl.items())+'</ul></details>') if excl else ''
    return f'''<section class="sf-section" id="resources"><p class="sf-kicker">03 / 资料与边界</p><h2>六类资料，一眼知道缺什么</h2><p>已整理是已核证范围的内容转化，不表示全书通读或确认本期考试；部分覆盖、待整理、待补不计为已具备。待整理指已知存在、尚未核读；待补指无可核验原件。</p>{jump}<div class="sf-resource-grid">{"".join(cards)}</div>{excluded}{index_section(course)}
<details class="sf-contribute" id="contribute"><summary>补资料：复制或下载空白登记模板</summary><p>仅记录课程、资料类别、学期、版次、覆盖范围、授权来源；勿填姓名、学号、联系方式，也不要附含个人信息的答卷。本站尚无在线收件端，复制或下载仅是准备材料，不代表已提交。</p>
<label for="sf-contrib">匿名登记模板</label><textarea id="sf-contrib" rows="9" readonly>{e(contribution_text(course['slug']))}</textarea><div class="sf-actions"><button type="button" class="sf-secondary" id="sf-correction">单独登记勘误</button><button type="button" class="sf-secondary" id="sf-copy">复制模板</button><button type="button" class="sf-secondary" id="sf-download">下载 TXT</button></div><p class="sf-feedback" id="sf-contrib-feedback" aria-live="polite"></p></details>
<a class="sf-quiet" href="guide.html#resources">完整逐份核验清单与既有搜索入口 →</a></section>'''

def contribution_text(slug,key=None):
    cfg=configurations()[slug]
    items=[label for k,label in CATEGORIES if cfg['resources'][k]['status']!='已整理' and (not key or k==key)]
    return '课程：'+cfg['title']+'\n资料类别：'+(' / '.join(items) or '勘误')+'\n学期/年份：\n教材版次（如适用）：\n章节与覆盖范围：\n来源与授权（公开出处/本人有权提供）：\n勘误或补充说明：\n注意：不含姓名、学号、联系方式或未授权原件。本站无在线收件端，此表仅为待提交登记。'

def portal(course):
    cfg,_=checked(course);s=course['study'];ms=s['modules'];qs=s['questions']
    design=mature_design(course['slug'])
    if design:
        return design.portal(course,cfg)
    rows=[]
    for i,m in enumerate(ms,1):
        n=sum(q['module_id']==m['id'] for q in qs)
        rows.append(f'<li><a href="guide.html#{e(m["id"])}"><span>{i:02d}</span><strong>{e(m["title"])}</strong><small>{len(m["points"])} 要点 · {n} 题</small><b aria-hidden="true">→</b></a></li>')
    tools=''.join(f'<a class="sf-entry" href="{e(x["href"])}"><strong>{e(x["title"])}</strong><small>{e(x["description"])}</small><b>→</b></a>' for x in s.get('local_tools',[]))
    titles=[f'{len(ms)} 个模块',f'{len(qs)} 道详解题',f'{len(s["source_review"])} 条来源记录']
    start=f'guide.html#{ms[0]["id"]}'
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(cfg["title"])} · 课程总目录</title><link rel="canonical" href="{OVERVIEW}"><link rel="icon" href="../../assets/favicon.svg">{nav_assets()}{js_asset()}</head><body data-course="{e(course["slug"])}" data-sf-page="portal"><main class="sf-portal" id="main">{nav(course['slug'])}
<section class="sf-hero" id="overview"><div class="sf-kicker">{e(cfg["subject_label"])} / 课程总览</div><h1>{e(cfg["title"])}</h1><p class="sf-subtitle">{e(cfg["subtitle"])}</p><p class="sf-stats">{" · ".join(titles)}</p><div class="sf-actions"><a class="sf-primary" href="{start}">从头开始学习 →</a><a class="sf-secondary" href="{SPRINT}">30 分钟急救</a><a class="sf-quiet" id="sf-resume" hidden href="{start}">继续上次学习 →</a></div></section>
<section class="sf-section sf-path"><p class="sf-kicker">01 / 推荐学习顺序</p><h2>读懂一节，再做一节</h2><p>{e(cfg["learning_hint"])}</p><ol class="sf-stages"><li><a href="{start}"><b>01</b><strong>学概念</strong><small>定义、条件和关系</small></a></li><li><a href="guide.html#example-{e(ms[0]["id"])}"><b>02</b><strong>跟例题</strong><small>逐步理解解法</small></a></li><li><a href="practice.html#{e(qs[0]["id"])}"><b>03</b><strong>自己作答</strong><small>题内解析、随时补知识</small></a></li><li><a href="practice.html?mode=review"><b>04</b><strong>错题复盘</strong><small>保留学习记录</small></a></li></ol><ol class="sf-modules">{"".join(rows)}</ol></section>
<section class="sf-section"><p class="sf-kicker">02 / 自由学习入口</p><h2>按目标查找内容</h2><div class="sf-entry-grid"><a class="sf-entry" href="guide.html#framework"><strong>完整讲义</strong><small>{len(ms)} 个知识模块</small><b>→</b></a><a class="sf-entry" href="practice.html"><strong>全部模拟与改编题</strong><small>{len(qs)} 道题 · 站内详解</small><b>→</b></a><a class="sf-entry" href="practice.html?mode=history"><strong>历年题型练习</strong><small>仅历史试卷来源的改编题，不冒充原卷</small><b>→</b></a><a class="sf-entry" href="practice.html?mode=review"><strong>错题复盘</strong><small>只在本机保存标记</small><b>→</b></a><a class="sf-entry" href="guide.html#six_hour"><strong>6 小时路线</strong><small>系统学习</small><b>→</b></a><a class="sf-entry" href="guide.html#ten_hour"><strong>10 小时路线</strong><small>全面复习</small><b>→</b></a>{tools}<a class="sf-entry" href="#contribute"><strong>勘误与补资料</strong><small>匿名登记模板，不自动上传</small><b>→</b></a></div></section>
{resource_section(course)}<footer class="sf-footer"><a href="../../">全部学科</a><span>学习进度与草稿只在当前浏览器。未提供原件上传通道。</span></footer></main></body></html>'''

def module_controls(study,index):
    m=study['modules'][index];items=[q for q in study['questions'] if q['module_id']==m['id']]
    links=''
    if items:links=f'<a class="sf-primary" href="practice.html?module={e(m["id"])}#{e(items[0]["id"])}">练本节 {len(items)} 题 →</a>'
    if index+1<len(study['modules']):links+=f'<a class="sf-secondary" href="#{e(study["modules"][index+1]["id"])}">下一节</a>'
    if index:links+=f'<a class="sf-quiet" href="#{e(study["modules"][index-1]["id"])}">上一节</a>'
    return '<div class="sf-actions sf-module-actions">'+links+'</div>'

def guide_enhance(course,content):
    s=course['study']; cfg,_=checked(course)
    start=content.index('<section class="hero">'); end=content.index('</section>',start)+len('</section>')
    intro=f'<section class="sf-hero sf-reader-hero"><div class="sf-kicker">学习 / 完整讲义</div><h1>{e(cfg["title"])} · 学习</h1><p>{e(s["overview"])}</p><p>{e(cfg["learning_hint"])}</p><div class="sf-actions"><a class="sf-primary" href="#{e(s["modules"][0]["id"])}">第一节开始 →</a><a class="sf-secondary" href="index.html#overview">课程总目录</a></div></section>'
    content=content[:start]+intro+content[end:]
    content=content.replace('<h2>NWU.icu 资料书架</h2>','<h2>NWU.icu 资料书架</h2><p>目录出处：<a href="https://nwu.icu/disk" target="_blank" rel="noopener noreferrer">NWU.icu 公共目录首页 ↗</a>。此处只列站内核验说明，不直达原件。</p>',1)
    content=content.replace('网页保留 NWU.icu 原始入口。','网页保留站内逐份来源说明与目录出处。')
    content=content.replace('<strong>资料处理：</strong>','<strong>过往资料台账：</strong>').replace('原文件保留在本地课程资料区；','本轮沿用已核验台账，不重发原件；')
    content=content.replace('<strong>资料核验：</strong>','<strong>过往资料核验：</strong>')
    design=mature_design(course['slug'])
    if design: content=design.guide_layout(content,s)
    return content+helpers(s)

def practice(course,shell):
    cfg,records=checked(course);s=course['study'];rows=[]
    from study_render import citations
    for index,q in enumerate(s['questions'],1):
        mid=q['module_id'];history=bool(set(q.get('source_ids',[]))&set(cfg['resources']['exams']['ids'])) and q['origin']=='adapted';origin='原资料改编' if q['origin']=='adapted' else '依据资料自编'
        rows.append(f'''<article class="practice-item study-question sf-question" id="{e(q["id"])}" data-question-type="{e(q.get("type","综合"))}" data-module="{e(mid)}" data-origin="{e(q["origin"])}" data-historical="{str(history).lower()}"><div class="sf-check"><input type="checkbox" id="check-{index}" data-check aria-label="标记第 {index} 题完成"><label for="check-{index}">完成</label></div><div><p class="sf-q-kicker">第 {index:02d} 题 / {len(s["questions"])} · {e(q.get("type","综合"))} · {e(q.get("difficulty","基础"))}</p><h3>{e(q["prompt"])}</h3><p class="sf-q-source">{origin} · {citations(q.get("source_ids",[]),records,"guide.html")}</p><label class="sf-draft-label" for="draft-{e(q["id"])}">先写自己的思路（可选）</label><textarea class="sf-draft" id="draft-{e(q["id"])}" rows="2" placeholder="写关键步骤或判断理由"></textarea><div class="sf-actions"><button class="sf-primary" type="button" data-sf-answer>展开答案与解析</button><button class="sf-secondary" type="button" data-sf-help="{e(mid)}">不会？原位补知识</button></div><details class="sf-answer"><summary>答案与解析</summary><p><strong>答案：</strong>{e(q["answer"])}</p><p><strong>解析：</strong>{e(q["explanation"])}</p></details><div class="sf-q-bottom"><button class="sf-quiet" type="button" data-sf-review aria-pressed="false">标记待复盘</button><button class="sf-quiet" type="button" data-sf-prev>上一题</button><button class="sf-secondary" type="button" data-sf-next>下一题 →</button></div></div></article>''')
    opts=''.join(f'<option value="{e(m["id"])}">{e(m["title"])}</option>' for m in s['modules'])
    content=f'''<section class="sf-hero sf-reader-hero"><p class="sf-kicker">练习 / 题内作答</p><h1>{e(cfg["title"])} · 自测</h1><p>先写思路，答案默认折叠，补知识不会离开本题。历史改编和原创练习保留来源区分。</p><div class="sf-actions"><a class="sf-secondary" href="index.html#overview">课程总目录</a><a class="sf-quiet" href="guide.html#framework">完整讲义</a></div></section><div class="practice-progress"><strong id="practice-complete">0 / {len(rows)} 题完成</strong><div class="progress-track"><div class="progress-fill"></div></div></div><section class="sf-filter" aria-label="练习筛选"><label>题目范围<select id="sf-mode"><option value="all">全部自测</option><option value="history">历年题型改编</option><option value="review">待复盘</option></select></label><label>章节<select id="sf-module"><option value="">全部章节</option>{opts}</select></label><p id="sf-filter-count" aria-live="polite"></p></section><div class="sf-empty" id="sf-quiz-empty" hidden>当前筛选没有题；可返回全部自测，或做题后标记待复盘。</div><section class="practice-list">{"".join(rows)}</section><details class="sf-practice-utility"><summary>打印 / 清空勾选</summary><button type="button" data-print class="btn ghost">打印题目</button><button type="button" id="practice-reset" class="btn ghost">清空完成勾选（不删除草稿）</button></details>{helpers(s)}'''
    design=mature_design(course['slug'])
    if design: content=design.practice_layout(content,s)
    return shell(title=f'{cfg["title"]} · 闭卷自测与解析',description=f'{len(rows)} 道题，题内解析，原位补知识',content=content,course_slug=course['slug'],practice=True)

def resource_row(course,path,featured=False,withheld_id=None):
    from pathlib import PurePosixPath
    from build_library import relative_folder
    cfg,records=checked(course)
    r=next(r for r in records.values() if r['source_path']==path)
    name=r["name"];folder=relative_folder(course,path)
    attr='data-featured-resource' if featured else 'data-resource'
    return f'<div class="resource-item" {attr}="{e(name+" "+folder)}"><span class="file-type">归档</span><div class="resource-name">{e(name)}<small>{e(folder or "课程根目录")} · 仅显示核验范围</small></div><a class="resource-link" href="#src-{e(r["id"])}">本站说明</a></div>'
