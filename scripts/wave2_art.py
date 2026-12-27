"""Second wave of five subject-specific artworks and beginner readers.

The shared figure helpers keep the existing mature component vocabulary.
ART[slug] = (hero SVG, brand icon SVG, foundation section).
All diagrams are original. Numeric examples follow the lessons and local labs.
"""
from wave1_art import (MINT, GOLD, PALE, MUTED, INK, GREEN, OCHRE, SOFT,
                       path, label, dot, box, hero, icon, diagram, primer)

DASH = 'stroke-dasharray="4 4"'
LIGHT = '#e7f1eb'
WHEAT = '#f4dfbc'

def trail(points, color=GREEN, width=2):
    return path('M'+'L'.join(f'{x:.2f} {y:.2f}' for x,y in points), color, width)

def arrow(x1, y1, x2, y2, color=GREEN, w=1.6):
    from math import atan2, cos, sin
    a=atan2(y2-y1,x2-x1)
    l=5.5
    u,v=x2-l*cos(a-.55),y2-l*sin(a-.55)
    s,t=x2-l*cos(a+.55),y2-l*sin(a+.55)
    return path(f'M{x1} {y1}L{x2} {y2}M{u:.2f} {v:.2f}L{x2} {y2}L{s:.2f} {t:.2f}',color,w)

# Calculus: y=x². Origin (234,211); scale 106 px/x, 31 px/y.
# A=(1,1), B=(2,4), secant slope 3, tangent at A has slope 2.
cal_h=(path('M234 53v158h328',MUTED,1.2)
    +''.join(path(f'M{234+106*i} 53v158',MUTED,.7,'opacity=".25"')+label(234+106*i,227,str(i),MUTED,12,'middle') for i in (1,2,3))
    +''.join(path(f'M234 {211-31*i}h328',MUTED,.7,'opacity=".25"')+label(226,215-31*i,str(i),MUTED,12,'end') for i in (1,2,3,4,5))
    +trail([(234+106*x,211-31*x*x) for x in (i/48 for i in range(109))],MINT,2.9)
    +path('M340 180H446V87',GOLD,1.3,DASH)
    +path('M316 201L468 67',PALE,1.6)
    +path('M292 208L487 94',GOLD,2.4)
    +dot(340,180,PALE,4)+dot(446,87,PALE,4)
    +label(322,169,'A',PALE,13)+label(455,77,'B',PALE,13)
    +label(392,195,'Δx = 1',GOLD,12,'middle')+label(454,139,'Δy = 3',GOLD,12)
    +label(550,58,'y=x²',MINT,14,'end')+label(217,53,'y',MUTED,14)+label(568,217,'x',MUTED,14)
    +path('M194 73h20',PALE,1.6)+label(192,66,'割线',PALE,11)
    +path('M194 128h20',GOLD,2.4)+label(192,120,'切线',GOLD,11))
# Exact limit example: f(x) = (x²−1)/(x−1) = x+1 for x≠1.
limit_fig=diagram('点从左和右沿 y=x+1 靠近空心点 (1,2)，但原式在 x=1 无定义',
    path('M24 12v68h157',SOFT,1.3)+path('M24 62l132-36',GREEN,2)
    +path('M90 44V80M24 44H90',SOFT,1,DASH)
    +'<circle cx="90" cy="44" r="4.8" fill="white" stroke="#16705c" stroke-width="2"/>'
    +arrow(37,51,72,43,OCHRE)+arrow(143,24,108,33,OCHRE)
    +label(14,48,'2',INK,11)+label(90,95,'1',INK,11,'middle')+label(165,93,'x',INK,11)
    +label(96,68,'此点空着',INK,11))
# One unit in each direction is 45 px. x,y ≥ 0, A=(1,1), B=(1.5,2.25)
slope_fig=diagram('曲线上 A 在 (1,1)、B 在 (1.5,2.25)，割线斜率为 2.5',
    path('M23 7v74h151',SOFT,1.4)
    +trail([(23+64*x,81-28*x*x) for x in (i/64 for i in range(100))])
    +path('M87 53h32v-35',GREEN,1.2,DASH)+path('M87 53L119 18',OCHRE,2.4)
    +dot(87,53,OCHRE)+dot(119,18,OCHRE)
    +label(74,47,'A',INK,11)+label(122,16,'B',INK,11)
    +label(103,66,'0.5',INK,11,'middle')+label(124,39,'1.25',INK,11)
    +label(81,95,'1',INK,11)+label(114,95,'1.5',INK,11))
# [0,1], f(x)=x²; right-endpoint rectangles, n=4, widths ¼.
area_fig=diagram('区间零到一的四个等宽右端矩形，覆盖 y=x² 曲线下的全部面积并略大',
    path('M26 10v70h144',SOFT,1.3)
    +''.join(box(26+32*i,80-60*((i+1)/4)**2,32,60*((i+1)/4)**2,WHEAT,'#c9aa72') for i in range(4))
    +trail([(26+128*x,80-60*x*x) for x in (i/60 for i in range(61))])
    +label(154,14,'y=x²',GREEN,11,'end')+label(26,95,'0',INK,11,'middle')+label(154,95,'1',INK,11,'middle')
    +label(14,24,'1',INK,11)+label(91,96,'每条宽 ¼',INK,11,'middle'))
calc=(
    hero('calc','06   /   LOCAL RATE','SECANT → TANGENT   /   f′(1)=2',cal_h),
    icon('M7 7v22h23M8 28Q22 27 28 8',path('M14 28L29 15',GOLD,1.6)),
    primer('靠近、变化、累积：微积分的三种动作','不要先背求导表。先看曲线上一个点的附近发生了什么，再把许多小变化加起来。',[
        ('极限','靠近某点不等于代入某点',limit_fig,
        '当 x 不等于 1 时，(x²−1)/(x−1) 可约成 x+1。让 x 从左右靠近 1，结果都靠近 2；原式在 x=1 却没有定义。这个趋近的数才叫极限。','m01','从两边靠近一个点'),
        ('导数','从平均坡度到瞬时坡度',slope_fig,
        '图中 A=(1,1)、B=(1.5,2.25)。纵向增加 1.25，横向增加 0.5，割线斜率为 2.5。让 B 向 A 靠近，斜率趋近 2；这正是 y=x² 在 x=1 的导数。','m02','改变两点间距'),
        ('积分','把薄条面积相加',area_fig,
        '在 [0,1] 上用四个等宽矩形，每条宽 1/4，用右端的 y 值作高度，得到面积上估计。把条分得越来越细，和趋近曲线下的真面积 1/3。','m05','用矩形估计面积')]))

# Electrical / ideal transformer, N1=120, N2=60, RMS 12 V and 6 V.
# Coil symbols face each other; no conductor connects the two sides.
trans=(path('M364 69v135M378 69v135',MUTED,5.5)
    +path('M272 80H329c24 0 24 24 0 24c24 0 24 24 0 24c24 0 24 24 0 24c24 0 24 24 0 24H272',MINT,2.7)
    +path('M475 80H414c-28 0-28 48 0 48c-28 0-28 48 0 48H475',GOLD,2.7)
    +''.join(dot(x,y,PALE,4) for x in (272,475) for y in (80,176))
    +label(269,68,'120 匝',MINT,13,'middle')+label(476,68,'60 匝',GOLD,13,'middle')
    +label(266,119,'12 V',MINT,22,'end')+label(266,139,'AC RMS',MUTED,11,'end')
    +label(481,119,'6 V',GOLD,22)+label(481,139,'AC RMS',MUTED,11)
    +label(371,223,'交变磁通',MUTED,11,'middle')
    +path('M305 214H438',MUTED,1,DASH))
meter_fig=diagram('电源与电阻串联，红色表笔接电阻上端，黑色接下端，电压表并在电阻两端',
    path('M34 25H111V36M111 62V75H34V56M34 44V25',GREEN,1.5)
    +path('M19 44h30M26 56h16',GREEN,2)
    +box(105,36,12,26,LIGHT,GREEN,2)+label(121,54,'R',INK,12)
    +path('M111 25H159V32',OCHRE,2)+path('M111 75H159V65',INK,1.7)
    +'<circle cx="159" cy="48" r="16" fill="#f7fbf8" stroke="#16705c" stroke-width="1.5"/>'
    +label(159,53,'V',GREEN,13,'middle')+label(168,29,'+',OCHRE,13)+label(169,75,'−',INK,13)
    +dot(111,25,GREEN)+dot(111,75,GREEN))
xf_fig=diagram('理想交流变压器，一次120匝、12伏，二次60匝、6伏',
    path('M98 15v70M104 15v70',SOFT,3)
    +path('M48 20H78c16 0 16 15 0 15c16 0 16 15 0 15c16 0 16 15 0 15c16 0 16 15 0 15H48',GREEN,1.9)
    +path('M151 20H126c-15 0-15 30 0 30c-15 0-15 30 0 30H151',OCHRE,1.9)
    +label(30,15,'120 匝',INK,11,'middle')+label(170,15,'60 匝',INK,11,'middle')
    +label(41,54,'12 V',GREEN,13,'end')+label(158,54,'6 V',OCHRE,13))
speed_fig=diagram('2 秒的计数时间窗内计得 96 个脉冲，每转有两个标记，代表 48 转',
    path('M17 55h168',SOFT,1)+path('M23 55v-24h12v24h12v-24h12v24h12M129 55v-24h12v24h12v-24h12v24h12',GREEN,1.8)
    +label(102,42,'···',GREEN,18,'middle')
    +path('M23 62v10h154V62',OCHRE,1.5)+label(100,85,'2 秒计到 96 脉冲',OCHRE,12,'middle')
    +label(100,17,'每转 2 个标记',INK,12,'middle'))
ee=(
    hero('electrical','07   /   INDUCTIVE COUPLING','IDEAL TRANSFORMER   /   U₂/U₁=½',trans),
    icon('M7 8h4c7 0 7 6 0 6c7 0 7 6 0 6c7 0 7 6 0 6H7M18 7v22m3-22v22',path('M29 8h-3c-5 0-5 9 0 9c-5 0-5 9 0 9h3',GOLD,1.5)),
    primer('三样读数：端电压、变压比、转速','电工电子从测量开始，再看能量怎样从一个电路传到另一个电路，以及怎样把计数换成机械读数。以下均为理想教学模型。',[
        ('电压','电压表跨在元件两端',meter_fig,
        '图中 V 表并接在电阻两端，红表笔接上端，黑表笔接下端。电压是两点的电位差，不是从导线里流过的东西；量电流要采用串联的理想测量模型。','m01','辨认端点和测量量'),
        ('变压器','匝数减半，理想电压也减半',xf_fig,
        '一次 120 匝接 12 V 交流（有效值），二次 60 匝，理想二次电压为 6 V。两套绕组没有导线直连；铁芯耦合交变磁通，并不凭空增加能量。','m06','比较匝数和负载'),
        ('测速','脉冲数不是转数',speed_fig,
        '2 秒内计得 96 脉冲，每转产生 2 个脉冲，则转了 48 圈，即每秒 24 圈、每分钟 1440 圈。只有标记数和计时窗口都确定，才能得到转速。','m07','计算旋转读数')]))

# C: x,y swap through pointers in the exact lab trace; temp preserves old x.
def c_register(x,y,name,num,old=False):
    return (box(x,y,64,38,'#396b5c' if old else '#dcbf8e',MUTED,4)
            +label(x+32,y-6,name,PALE,12,'middle')
            +label(x+32,y+25,num,PALE if old else '#403729',20,'middle'))
c_h=(label(183,60,'BEFORE',MUTED,12)+label(452,60,'AFTER',MUTED,12)
    +c_register(205,91,'*p (x)','4',True)+c_register(205,173,'*q (y)','9',True)
    +c_register(470,91,'*p (x)','9')+c_register(470,173,'*q (y)','4')
    +path('M269 110H305V145H416V192H469',GOLD,2.4)+path('M269 192H318V110H469',MINT,2.4)
    +path('M461 105l8 5-8 5M461 187l8 5-8 5',PALE,1.6)
    +box(340,128,64,31,'#16483f',GOLD,5)+label(372,148,'tmp=4',GOLD,13,'middle')
    +label(333,87,'*p = *q;',MINT,13)+label(327,214,'*q = tmp;',GOLD,13))
average_fig=diagram('整数 7 除以整数 2 得整数 3；整数 7 除以浮点数 2.0 得 3.5',
    box(14,16,172,29,LIGHT,SOFT,6)+box(14,54,172,29,WHEAT,SOFT,6)
    +label(26,35,'7 / 2',INK,16)+arrow(90,31,131,31,GREEN)+label(163,35,'3',GREEN,18,'middle')
    +label(26,73,'7 / 2.0',INK,16)+arrow(99,68,131,68,OCHRE)+label(163,73,'3.5',OCHRE,18,'middle'))
array_fig=diagram('int a[3] 数组三个元素的下标为零、一、二，分别存储负7、负2、负5',
    label(14,27,'下标',INK,11)+label(14,67,'数值',INK,11)
    +''.join(box(52+46*i,35,42,48,WHEAT if i==1 else LIGHT,SOFT,5)+label(73+46*i,27,str(i),INK,13,'middle')+label(73+46*i,65,n,OCHRE if i==1 else GREEN,17,'middle') for i,n in enumerate(('−7','−2','−5'))))
pointer_fig=diagram('指针 p 存的是 x 的地址，箭头指到 x，x 中存放数字4',
    box(17,25,67,48,LIGHT,SOFT,5)+box(120,25,65,48,WHEAT,SOFT,5)
    +label(50,19,'p',INK,13,'middle')+label(152,19,'x',INK,13,'middle')
    +label(50,56,'&x',GREEN,17,'middle')+label(152,56,'4',OCHRE,18,'middle')
    +arrow(84,48,119,48,GREEN)+label(152,88,'*p = 4',INK,13,'middle'))
clang=(
    hero('c-lang','08   /   MEMORY TRACE','POINTER SWAP   /   tmp PRESERVES OLD x',c_h),
    icon('M14 8l-9 10 9 10M23 8l8 10-8 10',path('M20 10l-5 16',GOLD,1.5)),
    primer('从变量、格子到指向格子的地址','把程序当作一串要执行的指令。每一步都先读旧值，按规则算新值，再决定写到哪儿。',[
        ('类型','两个长得相近的式子却得出不同结果',average_fig,
        '在 C 语言里，7 和 2 都是整数，因此 7/2 得整数 3；7/2.0 有浮点数参与，所以得到 3.5。计算平均数时先让除法本身使用浮点运算，事后只改变显示格式不能救回整数舍掉的小数。','m01','按顺序读第一段程序'),
        ('数组','三个格子从 0 开始编号',array_fig,
        'int a[3]={-7,-2,-5} 表示三个整数。a[1] 是编号 1 的格子，值为 −2；有效下标到 2 为止。a[3] 不是第四个可以访问的元素。','m04','逐格读出数组元素'),
        ('指针','把位置存起来，随后沿位置取值',pointer_fig,
        'int *p = &amp;x; 中 &amp;x 是变量 x 的地址，p 保存它。若 x=4，表达式 *p 读出 4。给 *p 赋值会改动 x，而不是改指针 p 里保存的地址。','m06','看指针交换的每一步')]))

# OS scheduling lab: single CPU, all CPU-only jobs, no switch overhead.
jobs={'P1':(0,5),'P2':(1,2),'P3':(2,1)}
job_colors={'P1':('#75b69d','#153d33'),'P2':('#eed0a1','#493925'),'P3':('#b6cbc2','#183e34')}
def gantt(order,x,y,w,h,tone='hero'):
    seq=[];t=0
    if tone=='hero':
        tc=MUTED
    else:
        tc=INK
    for p in order:
        a,b=jobs[p];assert t>=a
        fc,lc=job_colors[p]
        seq.append(box(x+t*w,y,b*w,h,fc,'none',3)+label(x+(t+b/2)*w,y+h*.66,p,lc,12,'middle'))
        seq.append(label(x+t*w,y+h+15,str(t),tc,11,'middle'))
        t+=b
    seq.append(label(x+t*w,y+h+15,str(t),tc,11,'middle'))
    return ''.join(seq)

sched_h=(label(195,71,'P1: (0,5)  P2: (1,2)  P3: (2,1)',MUTED,12)
    +label(195,90,'到达 / CPU 服务时长（ms）',MUTED,11)
    +label(195,116,'先来先服务',PALE,12)
    +gantt(('P1','P2','P3'),195,123,45,30)
    +label(195,184,'非抢占短作业优先',PALE,12)
    +gantt(('P1','P3','P2'),195,191,45,30))
# Hero labels explicitly define pairs as arrival/service, not end times.
states_fig=diagram('就绪状态获得 CPU 后运行，时间片到期回到就绪；运行遇到 I/O 阻塞，设备完成后回到就绪',
    box(10,12,60,28,LIGHT,SOFT,5)+box(130,12,60,28,LIGHT,SOFT,5)
    +box(70,68,60,28,WHEAT,SOFT,5)
    +label(40,30,'就绪',INK,13,'middle')+label(160,30,'运行',INK,13,'middle')+label(100,86,'阻塞',OCHRE,13,'middle')
    +arrow(70,18,130,18,GREEN)+arrow(130,34,70,34,GREEN)
    +arrow(155,40,120,68,OCHRE)+arrow(80,68,45,40,GREEN)
    +label(100,10,'派工',INK,10,'middle')+label(100,48,'时间片到',INK,10,'middle')
    +label(21,60,'I/O完成',INK,10)+label(150,60,'等I/O',INK,10))
queue_fig=diagram('先来先服务，P1运行0至5毫秒、P2运行5至7毫秒、P3运行7至8毫秒；P2在1毫秒到达',
    gantt(('P1','P2','P3'),15,38,21,25,'light')
    +path('M36 35V14h84',OCHRE,1.3,DASH)+label(125,18,'P2到达',OCHRE,11)
    +label(15,96,'P2 等待：5−1 = 4 ms',INK,12))
pages_fig=diagram('举例，页大小 256 字节，逻辑页号 2 映射到物理页框 5，偏移 7 保持不变',
    label(13,19,'逻辑地址',INK,11)
    +box(68,6,55,26,LIGHT,SOFT,4)+box(125,6,55,26,WHEAT,SOFT,4)
    +label(95,24,'页 2',GREEN,13,'middle')+label(152,24,'偏移 7',OCHRE,12,'middle')
    +arrow(95,34,95,62,GREEN)+arrow(152,34,152,62,OCHRE)+label(13,52,'查页表',INK,11)
    +label(13,84,'物理地址',INK,11)
    +box(68,64,55,26,LIGHT,SOFT,4)+box(125,64,55,26,WHEAT,SOFT,4)
    +label(95,82,'框 5',GREEN,13,'middle')+label(152,82,'偏移 7',OCHRE,12,'middle'))
os=(
    hero('os','09   /   CPU DISPATCH','SAME JOBS   /   DIFFERENT WAIT TIMES',sched_h),
    icon('M7 10h21M7 18h21M7 26h21',box(7,8,11,4,PALE,r=1)+box(14,16,9,4,GOLD,r=1)+box(22,24,6,4,PALE,r=1)),
    primer('三条线：等谁、谁先做、地址去哪儿','把操作系统看成一套决定规则，而不只是一个桌面。它安排程序何时占用 CPU，也让程序用各自的逻辑地址访问内存。',[
        ('进程','等待设备与等待 CPU 不同',states_fig,
        '就绪：可以运行，只是等 CPU；运行：已经拿到 CPU；阻塞：正在等其他事件（如 I/O 完成）。时间片用完的运行者回到就绪，而设备完成通常让阻塞者回到就绪。','m02','读懂进程状态转换'),
        ('调度','画时间轴，再算等待',queue_fig,
        '同一台单核 CPU，无 I/O 阻塞和切换开销。P1 先运行 5 ms；P2 在 1 ms 到达、5 ms 开始，所以等了 4 ms。先画每个人在哪段时间运行，再计算周转、响应、等待。','m03','换一种规则推演'),
        ('内存','换页号，页内位置不变',pages_fig,
        '假设一页 256 字节。逻辑地址 2×256+7，查页表知页 2 在物理页框 5，于是物理地址是 5×256+7=1287。变的是页的位置，不是这次访问的页内偏移 7。','m06','跟着页表翻译地址')]))

# Information theory: optimal prefix code for dyadic weather probabilities
# matching the lab: 0,10,110,111. Expected length exactly 7/4 bits.
def node(x,y,leaf=False):
    return dot(x,y,GOLD if leaf else MINT,4 if leaf else 3.3)
def branch(x1,y1,x2,y2,b):
    mx=(x1+x2)/2;my=(y1+y2)/2
    return path(f'M{x1} {y1}H{mx}V{y2}H{x2}',MINT if b=='0' else MUTED,1.6)+label(mx+5,my-3,b,PALE,11)
tree_h=(branch(206,132,372,65,'0')+branch(206,132,312,157,'1')
    +branch(312,157,420,116,'0')+branch(312,157,402,182,'1')
    +branch(402,182,480,163,'0')+branch(402,182,480,218,'1')
    +node(206,132)+node(312,157)+node(402,182)
    +node(372,65,True)+node(420,116,True)+node(480,163,True)+node(480,218,True)
    +label(381,70,'晴  ½  0',GOLD,15)+label(429,121,'阴  ¼  10',GOLD,15)
    +label(488,168,'雨  ⅛  110',GOLD,13)+label(488,223,'雪  ⅛  111',GOLD,13)
    +label(198,135,'1',PALE,12,'end')+label(309,180,'½',PALE,12,'end')+label(398,205,'¼',PALE,12,'end'))
information_fig=diagram('概率二分之一事件的自信息为1位，概率八分之一事件的自信息为3位',
    label(14,18,'p = ½',INK,12)+box(55,6,132,17,'#f1f5f2',SOFT,3)+box(55,6,66,17,GREEN,r=3)
    +label(14,48,'p = ⅛',INK,12)+box(55,36,132,17,'#f1f5f2',SOFT,3)+box(55,36,16.5,17,OCHRE,r=3)
    +label(85,72,'1 bit',GREEN,12,'middle')+label(85,91,'3 bit',OCHRE,12,'middle')
    +box(119,61,17,15,GREEN,r=3)+''.join(box(119+i*19,80,17,15,OCHRE,r=3) for i in range(3)))
decode_fig=diagram('二进制流011010按前缀码切成0、110、10，对应晴、雨、阴',
    box(14,16,28,32,LIGHT,SOFT,5)+box(46,16,72,32,WHEAT,SOFT,5)+box(122,16,64,32,LIGHT,SOFT,5)
    +label(28,39,'0',GREEN,17,'middle')+label(82,39,'110',OCHRE,17,'middle')+label(154,39,'10',GREEN,17,'middle')
    +arrow(28,50,28,68,GREEN)+arrow(82,50,82,68,OCHRE)+arrow(154,50,154,68,GREEN)
    +label(28,86,'晴',INK,15,'middle')+label(82,86,'雨',INK,15,'middle')+label(154,86,'阴',INK,15,'middle'))
channel_fig=diagram('在二元独立翻转概率为一半的信道中，任一输入0或1对应输出0和1各一半',
    path('M40 28H159M40 73H159',GREEN,1.8)+path('M40 28L159 73M40 73L159 28',OCHRE,1.6)
    +''.join(box(x,y,27,26,LIGHT,SOFT,5)+label(x+13.5,y+18,str(v),INK,14,'middle') for x in (13,159) for y,v in ((15,0),(60,1)))
    +box(81,20,36,18,'white',r=4)+label(99,33,'½',GREEN,12,'middle')
    +box(81,64,36,18,'white',r=4)+label(99,77,'½',GREEN,12,'middle')
    +dot(76,42,'white',8)+label(76,46,'½',OCHRE,11,'middle')+dot(124,42,'white',8)+label(124,46,'½',OCHRE,11,'middle')
    +label(26,11,'输入',INK,10,'middle')+label(173,11,'输出',INK,10,'middle'))
info=(
    hero('info','10   /   PREFIX TREE','AVERAGE LENGTH   /   1.75 bit',tree_h),
    icon('M6 18h8m0-10v20m0-20h7m-7 20h7m0-20v7m0-7h8m-8 7h8',dot(29,8,GOLD,2)+dot(29,15,GOLD,2)+dot(21,28,GOLD,2)),
    primer('从消息的意外程度，到能否找回消息','信息论中的“信息量”可按概率计算，不等于消息的情感价值。编码在节省位数，信道则关心接收者还能知道什么。',[
        ('信息量','越少见的结果，单次信息量越大',information_fig,
        '事前概率 p=1/2 的结果出现，带来自信息 −log₂(1/2)=1 bit；概率 1/8 的结果出现，是 3 bit。熵却是所有可能结果自信息的概率加权平均，不能只拿最少见的一种算。','m01','算一次与算平均'),
        ('编码','不需要空格，也能找回字',decode_fig,
        '使用晴=0、阴=10、雨=110、雪=111。收到 011010，从左向右读，到码字末端便译出一个符号，再重新开始。得到晴、雨、阴。任一码字都不是另一个完整码字的开头。','m04','沿前缀规则解码'),
        ('信道','错误率 50% 可能让消息无法区分',channel_fig,
        '假设每一位独立以一半概率翻转：输入 0、1 时，输出都各有一半概率为 0 或 1。接收结果不再帮助辨认输入。若反而每位都翻转、且规律已知，对输出逐位取反就能无误恢复。','m06','比较翻转线')]))

ART={'calculus':calc,'electrical-electronic-engineering':ee,'c-language':clang,
     'operating-systems':os,'information-theory':info}

