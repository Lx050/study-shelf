"""Static HCI reader: renders the checked public-source data, never opens course originals."""
from html import escape as enc
S = "human-computer-interaction"

def e(s): return enc(str(s),quote=True)
def refs(ids, cross=False):
    return ' · '.join(f'<a href="{("guide.html" if cross else "")}#src-{e(i)}">{e(i)}</a>' for i in ids)
def nav(): return '<nav class="site-nav" aria-label="主导航"><div class="nav-inner"><a class="brand" href="./index.html#overview">人机<span>交互</span></a><div class="nav-links"><a href="../../">复习书架</a><a href="./lab.html">实验台</a></div></div></nav>'
def head(title,route,body,rev=''):
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)} · 复习书架</title><meta name="description" content="从虚构图书馆自助机出发，学习人机交互。8讲、40道原创题和3项站内实验，不涉及原卷内容。"><link rel="canonical" href="https://maniforld.com/study-shelf/courses/human-computer-interaction/{route}.html"><link rel="icon" href="../../assets/favicon.svg"><link rel="stylesheet" href="../../assets/library.css">
<script defer src="../../assets/course-flow.js?v=1"></script><link rel="stylesheet" href="../../assets/hci-return.css"><style>p,li{{overflow-wrap:anywhere}}.sourceline{{margin-top:.7rem;font-size:.84em;color:#40564b}}.source-card{{padding:1rem 0;border-top:1px solid #c8cfc5}}.source-card a{{text-decoration:underline}}.route-list li{{margin:.66rem 0}}.hci-diagram{{border:1px solid #b7c8b8;border-radius:12px;padding:1rem;margin:1rem 0;background:#f3f7f1;line-height:1.8}}.hci-diagram span{{display:inline-block;padding:0 .4rem;border:1px solid #9cb19f;border-radius:4px;background:#fff}}header h1{{overflow-wrap:normal}}.toc{{flex-wrap:wrap}}:focus-visible{{outline:3px solid #8d3e19;outline-offset:2px}}.topic-grid,.deep-notes{{min-width:0}}.resource-list li{{overflow-wrap:anywhere}}</style></head>
<body data-course="{S}"{rev}><a class="skip-link" href="#main">跳到正文</a>{nav()}<main id="main" class="container">{body}<footer class="section"><a href="index.html#overview">人机交互课程首页</a> · <a href="../../">全部学科</a></footer></main><script src="../../assets/library.js?v=practice-revision-1"></script></body></html>'''
def guide(s,l):
    titles={m['id']:m['title'] for m in s['modules']}
    parts=['<header class="hero"><div><div class="eyebrow">学院专业课 · 公开一手网页 / 原创学习单元</div><h1>人机交互</h1><p>'+e(s['overview'])+'</p><div class="actions"><a class="btn" href="#rush">30 分钟急救</a><a class="btn secondary" href="#framework">完整讲义</a><a class="btn secondary" href="lab.html">打开实验台</a><a class="btn ghost" href="practice.html">闭卷自测</a></div></div><aside class="hero-meta"><div class="metric"><strong>8</strong><span>讲</span></div><div class="metric"><strong>40</strong><span>原创自测</span></div><div class="metric"><strong>3</strong><span>站内小实验</span></div></aside></header>',
    '<div class="notice"><strong>这门课的依据：</strong>'+e(s['source_notice'])+'</div>',
    '<nav class="toc" aria-label="本页目录"><a href="#framework">八讲</a><a href="#rush">30分钟</a><a href="#six_hour">6小时</a><a href="#ten_hour">10小时</a><a href="#formulas">公式</a><a href="#glossary">术语</a><a href="#resources">来源与目录</a></nav>',
    '<section id="framework" class="section"><div class="step-label">01 / 学习单元</div><h2>从借一本书开始</h2><ol class="route-list">'+''.join(f'<li><a href="#{e(i)}">{e(t)}</a></li>' for i,t in titles.items())+'</ol><div class="deep-notes">']
    diagrams={'m01':'<span>读者目标</span> → <span>执行动作</span> → <span>核对新日期</span>','m03':'<span>起点</span> ── 距离 D ──► <span>目标中心</span>；W 是整个可点击区域的宽，不是距离剩余量。','m04':'<span>已提交</span> → <span>等回执</span> → 已确认成功 / 明确未成功 / 结果未知 → <span>未知时先查记录</span>','m07':'<span>事实：三次点开设置</span> → <span>假设：以为柜位是个人偏好</span> → <span>追问并再验证</span>'}
    for ix,m in enumerate(s['modules'],1):
        eg=m['worked_example']; mid=m['id']
        parts+= [f'<article id="{mid}" class="study-module note-card"><div class="note-title"><span>{ix:02d}</span><h3>{e(m["title"])}</h3></div><div class="note-body"><p>{e(m["summary"])}</p>',
                 (f'<div class="hci-diagram">{diagrams[mid]}</div>' if mid in diagrams else ''),'<ol>'+''.join(f'<li><strong>{e(p["title"])}：</strong>{e(p["detail"])}</li>' for p in m['points'])+'</ol>',
                 '<h4>避开两个误区</h4><ul>'+''.join(f'<li>{e(p)}</li>' for p in m['pitfalls'])+'</ul>',
                 f'<details><summary>原创例题：{e(eg["prompt"])}</summary><p><strong>一步步做：</strong>{e(eg["solution"])}</p><p><strong>答案：</strong>{e(eg["answer"])}</p></details><p class="sourceline">概念参照（案例自编）：{refs(eg["source_ids"])} · <a href="practice.html#check-{(ix-1)*5+1}">这一讲的5道题</a></p></div></article>']
    parts+=['</div></section><section id="local-tools" class="section"><div class="step-label">02 / 动手实验</div><h2>图书馆自助机实验台</h2><p>先猜宽度改变后的预测时间，再体验一次丢失回执，最后核算独立完成与受提示完成。</p><a class="btn" href="lab.html">在站内开始</a></section>',
    '<section id="formulas" class="section"><h2>公式、符号与边界</h2><div class="topic-grid">'+''.join(f'<article class="topic-card"><h3>{e(f["name"])}</h3><p><strong>{e(f["expression"])}</strong></p><p>{e(f["meaning"])}</p><p>条件：{e(f["conditions"])}</p></article>' for f in s['formulas'])+'</div></section>',
    '<section id="glossary" class="section"><h2>核心术语</h2><div class="topic-grid">'+''.join(f'<article class="topic-card"><h3>{e(x["term"])}</h3><p>{e(x["definition"])}</p></article>' for x in s['glossary'])+'</div></section>']
    for key,title in [('rush','30 分钟急救'),('six_hour','6 小时系统复习'),('ten_hour','10 小时完整复习')]:
        parts+=[f'<section class="section" id="{key}">'+('<span id="sprint"></span>' if key=='rush' else '')+f'<div class="step-label">学习路径</div><h2>{title}</h2><ol class="route-list">']
        for v in s['plans'][key]:
            jumps=' · '.join(f'<a href="#{e(i)}">第{int(i[1:])}讲</a>' for i in v['module_ids'])
            parts+=[f'<li><strong>{e(v["minutes"])}分钟 / {e(v["title"])}</strong><p>{e(v["action"])}<br>{jumps}</p></li>']
        parts+=['</ol></section>']
    parts+=['<section id="resources" class="section"><h2>来源与核验范围</h2><p>下列是本课实读的一手文章或机构指南。点击标题可延伸阅读；做题与理解案例不需要离开本站。所有书名、人数、日期和测试结果均为说明问题而自设。</p>']
    for r in s['primary_sources']:
        parts+=[f'<article class="source-card" id="src-{e(r["id"])}"><strong><a href="{e(r["url"])}" rel="noopener noreferrer">{e(r["title"])}</a></strong><p>{e(r["note"])}</p></article>']
    parts+=['<h3>原书架的四项目录</h3><p>目录来源：<a href="https://nwu.icu/disk" rel="noopener noreferrer">NWU.icu 公共目录</a>。以下只核对名称，不提供原件链接，不是本课试题依据。</p><label for="resource-search">按目录题名筛选</label> <input type="search" id="resource-search"><span id="resource-visible-count">4 / 4 份</span><details id="all-resources" open><summary>查看或收拢四项目录</summary><ul class="resource-list">']
    for r in l['records']: parts+=[f'<li data-resource="{e(r["name"])}">{e(r["name"])} · 仅目录</li>']
    parts+=['</ul></details><p class="resource-empty">没有匹配条目。</p></section><a href="practice.html" class="btn">开始40道原创自测</a>']
    return head('人机交互 · 八讲', 'guide',''.join(parts))
def practice(s):
    ps=['<header class="hero"><div><div class="eyebrow">人机交互 / 40 道原创自测</div><h1>闭卷做，再核对</h1><p>每五题对应一讲。用纸或自己的笔记先写下答案，再打开解析，不必下载试卷。勾选只保存在当前浏览器。</p><div class="actions"><a class="btn" href="guide.html">返回精编讲义</a><a href="lab.html" class="btn secondary">动手实验</a><button data-print class="btn ghost">打印</button><button class="btn ghost" id="practice-reset">清除勾选</button></div></div></header><div class="practice-progress"><strong id="practice-complete">0 / 40 项完成</strong><div class="progress-track"><div class="progress-fill"></div></div></div><section class="practice-list">']
    for ix,q in enumerate(s['questions'],1):
        ps+=[f'<article class="practice-item study-question" id="{q["id"]}"><input id="check-{ix}" aria-label="标记第{ix}题完成" type="checkbox" data-check><div><h3><label for="check-{ix}">{ix:02d}. [{e(q["type"])}] {e(q["prompt"])}</label></h3><p>本站原创 · <a href="guide.html#{e(q["module_id"])}">回第{int(q["module_id"][1:])}讲</a></p><details><summary>核对答案与解析</summary><p><strong>答案：</strong>{e(q["answer"])}</p><p><strong>解析：</strong>{e(q["explanation"])}</p><p class="sourceline">概念参照：{refs(q["source_ids"],True)}</p></details></div></article>']
    return head('人机交互 · 原创自测','practice',''.join(ps)+'</section>',f' data-practice-revision="{e(s["practice_revision"])}"')
