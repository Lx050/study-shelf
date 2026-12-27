"""Original concept plates and worked foundation cards for the fourth group."""
from wave1_art import MINT,GOLD,PALE,MUTED,INK,GREEN,OCHRE,SOFT,path,label,dot,box,hero,icon,diagram,primer
from wave2_art import arrow
from math import sqrt
DASH='stroke-dasharray="4 4"'
def tag(x,y,t,w=45,c=GREEN,bg='#f1f5ed',fs=13):
    return box(x-w/2,y-13,w,26,bg,c,6)+label(x,y+5,t,c,fs,'middle')
def chip(x,y,t,c=PALE,w=50):
    return tag(x,y,t,w,c,'#1a493e',16)
def flow(items):
    xs=[30,100,170]
    return arrow(51,49,76,49,GREEN)+arrow(122,49,146,49,GREEN)+''.join(tag(x,49,t) for x,t in zip(xs,items))
def arrows(seq,c=GREEN):
    return ''.join(arrow(*a,*b,c) for a,b in zip(seq,seq[1:]))
def line_plot():
    # A unit is 35 px horizontally and vertically. x+y=3; x+2y=4.
    ox,oy,scale=262,200,35
    return (path('M234 200H533M262 213V61',MUTED,1)+path('M238 71L399 232',MINT,3)+path('M238 118L438 218',GOLD,3)
        +path('M332 200V165H262',MUTED,1,DASH)+dot(332,165,PALE,5)
        +label(345,161,'(2, 1)',PALE,15)+label(504,87,'x + y = 3',MINT,15,'end')
        +label(504,111,'x + 2y = 4',GOLD,15,'end')+label(530,196,'x',MUTED,12)+label(250,65,'y',MUTED,12)
        +label(266,217,'0',MUTED,12)+label(332,217,'2',MUTED,12,'middle')+label(252,170,'1',MUTED,12,'end'))
def error_plot():
    # n=12 to 27; ordinate 2/n; eps=0.1.
    x=lambda n:228+(n-12)*19; y=lambda a:213-845*a
    return (box(221,y(.1),306,213-y(.1),'#294f45')+path('M221 48V213H541',MUTED,1)
        +path(f'M221 {y(.1)}H541',GOLD,1.3,DASH)+''.join(dot(x(n),y(2/n),MINT if n>20 else GOLD,3.8) for n in range(12,28))
        +path('M380 214v5M399 214v5',MUTED,1)+label(381,230,'20',GOLD,11,'end')+label(397,230,'21',MINT,11)
        +label(532,125,'ε',GOLD,14)+label(536,209,'n',MUTED,12)+label(229,59,'aₙ = 2/n',PALE,15)
        +label(520,180,'0 < aₙ < ε',MINT,15,'end'))
def ai_graph(big=True):
    if big:
        # Edge labels are original walk times, not vertex counts.
        p={'S':(221,133),'A':(369,72),'B':(326,176),'C':(427,176),'T':(542,133)}
        line=''
        for a,b,tx,ty,c,cost in [('S','A',294,87,GOLD,1),('A','T',465,90,GOLD,8),('S','B',268,171,MINT,2),('B','C',377,171,MINT,2),('C','T',492,169,MINT,2)]:
            u,v=p[a];s,t=p[b];d=sqrt((s-u)**2+(t-v)**2);line+=arrow(u+17*(s-u)/d,v+17*(t-v)/d,s-20*(s-u)/d,t-20*(t-v)/d,c,2)+label(tx,ty,str(cost),c,12,'middle')
        return line+''.join(chip(x,y,k,PALE,30) for k,(x,y) in p.items())+label(377,220,'只画两条候选路线 · 边上标分钟',MUTED,12,'middle')
def coverage():
    return (arrow(248,114,353,114,MINT,2)+arrow(352,138,250,138,GOLD,2)+arrow(400,126,495,126,MINT,2)
        +chip(215,126,'未预约',PALE,68)+chip(377,126,'已预约',PALE,68)+chip(536,126,'已领取',PALE,68)
        +label(302,100,'预约',MINT,13,'middle')+label(302,161,'取消',GOLD,13,'middle')+label(456,115,'领取',MINT,13,'middle')
        +label(370,212,'走过 3 个状态 ≠ 遍历 3 条允许迁移',MUTED,13,'middle'))
def tree():
    return (path('M379 91L279 130M389 91L451 131M451 151L409 181M463 151L507 181',MINT,2)
        +chip(383,80,'+',GOLD,36)+chip(273,139,'2',PALE,36)+chip(456,140,'×',GOLD,36)+chip(405,193,'3',PALE,36)+chip(514,193,'4',PALE,36)
        +label(236,62,'2 + 3 × 4',MUTED,15)+label(285,194,'2 + 12',MINT,13,'middle')+label(285,215,'= 14',MINT,15,'middle'))
def card(t,h,desc,g,p,m,link):
    return (t,h,diagram(desc,g),p,m,link)
def equation(a,b,c):
    return label(100,27,a,INK,14,'middle')+label(100,53,b,GREEN,16,'middle')+label(100,80,c,OCHRE,14,'middle')

ART={
'advanced-algebra':(hero('algebra-elimination','16 / ROW OPERATIONS','TWO LINES · ONE INTERSECTION',line_plot()),icon('M7 26V9m-1 18h23M8 10l19 19M7 15l22 10',dot(18,20,GOLD,2.4)),primer('同一件事，换一种写法','把长式子排齐，删掉重复信息，再检查你是否改变了解集。',[
card('系数','缺了一项，要不要留格？','三次至零次的系数依次为1、0、负2、4。',''.join(tag(x,50,t,34,OCHRE if t=='0' else GREEN) + label(x,24,d,INK,12,'middle') for x,t,d in zip([32,77,122,167],['1','0','−2','4'],['x³','x²','x','1'])),'x³−2x+4 的二次项系数是 0。漏写这个占位，所有后续乘加都会错位。','m01','辨认幂与系数'),
card('消元','两条线为什么能换成一行？','两式相减，第一列消去，得y等于1。',equation('x + y = 3','x + 2y = 4','第二行 − 第一行：y = 1'),'由第二式减第一式，得到 y=1；回代第一式得 x=2。保留第一式并用差替换第二式，新旧系统才等价。','m04','把方程化为阶梯形'),
card('参数','为什么有时没有交点？','同一左端等于不同值没有解；相同值仅一道约束。',equation('若第二式也是 x + y = b','b = 4：0 = 1','b = 3：0 = 0'),'前者矛盾，后者说明第二行没有新限制。不应把约去两个未知数一律解释成零解。','m06','从方程读解空间')])),
'mathematical-analysis':(hero('analysis-tail','17 / SEQUENCE TAIL','STRICT THRESHOLD   /   ε = 0.1',error_plot()),icon('M6 8v21h24M7 19h23',dot(12,12,GOLD,2)+dot(17,17,GOLD,2)+dot(22,21,MINT,2)+dot(28,23,MINT,2)),primer('图能猜到门槛，证明管住整条尾巴','别只看一项落在哪里；依次问谁给误差、谁来选门槛、门槛之后是不是每一项都成立。',[
card('上确界','碰不到边缘，也能有上确界吗？','开区间(0,1)中靠近右端的点越来越密，1是上确界。',path('M22 50H175',GREEN,2)+''.join(dot(x,50,GREEN,2.8) for x in [92,131,150,160])+ '<circle cx="170" cy="50" r="5" fill="white" stroke="#895114" stroke-width="2"/>'+label(168,78,'1',OCHRE,15,'middle'),'在 (0,1) 中，1 压住每个数；给出任意更小的候选上界，总能在区间中挑一个比它更大的数。上确界不要求属于集合。','m01','区分上界、最大值与上确界'),
card('量词','碰到误差带边界，算通过吗？','20号误差等于0.1，21号开始严格小于0.1。',equation('ε = 1/10，aₙ = 2/n','2/20 = ε　×','2/21 < ε　✓'),'若要求 n≥N 时 |aₙ|<ε，可取 N=21。验证关键不只是第21项合格，还要指出 2/n 在正整数上递减。','m02','把量词按次序写全'),
card('反证','两条输入都趋于零，输出呢？','两条正数序列趋于零，函数值分属正负1。',equation('考察 cos(1/x)','x = 1/(2πn)　→　+1','x = 1/[(2n+1)π]　→　−1'),'取两条都从右侧趋零的输入列却得到不同常值。即使只要右极限，也不可能同时等于这两个值。','m07','用两条路线反驳极限')])),
'artificial-intelligence':(hero('ai-frontier','18 / ROUTE SEARCH','FEWEST EDGES  ≠  LEAST COST',ai_graph()),icon('M7 18l11-10 11 10-11 9zM7 18h22',dot(18,8,GOLD,2.4)),primer('机器说“最好”，到底在优化什么？','先规定答案长什么样，再定评分和停止条件。最后用未参与选择的例子查错。',[
card('搜索','少过一道门，真的更快吗？','两条路分别为两段9分钟与三段6分钟。',equation('S → A → T：1 + 8','2 段，9 分钟','S → B → C → T：3 段，6 分钟'),'BFS 找边数最少；若路的分钟数不同，把每条路当一步就不会自动省时间。非负费用下 UCS 比较已经走过的总代价。','m02','亲手维护候选表'),
card('对弈','对手会替你挑大分吗？','根取最大值，两个子节点各取较小值。',equation('对手：min(2, 9) = 2','对手：min(4, 5) = 4','自己：max(2, 4) = 4'),'叶上的分都从同一方视角记。对手选择会压低你的收益，先在每个对手节点取小，再在自己的节点取大。','m05','倒着算一次极小极大'),
card('评价','全猜多数类也能得九成吗？','十个例子九负一正，全猜负会漏掉唯一正例。',''.join(dot(24+i*17,45,GREEN if i<9 else OCHRE,5.3) for i in range(10))+label(100,76,'9 个负例　·　1 个正例',INK,13,'middle'),'若十次全预测为负，准确率 9/10；真正例 TP=0、漏报 FN=1，正类召回率是 0/(0+1)=0。两个指标回答不同问题。','m09','用混淆矩阵看漏报')])),
'software-testing':(hero('test-states','19 / STATE COVERAGE','A VISITED NODE IS NOT A TESTED TRANSITION',coverage()),icon('M8 11h20M8 24h20m-13-4-5 4 5 4m8-21 5 4-5 4'),primer('测过什么，要说到具体输入和动作','别只交“通过”。写规则、预测结果、实际观察，再说明这条证据没有覆盖的范围。',[
card('边界','两个版本在哪一个数分开？','旧版误拒5，新版接受5；两版都拒绝6。',equation('规则：整数 1 至 5','5：旧版拒绝，新版接受','6：两版均拒绝'),'只测 3 不能揭露旧版漏掉合法上限；只测 5 又可能漏掉新版误收 6。把期望先写好，再分别比较。','m02','挑边界而不盲目加用例'),
card('迁移','所有框都亮了，还缺什么？','从未预约到已预约到已领取经过三状态、只走两条边。',flow(['未预约','已预约','已领取']),'先预约再领取，状态覆盖 3/3，允许迁移只覆盖 2/3。补测取消要让系统先到已预约，而不是对已领取的单据点取消。','m04','区分状态与边'),
card('回归','修正上限后为什么还要测旧用例？','复测5，回归1和6，看是否改变不该改变的行为。',equation('复测：5 应接受','回归：1 仍接受','回归：6 仍拒绝'),'复测回答这个缺陷是否修好；回归回答改动是否破坏其他原本正确的行为。一次成功不等于所有范围都通过。','m08','写可复查的发布结论')])),
'compiler-principles':(hero('compiler-tree','20 / EXPRESSION TREE','PRECEDENCE CHANGES THE TREE',tree()),icon('M17 9l-8 8m10-8 7 8m-1 2-4 8m6-9 4 8',dot(18,8,GOLD,2.8)),primer('同一行表达式，机器要回答三个问题','先找有意义的单词，再定层次，最后才决定每一步要算什么。',[
card('词法','“12” 是两个字符，还是两个数？','12加3分成三个语言单词。',flow(['12','+','3']),'扫描器把相邻的数字 1 和 2 合并为整数单词 12。字符个数不等于单词个数，加号是另一个单词。','m02','观察扫描器逐字符前进'),
card('语法','括号移一格，先算哪一项？','无括号结果14，加括号后结果20。',equation('2 + 3 × 4','先乘：2 + 12 = 14','(2 + 3) × 4 = 20'),'无括号时，加号是树根，乘法藏在它的右孩子中。给加法加括号后，乘法变成树根。数字和运算符没变，组合关系变了。','m03','从产生式还原表达式树'),
card('翻译','为什么先给乘法一个临时名字？','第一条算3乘4，第二条加2。',equation('源：2 + 3 * 4','t1 = 3 * 4','t2 = 2 + t1'),'三地址指令把复杂表达式拆成基本运算。后一条用到 t1，就得先得到 t1，再把值送给第二条。','m07','从树走到临时指令')]))}
