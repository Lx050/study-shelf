"""Course-specific navigation and diagrams for the control reader."""
from html import escape as e


def figure(name):
    if not name:
        return ''
    if name not in ('nested','separate','inj','order','rc','path','routh3','routh4'):
        from control_figures import drawing
        return drawing(name)
    if name in ('routh3', 'routh4'):
        rows = ([['s³','0.02','1'],['s²','0.3','20'],['s¹','−1/3','0'],['s⁰','20','—']]
                if name == 'routh3' else
                [['s⁴','1','1','10'],['s³','3','0','0'],['s²','1','10','0'],['s¹','−30','0','0'],['s⁰','10','—','—']])
        return '<div class="work"><table><caption>逐行对照 · 浅色列用来数变号</caption>' + ''.join(
            '<tr><th>'+r[0]+'</th><td class="lead-col">'+r[1]+'</td>'+''.join('<td>'+v+'</td>' for v in r[2:])+'</tr>' for r in rows)+'</table></div>'
    shapes = []
    def line(path,arr=False):
        shapes.append(f'<path d="{path}" fill="none" stroke="#24725e" stroke-width="2"'+(f' marker-end="url(#arr{name})"' if arr else '')+'/>')
    def label(x,y,t):
        shapes.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="#143d36" font-size="17">{t}</text>')
    def box(x,y,t):
        shapes.append(f'<rect x="{x-26}" y="{y-17}" width="52" height="34" rx="5" fill="#d6ebe1" stroke="#689d8d"/>')
        label(x,y+6,t)
    def point(x,y):
        shapes.append(f'<circle cx="{x}" cy="{y}" r="4" fill="#0a6851"/>')
    if name in ('nested','separate','inj'):
        for x in (65,240):
            shapes.append(f'<circle cx="{x}" cy="48" r="14" fill="white" stroke="#24725e"/>')
            label(x,53,'Σ')
            label(x-23,34,'+')
        for x,t in [(12,'R'),(447,'C')]:label(x,54,t)
        for a,b in [(24,51),(79,111),(163,226),(254,296),(348,430)]: line(f'M{a} 48H{b}',True)
        box(137,48,'A')
        box(322,48,'B')
        def loop(a,b,c,t):
            point(a,48)
            mid=(a+b)/2
            line(f'M{a} 48V{c}H{mid+26}',True)
            box(mid,c,t)
            line(f'M{mid-26} {c}H{b}V62',True)
            label(b-17,80,'−')
        if name=='inj':
            loop(405,65,126,'H')
            line('M240 106V62',True)
            label(240,125,'N')
            label(222,82,'+')
        if name=='nested':
            loop(367,240,107,'H₂')
            loop(405,65,158,'H₁')
        if name=='separate':
            loop(197,65,116,'H₁')
            loop(400,240,116,'H₂')
        h=192 if name=='nested' else 156
        desc='各箭头沿信号传递方向，圆内 Σ 表示带符号求和。'
    elif name=='path':
        for x,t in [(40,'R'),(230,'X'),(420,'C')]:
            point(x,92)
            label(x-18,98,t)
        line('M40 92H202',True)
        line('M230 92H392',True)
        line('M230 92C150 4 310 4 230 92',True)
        line('M40 92Q230 246 420 92',True)
        for x,y,t in [(133,79,'2'),(313,79,'3'),(303,42,'−1/2'),(230,159,'4')]:label(x,y,t)
        h,desc=193,'信号流图中直达支路绕开了节点 X。'
    elif name=='rc':
        line('M38 44H100M152 44H270M322 44H423')
        line('M38 154H423')
        for x in [126,296]:
            box(x,44,'R')
            point(x+78,44)
            line(f'M{x+78} 44V91m-17 0h34m-34 9h34m-17 0V154')
            label(x+45,105,'C')
        for x,t in [(39,'U'),(204,'X'),(374,'Y')]:label(x,27,t)
        h,desc=177,'两级 RC 低通共用参考地，级间无缓冲。'
    elif name=='order':
        for i,row in enumerate([['○','×','○','×'],['×','○','○','×'],['○','○','×','×'],['×','×']]):
            x=(i%2)*224+19
            y=(i//2)*90+46
            line(f'M{x+20} {y}h177m-16 24v-52')
            label(x,y+5,str(i+1))
            for k,mark in enumerate(row): label(x+161-(len(row)-1-k)*36,y+5,mark)
            if i==3:
                for delta in [-26,26]:label(x+94,y+delta+5,'○')
        h,desc=181,'四幅排列示意。× 为开环极点，○ 为开环零点，横向位置只表示次序。'
    else:
        raise ValueError(name)
    marker=f'<defs><marker id="arr{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10Z" fill="#24725e"/></marker></defs>'
    return f'<figure class="lesson-pic"><svg viewBox="0 0 460 {h}" role="img" aria-label="{desc}">{marker}{"".join(shapes)}</svg><figcaption>{desc}</figcaption></figure>'


def menus(d,groups,door):
    total=len(d['lessons'])
    n=sum(1 for t in d['lessons'] if 2<=t.get('chapter',0)<=5)
    return [
        ('跟着课堂学', [door('#class','6','课件精读','六章讲解与例题'),
                       door('#homework',n,'作业逐题练','按题号找步骤和图','blue'),
                       door('#book','卷','教材样卷','A、B 卷共 88 题','amber'),
                       door('#audit','校','参考答案核算','计算与条件对照','neutral')]),
        ('做题与自测', [door('#tasks',total,'全部精讲','基础、作业与校正'),
                         door('#quiz',total,'闭卷小测','自动判分与解析'),
                         groups[2][1][1]]),
        ('按卷补强与演算',[groups[1][1][1],groups[2][1][0],groups[2][1][2]]),
        ('完整讲义与资料',[groups[1][1][0],groups[1][1][2],door('#sources','源','资料与出处','课件、教材与旧卷','neutral')])]


def build(d,panel,card,go,qlink):
    book_pages(panel,card,go)
    lessons=d['lessons']
    def row(i,t):
        return f'<a class="row cw-row" data-row="{i}" href="#q{i}"><span>{e(t["code"])}</span><div><b>{e(t["title"].split("　",1)[1])}</b><small>{e(t["kind"])}</small></div><em>›</em></a>'
    def hwlist(n):
        return '<div class="list">'+''.join(row(i,t) for i,t in enumerate(lessons,1) if t.get('chapter')==n)+'</div>'
    def route(label,url,sub):
        return f'<a class="cw-route" href="{url}"><span><b>{e(label)}</b><small>{e(sub)}</small></span><b aria-hidden="true">›</b></a>'
    toc=go('#start','从符号和单位开始','')+go('#homework','直接做作业','')+'<div class="cw-toc">'
    for n,ch in enumerate(d['chapters'],1):
        title=f'第 {n} 章　'+ch['title']
        toc+=route(title,'#chapter-'+str(n),ch['summary'])
        sections=''.join(card(h, f'<small>课件 {src} 页</small><p>{e(text)}</p>') for src,h,text in ch['rows'])
        sections+=card('基础与旧卷练习',''.join(qlink(i) for i in ch['links']))
        if n>1:
            sections+='<h2 class="divider">'+('本章作业' if n!=6 else '校正与 PID 例题')+'</h2>'+hwlist(n)
        sections+='<div class="pair">'+go('#class','六章目录','')+(go(f'#chapter-{n+1}','下一章 →') if n<6 else go('#quiz','开始小测 →'))+'</div>'
        panel('chapter-'+str(n),f'第 {n} 章',ch['title'],ch['pages']+'。'+ch['summary'],sections,'class','六章目录')
    panel('class','课件精读','六章从哪里开始学','页码以各文件的可见页顺序计，从 1 开始。时域和频域分册各自重新计页。每章末尾可直接去做对应练习。',toc+'</div>'+go('#plan','6 小时与 10 小时计划','')+go('#sources','对照资料',''))
    body='<label for="hwfind" class="cw-label">按题号或考点筛选</label><input id="hwfind" type="search" placeholder="例如 3-10、4-3(3)、裕度、梅森"><p id="hwstatus" aria-live="polite"></p>'
    for n,(title,note) in enumerate(d['assignments'],2):
        body+=f'<section data-group="{n}"><h2>{e(title)}</h2><p>{e(note)}</p>'+hwlist(n)+go(f'#chapter-{n}','读这一章课件','')+'</section>'
    panel('homework','本课作业','按题号练习','按指定小题分组。对照参考解答重算的题会写清采用的条件。✓ 和 × 表示题末小测结果。',body+go('#audit','核对参考解答 →'))
    audits=''.join(card(t['title'],f'<p>{e(t["check"])}</p>'+qlink(i)) for i,t in enumerate(lessons,1) if t.get('check'))
    panel('audit','核算说明','这些答案要带着条件看','按教材核对题设，再把参考值代入方程。手绘近似、印刷差异与判据约定分开看。',audits+go('#book','教材样卷核对说明','')+go('#homework','回到作业目录',''))
    plans=''
    for name,rows in d['routes']:
        elapsed=0
        plans+=f'<h2 class="divider">{e(name)}</h2>'
        for duration,title,text,links in rows:
            plans+=card(f'{elapsed}–{elapsed+duration} 分钟　{title}',f'<p>{e(text)}</p>'+''.join(qlink(i) for i in links))
            elapsed+=duration
        assert elapsed in (360,600)
    panel('plan','系统复习','6 小时与 10 小时','只选一条路线。每段留出最后五分钟，合上解析写一遍首式和结果。',plans+go('#wrong','回看错题'))
    notes=card('教材与页码','<p>千博、过润秋、屈胜利、段学超主编，西安电子科技大学出版社，2018 年 6 月第三版。ISBN 978-7-5606-4925-2。习题标书内印刷页，本次扫描件的 PDF 页序为书内页码加 9。课件与作业解答按各自文件独立计页。</p><a class="outside" href="https://www.xduph.com/pages/BookDetail.aspx?doi=09d94472-16a4-425d-ae5f-3f8f88ce653f&amp;type=1" target="_blank" rel="noopener noreferrer">千博《自动控制原理》第三版 · 出版社书目 ↗</a>')
    notes+=''.join(card(h,'<p>'+e(note)+'</p>'+go(href,'看对应内容','')) for h,note,href in d['coursesources'])
    return notes+'<h2 class="divider">西北大学往年卷</h2>'
def book_pages(panel,card,go):
    from pathlib import Path
    import json
    from control_figures import drawing
    path=Path(__file__).resolve().parents[1]/'courses'/'automatic-control'/'samples.json'
    papers=json.loads(path.read_text(encoding='utf-8'))
    sections=''
    for key,questions in papers.items():
        v=key.lower()
        start=36 if key=='A' else 43
        source='309–315' if key=='A' else '316–323'
        hint=('16 单选、7 双选、10 填空、2 简答、5 计算' if key=='A' else '20 单选、5 双选、5 多选、10 填空、2 简答、6 计算')
        sections+=card(f'{key} 卷 · {len(questions)} 题',f'<small>教材第 {source} 页 · 100 分</small><p>{hint}</p><p data-total="{v}"></p><div class="paper-go">'+go('#sample-'+v,'进入 '+key+' 卷 →')+f'<a class="act" href="#sample-{v}" data-pick="{start}">从计算题开始</a></div>')
        assert len(questions)==(40 if v=='a' else 48)
        assert sum(q['points'] for q in questions)==100
        figures={q['fig']:drawing(q['fig']) for q in questions if q['fig']}
        figures['nl'+v]=drawing('nl'+v)
        contents=json.dumps(dict(questions=questions,figures=figures),ensure_ascii=False).replace('<','\\u003c')
        body=f'<div class="paper" data-edition="{v}"><div class="paper-state"></div><div class="paper-spot"></div><div class="paper-index"></div><script type="application/json">{contents}</script></div>'
        panel('sample-'+v,'教材 '+key+' 卷','样卷 '+key+' · 分题练习','题号对应教材第 '+source+' 页。选项已重编，按本站题意作答。进度只保存在本机。',body,'book','教材样卷')
    sections+=card('如何用这两套卷','<p>先用作业练过框图、时域、根轨迹和频域。想查大题可以直接从 A36 或 B43 开始。答题卡能跳到任意一题，也能回到未完成或失分的题。</p><p>选择题自动判分，多选和双选要全部选对。填空、简答和计算题可先写草稿，再按推导自评。分值沿用书末分配，自评仅供复盘。</p><p>非线性、采样部分超出已收到的六章课件，标成“拓展”。可开启“只练课件六章”，切回全卷会保留原有成绩。</p>')
    sections+=card('核对书末答案时留意','<p>A38 的分离点可由二次方程精算。A39 的图与所列传函末段阶次不一致，可对照两条曲线。B22、B24、B25 请按条件和计算核对，不要背选项字母。</p>'+''.join(f'<a class="act" href="#sample-{k.lower()}" data-pick="{n}">{k}{n}</a>' for k,n in [('A',38),('A',39),('B',22),('B',24),('B',25)]))
    panel('book','教材样卷','教材 A、B 卷','根据千博等《自动控制原理》第三版书末样题改编。与西大往年卷分列，题量和分值不能用来推断本次考试。',sections+go('#past','去看校内旧卷',''))
