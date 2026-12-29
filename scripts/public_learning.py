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
    return f'<section id="open-sources" class="sf-section"><p class="sf-kicker">公开资料 · {e(c.get("checked", data["checked"]))}</p><h2>用公开资料再练两题</h2><p>下面是本站另编的练习，在讲义原位展开解析，不需要下载原文。</p><ul>{units}</ul><p>{e(c["gap"])}</p><h3>可以核查的出处</h3><ul>{"".join(refs)}</ul></section>'


def illustration(name):
    """Original, compact, fully labelled diagrams. No downloaded art or scripts."""
    if not name:
        return ''
    if name == 'shear':
        title = '先画边，再看高'
        desc = '同底等高的两个平行四边形。虚线是原边围出的图形，实线是把另一边沿底边方向平移两次后的图形。'
        # Scale maps (x,y) to (30+39x, 112-39y). Polygons share u=(2,1).
        art = ('<path d="M15 112H315 M30 158V15" stroke="#819398" stroke-width="1"/>'
               '<polygon points="30,112 108,73 147,112 69,151" fill="#f7ba6436" stroke="#815719" stroke-width="2.5" stroke-dasharray="5 3"/>'
               '<polygon points="30,112 108,73 303,34 225,73" fill="#38a89429" stroke="#116d62" stroke-width="2.5"/>'
               '<path d="M30 112L108 73" stroke="#162f34" stroke-width="3"/>'
               '<g fill="#172f34" font-family="sans-serif" font-size="11"><text x="15" y="129">O</text><text x="82" y="64">u (2,1)</text><text x="57" y="168">v (1,−1)</text><text x="211" y="89">v＋2u (5,1)</text></g>')
        box='0 0 322 178'
    elif name == 'window':
        title='固定长窗不动，只移动短窗'
        desc='三行分别对应 t＝0.5、2、3.5。灰色线为长窗 [0,3]，虚线为短窗 [t−1,t]，粗绿线为两者真正重叠的部分。'
        art='<g stroke-linecap="butt" font-family="sans-serif" font-size="12" fill="#172f34">'
        for y,t,l,r in [(30,'0.5',56,116),(70,'2',146,206),(110,'3.5',236,296)]:
            art+=(f'<text x="3" y="{y+4}">t={t}</text><path d="M86 {y}H266" stroke="#a5b2b4" stroke-width="5"/>'
                  f'<path d="M{l} {y-7}H{r}" stroke="#815719" stroke-width="2" stroke-dasharray="4 2"/>'
                  f'<path d="M{max(l,86)} {y}H{min(r,266)}" stroke="#08786c" stroke-width="7"/>')
        art+='<path d="M86 17V125 M266 17V125" stroke="#819398" stroke-width="1" stroke-dasharray="2 4"/><text x="82" y="143">0</text><text x="262" y="143">3</text></g>'
        box='0 0 322 151'
    elif name == 'pixel-coverage':
        title='把同一个像素分成四格'
        desc='淡绿三角形是几何覆盖区。绿色实心点在三角形内，三个空心点在外；橙色叉是一次取样时的像素中心。坐标原点在左下角。'
        box='0 0 280 175'
        art=('<g stroke-width="1.5" font-family="sans-serif" font-size="12" fill="#17372e">'
             '<path d="M35 145L161 145L35 19Z" fill="#7dd6ba" stroke="#177256"/>'
             '<rect x="35" y="5" width="140" height="140" fill="none" stroke="#384c44"/>'
             '<path d="M105 5V145 M35 75H175" stroke="#798e86" stroke-dasharray="4 3"/>'
             '<g stroke="#17372e"><circle cx="70" cy="110" r="4" fill="#12624a"/><circle cx="140" cy="110" r="4" fill="white"/>'
             '<circle cx="70" cy="40" r="4" fill="white"/><circle cx="140" cy="40" r="4" fill="white"/></g>'
             '<path d="M100 70l10 10 M110 70l-10 10" stroke="#9b4614" stroke-width="3"/>'
             '<text x="11" y="159">(0,0)</text><text x="162" y="159">(1,0)</text>'
             '<text x="184" y="41">○ 未覆盖</text><text x="184" y="74">× 像素中心</text><text x="184" y="108">● 已覆盖</text></g>')
    elif name == 'slit-ruler':
        title='先找两道暗纹，不要先找尺子零点'
        desc='横轴是屏上刻尺。两条第一暗纹相距 12 毫米，对称中心在 −1.1 毫米；尺子的零点另外标出。横向位置按比例绘制。'
        box='0 0 320 134'
        art=('<g font-family="sans-serif" font-size="12" fill="#17372e">'
             '<path d="M15 66H305" stroke="#334e43" stroke-width="2"/>'
             '<path d="M36 49V80 M276 49V80" stroke="#17372e" stroke-width="3"/>'
             '<path d="M156 41V80" stroke="#16705c" stroke-width="3"/>'
             '<path d="M178 56V91" stroke="#9b4614" stroke-width="2" stroke-dasharray="4 2"/>'
             '<path d="M36 26H276 M36 21V31 M276 21V31" stroke="#365c4c" stroke-width="1.5"/>'
             '<text x="156" y="17" text-anchor="middle">中央亮纹全宽 12 mm</text>'
             '<text x="36" y="99" text-anchor="middle">−7.1</text><text x="149" y="99" text-anchor="end">−1.1</text>'
             '<text x="180" y="105">0</text><text x="276" y="99" text-anchor="middle">＋4.9</text>'
             '<text x="36" y="122" text-anchor="middle">第一暗纹</text><text x="145" y="122" text-anchor="end">中心</text>'
             '<text x="176" y="126">刻尺零点</text><text x="277" y="122" text-anchor="middle">第一暗纹</text></g>')
    elif name == 'museum-trail':
        title='一张图，七条通道'
        desc='五个展室用圆圈标出，线是可双向通行的通道。只有 E 与 C 之间的虚线在第二问中封闭，A 与 C 的水平实线仍然可走。'
        box='0 0 310 186'
        art=('<g stroke-width="2.6" fill="none" stroke="#39685b"><path d="M34 87L147 18L270 87L147 161Z M34 87H270 M34 87L144 55"/>'
             '<path d="M144 55L270 87" stroke="#a34f1c" stroke-dasharray="6 4"/></g>')
        for label,x,y in [('A',34,87),('B',147,18),('C',270,87),('D',147,161),('E',144,55)]:
            art+=(f'<circle cx="{x}" cy="{y}" r="13" fill="#f4f7ef" stroke="#175948" stroke-width="2"/>'
                  f'<text x="{x}" y="{y+5}" text-anchor="middle" font-family="sans-serif" font-size="14" fill="#17372e">{label}</text>')
    elif name == 'sample-clock':
        title='采样钟只在黑点处读数'
        desc='横轴是 0 至 10 毫秒。实线 90 Hz 与虚线 310 Hz 在很多时刻并不相等，但每隔 2.5 毫秒的黑点都重合。图只示前五个样本，不代替对所有整数下标的证明。'
        box='0 0 336 165'
        from math import cos, tau
        scale=lambda t,f: (25+286*t/.01, 77-46*cos(tau*f*t))
        art='<g fill="none" stroke="#9eafa4" stroke-width="1"><path d="M25 14V130H316 M25 77H315"/>'
        for n in range(5):
            x,y=scale(n/400,90)
            art+=f'<path d="M{x:.2f} 25V130" stroke-dasharray="2 4"/>'
        art+='</g>'
        for f,color,dash in [(90,'#155e4b',''),(310,'#984d21',' stroke-dasharray="4 3"')]:
            points=' '.join(f'{x:.2f},{y:.2f}' for x,y in [scale(k/20000,f) for k in range(201)])
            art+=f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="2"{dash}/>'
        for n in range(5):
            x,y=scale(n/400,90)
            art+=f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.5" fill="#142e25"/>'
        art+='<g font-family="sans-serif" font-size="11" fill="#17372e"><text x="10" y="148">0 ms</text><text x="152" y="148">5 ms</text><text x="286" y="148">10 ms</text></g>'
    elif name == 'minimax-order':
        title = '先选方案，再由对手在那一组里选结果'
        desc = '根节点选 A、B 或 C，要让最终分数尽量大。下一层在各自连着的三个叶子中取小；最下层的数字是给根玩家的分数，每组从左到右评估。'
        box='0 0 344 158'
        art='<g stroke="#66847a" stroke-width="1.7" fill="none">'
        for center in (55,172,289):
            art+=f'<path d="M172 30L{center} 65"/>'
            for offset in (-33,0,33):
                art+=f'<path d="M{center} 81L{center+offset} 115"/>'
        art+='</g><g font-family="sans-serif" text-anchor="middle" font-size="13">'
        art+='<rect x="139" y="6" width="66" height="28" rx="10" fill="#195b49"/><text x="172" y="25" fill="white">MAX</text>'
        for center,group,values in [(55,'A',(7,10,9)),(172,'B',(4,9,1)),(289,'C',(8,3,6))]:
            art+=f'<rect x="{center-34}" y="61" width="68" height="25" rx="7" fill="#f8ead5" stroke="#8c5a23"/><text x="{center}" y="78" fill="#603d18">MIN · {group}</text>'
            for offset,value in zip((-33,0,33),values):
                x=center+offset
                art+=f'<circle cx="{x}" cy="125" r="13" fill="#f8faf5" stroke="#456c5b"/><text x="{x}" y="130" fill="#183b2f">{value}</text>'
        art+='</g>'
    elif name == 'two-triangles':
        title='同一条跨圈连线，先从哪里亮起？'
        desc='六个节点组成两个三角形。左边 A、B、C 两两相邻；右边 D、E、F 两两相邻。两组之间只有 C 和 D 相连。这是一张无向图，虚线同样算一位邻居。'
        box='0 0 344 142'
        art=('<g fill="none" stroke="#3f6857" stroke-width="2.4"><path d="M38 27V113L118 70Z M306 27V113L226 70Z"/>'
             '<path d="M118 70H226" stroke="#956020" stroke-dasharray="6 3"/></g>')
        for label,x,y in [('A',38,27),('B',38,113),('C',118,70),('D',226,70),('E',306,27),('F',306,113)]:
            art+=(f'<circle cx="{x}" cy="{y}" r="15" fill="#f7faf5" stroke="#286650" stroke-width="2"/>'
                  f'<text x="{x}" y="{y+5}" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#163e30">{label}</text>')
    elif name == 'meter-branch':
        title='表笔也接出了一条并联支路'
        desc='上臂从电源正端接到测点，下臂和电压表分别从测点回到同一零伏端。拿走电表等于让右边支路断开，而不是拿走下臂。'
        box='0 0 340 174'
        art=('<g stroke="#25695b" fill="none" stroke-width="2.3"><path d="M24 52H55 M108 52H268V75 M166 52V75 M166 126V149H268V125"/>'
             '<rect x="55" y="43" width="53" height="18" rx="2"/><rect x="156" y="75" width="20" height="51" rx="2"/>'
             '<circle cx="268" cy="100" r="25" stroke="#955126"/><circle cx="166" cy="52" r="3.8" fill="#154e42"/>'
             '<path d="M166 149v7 m-12 0h24 m-19 5h14 m-10 5h6"/></g>'
             '<g fill="#153b32" font-family="sans-serif" font-size="13"><text x="7" y="40">＋电源</text><text x="60" y="32">上臂</text>'
             '<text x="154" y="37">测点</text><text x="117" y="105">下臂</text><text x="263" y="105">V</text>'
             '<text x="248" y="38">＋表笔</text><text x="277" y="143">－表笔</text><text x="186" y="166">0 V</text></g>')
    elif name == 'standing-wave-gaps':
        title='数峰与数间隔是两回事'
        desc='示意图只画出接收器平移时依次出现的五个振幅极大位置。五个位置之间有四段相邻间隔；纵线不代表声波本身的起伏。'
        box='0 0 338 106'
        art='<g stroke="#52766a" stroke-width="2" fill="none"><path d="M27 60H311"/><path d="M27 66V77H311V66" stroke="#a35b20"/></g>'
        for i in range(5):
            x=27+71*i
            art+=(f'<circle cx="{x}" cy="60" r="5" fill="#155c48"/><text x="{x}" y="37" text-anchor="middle" fill="#153b32" font-family="sans-serif" font-size="12">峰 {i+1}</text>')
        art+='<text x="168" y="98" text-anchor="middle" fill="#153b32" font-family="sans-serif" font-size="12">从第一峰走到第五峰的距离</text>'
    elif name == 's9-pv':
        title='从 A 到 B，比较压强与体积的两条路线'
        desc='横轴是体积 V，纵轴是压强 p。实线甲先竖直升压再向右膨胀；虚线乙先向右膨胀再竖直升压。两条路径共用端点。'
        box='0 0 340 180'
        art=('<g font-family="sans-serif" font-size="12" fill="#203d32">'
             '<path d="M57 15V141H296" fill="none" stroke="#435b50" stroke-width="1.7"/>'
             '<path d="M58 45H256 M58 111H256 M111 140V45 M256 140V45" fill="none" stroke="#c9d5cd" stroke-dasharray="3 3"/>'
             '<path d="M111 111V45H256" fill="none" stroke="#216854" stroke-width="3"/>'
             '<path d="M111 111H256V45" fill="none" stroke="#9b521b" stroke-width="3" stroke-dasharray="6 3"/>'
             '<g fill="#216854"><path d="M106 80l5 -8 5 8z M182 40l8 5 -8 5z"/></g>'
             '<g fill="#9b521b"><path d="M182 106l8 5 -8 5z M251 80l5 -8 5 8z"/></g>'
             '<circle cx="111" cy="111" r="4" fill="#183b2d"/><circle cx="256" cy="45" r="4" fill="#183b2d"/>'
             '<text x="4" y="17">p / kPa</text><text x="26" y="49">200</text><text x="26" y="115">100</text>'
             '<text x="108" y="160">2</text><text x="253" y="160">3</text><text x="286" y="158">V / L</text>'
             '<text x="95" y="129">A</text><text x="263" y="48">B</text><text x="145" y="34">甲：先升压</text>'
             '<text x="143" y="132">乙：先膨胀</text></g>')
    elif name == 's9-projection':
        title='同一条 AB，在三个坐标平面上各看一次'
        desc='三框采用同样的毫米比例。V 留下横向和高度，H 留下横向和深度，W 留下深度和高度。每条斜线都是一个投影；浅色虚线标出两条坐标差。'
        box='0 0 348 136'
        art='<g font-family="sans-serif" fill="#233b32" font-size="11">'
        for i,(label,h,v,xn,yn) in enumerate([('正面 V','x','z',24,18),('水平 H','x','y',24,18),('侧面 W','y','z',18,18)]):
            x=17+i*116; y=90; end=x+3*xn; top=y-3*yn
            art+=(f'<text x="{x+42}" y="17" text-anchor="middle" font-size="13">{label}</text>'
                  f'<path d="M{x} 28V{y}H{x+91}" stroke="#6d8175" fill="none"/>'
                  f'<path d="M{x} {top}H{end}V{y}" stroke="#879a8b" fill="none" stroke-dasharray="3 3"/>'
                  f'<path d="M{x} {y}L{end} {top}" stroke="#18664e" fill="none" stroke-width="2.5"/>'
                  f'<circle cx="{x}" cy="{y}" r="2.8" fill="#173a2d"/><circle cx="{end}" cy="{top}" r="2.8" fill="#173a2d"/>'
                  f'<text x="{x-11}" y="32">{v}</text><text x="{x+93}" y="{y+4}">{h}</text>'
                  f'<text x="{x+30}" y="114" text-anchor="middle">{h}: {xn}</text><text x="{x+78}" y="114" text-anchor="middle">{v}: {yn}</text>')
        art+='</g>'
    elif name == 's10-boundary':
        title='从界面法线量角，而不是从界面量角'
        desc='左侧场矢量以箭头尖端接到界面，右侧从同一点出发。两支矢量用同一比例，向上的分量相同，向右的分量不同；虚线是正 x 法线。'
        box='0 0 310 170'
        art=('<rect x="24" y="20" width="140" height="125" fill="#eaf3ee"/><rect x="164" y="20" width="120" height="125" fill="#f6eddd"/>'
             '<path d="M164 18V146" stroke="#526a60" stroke-width="2"/><path d="M33 86H288" stroke="#586d62" stroke-dasharray="4 3"/>'
             '<g fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="3"><path d="M92 140L164 86l-9 1m9-1-4 9" stroke="#186953"/>'
             '<path d="M164 86L188 32l-7 5m7-5 1 9" stroke="#8a5319"/></g>'
             '<g font-family="sans-serif" font-size="12" fill="#18392f"><text x="30" y="36">介质 1 · εᵣ＝2</text><text x="207" y="36">介质 2 · εᵣ＝6</text>'
             '<text x="71" y="119">E₁</text><text x="193" y="60">E₂</text><text x="238" y="102">法线 +x</text>'
             '<text x="131" y="161">界面 x＝0</text></g>')
    elif name == 's10-heat':
        title='同一时刻，细温度纹比粗温度纹衰减得更快'
        desc='横轴以第一模态的半衰时间为单位，从 0 到 1。纵轴是各自幅度除以各自初始幅度。实线是第一模态，虚线是第三模态；比较的是比例，不是棒中心温度。'
        box='0 0 320 162'
        art=('<path d="M42 20V122H257" stroke="#526a60" fill="none"/><path d="M42 72H238M238 22V122" fill="none" stroke="#93a59a" stroke-dasharray="3 3"/>')
        for n, color, pattern in [(1,'#186953',''),(3,'#92551d',' stroke-dasharray="5 3"')]:
            xy=' '.join(f'{42+196*i/64:.2f},{122-100*(2**(-n*n*i/64)):.2f}' for i in range(65))
            art+=f'<polyline points="{xy}" fill="none" stroke="{color}" stroke-width="2.5"{pattern}/>'
        art+=('<g font-family="sans-serif" font-size="11" fill="#18392f"><text x="11" y="26">1</text><text x="9" y="76">1/2</text><text x="21" y="125">0</text>'
              '<text x="48" y="19">各自保留比例</text><text x="245" y="73">n＝1</text><text x="245" y="118">n＝3</text>'
              '<text x="40" y="140">0</text><text x="170" y="141">1 个一阶半衰期</text></g>')
    else:
        raise ValueError('Unknown public-learning diagram: '+name)
    return (f'<figure style="margin:1rem 0;padding:.65rem;background:#f5f8f4;border-radius:.5rem;color:#172f34">'
            f'<svg role="img" aria-label="{e(title)}" viewBox="{box}" style="display:block;width:100%;max-width:25rem;height:auto"><title>{e(title)}</title><desc>{e(desc)}</desc>{art}</svg>'
            f'<figcaption style="margin-top:.35rem;font-size:.9em"><b>{e(title)}。</b>{e(desc)}</figcaption></figure>')

def worked_trace(data):
    """A compact comparison of states; keep the answer behind its disclosure."""
    if not data:
        return ''
    cols, rows = data['cols'], data['rows']
    if len(cols) != 3 or not rows or any(len(r) != 3 for r in rows):
        raise ValueError('Expected three columns in worked comparison')
    headers = ''.join(f'<th scope="col" style="padding:.4em;text-align:left;border-bottom:1px solid #78938a">{e(c)}</th>' for c in cols)
    def cell(i,v):
        tag = 'th scope="row"' if not i else 'td'
        return f'<{tag} style="padding:.4em;text-align:left;vertical-align:top;border-bottom:1px solid #cfdbd6">{e(v)}</{tag.split()[0]}>'
    body = ''.join('<tr>'+''.join(cell(i,v) for i,v in enumerate(row))+'</tr>' for row in rows)
    return (f'<table style="margin:.8rem 0;width:100%;max-width:33rem;table-layout:fixed;overflow-wrap:anywhere;'
            f'border-collapse:collapse;background:#f5f8f4;color:#17372e"><caption style="text-align:left;padding:.4em;font-weight:700">'
            f'{e(data["title"])}</caption><thead><tr>{headers}</tr></thead><tbody>{body}</tbody></table>')

def unit_section(slug, module):
    data,sources = ledger()
    c = data['courses'].get(slug)
    if not c:
        return ''
    u = next((row for row in c['units'] if row['module'] == module), None)
    if not u:
        return ''
    steps = ''.join(f'<li>{e(p)}</li>' for p in u['steps'])
    code = (f'<pre aria-label="Java 示例程序" style="white-space:pre-wrap;overflow-wrap:anywhere;max-width:100%;padding:.7em;background:#eef3ef;color:#16352b"><code>{e(u["code"])}</code></pre>'
            if u.get('code') else '')
    citations = '；'.join(f'<a href="{e(sources[k]["url"])}" target="_blank" rel="noopener noreferrer">{e(sources[k]["title"])} ↗</a>' for k in u['refs'])
    return f'<section class="open-study-unit" id="open-unit-{e(module)}" style="scroll-margin-block-start:7rem"><p class="step-label">公开资料延伸 · 本站自编</p><h4>{e(u["title"])}</h4><p>{e(u["why"])}</p><p><b>试一试：</b>{e(u["question"])}</p>{code}{illustration(u.get("figure"))}<details><summary>核对步骤与答案</summary><ol>{steps}</ol>{worked_trace(u.get("trace"))}<p><b>结论：</b>{e(u["answer"])}</p></details><details><summary>这道题参考了什么？</summary><p>{citations}</p><p>以上只作概念或方法参考；本题不是来源中的原题，也不是西大历年卷。</p></details></section>'

def shelf_section(courses):
    data,_ = ledger()
    names = {c['slug']: c['title'] for c in courses}
    links = ''.join(f'<li><a href="./courses/{e(slug)}/index.html#open-sources">{e(names[slug])}</a>：{e(c["units"][0]["title"])}</li>' for slug,c in data['courses'].items())
    return f'<section class="sources-section" id="public-learning"><div class="step-label">可在站内完成 · {e(max([data["checked"]] + [v.get("checked", data["checked"]) for v in data["courses"].values()]))}</div><h2>用公开课、作业与实训补充现有讲义</h2><p>以下 {len(data["courses"])} 门课程对应 {len(data["sources"])} 个不同公开页面。同一份历史教学安排可对应多门课程，只计一次。各科分别标明西大团队、西大曾选用的外校课程及通用参考；不改变原档案六类资料的覆盖状态。</p><ul>{links}</ul></section>'
