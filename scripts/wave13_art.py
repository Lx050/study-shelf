"""Wave 13. Five original diagrams with their own worked examples and accessible primers."""
from wave1_art import MINT, GOLD, PALE, MUTED, path, label, box, dot
from wave2_art import arrow
from wave6_art import make


def pages():
    # Two initially empty frames. The second access to A updates recency, not arrival.
    out = label(191,78,'访问',PALE,17)
    for i,p in enumerate('ABAC'):
        x=268+53*i
        out+=box(x-18,57,36,29,'#21483e',GOLD if i==2 else MUTED,5)
        out+=label(x,78,p,GOLD if i==2 else PALE,19,'middle')
    out+=label(501,79,'2 页框',MUTED,15,'middle')
    for y,k,e,c in [(124,'FIFO','A',MINT),(167,'LRU','B',GOLD)]:
        out+=label(201,y,k,c,20)+label(280,y,'装入 C',PALE,17)
        out+=arrow(346,y-6,398,y-6,c,2)+label(416,y,'淘汰 '+e,c,19)
    return out+label(369,213,'第二次读 A：到达时间不变，最近访问时间改变',PALE,15,'middle')


def byte():
    # Each cell lines up with its numeric weight; all additions are visible.
    out=label(365,77,'位权从左到右减半',PALE,17,'middle')
    for i,b in enumerate('10100101'):
        x=196+i*44
        c=GOLD if b=='1' else MUTED
        out+=box(x,94,39,42,'#294c41' if b=='1' else 'none',c,4)
        out+=label(x+19.5,123,b,c,24,'middle')+label(x+19.5,158,str(1<<(7-i)),c,16,'middle')
    return out+label(370,207,'128 + 32 + 4 + 1 = 165',GOLD,20,'middle')


def evidence():
    out=label(370,68,'同一张完成记录表',PALE,18,'middle')
    for y,n,q,c in [(102,'描述','A 组有 7/10 人完成',MINT),(137,'比较','B 组 5/10，相差 20 个百分点',GOLD),(172,'因果','差异是方案造成的吗？',PALE)]:
        out+=dot(206,y-6,c,4)+label(223,y,n,c,18)+path(f'M276 {y-6}h28',MUTED,1.6)+label(320,y,q,c,16)
    return out+label(370,211,'若两组起点不同，完成率差本身不能证明因果',MUTED,15,'middle')


def segment():
    # Two segment:offset pairs, no address wraparound in this example.
    out=label(261,79,'段值 : 偏移',MUTED,16,'middle')+label(471,79,'物理地址',MUTED,16,'middle')
    out+=label(200,121,'1234:0010',MINT,22)+label(200,173,'1235:0000',GOLD,22)
    out+=arrow(328,114,398,139,MINT,2)+arrow(328,164,398,145,GOLD,2)
    out+=box(406,118,128,46,'#244a3f',PALE,7)+label(470,148,'12350H',PALE,23,'middle')
    return out+label(370,213,'十六进制 · 段值左移 4 位，再加偏移',PALE,16,'middle')


def sizing():
    # Same CSS width (100 px), padding 10 px each side, borders 2 px each side.
    # Draw at 2.25 units per CSS px; borders + padding + content are to scale.
    out=label(373,68,'width: 100px',PALE,20,'middle')
    for y,k,inner,w,r in [(101,'content-box',100,124,'124 px'),(168,'border-box',76,100,'100 px')]:
        x=202; scale=2.25; wide=w*scale
        out+=label(x,y,k,PALE,15)
        out+=box(x,y+7,wide,21,'#ffce8e')+box(x+2*scale,y+7,(w-4)*scale,21,'#507b69')
        out+=box(x+12*scale,y+7,inner*scale,21,'#a3efd1')
        out+=label(x+wide+12,y+24,r,GOLD,17)
    return out+label(368,222,'每侧：内边距 10 px，边框 2 px；不含外边距',MUTED,15,'middle')


# title, subject, tag, figure, icon, lab title, lead, chapter, primer rows
S={
'advanced-operating-systems':('高级操作系统','计算机与软件','PAGE REPLACEMENT',pages,
    'M5 10h17v5H5zm0 11h17v5H5zm20-12 5 3-5 3m0 5 5 3-5 3',
    '页框满了，下一页该换走谁？','从空页框逐次读页号，分清缺页、命中和淘汰，再对照同一次访问下的 FIFO 与 LRU。','m06',[
    ('装页','第一个 A 来了，会挤掉谁？','页框是容纳一页的内存位置；本例有两个空位。',['内存初始为空','读 A：缺页，装 A','还有空位，不淘汰'],'缺页指要读的页不在内存。只有没有空闲页框且必须装入时，才需要选择被换出的页。','m06','跟踪第一次缺页'),
    ('命中','读 A、B 之后再读 A，要重装吗？','A 还在内存，这次是命中。',['FIFO：按进入先后','LRU：按最近访问','命中 A：仅更新新旧'],'FIFO 的到达次序仍是先 A 后 B。LRU 的访问次序变为 B 较旧、A 较新；页框位置不必挪动。','m06','分开到达与访问'),
    ('淘汰','再读 C，两种策略会留下谁？','对刚才两页框的相同前缀 A、B、A 继续读 C。',['FIFO 换走 A','LRU 换走 B','这次都缺页'],'若接着再读 A，FIFO 缺页、LRU 命中。这里谁多命中一次只对给定序列成立，不能推出某策略总胜。','m06','按访问串核对得失')]),
'computer-basics':('计算机基础','计算机与软件','UNSIGNED BYTE',byte,
    'M6 11h24v14H6zm6 0v14m6-14v14m6-14v14',
    '翻一位，这个字节会变成几？','每个开关对应一个二进制位。先找右端的个位，再把值为 1 的位权相加。这里只按无符号数解释。','m02',[
    ('位权','为什么最右边是 1，而不是 0？','右端权重是二的零次方，数位本身仍可填 0 或 1。',['最右一位：2⁰ = 1','左邻一位：2¹ = 2','再往左：2² = 4'],'位权说明该位置的一份值多少；位上的数字说明取几份。00000100₂ 的 1 在权重 4 的位置，故值为 4。','m02','识别数位与位权'),
    ('求和','10100101₂ 怎么读？','从右往左，权重依次为 1、2、4、8、16、32、64、128。',['取 128 和 32','再取 4 和 1','合计 165'],'中间的 0 不参与加法，却占着各自的位置，不能删掉再读。下标 ₂ 说明这是以 2 为底。','m02','逐位换成十进制'),
    ('范围','八个位能表示到 256 吗？','注意“有多少种”和“最大是几”不是同一个问题。',['每位有 2 种取值','组合数：2⁸ = 256','无符号：0 到 255'],'全 0 已经占了一种，全 1 的权重和是 255。换成有符号编码后，位串相同也可能读出不同的值。','m02','核对编码范围')]),
'graduation-thesis':('毕业论文（设计）','通识与写作','EVIDENCE AND CLAIM',evidence,
    'M6 9h11m-11 8h16m-16 8h22m-3-15 4 4-4 4',
    '这张记录表，能把结论写到哪一步？','用一项虚构的任务完成记录练习区分描述、比较与因果。历史文件不是本届规定；本届具体要求尚未核实。','m04',[
    ('描述','“七人完成”能说明什么？','先限定观察对象、分母与完成标准。',['A 组共 10 人','按同一标准计数','7 人完成，即 70%'],'可以写“本次 A 组的完成率为 70%”。不能据此断言全校学生都能达到 70%；这里只描述观测到的样本。','m04','界定研究对象'),
    ('比较','70% 和 50%，差的是哪种单位？','两组须先按同一个指标、同一段观察时间计算。',['A 组：7/10 = 70%','B 组：5/10 = 50%','差 20 个百分点'],'百分点是两个百分比直接相减。写出各组分子和分母，让读者能复核。这两组的差异还不是总体差异。','m04','对齐测量口径'),
    ('因果','能说新方案让更多人完成吗？','同步出现的组间差异，不自动成为干预效果。',['检查分组方式','排查基础差异','记录退出与缺失'],'如果熟练者都进了 A 组，原有经验也能解释差异。可预先设定指标、随机分配方案、统一测量并报告不确定性。','m04','设计能检验解释的比较')]),
'microcomputer-interface':('微机原理与接口技术','电子信息','SEGMENT AND OFFSET',segment,
    'M5 9h7l9 8h9M5 27h7l9-8h9',
    '两个段地址，为什么能落在同一字节？','把 8086 的段值左移 4 位得到段基址，再加段内偏移。对照两种写法访问的物理位置。','m03',[
    ('段基址','把 1234H 左移 4 位，得到什么？','一个十六进制数字恰好代表四个二进制位。',['段值：1234H','乘 10H（十进制 16）','段基址：12340H'],'H 是十六进制记号。左移 4 个二进制位等于在十六进制数右边补一位 0，不是补四个 0。','m03','算出段的起点'),
    ('偏移','1234:0010 指向哪一个字节？','冒号左侧是段值，右侧是从段基址出发的字节偏移；各数均为十六进制。',['基址 12340H','加偏移 0010H','物理地址 12350H'],'这里的 0010H 是十进制 16 字节，不是 10 字节。段基址和偏移相加，不是把两个字符串拼接。','m03','从起点走到目标字节'),
    ('重叠','1235:0000 是另一个存储单元吗？','移动段起点，同时反向调整偏移，可以保持目标不变。',['段值加 1','段基址增加 10H','偏移减少 10H'],'两种段:偏移写法都给出 12350H，称为地址别名。它们指向同一字节，不是复制出两份数据。此例不跨越原始 8086 的 20 位地址边界。','m03','验证两条路径会合')]),
'web-development':('Web','计算机与软件','CSS BOX SIZING',sizing,
    'M4 8h28v20H4zm5 5h18v10H9z',
    '声明同样的宽，两个盒子能差多少？','固定 CSS 宽度，改变内边距、边框与盒模型，比较内容宽和边框外沿宽。本课的旧 WebForms 工程是练习材料，不是已核实的历年试卷。','m03',[
    ('拆盒','尺子从哪里量到哪里？','从文字到外界依次经过内容区、内边距和边框。',['内容区：装内容','内边距：内容到框','外边距：框外间隔'],'本例量左右边框外沿之间的宽度，不把 margin 算进去。左右两侧的内边距和边框都要分别计入。','m03','辨认盒子的层次'),
    ('外扩','content-box 的 100 px 包含哪些层？','显式采用 content-box，width 描述内容区。',['内容宽 100 px','每侧加 10 + 2 px','外沿宽 124 px'],'左右内边距各 10 px、边框各 2 px：边框盒宽为 100 + 2 × (10 + 2) = 124 px。','m03','由内容宽推外沿宽'),
    ('内收','border-box 的 100 px 又量哪里？','取同样的内边距和边框，声明宽度改按整个边框盒解释。',['外沿宽 100 px','两侧合计 24 px','内容宽 76 px'],'100 − 2 × (10 + 2) = 76 px。两侧内边距和边框之和若超过设定宽度，内容宽最低为零，不会变成负数。','m03','从外沿反算内容区')])}

ART={sl:make(sl+'-plate',n,v[2],v[2]+' / STUDY PLATE',v[3],v[4],v[5],v[6],v[8])
     for n,(sl,v) in enumerate(S.items(),61)}
