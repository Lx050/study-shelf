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
  }
];
