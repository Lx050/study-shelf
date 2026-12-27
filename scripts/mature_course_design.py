"""Shared opt-in presentation for mature courses. Course content and flows remain independent."""
from course_flow import e, resource_section, nav_assets, js_asset, OVERVIEW, SPRINT

def navigation(cfg, icon):
    return f'''<a class="skip-link" href="#main">跳到正文</a><nav class="sf-nav mc-nav" aria-label="课程导航"><div class="mc-nav-inner"><a class="sf-brand" href="{OVERVIEW}">{icon}<strong>{e(cfg["title"])}</strong></a><div class="sf-tabs"><a href="{OVERVIEW}">课程总目录</a><a href="guide.html#foundation">零基础入门</a><a href="guide.html#framework">完整讲义</a><a href="practice.html">题型练习</a><a href="{SPRINT}">30 分钟</a></div><a class="sf-back-shelf" href="../../">‹ 复习书架</a></div></nav>'''

def door(mark,title,sub,link,tone='green'):
    return f'<a class="mc-door" data-tone="{tone}" href="{e(link)}"><span class="mc-mark" aria-hidden="true">{e(mark)}</span><span class="mc-copy"><strong>{e(title)}</strong><small>{e(sub)}</small></span><b aria-hidden="true">→</b></a>'

def group(number,title,buttons,extra=''):
    return f'<section class="mc-door-group {extra}"><h2><b>{number}</b> {e(title)}</h2><div class="mc-doors">{buttons}</div></section>'

def portal(course,cfg,hero,icons,groups):
    s=course['study'];ms=s['modules'];qs=s['questions']
    intro,exams,extras = [group(str(i).zfill(2), label, ''.join(door(*args) for args in links)) for i,(label,links) in enumerate(groups,1)]
    start=f'guide.html#{ms[0]["id"]}'
    first_question=f'practice.html#{qs[0]["id"]}'
    chapters=''.join(f'<li><a href="guide.html#{e(m["id"])}"><span>{i:02d}</span><strong>{e(m["title"])}</strong><small>{len(m["points"])} 要点 · {sum(q["module_id"]==m["id"] for q in qs)} 题</small><b>→</b></a></li>' for i,m in enumerate(ms,1))
    return f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(cfg["title"])} · 课程总目录</title><link rel="canonical" href="{OVERVIEW}"><link rel="icon" href="../../assets/favicon.svg">{nav_assets(course['slug'])}{js_asset(course["slug"])}</head><body data-course="{e(course["slug"])}" data-sf-page="portal">{navigation(cfg,icons)}<main class="sf-portal mc-portal" id="main">
<div class="mc-crumb"><span>{e(cfg["subject_label"])} / 课程总目录</span><span><a href="guide.html#six_hour">6 小时</a> · <a href="guide.html#ten_hour">10 小时计划 ↗</a></span></div>
<section class="mc-hero" id="overview">{hero}<div class="mc-hero-copy"><span class="mc-eyebrow">{e(cfg["hero_label"])}</span><h1>{e(cfg["title"])}</h1><p>{e(cfg["hero_subtitle"])}</p><div class="mc-hero-actions"><a class="sf-primary mc-learn" href="{start}">从头开始学习 <b>→</b></a><a class="mc-rush" href="{SPRINT}"><span>◷</span>30 分钟急救 <b>→</b></a></div></div></section>
<div class="mc-path"><div><strong>建议顺序</strong><small>{len(ms)} 章 · {len(qs)} 题 · {len(s["source_review"])} 条来源</small></div><ol><li><a href="guide.html#foundation">先懂概念</a></li><li><a href="guide.html#example-{e(ms[0]["id"])}">跟例题</a></li><li><a href="{first_question}">闭卷小测</a></li><li><a href="practice.html?mode=review">查漏补缺</a></li></ol></div>
<a class="mc-resume sf-quiet" id="sf-resume" href="{start}" hidden>继续上次学习 →</a>
{intro}{exams}{extras}
<section class="mc-detail" id="chapters"><p class="mc-eyebrow">CONTENTS / {len(ms)} 章</p><h2>章节索引</h2><p>按章直达。完成一节例题，再练本节题目。</p><ol class="sf-modules">{chapters}</ol></section>
{resource_section(course)}<footer class="sf-footer"><a href="../../">全部学科</a><span>学习草稿、勾选与复盘标记仅保留在当前浏览器。不自动提交资料。</span></footer></main></body></html>'''


def chapter_menu(study):
    chapters=''.join(f'<li><a href="#{e(m["id"])}"><span>{i:02d}</span>{e(m["title"])}</a></li>' for i,m in enumerate(study["modules"],1))
    return f'<details class="mc-chapter-menu" open><summary>章节导航 · {len(study["modules"])} 章</summary><ol>{chapters}</ol></details>'

def reader_layout(content,study,primer):
    anchor='<section class="section" id="framework">'
    if anchor not in content: raise ValueError("Missing reader framework")
    return content.replace(anchor,primer+chapter_menu(study)+anchor,1)

def question_layout(content,note):
    return content.replace('<div class="practice-progress">',f'<p class="mc-practice-note">{e(note)}</p><div class="practice-progress">',1)
