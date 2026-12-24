from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def e(value):
    return html.escape(str(value), quote=True)


def ledger_for(slug):
    return json.loads((ROOT / 'data' / 'course-materials' / f'{slug}.json').read_text())


def citations(ids, records):
    links = []
    for ident in ids:
        record = records.get(ident)
        if record:
            links.append(f'<a class="source-cite" href="{e(record["source_page"])}" target="_blank" rel="noopener noreferrer" title="{e(record["name"])}">[{e(ident[:5])}]</a>')
    return ' '.join(links)


def plan_section(title, label, steps):
    rows = ''.join(f'<tr><td>{index:02d}</td><td>{e(step["title"])}</td><td>{step["minutes"]} 分钟</td><td>{e(step["action"])}</td></tr>' for index, step in enumerate(steps, 1))
    return f'<section class="section plan-block" id="{e(label)}"><div class="step-label">{e(title)}</div><h2>{e(title)}</h2><div class="table-wrap"><table class="sources-table"><thead><tr><th>顺序</th><th>阶段</th><th>用时</th><th>要完成的动作</th></tr></thead><tbody>{rows}</tbody></table></div></section>'


def render_guide(course, shell, resource_row, score_resource):
    study = course['study']
    slug = course['slug']
    ledger = ledger_for(slug)
    records = {r['id']: r for r in ledger['records']}
    files = course['files']
    featured = sorted(files, key=score_resource)[:8]
    modules = []
    for index, module in enumerate(study['modules'], 1):
        points = ''.join(f'<li><strong>{e(point["title"])}</strong>：{e(point["detail"])} {citations(point.get("source_ids", []), records)}</li>' for point in module['points'])
        pitfalls = ''.join(f'<li>{e(item)}</li>' for item in module['pitfalls'])
        example = module['worked_example']
        modules.append(f'''<article class="note-card study-module" id="{e(module['id'])}"><div class="note-title"><span>{index:02d}</span><h3>{e(module['title'])}</h3></div><div class="note-body"><p>{e(module['summary'])}</p><ul>{points}</ul><details><summary>易错点与完整例题</summary><h4>易错点</h4><ul>{pitfalls}</ul><h4>例题</h4><p>{e(example['prompt'])}</p><p><strong>解法：</strong>{e(example['solution'])}</p><p><strong>答案：</strong>{e(example['answer'])}</p><p>{citations(example.get('source_ids', []), records)}</p></details></div></article>''')
    formulas = ''
    if study.get('formulas'):
        rows = ''.join(f'<tr><td>{e(item["name"])}</td><td><code>{e(item["expression"])}</code></td><td>{e(item["meaning"])}</td><td>{e(item["conditions"])}</td></tr>' for item in study['formulas'])
        formulas = f'<section class="section" id="formulas"><div class="step-label">02 · 公式与关系</div><h2>先写条件，再代公式</h2><div class="table-wrap"><table class="sources-table"><thead><tr><th>名称</th><th>表达</th><th>含义</th><th>适用条件</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
    glossary = ''.join(f'<article class="topic-card"><h3>{e(item["term"])}</h3><p>{e(item["definition"])}</p></article>' for item in study['glossary'])
    review_rows = ''.join(f'<tr><td><a href="{e(records[item["id"]]["source_page"])}" target="_blank" rel="noopener noreferrer">{e(records[item["id"]]["name"])}</a></td><td>{e(item["note"])}</td></tr>' for item in study['source_review'] if item['id'] in records)
    featured_rows = ''.join(resource_row(course, path, featured=True) for path in featured)
    all_rows = ''.join(resource_row(course, path) for path in files)
    description = f'{course["title"]}：{len(study["modules"])} 个精编模块、{sum(len(m["points"]) for m in study["modules"])} 个核心要点、{len(study["questions"])} 道带解析自测题；{len(files)} 份原资料已全部下载并处理。'
    content = f'''<section class="hero"><div><div class="eyebrow">{e(course['category'])} · 全量资料精编课程</div><h1>{e(course['title'])}</h1><p>{e(study['overview'])}</p><div class="actions"><a class="btn" href="#framework">开始精编讲义</a><a class="btn secondary" href="./practice.html">闭卷自测</a><a class="btn ghost" href="#resources">原资料书架</a></div></div><aside class="hero-meta"><div class="metric"><strong>{len(study['modules'])}</strong><span>精编模块</span></div><div class="metric"><strong>{len(study['questions'])}</strong><span>解析自测题</span></div><div class="metric"><strong>{ledger['downloaded']} / {ledger['expected']}</strong><span>资料已下载处理</span></div></aside></section>
<div class="notice"><strong>资料处理：</strong>{ledger['downloaded']} 份原文件已下载并完成哈希校验与逐份内容提取，共 {ledger['bytes'] / 1024 / 1024:.1f} MiB、提取文本 {ledger['text_chars']:,} 字符。原文件保留在本地课程资料区；网页保留 NWU.icu 原始入口。精编内容不替代任课教师当学期要求。</div>
<div class="toc"><a href="#framework">精编讲义</a>{'<a href="#formulas">公式关系</a>' if formulas else ''}<a href="#glossary">术语速查</a><a href="#rush">30 分钟</a><a href="#six_hour">6 小时</a><a href="#ten_hour">10 小时</a><a href="#resources">资料书架</a><a href="./practice.html">自测</a></div>
<section class="section" id="framework"><div class="section-head"><div><div class="step-label">01 · 精编讲义</div><h2>概念、条件、例题与易错点</h2><p class="section-intro">每个要点后的编号可回到实际使用的原资料。先合上资料复述，再打开例题核对。</p></div></div><div class="deep-notes">{''.join(modules)}</div></section>
{formulas}
<section class="section" id="glossary"><div class="step-label">03 · 主动回忆</div><h2>核心术语速查</h2><div class="topic-grid">{glossary}</div></section>
{plan_section('04 · 30 分钟冲刺', 'rush', study['plans']['rush'])}
{plan_section('05 · 6 小时系统复习', 'six_hour', study['plans']['six_hour'])}
{plan_section('06 · 10 小时完整复习', 'ten_hour', study['plans']['ten_hour'])}
<section class="section" id="resources"><div class="section-head"><div><div class="step-label">07 · 原资料与处理台账</div><h2>NWU.icu 资料书架</h2><p class="section-intro">共 {len(files)} 份，下载和处理状态已逐份记录。下列链接回到原站；本地完整文件与提取文本用于本轮精编。</p></div><button class="btn ghost" type="button" data-expand-resources>展开完整资料清单</button></div><div class="resource-panel"><div class="resource-toolbar"><input id="resource-search" type="search" placeholder="搜索本科目文件名或目录…" aria-label="搜索本科目资料"><span class="count" id="resource-visible-count">{len(files)} / {len(files)} 份</span></div><div class="resource-list featured-resource-list">{featured_rows}</div><details class="resource-details" id="all-resources"><summary>完整资料清单（{len(files)} 份）</summary><div class="resource-list">{all_rows}</div></details><div class="resource-empty">没有匹配的资料，请换一个关键词。</div></div><details class="source-review"><summary>逐份资料处理与使用记录（{len(study['source_review'])} 份）</summary><div class="table-wrap"><table class="sources-table"><thead><tr><th>原文件</th><th>处理后的使用方式</th></tr></thead><tbody>{review_rows}</tbody></table></div></details></section>
<section class="section"><div class="section-head"><div><div class="step-label">下一步</div><h2>闭卷完成 {len(study['questions'])} 道自测题</h2><p class="section-intro">先写答案，再展开解析；勾选进度只保存在当前浏览器。</p></div><a class="btn" href="./practice.html">进入闭卷自测</a></div></section>'''
    return shell(title=f'{course["title"]} · 精编讲义与自测', description=description, content=content, course_slug=slug)


def render_practice(course, shell):
    study = course['study']
    slug = course['slug']
    records = {r['id']: r for r in ledger_for(slug)['records']}
    rows = []
    for index, question in enumerate(study['questions'], 1):
        origin = '原资料改编' if question['origin'] == 'adapted' else '依据资料自编'
        rows.append(f'''<article class="practice-item study-question" data-question-type="{e(question.get('type', '综合'))}"><input type="checkbox" id="check-{index}" data-check aria-label="标记第 {index} 题完成"><div><h3><label for="check-{index}">{index:02d}. [{e(question.get('type', '综合'))} · {e(question.get('difficulty', '基础'))}] {e(question['prompt'])}</label></h3><p>{origin} · 对应模块 <a href="guide.html#{e(question['module_id'])}">{e(question['module_id'])}</a> {citations(question.get('source_ids', []), records)}</p><details><summary>完成后核对答案与解析</summary><p><strong>答案：</strong>{e(question['answer'])}</p><p><strong>解析：</strong>{e(question['explanation'])}</p></details></div></article>''')
    description = f'{course["title"]}闭卷自测，共 {len(rows)} 题，含答案、解析与原资料出处。'
    content = f'''<section class="hero"><div><div class="eyebrow">{e(course['title'])} · 闭卷自测</div><h1>{len(rows)} 道精编自测题</h1><p>先独立完成，再展开答案。概念题要能复述条件，计算与应用题要保留步骤。</p><div class="actions"><a class="btn secondary" href="./guide.html">返回精编讲义</a><button class="btn ghost" type="button" data-print>打印题目</button><button class="btn ghost" type="button" id="practice-reset">清空勾选</button></div></div><aside class="hero-meta"><div class="metric"><strong>{len(rows)}</strong><span>答案与解析</span></div><div class="metric"><strong>{len(study['modules'])}</strong><span>关联模块</span></div><div class="metric"><strong>0</strong><span>上传记录</span></div></aside></section><div class="notice"><strong>闭卷规则：</strong>先写完整答案再展开核对。自编题用于主动回忆，不冒充历年真题；原资料改编题保留来源编号。</div><div class="practice-progress"><strong id="practice-complete">0 / {len(rows)} 题完成</strong><div class="progress-track"><div class="progress-fill"></div></div></div><section class="practice-list">{''.join(rows)}</section>'''
    return shell(title=f'{course["title"]} · 闭卷自测与解析', description=description, content=content, course_slug=slug, practice=True)
