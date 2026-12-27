"""Two editorially distinct adapters; no changes to the underlying teaching units."""
from course_flow import e, SPRINT
from mature_course_design import navigation as make_nav, portal as make_portal, group, door

def svg(body):
    return '<svg class="course-hero-art" viewBox="0 0 620 266" aria-hidden="true" font-family="system-ui,sans-serif">'+body+'</svg>'
def icon(p):
    return '<svg viewBox="0 0 36 36" width="36" height="36" aria-hidden="true"><rect width="36" height="36" rx="8" fill="#165446"/><g fill="none" stroke="#e9f3dd" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+p+'</g></svg>'
MAO_ICON=icon('<path d="M6 18h24M11 13v10m7-14v18m7-14v10"/>')
HCI_ICON=icon('<rect x="7" y="7" width="22" height="21" rx="4"/><path d="M12 14h12m-11 7 3 2 6-6"/>')
MAO_ART=svg('''<g transform="translate(172 26)"><rect x="110" y="14" width="256" height="158" rx="9" fill="#adc9a3" opacity=".15" transform="rotate(8 238 93)"/>
<path d="M50 25h268v148H50z" fill="#ded7b2" opacity=".17" transform="rotate(-5 184 99)"/>
<g fill="#dce7cb"><rect x="72" y="27" width="271" height="160" rx="6" fill="#dce7cb"/><path d="M89 46h237m-237 120h237" stroke="#829787"/><text x="92" y="66" font-size="12" letter-spacing="2" fill="#35604f">年代对读   /   01</text>
<path d="M97 104h211" stroke="#749782" stroke-width="2"/><g fill="#266956"><circle cx="118" cy="104" r="5"/><circle cx="249" cy="104" r="5"/></g><g fill="#184a3d" font-weight="bold" font-size="24"><text x="96" y="93">1949</text><text x="226" y="93">1956</text></g>
<g fill="#324e42" font-size="13"><text x="96" y="131">新中国成立</text><text x="218" y="131">社会主义基本</text><text x="218" y="151">制度确立</text></g></g><text x="77" y="214" fill="#c7d7bd" letter-spacing="2" font-size="12">同一条时间线，不同的历史问题。</text></g>''')
HCI_ART=svg('''<g transform="translate(236 22)"><rect x="24" y="6" width="270" height="194" rx="15" fill="#0c3430" stroke="#8cc2b0" stroke-width="2"/><rect x="36" y="18" width="246" height="166" rx="8" fill="#e5e9d3"/>
<text x="54" y="48" font-size="12" fill="#416553" letter-spacing="2">图书馆  /  自助续借</text><path d="M54 58h210" stroke="#aec2ac"/>
<g fill="#204b40"><text x="54" y="88" font-size="23" font-weight="bold">《树影》</text><text x="54" y="116" font-size="15">到期日　5 月 11 日</text></g><rect x="56" y="131" width="127" height="36" rx="7" fill="#246b56"/><text x="73" y="155" fill="#fffcea" font-size="15">续借 7 天　→</text>
<path d="M173 153l28 11-11 4 5 11-7 3-5-12-9 8z" stroke="#283e34" stroke-width="2" fill="#fad8a3"/><text x="34" y="226" fill="#c9e9d5" font-size="13" letter-spacing="1">点下按钮后，怎样知道续借成功？</text></g>''')
def nav(cfg):return make_nav(cfg,MAO_ICON)
def mao_portal(course,cfg):
    s=course['study']
    groups=[
        ('按顺序学',[('入门','零基础入门','辨清时间、问题与证据','guide.html#foundation','green'),('8','八章讲义','按章节跟例题','guide.html#framework','blue'),('40','闭卷练习','37 道原创、3 道旧题型改编','practice.html','amber')]),
        ('按问题复习',[('卷','旧题型改编','三道改编题，不当作官方原卷','practice.html?mode=history','amber'),('词','概念辨析','按定义区分术语','guide.html#glossary','blue'),('错','错题复盘','回到自己的标记与草稿','practice.html?mode=review','green')]),
        ('动手比较与查证',[('比','年代与问题','并排比较历史节点','lab.html','green'),('6h','复习计划','6 小时与 10 小时路线','guide.html#six_hour','blue'),('源','资料与边界','区分教材、回忆材料与本期范围','#resources','neutral')])]
    return illustrated(make_portal(course,cfg,MAO_ART,MAO_ICON,groups))
def illustrated(x):
    return x.replace('class="mc-hero"','class="mc-hero mc-illustrated"',1).replace('</head>','<link rel="stylesheet" href="../../assets/course-illustrated.css?v=1"></head>',1)
class Mao:
    navigation=staticmethod(nav)
    portal=staticmethod(mao_portal)
    def guide_layout(self,content,s):
        from mature_course_design import reader_layout
        cards=[('01 / 年代','1949 和 1956 各改变了什么？','先说事件，再说它解决的问题。','#m03','读第三章'),('02 / 条件','领导力量就是革命性质吗？','两者回答的是不同问题。先各写一句判断，再读第二章的例题。','#m02','读第二章'),('03 / 边界','这个事件不能推出什么？','并排选两个节点，在「结论边界」里核对自己的判断。','lab.html','打开年代对照')]
        primer='<section class="section mc-foundation" id="foundation"><div class="step-label">00 / 零基础入门</div><h2>读一个历史判断，先问三句话</h2><div class="mc-primer-grid">'+''.join(f'<article><span>{a}</span><h3>{b}</h3><p>{c}</p><a href="{d}">{f} →</a></article>' for a,b,c,d,f in cards)+'</div></section>'
        return reader_layout(content,s,primer)
    def practice_layout(self,content,s):
        from mature_course_design import question_layout
        return question_layout(content,'先写判断，再核对条件和证据。37 道原创题和 3 道旧题型改编分开标注；不把回忆材料当作本期原卷。')

def hci_portal(course):
    s=course['study'];title='人机交互'
    nav=make_nav({'title':title},HCI_ICON).replace('guide.html#foundation','guide.html#m01')
    groups=[('按顺序学',[('入门','把“好用”写清楚','从一个可观察的任务开始','guide.html#m01','green'),('8','八讲与原创例题','沿着自助机案例逐章阅读','guide.html#framework','blue'),('40','闭卷自测','每讲五题，核对解析与引用','practice.html','amber')]),
    ('图书馆自助机实验台',[('01','指向目标','只改变按钮宽度，比较预测用时','lab.html#pointing','green'),('02','没有收到回执','怎样知道续借是否成功？','lab.html#recovery','amber'),('03','成功率的分母','同一组尝试，两种成功口径','lab.html#evidence','blue')]),
    ('速查与依据',[('ƒ','公式与条件','核对符号、边界与假设','guide.html#formulas','blue'),('Aa','核心术语','在原讲义查定义','guide.html#glossary','green'),('源','来源与目录','10 篇公开一手网页；另 4 项只核目录','guide.html#resources','neutral')])]
    sections=''.join(group(str(i).zfill(2),label,''.join(door(*v) for v in links)) for i,(label,links) in enumerate(groups,1))
    chapters=''.join(f'<li><a href="guide.html#{e(m["id"])}"><span>{i:02d}</span><strong>{e(m["title"])}</strong><b>→</b></a></li>' for i,m in enumerate(s['modules'],1))
    return illustrated(f'''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>人机交互 · 课程总目录</title><link rel="canonical" href="index.html#overview"><link rel="icon" href="../../assets/favicon.svg"><link rel="stylesheet" href="../../assets/course-flow.css?v=1"><link rel="stylesheet" href="../../assets/course-mature.css?v=1"></head><body data-course="human-computer-interaction">{nav}<main id="main" class="sf-portal mc-portal"><div class="mc-crumb"><span>信息科学 / 课程总目录</span><span><a href="guide.html#six_hour">6 小时</a> · <a href="guide.html#ten_hour">10 小时计划 ↗</a></span></div><section id="overview" class="mc-hero">{HCI_ART}<div class="mc-hero-copy"><span class="mc-eyebrow">INTERACTION DESIGN / 图书馆现场笔记</span><h1>人机交互</h1><p>读者点了“续借”，却没收到回执。用一台虚构的图书馆自助机，学会观察、设计和验证。</p><div class="mc-hero-actions"><a class="sf-primary mc-learn" href="guide.html#m01">从头开始学习 →</a><a class="mc-rush" href="{SPRINT}">30 分钟急救 →</a></div></div></section>{sections}<section class="mc-detail" id="chapters"><p class="mc-eyebrow">CONTENTS / 8 讲</p><h2>章节索引</h2><ol class="sf-modules">{chapters}</ol></section><footer class="sf-footer"><a href="../../">全部学科</a><span>案例、例题与自测均为本站原创。未核读的原件不列作授课依据。</span></footer></main></body></html>''')
