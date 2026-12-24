# 复习书架 · Study Shelf

按学科归档的课程复习资料。每门课有独立目录，讲义与练习可单独打开。

[在线书架](https://maniforld.com/study-shelf/) · [全站资料来源](https://maniforld.com/study-shelf/library-sources.html) · [数字信号处理讲义](https://maniforld.com/study-shelf/courses/dsp/guide.html) · [闭卷练习与答案](https://maniforld.com/study-shelf/courses/dsp/practice.html)

在线版通过 GitHub Pages 发布，使用默认分支的根目录。

## 全学科资料库

当前共 **155 门学科**：原有 3 门精编课程、NWU.icu 课程目录中的 150 门课程，以及 2 门补充精编课程。本轮完成 **26 门正文精编**（24 门目录课程 + 2 门补充课程），其余目录课程保留知识框架或资料导读；合计整理 **1,453 个 NWU.icu 原资料入口**，覆盖思想政治、公共基础、英语四六级、经管、地质、物理、生科、数学、化工、信息、文遗和通识选修。

- `guide.html`：复习框架、30 分钟启动路径、原资料书架与开放教材补充。
- `practice.html`：主动回忆和原资料练习提示；勾选进度只保存在当前浏览器。
- `library-sources.html`：正文提取记录、外部来源、覆盖范围和整理边界。
- `catalog.js`：首页实际目录，保留原三门课的封面、讲义和快捷入口。

原文件不重复搬运进仓库。资料导读不等于官方考试范围；课程版本、教材和考核要求以任课教师当学期通知为准。

### 精编验收范围

26 门新增精编课程合计 260 个模块、1,474 个核心要点、1,175 道带答案解析的题，覆盖 208 份已下载并处理的资料。每门课程均配置 30 分钟、6 小时和 10 小时复习路线；原文件大小、SHA-256 和提取文本通过 `data/material-verification.json` 所记录的统一核验。停止扩编的未完整课程只保留已有下载台账，不标为精编完成。

```bash
python scripts/validate_library.py
python scripts/verify_materials.py --study-only
# 单课程复核：python scripts/validate_study.py --slug organizational-behavior
```

## 课程

| 学科 | 讲义 | 练习 | 路线 |
| --- | --- | --- | --- |
| [数字信号处理](courses/dsp/) | [A · 零基础讲义](courses/dsp/guide.html?raw=1) | [B · 闭卷练习与答案](courses/dsp/practice.html?raw=1) | 6 小时 / 10 小时 |
| [习概](courses/xigai/) | [零基础入门](courses/xigai/guide.html#learn) · [完整讲义](courses/xigai/guide.html#guide) | [六类模拟题](courses/xigai/guide.html#exam) | [30 分钟冲刺](courses/xigai/guide.html#rush) |
| [传感器](courses/sensors/) | [零基础入门](courses/sensors/guide.html#read/0) · [完整讲义](courses/sensors/guide.html#study) | [分题型练习](courses/sensors/guide.html#bank) | [30 分钟冲刺](courses/sensors/guide.html#plan/0/0) · 6 小时 / 10 小时 |

**怎样在本地使用**　[下载整套资料](https://github.com/Lx050/study-shelf/archive/refs/heads/main.zip)，解压后用浏览器打开根目录的 `index.html`，即可搜索课程并直达章节。也可以只下载表中需要的 HTML。若 GitHub 显示源代码或文件过大，使用文件页的「Download raw file」。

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

## 更新全学科资料

1. 将最新的 `https://nwu.icu/sitemap.xml?page=1` 保存为 `data/nwu-sitemap.xml`。
2. 在 `scripts/course_config.py` 维护课程网址归并、知识框架、精编提纲和开放来源。
3. 安装生成依赖并重建静态页面：

   ```bash
   python -m pip install -r scripts/requirements.txt
   python scripts/build_library.py
   ```

生成结果与课程数量写入 `data/library-manifest.json`。`scripts/existing-catalog.js` 是原三门课程的目录基线，生成器只追加新课程，不覆盖其讲义、封面或快捷入口。

## 新增一门课

1. 在 `courses/` 下创建独立目录，例如 `courses/linear-algebra/`。文件名优先使用稳定的英文短名，讲义用 `guide.html`，练习用 `practice.html`。若只有一本，只登记已有文件。
2. 在 [catalog.js](catalog.js) 追加一条课程信息。可选的 `shortcuts` 用于链接到讲义或练习中已有的章节 ID。首页会自动更新课程数量、搜索结果和入口。
3. 在上方课程表增加一行，检查桌面和手机上的链接、图片及公式。确认具备分享权限后再公开含第三方材料的页面。

静态页面无需构建或安装依赖。保留各课程原有的相对路径，不提交原始课件、整本教材或个人笔记草稿。资料用于个人学习，原题和图表的出处见各册。
