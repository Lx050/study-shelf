// 每门课一个对象。path 是相对于首页的目录，文件路径相对于该目录。
// 标题、分类、关键词、资料名和快捷入口均可搜索。shortcuts 可以省略。
window.studyShelf = [
  {
    code: "DSP",
    title: "数字信号处理",
    category: "电子信息",
    path: "courses/dsp/",
    keywords: "Digital Signal Processing 半小时 30分钟冲刺 速记 考前急救 从零跟做 零基础讲义 考前复习 真题冲刺 历年真题 2024 2025 2026 试卷 冲刺 信号 系统 采样 周期 线性 卷积 DTFT DFT FFT Z变换 蝶形图 IIR FIR 数字滤波器 窗函数 差分方程 收敛域",
    summary: "从读懂符号到独立算完一道题。",
    plan: "30 分钟冲刺 · 6 小时 · 10 小时加练",
    overview: "guide.html?v=understand-2#overview",
    sprint: "guide.html?v=understand-2#rush",
    books: [
      {file:"guide.html?v=understand-2", label:"两年真题与零基础讲义", info:"35 道真题 · 8 个单元", entries:[
        {"id": "learn", "label": "零基础入门", "info": "读懂一排数，动手跟着算", "icon": "steps"},
        {"id": "home", "label": "完整讲义", "info": "8 个单元 · 21 张背诵卡", "icon": "book"},
        {"id": "exam", "label": "两年真题", "info": "35 道原题 · 图解与自测", "icon": "test"}
      ]},
      {file:"practice.html?v=understand-2", label:"闭卷练习与答案", info:"43 道原题 · 32 道自测"}
    ],
    shortcuts: [
      ["DSP 课程首页","guide.html?v=understand-2#overview"], ["先认符号","guide.html?v=understand-2#primer"], ["按题找讲解","guide.html?v=understand-2#questions"], ["DFT 逐步图解","guide.html?v=understand-2#p2532"],
      ["6 / 10 小时计划","guide.html?v=understand-2#ep-plan"],
      ["新卷 · 18 题","guide.html?v=understand-2#paper25"],
      ["旧卷 · 17 题","guide.html?v=understand-2#paper24"],
      ["公式速查","guide.html?v=understand-2#sheet"],
      ["背诵卡","guide.html?v=understand-2#memory"],
      ["课件与教材原题","practice.html?v=understand-2#bank"],
      ["蝶形图","practice.html?v=understand-2#quickfft"],
      ["25 分钟模拟卷","practice.html?v=understand-2#mock"]
    ]
  },
  {
    code: "XG",
    title: "习概期末复习",
    category: "思想政治理论",
    path: "courses/xigai/",
    cover: "cover.webp",
    keywords: "习概 xigai 思政 教材原文 教材截图 习近平新时代中国特色社会主义思想概论 30分钟冲刺 考前背诵 判断 填空 单选 多选 简答 论述 模拟题 两个结合 两个确立 两个维护 六个必须坚持 社会主要矛盾 中国式现代化 全面领导 人民至上 以人民为中心 改革开放 高质量发展 新发展理念 教育 科技 人才 全过程人民民主 依法治国 文化自信 民生 生态文明 美丽中国 两山 国家安全 外交 人类命运共同体 从严治党 自我革命 强军目标 军队 一国两制 祖国统一 课堂重点 课后题 AI 短剧 长征精神",
    summary: "习近平新时代中国特色社会主义思想概论",
    plan: "30 分钟冲刺 · 18 个单元 · 101 张考点卡 · 144 道练习题",
    overview: "guide.html?v=read-1224#overview",
    sprint: "guide.html?v=read-1224#rush",
    books: [
      {file:"guide.html", label:"习概重点与六类题型自测", info:"101 个考点 · 144 道练习题", entries:[
        {id:"learn", label:"零基础入门", info:"看懂题干，跟着例题学作答", icon:"steps"},
        {id:"guide", tone:"home", label:"完整讲义", info:"18 个单元 · 101 张考点卡", icon:"book"},
        {id:"exam", label:"考前自测", info:"6 种题型 · 144 道练习题", icon:"test"}
      ]}
    ],
    shortcuts: [
      ["习概课程首页","guide.html?v=read-1224#overview"], ["教材原文","guide.html?v=read-1224#book"], ["易混概念","guide.html?v=read-1224#compare"],
      ["背诵卡","guide.html?v=read-1224#memory"], ["大题专项","guide.html?v=read-1224#test/hot"],
      ["以人民为中心","guide.html?v=read-1224#unit/4"], ["生态文明","guide.html?v=read-1224#unit/12"],
      ["全面从严治党","guide.html?v=read-1224#unit/17"], ["错题本","guide.html?v=read-1224#wrong"],
      ["课堂重点","guide.html?v=read-1224#class"], ["简答重点","guide.html?v=read-1224#short"], ["论述示范","guide.html?v=read-1224#essays"],
      ["新时代强军目标","guide.html?v=read-1224#unit/14"], ["一国两制","guide.html?v=read-1224#unit/15"],
      ["25 分钟小卷","guide.html?v=read-1224#test/mock"]
    ]
  },
  {
    code: "SENSORS",
    title: "现代传感器原理及应用",
    shortTitle: "传感器",
    category: "电子信息",
    path: "courses/sensors/",
    cover: "cover.svg",
    keywords: "传感器 传感技术 半小时冲刺 零基础 温度 热电偶 NTC PTC μPC616 AD590 光敏 光电 转速 CCD CMOS 力敏 应变片 半桥 全桥 电桥 压阻 压电 磁敏 霍尔 气敏 湿敏 声波 超声波 智能 555 自校准",
    summary: "从看懂分压电路到独立完成测量与控制题。",
    plan: "30 分钟冲刺 · 6 小时 · 10 小时加练",
    overview: "guide.html#home",
    sprint: "guide.html#plan/0/0",
    books: [
      {file:"guide.html", label:"零基础讲义与交互演示", info:"8 章 · 50 个考点", entries:[
        {id:"read/0", tone:"learn", label:"零基础入门", info:"从一盏路灯学看电路", icon:"steps"},
        {id:"study", tone:"home", label:"完整讲义", info:"8 章 · 9 个交互演示", icon:"book"},
        {id:"bank", tone:"exam", label:"题型练习", info:"69 道题 · 分步解析", icon:"test"}
      ]},
      {file:"guide.html#docs",label:"课件原页",info:"7 份资料 · 582 页 · 可放大查看"}
    ],
    shortcuts: [
      ["传感器课程首页","guide.html#home"], ["公式速查","guide.html#formulas"],
      ["符号与单位","guide.html#symbols"], ["背诵卡","guide.html#cards"],
      ["应变电桥","guide.html#read/3"], ["霍尔效应","guide.html#read/4"],
      ["错题本","guide.html#wrong"]
    ]
  },
  // 以下课程由 scripts/build_library.py 根据 NWU.icu 公开目录生成。
{
    "code": "COLLEGE CHEMISTRY",
    "title": "大学化学",
    "shortTitle": "大学化学",
    "category": "全校公共基础课",
    "path": "courses/college-chemistry/",
    "keywords": "大学化学 大学化学 college-chemistry 全校公共基础课 全校公共基础课 物质结构与化学键 化学热力学 化学平衡 电化学 化学反应速率 元素与化合物 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 普通化学复习提纲(全).doc 分析化学期末复习资料.doc 大学有机化学复习总结-详细资料.doc",
    "summary": "3 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COLLEGE PHYSICS",
    "title": "大学物理",
    "shortTitle": "大学物理",
    "category": "全校公共基础课",
    "path": "courses/college-physics/",
    "keywords": "大学物理 大学物理 college-physics 全校公共基础课 全校公共基础课 质点运动与牛顿定律 动量、能量与角动量 刚体转动 机械振动与波动 热学 电磁学与光学 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 物理实验12年考试卷.pdf 物理学第四版上-刘克哲.pdf 物理学第四版下-刘克哲.pdf 西北大学物理习题册答案_2.pdf 物理上17-18试卷.zip 西北大学物理习题册答案.tmp",
    "summary": "6 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COLLEGE ENGLISH",
    "title": "大学英语",
    "shortTitle": "大学英语",
    "category": "全校公共基础课",
    "path": "courses/college-english/",
    "keywords": "大学英语 大学英语 college-english 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 大学英语综合教程2(秦秀白、张怀健版)课后练习答案.docx 新世纪视听说教程第一册（第三版）听力MP3资料下载.zip 视听说音视频.zip",
    "summary": "3 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COLLEGE CHINESE",
    "title": "大学语文",
    "shortTitle": "大学语文",
    "category": "全校公共基础课",
    "path": "courses/college-chinese/",
    "keywords": "大学语文 大学语文 college-chinese 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 大学语文复习资料(全).doc 2013-2014年西大大学语文试题A-1.doc 2013-2014年西大大学语文试题A-2.doc 2014-2015年西大大学语文试题A-1.doc 2014-2015年西大大学语文试题A-2.doc 2016-2017年西大大学语文试题A-1.doc 2016-2017年西大大学语文试题A-2.doc 大学语文第2版(吴宝玲)高等教育出版社.pdf 高等语文(刘卫平)西北大学出版社.pdf 高等语文_刘卫平主编.pdf 大语2012-2013下A1.doc 大语2012-2013下A2.doc 大语2012-2013下B1.doc 大语2012-2013下B2.doc 语文课本课文.doc 2018年大学语文.pptx 大学语文2019试卷部分.jpg",
    "summary": "17 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 17 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "17 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENGINEERING DRAWING",
    "title": "工图",
    "shortTitle": "工图",
    "category": "全校公共基础课",
    "path": "courses/engineering-drawing/",
    "keywords": "工图 工图 engineering-drawing 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 1 投影法基础(1).ppt 2 基本体的投影.ppt 3 叠加.ppt 4 截切-2.ppt 5 相交.ppt 6 组合体.ppt 7 机件图样的画法.ppt 8 轴测图.ppt 9 尺寸标注.ppt 工图习题解答.ppt 工程制图.ppt 工程制图课件.zip",
    "summary": "12 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 12 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "12 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CALCULUS",
    "title": "微积分（高等数学）",
    "shortTitle": "微积分（高等数学）",
    "category": "全校公共基础课",
    "path": "courses/calculus/",
    "keywords": "微积分（高等数学） 微积分（高等数学） calculus 全校公共基础课 全校公共基础课 函数、极限与连续 导数与微分 微分中值定理 不定积分与定积分 多元函数微分 重积分与级数 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 微积分 重要公式及性质.pdf 高等数学 重要公式及性质.pdf 2020-2021学年第一学期微积分（第一层次）期末考试题.pdf 2020-2021学年第二学期微积分（第一层次）期末考试题.pdf 2020-2021第一学期微积分期末试卷.pdf 2022-2023学年第二学期《微积分（第一层次）》期中考试试题.pdf 2016-2020微积分（第一层次）Ⅰ期末考试题及答案-392-.pdf 2016-2020微积分（第一层次）Ⅰ期末考试题及答案[392].pdf 2020年中外-数学2-期末(线上考试).pdf 高等数学D试题.doc 高等数学 第7版 下册 同济大学.pdf 高数第一层次1、2册答案.pdf 高数第一层次习题答案1.pdf 高数第一层次习题答案2.pdf 高数第一层次习题答案3.pdf 高数第一层次习题答案4.pdf 微积分三、四册答案.pdf 微积分第一册答案（全）.pdf 微积分第二册答案（全）.pdf 高数第二层次上册(同济第七版)答案.pdf",
    "summary": "31 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "知识框架 · 31 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "31 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GENERAL CHEMISTRY",
    "title": "普通化学",
    "shortTitle": "普通化学",
    "category": "全校公共基础课",
    "path": "courses/general-chemistry/",
    "keywords": "普通化学 普通化学 general-chemistry 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 普通化学复习提纲(全).doc 分析化学期末复习资料.doc 大学有机化学复习总结-详细资料.doc 试题A(1).pdf 试题A.pdf 试题B(1).pdf 试题B.pdf 00 普通化学第1-3章 20211106 期中要点1-2.pdf 00 普通化学第1-3章 20211106 期中要点3.pdf 化学教材 (1).pdf 化学教材.pdf",
    "summary": "11 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 11 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "11 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHYSICS EXPERIMENT",
    "title": "普通物理实验",
    "shortTitle": "普通物理实验",
    "category": "全校公共基础课",
    "path": "courses/physics-experiment/",
    "keywords": "普通物理实验 普通物理实验 physics-experiment 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2017_物理实验讲义(北校区).doc 12-13年物理实验考试卷.pdf 18-19年物理实验试卷.pdf 大物实验数据仅供参考.pdf 物理实验考试复习资料（18-19年试卷+资料）.zip 磁性物质居里温度的测定.docx 金属比热容.docx 弹簧振子运动规律的研究.doc 18-19年物理实验试卷(1).jpg 18-19年物理实验试卷(3).jpg 18-19年物理实验试卷(4).jpg 18-19年物理实验试卷（2）.jpg 2007-2008基础物理实验期末试卷.zip 大物实验报告 (1).zip",
    "summary": "14 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 14 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "14 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PROBABILITY",
    "title": "概率论",
    "shortTitle": "概率论",
    "category": "全校公共基础课",
    "path": "courses/probability/",
    "keywords": "概率论 概率论 probability 全校公共基础课 全校公共基础课 随机事件与概率 条件概率与独立性 随机变量及分布 多维随机变量 数字特征 大数定律与中心极限定理 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 概率论期末复习知识点.docx 概率论 重要公式及性质.pdf 概率论期中考试试题与答案.pdf 《概率论与数理统计习题全解指南》浙大版（第四版）答案.pdf 2018概率论期末考试卷及老师上课漏的五道大题.zip 2018概率论期末试卷.zip",
    "summary": "6 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "知识框架 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "DISCRETE MATHEMATICS",
    "title": "离散数学",
    "shortTitle": "离散数学",
    "category": "全校公共基础课",
    "path": "courses/discrete-mathematics/",
    "keywords": "离散数学 离散数学 discrete-mathematics 全校公共基础课 全校公共基础课 命题逻辑 谓词逻辑 集合与关系 函数与映射 图论 树与代数结构 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 离散数学--期末复习.doc 离散数学整理版(20140115).zip 离散数学近5年期末试题.zip",
    "summary": "3 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "LINEAR ALGEBRA",
    "title": "线性代数",
    "shortTitle": "线性代数",
    "category": "全校公共基础课",
    "path": "courses/linear-algebra/",
    "keywords": "线性代数 线性代数 linear-algebra 全校公共基础课 全校公共基础课 行列式 矩阵及其运算 向量组与线性相关性 线性方程组 特征值与特征向量 二次型 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 A大学线性代数必过复习资料.doc 线性代数 重要公式及性质.pdf 线性代数公式.pdf 2017考研数学：线性代数必考公式与定理.docx A线性代数公式大全.doc 工数期末考试2014A.pdf 线性代数附册 学习辅导与习题全解 同济·第6版.pdf 西北大学2016-2017学年第二学期线性代数期末考试真题.jpg",
    "summary": "8 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 8 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "8 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTER BASICS",
    "title": "计算机基础",
    "shortTitle": "计算机基础",
    "category": "全校公共基础课",
    "path": "courses/computer-basics/",
    "keywords": "计算机基础 计算机基础 computer-basics 全校公共基础课 全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 计算机组成原理复习要点(复习必过).docx 《大学计算机基础》期末复习要点.doc Access知识点汇总.doc 2013级C期末试题(冯筠).doc 西北大学C语言课后习题第一章.pdf 西北大学C语言课后习题第三章.pdf 西北大学C语言课后习题第二章.pdf 西北大学C语言课后习题第四章.pdf VFP 数据库讲课内容 (new).docx VB习题答案.doc",
    "summary": "10 份 NWU.icu 原资料 · 全校公共基础课",
    "plan": "精编课程 · 10 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "10 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "C LANGUAGE",
    "title": "C 语言程序设计",
    "shortTitle": "C 语言程序设计",
    "category": "全校公共基础课 / 学院专业课",
    "path": "courses/c-language/",
    "keywords": "C 语言程序设计 C 语言程序设计 c-language 全校公共基础课 / 学院专业课 【117】信息科学技术学院(软件学院)、全校公共基础课 数据类型与输入输出 选择结构 循环结构 数组与排序 函数 字符串与指针 结构体与文件 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 c语言复习.pdf 《大学计算机基础》期末复习要点(1).doc C语言程序设计考试题.pdf Z00943C程序设计教程（第二版）谭浩强.pdf 15-16年程序设计.pdf 2013级C期末试题(冯筠)(1).doc 2013级C期末试题(冯筠).doc C语言2010级期末试题.doc C语言2013级期末试题(冯筠).doc C语言.docx C语言2015期中考试2.docx C语言2015期中考试2_2.docx C语言复习资料.rar 2014级c语言（李展）(1).doc 2015级c语言（王小凤）.doc C语言程序填空题.doc C语言经典算法100例.doc C语言选择题题库.doc C语言2016实验二实验报告模板.doc C语言2016实验二程序运行和调试.doc",
    "summary": "38 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)、全校公共基础课",
    "plan": "精编提纲 · 38 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "38 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "ENGINEERING MATHEMATICS",
    "title": "工程数学",
    "shortTitle": "工程数学",
    "category": "全校公共基础课 / 学院专业课",
    "path": "courses/engineering-mathematics/",
    "keywords": "工程数学 工程数学 engineering-mathematics 全校公共基础课 / 学院专业课 【117】信息科学技术学院(软件学院)、全校公共基础课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2023年12月真题.pdf 工数期末考试2014A.pdf 2020工程数学期末试卷.7z",
    "summary": "3 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)、全校公共基础课",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ACCOUNTING",
    "title": "会计学",
    "shortTitle": "会计学",
    "category": "学院专业课",
    "path": "courses/accounting/",
    "keywords": "会计学 会计学 accounting 学院专业课 【103】经济管理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 会计复习资料.docx 会计学复习资料A.docx 基础会计复习资料.docx",
    "summary": "3 份 NWU.icu 原资料 · 【103】经济管理学院",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ECONOMICS",
    "title": "微观与宏观经济学",
    "shortTitle": "微观与宏观经济学",
    "category": "学院专业课",
    "path": "courses/economics/",
    "keywords": "微观与宏观经济学 微观与宏观经济学 economics 学院专业课 【103】经济管理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 微观经济学复习重点_自作_LC.doc 微观经济期末复习资料.doc 微观经济学复习题及答案.doc 2009—2010学年第二学期微观试题.doc 微观经济学(西北大学任保平版)课后题答案-科学出版社.docx 微观经济学名词解释汇总(完整版).doc 科学出版社-任保平-宏观经济学知识要点-课后题答案.doc",
    "summary": "7 份 NWU.icu 原资料 · 【103】经济管理学院",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MICROECONOMICS",
    "title": "微观经济学",
    "shortTitle": "微观经济学",
    "category": "学院专业课",
    "path": "courses/microeconomics/",
    "keywords": "微观经济学 微观经济学 microeconomics 学院专业课 【103】经济管理学院 需求、供给与均衡 需求与供给弹性 消费者选择 生产与成本 市场结构 外部性与产权 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 经济学复习资料.doc 微观经济学注意点.docx 2.杨小卿《微观经济学》练习题.doc 微观经济学名词解释汇总(完整版).doc",
    "summary": "4 份 NWU.icu 原资料 · 【103】经济管理学院",
    "plan": "精编提纲 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "ECONOMICS PRINCIPLES",
    "title": "经济学原理",
    "shortTitle": "经济学原理",
    "category": "学院专业课",
    "path": "courses/economics-principles/",
    "keywords": "经济学原理 经济学原理 economics-principles 学院专业课 【103】经济管理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 经济学原理复习.docx 《经济学原理》期中考试题2022(1).pdf 第3章 供需分析.pdf 第4章 消费者.pdf 第5章 生产者.pdf 第6章 完全竞争市场.pdf 2023年第一学期经济学原理周文光期末考试真题.docx",
    "summary": "7 份 NWU.icu 原资料 · 【103】经济管理学院",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PUBLIC ADMINISTRATION",
    "title": "公共管理",
    "shortTitle": "公共管理",
    "category": "学院专业课",
    "path": "courses/public-administration/",
    "keywords": "公共管理 公共管理 public-administration 学院专业课 【104】公共管理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 公共管理导论-复习提纲.doc 公共管理导论重点总结.doc",
    "summary": "2 份 NWU.icu 原资料 · 【104】公共管理学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MANAGEMENT",
    "title": "管理学",
    "shortTitle": "管理学",
    "category": "学院专业课",
    "path": "courses/management/",
    "keywords": "管理学 管理学 management 学院专业课 【104】公共管理学院 管理者角色与技能 管理思想与决策 计划与目标管理 组织设计 领导与激励 沟通与控制 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 管理学复习重点.doc 管理学复习资料.docx",
    "summary": "2 份 NWU.icu 原资料 · 【104】公共管理学院",
    "plan": "精编课程 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "ORGANIZATIONAL BEHAVIOR",
    "title": "组织行为学",
    "shortTitle": "组织行为学",
    "category": "学院专业课",
    "path": "courses/organizational-behavior/",
    "keywords": "组织行为学 组织行为学 organizational-behavior 学院专业课 【104】公共管理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 组织行为学期末重点复习资料.doc 组织行为学复习资料.docx 组织行为学知识点归纳.docx",
    "summary": "3 份 NWU.icu 原资料 · 【104】公共管理学院",
    "plan": "精编课程 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PALEONTOLOGY",
    "title": "古生物",
    "shortTitle": "古生物",
    "category": "学院专业课",
    "path": "courses/paleontology/",
    "keywords": "古生物 古生物 paleontology 学院专业课 【110】地质学系 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018年古生物(刘建妮)期末试题.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【110】地质学系",
    "plan": "精编课程 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GEOCHEMISTRY",
    "title": "地球化学",
    "shortTitle": "地球化学",
    "category": "学院专业课",
    "path": "courses/geochemistry/",
    "keywords": "地球化学 地球化学 geochemistry 学院专业课 【110】地质学系 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 地球化学吴老师.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【110】地质学系",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GEOPHYSICAL EXPLORATION",
    "title": "地球物理勘探概论",
    "shortTitle": "地球物理勘探概论",
    "category": "学院专业课",
    "path": "courses/geophysical-exploration/",
    "keywords": "地球物理勘探概论 地球物理勘探概论 geophysical-exploration 学院专业课 【110】地质学系 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 地球物理勘探概论(课本).pdf",
    "summary": "1 份 NWU.icu 原资料 · 【110】地质学系",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GEOLOGICAL SURVEYING",
    "title": "地质地形测量学",
    "shortTitle": "地质地形测量学",
    "category": "学院专业课",
    "path": "courses/geological-surveying/",
    "keywords": "地质地形测量学 地质地形测量学 geological-surveying 学院专业课 【110】地质学系 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 地质地形测量学讲义.doc",
    "summary": "1 份 NWU.icu 原资料 · 【110】地质学系",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MINERALOGY",
    "title": "矿物学",
    "shortTitle": "矿物学",
    "category": "学院专业课",
    "path": "courses/mineralogy/",
    "keywords": "矿物学 矿物学 mineralogy 学院专业课 【110】地质学系 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 矿物学通论部分思考题.docx 第七章-卤化物矿物大类.ppt 第五章-矿物的形成与变化.ppt 第六章--自然元素矿物.ppt",
    "summary": "4 份 NWU.icu 原资料 · 【110】地质学系",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "INFORMATION OPTICS",
    "title": "信息光学",
    "shortTitle": "信息光学",
    "category": "学院专业课",
    "path": "courses/information-optics/",
    "keywords": "信息光学 信息光学 information-optics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 信息光学复习提纲１.pdf 光学信息技术原理及应用(第二版)课后答案.pdf 2021期末-1.jpg 2021期末-2.jpg",
    "summary": "4 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "OPTICS",
    "title": "光学",
    "shortTitle": "光学",
    "category": "学院专业课",
    "path": "courses/optics/",
    "keywords": "光学 光学 optics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 新概念物理教程光学赵凯华思考题解答.pdf 光学教程课后习题答案.pdf 物理学院——光学——2022-2023.zip",
    "summary": "3 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "FIBER OPTIC COMMUNICATION",
    "title": "光纤通信原理",
    "shortTitle": "光纤通信原理",
    "category": "学院专业课",
    "path": "courses/fiber-optic-communication/",
    "keywords": "光纤通信原理 光纤通信原理 fiber-optic-communication 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 光纤通信原理期末试卷.zip 光纤通信原理试卷参考答案.zip",
    "summary": "2 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "SEMICONDUCTOR PHYSICS",
    "title": "半导体物理",
    "shortTitle": "半导体物理",
    "category": "学院专业课",
    "path": "courses/semiconductor-physics/",
    "keywords": "半导体物理 半导体物理 semiconductor-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2023年半导体物理期中.pdf 半导体物理与器件习题答案第四版尼曼.pdf",
    "summary": "2 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ATOMIC PHYSICS",
    "title": "原子物理学",
    "shortTitle": "原子物理学",
    "category": "学院专业课",
    "path": "courses/atomic-physics/",
    "keywords": "原子物理学 原子物理学 atomic-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 物理学院 原子物理 2022-2023试题.zip 原子物理2017期末考题.zip",
    "summary": "2 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "SOLID STATE PHYSICS",
    "title": "固体物理学",
    "shortTitle": "固体物理学",
    "category": "学院专业课",
    "path": "courses/solid-state-physics/",
    "keywords": "固体物理学 固体物理学 solid-state-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 固体物理总复习题-更新.pdf 固体物理2020 期中考核题.pdf 固体物理2020 期中考核题参考解答.pdf 固体物理基础(阎守胜).pdf 固体物理学-黄昆-教材扫描版(高清)_含目录.pdf 黄昆《固体物理学》习题解析.pdf 《固体物理学(黄昆)》课后习题答案.pdf 固体物理学答案-黄昆原著-韩汝琦改编.pdf 期末试卷.zip 固体物理课本及答案.zip 课上ppt习题及答案.zip",
    "summary": "11 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 11 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "11 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MATHEMATICAL METHODS PHYSICS",
    "title": "数学物理方法",
    "shortTitle": "数学物理方法",
    "category": "学院专业课",
    "path": "courses/mathematical-methods-physics/",
    "keywords": "数学物理方法 数学物理方法 mathematical-methods-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 数学物理方法2020期中考试(王晓辉班).pdf 数学物理方法(杨孔庆)习题答案.pdf 数理方法16-17期末.zip 数理方法17-18期末.zip",
    "summary": "4 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ANALOG DIGITAL CIRCUITS",
    "title": "模拟电路数字电路",
    "shortTitle": "模拟电路数字电路",
    "category": "学院专业课",
    "path": "courses/analog-digital-circuits/",
    "keywords": "模拟电路数字电路 模拟电路数字电路 analog-digital-circuits 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 模拟电路考试题及答案.doc 数字电子技术_第三版课后答案(西安电子科技大学出版社.doc 模拟电路数字电路-(1).JPG 模拟电路数字电路-(2).JPG 模拟电路数字电路-(3).JPG",
    "summary": "5 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "FLUID MECHANICS",
    "title": "流体力学",
    "shortTitle": "流体力学",
    "category": "学院专业课",
    "path": "courses/fluid-mechanics/",
    "keywords": "流体力学 流体力学 fluid-mechanics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 流体力学-张兆顺-课本.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "THERMODYNAMICS STATISTICAL PHYSICS",
    "title": "热力学统计物理",
    "shortTitle": "热力学统计物理",
    "category": "学院专业课",
    "path": "courses/thermodynamics-statistical-physics/",
    "keywords": "热力学统计物理 热力学统计物理 thermodynamics-statistical-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 热力学统计物理_第四版_汪志诚_答案.pdf 热统往年卷17——18_20——21.zip",
    "summary": "2 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "THEORETICAL MECHANICS",
    "title": "理论力学",
    "shortTitle": "理论力学",
    "category": "学院专业课",
    "path": "courses/theoretical-mechanics/",
    "keywords": "理论力学 理论力学 theoretical-mechanics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 理论力学期末-(1).JPG 理论力学期末-(2).JPG 理论力学期末-(3).JPG 理论力学.zip",
    "summary": "4 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "THEORETICAL PHYSICS",
    "title": "理论物理",
    "shortTitle": "理论物理",
    "category": "学院专业课",
    "path": "courses/theoretical-physics/",
    "keywords": "理论物理 理论物理 theoretical-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2022年理论物理期中考试.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ELECTRODYNAMICS",
    "title": "电动力学",
    "shortTitle": "电动力学",
    "category": "学院专业课",
    "path": "courses/electrodynamics/",
    "keywords": "电动力学 电动力学 electrodynamics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 电动力学复习资料.pdf 复旦-周磊-电动力学讲义.pdf 电动力学期末复习.doc 电动力学 第三版 郭硕鸿.pdf 电动力学(郭硕鸿).pdf 电动力学_刘觉平着—高等教育出版社.pdf 电动力学习题.pdf 电动力学导论（D.J.Griffiths）.pdf 电动力学第三版课后答案.pdf 电动1.jpg 电动2.jpg 电动力学.JPG 电动力学2.JPG 电动力学课后答案及期末试题.zip",
    "summary": "14 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 14 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "14 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ELECTROMAGNETISM",
    "title": "电磁学",
    "shortTitle": "电磁学",
    "category": "学院专业课",
    "path": "courses/electromagnetism/",
    "keywords": "电磁学 电磁学 electromagnetism 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 电磁学(赵凯华,陈熙谋第三版)第一章习题解答.pdf 电磁学(赵凯华,陈熙谋第三版)第三章习题解答.pdf 电磁学(赵凯华,陈熙谋第三版)第二章习题及解答.pdf 电磁学(赵凯华,陈熙谋第三版)第五章习题及解答.pdf 电磁学(赵凯华,陈熙谋第三版)第六章习题及解答.pdf 电磁学(赵凯华,陈熙谋第三版)第四章习题及解答.pdf 电磁学--赵凯华(课本).pdf",
    "summary": "7 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTATIONAL PHYSICS",
    "title": "计算物理",
    "shortTitle": "计算物理",
    "category": "学院专业课",
    "path": "courses/computational-physics/",
    "keywords": "计算物理 计算物理 computational-physics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 计算物理.rar",
    "summary": "1 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MODERN PHYSICS EXPERIMENT",
    "title": "近物实验",
    "shortTitle": "近物实验",
    "category": "学院专业课",
    "path": "courses/modern-physics-experiment/",
    "keywords": "近物实验 近物实验 modern-physics-experiment 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 近代物理实验期末-(1).JPG 近代物理实验期末-(2).JPG 近代物理实验期末-(3).JPG 近代物理实验期末-(4).JPG",
    "summary": "4 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "QUANTUM MECHANICS",
    "title": "量子力学",
    "shortTitle": "量子力学",
    "category": "学院专业课",
    "path": "courses/quantum-mechanics/",
    "keywords": "量子力学 量子力学 quantum-mechanics 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 路径积分与量子力学导引.pdf 量子力学 卷1 第5版 曾谨言.pdf 量子力学期末(1).JPG 量子力学期末-(2).JPG 量子力学期中期末等.zip",
    "summary": "5 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "QUANTUM COMPUTING",
    "title": "量子计算",
    "shortTitle": "量子计算",
    "category": "学院专业课",
    "path": "courses/quantum-computing/",
    "keywords": "量子计算 量子计算 quantum-computing 学院专业课 【112】物理学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 量子计算和量子信息（尼尔森著）.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【112】物理学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MICROCOMPUTER INTERFACE",
    "title": "微机原理与接口技术",
    "shortTitle": "微机原理与接口技术",
    "category": "学院专业课",
    "path": "courses/microcomputer-interface/",
    "keywords": "微机原理与接口技术 微机原理与接口技术 microcomputer-interface 学院专业课 【112】物理学院、【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 微机原理及接口技术期末复习资料重点归纳.doc 微机原理与接口技术-复习题.doc 2016-2018微机原理期末考试试卷（增强扫描）.pdf 2018微机原理期末试卷.pdf 2021-2022年 微机原理期中考试试卷-通信工程.pdf 微型计算机原理与接口技术_清华第四版-吴宁.pdf 微机原理(第三版)冯博琴答案.pdf 微机原理指令合集.docx 32位微型计算机原理   史新福  第3版  西工大版   答案.ppt 物理学院 微机原理与接口技术16-18期末试题.7z 2016-2017微机原理试卷.zip 2018微机原理期末试卷.zip 微机原理ppt.zip",
    "summary": "13 份 NWU.icu 原资料 · 【112】物理学院、【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 13 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "13 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CIRCUIT ANALYSIS",
    "title": "电路分析",
    "shortTitle": "电路分析",
    "category": "学院专业课",
    "path": "courses/circuit-analysis/",
    "keywords": "电路分析 电路分析 circuit-analysis 学院专业课 【112】物理学院、【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 电路分析基础复习提纲.doc 电路分析基础复习提纲.doc 电路分析基础试题大全及答案 (1).pdf 电路分析基础试题大全及答案.pdf 《电路》(第四版)邱关源，高等教育出版社(1).pdf 电路习题解析.pdf 大学教材全解+电路+邱关源第五版5版+课后习题考研真题答案解析.pdf 电路分析课件.zip 电路分析ppt.rar 电路题目.zip",
    "summary": "10 份 NWU.icu 原资料 · 【112】物理学院、【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 10 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "10 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MOLECULAR BIOLOGY",
    "title": "分子生物学",
    "shortTitle": "分子生物学",
    "category": "学院专业课",
    "path": "courses/molecular-biology/",
    "keywords": "分子生物学 分子生物学 molecular-biology 学院专业课 【113】生科院 DNA 结构与复制 转录 翻译 基因表达调控 DNA 损伤修复 分子克隆 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 20240227--分子实验讲义.doc Molecular Biology 4th(精要速览原版英文教材).pdf 分子生物学2025-2026期末.pdf 翻译后为2024年期中.pdf 分子生物学2025-2026期中.docx 分子问答.txt",
    "summary": "6 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "知识框架 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ZOOLOGY",
    "title": "动物学",
    "shortTitle": "动物学",
    "category": "学院专业课",
    "path": "courses/zoology/",
    "keywords": "动物学 动物学 zoology 学院专业课 【113】生科院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 期中参考.jpg",
    "summary": "1 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MODERN INSTRUMENTAL ANALYSIS",
    "title": "现代仪器分析",
    "shortTitle": "现代仪器分析",
    "category": "学院专业课",
    "path": "courses/modern-instrumental-analysis/",
    "keywords": "现代仪器分析 现代仪器分析 modern-instrumental-analysis 学院专业课 【113】生科院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 现代仪器分析2025-2026期末.docx",
    "summary": "1 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ECOLOGY",
    "title": "生态学",
    "shortTitle": "生态学",
    "category": "学院专业课",
    "path": "courses/ecology/",
    "keywords": "生态学 生态学 ecology 学院专业课 【113】生科院 个体与环境 种群 群落 生态系统 物质循环与能量流动 保护与恢复生态 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 基础生态学终结版复习题.pdf 生态学2025-2026期末.docx",
    "summary": "2 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "知识框架 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "BIOSTATISTICS",
    "title": "生物统计学",
    "shortTitle": "生物统计学",
    "category": "学院专业课",
    "path": "courses/biostatistics/",
    "keywords": "生物统计学 生物统计学 biostatistics 学院专业课 【113】生科院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 生物统计学2025-2026期末.docx",
    "summary": "1 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CELL BIOLOGY",
    "title": "细胞生物学",
    "shortTitle": "细胞生物学",
    "category": "学院专业课",
    "path": "courses/cell-biology/",
    "keywords": "细胞生物学 细胞生物学 cell-biology 学院专业课 【113】生科院 细胞结构 细胞膜与运输 细胞器 细胞骨架 细胞周期 细胞信号转导 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 西北大学2003年研究生入学考试试题.pdf 西北大学2004年研究生入学考试试题.pdf 西北大学2005年研究生入学考试试题.pdf 西北大学2006年研究生入学考试试题.pdf 西北大学2007年研究生入学考试试题.pdf 西北大学2008年研究生入学考试试题.pdf 西北大学2009年研究生入学考试试题.pdf 西北大学2010年研究生入学考试试题.pdf 西北大学2011年研究生入学考试试题.pdf 西北大学2012年研究生入学考试试题.pdf 西北大学2013年研究生入学考试试题.pdf 西北大学2014年研究生入学考试试题.pdf 西北大学2015年研究生入学考试试题.pdf 西北大学2016年研究生入学考试试题.pdf 西北大学2017年研究生入学考试试题.pdf 西北大学2018年研究生入学考试试题.pdf 西北大学2019年研究生入学考试试题.pdf 西北大学2020年研究生入学考试试题.pdf 细胞.docx 细胞名词.docx",
    "summary": "119 份 NWU.icu 原资料 · 【113】生科院",
    "plan": "知识框架 · 119 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "119 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MICROBIOLOGY",
    "title": "微生物学",
    "shortTitle": "微生物学",
    "category": "学院专业课",
    "path": "courses/microbiology/",
    "keywords": "微生物学 微生物学 microbiology 学院专业课 【113】生科院、【115】化工学院 微生物形态与结构 培养与生长 代谢 遗传与变异 分类与鉴定 微生物生态 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 周德庆《微生物学教程》__考点精讲.pdf 周德庆《微生物学教程》考点过关习题练习%282%29.pdf 课后题整理1.docx 课后题整理2.docx 周德庆微生物学教程4（比沈萍写的好）.pdf 周德庆《微生物学教程》模拟五套卷%281%29.pdf 微生物实验试题.doc 微生物学2025-2026期末.docx",
    "summary": "8 份 NWU.icu 原资料 · 【113】生科院、【115】化工学院",
    "plan": "知识框架 · 8 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "8 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "BIOCHEMISTRY",
    "title": "生物化学",
    "shortTitle": "生物化学",
    "category": "学院专业课",
    "path": "courses/biochemistry/",
    "keywords": "生物化学 生物化学 biochemistry 学院专业课 【113】生科院、【115】化工学院 蛋白质 酶 核酸 糖代谢 脂代谢 生物氧化与代谢调控 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 生化重点问答.doc 西北大学生物化学期末试题（一堆）.pdf 生化期末速成.docx 生化简答题答案.doc 生化下 课后题.zip",
    "summary": "5 份 NWU.icu 原资料 · 【113】生科院、【115】化工学院",
    "plan": "知识框架 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPLEX ANALYSIS",
    "title": "复变函数",
    "shortTitle": "复变函数",
    "category": "学院专业课",
    "path": "courses/complex-analysis/",
    "keywords": "复变函数 复变函数 complex-analysis 学院专业课 【114】数学学院 复数与复变函数 解析函数 复积分 级数 留数 共形映射 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2022年复变函数期中试题（两份）.pdf 2023-2024学年第一学期复变函数与数理方程期中考试题.pdf 《高等数学  物理类专业用  第4册》_12650068.pdf 复变与数理方程2022.pdf 《复变函数与积分变换》期末考试试卷及答案.doc 复变函数(第四版)课后习题答案.pdf 川大版高数第四册最全答案.pdf",
    "summary": "7 份 NWU.icu 原资料 · 【114】数学学院",
    "plan": "精编课程 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MATHEMATICAL ANALYSIS",
    "title": "数学分析",
    "shortTitle": "数学分析",
    "category": "学院专业课",
    "path": "courses/mathematical-analysis/",
    "keywords": "数学分析 数学分析 mathematical-analysis 学院专业课 【114】数学学院 实数与极限 一元函数微分学 一元函数积分学 数项级数 函数列与函数项级数 多元微积分 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 数学分析知识点总结.doc 2022级数学分析期中考试题.pdf 1_2020级数学分析期中考试 含解析.pdf 数学分析_某年拔尖班半期考试.pdf",
    "summary": "4 份 NWU.icu 原资料 · 【114】数学学院",
    "plan": "知识框架 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ADVANCED ALGEBRA",
    "title": "高等代数",
    "shortTitle": "高等代数",
    "category": "学院专业课",
    "path": "courses/advanced-algebra/",
    "keywords": "高等代数 高等代数 advanced-algebra 学院专业课 【114】数学学院 多项式 行列式与矩阵 线性方程组 线性空间 线性变换 欧氏空间 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2021年大一高等代数期中考试题.pdf 2019-2020第一学期高等代数.pdf mmexport1626582630126.jpg mmexport1626582677850.jpg",
    "summary": "4 份 NWU.icu 原资料 · 【114】数学学院",
    "plan": "知识框架 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "INSTRUMENTAL ANALYSIS",
    "title": "仪器分析",
    "shortTitle": "仪器分析",
    "category": "学院专业课",
    "path": "courses/instrumental-analysis/",
    "keywords": "仪器分析 仪器分析 instrumental-analysis 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 仪器分析2019年复习提纲.docx 仪器分析2019年12月真题.docx 分析化学第六版课后答案及思考题.doc 吸光光度法.ppt 气相色谱.ppt 实验报告-水中微量氟的测定（离子选择电极法）.jpg",
    "summary": "6 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CATALYSIS",
    "title": "催化",
    "shortTitle": "催化",
    "category": "学院专业课",
    "path": "courses/catalysis/",
    "keywords": "催化 催化 catalysis 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 工业催化-重点背诵（工艺许多考点）.pdf 2020工业催化期末考试复习范围.doc 2016-2017学年第一学期催化-期末真题.pdf 2016年工业催化题目.pdf 2018-2019学年第一学期催化-期末真题.pdf 工业催化  第3版.pdf 工业催化-概念汇总.docx 能源催化基础2021年1月真题.docx 17工艺-工业催化.jpg 18工艺-工业催化-1.jpg 18工艺-工业催化-2.jpg 18工艺-工业催化-3.jpg",
    "summary": "12 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 12 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "12 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHARMACEUTICAL ENGINEERING",
    "title": "制药工程",
    "shortTitle": "制药工程",
    "category": "学院专业课",
    "path": "courses/pharmaceutical-engineering/",
    "keywords": "制药工程 制药工程 pharmaceutical-engineering 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 制药分离工程_12347941.pdf 天然药物化学 第7版 本科药学 配增值_14051504.pdf 微生物学 第8版_沈萍 教材.pdf 微生物学实验.pdf 药品生产质量管理工程.pdf 药物合成反应 第4版_14145095.pdf",
    "summary": "6 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL REACTION ENGINEERING",
    "title": "化学反应工程",
    "shortTitle": "化学反应工程",
    "category": "学院专业课",
    "path": "courses/chemical-reaction-engineering/",
    "keywords": "化学反应工程 化学反应工程 chemical-reaction-engineering 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 化学反应工程网上复习题（有参考意义）.doc 化学反应工程-教材.pdf 西北大学2015-2016学年第2学期化学反应工程期末真题.pdf 西北大学2016-2017学年第2学期化学反应工程期末真题.pdf 化学反应工程2020年8月真题.docx",
    "summary": "5 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL PROCESS CONTROL",
    "title": "化工仪表及自动化",
    "shortTitle": "化工仪表及自动化",
    "category": "学院专业课",
    "path": "courses/chemical-process-control/",
    "keywords": "化工仪表及自动化 化工仪表及自动化 chemical-process-control 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018年仪表及自动化复习.ppt 仪表计算题-例题.pdf 化工仪表及自动化-第6版-教材.pdf 化工仪表及自动化例题习题集.pdf 仪表期末-例题.docx 化工仪表及自动化2020年8月真题.docx 陆の教诲.docx 10.jpg 2.jpg 3.jpg 4.jpg 5.jpg 6.jpg 7.jpg 8.jpg 9.jpg 1.jpeg",
    "summary": "17 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 17 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "17 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL TRANSPORT PROCESSES",
    "title": "化工传递过程",
    "shortTitle": "化工传递过程",
    "category": "学院专业课",
    "path": "courses/chemical-transport-processes/",
    "keywords": "化工传递过程 化工传递过程 chemical-transport-processes 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 传递复习.pptx 传递往年题目.pdf 化工传递过程基础(第三版).pdf 化工传递过程2019年12月真题.docx 传递题目疑问解答.jpg 边界层速度分布和温度分布.jpg",
    "summary": "6 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL ENGINEERING PRINCIPLES",
    "title": "化工原理",
    "shortTitle": "化工原理",
    "category": "学院专业课",
    "path": "courses/chemical-engineering-principles/",
    "keywords": "化工原理 化工原理 chemical-engineering-principles 学院专业课 【115】化工学院 流体流动 流体输送 传热 蒸馏 吸收 干燥 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 化工原理下册马晓迅老师复习题部分解答.docx 化工原理复习题.doc 化工原理上期中复习.ppt 化工原理上期末复习.pptx 化工原理下册期末考试题.pdf 化工原理2020年1月真题.docx 2016级化工原理（上）期中考试A卷.doc 化工原理上期中试卷.pptx 化工原理下册-预测题.doc 2015级化工原理（上）期中考试A卷答案.doc 化工原理上题库.pptx",
    "summary": "11 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "知识框架 · 11 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "11 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL ENGINEERING THERMODYNAMICS",
    "title": "化工热力学",
    "shortTitle": "化工热力学",
    "category": "学院专业课",
    "path": "courses/chemical-engineering-thermodynamics/",
    "keywords": "化工热力学 化工热力学 chemical-engineering-thermodynamics 学院专业课 【115】化工学院 热力学基本定律 流体性质 热力学循环 溶液与逸度 相平衡 反应平衡 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2013-2014年化工热力学真题.pdf 化工热力学2019.10期中考试.pdf 等压泡点计算框图.pdf 化工热力学2020年1月真题.docx 化工热力学-学习指南（期中考试用）.doc 第2章解答-减.doc 第3章解答-减.doc",
    "summary": "7 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "知识框架 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL SAFETY ENVIRONMENT",
    "title": "化工环保与安全",
    "shortTitle": "化工环保与安全",
    "category": "学院专业课",
    "path": "courses/chemical-safety-environment/",
    "keywords": "化工环保与安全 化工环保与安全 chemical-safety-environment 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 往年真题回忆重点.pdf 化工环保与安全2019年12月真题.docx 化工环保与技术-大纲.doc 化工安全环保1.ppt 化工废气、废渣处理3.ppt 化工废水处理2.ppt 化工环保-噪声及其他.ppt 化工环保4-9.ppt",
    "summary": "8 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 8 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "8 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL DESIGN COMPUTATION",
    "title": "化工设计与计算",
    "shortTitle": "化工设计与计算",
    "category": "学院专业课",
    "path": "courses/chemical-design-computation/",
    "keywords": "化工设计与计算 化工设计与计算 chemical-design-computation 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 西北大学2020-2021学年第2学期期末考试题（含答案）.pdf 化工设计与计算PID首页图.pdf 03-工艺流程草图-2017115131-能化曹宏晨.pdf 04-期中论文-2017115131-能化曹宏晨.pdf 西北大学2016-2017学年第2学期化工设计与计算真题.pdf 化工设计课件-2020-赵彬然.pptx 陈立宇-化工设计与计算课件.pptx 化工设计考题2020A.docx 化工设计考题2020B.docx 陈立宇-化工设计与计算建立工艺流程模拟-1.pptx 陈立宇-化工设计与计算建立工艺流程模拟-2.pptx 陈立宇-化工设计与计算建立工艺流程模拟-3.pptx 陈立宇-化工设计与计算建立工艺流程模拟-4.pptx 2019年化工设计与计算大题.jpg 西北大学2009-2010学年第2学期化工设计与计算真题.jpg 西北大学2011-2012学年第2学期化工设计与计算真题.jpg",
    "summary": "16 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 16 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "16 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL PROCESS SYSTEMS",
    "title": "化工过程分析与合成-系统工程",
    "shortTitle": "化工过程分析与合成-系统工程",
    "category": "学院专业课",
    "path": "courses/chemical-process-systems/",
    "keywords": "化工过程分析与合成-系统工程 化工过程分析与合成-系统工程 chemical-process-systems 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 大连理工大学-化工过程综合与分析考试题库.pdf 系统工程.docx 化工过程分析与合成-1.jpg 化工过程合成与分析-2.jpg",
    "summary": "4 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "NATURAL MEDICINAL CHEMISTRY",
    "title": "天然药物化学",
    "shortTitle": "天然药物化学",
    "category": "学院专业课",
    "path": "courses/natural-medicinal-chemistry/",
    "keywords": "天然药物化学 天然药物化学 natural-medicinal-chemistry 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 天然药化 .docx 第一章总论作业.doc 第七章三萜及其苷1.doc 第三章苯丙素.doc 第九章生物碱.doc 第二章糖和苷.doc 第五章黄酮类化合物.doc 第八章甾体及其苷类.doc 第六章第八章作业.doc 第四章醌类化合物.doc 期中考试.doc 总论-1讲.ppt 总论-1讲new.ppt 总论-2讲.ppt 第七章三萜及其苷.ppt 第三章苯丙素.ppt 第九章、生物碱.ppt 第二章糖和苷.ppt 第五章 黄酮.ppt 第八章甾体及其苷.ppt",
    "summary": "22 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 22 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "22 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "EXPERIMENTAL DATA ANALYSIS",
    "title": "实验数据处理",
    "shortTitle": "实验数据处理",
    "category": "学院专业课",
    "path": "courses/experimental-data-analysis/",
    "keywords": "实验数据处理 实验数据处理 experimental-data-analysis 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2019-2020学年实验数据处理期末考试题.pdf 2020-2021学年实验数据处理期末考试题(2021.1.8).pdf 2019数据处理考试B终.docx 2019数据处理考试B答案及评分标准.docx -1bf6a2752ae8ecd8.jpg -34bcfe39a97e1641.jpg -375ed06fa92997f.jpg -420553c09c0e8b1a.jpg -74fd96321feb203d.jpg 25880ecc392a2f92.jpg 672c45f6f09288d0.jpg 数据处理考题1.jpg 数据处理考题2.jpg 数据处理题目.jpg 2021.1.8实验数据处理计算题实例.xlsx",
    "summary": "15 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 15 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "15 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENGINEERING THERMODYNAMICS",
    "title": "工程热力学",
    "shortTitle": "工程热力学",
    "category": "学院专业课",
    "path": "courses/engineering-thermodynamics/",
    "keywords": "工程热力学 工程热力学 engineering-thermodynamics 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 工程热力学课件—清华大学史琳.pdf 工程热力学   第5版_14372481.pdf 工程热力学.docx 工程热力学第四版答案.pdf 工程热力学 第四版思考题答案(完整版)(沈维道)(高等教育出版社)(1).doc",
    "summary": "5 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CHEMICAL TECHNOLOGY",
    "title": "工艺化工工艺学",
    "shortTitle": "工艺化工工艺学",
    "category": "学院专业课",
    "path": "courses/chemical-technology/",
    "keywords": "工艺化工工艺学 工艺化工工艺学 chemical-technology 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 工艺-煤化工期末复习整理.pdf 工艺化工工艺学.zip",
    "summary": "2 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "APPLIED SPECTROSCOPY",
    "title": "应用波谱分析",
    "shortTitle": "应用波谱分析",
    "category": "学院专业课",
    "path": "courses/applied-spectroscopy/",
    "keywords": "应用波谱分析 应用波谱分析 applied-spectroscopy 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 Beynon_mss 贝农表.pdf 有机质谱.pdf 氢核磁共振波谱.pdf 碳核磁共振波谱.pdf 紫外-可见吸收光谱.pdf 红外光谱.pdf 绪论.pdf 贝农表.pdf 应用波谱解析  第1次 作业.docx 应用波谱解析  第2次 作业 UV-Vis.docx 应用波谱解析  第3次 作业 FTIR.docx 应用波谱解析  第4次 作业 1HNMR.docx 应用波谱解析  第5次 作业 13CNMR.docx 应用波谱解析  第6次 作业 综合解析.docx",
    "summary": "14 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 14 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "14 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "XIN NENG YUAN YU KE ZAI SHENG NENG YUAN",
    "title": "新能源与可再生能源",
    "shortTitle": "新能源与可再生能源",
    "category": "学院专业课",
    "path": "courses/xin-neng-yuan-yu-ke-zai-sheng-neng-yuan/",
    "keywords": "新能源与可再生能源 新能源与可再生能源 xin-neng-yuan-yu-ke-zai-sheng-neng-yuan 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 新能源复习概要.docx 新能源概论-教材.pdf 新能源与可再生能源2020年8月真题.docx",
    "summary": "3 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ORGANIC CHEMISTRY LAB",
    "title": "有机实验",
    "shortTitle": "有机实验",
    "category": "学院专业课",
    "path": "courses/organic-chemistry-lab/",
    "keywords": "有机实验 有机实验 organic-chemistry-lab 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 实验讲义.doc 有机化学实验指导.doc",
    "summary": "2 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MECHANICAL PRINCIPLES DESIGN",
    "title": "机械原理与设计",
    "shortTitle": "机械原理与设计",
    "category": "学院专业课",
    "path": "courses/mechanical-principles-design/",
    "keywords": "机械原理与设计 机械原理与设计 mechanical-principles-design 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 机械设计基础-第10章.pdf 机械设计基础-第11章.pdf 机械设计基础-第13章.pdf 机械设计基础-第14章.pdf 机械设计基础-第15章.pdf 机械设计基础-第16章-1.pdf 机械设计基础-第16章-2.pdf 机械设计基础-第17章.pdf 机械设计基础-第9章.pdf 机械设计课程设计-LLZHU-1.pdf 李兴华 - 机械设计课程设计.pdf 化工容器5.docx 化工容器设计课程设计 (1).docx 化工容器设计课程设计.docx 机械设计课程设计.docx 机械设计课程设计.docx 课程设计 (1).docx 课程设计.docx 输出轴.docx 键和轴承.docx",
    "summary": "21 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 21 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "21 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHYSICAL CHEMISTRY",
    "title": "物理化学",
    "shortTitle": "物理化学",
    "category": "学院专业课",
    "path": "courses/physical-chemistry/",
    "keywords": "物理化学 物理化学 physical-chemistry 学院专业课 【115】化工学院 气体与状态方程 热力学第一定律 热力学第二定律 相平衡 化学平衡 电化学与动力学 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018物理化学上册真题.pdf 物理化学  上-教材.pdf 物理化学  下-教材.pdf",
    "summary": "3 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "知识框架 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "BIOPROCESS ANALYSIS",
    "title": "生物过程分析检测",
    "shortTitle": "生物过程分析检测",
    "category": "学院专业课",
    "path": "courses/bioprocess-analysis/",
    "keywords": "生物过程分析检测 生物过程分析检测 bioprocess-analysis 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 生物过程分析检测期末试题2021.1.4.docx",
    "summary": "1 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ELECTRICAL ELECTRONIC ENGINEERING",
    "title": "电工电子",
    "shortTitle": "电工电子",
    "category": "学院专业课",
    "path": "courses/electrical-electronic-engineering/",
    "keywords": "电工电子 电工电子 electrical-electronic-engineering 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 工程材料考试重点.ppt 电工电子作业.pdf 第10章电气控制技术.pdf 第1章电路和电路元件.pdf 第2章电路分析基础1.pdf 第2章电路分析基础2.pdf 第3章分立元件基本电路.pdf 第9章变压器和电动机.pdf 电工电子补考题.pdf 西北大学2015年电工电子真题（陆镝莱老师）.pdf 电子技术基础-第1次作业-2024 (1).pdf 电子技术基础-第2次作业 (1).pdf 第1章-二极管三极管.pdf 第1章电路和电路元件-2024.pdf 第2章分立元件基本电路-1.pdf 第2章电路分析基础1-2024.pdf 第2章电路分析基础2-2024.pdf 第2章电路分析基础3-2024.pdf 电工电子2020年1月简答题.txt 工程材料思考题.doc",
    "summary": "31 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 31 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "31 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENERGY CHEMISTRY ENGLISH",
    "title": "能化专业英语",
    "shortTitle": "能化专业英语",
    "category": "学院专业课",
    "path": "courses/energy-chemistry-english/",
    "keywords": "能化专业英语 能化专业英语 energy-chemistry-english 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 能源化工专业英语2021年1月真题.docx",
    "summary": "1 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENERGY CHEMICAL ENGINEERING INTRO",
    "title": "能源化学工程概论",
    "shortTitle": "能源化学工程概论",
    "category": "学院专业课",
    "path": "courses/energy-chemical-engineering-intro/",
    "keywords": "能源化学工程概论 能源化学工程概论 energy-chemical-engineering-intro 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 复习资料汇总.docx 能源化工概论-重点内容.pdf 能源化工概论期中考试.pdf 能源化工概论2019年12月真题.docx",
    "summary": "4 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENERGY CHEMICAL TECHNOLOGY",
    "title": "能源化学工艺学",
    "shortTitle": "能源化学工艺学",
    "category": "学院专业课",
    "path": "courses/energy-chemical-technology/",
    "keywords": "能源化学工艺学 能源化学工艺学 energy-chemical-technology 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 煤化工复习题.docx 煤化工复习题.docx 煤化工试题.docx 煤化工试题.docx 天然气化工工艺学-教材.pdf 煤化工工艺学-第2版-教材.pdf 石油化工工艺学-教材.pdf 天然气化工工艺学-教材.pdf 煤化工工艺学-第2版-教材.pdf 石油化工工艺学-教材.pdf 17能化曹宏晨.docx 17能化曹宏晨陕北内热式直立方型炉存在的问题及改进.docx 能源化学工艺学2020年8月真题.docx 17能化曹宏晨.docx 17能化曹宏晨陕北内热式直立方型炉存在的问题及改进.docx 能源化学工艺学2020年8月真题.docx",
    "summary": "16 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 16 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "16 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHARMACEUTICS",
    "title": "药剂学",
    "shortTitle": "药剂学",
    "category": "学院专业课",
    "path": "courses/pharmaceutics/",
    "keywords": "药剂学 药剂学 pharmaceutics 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 药剂学.docx",
    "summary": "1 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MEDICINAL CHEMISTRY",
    "title": "药物化学",
    "shortTitle": "药物化学",
    "category": "学院专业课",
    "path": "courses/medicinal-chemistry/",
    "keywords": "药物化学 药物化学 medicinal-chemistry 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 药物化学.pdf 药化.docx",
    "summary": "2 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHARMACOLOGY",
    "title": "药理学",
    "shortTitle": "药理学",
    "category": "学院专业课",
    "path": "courses/pharmacology/",
    "keywords": "药理学 药理学 pharmacology 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 药理学.docx 2020年药理学要点6.26.ppt",
    "summary": "2 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PHARMACEUTICAL POLYMERS",
    "title": "药用高分子材料学",
    "shortTitle": "药用高分子材料学",
    "category": "学院专业课",
    "path": "courses/pharmaceutical-polymers/",
    "keywords": "药用高分子材料学 药用高分子材料学 pharmaceutical-polymers 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 15124-药用高分子材料学（第三版）（超清版高教材）--郑俊民 主编 2009.pdf 第5章药用高分子包装材料 .pdf 第一章高分子的概述、分子量、结构.pdf 第三章高分子材料在药剂中的应用原理  .pdf 第二章高分子材料的物理化学性质 .pdf 第四章高分子反应.pdf 目录显示页数+15为实际页数.txt",
    "summary": "7 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PROCESS EQUIPMENT DESIGN",
    "title": "过程设备设计",
    "shortTitle": "过程设备设计",
    "category": "学院专业课",
    "path": "courses/process-equipment-design/",
    "keywords": "过程设备设计 过程设备设计 process-equipment-design 学院专业课 【115】化工学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 过程设备设计 复习.docx 1.5-2.3.pdf 2.4-3.4.pdf 1.1塔设备.pdf 1.2塔设备计算.pdf 2.1换热设备1.pdf 2.2换热设备2.pdf 2.3 管板的强度计算.pdf 2.4 U形膨胀节的计算.pdf 2.5管壳式换热器的振动与防止.pdf 3反应设备.pdf 某浮阀塔.docx 第二次作业 word.docx 过程设备设计 思考题答案.docx",
    "summary": "14 份 NWU.icu 原资料 · 【115】化工学院",
    "plan": "资料导读 · 14 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "14 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ORGANIC CHEMISTRY",
    "title": "有机化学",
    "shortTitle": "有机化学",
    "category": "学院专业课",
    "path": "courses/organic-chemistry/",
    "keywords": "有机化学 有机化学 organic-chemistry 学院专业课 【115】化工学院、【119】文化遗产学院 结构与立体化学 烷烃与卤代烃 烯烃与炔烃 芳香烃 含氧化合物 含氮化合物与反应机理 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 4 碱滴定法3.pdf 杂环化合物.pdf 第10章 羧酸及其衍生物.pdf 第12章 含氮化合物.pdf 第一章 绪论.pdf 第三章 不饱和烃-1烯烃.pdf 第三章 不饱和烃-2炔烃.pdf 第三章 不饱和烃-3二烯烃.pdf 第三章 滴定分析.pdf 第九章 分光光度法.pdf 第九章 分子发光分析法-荧光与磷光.pdf 第九章 醛、酮、醌.pdf 第二章 误差与分析数据处理 1.pdf 第二章 饱和烃(烷烃).pdf 第五章 旋光异构.pdf 第五章 络合滴定 1012.pdf 第五章 络合滴定1.pdf 第五章 络合滴定2.pdf 第八章 电位分析法.pdf 第八章 醇、酚、醚.pdf",
    "summary": "53 份 NWU.icu 原资料 · 【115】化工学院、【119】文化遗产学院",
    "plan": "知识框架 · 53 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "53 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CPP",
    "title": "C++",
    "shortTitle": "C++",
    "category": "学院专业课",
    "path": "courses/cpp/",
    "keywords": "C++ C++ cpp 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 C++期末复习资料.docx c++期末总复习-精华篇.docx C++作业重点.docx 2019-2020 面向对象程序设计C++期末试卷-龚晓庆-计算机科学.pdf 面向对象与C++2015春期中考试（A）.pdf 11-13.pdf 第10章 虚函数与多态性.pdf 第6讲 第6章 类和对象.pdf 第7讲 类.pdf 第8章 运算符的重载.pdf 第9章 包含与继承.pdf 第1讲 第2章 C++语言概览1.ppt 第2讲 第1章 面向对象基础.ppt 第3讲 第3章 C++语言基础.ppt 第4讲 第4章 复合类型.ppt 第5讲 第5章 函数.ppt 2019C++期末试卷.zip C++通信工程实验报告.zip c++2015上机实验合集.zip c++面向对象程序设计（龚晓庆版）课后编程题答案.zip",
    "summary": "20 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 20 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "20 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ERP",
    "title": "ERP",
    "shortTitle": "ERP",
    "category": "学院专业课",
    "path": "courses/erp/",
    "keywords": "ERP ERP erp 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 ERP.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "FPGA",
    "title": "FPGA",
    "shortTitle": "FPGA",
    "category": "学院专业课",
    "path": "courses/fpga/",
    "keywords": "FPGA FPGA fpga 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 FPGA实验代码-2019级-通信工程-仅供参考.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "IT PROJECT MANAGEMENT",
    "title": "IT项目管理",
    "shortTitle": "IT项目管理",
    "category": "学院专业课",
    "path": "courses/it-project-management/",
    "keywords": "IT项目管理 IT项目管理 it-project-management 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 IT项目管理知识总结.pdf 2013-2015IT项目管理考题.docx 2019IT项目管理期末试卷.zip IT项目管理.7z IT项目管理.zip",
    "summary": "5 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "JAVA",
    "title": "Java",
    "shortTitle": "Java",
    "category": "学院专业课",
    "path": "courses/java/",
    "keywords": "Java Java java 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018Java期末试卷.zip 2018Java作业1计算器.zip 2018Java作业2电话本.zip 2018Java作业324点.zip 2018Java作业4字谜游戏.zip 2018Java作业5ATM.zip java2017上机实验合集.zip",
    "summary": "7 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "UML",
    "title": "UML",
    "shortTitle": "UML",
    "category": "学院专业课",
    "path": "courses/uml/",
    "keywords": "UML UML uml 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 UML课件.7z UML.zip",
    "summary": "2 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "UNIX",
    "title": "Unix",
    "shortTitle": "Unix",
    "category": "学院专业课",
    "path": "courses/unix/",
    "keywords": "Unix Unix unix 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018Unix期末试卷.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "VB",
    "title": "VB",
    "shortTitle": "VB",
    "category": "学院专业课",
    "path": "courses/vb/",
    "keywords": "VB VB vb 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 Visual Basic 程序设计基础.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "WEB DEVELOPMENT",
    "title": "Web",
    "shortTitle": "Web",
    "category": "学院专业课",
    "path": "courses/web-development/",
    "keywords": "Web Web web-development 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 web何路考题.rar",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CSHARP",
    "title": "c#(c sharp)",
    "shortTitle": "c#(c sharp)",
    "category": "学院专业课",
    "path": "courses/csharp/",
    "keywords": "c#(c sharp) c#(c sharp) csharp 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 C# 15-16期末试卷.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ARTIFICIAL INTELLIGENCE",
    "title": "人工智能",
    "shortTitle": "人工智能",
    "category": "学院专业课",
    "path": "courses/artificial-intelligence/",
    "keywords": "人工智能 人工智能 artificial-intelligence 学院专业课 【117】信息科学技术学院(软件学院) 问题求解与搜索 知识表示 不确定性推理 机器学习 神经网络 智能体 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018人工智能期末复习合集.zip 2019人工智能期末试卷.zip 人工智能.zip 人工智能BFS上机实验.rar",
    "summary": "4 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HUMAN COMPUTER INTERACTION",
    "title": "人机交互",
    "shortTitle": "人机交互",
    "category": "学院专业课",
    "path": "courses/human-computer-interaction/",
    "keywords": "人机交互 人机交互 human-computer-interaction 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2016人机交互期末试卷.pdf 交互设计：超越人机交互_11123904.pdf 人机交互知识总结.pdf 2019人机交互期末试卷.zip",
    "summary": "4 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "CROWDS AND NETWORKS",
    "title": "人群与网络",
    "shortTitle": "人群与网络",
    "category": "学院专业课",
    "path": "courses/crowds-and-networks/",
    "keywords": "人群与网络 人群与网络 crowds-and-networks 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 计科-《人群与网络》总复习.pptx 2018人群与网络期末考试要点（某学姐回忆）.docx 2019人群与网络期末试卷.zip",
    "summary": "3 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "LOW FREQUENCY ANALOG CIRCUITS",
    "title": "低频模拟电路",
    "shortTitle": "低频模拟电路",
    "category": "学院专业课",
    "path": "courses/low-frequency-analog-circuits/",
    "keywords": "低频模拟电路 低频模拟电路 low-frequency-analog-circuits 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2020低频模拟电路期中试题.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTER ARCHITECTURE",
    "title": "体系结构",
    "shortTitle": "体系结构",
    "category": "学院专业课",
    "path": "courses/computer-architecture/",
    "keywords": "体系结构 体系结构 computer-architecture 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018体系结构期末试卷.zip 体系结构2017上机实验合集.zip",
    "summary": "2 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "SIGNALS AND SYSTEMS",
    "title": "信号与系统",
    "shortTitle": "信号与系统",
    "category": "学院专业课",
    "path": "courses/signals-and-systems/",
    "keywords": "信号与系统 信号与系统 signals-and-systems 学院专业课 【117】信息科学技术学院(软件学院) 信号分类与运算 LTI 系统与卷积 傅里叶级数 傅里叶变换 拉普拉斯变换 Z 变换 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 信号与系统复习提纲.doc 信号与系统期末试题集合1.0.pdf 2007-2008年-信号与系统-期末考试-高宝建-A卷.pdf 2007-2008年-信号与系统-期末考试-高宝建-B卷.pdf 2016-2017年-信号与系统-期末考试-易黄建-A卷.pdf 2017-2018年-信号与系统-期末考试-高宝建.pdf 2018-2019年-信号与系统-期末考试-赵凤军.pdf 2020-2021-信号与系统-通信工程.pdf 2018-2019-信号与系统期末试卷.zip 信号与系统实验报告.zip 信号与系统课后习题答案.zip",
    "summary": "11 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 11 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "11 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "INFORMATION THEORY",
    "title": "信息论",
    "shortTitle": "信息论",
    "category": "学院专业课",
    "path": "courses/information-theory/",
    "keywords": "信息论 信息论 information-theory 学院专业课 【117】信息科学技术学院(软件学院) 信息量与熵 联合熵与条件熵 互信息 信源编码 信道容量 信道编码 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 《信息论》复习资料.doc 2017-2018信息论期末试卷（电工） (1).pdf 2017-2018信息论期末试卷（电工）.pdf 信息论试卷.pdf 2019级信息论实验报告（仅供参考）实验1.docx 2019级信息论实验报告（仅供参考）实验2.docx 2019级信息论实验报告（仅供参考）实验3.docx 2019级信息论实验报告（仅供参考）实验4.docx 2019级信息论实验报告（仅供参考）实验5.docx 2019级信息论实验报告（仅供参考）实验6.docx 2019级信息论实验报告（仅供参考）实验7.docx 2019级信息论实验报告（仅供参考）实验8.docx 2019级信息论实验报告（仅供参考）实验9.docx",
    "summary": "13 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 13 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "13 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MICROCONTROLLERS",
    "title": "单片机",
    "shortTitle": "单片机",
    "category": "学院专业课",
    "path": "courses/microcontrollers/",
    "keywords": "单片机 单片机 microcontrollers 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 《单片机技术》期末考试试题(B卷).pdf (完整版)单片机试卷及答案.pdf 11908857_单片机基础  （第三版）_p261.pdf 单片机考试试题(带答案).docx (完整版)单片机期末考试试卷以及参考答案汇总.doc 单片机基础李广弟-课后题与答案-史上最全最准.pdf 期末试卷(单片机 A卷)(附答案).doc C51.zip 单片机实验（内含15个）.zip",
    "summary": "9 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 9 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "9 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTER GRAPHICS",
    "title": "图形学",
    "shortTitle": "图形学",
    "category": "学院专业课",
    "path": "courses/computer-graphics/",
    "keywords": "图形学 图形学 computer-graphics 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 图形学-计科课件.zip 2012及2013图形学期末试卷.zip 2018图形学期末试卷.zip",
    "summary": "3 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MULTIMEDIA TECHNOLOGY",
    "title": "多媒体技术",
    "shortTitle": "多媒体技术",
    "category": "学院专业课",
    "path": "courses/multimedia-technology/",
    "keywords": "多媒体技术 多媒体技术 multimedia-technology 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018多媒体期末复习合集.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "EMBEDDED SYSTEMS",
    "title": "嵌入式",
    "shortTitle": "嵌入式",
    "category": "学院专业课",
    "path": "courses/embedded-systems/",
    "keywords": "嵌入式 嵌入式 embedded-systems 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 大三下嵌入式实验报告合集.docx 大三下嵌入式实验报告合集_2.docx 2018嵌入式系统期末复习合集.zip 2019嵌入式期末试卷.zip",
    "summary": "4 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "OPERATING SYSTEMS",
    "title": "操作系统",
    "shortTitle": "操作系统",
    "category": "学院专业课",
    "path": "courses/operating-systems/",
    "keywords": "操作系统 操作系统 operating-systems 学院专业课 【117】信息科学技术学院(软件学院) 操作系统引论 进程与线程 同步与互斥 调度与死锁 存储管理 文件与设备管理 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 操作系统期末复习资料(知识点汇总).pdf 操作系统习题答案.pdf 操作系统老师提供的原题及参考答案.doc 17春计科操作系统期末.jpg 操作系统2010期末考试卷.zip 操作系统2016上机实验合集.zip",
    "summary": "6 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编提纲 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "DIGITAL IMAGE PROCESSING",
    "title": "数字图像处理",
    "shortTitle": "数字图像处理",
    "category": "学院专业课",
    "path": "courses/digital-image-processing/",
    "keywords": "数字图像处理 数字图像处理 digital-image-processing 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018图像处理期末复习合集.zip 2012图像处理期末试卷.zip 2019图像处理期末试卷.zip",
    "summary": "3 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 3 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "3 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "DIGITAL CIRCUITS",
    "title": "数字电路(数电)",
    "shortTitle": "数字电路(数电)",
    "category": "学院专业课",
    "path": "courses/digital-circuits/",
    "keywords": "数字电路(数电) 数字电路(数电) digital-circuits 学院专业课 【117】信息科学技术学院(软件学院) 数制与编码 逻辑代数 门电路 组合逻辑电路 触发器 时序逻辑电路 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 数字电路期末总复习知识点归纳详细.doc 12.13.14年数字逻辑试卷.pdf 2021年数电期中考试题.pdf 试卷16-17.pdf 14 数字电子技术【蜂考速成课】.pdf 2020本科数字电路数电1a.pdf 2020本科数字电路数电a.pdf 数字电子技术基础（第5版）习题解答_11778090.pdf 数字电路试题及答案.docx 数字电子技术基础 第五版 课后答案 阎石.pdf 数字电子技术基础_高等教育出版社第五版_课后答案及辅导阎石.pdf 数电2018实验一.docx 数电2018实验三.docx 数电2018实验二.docx 数电2018实验五.docx 数电2018实验四.docx 数电复习资料.rar IMG20170605181945.jpg IMG20170605182009.jpg IMG20170605182019.jpg",
    "summary": "25 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 25 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "25 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "DIGITAL LOGIC",
    "title": "数字逻辑原理与应用",
    "shortTitle": "数字逻辑原理与应用",
    "category": "学院专业课",
    "path": "courses/digital-logic/",
    "keywords": "数字逻辑原理与应用 数字逻辑原理与应用 digital-logic 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 带书签-数字逻辑原理与应用_12217422.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "DATABASE SYSTEMS",
    "title": "数据库系统概论",
    "shortTitle": "数据库系统概论",
    "category": "学院专业课",
    "path": "courses/database-systems/",
    "keywords": "数据库系统概论 数据库系统概论 database-systems 学院专业课 【117】信息科学技术学院(软件学院) 数据模型与三级模式 关系模型与关系代数 SQL 查询与更新 规范化 事务与并发控制 数据库设计 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 数据库原理复习资料整理.doc 《数据库系统概论》复习资料2019最新版.pdf 《数据库系统概论》复习资料.doc 数据库2018教学课堂笔记.doc T-SQL基础.pdf 数据库的填空选择题.docx 数据库100题.doc 数据库2018规范化设计.doc 数据库70题.doc 数据库存储过程.doc 数据库触发器实现日志.txt 2018数据库系统概论期末试卷.zip 数据库2014-2015期末考试卷.zip",
    "summary": "13 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编提纲 · 13 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "13 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "DATA STRUCTURES",
    "title": "数据结构",
    "shortTitle": "数据结构",
    "category": "学院专业课",
    "path": "courses/data-structures/",
    "keywords": "数据结构 数据结构 data-structures 学院专业课 【117】信息科学技术学院(软件学院) 线性表 栈与队列 串与数组 树与二叉树 图 查找 排序与复杂度 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 [数据结构(C语言版)].严蔚敏_吴伟民.扫描版_有目录.pdf 数据结构2015上机实验合集.zip 数据结构2017第一次上机作业（约瑟夫环）.zip 数据结构2017第一次上机作业（约瑟夫环）_2.zip 数据结构2017第二三次上机作业（停车）.zip 数据结构2017第五次上机作业（图遍历）.zip 数据结构2017第六次上机作业（哈希表）.zip 数据结构2017第四次上机作业（二叉树）.zip 数据结构进阶.zip",
    "summary": "9 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 9 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "9 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ANALOG ELECTRONICS",
    "title": "模拟电子电路",
    "shortTitle": "模拟电子电路",
    "category": "学院专业课",
    "path": "courses/analog-electronics/",
    "keywords": "模拟电子电路 模拟电子电路 analog-electronics 学院专业课 【117】信息科学技术学院(软件学院) 理想运放与虚短虚断 PN 结与二极管 三极管与静态工作点 场效应管 负反馈 振荡、滤波与电源 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 模电总结复习资料-模拟电子技术基础.pdf 模电总结复习资料-模拟电子技术基础.docx 模电总结复习资料.docx 模电期末试卷2016-2017打印(1).pdf 模电试题(1).pdf 常见错误.pdf 模拟电子技术基础  （第4版).pdf 模拟电子技术基础(第四版)习题解答.pdf 模拟电子电路学习要点汇编.docx 实验一 单极共射放大电路2(仅供参考).docx 实验一 单极共射放大电路（1）（仅供参考）.docx 实验七文本比例求和运算及微积分电路（仅供参考）.docx 实验三射极跟随器（仅供参考）.docx 实验五负反馈放大电路（仅供参考）.docx 实验八有源滤波器（仅供参考）.docx 实验六差动放大实验报告（仅供参考）.docx 实验十电压比较器及波形发生电路（仅供参考）.docx 实验四 两级放大电路(仅供参考).docx 2016-2017年度模电期末（A卷）答案--姜博 (1) (1).doc 2016-2017年度模电期末（A卷）答案--姜博 (1).doc",
    "summary": "35 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编提纲 · 35 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "35 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "COMPILER PRINCIPLES",
    "title": "编译原理",
    "shortTitle": "编译原理",
    "category": "学院专业课",
    "path": "courses/compiler-principles/",
    "keywords": "编译原理 编译原理 compiler-principles 学院专业课 【117】信息科学技术学院(软件学院) 词法分析 语法分析 语义分析 中间代码 运行时环境 代码优化与生成 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 最全的编译原理知识点--完美总结.pdf 编译原理-引论.pptx 19秋计科编译原理期中.jpg 2019编译技术期末试卷.zip 19秋计科编译原理期末.zip 编译原理课后习题.rar",
    "summary": "6 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTER ORGANIZATION",
    "title": "计算机组成原理",
    "shortTitle": "计算机组成原理",
    "category": "学院专业课",
    "path": "courses/computer-organization/",
    "keywords": "计算机组成原理 计算机组成原理 computer-organization 学院专业课 【117】信息科学技术学院(软件学院) 数据表示与运算 指令系统 CPU 与数据通路 存储层次 总线 输入输出与中断 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 计算机组成原理复习要点(复习必过)_2.docx 计算机组成原理经典复习题集锦(附答案).doc 计算机组成原理2014期末试卷A.pdf 计算机组成原理2014期末试卷B.pdf 李伯成《微型计算机原理及应用》课后习题答案.pdf 计算机组成原理课后题答案.pdf 计算机组成原理白中英版第五版课后答案.ppt 2018计算机组成期末考试卷.zip 计算机组成原理全套资料.rar",
    "summary": "9 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 9 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "9 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMPUTER NETWORKS",
    "title": "计算机网络",
    "shortTitle": "计算机网络",
    "category": "学院专业课",
    "path": "courses/computer-networks/",
    "keywords": "计算机网络 计算机网络 computer-networks 学院专业课 【117】信息科学技术学院(软件学院) 网络体系结构 物理层与数据链路层 IP 与路由 TCP 与 UDP 应用层协议 网络安全 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 计算机网络 重点复习资料.doc 计网复习重点.ppt 复习重点.ppt 计算机网络 往年复习重点.jpg 计算机网络 往年期末试题回忆.docx 计网补考2016级.pdf ASCII码表.doc 补充-802-11 MAC基础.doc 补充-信道带宽.doc 2019级-计算机网络实验实验报告（讲义）.zip 期中考试大作业.ppt 第1章：计算机网络概论.ppt 第2章：网络体系结构与网络协议.ppt 第3章：物理层.ppt 第4章：数据链路层.ppt 第5章：介质访问控制子层.ppt 第6章：网络层.ppt 第7章：传输层.ppt 第8章：应用层.ppt 第9章：网络安全.ppt",
    "summary": "56 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 56 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "56 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "SOFTWARE ENGINEERING",
    "title": "软件工程",
    "shortTitle": "软件工程",
    "category": "学院专业课",
    "path": "courses/software-engineering/",
    "keywords": "软件工程 软件工程 software-engineering 学院专业课 【117】信息科学技术学院(软件学院) 软件过程 需求分析 系统设计 UML 与建模 测试与质量 维护与项目管理 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 软件工程期末复习要点归纳总结.docx 2014-2015学年第二学期软件工程A卷.docx 2018软件工程期末试卷.zip 19秋计科软工期末.zip 软件工程2016-2017(英文).zip",
    "summary": "5 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 5 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "5 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "SOFTWARE TESTING",
    "title": "软件测试",
    "shortTitle": "软件测试",
    "category": "学院专业课",
    "path": "courses/software-testing/",
    "keywords": "软件测试 软件测试 software-testing 学院专业课 【117】信息科学技术学院(软件学院) 测试基础 黑盒测试 白盒测试 单元与集成测试 系统与验收测试 自动化与质量度量 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 软件测试课件.7z 软件测试.zip",
    "summary": "2 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMMUNICATION PRINCIPLES",
    "title": "通信原理",
    "shortTitle": "通信原理",
    "category": "学院专业课",
    "path": "courses/communication-principles/",
    "keywords": "通信原理 通信原理 communication-principles 学院专业课 【117】信息科学技术学院(软件学院) 信号与频谱 模拟调制 数字基带传输 数字调制 抽样与量化 信道与噪声 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 现代通信原理复习资料整合.doc 2022年通信原理重点（语音转文字）.docx 2017-2018通信原理试卷（修订版）-通信工程.pdf 通信原理17-18试卷.pdf 通信原理试卷.pdf 通信原理试卷（信息未知）.pdf 2018-2019通信原理（扫描增强版）.pdf 2019级-通信原理实验报告-通信工程-仅供参考.pdf 2020-2021期末 现代通信原理-许萍，曹正文.pdf 2020-2021期末通信原理-许萍，曹正文-通信工程.pdf 通信原理.pdf 通信原理2022-2023.pdf 无线通信原理实验.zip",
    "summary": "13 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "知识框架 · 13 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "13 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMMUNICATION MATHEMATICS",
    "title": "通信数学",
    "shortTitle": "通信数学",
    "category": "学院专业课",
    "path": "courses/communication-mathematics/",
    "keywords": "通信数学 通信数学 communication-mathematics 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 中外电子与通信数学期末试卷.jpg",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "COMMUNICATION CIRCUITS SYSTEMS",
    "title": "通信电路与系统",
    "shortTitle": "通信电路与系统",
    "category": "学院专业课",
    "path": "courses/communication-circuits-systems/",
    "keywords": "通信电路与系统 通信电路与系统 communication-circuits-systems 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 【通信电路与系统】期末复习提纲-2016.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PROJECT MANAGEMENT",
    "title": "项目管理",
    "shortTitle": "项目管理",
    "category": "学院专业课",
    "path": "courses/project-management/",
    "keywords": "项目管理 项目管理 project-management 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018项目管理期末复习合集.zip 项目管理期末考试复习资料卷子.zip",
    "summary": "2 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ADVANCED OPERATING SYSTEMS",
    "title": "高级操作系统",
    "shortTitle": "高级操作系统",
    "category": "学院专业课",
    "path": "courses/advanced-operating-systems/",
    "keywords": "高级操作系统 高级操作系统 advanced-operating-systems 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 高级操作系统.zip",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "精编课程 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ADVANCED NETWORK MANAGEMENT",
    "title": "高级网络管理",
    "shortTitle": "高级网络管理",
    "category": "学院专业课",
    "path": "courses/advanced-network-management/",
    "keywords": "高级网络管理 高级网络管理 advanced-network-management 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 高级网络管理复习资料.7z",
    "summary": "1 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HIGH FREQUENCY CIRCUITS",
    "title": "高频电子线路",
    "shortTitle": "高频电子线路",
    "category": "学院专业课",
    "path": "courses/high-frequency-circuits/",
    "keywords": "高频电子线路 高频电子线路 high-frequency-circuits 学院专业课 【117】信息科学技术学院(软件学院) NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 高频电路复习资料+试卷.pdf 高频电子线路(知识点整理).doc 2019级高频电路实验报告-通信工程-仅供参考.pdf 高频电路.pdf 通信电路(第三版)沈伟慈-主编-课后习题答案.pdf 通信电路(第三版)沈伟慈-主编-课后习题答案.doc 高频课件.rar",
    "summary": "7 份 NWU.icu 原资料 · 【117】信息科学技术学院(软件学院)",
    "plan": "资料导读 · 7 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "7 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "IMMOVABLE HERITAGE CONSERVATION",
    "title": "不可移动文物保护",
    "shortTitle": "不可移动文物保护",
    "category": "学院专业课",
    "path": "courses/immovable-heritage-conservation/",
    "keywords": "不可移动文物保护 不可移动文物保护 immovable-heritage-conservation 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 中国传统建筑构造 (李合群主编, zhu bian Li Hequn, 主编李合群, 李合群, 李合群主编 etc.) (Z-Library).pdf 中国古代建筑历史图说 (侯幼彬,李婉贞) (Z-Library).pdf 中国古代建筑史 (刘敦桢) (Z-Library).pdf 中国石窟岩体病害治理技术 (李文军，王逢睿著, 李文军, 王逢睿编著, 李文军, 王逢睿) (Z-Library).pdf 古建筑木结构与木质文物保护 (陈允适主编, Chen Yunshi zhu bian, 陈允适主编, 陈允适) (Z-Library).pdf 土遗址保护初论 (孙满利，王旭东，李最雄著, 孙满利, author) (Z-Library).pdf 20不可.jpg 21不可.jpg 25不可.jpeg",
    "summary": "9 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 9 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "9 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HERITAGE ENVIRONMENT",
    "title": "文物保存环境概论",
    "shortTitle": "文物保存环境概论",
    "category": "学院专业课",
    "path": "courses/heritage-environment/",
    "keywords": "文物保存环境概论 文物保存环境概论 heritage-environment 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 文物保存环境基础_--_杨璐，黄建华著_--_2015_--_北京：科学出版社_1721317482261_0.pdf 24环境.jpeg",
    "summary": "2 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HERITAGE CONSERVATION LAB",
    "title": "文物保护技术实验",
    "shortTitle": "文物保护技术实验",
    "category": "学院专业课",
    "path": "courses/heritage-conservation-lab/",
    "keywords": "文物保护技术实验 文物保护技术实验 heritage-conservation-lab 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 文物保护技术实验.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HERITAGE MATERIALS",
    "title": "文物保护材料学",
    "shortTitle": "文物保护材料学",
    "category": "学院专业课",
    "path": "courses/heritage-materials/",
    "keywords": "文物保护材料学 文物保护材料学 heritage-materials 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 1_文物保护材料学4-9章ppt(1).pdf 24期末.md",
    "summary": "2 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HERITAGE CHEMISTRY",
    "title": "文遗化学",
    "shortTitle": "文遗化学",
    "category": "学院专业课",
    "path": "courses/heritage-chemistry/",
    "keywords": "文遗化学 文遗化学 heritage-chemistry 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2022分析化学期末复习.doc 2021-2022文遗普通化学考试卷B(2)(1).docx",
    "summary": "2 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ORGANIC HERITAGE CONSERVATION",
    "title": "有机质文物保护",
    "shortTitle": "有机质文物保护",
    "category": "学院专业课",
    "path": "courses/organic-heritage-conservation/",
    "keywords": "有机质文物保护 有机质文物保护 organic-heritage-conservation 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2023-2024安莱期末.docx 25有机质.jpeg",
    "summary": "2 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "HERITAGE DISEASE MAPPING",
    "title": "病害图",
    "shortTitle": "病害图",
    "category": "学院专业课",
    "path": "courses/heritage-disease-mapping/",
    "keywords": "病害图 病害图 heritage-disease-mapping 学院专业课 【119】文化遗产学院 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 纸质文物常见病害及病害图绘制.pdf",
    "summary": "1 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ARCHAEOLOGY",
    "title": "考古学通论",
    "shortTitle": "考古学通论",
    "category": "学院专业课",
    "path": "courses/archaeology/",
    "keywords": "考古学通论 考古学通论 archaeology 学院专业课 【119】文化遗产学院 考古学基本范畴 田野调查与勘探 考古发掘 地层学与类型学 年代测定 资料整理与报告 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 考古学概论笔记.pdf 考古学概论笔记.pdf 考古学概论考试备忘录.doc 考古学概论考试备忘录.doc 24考概.jpeg 24考通.jpeg",
    "summary": "6 份 NWU.icu 原资料 · 【119】文化遗产学院",
    "plan": "知识框架 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MODERN CHINESE HISTORY",
    "title": "中国近现代史纲要",
    "shortTitle": "中国近现代史纲要",
    "category": "思想政治与军事理论",
    "path": "courses/modern-chinese-history/",
    "keywords": "中国近现代史纲要 中国近现代史纲要 modern-chinese-history 思想政治与军事理论 思想政治与军事理论 近代中国社会与抗争 早期现代化探索 辛亥革命 新民主主义革命 社会主义革命与建设 改革开放与新时代 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 名词解释.docx 课后题.docx",
    "summary": "2 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "知识框架 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MILITARY THEORY",
    "title": "军事理论",
    "shortTitle": "军事理论",
    "category": "思想政治与军事理论",
    "path": "courses/military-theory/",
    "keywords": "军事理论 军事理论 military-theory 思想政治与军事理论 思想政治与军事理论 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 军理复习提纲.pdf 军理重点整理.docx 军理知识点八页精简版(2021)(1).pdf 期末重点_站长自己总结.docx 军事理论考试重点(问答形式_有题有答案~).doc 军理资料整理.doc 军事理论课期末试卷汇编.docx 军事理论题库PDF汇总(自动保存)(自动保存)(自动保存)(自动保存).pdf 军事理论题库PDF汇总.pdf 军理试题(2).doc 军理试题.doc 军理试题及答案.docx 军理.doc 军理考题.doc 军理课资料(2).doc 军理课资料.doc 军理答案.doc",
    "summary": "17 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "资料导读 · 17 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "17 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MORAL CULTIVATION",
    "title": "思想道德与法治",
    "shortTitle": "思想道德与法治",
    "category": "思想政治与军事理论",
    "path": "courses/moral-cultivation/",
    "keywords": "思想道德与法治 思想道德与法治 moral-cultivation 思想政治与军事理论 思想政治与军事理论 人生观与理想信念 中国精神 社会主义核心价值观 道德修养 法治素养 权利义务与法律实践 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 大学思修复习资料大全(知识点-课后题-案例分析...).doc 西北大学思修期末复习资料.doc 思修重点.doc 2015思修试题.doc 思修试题.doc 思修试题及答案.doc 思修历年题目.doc 思修18版复习资料.zip 思修曹建军论文大全.zip 思修课资料.zip",
    "summary": "10 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "知识框架 · 10 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "10 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MAO GAI",
    "title": "毛概",
    "shortTitle": "毛概",
    "category": "思想政治与军事理论",
    "path": "courses/mao-gai/",
    "keywords": "毛概 毛概 mao-gai 思想政治与军事理论 思想政治与军事理论 马克思主义中国化时代化 新民主主义革命理论 社会主义改造理论 社会主义建设道路探索 中国特色社会主义理论体系 理论联系实际 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2023习思想复习笔记资料.pdf 毛概复习题(按照考试试卷题目整理).doc 2018新版毛概重点.pdf 毛泽东思想和中国特色社会主义理论体系试题（2022-2023）-西北大学.pdf 西北大学2011-2015五年毛概试题(仅题目).docx 毛概真题2021.pdf 西北大学2019年6月毛概真题.pdf 毛概教材课本（2018年版）.pdf 2018版毛概课后题答案.pdf 2022毛概题库.docx 西北大学2010-2014毛概真题(详细解答版本).doc 毛概2021年春所用复习资料.zip 名词解释.doc 毛概2018年版课后习题答案及每章小结内容.doc",
    "summary": "14 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "知识框架 · 14 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "14 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "POSTGRADUATE IDEOLOGY",
    "title": "研究生思政课",
    "shortTitle": "研究生思政课",
    "category": "思想政治与军事理论",
    "path": "courses/postgraduate-ideology/",
    "keywords": "研究生思政课 研究生思政课 postgraduate-ideology 思想政治与军事理论 思想政治与军事理论 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 中国马克思主义与当代-2021版.pdf 新时代中国特色社会主义理论与实践-2021版.pdf",
    "summary": "2 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "资料导读 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MARXISM",
    "title": "马克思主义基本原理",
    "shortTitle": "马克思主义基本原理",
    "category": "思想政治与军事理论",
    "path": "courses/marxism/",
    "keywords": "马克思主义基本原理 马克思主义基本原理 marxism 思想政治与军事理论 思想政治与军事理论 哲学基本问题 物质观与唯物辩证法 实践、认识与真理 历史唯物主义 商品、劳动与价值 剩余价值与科学社会主义 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 《马原》期末复习资料考点完整.docx 马原重点知识（老师上课讲的笔记）.docx 马克思主义基本原理 (2023年版).pdf 马原12-16期末考试题.doc 18-19年试卷.jpg 马原上课PPT.zip",
    "summary": "6 份 NWU.icu 原资料 · 思想政治与军事理论",
    "plan": "精编提纲 · 6 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编提纲与 NWU.icu 原资料",
        "info": "6 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ],
    "sprint": "guide.html#sprint"
  },
  {
    "code": "CET",
    "title": "大学英语四六级",
    "shortTitle": "【4】英语四六级",
    "category": "英语等级考试",
    "path": "courses/cet/",
    "keywords": "大学英语四六级 【4】英语四六级 cet 英语等级考试 英语等级考试 词汇与语法 听力 阅读 写作 翻译 真题复盘 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 21、提纲式作文.pdf 重点！2020最新cet4作文模板（开启密码3432）.pdf 2017年大学生英语六级答题卡.pdf 10、现象解释型.pdf 11、议论文之观点列举型.pdf 12、议论文之利弊型.pdf 13、议论文之答题型.pdf 14、议论文之谚语警句型.pdf 15、问题解决型.pdf 16、图表型作文.pdf 17、实用性写作.pdf 18、对比观点型.pdf 19、现象说明型.pdf 1、话题作文.pdf 20、阐述主题型.pdf 2、开头句型.pdf 3、引出不同观点.pdf 4、得出最终结论.pdf 5、提出建议.pdf 6、预示后果.pdf",
    "summary": "289 份 NWU.icu 原资料 · 英语等级考试",
    "plan": "知识框架 · 289 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "289 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "AUTOMATIC CONTROL",
    "title": "自动控制原理",
    "shortTitle": "自控",
    "category": "补充精编",
    "path": "courses/automatic-control/",
    "keywords": "自动控制原理 自控 automatic-control 补充精编 信息科学技术学院（软件学院） NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018-2019年第一学期-自控试卷-祝轩-电工.pdf",
    "summary": "1 份 NWU.icu 原资料 · 信息科学技术学院（软件学院）",
    "plan": "精编课程 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GRADUATION THESIS",
    "title": "毕业论文（设计）",
    "shortTitle": "毕业论文",
    "category": "补充精编",
    "path": "courses/graduation-thesis/",
    "keywords": "毕业论文（设计） 毕业论文 graduation-thesis 补充精编 公共学习资料 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 西北大学本科毕业论文相关要求.pdf 物理学院本科生毕业论文检测处理标准.docx 毕业论文封面.doc 西北大学本科毕业论文相关表格与标准.zip",
    "summary": "4 份 NWU.icu 原资料 · 公共学习资料",
    "plan": "精编课程 · 4 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "4 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MIDDLE EASTERN RELIGIONS",
    "title": "中东宗教",
    "shortTitle": "中东宗教",
    "category": "通识选修课",
    "path": "courses/middle-eastern-religions/",
    "keywords": "中东宗教 中东宗教 middle-eastern-religions 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 [世界十大宗教].黄心川.扫描版(ED2000.COM).PDF 中东：自基督教兴起至二十世纪末（英）伯纳德·路易斯.pdf 谁为伊斯兰讲话？十几亿穆斯大的真实想法  （美）约翰·L·埃斯波西托等着.pdf 近东与中东的文明[法]雷奈·格鲁塞著.pdf 中东宗教文化第1讲.ppt 中东宗教文化第2讲.ppt 中东宗教文化第3讲.ppt 中东宗教文化第4讲.ppt 中东宗教文化第6讲.ppt 中东宗教文化第7讲.ppt 中东宗教文化第8讲.ppt 中东宗教文化第9讲.ppt 中东宗教文化期末.jpg",
    "summary": "13 份 NWU.icu 原资料 · 通识选修课",
    "plan": "资料导读 · 13 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "13 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "PARTY COURSE",
    "title": "党课",
    "shortTitle": "党课",
    "category": "通识选修课",
    "path": "courses/party-course/",
    "keywords": "党课 党课 party-course 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 党课例题(1).doc",
    "summary": "1 份 NWU.icu 原资料 · 通识选修课",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "FOREIGN LITERATURE",
    "title": "外国文学作品赏析",
    "shortTitle": "外国文学作品赏析",
    "category": "通识选修课",
    "path": "courses/foreign-literature/",
    "keywords": "外国文学作品赏析 外国文学作品赏析 foreign-literature 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 《外国文学作品赏析》复习资料.doc",
    "summary": "1 份 NWU.icu 原资料 · 通识选修课",
    "plan": "精编课程 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "精编课程与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "MATHEMATICAL CULTURE",
    "title": "数学文化",
    "shortTitle": "数学文化",
    "category": "通识选修课",
    "path": "courses/mathematical-culture/",
    "keywords": "数学文化 数学文化 mathematical-culture 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 数学文化2023期末考试真题.docx",
    "summary": "1 份 NWU.icu 原资料 · 通识选修课",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "GENERAL ELECTIVES",
    "title": "智慧树通识课资料",
    "shortTitle": "智慧树通识课资料",
    "category": "通识选修课",
    "path": "courses/general-electives/",
    "keywords": "智慧树通识课资料 智慧树通识课资料 general-electives 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018知到智慧树大学语文章测试满分答案期末.docx",
    "summary": "1 份 NWU.icu 原资料 · 通识选修课",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ELECTROMAGNETIC FIELDS WAVES",
    "title": "电磁场与电磁波",
    "shortTitle": "电磁场与电磁波",
    "category": "通识选修课",
    "path": "courses/electromagnetic-fields-waves/",
    "keywords": "电磁场与电磁波 电磁场与电磁波 electromagnetic-fields-waves 通识选修课 通识选修课 矢量分析 静电场 恒定电场与磁场 时变电磁场 麦克斯韦方程组 电磁波传播 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 2018-2019,2013-2014年电磁场与电磁波期末试卷.pdf 电磁场与电磁波_中国大学MOOC(慕课)问答题集合.pdf",
    "summary": "2 份 NWU.icu 原资料 · 通识选修课",
    "plan": "知识框架 · 2 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "知识框架与 NWU.icu 原资料",
        "info": "2 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  },
  {
    "code": "ENGLISH POETRY",
    "title": "英语诗歌",
    "shortTitle": "英语诗歌",
    "category": "通识选修课",
    "path": "courses/english-poetry/",
    "keywords": "英语诗歌 英语诗歌 english-poetry 通识选修课 通识选修课 NWU.icu 复习资料 讲义 课件 试卷 自测 30分钟冲刺 英语诗歌复习提纲.docx",
    "summary": "1 份 NWU.icu 原资料 · 通识选修课",
    "plan": "资料导读 · 1 份资料 · 本机保存自测进度",
    "overview": "guide.html",
    "books": [
      {
        "file": "guide.html",
        "label": "资料导读与 NWU.icu 原资料",
        "info": "1 份资料 · 30 分钟启动"
      },
      {
        "file": "practice.html",
        "label": "主动回忆自测",
        "info": "按掌握程度自评 · 进度仅保存本机"
      }
    ],
    "shortcuts": [
      [
        "复习框架",
        "guide.html#framework"
      ],
      [
        "30 分钟冲刺",
        "guide.html#sprint"
      ],
      [
        "NWU.icu 资料书架",
        "guide.html#resources"
      ],
      [
        "自测清单",
        "practice.html"
      ]
    ]
  }
];
