#!/usr/bin/env python3
"""Build Study Shelf's static multi-subject library from the NWU.icu public sitemap."""
from __future__ import annotations

import argparse
import exam_portal
import hashlib
import html
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import quote

from shelf_index import build_index, compact, digest, IDENTIFIER
from course_config import (
    CATEGORY_LABELS, DEEP_NOTES, EXCLUDE_NAMES, EXTERNAL, SLUG_BY_NAME,
    TITLE_BY_SLUG, TOPICS, VERIFIED_EXTRACTIONS,
)

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SITEMAP = ROOT / 'data' / 'nwu-sitemap.xml'
FILE_EXTENSIONS = {
    '.pdf', '.doc', '.docx', '.ppt', '.pptx', '.xls', '.xlsx', '.txt', '.md',
    '.zip', '.rar', '.7z', '.jpg', '.jpeg', '.png', '.gif', '.html', '.htm',
    '.swf', '.tmp', '.json', '.csv', '.epub', '.mobi', '.mp3', '.mp4', '.djvu', '.caj',
}
MANUAL = ROOT / 'data' / 'manual'
MANIFEST = ROOT / 'data' / 'library-manifest.json'


# Completed study units sourced outside the 150 NWU course directories. They remain
# visible as supplements rather than being mislabeled as members of those 150 courses.
SUPPLEMENTAL = [
    {
        'slug': 'automatic-control', 'title': '自动控制原理', 'short': '自控',
        'category': '补充精编', 'college': '信息科学技术学院（软件学院）',
    },
    {
        'slug': 'graduation-thesis', 'title': '毕业论文（设计）', 'short': '毕业论文',
        'category': '补充精编', 'college': '公共学习资料',
    },
]


def is_file(path: str) -> bool:
    return PurePosixPath(path).suffix.lower() in FILE_EXTENSIONS


def source_paths(xml_path: Path) -> list[str]:
    ns = '{http://www.sitemaps.org/schemas/sitemap/0.9}'
    root = ET.parse(xml_path).getroot()
    paths = []
    for node in root:
        location = node.find(ns + 'loc')
        if location is None or not location.text:
            continue
        from urllib.parse import unquote, urlparse
        path = unquote(urlparse(location.text).path)
        if path == '/disk':
            paths.append('/')
        elif path.startswith('/disk/'):
            paths.append(path[5:])
    return sorted(set(paths))


def basic_slug(name: str) -> str:
    if name in SLUG_BY_NAME:
        return SLUG_BY_NAME[name]
    from pypinyin import lazy_pinyin
    value = '-'.join(lazy_pinyin(name.lower())).replace('c++', 'cpp').replace('c#', 'csharp')
    value = re.sub(r'[^a-z0-9]+', '-', value).strip('-')
    return value or 'course-' + hashlib.sha1(name.encode()).hexdigest()[:8]


def build_courses(paths: list[str], selected=None, known_study=()) -> list[dict]:
    # Index parent directories once instead of rescanning every file per course.
    candidates = []
    files_by_folder = {}
    reserved = {p.stem for p in MANUAL.glob('*.json')}
    for path in paths:
        if is_file(path):
            for parent in PurePosixPath(path).parents:
                files_by_folder.setdefault(str(parent), []).append(path)
    for path in paths:
        if not path.startswith('/') or is_file(path):
            continue
        parts = path.strip('/').split('/') if path != '/' else []
        if not parts:
            continue
        top = parts[0]
        if top in {'【1】中国特色课程(毛概马原)', '【2】全校基本课程(高数计算机语文)', '【5】通识选修'} and len(parts) == 2:
            candidates.append(path)
        elif top == '【3】学院课程' and len(parts) == 3:
            candidates.append(path)
    candidates.append('/【4】英语四六级')

    merged = {}
    for source in sorted(set(candidates)):
        name = PurePosixPath(source).name
        if name in EXCLUDE_NAMES:
            continue
        slug = 'cet' if source == '/【4】英语四六级' else basic_slug(name)
        if slug in reserved:
            continue
        parts = source.strip('/').split('/')
        top = parts[0]
        college = parts[1] if top == '【3】学院课程' and len(parts) > 2 else CATEGORY_LABELS.get(top, top)
        category = CATEGORY_LABELS.get(top, top)
        files = files_by_folder.get(source, [])
        if not files:
            continue
        course = merged.setdefault(slug, {
            'slug': slug, 'title': TITLE_BY_SLUG.get(slug, '大学英语四六级' if slug == 'cet' else name),
            'short': TITLE_BY_SLUG.get(slug, name), 'source_paths': [], 'categories': set(),
            'colleges': set(), 'files': [],
        })
        course['source_paths'].append(source)
        course['categories'].add(category)
        course['colleges'].add(college)
        course['files'].extend(files)

    result = []
    for course in merged.values():
        course['files'] = sorted(set(course['files']))
        course['source_paths'] = sorted(set(course['source_paths']))
        course['category'] = ' / '.join(sorted(course.pop('categories')))
        course['college'] = '、'.join(sorted(course.pop('colleges')))
        course['topics'] = list(TOPICS.get(course['slug'], []))
        if course['slug'] == 'cet':
            course['topics'] = ['词汇与语法', '听力', '阅读', '写作', '翻译', '真题复盘']
        course['deep_notes'] = DEEP_NOTES.get(course['slug'], [])
        course['external'] = EXTERNAL.get(course['slug'], [])
        course['study'] = study_for(course['slug'], selected, known_study)
        course['status'] = 'full-guide' if course['study'] or course['deep_notes'] else ('guided' if course['topics'] else 'resource-guide')
        course['minutes'] = 600 if course['study'] else min(120, 25 + len(course['files']) * 2)
        result.append(course)
    return sorted(result, key=lambda c: (c['category'], c['college'], c['title']))


def study_for(slug, selected, known_study):
    if selected and slug not in selected:
        # Only the status is needed to calculate shared totals. Never render this placeholder.
        return slug in known_study
    path = ROOT / 'courses' / slug / 'study.json'
    if path.is_file():
        return json.loads(path.read_text(encoding='utf-8'))
    if slug in known_study:
        raise ValueError(f'{slug}: missing tracked study.json. Check sparse checkout before building.')
    return None


def build_supplemental_courses(selected, previous) -> list[dict]:
    result = []
    for item in SUPPLEMENTAL:
        slug = item['slug']
        study = study_for(slug, selected, previous.get('study_courses', []))
        if not study:
            raise ValueError(f'Supplemental course is incomplete: {slug}')
        if selected and slug not in selected:
            files = previous['supplemental_paths'][slug]
        else:
            ledger_path = ROOT / 'data' / 'course-materials' / f'{slug}.json'
            ledger = json.loads(ledger_path.read_text(encoding='utf-8'))
            files = [record['source_path'] for record in ledger['records']]
        source_paths = sorted({str(PurePosixPath(path).parent) for path in files})
        course = {
            **item, 'source_paths': source_paths, 'files': files,
            'topics': list(TOPICS.get(slug, [])), 'deep_notes': DEEP_NOTES.get(slug, []),
            'external': EXTERNAL.get(slug, []), 'study': study,
            'status': 'full-guide', 'minutes': 600,
        }
        result.append(course)
    return result


def resource_url(path: str) -> str:
    return 'https://nwu.icu/disk' + quote(path, safe="/!~*'()")


def resource_name(path: str) -> str:
    return PurePosixPath(path).name


def relative_folder(course: dict, path: str) -> str:
    roots = sorted(course['source_paths'], key=len, reverse=True)
    for root in roots:
        if path.startswith(root.rstrip('/') + '/'):
            relative = path[len(root.rstrip('/')) + 1:]
            parent = str(PurePosixPath(relative).parent)
            return '' if parent == '.' else parent
    return str(PurePosixPath(path).parent)


def score_resource(path: str) -> tuple:
    name = resource_name(path).lower()
    ext = PurePosixPath(path).suffix.lower()
    score = 0
    for word, value in [('复习', 12), ('重点', 11), ('提纲', 11), ('知识点', 10), ('讲义', 10), ('笔记', 9), ('公式', 8), ('考点', 8), ('整理', 5), ('课件', 3), ('试题', 2), ('试卷', 2), ('答案', -1)]:
        if word in name:
            score += value
    score += {'.pdf': 7, '.docx': 6, '.doc': 5, '.txt': 5, '.md': 5, '.pptx': 3, '.ppt': 3, '.jpg': 1, '.png': 1}.get(ext, -7)
    if 'web capture' in name:
        score -= 12
    return (-score, path)


def e(value) -> str:
    return html.escape(str(value), quote=True)


def resource_row(course: dict, path: str, featured: bool = False, withheld_id: str | None = None) -> str:
    from course_flow import enabled, resource_row as flow_row
    if enabled(course['slug']):
        return flow_row(course, path, featured, withheld_id)
    name = resource_name(path)
    ext = PurePosixPath(path).suffix.lstrip('.').upper() or '文件'
    folder = relative_folder(course, path)
    attribute = 'data-featured-resource' if featured else 'data-resource'
    if withheld_id:
        return (f'<div class="resource-item" {attribute}="{e(name + " " + folder)}"><span class="file-type">归档</span>'
                f'<div class="resource-name">{e(name)}<small>仅保留核验记录，不提供原件链接</small></div>'
                f'<a class="resource-link" href="#src-{e(withheld_id)}">本站说明</a></div>')
    return f'''<div class="resource-item" {attribute}="{e(name + ' ' + folder)}">
      <span class="file-type">{e(ext)}</span>
      <div class="resource-name"><a href="{e(resource_url(path))}" target="_blank" rel="noopener noreferrer">{e(name)}</a><small>{e(folder or '课程根目录')} · NWU.icu 原文件</small></div>
      <a class="resource-link" href="{e(resource_url(path))}" target="_blank" rel="noopener noreferrer">查看原文件 ↗</a>
    </div>'''


def nav(course_slug: str = '') -> str:
    if course_slug in exam_portal.SLUGS:
        return exam_portal.nav(course_slug)
    if course_slug == 'computer-networks':
        from computer_networks_portal import nav as network_nav
        return network_nav()
    from course_flow import enabled, nav as flow_nav
    if enabled(course_slug):
        return flow_nav(course_slug)
    prefix = '../../' if course_slug else './'
    return f'''<a class="skip-link" href="#main">跳到正文</a><nav class="site-nav" aria-label="主导航"><div class="nav-inner">
      <a class="brand" href="{prefix}">study<span>shelf</span></a>
      <div class="nav-links"><a href="{prefix}">复习书架</a><a href="{prefix}library-sources.html">全站来源</a></div>
    </div></nav>'''


def footer(course_slug: str = '') -> str:
    prefix = '../../' if course_slug else './'
    return f'''<footer class="footer"><div class="footer-inner"><span>study-shelf · 把公开资料整理成可执行的复习路径</span><a href="{prefix}">全部学科</a><a href="{prefix}library-sources.html">来源与边界</a></div></footer>'''


def shell(*, title: str, description: str, content: str, course_slug: str = '', practice: bool = False) -> str:
    prefix = '../../' if course_slug else './'
    canonical = f'https://maniforld.com/study-shelf/courses/{course_slug}/{"practice" if practice else "guide"}.html' if course_slug else 'https://maniforld.com/study-shelf/library-sources.html'
    network_css = '<link rel="stylesheet" href="course-nav.css?v=network-flow-3">' if course_slug == 'computer-networks' else ''
    if course_slug in exam_portal.SLUGS:
        network_css = exam_portal.NAV_STYLE
    network_js = '<script src="course-context.js?v=network-flow-3" defer></script>' if course_slug == 'computer-networks' else ''
    from course_flow import enabled, nav_assets, js_asset
    if enabled(course_slug):
        network_css = nav_assets(course_slug)
        network_js = js_asset(course_slug)
    data = f' data-course="{e(course_slug)}"' if course_slug else ''
    return f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{e(title)}</title><meta name="description" content="{e(description)}"><link rel="canonical" href="{e(canonical)}">
<meta name="theme-color" content="#f7f6f2"><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}assets/library.css">{network_css}</head>
<body{data}>{nav(course_slug)}<main id="main" class="container">{content}{footer(course_slug)}</main><script src="{prefix}assets/library.js"></script>{network_js}</body></html>'''


def guide(course: dict) -> str:
    slug = course['slug']
    files = course['files']
    if course.get('study'):
        if slug == 'human-computer-interaction' and course['study'].get('source_mode') == 'primary-web-original':
            from hci_web_reader import guide as hci_guide
            ledger = json.loads((ROOT / 'data/course-materials' / (slug + '.json')).read_text())
            return hci_guide(course['study'], ledger) + '\n'
        from study_render import render_guide
        return render_guide(course, shell, resource_row, score_resource)
    deep = course['deep_notes']
    topics = course['topics']
    featured = sorted(files, key=score_resource)[:8]
    kind = '精编复习提纲' if deep else ('课程知识框架' if topics else '全量资料导读')
    description = f'{course["title"]}：{kind}，整理 NWU.icu 的 {len(files)} 份公开资料，附 30 分钟冲刺路径与自测。'
    location = course['college']
    hero = f'''<section class="hero"><div><div class="eyebrow">{e(course['category'])} · {e(kind)}</div>
      <h1>{e(course['title'])}</h1><p>{e(description)}</p>
      <div class="actions"><a class="btn" href="#resources">打开资料书架</a><a class="btn secondary" href="./practice.html">开始自测</a><a class="btn ghost" href="../../">全部学科</a></div></div>
      <aside class="hero-meta" aria-label="课程概况"><div class="metric"><strong>{len(files)}</strong><span>NWU.icu 原资料</span></div><div class="metric"><strong>{len(deep) if deep else len(topics) if topics else min(8, len(files))}</strong><span>{'精编模块' if deep else '核心主题' if topics else '优先阅读线索'}</span></div><div class="metric"><strong>30</strong><span>分钟启动冲刺</span></div></aside></section>
      <div class="notice"><strong>使用边界：</strong>资料导读不等于官方考试范围，课程版本和考核要求以任课教师当学期通知为准。原文件仍由 NWU.icu 提供，本站不重复分发。{('旧资料与新版教材表述不一致时，以课程指定教材为准。' if slug == 'marxism' else '')}</div>
      <div class="toc" aria-label="页内目录"><a href="#framework">复习框架</a><a href="#sprint">30 分钟冲刺</a><a href="#resources">资料书架</a>{'<a href="#external">开放补充</a>' if course['external'] else ''}<a href="./practice.html">自测清单</a></div>'''

    if deep:
        notes = []
        for index, note in enumerate(deep, 1):
            points = ''.join(f'<li>{e(point)}</li>' for point in note['points'])
            notes.append(f'''<article class="note-card" id="note-{index}"><div class="note-title"><span>{index:02d}</span><h3>{e(note['title'])}</h3></div><div class="note-body"><ul>{points}</ul><details><summary>自测核对要点</summary><p>{e(note['check'])}</p></details></div></article>''')
        framework = f'''<section class="section" id="framework"><div class="section-head"><div><div class="step-label">01 · 精编复习</div><h2>先建立框架，再回到原题</h2><p class="section-intro">以下内容从本科目 NWU.icu 资料正文提炼；不是整份资料的替代品。</p></div></div><div class="deep-notes">{''.join(notes)}</div></section>'''
    elif topics:
        cards = ''.join(f'''<article class="topic-card"><span class="num">{i:02d}</span><h3>{e(topic)}</h3><p>先复述定义与关系，再从下方资料中找对应例题或讲解。</p></article>''' for i, topic in enumerate(topics, 1))
        framework = f'''<section class="section" id="framework"><div class="section-head"><div><div class="step-label">01 · 知识框架</div><h2>本科目复习主线</h2><p class="section-intro">框架用于安排复习顺序；具体章节范围仍需对照当学期教学要求。</p></div></div><div class="topic-grid">{cards}</div></section>'''
    else:
        clues = featured[:6]
        cards = ''.join(f'''<article class="topic-card"><span class="num">{i:02d}</span><h3><a href="{e(resource_url(path))}" target="_blank" rel="noopener noreferrer">{e(resource_name(path))}</a></h3><p>{e(relative_folder(course, path) or '优先阅读资料')} · 从目录和标题确定个人复习顺序</p></article>''' for i, path in enumerate(clues, 1))
        framework = f'''<section class="section" id="framework"><div class="section-head"><div><div class="step-label">01 · 阅读线索</div><h2>先读什么</h2><p class="section-intro">本科目暂未编写知识讲义，不虚构重点；按文件名、格式与资料类型给出可执行的阅读入口。</p></div></div><div class="topic-grid">{cards}</div></section>'''

    first = resource_name(featured[0]) if featured else '课程目录'
    second = resource_name(featured[1]) if len(featured) > 1 else first
    sprint = f'''<section class="section" id="sprint"><div class="section-head"><div><div class="step-label">02 · 30 分钟启动</div><h2>一轮可执行的冲刺</h2><p class="section-intro">先暴露薄弱点，再决定下一轮把时间投向哪里。</p></div></div><div class="sprint">
      <div class="sprint-step"><strong>05</strong><h3>分钟 · 扫描</h3><p>浏览本页框架，标记完全陌生与能够复述的主题。</p></div>
      <div class="sprint-step"><strong>12</strong><h3>分钟 · 精读</h3><p>打开《{e(first)}》，只读目录、标题和核心段落。</p></div>
      <div class="sprint-step"><strong>08</strong><h3>分钟 · 回忆</h3><p>合上资料写出要点，再用《{e(second)}》或原讲义核对。</p></div>
      <div class="sprint-step"><strong>05</strong><h3>分钟 · 自测</h3><p>进入自测清单，记录三项下一轮必须补上的缺口。</p></div>
    </div></section>'''

    featured_rows = ''.join(resource_row(course, path, featured=True) for path in featured)
    all_rows = ''.join(resource_row(course, path) for path in files)
    resources = f'''<section class="section" id="resources"><div class="section-head"><div><div class="step-label">03 · 原资料</div><h2>NWU.icu 资料书架</h2><p class="section-intro">共 {len(files)} 份。优先展示复习、讲义和可读文档；完整清单保留所有试题、课件、图片与压缩包入口。</p></div><button class="btn ghost" type="button" data-expand-resources>展开完整资料清单</button></div>
      <div class="resource-panel"><div class="resource-toolbar"><input id="resource-search" type="search" placeholder="搜索本科目文件名或目录…" aria-label="搜索本科目资料"><span class="count" id="resource-visible-count">{len(files)} / {len(files)} 份</span></div>
      <div class="resource-list featured-resource-list">{featured_rows}</div><details class="resource-details" id="all-resources"><summary>完整资料清单（{len(files)} 份）</summary><div class="resource-list">{all_rows}</div></details><div class="resource-empty">没有匹配的资料，请换一个关键词。</div></div>
      <p class="source-note">来源：NWU.icu 公开资料目录。文件版权与使用要求遵循原站说明；本站只整理链接和复习路径。</p></section>'''

    external = ''
    if course['external']:
        cards = ''.join(f'''<article class="external-card"><h3><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(title)} ↗</a></h3><p>{e(note)}</p></article>''' for title, url, note in course['external'])
        external = f'''<section class="section" id="external"><div class="step-label">04 · 网络补充</div><h2>开放教材与课程</h2><p class="section-intro">用于补充概念与练习，不替代本校课程资料。</p><div class="external-grid">{cards}</div></section>'''

    actions = '''<section class="section"><div class="section-head"><div><div class="step-label">下一步</div><h2>用主动回忆检查掌握程度</h2><p class="section-intro">自测进度只保存在当前浏览器，不上传任何记录。</p></div><a class="btn" href="./practice.html">进入本科目自测</a></div></section>'''
    content = hero + framework + sprint + resources + external + actions
    return shell(title=f'{course["title"]} · 复习书架', description=description, content=content, course_slug=slug)


def practice(course: dict) -> str:
    if course.get('study'):
        if course['slug'] == 'human-computer-interaction' and course['study'].get('source_mode') == 'primary-web-original':
            from hci_web_reader import practice as hci_practice
            return hci_practice(course['study']) + '\n'
        from study_render import render_practice
        return render_practice(course, shell)
    slug = course['slug']
    items = []
    deep = course['deep_notes']
    topics = course['topics']
    files = sorted(course['files'], key=score_resource)

    def add(prompt: str, note: str, answers=None, anchor: str = ''):
        detail = ''
        if answers:
            detail = f'<details><summary>完成后核对</summary><ul>' + ''.join(f'<li>{e(answer)}</li>' for answer in answers) + '</ul></details>'
        items.append({'prompt': prompt, 'note': note, 'detail': detail, 'anchor': anchor})

    if deep:
        for index, note in enumerate(deep, 1):
            add(f'合上资料，用 3—5 个要点复述“{note["title"]}”，再完成一次口头讲解。', note['check'], note['points'], f'guide.html#note-{index}')
        for path in files[:3]:
            add(f'打开《{resource_name(path)}》，选一道与本科目核心模块有关的题，完整写出依据、步骤、结论和检验。', '不能只核对最终答案；若资料只有答案，先独立作答再看。', anchor='guide.html#resources')
    elif topics:
        for topic in topics:
            add(f'不翻书，用自己的话解释“{topic}”，再写一个来自教材、讲义或试题的例子。', '至少写出定义或核心关系、适用条件、一个例子；缺一项就回到框架复习。', anchor='guide.html#framework')
        if len(topics) >= 2:
            add(f'比较“{topics[0]}”与“{topics[1]}”：写出两者的联系、区别和各自最容易出错的一点。', '用表格或两句话完成，避免只抄定义。', anchor='guide.html#framework')
        for path in files[:2]:
            add(f'从《{resource_name(path)}》中任选一道题限时完成，并写出对应知识主题。', '若暂时无法独立完成，标记卡住的步骤，而不是直接抄答案。', anchor='guide.html#resources')
    else:
        for path in files[:6]:
            add(f'浏览《{resource_name(path)}》的目录、首页或题目，写下它覆盖的三个主题；任选一个主题复述核心内容。', '本科目当前以原资料导读为主，自测用于确认资料是否真的读过、能否复述。', anchor='guide.html#resources')
        add('从完整资料清单中找出一份试卷或练习，独立完成后记录：会做的题、半会的题、完全不会的题。', '没有试卷的科目，可改用任一资料中的案例、图或章节结尾问题。', anchor='guide.html#resources')
        add('用三分钟向同学讲清本科目目前最薄弱的一个主题，并写下下一轮要读的原文件名。', '能把缺口落到具体文件和主题，才算完成本轮复盘。', anchor='guide.html#resources')

    rows = []
    for index, item in enumerate(items, 1):
        rows.append(f'''<article class="practice-item"><input type="checkbox" id="check-{index}" data-check aria-label="标记第 {index} 项自测完成"><div><h3><label for="check-{index}">{index:02d}. {e(item['prompt'])}</label></h3><p>{e(item['note'])}</p>{item['detail']}<p><a href="{e(item['anchor'] or 'guide.html')}">回到对应讲义或资料 ↗</a></p></div></article>''')
    description = f'{course["title"]}主动回忆与原资料自测，共 {len(items)} 项；进度仅保存在本机。'
    content = f'''<section class="hero"><div><div class="eyebrow">{e(course['title'])} · 主动回忆</div><h1>自测清单</h1><p>{e(description)}</p><div class="actions"><a class="btn secondary" href="./guide.html">返回复习讲义</a><button class="btn ghost" type="button" data-print>打印清单</button><button class="btn ghost" type="button" id="practice-reset">清空勾选</button></div></div><aside class="hero-meta"><div class="metric"><strong>{len(items)}</strong><span>自测任务</span></div><div class="metric"><strong>0</strong><span>上传记录</span></div><div class="metric"><strong>∞</strong><span>可重复复习</span></div></aside></section>
    <div class="notice"><strong>说明：</strong>这些是主动回忆与原资料练习提示，不是历年真题汇编或押题。请按掌握程度自评，勾选仅保存在当前浏览器。</div>
    <div class="practice-progress"><strong id="practice-complete">0 / {len(items)} 项完成</strong><div class="progress-track" aria-hidden="true"><div class="progress-fill"></div></div></div>
    <section class="practice-list">{''.join(rows)}</section>'''
    return shell(title=f'{course["title"]} · 自测清单', description=description, content=content, course_slug=slug, practice=True)


def index_redirect(course: dict) -> str:
    if course["slug"] == "human-computer-interaction" and (course.get("study") or {}).get("source_mode") == "primary-web-original":
        from final_course_design import hci_portal
        return hci_portal(course)
    if course['slug'] in exam_portal.SLUGS:
        return exam_portal.portal(course)
    from course_flow import enabled, portal as flow_portal
    if enabled(course['slug']):
        return flow_portal(course)
    if course['slug'] == 'computer-networks':
        from computer_networks_portal import portal
        return portal()
    title = html.escape(course['title'] + ' · 课程首页')
    return f'''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url=./guide.html"><title>{title}</title><link rel="canonical" href="./guide.html"></head><body><p>正在打开 <a href="./guide.html">{title}</a>…</p></body></html>'''


def sources_page(courses: list[dict], manual_count: int, entries: int, source_files: int) -> str:
    total_files = sum(len(c['files']) for c in courses)
    by_category = Counter()
    for c in courses:
        by_category[c['category']] += 1
    slug_by_title = {c['title']: c['slug'] for c in courses}
    extraction_rows = ''.join(
        f'<tr><td><a href="./courses/{e(slug_by_title.get(title, ""))}/guide.html">{e(title)}</a></td><td>{e(filename)}</td><td>{e(note)}</td></tr>'
        for title, filename, note in VERIFIED_EXTRACTIONS
    )
    unique_external = {}
    for c in courses:
        for title, url, note in c['external']:
            unique_external[url] = (title, note)
    external_rows = ''.join(f'<tr><td><a href="{e(url)}" target="_blank" rel="noopener noreferrer">{e(title)} ↗</a></td><td>{e(note)}</td></tr>' for url, (title, note) in sorted(unique_external.items()))
    categories = ''.join(f'<article class="topic-card"><span class="num">{count:02d}</span><h3>{e(name)}</h3><p>本轮新增学科数</p></article>' for name, count in sorted(by_category.items()))
    from public_learning import shelf_section
    description = 'Study Shelf 全学科资料来源、正文提取记录、开放教材和整理边界。'
    content = f'''<section class="hero"><div><div class="eyebrow">SOURCE LEDGER · 来源台账</div><h1>全站资料来源</h1><p>{e(description)}</p><div class="actions"><a class="btn secondary" href="./">返回复习书架</a><a class="btn ghost" href="https://nwu.icu/disk" target="_blank" rel="noopener noreferrer">访问 NWU.icu ↗</a></div></div><aside class="hero-meta"><div class="metric"><strong>{len(courses) + manual_count}</strong><span>全站学科</span></div><div class="metric"><strong>{total_files}</strong><span>新增资料链接</span></div><div class="metric"><strong>{len(unique_external)}</strong><span>开放补充来源</span></div></aside></section>
    <div class="notice"><strong>整理原则：</strong>原文件保留在 NWU.icu，本站不将其重新打包入库；精编内容只来自实际可读正文或稳定的课程知识框架。公式类 PDF 如出现字体编码问题，仅保留原文件链接，不复制乱码。</div>
    {shelf_section(courses)}
    <section class="section"><div class="step-label">覆盖范围</div><h2>公共课、学院课与通识课</h2><div class="topic-grid">{categories}</div></section>
    <section class="sources-section"><div class="step-label">正文依据</div><h2>已读取并用于精编的 NWU.icu 资料</h2><p class="section-intro">检索日期：2026-12-24。以下记录描述实际读取范围，不代表对所有原文件全文校对。</p><table class="sources-table"><thead><tr><th>学科</th><th>原文件</th><th>实际使用方式</th></tr></thead><tbody>{extraction_rows}</tbody></table></section>
    <section class="sources-section"><div class="step-label">网络补充</div><h2>开放教材、课程与官方文档</h2><p class="section-intro">链接在本轮整理时已验证可访问；个别网站后续可能调整目录。</p><table class="sources-table"><thead><tr><th>来源</th><th>用途</th></tr></thead><tbody>{external_rows}</tbody></table></section>
    <section class="sources-section"><div class="step-label">源索引</div><h2>NWU.icu 公开目录快照</h2><p class="section-intro">本轮从公开站点地图解析 {entries:,} 个条目，其中 {source_files:,} 个按已知文件扩展名识别为文件。仓库保留 XML 快照和可重复生成脚本，便于后续更新。</p><div class="actions"><a class="btn secondary" href="https://nwu.icu/sitemap.xml" target="_blank" rel="noopener noreferrer">原站 Sitemap ↗</a><a class="btn ghost" href="https://github.com/Lx050/study-shelf" target="_blank" rel="noopener noreferrer">本站源仓库 ↗</a></div></section>'''
    return shell(title='全站资料来源 · Study Shelf', description=description, content=content)


def apply_public_source_labels(course, records):
    """A withheld original may have an author's name in its filename.
    Verify its source id against the original directory snapshot, then expose the
    neutral label in both the search shard and the reader. Other sources stay exact.
    """
    hidden = set(course['study'].get('withheld_source_ids', []))
    candidates = {hashlib.sha1(path.encode()).hexdigest()[:16]: path for path in course['files']}
    swaps = {}
    for row in records:
        public = row['source_path']
        if public in course['files'] or row['id'] not in hidden:
            continue
        original = candidates.get(row['id'])
        candidate, replacement = PurePosixPath(original or '/'), PurePosixPath(public)
        if (not original or row.get('source_page') or row.get('download_url')
                or candidate.parent != replacement.parent or replacement.name != row['name']
                or candidate.suffix.lower() != replacement.suffix.lower()
                or public in swaps.values()):
            raise ValueError('Invalid neutral source label or unknown source id: ' + row['id'])
        swaps[original] = public
    course['files'] = [swaps.get(path, path) for path in course['files']]


def build(sitemap, selected):
    previous = json.loads(MANIFEST.read_text(encoding='utf-8')) if MANIFEST.exists() else {}
    if selected and 'study_courses' not in previous:
        raise ValueError('Missing incremental build metadata. Fetch the index or run a full build.')
    manual = {p.stem: json.loads(p.read_text(encoding='utf-8')) for p in sorted(MANUAL.glob('*.json'))}
    paths = source_paths(sitemap)
    courses = build_courses(paths, selected, previous.get('study_courses', []))
    extra = build_supplemental_courses(selected, previous)
    courses.extend(extra)
    courses.sort(key=lambda c: (c['category'], c['college'], c['title']))
    ids = {c['slug'] for c in courses}
    if not courses or (selected and selected - ids - set(manual)):
        raise ValueError(f'Unknown or empty selection: {sorted((selected or set()) - ids - set(manual))}')
    if not set(previous.get('study_courses', [])) <= ids:
        raise ValueError('Missing previously published study course. Check the sitemap and checkout.')
    if not set(previous.get('manual_courses', [])) <= set(manual):
        raise ValueError('Missing manual course metadata. Include data/manual in the checkout.')
    # A sparse build must never silently advance unrelated shared inputs.
    fingerprints = {c['slug']: digest(compact({k: v for k, v in c.items() if k != 'study'})) for c in courses}
    if selected:
        old = previous['fingerprints']
        affected = {k for k in set(old) | set(fingerprints) if old.get(k) != fingerprints.get(k)} - selected
        if affected:
            raise ValueError(f'Source list or configuration also changed for {sorted(affected)}. Include these slugs.')
    manifest = {
        'source': 'https://nwu.icu/sitemap.xml', 'source_entries': len(paths),
        'source_file_entries': sum(is_file(p) for p in paths), 'existing_courses': len(manual),
        'sitemap_courses': len(courses) - len(extra), 'supplemental_courses': len(extra),
        'generated_courses': len(courses), 'total_courses': len(courses) + len(manual),
        'resource_entries': sum(len(c['files']) for c in courses),
        'generated_resource_links': len({path for c in courses for path in c['files']}),
        'deep_courses': [c['slug'] for c in courses if c.get('study') or c['deep_notes']],
        'guided_courses': [c['slug'] for c in courses if not c.get('study') and c['topics'] and not c['deep_notes']],
        'manual_courses': sorted(manual),
        'study_courses': sorted(c['slug'] for c in courses if c['study']),
        'supplemental_paths': {c['slug']: c['files'] for c in extra},
        'fingerprints': dict(sorted(fingerprints.items())),
        'courses': [{'slug': c['slug'], 'title': c['title'], 'files': len(c['files']), 'sources': c['source_paths']} for c in courses],
    }
    outputs = {}
    for course in courses:
        slug = course['slug']
        if selected and slug not in selected:
            continue
        if course.get('study'):
            from validate_study import validate
            issues = validate(slug, check_files=False)
            ledger = ROOT / 'data' / 'course-materials' / f'{slug}.json'
            if ledger.is_file():
                records = json.loads(ledger.read_text(encoding='utf-8'))['records']
                apply_public_source_labels(course, records)
                if sorted(r['source_path'] for r in records) != sorted(course['files']):
                    issues.append(f'{slug}: newly listed resources must be reviewed before publication')
            if issues:
                raise ValueError('\n'.join(issues))
        folder = ROOT / 'courses' / slug
        if slug in exam_portal.SLUGS:
            course = {**course, 'title': exam_portal.SLUGS[slug]}
        outputs[folder / 'guide.html'] = guide(course)
        outputs[folder / 'practice.html'] = practice(course)
        outputs[folder / 'index.html'] = index_redirect(course)
    from course_chrome import inject
    eligible_courses = {course['slug'] for course in courses if course.get('study')} | set(manual)
    for path, src in list(outputs.items()):
        if path.suffix == '.html' and path.parent.name in eligible_courses:
            outputs[path] = inject(path.parent.name, src, True)
    outputs.update(build_index(courses, manual, selected, manifest, relative_folder))
    outputs[ROOT / 'library-sources.html'] = sources_page(
        courses, len(manual), len(paths), manifest['source_file_entries'])
    outputs[MANIFEST] = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
    return outputs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--sitemap', type=Path, default=DEFAULT_SITEMAP)
    parser.add_argument('--slug', action='append', help='Only render this course. Repeat for several.')
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='Fail on stale outputs without writing')
    mode.add_argument('--dry-run', action='store_true', help='List changes without writing')
    args = parser.parse_args()
    selected = set(args.slug or [])
    if any(not IDENTIFIER.fullmatch(s) for s in selected):
        parser.error('Invalid course slug')
    try:
        outputs = build(args.sitemap, selected)
    except (OSError, ValueError, KeyError) as exc:
        parser.error(str(exc))
    changes = []
    for path, value in outputs.items():
        payload = value.encode('utf-8')
        if path.is_file() and path.read_bytes() == payload:
            continue
        changes.append(path)
        print(path.relative_to(ROOT))
        if not (args.check or args.dry_run):
            path.parent.mkdir(parents=True, exist_ok=True)
            temp = path.with_suffix(path.suffix + '.part')
            temp.write_bytes(payload)
            temp.replace(path)
    print(f'{" / ".join(sorted(selected)) or "All courses"}: {len(changes)} changed of {len(outputs)} outputs')
    return int(args.check and bool(changes))


if __name__ == '__main__':
    sys.exit(main())
