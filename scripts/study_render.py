from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def e(value):
    return html.escape(str(value), quote=True)


LOCAL_TOOL_NAME = re.compile(r'[a-z0-9][a-z0-9_-]*\.html\Z')


def render_local_tools(study, directory):
    """Optional original demos. A course without demos renders identically."""
    items = study.get('local_tools', [])
    if not isinstance(items, list):
        raise ValueError('local_tools must be a list')
    if not items:
        return '', ''
    cards = []
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError('local_tools entry must be an object')
        href = item.get('href')
        title = item.get('title')
        description = item.get('description', '')
        if (not isinstance(href, str) or not LOCAL_TOOL_NAME.fullmatch(href)
                or href in seen or href in {'guide.html', 'practice.html', 'index.html'}
                or not (directory / href).is_file() or (directory / href).is_symlink()):
            raise ValueError(f'invalid, missing, or duplicate local tool: {href!r}')
        if not isinstance(title, str) or not title.strip() or not isinstance(description, str):
            raise ValueError(f'invalid local tool label: {href!r}')
        seen.add(href)
        cards.append(f'<article class="topic-card"><h3><a href="{e(href)}">{e(title)}</a></h3>'
                     + (f'<p>{e(description)}</p>' if description else '') + '</article>')
    shortcuts = '<a class="btn secondary" href="#local-tools">互动练习</a>'
    section = ('<section class="section" id="local-tools"><div class="step-label">站内练习</div>'
               '<h2>动手验证</h2><div class="topic-grid">' + ''.join(cards) + '</div></section>')
    return shortcuts, section


def legacy_anchors(study):
    """Keep deep links when an existing outline becomes a new study course."""
    aliases = study.get('legacy_anchors', {})
    if not isinstance(aliases, dict):
        raise ValueError('legacy_anchors must be an object')
    targets = {'rush', 'six_hour', 'ten_hour', 'framework', 'resources', 'glossary'}
    targets.update(m['id'] for m in study['modules'])
    if any(not re.fullmatch(r'(?:sprint|note-[1-9][0-9]*)', old)
           or old in targets or target not in targets for old, target in aliases.items()):
        raise ValueError('legacy_anchors: invalid or conflicting alias')
    return aliases


def insert_legacy_anchors(document, aliases):
    for old, target in aliases.items():
        rx = r'(<(?:section|article)\b[^>]*? id="' + re.escape(target) + r'"[^>]*>)'
        tag = f'<span id="{e(old)}" aria-hidden="true" style="position:absolute"></span>'
        document, inserted = re.subn(rx, lambda m: m[0] + tag, document, count=1)
        if not inserted:
            raise ValueError(f'legacy_anchors: missing rendered target: {target!r}')
    return document


def external_supplement(course):
    cards = []
    for title, href, note in course.get('external', []):
        cards.append(f'<article class="topic-card"><h3><a href="{e(href)}" target="_blank" '
                     f'rel="noopener noreferrer">{e(title)}</a></h3><p>{e(note)}</p></article>')
    if not cards:
        return ''
    return ('<section class="section" id="external"><div class="step-label">延伸阅读</div>'
            '<h2>开放补充资料</h2><p>这些外部资料用于延伸阅读，不影响站内完成复习或练习。</p>'
            '<div class="topic-grid">' + ''.join(cards) + '</div></section>')


def ledger_for(slug):
    return json.loads((ROOT / 'data' / 'course-materials' / f'{slug}.json').read_text())


def withheld_paths(study, records):
    """Keep an audit entry, not a link to a private report or misfiled image."""
    ids = study.get('withheld_source_ids', [])
    if not isinstance(ids, list) or any(not isinstance(k, str) or k not in records for k in ids) or len(ids) != len(set(ids)):
        raise ValueError('withheld_source_ids must contain unique, known source IDs')
    result = {}
    for key in ids:
        item = records[key]
        if item.get('source_page') or item.get('download_url'):
            raise ValueError('Withheld source must have no public URL in its ledger: ' + key)
        result[item['source_path']] = key
    return result


def review_label(record, withheld):
    name = e(record['name'])
    if record['source_path'] in withheld:
        return name + '（不提供原件链接）'
    return f'<a href="{e(record["source_page"])}" target="_blank" rel="noopener noreferrer">{name}</a>'


def citations(ids, records, local=None):
    links = []
    for ident in ids:
        record = records.get(ident)
        if record and local is not None:
            links.append(f'<a class="source-cite" href="{local}#src-{e(ident)}" '
                         f'title="站内来源说明：{e(record["name"])}">[{e(ident[:5])}]</a>')
        elif record and record.get("source_page"):
            links.append(f'<a class="source-cite" href="{e(record["source_page"])}" target="_blank" rel="noopener noreferrer" title="{e(record["name"])}">[{e(ident[:5])}]</a>')
    return ' '.join(links)


def plan_section(title, label, steps, modules=None):
    def action(step):
        text = e(step["action"])
        if modules:
            jumps = [f'<a href="#{e(i)}">{e(modules[i])}</a>' for i in step['module_ids'] if i in modules]
            if jumps:
                text += '<br><small>站内跳转：' + ' · '.join(jumps) + '</small>'
        return text

    rows = ''.join(f'<tr><td>{index:02d}</td><td>{e(step["title"])}</td><td>{step["minutes"]} 分钟</td><td>{action(step)}</td></tr>' for index, step in enumerate(steps, 1))
    return f'<section class="section plan-block" id="{e(label)}"><div class="step-label">{e(title)}</div><h2>{e(title)}</h2><div class="table-wrap"><table class="sources-table"><thead><tr><th>顺序</th><th>阶段</th><th>用时</th><th>要完成的动作</th></tr></thead><tbody>{rows}</tbody></table></div></section>'


def render_guide(course, shell, resource_row, score_resource):
    from public_learning import unit_section
    study = course['study']
    slug = course['slug']
    ledger = ledger_for(slug)
    records = {r['id']: r for r in ledger['records']}
    files = course['files']
    withheld = withheld_paths(study, records)
    featured = sorted((p for p in files if p not in withheld), key=score_resource)[:8]
    aliases = legacy_anchors(study)
    jump_modules = {m["id"]: m["title"] for m in study["modules"]} if aliases else None
    from course_flow import enabled, module_controls, guide_enhance, checked
    flow = enabled(slug)
    if flow: _,records=checked(course)
    if flow: jump_modules = {m['id']:m['title'] for m in study['modules']}
    local = "" if aliases or flow else None
    tool_button, tool_section = render_local_tools(study, ROOT / 'courses' / slug)
    modules = []
    for index, module in enumerate(study['modules'], 1):
        points = ''.join(f'<li><strong>{e(point["title"])}</strong>：{e(point["detail"])} {citations(point.get("source_ids", []), records, local)}</li>' for point in module['points'])
        pitfalls = ''.join(f'<li>{e(item)}</li>' for item in module['pitfalls'])
        example = module['worked_example']
        modules.append(f'''<article class="note-card study-module" id="{e(module['id'])}"><div class="note-title"><span>{index:02d}</span><h3>{e(module['title'])}</h3></div><div class="note-body"><p>{e(module['summary'])}</p><ul>{points}</ul><details{f' id="example-{e(module["id"])}"' if flow else ''}><summary>易错点与完整例题</summary><h4>易错点</h4><ul>{pitfalls}</ul><h4>例题</h4><p>{e(example['prompt'])}</p><p><strong>解法：</strong>{e(example['solution'])}</p><p><strong>答案：</strong>{e(example['answer'])}</p><p>{citations(example.get('source_ids', []), records, local)}</p></details>{unit_section(slug,module['id'])}{module_controls(study,index-1) if flow else ''}</div></article>''')
    formulas = ''
    if study.get('formulas'):
        rows = ''.join(f'<tr><td>{e(item["name"])}</td><td><code>{e(item["expression"])}</code></td><td>{e(item["meaning"])}</td><td>{e(item["conditions"])}</td></tr>' for item in study['formulas'])
        formulas = f'<section class="section" id="formulas"><div class="step-label">02 · 公式与关系</div><h2>先写条件，再代公式</h2><div class="table-wrap"><table class="sources-table"><thead><tr><th>名称</th><th>表达</th><th>含义</th><th>适用条件</th></tr></thead><tbody>{rows}</tbody></table></div></section>'
    glossary = ''.join(f'<article class="topic-card"><h3>{e(item["term"])}</h3><p>{e(item["definition"])}</p></article>' for item in study['glossary'])
    def review_id(item):
        return f' id="src-{e(item["id"])}"' if aliases or flow or item["id"] in withheld.values() else ''
    review_rows = ''.join(f'<tr{review_id(item)}><td>{e(records[item["id"]]["name"]) + "（站内核验）" if flow else review_label(records[item["id"]], withheld)}</td><td>{e(item["note"])}</td></tr>' for item in study['source_review'] if item['id'] in records)
    featured_rows = ''.join(resource_row(course, path, featured=True) for path in featured)
    all_rows = ''.join(resource_row(course, path, withheld_id=withheld.get(path)) for path in files)
    description = f'{course["title"]}：{len(study["modules"])} 个精编模块、{sum(len(m["points"]) for m in study["modules"])} 个核心要点、{len(study["questions"])} 道带解析自测题；{len(files)} 份原资料已全部下载并处理。'
    content = f'''<section class="hero"><div><div class="eyebrow">{e(course['category'])} · 全量资料精编课程</div><h1>{e(course['title'])}</h1><p>{e(study['overview'])}</p><div class="actions"><a class="btn" href="#framework">开始精编讲义</a><a class="btn secondary" href="./practice.html">闭卷自测</a>{tool_button}<a class="btn ghost" href="#resources">原资料书架</a></div></div><aside class="hero-meta"><div class="metric"><strong>{len(study['modules'])}</strong><span>精编模块</span></div><div class="metric"><strong>{len(study['questions'])}</strong><span>解析自测题</span></div><div class="metric"><strong>{ledger['downloaded']} / {ledger['expected']}</strong><span>资料已下载处理</span></div></aside></section>
<div class="notice"><strong>资料处理：</strong>{ledger['downloaded']} 份原文件已下载并完成哈希校验与逐份内容提取，共 {ledger['bytes'] / 1024 / 1024:.1f} MiB、提取文本 {ledger['text_chars']:,} 字符。原文件保留在本地课程资料区；网页保留 NWU.icu 原始入口。精编内容不替代任课教师当学期要求。</div>
<div class="toc"><a href="#framework">精编讲义</a>{'<a href="#formulas">公式关系</a>' if formulas else ''}<a href="#glossary">术语速查</a><a href="#rush">30 分钟</a><a href="#six_hour">6 小时</a><a href="#ten_hour">10 小时</a><a href="#resources">资料书架</a><a href="./practice.html">自测</a></div>
<section class="section" id="framework"><div class="section-head"><div><div class="step-label">01 · 精编讲义</div><h2>概念、条件、例题与易错点</h2><p class="section-intro">每个要点后的编号可回到实际使用的原资料。先合上资料复述，再打开例题核对。</p></div></div><div class="deep-notes">{''.join(modules)}</div></section>
{formulas}{tool_section}
<section class="section" id="glossary"><div class="step-label">03 · 主动回忆</div><h2>核心术语速查</h2><div class="topic-grid">{glossary}</div></section>
{plan_section('04 · 30 分钟冲刺', 'rush', study['plans']['rush'], jump_modules)}
{plan_section('05 · 6 小时系统复习', 'six_hour', study['plans']['six_hour'], jump_modules)}
{plan_section('06 · 10 小时完整复习', 'ten_hour', study['plans']['ten_hour'], jump_modules)}
<section class="section" id="resources"><div class="section-head"><div><div class="step-label">07 · 原资料与处理台账</div><h2>NWU.icu 资料书架</h2><p class="section-intro">共 {len(files)} 份，下载和处理状态已逐份记录。下列链接回到原站；本地完整文件与提取文本用于本轮精编。</p></div><button class="btn ghost" type="button" data-expand-resources>展开完整资料清单</button></div><div class="resource-panel"><div class="resource-toolbar"><input id="resource-search" type="search" placeholder="搜索本科目文件名或目录…" aria-label="搜索本科目资料"><span class="count" id="resource-visible-count">{len(files)} / {len(files)} 份</span></div><div class="resource-list featured-resource-list">{featured_rows}</div><details class="resource-details" id="all-resources"><summary>完整资料清单（{len(files)} 份）</summary><div class="resource-list">{all_rows}</div></details><div class="resource-empty">没有匹配的资料，请换一个关键词。</div></div><details class="source-review"><summary>逐份资料处理与使用记录（{len(study['source_review'])} 份）</summary><div class="table-wrap"><table class="sources-table"><thead><tr><th>原文件</th><th>处理后的使用方式</th></tr></thead><tbody>{review_rows}</tbody></table></div></details></section>
<section class="section"><div class="section-head"><div><div class="step-label">下一步</div><h2>闭卷完成 {len(study['questions'])} 道自测题</h2><p class="section-intro">先写答案，再展开解析；勾选进度只保存在当前浏览器。</p></div><a class="btn" href="./practice.html">进入闭卷自测</a></div></section>'''
    if withheld:
        content = content.replace('下列链接回到原站；', '可公开的资料链接回到原站；不宜分享的条目只保留本站说明。')
    if withheld and len(withheld) == len(records):
        # Give the catalog provenance, never a deep link to any withheld original.
        content = content.replace('<h2>NWU.icu 资料书架</h2>',
            '<h2>NWU.icu 资料书架</h2><p>目录来源：<a href="https://nwu.icu/disk" '
            'target="_blank" rel="noopener noreferrer">NWU.icu 公共目录首页 ↗</a>。'
            '本科目的原件不提供直达链接，核验范围见本站逐份说明。</p>')
    if study.get('source_notice'):
        start = content.index('<div class="notice"><strong>资料处理：</strong>')
        end = content.index('</div>', start) + len('</div>')
        content = (content[:start] + '<div class="notice"><strong>资料核验：</strong>'
                   + e(study['source_notice']) + '</div>' + content[end:])
    if aliases:
        # Source notes remain readable without opening or redistributing the original files.
        content = content.replace('<details class="source-review">', '<details open class="source-review">')
        content = content.replace('每个要点后的编号可回到实际使用的原资料。', '每个要点后的编号跳到本站的来源说明；原文件仅供选读。')
        content = insert_legacy_anchors(content, aliases) + external_supplement(course)
    if flow:
        content = content.replace('下列链接回到原站；', '以下提供本站核验说明；').replace('可公开的资料链接回到原站；', '以下提供本站核验说明；').replace('每个要点后的编号可回到实际使用的原资料。','每个要点后的编号直达本站来源说明。')
        content = content.replace('<details class="source-review">','<details open class="source-review">')
        content = content.replace('30 分钟冲刺</h2>', '30 分钟冲刺</h2><p>按阶段完成；点击每个知识点后，可以返回本阶段并继续下一项。</p>')
        content = guide_enhance(course,content)
    if slug == 'computer-networks':
        from computer_networks_portal import HOME, SPRINT
        content = content.replace('开始精编讲义</a>', '开始精编讲义</a><a class="btn secondary" href="' + HOME + '">课程总目录</a>', 1)
        content = content.replace('href="./practice.html">闭卷自测</a>', 'href="./practice.html">综合自测 45 题</a>', 1)
        content = content.replace('href="#resources">原资料书架</a>', 'href="source-audit.html">56 份资料覆盖</a>', 1)
        content = content.replace('<div class="toc">', '<div class="toc"><a href="' + SPRINT + '">30 分钟急救</a><a href="homework.html#tasks">本期作业 16 题</a><a href="homework.html#quiz">本期自测 50 题</a><a href="past-exams.html#historical-questions">历年题型</a><a href="protocol-lab.html#scenario">协议实验</a>', 1)
        content = content.replace('href="#rush">30 分钟</a>', 'href="#rush">冲刺提纲</a>', 1)
        content = content.replace('href="./practice.html">自测</a>', 'href="./practice.html">综合自测</a>', 1)
        # Keep the detailed audit but stop presenting a long file-processing report as the lesson's first paragraph.
        content = content.replace(f'<p>{e(study["overview"])}</p>', '<p>十个知识模块，按概念、例题、常见错误顺序学习。学习后进入45道综合自测；本期课后作业与50道配套练习另有更贴近当前授课顺序的学习路线。</p>', 1)
        content = content.replace('<h2>概念、条件、例题与易错点</h2>', '<h2>完整讲义 · 概念、例题与易错点</h2>', 1)
    from exam_portal import SLUGS, path_for
    if slug in SLUGS:
        SPRINT = path_for(slug, 'rush')
        base = path_for(slug, '')[:-1]
        if slug=='automatic-control':
            content = content.replace('<div class="toc">',f'<div class="toc"><a href="{base}#class">本课六章</a><a href="{base}#homework">作业题号</a>', 1)
            content = content.replace('>原资料书架</a>', '>往年资料</a>', 1)
            content = content.replace('全量资料精编课程','专题讲义与往年卷')
            content = content.replace('原文件保留在本地课程资料区；网页保留 NWU.icu 原始入口。','这里统计的是往年卷，另有六章课件与作业可在课程目录学习。')
        content = content.replace('href="#rush">30 分钟</a>', f'href="{SPRINT}">30 分钟急救</a>', 1)
        content = content.replace('<div class="toc">', f'<div class="toc"><a href="{base}#tasks">逐题精讲</a><a href="{base}#past">历年题型</a><a href="{base}#labs">动手演算</a>', 1)
        content = content.replace('>闭卷自测</a>', '>综合自测</a>', 1)
    return shell(title=f'{course["title"]} · 精编讲义与自测', description=description, content=content, course_slug=slug)


def render_practice(course, shell):
    study = course['study']
    slug = course['slug']
    records = {r['id']: r for r in ledger_for(slug)['records']}
    local = 'guide.html' if study.get('legacy_anchors') else None
    from exam_portal import SLUGS
    rows = []
    modules = {m['id']: m for m in study['modules']} if slug in SLUGS else {}
    for index, question in enumerate(study['questions'], 1):
        origin = '原资料改编' if question['origin'] == 'adapted' else '依据资料自编'
        rows.append(f'''<article class="practice-item study-question" data-question-type="{e(question.get('type', '综合'))}"><input type="checkbox" id="check-{index}" data-check aria-label="标记第 {index} 题完成"><div><h3><label for="check-{index}">{index:02d}. [{e(question.get('type', '综合'))} · {e(question.get('difficulty', '基础'))}] {e(question['prompt'])}</label></h3><p>{origin} · 对应模块 <a href="guide.html#{e(question['module_id'])}">{e(question['module_id'])}</a> {citations(question.get('source_ids', []), records, local)}</p><details><summary>完成后核对答案与解析</summary><p><strong>答案：</strong>{e(question['answer'])}</p><p><strong>解析：</strong>{e(question['explanation'])}</p></details></div></article>''')
        if modules:
            m = modules[question['module_id']]
            recap = ''.join(f'<p><b>{e(pt["title"])}</b>　{e(pt["detail"])}</p>' for pt in m['points'])
            inline = f'<details class="recap"><summary>回看知识点 · {e(m["title"])}</summary>{recap}</details>'
            rows[-1] = rows[-1].replace('</div></article>', inline+'</div></article>', 1)
    description = f'{course["title"]}闭卷自测，共 {len(rows)} 题，含答案、解析与原资料出处。'
    content = f'''<section class="hero"><div><div class="eyebrow">{e(course['title'])} · 闭卷自测</div><h1>{len(rows)} 道精编自测题</h1><p>先独立完成，再展开答案。概念题要能复述条件，计算与应用题要保留步骤。</p><div class="actions"><a class="btn secondary" href="./guide.html">返回精编讲义</a><button class="btn ghost" type="button" data-print>打印题目</button><button class="btn ghost" type="button" id="practice-reset">清空勾选</button></div></div><aside class="hero-meta"><div class="metric"><strong>{len(rows)}</strong><span>答案与解析</span></div><div class="metric"><strong>{len(study['modules'])}</strong><span>关联模块</span></div><div class="metric"><strong>0</strong><span>上传记录</span></div></aside></section><div class="notice"><strong>闭卷规则：</strong>先写完整答案再展开核对。自编题用于主动回忆，不冒充历年真题；原资料改编题保留来源编号。</div><div class="practice-progress"><strong id="practice-complete">0 / {len(rows)} 题完成</strong><div class="progress-track"><div class="progress-fill"></div></div></div><section class="practice-list">{''.join(rows)}</section>'''
    if slug == 'computer-networks':
        from computer_networks_portal import HOME
        content = content.replace('· 闭卷自测</div>', '· 全课程综合自测</div>', 1)
        content = content.replace(' 道精编自测题</h1>', ' 道综合自测题</h1>', 1)
        content = content.replace('href="./guide.html">返回精编讲义</a>', 'href="./guide.html#framework">返回完整讲义</a><a class="btn secondary" href="' + HOME + '">课程总目录</a><a class="btn secondary" href="homework.html#quiz">本期 50 题</a>', 1)
    from course_flow import enabled, practice as flow_practice
    document = (flow_practice(course,shell) if enabled(slug) else shell(title=f'{course["title"]} · 闭卷自测与解析', description=description, content=content, course_slug=slug, practice=True))
    # A former reading checklist and a new, unrelated question bank must not share checkmarks.
    # Unversioned courses keep their existing key and byte-for-byte HTML.
    version = study.get('practice_revision')
    if version is not None:
        if not isinstance(version, str) or not re.fullmatch(r'[a-z0-9][a-z0-9-]{0,39}', version):
            raise ValueError(f'{slug}: invalid practice_revision')
        document = document.replace('<body data-course=', f'<body data-practice-revision="{version}" data-course=', 1)
        document = document.replace('assets/library.js"', 'assets/library.js?v=practice-revision-1"', 1)
    return document
