// 每门课一个对象。path 是相对于首页的目录，文件路径相对于该目录。
// 标题、分类、关键词、资料名和快捷入口均可搜索。shortcuts 可以省略。
window.studyShelf = [
  {
    code: "DSP",
    title: "数字信号处理",
    category: "电子信息",
    path: "courses/dsp/",
    keywords: "Digital Signal Processing 信号 系统 采样 周期 线性 卷积 DTFT DFT FFT Z变换 蝶形图 IIR FIR 数字滤波器 窗函数 差分方程 收敛域",
    summary: "零基础可从序列与采样开始。每学两节讲义，做对应的两组练习，最后用限时卷查漏补缺。",
    plan: "6 小时冲刺 · 10 小时加练",
    books: [
      {file:"guide.html", label:"零基础讲义", info:"8 个单元 · 21 张背诵卡"},
      {file:"practice.html", label:"闭卷练习与答案", info:"43 道原题 · 32 道自测"}
    ],
    shortcuts: [
      ["公式速查","guide.html#sheet"],
      ["背诵卡","guide.html#memory"],
      ["原题索引","practice.html#bank"],
      ["蝶形图","practice.html#quickfft"],
      ["25 分钟模拟卷","practice.html#mock"]
    ]
  }
];
