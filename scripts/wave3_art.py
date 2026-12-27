"""Third wave: five course covers, brand marks and introductory illustrated readings.

ART[slug] = (hero SVG, icon SVG, primer HTML), as in wave1_art.
Coordinates and values are computed for the small examples in each course's lab.
"""
from wave1_art import (MINT, GOLD, PALE, MUTED, INK, GREEN, OCHRE, SOFT,
                       path, label, dot, box, hero, icon, diagram, primer)
from wave2_art import arrow, LIGHT, WHEAT, DASH


def tag(x, y, w, h, s, fg=GREEN, bg=LIGHT, edge=SOFT, fs=13):
    return (box(x, y, w, h, bg, edge, 4)
            + label(x + w/2, y + h/2 + .34*fs, s, fg, fs, 'middle'))


def shelf(x, y, n, name, color=GREEN):
    # Books are counted by visible spines rather than just the numeral.
    return (path(f'M{x} {y}v21h46v-21', INK, 1.4)
            + ''.join(box(x+4+j*9, y+4+(j%2)*2, 7, 16-(j%2)*2, color, r=1)
                      for j in range(n))
            + label(x+23, y+36, f'{name}：{n}', INK, 11, 'middle'))


# Database systems: join three readers to four Loan rows; one padded result.
def join_hero():
    xs = (215, 441)
    rows = (76, 135, 194)
    ends = (67, 98, 129, 160, 193)
    links = [(0, 0), (0, 1), (1, 2), (1, 3), (2, 4)]
    return (label(xs[0], 58, 'Reader / 读者', MUTED, 12)
            + label(xs[1], 50, '结果 / 书号 bid', MUTED, 12)
            + ''.join(path(f'M296 {rows[i]+4} C349 {rows[i]+4} 377 {ends[j]+6} 438 {ends[j]+6}',
                           GOLD if j == 4 else MINT, 1.7, DASH if j == 4 else '')
                      for i,j in links)
            + ''.join(tag(xs[0], y-9, 81, 27, n, PALE, '#285d51', MUTED)
                      for y,n in zip(rows, ('1 · 青', '2 · 岚', '3 · 舟')))
            + ''.join(tag(xs[1], y-6, 85, 24, n, '#413320' if j==4 else PALE,
                          GOLD if j==4 else '#285d51', GOLD if j==4 else MUTED)
                      for j,(y,n) in enumerate(zip(ends, ('青 · 10', '青 · 20', '岚 · 10', '岚 · 30', '舟 · NULL'))))
            + label(365, 217, '无匹配，仍保留舟', GOLD, 11, 'middle'))


record_fig = diagram('一行借阅记录，读者号1、书号10、已归还时的借阅天数4',
    ''.join(label(39+61*i, 25, title, INK, 12, 'middle')
            + tag(10+61*i, 34, 57, 32, val, OCHRE if i==2 else GREEN,
                  WHEAT if i==2 else LIGHT, SOFT, 16)
            for i,(title,val) in enumerate((('rid','1'),('bid','10'),('days','4'))))
    + label(100, 88, '谁借的  ·  借哪本  ·  借几天', INK, 11, 'middle'))

count_fig = diagram('舟的左连接结果只有一行，书号为空；数结果行得到1，数非空书号得到0',
    tag(55, 5, 90, 27, '舟 | NULL', INK)
    + path('M100 32v11H53v10M100 43h47v10', GREEN, 1.5)
    + tag(5, 53, 94, 23, 'COUNT(*)', GREEN, LIGHT, SOFT, 12)
    + tag(101, 53, 94, 23, 'COUNT(l.bid)', OCHRE, WHEAT, SOFT, 12)
    + label(52, 93, '1 行', GREEN, 14, 'middle') + label(148, 93, '0 个书号', OCHRE, 13, 'middle'))

tx_fig = diagram('从 A 架取一本放入 B 架，起始 A3、B1，完整转移后 A2、B2',
    shelf(13, 10, 3, 'A') + shelf(69, 10, 1, 'B', OCHRE)
    + shelf(13, 58, 2, 'A') + shelf(69, 58, 2, 'B', OCHRE)
    + label(135, 27, '转移前', INK, 12) + arrow(153, 36, 153, 57, GREEN)
    + label(135, 76, '可提交', GREEN, 12))

database = (
    hero('database', '11   /   READING ROOM', 'LEFT JOIN   /   3 READERS → 5 ROWS', join_hero()),
    icon('M6 8h10v19H6zM21 12h9v15h-9zM7 14h8m-8 6h8m7-2h7',
         path('M16 17h5', GOLD, 2.2) + dot(21,17,GOLD,1.6)),
    primer('三人书室：从一行记录，到一次移书',
        '青、岚各借过两本书，舟没有借过。不要先数人头：先说清一行代表什么，再问查询到底数了什么。', [
        ('记录','给数字贴上列名',record_fig,
         '同一行的 1、10、4 不是三本书：读者号 1 的青借了书号 10，已归还，借了 4 天。若归还天数尚未知，记录为 NULL；若当天归还，记作 0。这两格含义不同。',
         'm01','读懂三人书室的数据'),
        ('连接','没借书，为什么还有一行？',count_fig,
         '用读者表左连接借阅表，要求每位读者都出现。舟没有匹配，系统仍保留一行，书号补 NULL。只看舟这一组，COUNT(*) 数行是 1，COUNT(l.bid) 只数非空书号是 0。',
         'm05','按人核对两种计数'),
        ('事务','从书架 A 移到 B 算一件事',tx_fig,
         '起初两架分别有 3 本和 1 本。从 A 取走一本，书还没到 B，不能算转移完成。两步都成功再提交，得到 2 和 2；若在提交前回滚，则回到 3 和 1。',
         'm08','沿时间线核对回滚')]))

# C++: same statement x += 2, argument n=3. Different object identities.
def binding_hero():
    stages = ((292,'绑定时'),(387,'执行后'),(484,'返回后'))
    return (''.join(label(x+32,62,t,MUTED,12,'middle') for x,t in stages)
            + label(183,98,'传值',MINT,16) + label(183,117,'int x',MUTED,12)
            + label(183,174,'传引用',GOLD,16) + label(183,193,'int& x',MUTED,12)
            + ''.join(tag(x,82,67,24,s,PALE,'#2c6658',MUTED)
                      for (x,_),s in zip(stages,('n: 3','n: 3','n: 3')))
            + ''.join(tag(x,112,67,24,s,MINT,'#224e43',MUTED)
                      for x,s in ((292,'x: 3'),(387,'x: 5')))
            + label(518,129,'副本已销毁',MUTED,11,'middle')
            + ''.join(tag(x,160,67,31,s,'#413522',GOLD,GOLD)
                      for (x,_),s in zip(stages,('n: 3','n: 5','n: 5')))
            + label(325,207,'x 是 n 的别名',GOLD,11,'middle')
            + ''.join(arrow(x,96,x+21,96,MINT)+arrow(x,176,x+21,176,GOLD) for x in (361,456)))


ref_fig = diagram('传值时 n 和 x 是两格；传引用时 n 和 x 是同一格的两个名字',
    label(12, 25, 'int x', INK, 12)
    + tag(79,6,48,29,'n: 3',GREEN) + tag(139,6,48,29,'x: 5',GREEN)
    + path('M10 46h180',SOFT,1,DASH)
    + label(12, 73, 'int& x', INK, 12)
    + tag(79,54,108,29,'n / x: 5',OCHRE,WHEAT)
    + label(133,96,'同一个对象',INK,10,'middle'))

life_fig = diagram('a 从4开始；b 复制得到4，自增为5后离开内层作用域；a仍为4',
    label(10,21,'a',INK,15) + path('M32 17h151',GREEN,2)
    + dot(32,17,GREEN) + dot(183,17,GREEN)
    + label(35,34,'4',GREEN,12) + label(180,34,'4',GREEN,12,'middle')
    + label(10,61,'b',INK,15) + path('M66 55h74',OCHRE,2)
    + dot(66,55,OCHRE) + dot(140,55,OCHRE)
    + label(66,75,'复制 4',OCHRE,11,'middle') + label(143,75,'销毁 5',OCHRE,11,'middle')
    + arrow(31,89,183,89,GREEN) + label(12,94,'t',INK,13))

dispatch_fig = diagram('quote 使用 Fare 引用；实际对象是 Full 时返回8，实际对象是 Half 时返回4',
    tag(6,35,68,30,'f.cost()',INK)
    + path('M74 50h18V25h19M92 50v25h19',GREEN,1.6)
    + tag(111,11,50,27,'Full',GREEN) + tag(111,61,50,27,'Half',OCHRE,WHEAT)
    + label(178,31,'8',GREEN,20,'middle') + label(178,81,'4',OCHRE,20,'middle'))


cpp = (
    hero('cpp-ref', '12   /   OBJECT IDENTITY', 'C++17   /   ONE STATEMENT: x += 2', binding_hero()),
    icon('M12 9L5 18l7 9M24 9l7 9-7 9',
         path('M13 18h4m-2-2v4M20 18h4m-2-2v4',GOLD,1.3)),
    primer('读 C++，先问“这还是原来那个对象吗？”',
        '代码里的两个名字可以指同一格，一样的数也可能存在两个独立的对象里。沿着一次调用，看谁被改动、谁仍然存在。', [
        ('引用','同一句加二，写进哪一格？',ref_fig,
         '每次都从 n=3 单独开始。声明 int x 时，x 是副本，执行 x += 2 后 x=5，n 仍为 3。声明 int&amp; x 时，x 是 n 的另一个名字，这次加二把 n 本身改成 5。',
         'm02','逐步重放绑定与写入'),
        ('生存期','复制品先离开，原件还在',life_fig,
         '示例 Mark 只复制一个整数成员。a.v 起初是 4；在内层用 b=a 创建 b，再让 b.v 加一。离开内层时销毁的是值为 5 的 b；外层的 a 仍能读出 4。',
         'm04','按大括号追踪对象'),
        ('多态','看实际绑定的票种',dispatch_fig,
         'quote 接受 Fare 的只读引用 f，调用虚函数 f.cost()。它指向哪种票，就执行哪种票的方法：Full 返回 8，Half 返回 4。接口名字没变，实际对象决定虚调用的结果。',
         'm08','沿虚调用找到实际方法')]))

# Classic 12T / 12 MHz, timer 0 mode 1. Distinguish reaching FFFF from overflow.
timer_states = ('FFFC','FFFD','FFFE','FFFF','0000')
def counter_hero():
    return (label(184,70,'方式 1 · 16 位',PALE,15)
            + label(564,70,'经典 12T / 12 MHz',MUTED,12,'end')
            + ''.join(tag(185+i*78,99,60,34,s,'#473522' if i==4 else PALE,
                          GOLD if i==4 else '#285d51',GOLD if i==4 else MUTED,15)
                      + label(215+i*78,155,f'{i} μs',MUTED,11,'middle')
                      for i,s in enumerate(timer_states))
            + ''.join(arrow(248+i*78,116,260+i*78,116,MINT) for i in range(4))
            + label(181,191,'TF0',MUTED,13)
            + path('M213 194H527V172H560',GOLD,2.6)
            + path('M527 159v46',MUTED,1,DASH)
            + label(355,214,'到 FFFF 尚未溢出',PALE,12,'middle')
            + label(554,214,'回卷置 1',GOLD,12,'end'))


byte_fig = diagram('十六进制03，对应二进制八个位00000011，右边两位的权重为2和1',
    ''.join(tag(5+i*24,30,22,30,b,OCHRE if b=='1' else GREEN,WHEAT if b=='1' else LIGHT,SOFT,15)
            + label(16+i*24,22,f'D{7-i}',INK,10,'middle')
            for i,b in enumerate('00000011'))
    + label(100,84,'03H = 2 + 1 = 3',INK,14,'middle'))

timer_fig = diagram('16 位计数器在 FFFE、FFFF、0000 的三个状态，TF0 依次为0、0、1',
    ''.join(tag(8+i*68,17,49,28,s,OCHRE if i==2 else GREEN,WHEAT if i==2 else LIGHT,SOFT,12)
            + label(32+i*68,69,'TF0='+str(int(i==2)),INK,12,'middle')
            for i,s in enumerate(('FFFE','FFFF','0000')))
    + arrow(57,31,74,31,GREEN)+arrow(125,31,142,31,OCHRE)
    + label(100,90,'每支箭头是一拍',INK,11,'middle'))

def uart_fig():
    bits = (0,1,1,0,0,0,0,0,0,1)  # start, D0..D7, stop
    xs = [13+17.3*i for i in range(11)]
    y = lambda b: 34 if b else 60
    trace = f'M5 {y(1)}H{xs[0]}'
    for i,b in enumerate(bits):
        trace += f'V{y(b)}H{xs[i+1]:.1f}'
    return diagram('03H 的 8N1 帧按时间依次为起始0，数据1、1、0、0、0、0、0、0，停止1',
        ''.join(path(f'M{x:.1f} 28V70',SOFT,.8,DASH) for x in xs)
        + path(trace,GREEN,2) + label(15,20,'起',OCHRE,11)
        + label(99,19,'D0 → D7',INK,12,'middle') + label(179,20,'停',OCHRE,11)
        + ''.join(label(21.6+i*17.3,81,str(b),OCHRE if i in (0,9) else INK,12,'middle')
                  for i,b in enumerate(bits))
        + arrow(17,94,185,94,GREEN))


mcu = (
    hero('mcu-count', '13   /   FOUR TIMER TICKS', '8051   /   TIMER 0 OVERFLOW', counter_hero()),
    icon('M9 9h18v18H9zM12 5v4m6-4v4m6-4v4M12 27v4m6-4v4m6-4v4M5 13h4m-4 9h4m18-9h4m-4 9h4',
         path('M12 20h4v-5h5v5h3',GOLD,1.4)),
    primer('把一个字节、一次溢出、一帧传输画出来',
        '读寄存器先看位，再沿时间走。以下按经典 8051 的教学模型推演，不把不同内核的时钟规则混在一起。', [
        ('位权','03H 为什么能写成八个格子？',byte_fig,
         'H 表示十六进制，一个十六进制数字占四位；03H 写成一个字节就是 0000 0011。从右往左，最低两位分别值 1 和 2，两位都置 1，所以是十进制 3。',
         'm01','从位读到一个字节'),
        ('定时器','到达最大值，还差一拍',timer_fig,
         '经典 12T、12 MHz，定时模式每 1 μs 加一。方式 1 从 FFFC 开始且 TF0 已清零：第 3 拍到 FFFF，标志仍为 0；第 4 拍才回卷到 0000，溢出标志 TF0 置 1。',
         'm05','逐拍核对计数器'),
        ('串口','纸上书写顺序不是发送顺序',uart_fig(),
         '03H 在纸上高位在左，串口却先发最低数据位。8N1 表示 8 个数据位、无校验、1 个停止位。加上起始位，从左到右实际发送 0｜11000000｜1，共 10 位。',
         'm07','拆开一帧的十个位')]))

# Computer graphics / quadratic Bézier in the existing paper-theatre lab:
# P0=(0,0), P1=(2,6), P2=(6,0). At t=.5 Q0=(1,3), Q1=(4,3), B=(2.5,3).
def curve_hero():
    X = lambda x: 222+48*x
    Y = lambda y: 206-23*y
    def seg(ax,ay,bx,by,c,w=1.5,extra=''):
        return path(f'M{X(ax)} {Y(ay)}L{X(bx)} {Y(by)}',c,w,extra)
    return (path('M215 206h324M222 212V57',MUTED,1.1)
            + seg(0,0,2,6,MUTED,1.5,DASH) + seg(2,6,6,0,MUTED,1.5,DASH)
            + seg(1,3,4,3,GOLD,2)
            + path(f'M{X(0)} {Y(0)}Q{X(2)} {Y(6)} {X(6)} {Y(0)}',MINT,3.3)
            + ''.join(dot(X(x),Y(y),c,4.3) for x,y,c in
                      ((0,0,PALE),(2,6,PALE),(6,0,PALE),(1,3,GOLD),(4,3,GOLD),(2.5,3,GOLD)))
            + label(218,224,'P₀ (0,0)',PALE,12)
            + label(328,70,'P₁ (2,6)',PALE,12)
            + label(509,224,'P₂ (6,0)',PALE,12,'middle')
            + label(257,126,'Q₀',GOLD,12) + label(413,124,'Q₁',GOLD,12)
            + path('M342 142v20h58',GOLD,1.4)
            + label(407,166,'B(½) = (2.5, 3)',GOLD,13))


def line_fig():
    # Bresenham with p=2*3-6=0; a tie always goes northeast, as in lab.
    coords = [(0,0)]
    y,p=0,0
    for x in range(1,7):
        ne=p>=0
        y+=int(ne)
        p+=6-12*int(ne)
        coords.append((x,y))
    X=lambda x:27+24*x
    Y=lambda y:80-19*y
    return diagram('从零零到六三的理想斜线，亮格中心按同分向上的约定，首步选一一而非一零',
        ''.join(path(f'M{X(i)} 16V84',SOFT,.9) for i in range(7))
        + ''.join(path(f'M22 {Y(j)}H177',SOFT,.9) for j in range(4))
        + ''.join(box(X(i)-3.8,Y(j)-3.8,7.6,7.6,GREEN,r=1) for i,j in coords)
        + path('M27 80L171 23',OCHRE,1.35)
        + label(26,96,'0',INK,10,'middle') + label(51,96,'1',INK,10,'middle')
        + label(171,96,'6',INK,10,'middle') + label(15,26,'3',INK,10,'middle')
        + label(10,64,'1',INK,10,'middle') + label(187,86,'x',INK,11)
        + label(12,12,'y',INK,11))

def fill_fig():
    # U-shaped curtain with notch [2,6] above y=2; j=2 crosses at y=2.5.
    X=lambda x:27+18*x
    Y=lambda y:79-10*y
    pts=((0,0),(8,0),(8,6),(6,6),(6,2),(2,2),(2,6),(0,6))
    return diagram('凹形幕布在高度2.5的交点横坐标为0、2、6、8，只填左右两段',
        '<polygon points="'+' '.join(f'{X(x)},{Y(y)}' for x,y in pts)+'" fill="#e3efe5" stroke="#16705c" stroke-width="1.7"/>'
        + path('M19 54h159',OCHRE,1,DASH)
        + ''.join(path(f'M{X(a)} 54H{X(b)}',GREEN,2.8) for a,b in ((0,2),(6,8)))
        + ''.join(dot(X(x),54,OCHRE,2.3) for x in (0,2,6,8))
        + ''.join(label(X(x),94,str(x),INK,11,'middle') for x in (0,2,6,8))
        + label(99,44,'缺口',INK,12,'middle') + label(100,12,'扫描线 y=2.5',INK,11,'middle'))

curve_fig = diagram('两次取中点：由手柄两侧得到一三和四三，再取中点得到二点五三',
    path('M21 80L73 14 177 80',SOFT,1.7,DASH)
    + path('M47 47H125',OCHRE,2.2) + path('M21 80Q73 14 177 80',GREEN,2.5)
    + ''.join(dot(x,y,c,3.5) for x,y,c in
              ((21,80,GREEN),(73,14,GREEN),(177,80,GREEN),(47,47,OCHRE),(125,47,OCHRE),(86,47,OCHRE)))
    + label(79,17,'手柄 (2,6)',INK,11)
    + label(87,68,'(2.5,3)',OCHRE,13,'middle')
    + label(21,95,'(0,0)',INK,10,'middle') + label(177,95,'(6,0)',INK,10,'middle'))

graphics = (
    hero('cg-curve','14   /   PAPER THEATRE','QUADRATIC BÉZIER   /   t = ½',curve_hero()),
    icon('M6 26Q17 5 29 26',path('M6 26L16 7l13 19',GOLD,1,DASH)
         + dot(6,26,PALE,2)+dot(16,7,GOLD,2)+dot(29,26,PALE,2)),
    primer('纸剧场：让斜撑、幕布和弯梁落在对的位置',
        '一根斜撑给的是两个端点，一面幕布给的是一圈边，一根弯梁还多一个手柄。三幅图分别回答：哪些格子点亮、哪段算里面、曲线上的点在哪儿？', [
        ('画线','直线从两个像素中心之间穿过时',line_fig(),
         '从 (0,0) 画到 (6,3)，横向每列走一格，纵向平均升半格。第一列的理想高度是 0.5，离 0 和 1 一样近。本实验约定平局向上，故亮 (1,1)；下一列亮 (2,1)。图中方块是结果，细线是目标。',
         'm02','逐列判断该亮哪个像素'),
        ('填充','凹形幕布不能从头一笔涂到尾',fill_fig(),
         '第 2 行的像素中心高度是 2.5。横线从左到右碰到 x=0、2、6、8 四条边。按顺序两两配对：在 0 到 2 和 6 到 8 之间填色；中央缺口不填。这一行填第 0、1、6、7 列。',
         'm03','配对每行交点'),
        ('曲线','手柄不一定落在弯梁上',curve_fig,
         '起点 (0,0)、手柄 (2,6)、终点 (6,0)。当参数 t=½，先取两条控制边的中点 (1,3)、(4,3)，再取这两点的中点 (2.5,3)，它才是曲线上的点。参数过半不等于横坐标必为 3。',
         'm07','沿两层插值找弯梁上的点')]))

# Digital image processing / actual 5×5 lab preset: one 255 sample in a field
# of 40. A 3×3 neighbourhood has 8*40+255=575. Mean rounds to 64, median 40.
def dot_image_hero():
    size=26
    return (label(263,66,'5 × 5 输入',PALE,13,'middle')
            + ''.join(box(200+c*size,74+r*size,size-1,size-1,
                          '#fff' if (r,c)==(2,2) else '#282828', '#6b8076')
                      for r in range(5) for c in range(5))
            + path('M225 99h79v79h-79z',GOLD,2.1)
            + label(263,223,'中心 255 · 其余 40',MUTED,11,'middle')
            + path('M306 136H354V100H402M354 136v42h48',GOLD,1.6)
            + tag(408,81,76,36,'均值',PALE,'#285d51',MUTED,16)
            + tag(408,159,76,36,'中值',PALE,'#285d51',MUTED,16)
            + label(497,106,'64',GOLD,24) + label(497,184,'40',GOLD,24)
            + label(445,134,'575 ÷ 9，取整',MUTED,11,'middle')
            + label(445,213,'排序第 5 项',MUTED,11,'middle'))


def hist_fig():
    return diagram('5乘5竖边图每行是20、20、80、80、80；总计十格20、十五格80',
        ''.join(box(7+c*13,17+r*13,12.2,12.2,'#141414' if c<2 else '#505050',SOFT)
                for r in range(5) for c in range(5))
        + label(39,96,'5×5',INK,11,'middle')
        + path('M102 12v69h86',SOFT,1.3)
        + box(116,41,21,40,GREEN,r=2) + box(153,21,21,60,OCHRE,r=2)
        + label(126,35,'10',GREEN,12,'middle') + label(164,16,'15',OCHRE,12,'middle')
        + label(125,96,'20',INK,11,'middle') + label(164,96,'80',INK,11,'middle')
        + label(89,55,'→',INK,17,'middle'))

diff_fig = diagram('在同一行取左20、中80、右80，模板负一零一作相关得60，翻转作卷积得负60',
    ''.join(tag(11+60*i,17,56,27,n,GREEN,LIGHT,SOFT,15)
            + label(39+60*i,11,t,INK,10,'middle')
            for i,(n,t) in enumerate(zip(('20','80','80'),('左','中','右'))))
    + label(99,66,'相关：80 − 20 = +60',GREEN,13,'middle')
    + label(99,87,'卷积：20 − 80 = −60',OCHRE,13,'middle'))

median_fig = diagram('3乘3窗口的八个邻居全是40，中心是255。排序后第5个值是40',
    ''.join(tag(8+c*27,9+r*27,25,25,'255' if (r,c)==(1,1) else '40',
                OCHRE if (r,c)==(1,1) else GREEN, WHEAT if (r,c)==(1,1) else LIGHT,
                SOFT,10 if (r,c)==(1,1) else 11)
            for r in range(3) for c in range(3))
    + arrow(93,49,116,49,GREEN)
    + label(154,37,'排序第 5 个',INK,12,'middle')
    + label(154,66,'40',OCHRE,24,'middle'))

image_processing = (
    hero('image-dot','15   /   FIVE-PIXEL DARKROOM','ONE BRIGHT SAMPLE   /   MEAN ≠ MEDIAN',dot_image_hero()),
    icon('M7 7h22v22H7zM14.3 7v22m7.4-22v22M7 14.3h22M7 21.7h22',
         box(15,15,6,6,GOLD,r=.6)),
    primer('五格暗房：先看位置，再决定怎么算',
        '同一张小图，可以数全图每种亮度的个数，也可以只盯住一个像素和它的邻居。先明确在问哪件事，再动手算。', [
        ('直方图','移走亮块，柱子会不会变？',hist_fig(),
         '图里的竖边每行都有两个灰度 20 和三个灰度 80。五行合计：20 出现 10 次，80 出现 15 次。把这些格子重新排列，柱高不变，边的位置或形状却可能改变。横轴是灰度，柱高是格数。',
         'm03','从像素表画出直方图'),
        ('方向','同一条边，为什么算出相反符号？',diff_fig,
         '竖边图第 2 行第 2 列（从 0 数）周围横向三格为 20、80、80。模板 [−1,0,1] 做相关时算右减左，得 +60；做卷积先翻成 [1,0,−1]，得 −60。图没变，是运算约定变了。',
         'm04','逐格对齐模板'),
        ('滤噪','只选中间那个，不是取平均',median_fig,
         '换到“孤立白点”，中心 255，旁边八格都是 40。将九数从小到大排好，中值是第 5 个数 40，恰好回到底色；均值是 (8×40+255)/9≈63.89，取整为 64。细笔画也可能被滤掉，不能把所有亮点都当作噪声。',
         'm05','比较均值和中值的结果')]))

ART = {
    'database-systems': database,
    'cpp': cpp,
    'microcontrollers': mcu,
    'computer-graphics': graphics,
    'digital-image-processing': image_processing,
}
