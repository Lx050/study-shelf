"""Publisher and course-team materials supplement, never reclassify, local originals."""
from functools import lru_cache
from html import escape as e
import json
from pathlib import Path
from urllib.parse import urlsplit

@lru_cache(maxsize=1)
def ledger():
    data = json.loads((Path(__file__).resolve().parents[1] / 'data' / 'public-learning-sources.json').read_text())
    sources = {s['id']: s for s in data['sources']}
    assert len(sources) == len(data['sources']) == len({s['url'] for s in sources.values()})
    for s in sources.values():
        if urlsplit(s['url']).scheme != 'https' or not all(s.get(k) for k in ('scope','evidence','kind','title')):
            raise ValueError('Incomplete public source: ' + str(s.get('id')))
    for c in data['courses'].values():
        if len(c['refs']) != len(set(c['refs'])) or set(c['refs']) - sources.keys():
            raise ValueError('Unrecognized or repeated course source')
        if len(c['units']) != len(set(u['module'] for u in c['units'])):
            raise ValueError('Repeated module in public supplement')
        for u in c['units']:
            if not u['steps'] or not u['refs'] or set(u['refs']) - set(c['refs']):
                raise ValueError('Untraceable public-source reading')
    return data,sources

def index_section(course):
    data, sources = ledger()
    slug = course['slug']
    if slug not in data['courses']:
        return ''
    c = data['courses'][slug]
    refs = []
    for ident in c['refs']:
        s = sources[ident]
        refs.append(f'<li id="open-ref-{e(ident)}"><b>{e(s["scope"])} · {e(s["kind"])}</b><br><a href="{e(s["url"])}" target="_blank" rel="noopener noreferrer">{e(s["title"])} ↗</a><p>{e(s["evidence"])}</p></li>')
    units = ''.join(f'<li><a href="guide.html#open-unit-{e(u["module"])}">{e(u["title"])} →</a></li>' for u in c['units'])
    return f'<section id="open-sources" class="sf-section"><p class="sf-kicker">公开资料 · {e(data["checked"])}</p><h2>用公开资料再练两题</h2><p>下面是本站另编的练习，在讲义原位展开解析，不需要下载原文。</p><ul>{units}</ul><p>{e(c["gap"])}</p><h3>可以核查的出处</h3><ul>{"".join(refs)}</ul></section>'

def unit_section(slug, module):
    data,sources = ledger()
    c = data['courses'].get(slug)
    if not c:
        return ''
    u = next((row for row in c['units'] if row['module'] == module), None)
    if not u:
        return ''
    steps = ''.join(f'<li>{e(p)}</li>' for p in u['steps'])
    citations = '；'.join(f'<a href="{e(sources[k]["url"])}" target="_blank" rel="noopener noreferrer">{e(sources[k]["title"])} ↗</a>' for k in u['refs'])
    return f'<section class="open-study-unit" id="open-unit-{e(module)}" style="scroll-margin-block-start:7rem"><p class="step-label">公开资料延伸 · 本站自编</p><h4>{e(u["title"])}</h4><p>{e(u["why"])}</p><p><b>试一试：</b>{e(u["question"])}</p><details><summary>核对步骤与答案</summary><ol>{steps}</ol><p><b>结论：</b>{e(u["answer"])}</p></details><details><summary>这道题参考了什么？</summary><p>{citations}</p><p>以上只作概念或方法参考；本题不是来源中的原题，也不是西大历年卷。</p></details></section>'

def shelf_section(courses):
    data,_ = ledger()
    names = {c['slug']: c['title'] for c in courses}
    links = ''.join(f'<li><a href="./courses/{e(slug)}/index.html#open-sources">{e(names[slug])}</a>：{e(c["units"][0]["title"])}</li>' for slug,c in data['courses'].items())
    return f'<section class="sources-section" id="public-learning"><div class="step-label">可在站内完成 · {e(data["checked"])}</div><h2>用公开课、作业与实训补充现有讲义</h2><p>以下 {len(data["courses"])} 门课程对应 {len(data["sources"])} 个不同公开页面。同一份历史教学安排可对应多门课程，只计一次。各科分别标明西大团队、西大曾选用的外校课程及通用参考；不改变原档案六类资料的覆盖状态。</p><ul>{links}</ul></section>'
