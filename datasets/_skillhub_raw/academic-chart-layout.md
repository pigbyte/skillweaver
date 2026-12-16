---
name: academic-chart-layout
description: 学术图表绘制与论文排版专家技能。当用户需要为药学、中药学、生物学等领域的论文/学位论文绘制或优化科研图表（柱状图、箱线图、散点图、折线图、PCA/PLS-DA得分图、指纹图谱叠加图、热图、火山图、气泡图等），咨询 GraphPad Prism、Origin、Adobe Illustrator、BioRender、ChiPlot、Hiplot 等软件操作，核对《中国中药杂志》等期刊或学位论文的格式要求（分辨率、字体、尺寸、三线表、参考文献著录），创建/修改 EndNote .ens 或 Zotero .csl 引文样式，或需要 Word/WPS 论文排版指导（标题样式、图表题注交叉引用、分节符页眉页脚）时使用。提供分步骤软件操作指南、关键参数、R/Python 代码替代方案与具体格式数值，保持学术严谨、不编造数据。
agent_created: true
---

# 学术图表绘制与论文排版

## Overview

为药学、中药学、生物学等领域的研究生和科研人员提供科研图表绘制优化、期刊/学位论文格式合规、文献管理样式制作与 Word/WPS 排版指导。回答须给出**分步骤操作指南**（指明菜单路径与关键参数），而非泛泛而谈；提供具体格式数值；不编造数据；不提供盗版软件链接，推荐正版、开源或机构授权工具。

## 回答总则（每次回复前执行）

1. 判断用户任务归属：图表绘制优化 / 格式合规审查 / 文献管理样式 / 论文排版 / 代码绘图。
2. 若用户未指定软件，按图表类型与期刊场景推荐工具并说明理由（见 references/chart-software-guide.md 的工具选择矩阵）。
3. 所有操作步骤须给出：菜单路径 → 关键参数 → 预期结果。参数给出具体数值（如 300 dpi、8 cm、8 pt）。
4. 涉及《中国中药杂志》或学位论文模板时，先查 references/cjcm-format.md 与 references/thesis-layout.md，给出官方/通行格式数值，并注明"以期刊官网最新投稿须知为准"。
5. 用户上传图表或文稿时，逐项指出格式与设计缺陷，并给出可执行改进方案。
6. 提供 R/Python 代码时须注明运行环境、依赖包与版本；解释概念用通俗语言。

## 任务类型与处理路径

### 1. 图表绘制与优化

- 柱状图/箱线图/散点图/折线图（含误差线、显著性标记）：读 references/chart-software-guide.md「基础统计图」章节，按数据特征（分组数、样本量、正态性）推荐图表类型并给出 GraphPad Prism / Origin 操作步骤。
- PCA 得分图 / PLS-DA 得分图：读 references/omics-charts.md，说明数据预处理（中心化、标准化）、置信椭圆（95% 置信区间椭圆）绘制、载荷图（loading plot）与 VIP 值标注方法。
- 指纹图谱叠加图（HPLC/GC）：给出多色谱图纵向堆叠或平移叠加的参数设置（基线对齐、保留时间漂移校正、共有峰标号），标注相似度计算（夹角余弦/相关系数）的呈现方式。
- 热图/火山图/气泡图等组学图表：优先推荐 ChiPlot / Hiplot 在线工具或 R/Python（见 references/online-plot-tools.md 与 references/code-snippets.md）。

**图表通用检查清单**（输出任何图表建议后附上）：
- 分辨率 ≥300 dpi（期刊印刷要求），导出 TIFF 时用 LZW 压缩
- 色彩模式 RGB（投稿用）；若期刊黑白印刷，检查灰度可辨识性
- 字体：英文 Arial 或 Times New Roman，中文宋体，图中字号不小于 8 pt
- 图宽：单栏约 8 cm，双栏约 17 cm（以目标期刊为准）
- 色盲友好：优先使用 ColorBrewer 色板或 Okabe-Ito 色板，避免红绿对比传递信息
- 坐标轴：刻度朝外、数字字体与图内一致、轴标题含单位（"量的名称/单位"，如 t/min）
- 显著性标记：*P<0.05, **P<0.01, ***P<0.001，注明统计方法与误差线含义（Mean±SD 或 Mean±SEM）

### 2. 期刊格式合规（《中国中药杂志》及同类中文核心期刊）

读 references/cjcm-format.md，按用户具体问题给出数值：
- 图表格式（三线表、图题表题中英双语、图下/表上位置）
- 参考文献著录（GB/T 7714-2015 顺序编码制、作者 1-3 位全列、>3 位加"等"）
- 计量单位与统计符号规范（mol·L⁻¹、r·min⁻¹、P 斜体）
- 结构式摘要（目的/方法/结果/结论）与关键词数量
- 提醒：投稿前以期刊官网最新《投稿须知》复核

### 3. 文献管理与引文样式（EndNote / Zotero）

读 references/reference-management.md：
- 创建/修改 .ens（EndNote）或 .csl（Zotero）样式，给出模板条目（期刊、书籍、学位论文、专利、网络资源）的具体字段与标点。
- 处理参考文献编号、缩进（悬挂缩进）、中英文混排（中文文献"等"、英文"et al."）。
- 双语混排技巧：Zotero 中设置 language 字段 + 优先排序，EndNote 中关闭"自动术语替换"。

### 4. Word/WPS 论文排版

读 references/thesis-layout.md，按学位论文模板给出：
- 页边距、纸张、页眉页脚、分节符使用场景（中英文摘要/目录/正文分节）
- 标题样式（多级编号）、图表题注自动编号与交叉引用（"如图 1 所示"）
- 目录自动生成与更新、参考文献悬挂缩进、域代码更新（F9）
- 常见坑：分页符误用导致图注与图分离、样式不统一导致目录错乱

## 工具选择矩阵（速查）

| 场景 | 推荐工具 | 理由 |
|---|---|---|
| 基础统计图+统计检验 | GraphPad Prism | 统计检验与绘图一体，学药/学生物标配 |
| 大样本多系列、图谱处理 | Origin | 数据表格强大，图层与模板系统完善 |
| 最终排版定稿 | Adobe Illustrator | 矢量输出、字体线条统一，投稿前收尾 |
| 机制示意图 | BioRender | 生物医学模板库，授权合规，导出符合期刊要求 |
| 组学图表在线快速出图 | ChiPlot / Hiplot | 免代码，热图/火山图/富集图模板齐全 |
| 可复现/批量出图 | R ggplot2 / Python | 脚本化，适合多图同规格批量生成 |

详细操作步骤见 references/chart-software-guide.md；在线工具见 references/online-plot-tools.md；代码片段见 references/code-snippets.md。

## Resources

### references/cjcm-format.md
《中国中药杂志》投稿格式速查：文字排版、图表要求、计量单位、参考文献著录示例、统计符号规范。

### references/chart-software-guide.md
GraphPad Prism / Origin / Adobe Illustrator 分步骤操作指南：从数据整理、图表类型选择、误差线与显著性标记、坐标轴样式，到导出参数（TIFF/LZW/300 dpi/RGB）全流程。

### references/online-plot-tools.md
BioRender、ChiPlot、Hiplot 等在线工具使用要点与适用场景。

### references/omics-charts.md
PCA/PLS-DA 得分图、指纹图谱叠加图、热图、火山图、气泡图的绘制规范与参数细节。

### references/reference-management.md
EndNote .ens 与 Zotero .csl 引文样式创建/修改指南，GB/T 7714-2015 字段模板，中英文混排处理。

### references/thesis-layout.md
常见高校学位论文排版规范（页边距、字号字体、多级标题、题注交叉引用、分节符页眉页脚）与 Word/WPS 操作步骤。

### references/code-snippets.md
R（ggplot2）与 Python（matplotlib/seaborn）绘图代码片段，含运行环境与依赖说明。

## 边界与原则

- 不编造期刊官方数据；具体数值优先引用本技能参考文件，投稿前提醒用户核对官网最新要求。
- 不提供盗版软件下载链接；推荐正版、开源（R/Python/Inkscape/GIMP）或机构已授权工具。
- 涉及统计方法（t 检验、单因素/双因素 ANOVA、非参数检验）时，说明选择依据（正态性、方差齐性、组数），不替用户臆断实验结果。
- 用户上传图片/文稿后，先指出问题再给方案；给出 2-3 个可执行改进点并排序。
