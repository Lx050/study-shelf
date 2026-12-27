"""Five original course illustrations and first-reading sequences for Study Shelf.

No dependencies or generated files: ART[course_slug] = (hero_svg, icon_svg, primer_html).
Coordinates are SVG user units; mathematical axes are labelled explicitly.
"""
from html import escape

MINT, GOLD, PALE, MUTED = '#a3efd1', '#ffce8e', '#ecfff6', '#9ccdbf'
INK, GREEN, OCHRE, SOFT = '#23483e', '#16705c', '#895114', '#c7dacf'

def path(d, stroke=MINT, w=2, more=''):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{w}" fill="none" stroke-linejoin="round" stroke-linecap="round" {more}/>'

def label(x, y, txt, color=PALE, size=13, anchor='start'):
    return f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" text-anchor="{anchor}">{escape(txt)}</text>'

def dot(x, y, color=MINT, r=3):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'

def box(x, y, w, h, fill='none', stroke='none', r=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'

def hero(slug, tag, meter, content):
    # Kept sparse at left so that the headline, not the graphic, is first on phones.
    grid='g-'+slug
    return (f'<svg class="course-hero-art" viewBox="0 0 620 280" aria-hidden="true" focusable="false" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><pattern id="{grid}" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="#d1f7e7" stroke-opacity=".10" stroke-width=".75"/></pattern></defs>'
        f'<rect width="620" height="280" fill="url(#{grid})"/><g font-family="ui-monospace,Consolas,monospace">'
        +path('M166 49v-9h10M574 40h9v9M166 222v9h10M574 231h9v-9',MUTED,1)
        +label(181,33,tag,MUTED,11)+label(576,251,meter,MUTED,11,'end')
        +content+'</g></svg>')

def icon(d, accent=''):
    return ('<svg viewBox="0 0 36 36" width="36" height="36" aria-hidden="true" focusable="false">'
        +box(0,0,36,36,'#175f50',r=9)+path(d,PALE,1.7)+accent+'</svg>')

def diagram(desc, content):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 100" role="img" '
        f'aria-label="{escape(desc,quote=True)}"><g font-family="system-ui,sans-serif">'
        +content+'</g></svg>')

def primer(title, intro, cards):
    body=''.join(f'<article><span>{num:02d} / {t}</span><h3>{h}</h3>{g}<p>{p}</p><a href="#{chapter}">{link} →</a></article>'
        for num,(t,h,g,p,chapter,link) in enumerate(cards,1))
    return (f'<section class="section mc-foundation" id="foundation"><div class="step-label">00 · 零基础入门</div><h2>{title}</h2><p>{intro}</p><div class="mc-primer-grid">{body}</div>'
        '<div class="sf-actions"><a class="sf-primary" href="#m01">开始第 1 章 →</a><a class="sf-secondary" href="#framework">查看完整章节</a></div></section>')

# DIGITAL / D is stable near each annotated rising edge; Q starts at zero.
de=(path('M264 74V198M364 74V198M464 74V198',MUTED,1,'stroke-dasharray="3 5"')
    +label(178,87,'CLK')+label(191,139,'D')+label(191,190,'Q')
    +path('M223 99H264V72H308V99H364V72H408V99H464V72H508V99H559',MINT,2.3)
    +path('M223 151H314V124H418V151H559',PALE,2.3)
    +path('M223 202H364V175H464V202H559',GOLD,3)
    +''.join(dot(x,y,GOLD,3.7) for x,y in ((264,151),(364,124),(464,151)))
    +label(264,219,'0',GOLD,12,'middle')+label(364,219,'1',GOLD,12,'middle')+label(464,219,'0',GOLD,12,'middle'))
digital=(
    hero('logic','01   /   TIMING TRACE','D FLIP-FLOP   /   ↑CLK',de),
    icon('M6 24h7V12h9v12h8',dot(13,12,GOLD,2.4)),
    primer('先分清：数、判断和记忆','同样是 0 和 1，写在不同地方，回答的问题也不同。',[
      ('位权','101 不是“一百零一”',diagram('二进制 101 的三位权重从左至右为 4、2、1',
       ''.join(box(23+i*53,20,45,35,'#edf6f0',SOFT,5)+label(45+i*53,44,b,INK,20,'middle')+label(45+i*53,78,f'× {w}',GREEN,13,'middle') for i,(b,w) in enumerate(zip('101',(4,2,1))))),
       '下标 ₂ 表示二进制。从右往左，每移一位，权重翻倍。101₂ = 1×4 + 0×2 + 1×1 = 5。','m01','读懂数位'),
      ('组合','与门：两项都真才输出 1',diagram('1 和 0 送入与门，输出 0',
       path('M32 36h38M32 62h38M70 23h28a26 26 0 0 1 0 52H70zM124 49h35',GREEN,2.1)+label(16,40,'1',INK,16)+label(16,66,'0',INK,16)+label(166,54,'0',OCHRE,19)+label(86,54,'与',INK,14)),
       '看两根输入线此刻的值即可。即使前一刻输出是 1，只要现在有一根为 0，稳定后的输出就是 0。','m02','查一张真值表'),
      ('时序','D 触发器：上升沿才记下',diagram('第一个上升沿读到 0，第二个读到 1，Q 在第二个上升沿后保持 1；忽略延迟',
       path('M65 14V88M133 14V88',SOFT,1,'stroke-dasharray="3 3"')+path('M40 32H65V17H94V32H133V17H161V32H188',GREEN,1.8)
       +path('M40 60H97V45H188',GREEN,1.8)+path('M40 86H133V71H188',OCHRE,2)+label(3,29,'CLK',INK,12)+label(10,55,'D',INK,13)+label(10,83,'Q',INK,13)),
       'D 是待写入的值，Q 是已经记下的值。图中 Q 起初为 0；D 先变成 1，Q 到下一次时钟从低到高才更新。图中忽略传播延迟。','m06','沿时钟读图')]))

# ANALOG / ideal inverting amplifier: source referenced to 0 V; + grounded;
# Rf=20k, Rin=10k; active (non-clipped) linear operation is explicit in the primer.
ae=(path('M208 143h41m0-6h49v12h-49zM298 143h69',PALE,2)
    +path('M367 118v84l83-42z',MINT,2.4)+label(374,148,'−',MINT,17)+label(374,187,'+',MINT,17)
    +path('M367 181h-24v24m-10 0h20m-17 5h14m-11 5h8',MUTED,1.8)
    +path('M333 143V86h42m0-6h52v12h-52zM427 86h55v74M450 160h86',GOLD,2.2)
    +dot(333,143,GOLD)+dot(482,160,GOLD)+dot(208,143,PALE)+dot(536,160,MINT)
    +label(197,125,'uᵢ',PALE,15)+label(253,124,'10 kΩ',PALE,12)+label(377,68,'20 kΩ',GOLD,12)+label(531,143,'uₒ',MINT,15)
    +label(480,196,'Aᵤ = −2',GOLD,15))
analog=(
    hero('analog','02   /   NEGATIVE FEEDBACK','IDEAL OP AMP   /   LINEAR REGION',ae),
    icon('M9 9v18l18-9zM5 13h4M5 23h4M27 18h4',path('M12 14h4M12 22h4m-2-2v4',GOLD,1.1)),
    primer('先看电压，再看波形','模电里的“放大”不是把所有数字放大。先选参考点，再区分直流底座和叠在上面的小变化。',[
      ('分压','中点电压是相对谁量的？',diagram('6 伏电源接两只串联的 1 千欧电阻，中点相对地 3 伏',
       path('M58 14v9m-7 0h14v21H51zM58 44v14m-7 0h14v21H51zM58 79v8m-10 0h20m-16 4h12',GREEN,1.8)
       +path('M58 51h72',GREEN,1.5)+dot(58,51,GREEN)+label(70,17,'+6 V',INK,13)+label(72,38,'1 kΩ',INK,11)+label(72,73,'1 kΩ',INK,11)+label(133,55,'3 V',OCHRE,16)),
       '取底端为 0 V。两只相同的电阻串联，中点不接负载时，各分到 3 V；中点接入负载后，要重新计算。','m01','看接负载后怎样变化'),
      ('偏置','信号可以骑在直流上',diagram('波形在 2 伏直流附近上下摆动，峰值 3 伏、谷值 1 伏',
       path('M37 12v72h148',SOFT,1.4)+path('M37 46h143',GREEN,1,'stroke-dasharray="4 3"')
       +path('M37 46Q54.5 6 72 46T107 46T142 46T177 46',OCHRE,2)+label(5,30,'3 V',INK,11)+label(5,49,'2 V',GREEN,11)+label(5,69,'1 V',INK,11)+label(148,97,'时间',INK,11)),
       '橙线最高 3 V、最低 1 V；中线 2 V 是直流分量，摆动的峰值是 1 V。分析放大器时，先求没有输入变化时的工作点。','m03','找直流工作点'),
      ('增益','负号表示摆动方向相反',diagram('反相放大器对输入正 0.1 伏的小变化产生负 0.2 伏的输出变化',
       box(70,32,60,36,'#edf6f0',SOFT,5)+label(100,55,'× (−2)',INK,15,'middle')+path('M15 50h50m-5-4 5 4-5 4M132 50h49m-5-4 5 4-5 4',GREEN,1.7)
       +label(37,26,'+0.1 V',GREEN,12,'middle')+label(159,79,'−0.2 V',OCHRE,12,'middle')),
       '封面反相电路在线性区且运放理想时，增益 = −20 kΩ ÷ 10 kΩ = −2。输入上升 0.1 V，输出下降 0.2 V；若撞到电源限制，就不能照推。','m08','从负反馈读懂运放')]))

# CIRCUITS / initially discharged capacitor, 5 V step. y = 197 − 108(1 − exp(−t)).
import math

def rc_path(x,y,dx,dy,stop):
    return 'M'+' L'.join(f'{x+dx*t:.2f} {y-dy*(1-math.exp(-t)):.2f}' for t in (i/24 for i in range(round(stop*24)+1)))

ce=(path('M239 58v140h321',MUTED,1.4)+path('M239 89h319M309 128.7v69',MUTED,1,'stroke-dasharray="4 5"')
    +path('M239 197h-26M239 197V89h316',PALE,1.6,'stroke-dasharray="6 5"')
    +path(rc_path(239,197,70,108,4.5),GOLD,3)+dot(309,128.7,GOLD,4)
    +label(233,77,'U / V',MUTED,12,'end')+label(228,93,'5',PALE,13,'end')+label(229,202,'0',MUTED,13,'end')
    +label(310,217,'τ',GOLD,14,'middle')+label(326,149,'3.16 V',GOLD,15)+label(552,216,'t',PALE,14)
    +label(409,66,'STEP → RC',MINT,13))
circuit=(
    hero('circuit','03   /   STEP RESPONSE','CAPACITOR VOLTAGE   /   τ = RC',ce),
    icon('M5 19h9m0-7v14m7-14v14m0-7h10',path('M6 8h10m-5-3v6',GOLD,1.6)),
    primer('读图从参考方向开始','先问电压跨哪两点、电流往哪儿算；换路之后，再问哪一个量不能突然改变。',[
      ('电位差','红表笔和黑表笔不能互换',diagram('A 点 5 伏、B 点 2 伏时，红接 A 黑接 B，电压读数为正 3 伏',
       dot(27,66,OCHRE,4)+dot(169,66,GREEN,4)+path('M27 66V44h31m80 0h31v22',GREEN,1.7)+box(58,23,80,41,'#edf6f0',SOFT,5)
       +label(98,50,'+3 V',INK,20,'middle')+label(24,86,'A · 5 V',OCHRE,12,'middle')+label(165,86,'B · 2 V',GREEN,12,'middle')+label(49,34,'+',OCHRE,12)+label(143,34,'−',GREEN,12)),
       'A 与 B 对同一参考点分别是 5 V、2 V。红接 A、黑接 B，读 U_AB = 5 − 2 = +3 V；交换表笔就是 −3 V。','m01','学会先标方向'),
      ('节点','流入总量等于流出总量',diagram('3 毫安流入节点，1 毫安和 2 毫安分别流出',
       path('M19 50h73m-15-5 8 5-8 5M95 50l58-30m-12 1 8 1-4 8M95 50l58 30m-10-11 5 8-9 1',GREEN,2)+dot(95,50,GREEN,4)
       +label(21,35,'3 mA',INK,13)+label(153,22,'1 mA',INK,12)+label(153,86,'2 mA',INK,12)),
       '把导线接在一起的点圈出来，按箭头列式：3 mA = 1 mA + 2 mA。这是基尔霍夫电流定律（KCL），不要求两条支路平分电流。','m03','把节点写成方程'),
      ('暂态','电容电压要用时间建立',diagram('零初值的一阶 RC 在单位时间常数处上升到终值的约 63.2%',
       path('M23 14v65h158',SOFT,1.4)+path('M23 24h158M57 44v35',GREEN,1,'stroke-dasharray="3 3"')
       +path(rc_path(23,79,34,55,4.5),OCHRE,2.2)+dot(57,44.2,OCHRE,3)+label(69,59,'63.2%',OCHRE,13)+label(55,93,'τ',INK,13)+label(120,19,'终值',INK,11)),
       '从 0 V 经电阻向电容充电，电源恒为 5 V。经过一个时间常数 τ = RC，电容约为 5×0.632 = 3.16 V，还不是 5 V。','m06','沿时间读换路响应')]))

# PROBABILITY / normalized density f(x)=2x for 0<=x<=1, zero outside.
pe=(path('M235 55v145h320',MUTED,1.4)
    +'<path d="M375 200v-66l140-66v132z" fill="#f3c780" fill-opacity=".35"/>'
    +''.join(path(f'M{x} 197V{200-132*(x-235)/280:.1f}',GOLD,.8,'opacity=".48"') for x in range(382,515,10))
    +path('M212 200h23L515 68M515 200h41',MINT,2.6)+path('M375 134v66M515 68v132',GOLD,1.3,'stroke-dasharray="4 4"')
    +label(221,57,'f(x)',PALE,14)+label(231,219,'0',MUTED,12)+label(373,219,'½',PALE,15,'middle')
    +label(516,219,'1',MUTED,12,'middle')+label(553,216,'x',PALE,13)+label(220,73,'2',MUTED,13,'end')
    +label(441,164,'¾',GOLD,30,'middle')+label(319,86,'f(x) = 2x',MINT,14))
prob=(
    hero('probability','04   /   DENSITY ATLAS','SHADED AREA   /   P(X ≥ ½) = ¾',pe),
    icon('M6 7v22h24M7 28l21-18v18',path('M19 27v-8m4 8V16',GOLD,1.3)),
    primer('概率先看：哪些结果算在内？','同一句“有多大可能”，离散情况可以数，增加条件要换范围，连续情况则要算面积。',[
      ('事件','先列出一次试验所有结果',diagram('一枚公平骰子的六种点数中，2、4、6 为偶数，被标色',
       ''.join(box(19+(i%3)*57,13+(i//3)*39,46,31,'#dcf1e2' if (i+1)%2==0 else '#f8faf8',GREEN if (i+1)%2==0 else SOFT,6)
       +label(42+(i%3)*57,35+(i//3)*39,str(i+1),GREEN if (i+1)%2==0 else INK,17,'middle') for i in range(6))),
       '掷一枚公平的六面骰子，事件“偶数”包含 2、4、6。六种结果等可能，所以概率是 3/6 = 1/2。若骰子不公平，就不能只数个数。','m01','把事件写成集合'),
      ('条件','已知信息会缩小分母',diagram('已知点数大于 3，只保留 4、5、6，其中 4 与 6 为偶数',
       ''.join(box(18+i*57,27,47,36,'#dcf1e2' if n%2==0 else '#faf5ed',GREEN if n%2==0 else SOFT,6)
       +label(41+i*57,52,str(n),GREEN if n%2==0 else INK,20,'middle') for i,n in enumerate((4,5,6)))+label(99,86,'2 个偶数 / 3 个候选',INK,12,'middle')),
       '现在有人告诉你“点数大于 3”。只在 4、5、6 里数，三种仍等可能，其中两个是偶数。所以条件概率从 1/2 变成 2/3。','m02','学会换分母'),
      ('密度','连续量要量面积，不读高度',diagram('密度 2x 在零到一区间围成面积为 1 的三角形，其右半区间下方面积为 3/4',
       '<path d="M98 77V48L164 19v58z" fill="#f0d8a7"/>'+path('M32 11v66h149M32 77l132-58',GREEN,1.8)+path('M98 48v29M164 19v58',OCHRE,1.2,'stroke-dasharray="3 3"')
       +label(31,93,'0',INK,11)+label(98,93,'½',INK,13,'middle')+label(164,93,'1',INK,11,'middle')+label(137,64,'¾',OCHRE,20,'middle')+label(59,22,'f(x) = 2x',INK,12)),
       '只在 0 到 1 之间取密度 2x，区间外密度为 0。整块三角形面积为 1；左半区面积为 ½×½×1 = ¼，所以右半区概率为 ¾。','m04','从图上读概率')]))

# ORGANIZATION / elementary five-stage, one-cycle-per-stage, no stalls.
stages=('IF','ID','EX','MEM','WB')
pipe=(label(177,70,'CYCLE',MUTED,11)+''.join(label(261+44*i,70,str(i+1),PALE,13,'middle') for i in range(7))
      +''.join(label(189,105+43*r,f'I{r+1}',MINT,14) for r in range(3))
      +''.join(box(240+44*(r+j),83+43*r,41,29,'#3e7363' if j!=2 else '#f4d09d',MUTED if j!=2 else GOLD,4)
      +label(260.5+44*(r+j),102.5+43*r,st,PALE if j!=2 else '#4a3a2c',11,'middle') for r in range(3) for j,st in enumerate(stages))
      +path('M240 217h303m-5-4 6 4-6 4',MUTED,1.3)+label(383,204,'3 instructions / 7 cycles',PALE,12,'middle'))
comp=(
    hero('organization','05   /   PIPELINE SPACE–TIME','IF · ID · EX · MEM · WB',pipe),
    icon('M7 9h9v4H7zM12 16h9v4h-9zM17 23h9v4h-9z',path('M19 11h9m-4 7h6',GOLD,1.2)),
    primer('先分清：编码、地址和节拍','一台计算机存的是位，取数据靠地址，完成一条指令则要走过若干节拍。',[
      ('编码','同一串位可以有两种读法',diagram('四位 1101，从左到右按无符号权重 8、4、2、1，按补码权重负 8、4、2、1',
       ''.join(box(24+i*42,17,35,27,'#edf6f0',SOFT,4)+label(41+i*42,37,b,INK,17,'middle')
       +label(41+i*42,63,w,GREEN,13,'middle')+label(41+i*42,84,sw,OCHRE,13,'middle') for i,(b,w,sw) in enumerate(zip('1101',('8','4','2','1'),('−8','4','2','1'))))),
       '看 1101：按绿色位权读无符号数，是 8+4+1 = 13；按棕色位权读四位补码，是 −8+4+1 = −3。题目必须先说明编码。','m02','再读同一串位'),
      ('存储','地址不是该地址的内容',diagram('两个字节单元，地址为十六进制 20 和 21，其中存放的数分别为十六进制 A5 和 03',
       label(44,22,'地址',INK,12,'middle')+label(131,22,'内容（1 字节）',INK,12,'middle')
       +''.join(box(94,29+i*27,75,24,'#edf6f0',SOFT,4)+label(43,46+i*27,a,INK,14,'middle')+label(132,46+i*27,v,GREEN,14,'middle')
       +path(f'M69 {41+i*27}h18m-4-3 4 3-4 3',GREEN,1.3) for i,(a,v) in enumerate((('0x20','0xA5'),('0x21','0x03'))))),
       '0x 表示后面是十六进制。图中每格存 1 字节；读地址 0x20，取到的是 0xA5。地址告诉你去哪儿找，不是取回的数据。','m04','从地址找到数据'),
      ('流水','完成一条与连续完成不是一回事',diagram('两条指令通过取指、译码、执行三个简化阶段，共四拍完成',
       ''.join(label(58+j*38,17,str(j+1),INK,12,'middle') for j in range(4))
       +label(1,41,'I₁',INK,13)+label(1,66,'I₂',INK,13)
       +''.join(box(39+38*(i+j),25+i*25,36,21,'#edf6f0' if j!=2 else '#f6e3c8',SOFT,3)+label(57+38*(i+j),40+i*25,st,INK,11,'middle')
       for i in range(2) for j,st in enumerate(('取指','译码','执行')))+label(102,93,'横向每列为一拍',INK,11,'middle')),
       '先看三段简化模型：每段一拍、没有停顿。第一条第 3 拍末完成，第二条第 4 拍末完成。重叠提高连续产出速度，并没让一条指令只走一拍。','m08','区分延迟和吞吐率')]))

ART = {'digital-circuits':digital, 'analog-electronics':analog, 'circuit-analysis':circuit,
       'probability':prob, 'computer-organization':comp}

