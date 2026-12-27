"""Five course adapters to the already approved mature visual components.
Subject-specific content and SVGs are in wave1_art; category evidence is in course-flow.json.
"""
from course_flow import e, configurations
from mature_course_design import navigation as make_nav, portal as make_portal, reader_layout, question_layout
from wave1_art import ART as ART1
from wave2_art import ART as ART2
from wave3_art import ART as ART3
from wave4_art import ART as ART4
from wave5_art import ART as ART5
from wave6_art import ART as ART6
from wave7_art import ART as ART7
from wave8_art import ART as ART8
from wave9_art import ART as ART9
from wave10_art import ART as ART10
from wave11_art import ART as ART11
from wave12_art import ART as ART12
from wave13_art import ART as ART13
ART={**ART1,**ART2,**ART3,**ART4,**ART5,**ART6,**ART7,**ART8,**ART9,**ART10,**ART11,**ART12,**ART13}

SLUGS=tuple(ART)

class CourseDesign:
    def __init__(self,slug): self.slug=slug
    def navigation(self,cfg): return make_nav(cfg,ART[self.slug][1])
    def portal(self,course,cfg):
        s=course['study'];ms=s['modules'];qs=s['questions'];lab=s['local_tools'][0]
        nh=sum(q['origin']=='adapted' and bool(set(q['source_ids'])&set(cfg['resources']['exams']['ids'])) for q in qs)
        if nh:
            historical=('卷','历年题型',f'{nh} 道有卷面依据的改编题','practice.html?mode=history','amber')
        elif cfg['resources']['exams']['status']=='待整理':
            historical=('卷','历年卷待整理','目录有条目，未核读卷面','#resources','amber')
        elif cfg['resources']['exams']['ids']:
            historical=('卷','历年题型依据','已核对旧卷，未复原原题','#resources','amber')
        elif self.slug=='graduation-thesis':
            historical=('研','历史规范与表格','练习不是考试，执行要求以当年文件为准','#resources','amber')
        elif self.slug=='web-development':
            historical=('源','工程，不是原卷','旧教学项目可核验；历年卷待补','#resources','amber')
        else:
            historical=('卷','历年卷待补','练习汇编不冒充历年卷','#resources','amber')
        reference=('ƒx','公式与术语',f'{len(s.get("formulas",[]))} 组公式 · {len(s.get("glossary",[]))} 个术语','guide.html#formulas','blue') if s.get('formulas') else ('Aa','术语速查',f'{len(s.get("glossary",[]))} 个术语 · 按定义辨析','guide.html#glossary','blue')
        groups=[
            ('按顺序学',[('入门','零基础入门','先认基本对象，再理解关系','guide.html#foundation','green'),(str(len(ms)),'逐章精讲',f'{len(ms)} 章知识 · 逐步例题','guide.html#framework','blue'),(str(len(qs)),'闭卷练习','按章节练习 · 题内解析','practice.html','amber')]),
            ('系统复习与历年题',[historical,reference,('错','错题复盘','保留草稿与复盘标记','practice.html?mode=review','green')]),
            ('动手演算与资料',[('演','互动工作台',lab['title'].split('：')[0],lab['href'],'green'),('6h','系统计划','6 小时与 10 小时路线','guide.html#six_hour','blue'),(str(len(s["source_review"])),'资料与出处','六类覆盖与缺项登记','#resources','neutral')])]
        hero,icon,_=ART[self.slug]
        markup=make_portal(course,cfg,hero,icon,groups)
        if self.slug in ART3 or self.slug in ART4 or self.slug in ART5 or self.slug in ART6 or self.slug in ART7 or self.slug in ART8 or self.slug in ART9 or self.slug in ART10 or self.slug in ART11 or self.slug in ART12 or self.slug in ART13:
            # Give diagrams their own reading space on small screens.
            markup=markup.replace('class="mc-hero"','class="mc-hero mc-illustrated"',1).replace('</head>','<link rel="stylesheet" href="../../assets/course-illustrated.css?v=1"></head>',1)
        return markup
    def guide_layout(self,content,s):
        import re
        # Preserve full original overview and evidence notice, but put them with
        # the source audit so the top of the reader starts with learning.
        overview=e(s['overview'])
        detail=f'<details class="mc-coverage-detail"><summary>原有课程概览与证据边界</summary><p>{overview}</p></details>'
        content=content.replace(f'<p>{overview}</p>',f'<p>{len(s["modules"])} 章 · {len(s["questions"])} 道详解题。先学概念，再跟例题，最后自行练习。</p>',1)
        note=re.search(r'<div class="notice"><strong>过往资料(?:台账|核验)：</strong>.*?</div>',content)
        if note:
            detail+=note[0];content=content[:note.start()]+content[note.end():]
        content,n=re.subn(r'(<section[^>]* id="resources"[^>]*>)',lambda m:m[0]+detail,content,count=1)
        assert n==1
        return reader_layout(content,s,ART[self.slug][2])
    def practice_layout(self,content,s):
        cfg=configurations()[self.slug]
        nh=sum(q['origin']=='adapted' and bool(set(q['source_ids'])&set(cfg['resources']['exams']['ids'])) for q in s['questions'])
        note='作答、补知识、回原位，再继续下一题。'
        if nh: note+=f'历年题型共 {nh} 道明确标注卷面来源的改编题，不是原卷。'
        else: note+='尚无可标为历年卷面改编的题；所有题目仍可正常学习，历史资料范围见来源说明。'
        if not nh:
            content=content.replace('<option value="history">历年题型改编</option>','')
        if self.slug in ART13:
            # Keep long, unspaced formulas or code intact and legible at 320 px.
            content=content.replace('<section class="practice-list">','<section class="practice-list" style="overflow-wrap:anywhere">',1)
        return question_layout(content,note)
