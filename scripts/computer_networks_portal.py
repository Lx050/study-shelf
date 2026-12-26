"""Course-specific portal: a stable, explicit front door for the expanded network reader."""
from html import escape
from pathlib import Path

OVERVIEW = 'index.html?v=network-flow-3#overview'
SPRINT = 'homework.html?v=network-flow-3#rush'
HOME = 'index.html#overview'
# Label, direct destination, explanatory hint, compact badge, color family.
GROUPS = (
    ('01', '本期学习 · 建议按顺序', (
        ('零基础入门', 'homework.html#start/learn', '从五层分工、符号和单位开始', '入门', 'green'),
        ('本期作业逐题精讲', 'homework.html#tasks', '16 道作业 · 逐步推导', '16', 'green'),
        ('本期闭卷自测', 'homework.html#quiz', '50 道配套题 · 错题重练', '50', 'green'),
    )),
    ('02', '系统复习与历年题', (
        ('完整讲义', 'guide.html#framework', '10 个模块 · 81 个核心要点', '10', 'blue'),
        ('历年考点与题型', 'past-exams.html#historical-questions', '历史考点 · 24 道原创变式', '24', 'amber'),
        ('全课程综合自测', 'practice.html', '原有 45 道 · 答案与解析', '45', 'blue'),
    )),
    ('03', '动手实验与知识补强', (
        ('动手演算', 'homework.html#labs', '12 组 · 输入参数与步骤', '12', 'green'),
        ('协议原理演示', 'protocol-lab.html#scenario', '27 种 · 可步进教学模型', '27', 'blue'),
        ('旧版知识补强', 'protocol-lab.html#all-topics', '9 组专题 · 对应讲义模块', '09', 'amber'),
        ('资料覆盖矩阵', 'source-audit.html', '56 份 · 逐件核验与学习路径', '56', 'neutral'),
    )),
)
SHORTCUTS = (
    ('30 分钟急救', SPRINT),
    ('6 小时计划', 'guide.html#six_hour'),
    ('10 小时计划', 'guide.html#ten_hour'),
    ('公式速查', 'guide.html#formulas'),
    ('术语速查', 'guide.html#glossary'),
    ('原有资料索引', 'guide.html#resources'),
)
ICON = '<svg viewBox="0 0 40 40" width="36" height="36" aria-hidden="true" focusable="false"><rect width="40" height="40" rx="11" fill="#135e50"/><path d="M9 13L30 25M9 13L12 29L27 9L30 25" stroke="#b0dfcc" stroke-width="1.8" fill="none"/><g fill="#fff"><circle cx="9" cy="13" r="3.4"/><circle cx="12" cy="29" r="3.4"/><circle cx="30" cy="25" r="3.4"/></g><circle cx="27" cy="9" r="3.4" fill="#f7c283"/></svg>'
ARROW='<svg class="door-arrow" viewBox="0 0 24 24" width="21" height="21" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12h14m-6-6 6 6-6 6"/></svg>'

def nav():
    return f'<a class="skip-link" href="#main">跳到正文</a><nav class="site-nav cn-nav" aria-label="计算机网络主导航"><div class="nav-inner"><a class="brand cn-brand" href="{HOME}" aria-label="计算机网络课程总目录" title="返回课程总目录">{ICON}<strong>计算机网络</strong></a><div class="nav-links"><a href="{HOME}">课程总目录</a><a href="{SPRINT}">30 分钟急救</a><a href="../../">复习书架</a></div></div></nav>'

def search_topics():
    return [[title, href.split('/learn')[0]] for _, _, rows in GROUPS for title, href, *_ in rows] + [list(s) for s in SHORTCUTS]

def portal():
    groups = []
    for number, label, rows in GROUPS:
        cards = []
        for title, href, hint, badge, tone in rows:
            cards.append(f'<a class="door" data-tone="{tone}" href="{escape(href, quote=True)}"><span class="door-mark" aria-hidden="true">{escape(badge)}</span><span class="door-copy"><strong>{escape(title)}</strong><small>{escape(hint)}</small></span>{ARROW}</a>')
        groups.append(f'<section class="door-group" aria-labelledby="group-{number}"><h2 id="group-{number}"><span>{number}</span>{escape(label)}</h2><div class="doors">{"".join(cards)}</div></section>')
    shortcuts = ''.join(f'<a href="{escape(href, quote=True)}">{escape(title)}</a>' for title, href in SHORTCUTS[1:])
    # A network graph rather than the DSP waveform; individual paths are subject-specific.
    hero = '<svg class="network-graph" viewBox="0 0 560 240" aria-hidden="true" fill="none"><g stroke="#8ad9c2" stroke-width="1.4" opacity=".3"><path d="M12 120 105 34 206 62 295 27 397 77 530 37M105 34 118 157 206 62 278 167 397 77 433 174 530 37M12 120 118 157 206 217 278 167 365 220 433 174 546 200M118 157 278 167 295 27 433 174M206 62 365 220M397 77 546 200"/></g><path d="M12 120 118 157 206 62 278 167 397 77 530 37" stroke="#d1ecda" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><g fill="#9edfc8"><circle cx="105" cy="34" r="4"/><circle cx="295" cy="27" r="4"/><circle cx="206" cy="217" r="4"/><circle cx="365" cy="220" r="4"/><circle cx="433" cy="174" r="4"/><circle cx="546" cy="200" r="4"/></g><g fill="#fbd5a1" stroke="#1b5349" stroke-width="3"><circle cx="12" cy="120" r="6"/><circle cx="118" cy="157" r="6"/><circle cx="206" cy="62" r="6"/><circle cx="278" cy="167" r="6"/><circle cx="397" cy="77" r="6"/><circle cx="530" cy="37" r="6"/></g></svg>'
    return f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><meta name="theme-color" content="#f6f7f3"><title>计算机网络 · 课程总目录</title><meta name="description" content="计算机网络课程总目录：30分钟急救、零基础、完整讲义、本期作业、历年题型、自测、实验及56份资料覆盖。"><link rel="canonical" href="https://maniforld.com/study-shelf/courses/computer-networks/index.html"><link rel="icon" href="../../assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="course-nav.css?v=network-flow-3"><link rel="stylesheet" href="portal.css?v=network-flow-3"></head>
<body class="course-portal"><a class="skip-link" href="#overview">跳到课程总目录</a>
<header class="portal-header"><div><a class="cn-brand" href="{HOME}" aria-label="计算机网络课程总目录">{ICON}<strong>计算机网络</strong></a><span class="portal-current">课程总目录</span><a class="shelf-link" href="../../" aria-label="返回复习书架">‹ 复习书架</a></div></header>
<main id="overview"><div class="portal-note"><span>计算机与软件 / 课程总目录</span><div><a href="guide.html#six_hour">6 小时</a> · <a href="guide.html#ten_hour">10 小时计划</a></div></div>
<section class="door-hero"><div><span class="hero-label">COMPUTER NETWORKS</span><h1>计算机网络</h1><p>从零开始，先做本期，再按历年题型补强。</p><div class="hero-actions"><a class="learn-banner" id="learn-start" href="homework.html?v=network-flow-3#start/learn"><strong>从头开始学习</strong>{ARROW}</a><a class="rush-banner" href="{SPRINT}"><span aria-hidden="true">◷</span><strong>30 分钟急救</strong>{ARROW}</a></div></div>{hero}</section>
<section class="path-intro" aria-label="建议学习步骤"><div><strong>建议顺序</strong><small>任选入口也可以，不会锁定章节。</small></div><ol><li>先懂概念</li><li>做题看解析</li><li>本期自测</li><li>历年补强</li></ol></section><div class="resume-card" id="resume-card" hidden><div><b>继续上次学习</b><small id="resume-title"></small></div><a id="resume-link" href="homework.html#start">继续 →</a></div>{"".join(groups)}
<div class="portal-utils" aria-label="便捷工具">{shortcuts}</div>
<p class="portal-foot">本期重点是第六版前五章及16道作业。历史卷与旧资料只作补强，站内可独立完成学习；56项核验不等同于原动画完整复刻。学习记录仅保存在当前浏览器。</p>
</main><script src="course-portal.js?v=network-flow-3"></script></body></html>
"""
