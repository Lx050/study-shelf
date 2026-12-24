# 复习书架 · Study Shelf

按学科归档的课程复习资料。每门课有独立目录，讲义与练习可单独下载。

[在线书架](https://lx050.github.io/study-shelf/) · [数字信号处理讲义](https://lx050.github.io/study-shelf/courses/dsp/guide.html) · [闭卷练习与答案](https://lx050.github.io/study-shelf/courses/dsp/practice.html)

在线版通过 GitHub Pages 发布，使用默认分支的根目录。若站点尚未启用，可以先下载到本地。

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

[课程首页](https://maniforld.com/study-shelf/courses/xigai/) · [大题专项](courses/xigai/guide.html#test/hot) · [易混概念](courses/xigai/guide.html#compare)

导论和资料所列的 15 章共 16 个单元。讲义、76 张考点卡和 102 道配套模拟题均在 `courses/xigai/guide.html` 中。可在课程页底部下载离线版。进度、错题、收藏保存在当前浏览器，离线文件和在线页面各自记录。

## 现代传感器原理及应用

[课程首页](https://maniforld.com/study-shelf/courses/sensors/) · [公式速查](courses/sensors/guide.html#formulas) · [课件原页](courses/sensors/guide.html#docs)

全书共 8 章，另设电路入门。讲义包含 50 个考点、9 个交互演示、23 条公式和 69 道题。练习区标注了课件原题和自编题，进度与错题保存在当前浏览器中。解压整套资料后可离线阅读全部 582 张课件原页图。

## 新增一门课

1. 在 `courses/` 下创建独立目录，例如 `courses/linear-algebra/`。文件名优先使用稳定的英文短名，讲义用 `guide.html`，练习用 `practice.html`。若只有一本，只登记已有文件。
2. 在 [catalog.js](catalog.js) 追加一条课程信息。可选的 `shortcuts` 用于链接到讲义或练习中已有的章节 ID。首页会自动更新课程数量、搜索结果和入口。
3. 在上方课程表增加一行，检查桌面和手机上的链接、图片及公式。确认具备分享权限后再公开含第三方材料的页面。

静态页面无需构建或安装依赖。保留各课程原有的相对路径，不提交原始课件、整本教材或个人笔记草稿。资料用于个人学习，原题和图表的出处见各册。
