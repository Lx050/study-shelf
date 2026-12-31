"""Course-specific navigation, study sessions and mock exam."""
import json
from html import escape as e
from html.parser import HTMLParser
from urllib.parse import urlsplit
from pathlib import Path

from communication_figures import figure

FILE = Path(__file__).resolve().parents[1] / 'courses/communication-principles/final.json'
SECTIONS = {19: '第六章 · 数字基带', 28: '第七章 · 数字带通', 39: '第十章 · 信源编码', 46: '课堂例题'}
TOPICS = [('本期串讲与分值', 'class'), ('第七版作业逐题练', 'homework'),
          ('40 分简答', 'oral'), ('百分模拟卷', 'mock'), ('复习计划', 'plan')]


def menus(d, groups, door):
    return [('本学期期末复习', [
        door('#class', '课', '本期串讲', '看分值与复习范围'),
        door('#homework', '27', '作业逐题练', '按第七版题号查找', 'blue'),
        door('#oral', '28', '40 分简答', '先复述，再核对三点', 'green'),
        door('#mock', '卷', '百分模拟卷', '按本期分值练一遍', 'amber')]), *groups]


def task_list(table, go):
    table = '</div>'+go('#homework', '按作业题号练')+go('#class', '本期串讲', '')+'<h2 class="divider">基础与往年卷</h2><div class="list">'+table
    for i, title in SECTIONS.items():
        marker = f'<a class="row" data-row="{i}"'
        table = table.replace(marker, '</div><h2 class="divider">'+title+'</h2><div class="list">'+marker)
    return table


def build(d, panel, card, go, qlink):
    data = json.loads(FILE.read_text(encoding='utf-8'))
    lessons = d['lessons']
    assert len([x for x in lessons if x.get('exercise')]) == 27
    assert all(1 <= x['ref'] <= len(lessons) for k in ['oral','mock'] for x in data[k])
    assert all(len(x['steps']) == (1 if 'answer' in x else 3) for k in ['oral','mock'] for x in data[k])
    assert [x['section'] for x in data['mock']] == ['选择']*5 + ['填空']*10 + ['简答']*4 + ['计算']*2
    bands = [('10', '选择 · 5 道'), ('20', '填空 · 10 空'), ('40', '简答'), ('30', '计算 · 2 道')]
    score = '<div class="comm-score">'+''.join(f'<div><b>{n}<small> 分</small></b>{label}</div>' for n,label in bands)+'</div>'
    score += '<p>合计 100 分。简答没指定题数。老师提到计算主要在后几章，建议先练基带带宽、带通误码率和 PCM 编译码。</p>'
    score += '<p class="hint">第二章不考。第五章只提频分复用。另一次课说明 PCM 抗噪性能不深入要求，10-14 作为补练。最终以课程通知为准。</p>'
    score += go('#homework','按题号练')+go('#oral','练简答','')+go('#plan','6 / 10 小时计划','')
    content = card('试卷分值', score)
    pcm = '<p>重点练习由样值查段落起始电平、写段落码。先遮住表，写出 8 个起点，再完成下面三题。题中具体数字是练习条件。</p>'
    pcm += '<details class="check"><summary>默写后核对 · A 律八段表</summary><div class="work"><div class="scroll"><table><tr><th>段码</th><th>幅值范围 / Δ</th><th>步长 / Δ</th></tr>'
    edges = (0,16,32,64,128,256,512,1024,2048)
    for n,(lo,hi) in enumerate(zip(edges,edges[1:])):
        pcm += f'<tr><td>{n:03b}</td><td>[{lo}, {hi})</td><td>{(hi-lo)//16}</td></tr>'
    pcm += '</table></div></div><p>每段均分 16 格。段内码取格号 0 到 15，译码在靠零边界上加半步，再恢复正负号。</p></details>'
    content += card('先动笔 · A 律编码与译码',pcm+'<div class="jumps">'+qlink(46)+qlink(42)+qlink(43)+'</div>')
    for title,hint,ids,oral in data['units']:
        body = f'<p>{e(hint)}</p>'
        body += '<div class="jumps">'+''.join(qlink(i) for i in ids)+'</div>'
        body += f'<a class="act" href="#oral" data-card="{oral}">练这一节的简答 →</a>'
        content += card(title, body)
    panel('class','本期串讲','期末怎么复习','按课堂复习顺序整理。点击题名进入逐步解析。',content+go('#mock','做一套模拟卷')+go('#rush','30 分钟急救',''))

    hw = '<label class="hwfind">查题号或知识点<input type="search" id="hwfind" placeholder="例如 6-7、PCM、眼图"></label><p id="hwcount" role="status"></p>'
    hw += '<details class="sheet"><summary>题号怎么核对？</summary><p>使用第七版章末“习题”编号，与同章“思考题”分开。7-9、7-10 和 10-9、10-10 的作业归属待核。题目重新表述，附图按数据绘制。</p></details>'
    for (start,title),end in zip(SECTIONS.items(), [28,39,46,len(lessons)+1]):
        hw += f'<section class="hw-group"><h2 class="divider">{title}</h2><div class="list">'
        for i in range(start,end):
            t = lessons[i-1]
            tag,name = t['title'].split('　',1)
            note = t['source']
            hw += f'<a class="row" data-row="{i}" href="#q{i}"><span>{e(tag)}</span><div><b>{e(name)}</b><small>{e(note)}</small></div><em>›</em></a>'
        hw += '</div></section>'
    panel('homework','作业逐题练','作业与课堂例题','27 组课后习题和 2 道课堂例题，每组都有草稿、分步推导和变式小测。',hw+go('#tasks','所有精讲','')+go('#mock','去模考'))

    plan = go('#rush','只剩 30 分钟')+go('#class','查看范围','')
    targets = ['q20','q15','q22','q25','q28','q46','oral','mock']
    for key,hours in [('six_hour',6),('ten_hour',10)]:
        lines = ''
        minute = 0
        for target,line in zip(targets,data['plans'][key]):
            length = line['minutes']
            lines += f'<a href="#{target}" class="comm-step"><span>{minute}–{minute+length} 分</span><b>{e(line["title"])} →</b><small>{e(line["action"])}</small></a>'
            minute += length
        assert minute == hours*60
        plan += card(f'{hours} 小时计划',lines)
    panel('plan','复习计划','按剩余时间选一轮','每个时段点进去就能练。日期和休息时间按自己的进度安排。',plan)

    for key,label,title,intro in [
        ('oral','40 分简答','把要点说完整','28 道自编复述题。先口述或写草稿，再逐项勾选答到的要点。三个要点齐全计为掌握。'),
        ('mock','百分模拟卷','按本期分值练一遍','自编练习卷。简答题数自行设为 4 道，每道 10 分。选择、填空自动判分，简答和计算按步骤自评。可先答完全卷，再逐题核分。')]:
        encoded = json.dumps(data[key],ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
        shell = f'<div class="review-deck" data-setname="{key}"><script type="application/json">{encoded}</script><div class="deck-app"></div></div>'
        panel(key,label,title,intro,shell+go('#class','回到串讲','')+go('#homework','按题号练',''))

    return data['formulas']


class InternalLinks(HTMLParser):
    """Published lessons may point to local exercises, never to original files."""
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'link' and values.get('rel') == 'canonical':
            return
        for key in ('href','src'):
            url = urlsplit(values.get(key) or '')
            if url.scheme or url.netloc or url.path.endswith(('.pdf','.pptx','.mp3','.wav','library-sources.html')):
                raise ValueError('Expected an internal study link, found a source link in '+tag+' '+url.netloc+' '+url.path.split('/')[-1][:30])


def check_page(html):
    for marker in ('#src-', '#sources', 'source_path', 'source_page', 'data-resource', '说话人', '录音', '.pdf', '.docx', '.pptx', '://www.biji.com/'):
        if marker in html:
            raise ValueError('Only explanations and exercises may be rendered in the study reader')
    parser = InternalLinks()
    parser.feed(html)
    parser.close()
    return html
