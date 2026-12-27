"""One course's editorial design. Generic flow functions remain responsible for
source evidence, reading state, answers, legacy IDs and the common content."""
from __future__ import annotations
from course_flow import e, resource_section, nav_assets, js_asset, OVERVIEW, SPRINT

ICON = '''<svg viewBox="0 0 36 36" width="36" height="36" aria-hidden="true"><rect width="36" height="36" rx="9" fill="#116856"/><path d="M8 11v14m20-14v14M8 11h4M8 25h4M24 11h4M24 25h4" fill="none" stroke="#cfe9dc" stroke-width="1.4" stroke-linecap="round"/><path d="M13 21l9-8m-9 0v8h8m-2-8h3v3" stroke="#fff" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>'''
# A = [[2,1],[0,1]]; drawn on one common coordinate system. Origin (0,0);
# e1=(1,0), e2=(0,1), Ae1=(2,0), Ae2=(1,1). In the artwork one unit=72 px.
HERO = '''<svg class="course-hero-art" viewBox="0 0 620 280" aria-hidden="true">
<defs><pattern id="matrix-grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="#c4ead9" stroke-opacity=".1" stroke-width="1"/></pattern>
<linearGradient id="mat-fill" x1="0" x2=".8" y1="1" y2="0"><stop stop-color="#70d4ae" stop-opacity=".12"/><stop offset="1" stop-color="#c1f4d9" stop-opacity=".36"/></linearGradient>
<marker id="arr-mint" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#a8ebd0"/></marker>
<marker id="arr-gold" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#f5d3a6"/></marker></defs>
<rect width="620" height="280" fill="url(#matrix-grid)"/>
<g transform="translate(355 214)" font-family="ui-monospace,monospace" font-size="13">
<path d="M-125 0H230M0 54V-175" stroke="#97d4be" stroke-opacity=".5" fill="none"/>
<path d="M0 0L72 0L72 -72L0 -72Z" fill="#b7dace" fill-opacity=".1" stroke="#95c6b3" stroke-opacity=".65" stroke-dasharray="4 5" stroke-width="1.5"/>
<path d="M0 0L144 0L216 -72L72 -72Z" fill="url(#mat-fill)" stroke="#a4e7c9" stroke-width="1.7"/>
<path d="M72 0L144 -72M36 -36L180 -36" stroke="#a4e7c9" stroke-opacity=".45" fill="none"/>
<path d="M0 0H144" stroke="#a8ebd0" stroke-width="2.6" marker-end="url(#arr-mint)"/>
<path d="M0 0L72 -72" stroke="#f5d3a6" stroke-width="2.6" marker-end="url(#arr-gold)"/>
<circle cx="0" cy="0" r="3.4" fill="#fcf4da"/><circle cx="216" cy="-72" r="3" fill="#a4e7c9"/>
<g fill="#cae8de"><text x="-19" y="17">O</text><text x="47" y="-61" opacity=".72">1</text><text x="158" y="18">Ae₁</text><text x="78" y="-85" fill="#f6ddb3">Ae₂</text><text x="107" y="-40" fill="#e8fff3">det A = 2</text></g>
</g><g transform="translate(177 44)" fill="#d7f6e8" font-family="ui-monospace,monospace" font-size="17"><text y="20" fill="#b5d7c9" font-size="13">A =</text><path d="M42 2h-6v47h6m57-47h6v47h-6" fill="none" stroke="#a1d9c3" stroke-width="1.4"/><text x="47" y="20">2  1</text><text x="47" y="43">0  1</text></g></svg>'''

def navigation(cfg):
    from mature_course_design import navigation as make_navigation
    return make_navigation(cfg,ICON)

def portal(course,cfg):
    from mature_course_design import portal as make_portal
    s=course['study'];ms=s['modules'];qs=s['questions']
    nh=sum(q['origin']=='adapted' and bool(set(q['source_ids'])&set(cfg['resources']['exams']['ids'])) for q in qs)
    groups=[
      ('按顺序学',[('入门','零基础入门','先认矩阵、向量和行列式','guide.html#foundation','green'),(str(len(ms)),'逐章精讲',f'{len(ms)} 章概念 · 逐步例题','guide.html#framework','blue'),(str(len(qs)),'闭卷练习','按章节练习 · 题内解析','practice.html','amber')]),
      ('系统复习与历年题',[('卷','历年题型',f'{nh} 道已标明卷面来源的改编题','practice.html?mode=history','amber'),('ƒx','公式与术语',f'{len(s["formulas"])} 组公式 · {len(s["glossary"])} 个术语','guide.html#formulas','blue'),('错','错题复盘','保留草稿与复盘标记','practice.html?mode=review','green')]),
      ('动手演算与资料',[('A⃗','矩阵变换','在坐标图上看行列式与秩','lab.html','green'),('6h','系统计划','6 小时与 10 小时路线','guide.html#six_hour','blue'),(str(len(s["source_review"])),'资料与出处','六类覆盖与缺项登记','#resources','neutral')])]
    return make_portal(course,cfg,HERO,ICON,groups)

def guide_layout(content,s):
    # Distinct beginner doorway; preserve the previously published complete text.
    start='''<section class="section mc-foundation" id="foundation"><div class="step-label">00 · 零基础入门</div><h2>先认三个对象</h2><p>不用背公式，先区分什么是向量、矩阵，以及行列式这个数在描述什么。</p><div class="mc-primer-grid">
<article><span>01 / 向量</span><h3>向量是一支箭头</h3><svg viewBox="0 0 164 96" aria-label="从原点到横2纵1的位置"><path d="M29 8v70h126M29 78L125 30" stroke="#146c55" stroke-width="2" fill="none"/><path d="M125 30l-11 1 6 9z" fill="#146c55"/><path d="M125 30V78M29 30H125" stroke="#9bb6a8" stroke-dasharray="3 4" fill="none"/><g fill="#30564c" font-size="11"><text x="28" y="91">0</text><text x="119" y="91">2</text><text x="13" y="34">1</text><text x="78" y="21">(2,1)</text></g></svg><p>列向量 (2,1)ᵀ 表示向右 2、向上 1。两个数有顺序。</p><a href="#m06">向量及相关性 →</a></article>
<article><span>02 / 矩阵</span><h3>矩阵指定两支基向量的去处</h3><div class="mc-equation">A = <span class="mat"><span>2　1</span><span>0　1</span></span></div><p>第一列 (2,0)ᵀ 是 e₁ 的去处，第二列 (1,1)ᵀ 是 e₂ 的去处。两列合起来定义二维线性变换。</p><a href="#m02">从矩阵运算学起 →</a></article>
<article><span>03 / 行列式</span><h3>行列式衡量有向面积变化</h3><div class="mc-equation">det A = 2×1 − 0×1 = 2</div><p>单位方格变成面积为 2 的平行四边形；负值代表取向翻转，零代表面积压扁。</p><a href="lab.html">在工作台亲手验证 →</a></article></div><div class="sf-actions"><a class="sf-primary" href="#m01">开始第 1 章 →</a><a class="sf-secondary" href="#framework">查看完整章节</a></div></section>'''
    from mature_course_design import reader_layout
    # Retain the full existing evidence description, but place it with the sources,
    # rather than front-loading the reading experience with processing statistics.
    overview=e(s['overview'])
    detail=f'<details class="mc-coverage-detail"><summary>原有课程概览与证据边界</summary><p>{overview}</p></details>'
    content=content.replace(f'<p>{overview}</p>','<p>10 章 × 逐步例题，48 道详解题。先认符号，再学计算，最后判断矩阵和空间。</p>',1)
    note_start=content.find('<div class="notice"><strong>过往资料台账：</strong>')
    if note_start>=0:
        note_end=content.index('</div>',note_start)+6
        detail+=content[note_start:note_end];content=content[:note_start]+content[note_end:]
    resource='<section class="section" id="resources">'
    # Original source section has extra class names; insert the details after its
    # existing opening element, without replacing the section ID.
    import re
    content,n=re.subn(r'(<section[^>]* id="resources"[^>]*>)',lambda m:m[0]+detail,content,count=1)
    if n!=1: raise ValueError("Missing source section")
    return reader_layout(content,s,start)

def practice_layout(content,s):
    from mature_course_design import question_layout
    return question_layout(content,"作答、补知识、回原位，再继续下一题。历年题型仅收确有卷面来源的改编题；本期教师作业尚待补充。")
