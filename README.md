# 复习书架 · Study Shelf

按学科归档的课程复习资料。每门课有独立目录，讲义与练习可单独打开。

[在线书架](https://maniforld.com/study-shelf/) · [全站资料来源](https://maniforld.com/study-shelf/library-sources.html) · [数字信号处理讲义](https://maniforld.com/study-shelf/courses/dsp/guide.html) · [闭卷练习与答案](https://maniforld.com/study-shelf/courses/dsp/practice.html)

在线版通过 GitHub Pages 发布，使用默认分支的根目录。维护者请看[按课程维护](#按课程维护)。

## 按卷复习

[现代通信原理](courses/communication-principles/index.html?v=comm-2#overview) 和 [自动控制原理](courses/automatic-control/index.html?v=control-3#overview) 分别收录 47 道和 64 道分步练习，各题配一道小测。小测与例题末尾的变式共用答题记录。课程总目录可直达历年题型、30 分钟急救、互动图和原有综合自测。现代通信原理按第七版整理了[作业](courses/communication-principles/index.html?v=comm-2#homework)、[简答练习](courses/communication-principles/index.html?v=comm-2#oral)和[模拟卷](courses/communication-principles/index.html?v=comm-2#mock)，本期串讲与题库见课程的 `final.json`。自动控制原理新增[六章课件精读](courses/automatic-control/index.html?v=control-3#class)、[作业目录](courses/automatic-control/index.html?v=control-3#homework)和[核算说明](courses/automatic-control/index.html?v=control-3#audit)。[教材样卷](courses/automatic-control/index.html?v=control-3#book) 另有两套共 88 题。作业按题号核对教材，题图由构建脚本重绘。只发布改写后的内容和教学图，课件与作业原件留在私有区。

维护时编辑相应课程的 `review.json` 和 `study.json`。自控的教材 A、B 卷单独维护在 `samples.json` 中，运行 `python scripts/build_library.py --slug communication-principles --slug automatic-control`。安装 Playwright 后可用 `python tests/test_exam_readers.py --chromium /path/to/chromium` 检查书架入口、移动端学习流程、答题与互动图。

## 全学科资料库

2026 年 12 月 24 日收录 **155 门课程**，原有 3 门精编课程、NWU.icu 课程目录中的 150 门课程，以及 2 门补充精编课程。截至 12 月 26 日，已有 **71 门正文精编**（68 门目录原件课程 + 1 门公开一手来源原创课 + 2 门补充课程），连同 3 门独立课程，共 74 门精编，其余目录课程保留知识框架或资料导读；合计整理 **1,453 个 NWU.icu 原资料入口**，覆盖思想政治、公共基础、英语四六级、经管、地质、物理、生科、数学、化工、信息、文遗和通识选修。

- `guide.html`：复习框架、30 分钟启动路径、原资料书架与开放教材补充。
- `practice.html`：主动回忆和原资料练习提示；勾选进度只保存在当前浏览器。
- `library-sources.html`：正文提取记录、外部来源、覆盖范围和整理边界。
- `catalog.js`：自动生成的课程目录。每门课都有「30 分钟急救」和「进入课程」两个入口。

原文件不重复搬运进仓库。资料导读不等于官方考试范围；课程版本、教材和考核要求以任课教师当学期通知为准。

### 精编验收范围

71 门正文精编课程共 643 个模块、3,411 个核心要点、3,099 道带答案解析的题，均有 30 分钟、6 小时和 10 小时路线。原先 26 门、208 份资料的[核验记录](data/material-verification.json)保留；其后分别留下[第一批五门](data/material-verification-20261224-five.json)、[第二批五门](data/material-verification-20261224-second-five.json)、[第三批五门](data/material-verification-20261224-third-five.json)、[第四批五门](data/material-verification-20261225-fourth-five.json)和[第五批](data/material-verification-20261225-fifth.json)的核验记录。前六次合计 531 条原资料记录，含重复；[第六批四科原件与一科公开来源专题](data/material-verification-20261225-sixth.json)另列，未将人机交互原目录计入原件核验数量。

第一批五门包括[模拟电子电路](courses/analog-electronics/)、[C 语言](courses/c-language/)、[概率论](courses/probability/)、[电磁场与电磁波](courses/electromagnetic-fields-waves/)和[微观经济学](courses/microeconomics/)。这五门增补 46 个模块、247 个要点、233 道题；点击「30 分钟急救」可直接跳到站内讲义，自测附推导与答案，实验页用按钮操作，无须下载原件。旧的急救及章节书签仍可用。

第一批共重新核验 85 个原资料入口（按 SHA-256 是 81 个不同文件）。取回并检查文件不等于逐字校勘；扫描件、重复卷、抽读长教材以及未运行媒体的边界均注在科内「逐份资料处理与使用记录」。原始文件、整卷截图、OCR 全文和作答记录不随网页发布，练习按自编或改编标注。其他课程保留原有状态，不以“有入口”代替“已精编”。

第二批共 50 个模块、252 个要点、256 道自测（242 道自编，14 道注明改编）。从每科「30 分钟急救」可以跳到要学的知识点；讲义、交互实验、答案和来源说明都在站内。新题库的勾选与原资料导读的清单分别保存，不会把旧勾选误算成已做的新题。

| 课程 | 模块 / 要点 / 自测 | 可以动手验证什么 |
| --- | --- | --- |
| [微积分（高等数学）](courses/calculus/) | 11 / 55 / 57 | [割线到切线、矩形求和、积分区域换序](courses/calculus/lab.html) |
| [数字电路](courses/digital-circuits/) | 10 / 50 / 50 | [卡诺图跨边圈组、触发沿、ADC 量化边界](courses/digital-circuits/logic-lab.html) |
| [计算机组成原理](courses/computer-organization/) | 9 / 45 / 45 | [补码进位与溢出、Cache 命中、流水线逐拍](courses/computer-organization/lab.html) |
| [通信原理](courses/communication-principles/) | 10 / 52 / 54 | [采样混叠、码间干扰、带先验的判决门限](courses/communication-principles/lab.html) |
| [电路分析](courses/circuit-analysis/) | 10 / 50 / 50 | [接入分压负载、交换表笔、RC 充放电](courses/circuit-analysis/lab.html) |

第二批 88 个原资料入口，按完整文件 SHA-256 去重为 84 份。各科逐份说明了重复、扫描抽页、实验程序未运行等限制；资料下载与抽核不等同于逐页校勘，更不是当期出题范围。原始文件、识别全文、整卷图像、个人作答和成绩均不发布。

第三批新增 42 个模块、210 个要点、210 道有答案和解析的练习（203 道自编、7 道注明改编）。可以直接从急救路线跳到具体例题，也可以先动手做实验，再回到讲义。

| 课程 | 模块 / 要点 / 自测 | 站内实验 |
| --- | --- | --- |
| [电工电子](courses/electrical-electronic-engineering/guide.html#rush) | 8 / 40 / 40 | [改变变压器匝数、辨别测速漏脉冲、操作继电器自锁](courses/electrical-electronic-engineering/lab.html) |
| [C++](courses/cpp/guide.html#rush) | 9 / 45 / 45 | [逐步运行传值与引用，对照变量如何变化](courses/cpp/lab.html) |
| [数据库系统概论](courses/database-systems/guide.html#rush) | 8 / 40 / 40 | [同一组借阅数据改 JOIN、条件和计数，再比较提交和回滚](courses/database-systems/lab.html) |
| [信息论](courses/information-theory/guide.html#rush) | 9 / 45 / 45 | [调硬币概率、逐位解天气码、对照信道翻转率和容量](courses/information-theory/lab.html) |
| [毛概](courses/mao-gai/guide.html#rush) | 8 / 40 / 40 | [并排比较两次会议，辨别“写入党章”和“列为行动指南”](courses/mao-gai/lab.html) |

本批 91 个目录条目逐件校验 SHA-256，对应 90 个不同的顶层文件；压缩包内部仍可能重复。毛概 2018 年版教材（333 页）抽核 23 页，按 2023 年版目录另组八章；C++ 历史上机包只静读源码，新写的九个示例单独编译校验。对 24 个涉及个人信息、作答或不能排除相关风险的条目，新讲义保留本站核验说明，不提供打开原件的链接。原件、扫描图和识别全文不随这批内容发布。


第四批从生活问题和可复算的例子起步：每科 8 讲、40 个知识点、40 道原创自测，共 40 讲、200 个知识点和 200 道解析。每门课均可从首页按「30 分钟急救」跳到本次实际要学的章节；保留 6 小时、10 小时路线和已有书签，不需要下载原件。五个实验均支持点击或键盘操作。

| 课程 | 站内实验 | 可以亲手检查的结果 |
| --- | --- | --- |
| [操作系统](courses/operating-systems/guide.html#rush) | [CPU 调度推演台](courses/operating-systems/lab.html) | 同一组进程切换 FCFS、SJF、时间片轮转，分别得到 3.00、2.67、2.00 ms 平均等待时间。 |
| [思想道德与法治](courses/moral-cultivation/guide.html#rush) | [案例工作台](courses/moral-cultivation/lab.html) | 选证据再作判断，对比哪些结论能够推出，哪些仍缺条件。 |
| [单片机](courses/microcontrollers/guide.html#rush) | [8051 实验台](courses/microcontrollers/lab.html) | 从 FF FC 逐拍到溢出，看 TF0；识别抖动输入，并按低位在先拆开发送字节。 |
| [马克思主义基本原理](courses/marxism/guide.html#rush) | [工作日实验室](courses/marxism/lab.html) | 固定必要劳动时间或固定工作日，对照剩余价值率的分子、分母如何改变。 |
| [微观与宏观经济学](courses/economics/guide.html#rush) | [小城经济实验台](courses/economics/lab.html) | 买进口机器时，投资和进口各加一次，本例的本国产出增量仍为零。 |

本批 38 条资料记录全部重算 SHA-256，对应 38 份不同文件。来源说明逐条区分抽读、扫描识别、历史考试参考、静态代码阅读与原创例题；这不是现行考试范围。23 条来源只保留本站核验说明，不附原件链接。整卷、教材扫描、作答、署名论文和实验包里的可执行文件都不随本批发布。

第五批新增公共管理、人工智能、高等代数、考古学通论、生物化学。下表可直接跳到每门课的 30 分钟路线；每门的自测均含答案和解析，旧课程链接保持不变。

| 课程 | 模块 / 要点 / 自测 | 站内实验 |
| --- | --- | --- |
| [公共管理](courses/public-administration/guide.html#rush) | 8 / 40 / 40 | [六个班次，两种“更好”](courses/public-administration/lab.html) |
| [人工智能](courses/artificial-intelligence/guide.html#rush) | 9 / 45 / 45 | [展馆路线实验：同图切换 BFS、UCS、A*](courses/artificial-intelligence/lab.html) |
| [高等代数](courses/advanced-algebra/guide.html#rush) | 8 / 40 / 40 | [两条直线与一行余数](courses/advanced-algebra/lab.html) |
| [考古学通论](courses/archaeology/guide.html#rush) | 8 / 40 / 40 | [剖面档案室：土层、样品与事件](courses/archaeology/lab.html) |
| [生物化学](courses/biochemistry/guide.html#rush) | 8 / 40 / 40 | [底物工位：读三条初速曲线](courses/biochemistry/lab.html) |

高等代数目录里的一张照片实际是《数学分析 II》试卷，未作为高代命题依据。考古学的两份笔记文件相同，两份备忘录文件也相同，分别只算一份证据。

本批逐项重算 21 条原资料记录的 SHA-256，按顶层文件内容去重为 19 份。练习中 205 道为本站自编。20 条来源只留使用说明，不给原件链接。下载核对不表示全文校勘或确认本期考题；抽查范围、重复文件等限制详见各课的来源记录。原件与提取全文不随站点发布。

### 第六批：同一个问题，换一个条件

| 讲义与急救路线 | 动手实验 |
| --- | --- |
| [编译原理](courses/compiler-principles/guide.html#rush) | [解析同一串符号](courses/compiler-principles/lab.html)：加、去一对括号，跟踪词法单元、计算结果和出错位置。 |
| [Java](courses/java/guide.html#rush) | [表达式、引用与栈](courses/java/lab.html)：区分“重新绑定一个引用”和“修改它指向的对象”。 |
| [人机交互](courses/human-computer-interaction/guide.html#rush) | [图书馆自助机](courses/human-computer-interaction/lab.html)：目标距离不变，放宽按钮；遇到回执丢失，判断能否直接再提交。 |
| [不可移动文物保护](courses/immovable-heritage-conservation/guide.html#rush) | [裂缝观测和损害制图](courses/immovable-heritage-conservation/lab.html)：区分“观测到变化”和“已经证明原因”。 |
| [经济学原理](courses/economics-principles/guide.html#rush) | [订单与交换](courses/economics-principles/lab.html)：资源有限时多接一份订单，会放弃哪种产出？ |

五门课合计 41 讲、205 个要点、205 道原创详解题。编译、Java、文保、经济学原理共 29 项原资料复算文件 SHA-256；阅读范围见各科使用说明。人机交互则是以 10 篇公开一手资料独立编写的课程，原来的四项目录只对过名称，未下载、未读取，不作考题依据。两种来源不混算。维护人机交互专题时，同步更新 study.json 的一手来源与引用、脚本 hci_web_reader.py 和目录专用台账；重建时仍用同一个 build_library.py。

### 第七批：把图形、误差和测试变成可操作的例子

五门课新增 41 讲、205 个要点、205 道原创解析题和 93 个术语。所有操作都在站内；每门课保留 30 分钟、6 小时、10 小时路线。

| 从 30 分钟路线开始 | 在实验里检验什么 |
| --- | --- |
| [计算机图形学](courses/computer-graphics/guide.html#rush) | [纸剧场](courses/computer-graphics/lab.html)：逐格画斜线，扫过凹多边形，再改变 Bézier 手柄看曲线点如何移动。 |
| [数字图像处理](courses/digital-image-processing/guide.html#rush) | [五格暗房](courses/digital-image-processing/lab.html)：同一像素的水平相关响应为 60，翻转卷积核后为 −60。可逐格验证边界补法和滤波窗口。 |
| [实验数据处理](courses/experimental-data-analysis/guide.html#rush) | [纸卡测量](courses/experimental-data-analysis/lab.html)：读数相同只说明样本标准差为零；仪器分辨力仍贡献不确定度。切换数据看残差、退化拟合与交互作用。 |
| [数学分析](courses/mathematical-analysis/guide.html#rush) | [误差带实验室](courses/mathematical-analysis/lab.html)：找满足严格小于 ε 的序号，比较两条趋近路线，再看正项尾和。与另设的高等数学课分别保留。 |
| [软件测试](courses/software-testing/guide.html#rush) | [版画工坊](courses/software-testing/lab.html)：两版程序都通过三次代表值测试，换六个边界用例，便能区分 5/6 和 6/6。 |

[本批原件核验](data/material-verification-20261225-seventh.json)记录 27 份、94,282,379 字节，均重新计算 SHA-256。阅读范围按课程逐项标明：软件测试课件包仅抽读 11 份 PDF，另一包只读术语文档；Word 转换稿页码不是原书页码；题纸与评分稿也不是自动互为标准答案。25 项原资料不挂外链，原件、整卷扫描和签名不随站点发布。


### 第八批：一座展馆能教五门不同的课吗？

42 讲、213 个要点、210 道原创解析题和 95 个术语。每门课保留同一入口与旧书签，30 分钟路线可以直接跳到例题或站内实验。

| 从 30 分钟路线开始 | 试一次，再判断 |
| --- | --- |
| [IT项目管理](courses/it-project-management/guide.html#rush) | 在[旧书站上线决策台](courses/it-project-management/lab.html)延长一个并行任务，看何时出现两条关键路径。进度偏差以元计，不能直接当成延期天数。 |
| [人群与网络](courses/crowds-and-networks/guide.html#rush) | 在[展柜传灯](courses/crowds-and-networks/lab.html)把“达标就换”改为“必须超过”。同一排五盏灯，会从逐个亮起变成停在原处。 |
| [矿物学](courses/mineralogy/guide.html#rush) | [标本观察台](courses/mineralogy/lab.html)一次只揭示一种性质。到最后一件，仍有两个候选时可以回答“证据不足”，不必猜一个矿物名。 |
| [文物保存环境概论](courses/heritage-environment/guide.html#rush) | 在[展柜交班台](courses/heritage-environment/lab.html)比较三种开门情境；在给定校准条件下读干湿球，弄清哪组数据应当停止换算。 |
| [中国近现代史纲要](courses/modern-chinese-history/guide.html#rush) | 进[时间与证据工作台](courses/modern-chinese-history/lab.html)先排事件，再从三种说法中辨认这份材料实际能证明哪一种。 |

[本批原件核验](data/material-verification-20261225-eighth.json)：16 项、223,204,247 字节。人群与网络课件抽读而非通读；矿物学三份课件合计85页，按各科来源说明选读。文物保存环境的213页教材核读20页，个人笔记不是试卷；近现代史第二份笔记未覆盖的后续时段另用公开史料，不冒充教师原题。5门课的原件均未上传；其中12项连原件链接也不展示。


### 第九批：先作预测，再用反例核对

五门课各 8 讲、40 个知识点、40 道原创解析题，合计 40 讲、200 个要点、200 道题、94 个术语。每门均有 30 分钟、6 小时和 10 小时路线，保留既有讲义、自测与书签。

| 从 30 分钟路线开始 | 站内可以验证什么 |
| --- | --- |
| [UML](courses/uml/guide.html#rush) | 在[暗房预约台](courses/uml/lab.html)让两人同时预约。逐步比较“检查后再占位”和原子占位，观察成功回执能否有两张。 |
| [计算机体系结构](courses/computer-architecture/guide.html#rush) | 用[同一条访问串](courses/computer-architecture/lab.html)切换 LRU 与 FIFO，看看究竟哪一步换出了不同的块；再检查预约表中的非相邻冲突。 |
| [项目管理](courses/project-management/guide.html#rush) | [流动展决策台](courses/project-management/lab.html)：A 与 B 加权同分就能定址吗？无障碍是门槛还是分数？把它与采购、风险的临界点分开算。 |
| [数学物理方法](courses/mathematical-methods-physics/guide.html#rush) | 在[模态实验台](courses/mathematical-methods-physics/lab.html)把同样的初始形状放入热杆与理想弦，一边衰减，一边振荡。 |
| [光学](courses/optics/guide.html#rush) | [桌面光学实验台](courses/optics/lab.html)：细条纹的第三级亮纹为何可能缺失？移到候选位置，分别观察单缝包络与双缝强度。 |

[本批原件核验](data/material-verification-20261226-ninth.json)：13 份、95,853,895 字节，经 SHA-256 校验。各科按实际可读范围分别说明，其中205页扫描习题书采取选页抽读；原题图、PPT、答卷、源码及OCR全文均不随网页发布。全部题目为本站原创，目录不代表当期考试范围。体系结构不替代计算机组成原理，项目管理亦保留独立于 IT 项目管理的学习入口。


```bash
python3 scripts/validate_library.py
python3 scripts/verify_materials.py --study-only
# 单课程复核：python scripts/validate_study.py --slug organizational-behavior
# 有本批私有原件时：
python3 scripts/verify_materials.py --slug c-language --slug analog-electronics --slug probability --slug electromagnetic-fields-waves --slug microeconomics --report data/material-verification-20261224-five.json
# 可选：Playwright + 本机 Chromium 实际检查有站内实验的全部课程，两种视口
python3 tests/test_course_reading_browser.py --chromium /path/to/chromium
```

## 独立编写的课程

| 学科 | 讲义 | 练习 | 路线 |
| --- | --- | --- | --- |
| [数字信号处理](courses/dsp/) | [A · 零基础讲义](courses/dsp/guide.html?raw=1) | [B · 闭卷练习与答案](courses/dsp/practice.html?raw=1) | 6 小时 / 10 小时 |
| [习概](courses/xigai/) | [零基础入门](courses/xigai/guide.html#learn) · [完整讲义](courses/xigai/guide.html#guide) | [六类模拟题](courses/xigai/guide.html#exam) | [30 分钟冲刺](courses/xigai/guide.html#rush) |
| [传感器](courses/sensors/) | [零基础入门](courses/sensors/guide.html#read/0) · [完整讲义](courses/sensors/guide.html#study) | [分题型练习](courses/sensors/guide.html#bank) | [30 分钟冲刺](courses/sensors/guide.html#plan/0/0) · 6 小时 / 10 小时 |

**怎样在本地使用**　[下载整套资料](https://github.com/Lx050/study-shelf/archive/refs/heads/main.zip)，解压后用浏览器打开根目录的 `index.html`，即可搜索课程。做日常维护请用下方的精简副本。也可以只下载表中需要的 HTML。若 GitHub 显示源代码或文件过大，使用文件页的「Download raw file」。

两册包含各自用到的公式、字体和题图，打开单册可离线使用。勾选、错题和自评保存在当前浏览器中，清理浏览器数据或更换设备可能丢失记录。

## 数字信号处理

两册选择相同的时长，按下表轮换。6 小时路线优先做 21 道「先练」原题和 B06 的蝶形图，10 小时路线再加入 18 道「加练」原题。

| 顺序 | 内容 | 6 小时 | 10 小时 |
| --- | --- | --- | --- |
| A01–02 → B01–02 | 序列与系统 | 70 分钟 | 110 分钟 |
| A03–04 → B03–04 | 变换与网络 | 90 分钟 | 150 分钟 |
| A05–06 → B05–06 | 频谱与快速算法 | 70 分钟 | 120 分钟 |
| A07–08 → B07–08 | 滤波器设计 | 85 分钟 | 145 分钟 |
| B09 | 闭卷检测与订正 | 45 分钟 | 75 分钟 |

## 习概

[课程首页](https://maniforld.com/study-shelf/courses/xigai/) · [课堂重点](courses/xigai/guide.html#class) · [简答重点](courses/xigai/guide.html#short) · [论述示范](courses/xigai/guide.html#essays) · [易混概念](courses/xigai/guide.html#compare)

导论和第 1 至 17 章共 18 个单元。`courses/xigai/guide.html` 包含 101 张考点卡与 144 道练习，含 3 篇完整论述示范。每个考点可展开教材原文，按印刷页码查找、遮住关键词自测。练习在查看答案或交卷后显示对应的节选。可直接进入[原文目录](courses/xigai/guide.html#book)或[易混词截图对照](courses/xigai/guide.html#book/6/624)。仅选用复习所需的短摘录和局部截图，教材文件与课堂记录不随站点发布。课程首页的资料说明中可选保存离线网页。进度、错题、收藏保存在当前浏览器，离线文件和在线页面各自记录。

## 现代传感器原理及应用

[课程首页](https://maniforld.com/study-shelf/courses/sensors/) · [公式速查](courses/sensors/guide.html#formulas) · [课件原页](courses/sensors/guide.html#docs)

全书共 8 章，另设电路入门。讲义包含 50 个考点、9 个交互演示、23 条公式和 69 道题。练习区标注了课件原题和自编题，进度与错题保存在当前浏览器中。解压整套资料后可离线阅读全部 582 张课件原页图。

## 按课程维护

网站沿用 GitHub Pages 和相对路径。已有外链和书签继续使用 `courses/<slug>/`。首页展示课程名、学科、内容类型和两个主入口。精编课程的急救按钮进入专门的 30 分钟复习路线，提纲、框架和资料导读进入原有的分时阅读计划。

### 从一门课开始

有完整工作副本时，直接在原目录增量更新。新设备只需要编辑一门课时，可用下面的命令创建专用的精简副本。首次用管理学举例，需要 Git 和 Python 3.10 以上。

```bash
git clone --filter=blob:none --sparse --depth 1 --single-branch --branch main https://github.com/Lx050/study-shelf.git
cd study-shelf
git sparse-checkout set --no-cone '/*' '!/*/' '/scripts/'
python3 scripts/course_workspace.py management
```

`course_workspace.py` 只扩展精简副本的检出范围，重复运行会保留已经加入的课程。它会取所需的模板、目录、学科索引、课程网页、课程源文件和台账，默认跳过课件图片子目录。没有取到本地的其他课程可在线预览。服务器需要支持 Git 部分克隆。文件筛选与检出范围分别见 [git clone](https://git-scm.com/docs/git-clone) 和 [git sparse-checkout](https://git-scm.com/docs/git-sparse-checkout)。

后续使用同一个工作副本。修改前先在工作区干净时同步。需要增加其他课程才执行相应的检出命令。

```bash
git pull --ff-only
python3 scripts/course_workspace.py linear-algebra computer-networks
# 仅在需要传感器课件图时连同子目录一起取回
python3 scripts/course_workspace.py sensors --media
```

### 改一门课

| 要改的内容 | 编辑位置 |
| --- | --- |
| 主页样式、布局、搜索排序 | `index.html`、`assets/shelf.css`、`assets/shelf.js`、`assets/course-art.js` |
| 学科归属、简称、首页顺序 | `data/subjects.json` 中的 `groups`、`aliases`、`first` |
| DSP、习概、传感器等独立编写的课程 | `courses/<slug>/` 内网页及 `data/manual/<slug>.json` 中的入口、别名和检索词 |
| 精编课程的讲义、题目、计划 | `courses/<slug>/study.json`。来源台账在 `data/course-materials/<slug>.json` |
| 框架、精编提纲、资料归并 | `scripts/course_config.py` 及 `data/nwu-sitemap.xml` |
| 自动生成的讲义与自测版式 | `scripts/build_library.py`、`scripts/study_render.py` 及 `assets/library.*` |

举例，改完管理学的 `study.json` 后，在仓库根目录执行以下命令。

```bash
python3 scripts/build_library.py --slug management --dry-run
python3 scripts/build_library.py --slug management
python3 scripts/build_library.py --slug management --check
python3 scripts/validate_library.py --slug management --public-only
git status --short
git diff --stat
```

- `--dry-run` 列出将改写的文件，`--check` 在生成物不一致时返回非零。两个选项都不写文件。多门课可重复传入 `--slug`。
- 脚本会读共享目录和站点地图，只加载指定课程的正文，按字节比较后只写有变化的文件。若改动触及其他课程的来源清单或学科归属，按提示把这些课程一起加入。缺少已登记的精编源文件会报错，防止稀疏检出误把精编课覆盖为资料导读。
- 改一段讲解一般只需提交该课程的 `study.json` 和 `guide.html`。改了知识点标题还会更新该学科的搜索文件及目录中的版本号。新课另会更新统计和来源页。按上一步列出的实际变化逐项暂存。
- 如来源包含个人信息、学生提交或不宜转载的材料，可在 `study.json` 的 `withheld_source_ids` 中列资料 ID；在该课程公开台账的相应记录中去掉 `source_page`、`download_url` 和个人信息。保留无敏感内容的核验记录，且不把这些原件复制进仓库。两份配置不一致时生成器会拒绝发布。
- `--public-only` 核查公开网页、课程结构、入口、资源行与搜索索引。它跳过本地私有原件存在性检查。精编验收仍需在持有原件的工作区运行完整校验。

仅改管理学讲解时的提交示例，推送到 main 会发布到线上。

```bash
git add -- courses/management/study.json courses/management/guide.html
git diff --cached --stat
git commit -m "修订管理学讲义"
git push origin main
```

若多人同时维护，按课程分支工作，合并前先同步最新 main。在源文件上解决冲突，再按涉及的课程重新生成索引，避免以旧目录覆盖新课程。不要强推。增量检出、生成和提交减少维护端的传输及写入。[Pages 发布流程](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)仍由 GitHub 负责，不保证按单文件部署。

### 新增课程

1. 选稳定的英文短名，例如 `example-course`。在 `data/subjects.json` 的相应学科列表中加入短名。支持跨学科登记，第一个学科决定主分类和搜索文件。精简副本先运行 `python3 scripts/course_workspace.py example-course`。
2. 独立编写的课，在 `courses/example-course/` 放入课程页，另建 `data/manual/example-course.json`。下例适用于已提供讲义和急救段落的课程。真正的 `guide.html` 需有 `id="rush"` 或对应的前端路由，建议另放 `index.html` 供目录网址访问。

   ```json
   {
     "title": "示例课程",
     "kind": "course",
     "aliases": ["课程简称"],
     "overview": "guide.html",
     "sprint": "guide.html#rush",
     "keywords": ["核心知识点"],
     "shortcuts": [["第一章", "guide.html#chapter1"]]
   }
   ```

3. 由 NWU.icu 目录生成的课直接更新快照、短名映射和学科归属。精编课还要有已核对的台账和 `study.json`。手写课和自动生成课的短名不能冲突。
4. 按上一节用新短名生成和校验。先查看变更范围，确认资料有公开权限后提交源文件和对应生成物。无需手改首页、统计数字或目录脚本。

### 搜索与规模

- 简称、名称、学科和类型存在轻量的 `catalog.js` 中。知识点和文件名按主学科放在 `assets/search/<学科>.js`。只在搜索时加载当前范围涉及的索引，同页复用。首次跨全站检索会加载全部学科的文字索引。目录、学科索引和 `data/library-manifest.json` 均由脚本生成。
- 搜索多个词用空格隔开，支持全半角。名称和简称优先于知识点和文件名。可点「资料」定位讲义中的清单行。检索只覆盖已整理的知识点和目录，未索引原件全文。资料数只统计 NWU.icu 原资料入口。最近学习仅记录当前浏览器打开过的最近 50 门课程。
- 当前优先保留课程相对路径。大批图片、视频或整本教材不能直接沿用单文件打包方式扩充。当站点体积接近 [GitHub Pages 容量限制](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) 时，把有分发权限的大附件迁入按课程分目录的对象存储，在讲义中按需载入，保留站内阅读和原课程链接。未授权的原件继续留在私有工作区。
- 多人并行编辑或索引显著增大时，可由合并流程统一生成目录，单独拆分过大的学科索引。只有需要账号、跨设备同步或全文检索时才考虑引入服务端。

### 全站更新与回归

完整副本中如需同步上游，先对比新旧站点地图，核查新增、删除、改名和大文件。新增未映射的中文名称需要 `pypinyin`，原件下载及提取需安装 `scripts/requirements.txt`。更新公共模板、整个学科体系或全库时执行以下命令。

```bash
python3 scripts/build_library.py --dry-run
python3 scripts/build_library.py
python3 scripts/build_library.py --check
python3 scripts/validate_library.py --public-only
python3 tests/test_incremental.py
python3 -m http.server 8000
```

用浏览器打开 [本地界面检查页](http://localhost:8000/tests/shelf.html)，可复核多种屏宽、分页、入口、筛选和资料搜索。全站检查需完整的公开课程目录，无须提交原始课件、整本教材、私人笔记或 `.course-data/`。
