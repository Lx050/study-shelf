"""Original Wave 6 teaching plates. Axes use values derived from the stated examples."""
from math import sin, pi, cos
from wave1_art import MINT,GOLD,PALE,MUTED,path,label,dot,box,hero,icon
from wave2_art import arrow,trail
from wave5_art import three
from wave4_art import chip
DASH='stroke-dasharray="4 5"'
def axes(x,y,right,top):
    return path(f'M{x} {top}V{y}H{right}',MUTED,1.2)
def flux():
    return (path('M265 188l102-63 95 35-102 63z',MUTED,1.5)+arrow(361,176,361,69,MINT,3)
      +arrow(361,176,453,123,GOLD,3)+path('M361 137A39 39 0 0 1 395 156',PALE,1.6)
      +label(375,144,'60°',PALE,13)+label(351,74,'n',MINT,18,'end')+label(456,120,'B',GOLD,18)+label(432,208,'Φ = BA cos θ',PALE,15))
def heat():
    pts=lambda a:[(230+300*i/80,175-85*a*sin(pi*i/80)) for i in range(81)]
    return (axes(230,175,544,65)+trail(pts(1),MINT,2.8)+trail(pts(.5),GOLD,2.8)+path('M380 90V175',MUTED,1,DASH)
       +label(384,83,'t = 0',MINT,14)+label(391,152,'t = ln 2',GOLD,14)+label(229,194,'0',PALE,14)+label(526,194,'π',PALE,14)
       +label(382,215,'两端定温 · 扩散系数取 1',MUTED,13,'middle'))
def optics():
    env=lambda u:(sin(pi*u/3)/(pi*u/3))**2 if u else 1
    pts=lambda total:[(375+44*u,193-96*env(u)*(cos(pi*u)**2 if total else 1)) for u in [i/60 for i in range(-225,226)]]
    return (axes(205,193,555,65)+trail(pts(False),GOLD,1.8)+trail(pts(True),MINT,2)+path('M507 89V193',MUTED,1,DASH)+dot(507,193,GOLD,4)
      +label(514,103,'缺级',GOLD,15)+label(375,214,'0',PALE,13,'middle')+label(505,214,'+3',GOLD,14,'middle')+label(233,80,'I / I₀',MUTED,15))
def tax():
    X=lambda q:240+26*q
    Y=lambda p:219-10*p
    return (axes(240,219,536,67)+path('M240 79l248 95',MINT,2.7)+path('M240 199l248-95',GOLD,2.7)
      +path(f'M{X(4)} {Y(10)}V{Y(6)}',PALE,3)+dot(X(4),Y(10),MINT,4)+dot(X(4),Y(6),GOLD,4)
      +label(330,115,'10',MINT,15,'end')+label(330,167,'6',GOLD,15,'end')+label(355,145,'税 4 元',PALE,15)+dot(X(6),Y(8),PALE,3)
      +label(482,100,'供给',GOLD,13)+label(488,181,'需求',MINT,13)+label(225,78,'P',PALE,14)+label(540,222,'Q',PALE,14))
def orders():
    # Four cheapest marginal units in order A1, B1, B2, A2. Each height proportional to incremental cost.
    ret=axes(228,213,554,63)
    for i,(name,cost,c) in enumerate([('甲1',2,MINT),('乙1',4,GOLD),('乙2',5,GOLD),('甲2',6,MINT)]):
        x=254+67*i
        ret+=box(x,212-cost*17,37,cost*17,'#2e5147',c,2)+label(x+18,202-cost*17,str(cost),c,15,'middle')+label(x+18,231,name,PALE,12,'middle')
    return ret+label(540,70,'增量 / 元',MUTED,13,'end')+label(542,97,'合计 17',PALE,15,'end')
def make(sl,n,tag,meter,fig,mark,title,lead,rows):
    return (hero(sl,str(n)+' / '+tag,meter,fig()),icon(mark),three(title,lead,rows))
ART={
'electromagnetic-fields-waves':make('em-flux',26,'ORIENTED SURFACE','NORMAL VECTOR · SIGNED FLUX',flux,'M5 25l15-9 11 5-16 9zM18 22V6','先画面的法向，再去代公式','把方向、边界和能量分开想。图中白色夹角是磁场与法向的夹角，不是磁场与面的夹角。',[
('通量','翻一个面，场也翻过来了吗？','磁通方向随参考法向改变。',['均匀 B；平面面积 A','θ = 60°：Φ = BA / 2','法向翻转后 Φ = −BA / 2'],'场不变，穿过的面积也不变，是有向面积的投影改了符号。','m01','用点积读出方向'),
('边界','电场的两个分量都连续吗？','静电场切向分量连续。',['静电：E₁ₜ = E₂ₜ','n 指向介质 2','D₂ₙ − D₁ₙ = σ自由'],'先画法向再分解。没有自由面电荷时，连续的是法向电位移，不是任意介质中法向电场都相等。','m05','拆开沿面与穿面'),
('功率','透射场更强，能量就更多？','无耗正入射要看阻抗。',['η₁=300 Ω；η₂=600 Ω','电场透射系数：4/3','透射功率比：(1/2)(4/3)² = 8/9'],'这里只考虑无耗介质、单一平面界面与法向入射。剩下的九分之一功率反射，并未产生额外能量。','m08','比较振幅与功率')]),
'mathematical-methods-physics':make('heat-mode',27,'SPATIAL MODES','SAME EIGENFUNCTION · DIFFERENT AMPLITUDES',heat,'M5 24q13-29 26 0M5 24q13-14 26 0','先固定边界，再比较时钟','同一个正弦形状，两端取零。温度逐渐衰减，弦的位移却能过零反向。',[
('边界','两端都为零，哪条曲线合格？','区间零到π的正弦模式。',['X(0)=X(π)=0','sin(x)、sin(2x) 都合格','非零常数不合格'],'边界筛选允许的模式，初始形状决定各模式占多少，不能拿边界条件直接冒充系数。','m05','筛掉不合格的图样'),
('热杆','同一时刻，两道纹衰减一样吗？','高波数的纹先淡。',['uₜ = uₓₓ，单模态','n=1：t=ln 2 后剩 1/2','n=2：同一刻剩 1/16'],'每个系数独立乘 exp(−n²t)。若初始第二模态只占半幅，还须再乘它最初的二分之一。','m06','比较模式衰减'),
('弦振','过零是位移为零，还是运动停止？','零初速的一阶驻波。',['uₜₜ = uₓₓ；初态 sin x','t=π/2：位移系数为 0','t=π：位移系数为 −1'],'端点固定、波速取 1、无阻尼。四分之一周期后位移为零，但此时并非弦上各点速度都为零。','m07','区分位移与速度')]),
'optics':make('optics-orders',28,'MISSING ORDERS','DOUBLE SLIT · DIFFRACTION ENVELOPE',optics,'M4 24q7-18 10 0t7 0t10 0','先问屏上测到的是什么','像、细条纹和中央宽峰不是同一个东西。用包络乘细纹，才能判断一条候选亮纹是否真的亮。',[
('光程','同样长的两条路一定同相？','光程要乘介质折射率。',['几何长 ℓ，均匀介质 n','光程 = nℓ','传播相位差 = 2πΔ(nℓ) / λ₀'],'λ₀ 是真空波长。比较干涉还要检查光源初相和反射时可能引入的相移。','m03','从光程差算相位差'),
('缺级','为什么标成 +3 的地方反而黑？','双缝三级候选与包络首暗重合。',['d = 3a（缝距是缝宽三倍）','d sinθ = 3λ','此处 a sinθ = λ'],'理想相同矩形狭缝、远场。光强是包络与干涉因子的乘积，包络为零时，干涉因子的峰救不回亮纹。','m06','找共同满足的角度'),
('双程','镜移 3 μm，光程只变 3 μm？','反射镜往返使光程差变化翻倍。',['镜子沿光路移动 3 μm','光程差改变 6 μm','若数到 10 周期：λ = 600 nm'],'在空气近似真空、单色且正入射时计完整亮暗周期。不要把一次由亮变暗算成一个完整周期。','m04','用条纹数反推波长')]),
'microeconomics':make('tax-wedge',29,'MARKET WEDGE','TWO PRICES · ONE QUANTITY',tax,'M6 8l24 17M6 27l24-18M17 16v5','税楔不是一条平移的价格线','同一笔交易有买方付价和卖方净价。先从横轴读成交量，再量两条线的竖直距离。',[
('均衡','税前为什么是六份早餐？','需求价和供给价相等。',['P买 = 14 − Q','P卖 = 2 + Q','相等时：Q = 6，P = 8'],'横轴是每日份数，纵轴是每份价格。在这个竞争市场模型中，无税时同一份商品只需读一个成交价。','m01','先认供求图两根轴'),
('税楔','对一份征 4 元，谁实际承担？','在成交量四份处有两种价格。',['(14−Q) − (2+Q) = 4','Q = 4：买方付 10，卖方得 6','相对原价 8，各承担 2 元'],'各半是本题两条直线斜率绝对值相同的结果，并非所有税收都由买卖双方均摊。','m07','量税楔并比较税负'),
('停产','有账面亏损就要停业吗？','短期先比较收入和可避免成本。',['在竞争模型的最优正产量','P=6，AVC=4，ATC=8','每份亏 2，但覆盖可变成本'],'若停业仍承担固定成本，经营可弥补一部分固定成本。不要把短期停产线当作长期盈亏平衡线。','m05','区分短期和长期')]),
'economics-principles':make('marginal-print',30,'ORDER ALLOCATION','FOUR INCREMENTS · TWO WORKSHOPS',orders,'M6 27h24M7 24v-5h4v5m3 0V14h4v10m3 0V8h4v16','把总成本拆回下一份成本','甲乙两间印坊接同一张四份订单。比较每一份新增花费，别把第一份的报价当作整间印坊的固定单价。',[
('预算','同样多一元，投给哪件东西？','比较每元边际效用。',['纸笺：MU=6、P=2','印章：MU=8、P=4','每元增益：3 对 2'],'在局部可微、小幅调整的模型里看边际比值；整件商品不能切分时，还须枚举预算内可买的组合。','m03','从总效用换到最后一元'),
('分单','两家各印两份，为什么比全给甲便宜？','比较每家实际新增的四步。',['甲前两份 2 + 6 元','乙前两份 4 + 5 元','四份合计 17 元'],'本例各店边际成本递增、产品相同且没有启用费。四个最小增量可分配给两家；不是每一笔订单都该平均分。','m07','核对下一份边际成本'),
('交换','六份纸换几枚印章能双方严格获益？','价格落在双方机会成本之间。',['甲做六份纸牺牲 2 枚章','乙自己做要牺牲 6 枚章','2 < 章数 < 6 时双方严格获益'],'端点意味着一方无差异而非严格获益。比较优势看放弃了什么，不是只看谁产得快。','m08','给交换价格划边界')])}
