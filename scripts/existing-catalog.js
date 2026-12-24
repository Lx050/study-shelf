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
  }
];
