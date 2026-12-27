"""Small, self-contained teaching diagrams for the control workbook."""
from html import escape


def drawing(name):
    parts = []
    width = 456
    def path(d, arrow=False, color='#176f5d', style=''):
        end = f' marker-end="url(#tip-{name})"' if arrow else ''
        parts.append(f'<path d="{d}" stroke="{color}" stroke-width="2" stroke-linejoin="round" fill="none"{end} {style}/>')
    def wire(d):
        path(d, True)
    def label(x, y, t, size=17, col='#17493e', anchor='middle'):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col}">{escape(t)}</text>')
    def rect(x,y,t,w=54,h=36):
        parts.append(f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="4" fill="#e1f2e9" stroke="#357c69" stroke-width="1.6"/>')
        label(x,y+6,t)
    def circ(x,y,r=4,fill='#14664f'):
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="#14664f"/>')
    def add(x,y,sign='−',up=False):
        circ(x,y,13,'white')
        label(x,y+5,'Σ',15)
        label(x-20,y-10,'+',15)
        label(x+15 if up else x-14,y+(-20 if up else 29),sign,18,'#aa4708')
    def result(h,caption):
        marker=f'<defs><marker id="tip-{name}" viewBox="0 0 10 10" refX="9.4" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#176f5d"/></marker></defs>'
        return f'<figure class="lesson-pic"><svg role="img" aria-label="{escape(caption)}" viewBox="0 0 {width} {h}">{marker}{"".join(parts)}</svg><figcaption>{escape(caption)}</figcaption></figure>'
    if name in ('divider','b15'):
        path('M38 56H430 M38 188H430 M122 56V114H213 M225 114H312V56 M213 94V134 M225 94V134 M369 56V188')
        rect(219,56,'R₁',76,29)
        rect(369,123,'R₂',46,58)
        label(219,153,'C')
        for x in [122,312,369]:circ(x,56)
        circ(369,188)
        for x,t in [(38,'u₁'),(430,'u₂')]:
            for y in [56,188]:circ(x,y,5,'white')
            label(x,126,t,21)
            label(x,85,'+')
            label(x,174,'−')
        return result(208,'R₁ 与 C 共用两端，R₂ 从输出端接到公共线。')
    if name=='masses':
        path('M103 18H352 M161 18V37l-10 7 20 11 -20 11 20 11 -20 11 10 7V107 M268 18V60m-12 0h24 M249 43V79H287V43 M268 79V107')
        for x in range(108,351,18):path(f'M{x} 18l10 -11')
        label(127,68,'K₁')
        label(306,66,'f')
        rect(215,131,'m₁',190,48)
        path('M215 155V167l-11 6 22 10 -22 10 22 10 -22 10 11 6V231')
        label(175,202,'K₂')
        rect(215,255,'m₂',138,48)
        wire('M85 60V107')
        path('M85 107H120 M310 131H363 M284 255H363')
        label(65,82,'F',21)
        for y,t in [(131,'y₁'),(255,'y₂')]:
            wire(f'M363 {y}v42')
            label(387,y+29,t)
        return result(309,'横线为固定端。以静平衡为起点，外力与位移都取向下为正。')
    if name=='fromeq':
        label(14,53,'R')
        wire('M29 47H55')
        rect(77,47,'10',44)
        wire('M99 47H144')
        add(157,47)
        wire('M170 47H234')
        label(199,33,'E')
        rect(304,47,'20/(6s+10)',140)
        wire('M374 47H425')
        circ(397,47)
        label(440,53,'C')
        wire('M397 47V125H350')
        rect(278,125,'10/(20s+5)',144)
        wire('M206 125H157V60')
        label(178,113,'B')
        return result(158,'给定信号先放大 10 倍，反馈在放大之后扣除。')
    if name=='doubleint':
        label(12,60,'R')
        for w in ['M24 54H50','M76 54H103','M129 54H152','M206 54H224','M278 54H342','M396 54H429']:wire(w)
        for x in [63,116]:add(x,54)
        for x,t in [(179,'1/m'),(251,'1/s'),(369,'1/s')]:rect(x,54,t)
        for x,y,b,x0,t in [(305,122,208,116,'f'),(411,181,208,63,'K')]:
            circ(x,54)
            wire(f'M{x} 54V{y}H{b+27}')
            rect(b,y,t)
            wire(f'M{b-27} {y}H{x0}V67')
        label(306,41,'V')
        label(441,61,'C')
        return result(212,'内环从速度 V 取样。外环从位移 C 取样。')
    if name=='woven':
        width=510
        label(10,105,'R')
        for w in ['M21 99H40','M66 99H84','M130 99H145','M171 99H189','M235 99H269','M295 99H311','M357 99H402','M448 99H483']:wire(w)
        for i,x in enumerate([53,158,282]):add(x,99,up=(i==1))
        for x,t in [(107,'G₁'),(212,'G₂'),(334,'G₁'),(425,'G₂')]:rect(x,99,t,46)
        for x,y,t in [(251,83,'X'),(381,122,'Y'),(464,83,'C')]:
            circ(x,99)
            label(x,y,t,18,'#ac4c15')
        wire('M251 99V161H53V112')
        wire('M381 99V41H158V86')
        wire('M464 99V161H282V112')
        for x,y,t in [(134,184,'左环'),(261,28,'中环'),(385,184,'右环')]:label(x,y,t,16)
        return result(198,'橙色为取样点。三条回线都走负号。')
    if name=='noise':
        width=490
        label(10,115,'R')
        for w in ['M22 109H41','M67 109H118','M144 109H163','M217 109H241','M267 109H285','M339 109H384','M410 109H463']:wire(w)
        for x,y,sign,up in [(54,109,'−',False),(131,109,'−',False),(254,109,'+',True),(397,109,'+',True)]:add(x,y,sign,up)
        for x,y,t in [(190,109,'G₁'),(312,109,'G₂'),(312,41,'G₃'),(250,172,'H')]:rect(x,y,t)
        for x,y in [(397,41),(360,109),(441,109)]:circ(x,y)
        for x,y,t in [(86,90,'E'),(151,83,'U'),(359,92,'X'),(477,115,'C'),(397,19,'N')]:label(x,y,t)
        for w in ['M397 24V96','M397 41H339','M285 41H254V54','M254 54V96','M360 109V172H277','M223 172H131V122','M441 109V224H54V122']:
            if w=='M285 41H254V54':path(w)
            else:wire(w)
        return result(239,'X 在最终加法点之前。E、U 是为便于计算补上的节点名。')
    if name in ['loop411','a14']:
        label(14,51,'R')
        for w in ['M27 45H52','M78 45H108','M162 45H207','M233 45H264','M378 45H429','M396 45V111H335','M281 111H220V58','M414 45V164H65V58']:wire(w)
        add(65,45)
        add(220,45)
        rect(135,45,'K/s' if name=='loop411' else 'G₁')
        rect(321,45,'1/[s(s+2)]' if name=='loop411' else 'G₂',114)
        rect(308,111,'2' if name=='loop411' else 'Gc')
        for x in [396,414]:circ(x,45)
        label(443,51,'C')
        return result(180,'内外两条支路都取输出。先看内环包住哪个环节。')
    if name=='a36':
        label(10,103,'R')
        for w in ['M23 97H45','M71 97H89','M143 97H182','M208 97H228','M282 97H331','M385 97H429','M162 97V155H58V110','M304 97V33H214','M160 33H58V84','M404 97V155H331','M277 155H195V110']:wire(w)
        add(58,97)
        label(45,78,'−',18,'#aa4708')
        add(195,97)
        for x,y,t in [(116,97,'G₁'),(255,97,'G₂'),(358,97,'G₃'),(187,33,'H₁'),(304,155,'H₂')]:rect(x,y,t)
        for x in [162,304,404]:circ(x,97)
        for x,t in [(162,'X'),(319,'Y'),(442,'C')]:label(x,80 if t!='C' else 103,t)
        return result(191,'X 是 G₁ 输出，Y 是 G₂ 输出。三条反馈均相减。')
    if name=='b43':
        path('M38 127H191 M139 127V41H181 M239 41H331V153 M139 86H181 M239 86H331 M330 153H417 M191 181H38 M38 181V205m-18 0h36m-29 6h22m-17 6h12')
        path('M181 86c0 -18 14.5 -18 14.5 0c0 -18 14.5 -18 14.5 0c0 -18 14.5 -18 14.5 0c0 -18 14.5 -18 14.5 0')
        path('M191 105L294 153L191 202Z')
        for x,y in [(139,127),(139,86),(331,86),(331,153)]:circ(x,y)
        for x,y,t in [(88,127,'R₁'),(210,41,'R₁'),(88,181,'R₀')]:rect(x,y,t,58,30)
        for x,y,t in [(210,105,'L'),(21,133,'Uᵣ'),(433,159,'Uc'),(208,135,'−'),(208,184,'+')]:label(x,y,t)
        path('M294 153H331')
        return result(234,'理想反相放大器。输入电阻与反馈电阻同为 R₁，电感和反馈电阻并联。')
    if name=='b44':
        label(20,51,'R')
        label(432,51,'C')
        for w in ['M38 45H93','M119 45H207','M261 45H413','M359 45V122H261','M207 122H106V58']:wire(w)
        add(106,45)
        rect(234,45,'G')
        rect(234,122,'H')
        circ(359,45)
        label(168,34,'E')
        label(158,111,'B')
        return result(152,'沿反馈箭头从输出端返回比较点。')
    if name=='freqtable':
        rows=[['ω','2','3','4','5','6','8','10'],['模','7.5','4.8','3.15','2.25','1.70','1','0.64'],['相位/°','−118','−130','−140','−150','−157','−170','−180']]
        return '<div class="work"><div class="scroll"><table><caption>频率单位 rad/s · 可横向滑动</caption>'+''.join('<tr><th>'+r[0]+'</th>'+''.join('<td>'+x+'</td>' for x in r[1:])+'</tr>' for r in rows)+'</table></div></div>'

    if name in ('ny13','ny14'):
        paths13=[
            'M206 105C191 180 49 183 52 105C53 48 139 48 139 105',
            'M210 105C196 186 28 183 35 105C38 83 54 83 59 105S89 130 103 105S125 80 139 105',
            'M204 105C200 28 42 35 42 105C42 143 96 143 139 105']
        paths14=[
            'M12 119C70 115 96 128 111 105Q127 85 139 105',
            'M26 105C26 167 137 167 139 105',
            'M39 41C47 51 54 69 54 105C54 140 94 153 139 105',
            'M120 38C122 76 130 92 139 105',
            'M15 94C63 82 166 55 158 94Q156 105 139 105',
            'M63 161Q21 122 33 105C39 81 54 81 60 105S88 127 102 105S126 81 139 105']
        data = [(2,0),(0,0),(2,0)] if name=='ny13' else [(0,2),(1,0),(0,3),(1,1),(0,2),(0,1)]
        lines=paths13 if name=='ny13' else paths14
        arrows=['M175 145l-12 7','M183 144l-14 7','M163 57l-14 -5'] if name=='ny13' else ['M47 118h13','M72 151h15','M53 72l1 14','M124 73l4 14','M43 86l18 -5','M41 139l-9 -12']
        width=462
        for i,(p,v) in enumerate(data):
            parts.append(f'<g transform="translate({(i%2)*231} {182*(i//2)})">')
            label(115,20,f'({chr(97+i)})   P={p}'+(f'   ν={v}' if name=='ny14' else ''),18)
            path('M8 105H219M139 30V170',False,'#708d85')
            path('M9 105H80',False,'#ba550e','stroke-dasharray="5 3"')
            path(lines[i])
            wire(arrows[i])
            circ(80,105,3,'#bc6018')
            label(80,95 if i in (1,2,5) else 126,'−1',15,'#aa4708')
            label(149,122,'0',15)
            if name=='ny14':
                start=[(12,119),(26,105),(39,41),(120,38),(15,94),(63,161)][i]
                circ(*start,4,'white')
            parts.append('</g>')
        if name=='ny13':
            label(341,253,'沿箭头读正频率',17)
            label(341,284,'只数橙色虚线的穿越',16,'#a44d10')
        return result(551 if name=='ny14' else 369,'图形按穿越顺序示意，橙点是 −1，虚线向左延伸。'+('空心圆标出低频来向，无穷远部分压缩显示。' if name=='ny14' else ''))
    if name=='arcs':
        import math
        width=468
        arcs=[(0,177),None,(0,270),(180,90),(0,183),(0,90)]
        for i,pair in enumerate(arcs):
            parts.append(f'<g transform="translate({156*(i%3)} {170*(i//3)})">')
            path('M10 84H147 M78 19V149',False,'#91a39f')
            path('M9 84H55',False,'#ba550e','stroke-dasharray="4 2"')
            label(23,22,chr(97+i))
            if pair:
                base,angle=pair
                def pt(a):
                    t=math.radians(a+base)
                    return f'{78+58*math.cos(t):.1f} {84+58*math.sin(t):.1f}'
                wire(f'M{pt(0)}A58 58 0 {int(angle>180)} 1 {pt(angle)}')
                circ(*map(float,pt(0).split()),3)
            else:
                label(78,64,'无补弧',17)
            label(78,166,['下侧','实轴起点','270°','负实方向起','上侧','90°'][i],15)
            parts.append('</g>')
        return result(349,'只画所补正频起始弧，半径压缩。a、e 的末端偏移已放大，以便看清两侧。')
    if name in ('bode7','bode9','bode20','bode21','a39','b47'):
        import math
        def chart(title,slopes,corners,offset,ticks,ext=None,extra=''):
            # The horizontal coordinate is log10(w), internal changes are dB/dec.
            grid=sorted(set([v for v,t in ticks]+corners))
            a,b=grid[0]-.55,grid[-1]+.55
            if b-a<2:a-=.35;b+=.35
            def amp(x):
                return offset+slopes[0]*x+sum((slopes[j+1]-slopes[j])*max(x-k,0) for j,k in enumerate(corners))
            pts=[a]+corners+[b]
            low=min(-6,*map(amp,pts))
            high=max(6,*map(amp,pts))
            X=lambda x:38+383*(x-a)/(b-a)
            Y=lambda y:46+99*(high-y)/(high-low)
            z=Y(0)
            label(23,23,title,17,'#164d40','start')
            label(428,23,' → '.join(str(v).replace('-','−') for v in slopes),17,'#95511e','end')
            path(f'M38 37V150 M38 {z}H435',False,'#829e96')
            label(25,z+5,'0',15)
            for k in corners:
                path(f'M{X(k)} {Y(amp(k))}V151',False,'#99aba5','stroke-dasharray="5 4"')
            if ext is not None:
                path(f'M{X(corners[0])} {Y(amp(corners[0]))}L{X(ext)} {z}',False,'#536ead','stroke-dasharray="5 4"')
            path('M'+' L'.join(f'{X(x)} {Y(amp(x))}' for x in pts))
            for x,t in ticks:
                circ(X(x),Y(amp(x)),3)
                label(X(x),169,t,16)
            if extra:label(228,193,extra,16,'#516a68')
        def log(l):return [math.log10(x) for x in l]
        def item(title,slopes,corners,k,ticks,ext=None,extra=''):
            parts.append(f'<g transform="translate(0 {item.count*210})">')
            chart(title,slopes,log(corners),20*math.log10(k),[(math.log10(x),str(x)) for x in ticks],None if ext is None else math.log10(ext),extra)
            parts.append('</g>')
            item.count+=1
        item.count=0
        if name=='bode7':
            item('a · 低频 20 dB',[0,-20],[10],10,[10,100])
            item('b · 10 处过零',[20,0],[50],.1,[10,50])
            item('c · 50 处过零',[-20,-40],[100],50,[50,100])
            item('d · 低频延长线',[-20,-40,-60],[.01,20],100,[.01,20,100],100,'虚线在 100 处过零')
            item('e · 低频 20 dB',[0,-40],[630],10,[630],extra='630 处实测比折线高 3 dB')
            item('f · 低频延长线',[-20,-60],[45.3],100,[45.3,100],100,'45.3 处实测比折线高 4.85 dB')
        elif name=='bode9':
            for i,(slopes,k) in enumerate([([-40,-20,-40],8),([-20,-40,-60],200),([0,-20,-40],15)]):
                parts.append(f'<g transform="translate(0 {i*186})">')
                chart(chr(i+97),slopes,[0,1],20*math.log10(k),[(0,'ω₁'),(1,'ω₂')])
                parts.append('</g>')
            return result(560,'横轴为对数角频率，曲线只表明三段斜率顺序。右上角单位为 dB/dec。')
        elif name=='bode20':
            parts.append('<g>')
            chart('低频 20 dB',[0,-20,-40],[-1,1],20,[(-1,'ω₁'),(0,'1'),(1,'10')])
            parts.append('</g>')
            item.count=1
        elif name=='bode21':
            item('折线在 1 处过零',[-20,-40,-20,-40],[.1,.2,4],2,[.1,.2,1,4])
        elif name=='a39':
            item('A39',[-20,-40,-20,-60],[.2,2,100],100,[.2,2,10,100],100,'在 10 处过零，低频延长线指向 100')
        elif name=='b47':
            item('B47',[-20,-40,-20,-40],[.1,1,20],50,[.1,1,5,20,50],50,'在 5 处过零，低频延长线指向 50')
        return result(item.count*210-3,'幅值用 dB，横轴为对数角频率（rad/s）。右上数字为各段斜率（dB/dec）。')
    if name in ('nla','nlb'):
        return harmonic(name)
    raise ValueError(name)

def harmonic(name):
    """Real/imaginary coordinates of G(jw), both axes scaled equally."""
    import math
    k,pole,first=(3,10,0) if name=='nla' else (8,2,-1)
    cross=-k/(pole*(pole+1))
    scale=140/abs(cross)
    def xy(w):
        z=k/(1j*w*(1+1j*w)*(pole+1j*w))
        return 287+z.real*scale,103-z.imag*scale
    def points():
        for j in range(481):
            x,y=xy(10**(-2+j/80))
            if 8<x<414 and 26<y<206:yield f'{x:.2f},{y:.2f}'
    start=287+first*scale
    caption='绿色为正频率支局部，橙色为负倒特性。交点处对应谐波平衡。'
    return f'''<figure class="lesson-pic"><svg viewBox="0 0 430 217" role="img" aria-label="{caption}">
    <path d="M12 103H409M287 12V207" stroke="#83988e" fill="none"/>
    <polyline fill="none" stroke="#146c58" stroke-width="2.6" points="{' '.join(points())}"/>
    <path d="M{start} 103H17l10 -6m-10 6l10 6" fill="none" stroke="#b75a18" stroke-width="3"/>
    <circle cx="147" cy="103" r="5" fill="#af4e12"/>
    <g font-size="16" fill="#204d40"><text x="22" y="87">−1/N(A)</text><text x="305" y="29">虚部</text><text x="361" y="94">实部</text><text x="297" y="123">0</text><text x="163" y="146">交点 {cross:.4g}</text></g></svg><figcaption>{caption}</figcaption></figure>'''
