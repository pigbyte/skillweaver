---
name: image-to-editable-pptx
description: Convert one or many screenshots, posters, infographics, organization charts or dashboards into visually faithful editable PowerPoint files. Use for batch image-to-PPT conversion, complex photographic or neon layouts, dense Chinese text, and preserving original placement while separating native text, shapes and visual assets.
---

# 图片转可编辑 PPT · 1.1.0

把图片作为坐标与内容依据。保留原布局、文字、数据、比例和层级；不擅自重新设计。
支持多图片、多页合并、逐图单独导出，以及复杂图文页面的分层重建。

## 首先分清输出与验收

- 默认同时生成逐图 `editable.pptx` 与合并 `combined.pptx`，按上传顺序。目录输入按数字自然排序（2 在 10 前）。
- 一份 PPT 的所有页只能共享一个页面尺寸。合并时采用首张成功导出的图片比例，其他比例等比留边；需要每张原尺寸时使用单页文件。不得拉伸或裁掉内容。
- `needs_layout` 表示还需分层，`needs_review` 表示已导出但未验证，`verified` 才表示单页结构、人工文字清单和真实 Office 渲染均通过。失败图片写入清单，保留原输入编号，不悄悄漏页。
- 自带 Pillow 渲染只检查几何位置，不能验证 Office 的字形、渐变字、发光、阴影、自由形状。绝不能因此声称“视觉还原通过”。
- 脚本返回 2 是“需要继续处理”，不是任务结束。作为代理，必须继续补齐清单、修正文字/素材与布局，重跑导出。无法完成真实渲染时如实说明成品尚待 Office 复核。

## 批量入口

读取 Presentations 技能用于最终 PPT 的渲染与交付。脚本采用 python-pptx 生成原生对象；无需把它改写成其他引擎。

```bash
python scripts/batch_convert.py image1.png image2.png image3.jpg -o build --json
python scripts/batch_convert.py images/ --recursive -o build --json
python scripts/batch_convert.py --manifest jobs.json -o build --resume --json
```

`orchestrate.py` 默认转发给此批量入口，旧单页流程仅保留为 `--legacy-single` 调试路线。
安装依赖：`python -m pip install -r requirements.txt`。安装后先运行 `scripts/preflight.py`。
OCR 使用本地 ONNX，不上传源图；缺 OCR 依赖时可由代理看图转录并提供 layout。

manifest 用于精确顺序、重复文件名、逐页布局与素材路径；所有相对路径基于 manifest 所在目录。

```json
{"jobs":[
  {"source":"images/01.png"},
  {"source":"images/02.png","mode":"layered","layout":"layouts/02.json","crops":"assets/02"}
]}
```

产物包括 `batch-report.json`、`combined.pptx` 与 `pages/0001_文件名/` 内的源图、布局、独立 PPT、逐页报告和对比图。重复名字以输入编号区分。
`--separate-only` 只单独导出；`--canvas 1600x900` 指定合并画布；`--resume` 校验输入/布局/素材/代码后重用产物。
任何合并失败不得丢掉已成功的单页文件。检测到 Office 渲染器时会再次渲染合并文件，输出 `combined-review` 逐页对比；仍需肉眼检查，不能只套用单页验收结论。

## 每张图都先看，不根据文件名猜

1. 打开每张图片，读实际尺寸，尊重 EXIF 方向。对小字区域放大检查；多图先做缩略联系表，但仍逐图复核。
2. 区分纯色图表页与复杂图文页。脚本 `auto` 的颜色/边缘分析只是分流提示。复杂度不确定时走分层流程。
3. 简单图可用自动识别生成初稿。图1一类“工厂照片底 + 大量中文 + 人像 + 发光切角框”的图必须分层，不走平坦区域全图分割。
4. 所有图片均先准备源文件，检查存在性。上传路径失效时用附件 ID 重新下载，不在缺文件时编造转换结果。

## 复杂图片：先清单、再按层重建

读 [复杂页面与背景保留](references/complex-pages.md) 及 [布局字段](references/layout-schema-v110.md)。

### A. 测量与文字

- 使用 `scripts/tiled_ocr.py source.png -o texts.json`：整图识别 + 重叠分块放大识别，坐标映射回原图。
- 人工核对人名、数字、百分号、单位、脚注、换行。OCR 替代候选、低置信文字必须回到原图确认。不得自动挑一个人名当作正确答案。
- 为标题、负责人、成员区、分工区、会议区、指标区等建立 `regions`；每区都要有对应对象清单。
- 分块 OCR 只是辅助，合并/拆分文本块仍需要视觉复核。文字保持原内容，普通文字/姓名标签不得保留在图片里。

### B. 背景与视觉资产

- **不再强制整图去背景，不自动删除浅色背景装饰。** 旧版从像素色差推透明度的下界不足以判断元素可以删除；仅用户明确要求简化时才启用旧过滤。
- 纯色/线性渐变背景、卡片、边框、分隔线、连线均为原生对象。
- 工厂环境、照片、复杂插画可保留为独立栅格素材，但可辨识的主标题/姓名/数字/表格内容必须移出成为原生文字。
- 需要全幅照片底时，使用无前景文字/图框的干净背景资产，记录 `role: clean-background, contains_text: false, reviewed: true`。若没有干净底图，先用图像编辑能力移除前景并逐区复核。图片工具不可用时标记缺背景，不能改成纯色后声称还原。
- 被文字/卡片遮住的背景像素无法从单张图片精确恢复。重建区域要说明是修复，不保证原始隐藏像素一致。
- 不允许把原图直接作为底图，再覆盖可编辑文字；不能用页面切片规避。干净背景的声明不是自动证明，必须放大检查是否残留旧字/旧框。
- 图片面积限制按语义：真实大幅照片/干净背景可以超过旧版 15%/30% 限制；图表、表格、文字卡片、整页截图仍禁止栅格化。
- 独立人像/照片保留原像素与比例；抠图只在视觉需要时进行。纯色图标可抠透明，复杂背景不要用全图阈值强行抠除。

### C. 原生对象

- 使用 `polygon` 重建切角框，`line` 重建组织架构分叉；连接端点、线宽、箭头方向均按源图。
- 支持形状 `glow`/`shadow`；文本 `text_grad`、`outline`、`glow`、`shadow`、`italic`、逐对象 `font_name`。不要把霓虹边框简化成单层普通矩形。
- 量准字体时用 `box_mode: frame` 和 `size_pt`：框表示实际文本容器，禁止再按 OCR 墨迹框重新拟合。自动 OCR 初稿可用原来的 ink-fit。
- 字体不可用时使用合适的中文字体并记明替换，检查最终换行。不要用英文字体测量后声称中文完全一致。
- 对象独立、命名且按 z 排序；旋转/透明度要保留。裁图时参照 `references/crop-placement.md` 保持真实 source_box。

### D. 填完 layout 再运行

```bash
python scripts/batch_convert.py --manifest jobs.json -o build --resume --json
```

填写 `review.inventory_complete` 和 `review.text_verified` 只能发生在实际检查之后。
结构检查会检查 layout 中每条文字与 PPT 对象；它无法证明 layout 没有漏抄源图，必须由人工/代理核对源图补全。

## 验收闭环

1. 检查每张输入都有报告条目；合并页码与源文件一一对应，失败图片明确列出。
2. 校验素材存在、尺寸匹配、每段文字可编辑、对象不越界。素材缺失时直接报错，不偷偷截取源图占位。
3. 使用真实 PowerPoint/LibreOffice/WPS 或 Presentations 技能可用的最终 PPT 渲染器渲染。脚本可自动探测 LibreOffice/soffice 与 pdftoppm。
4. 比较整页和每个 region 的差异，生成并排图和差异图。RMS 是辅助信号；小字、人名、连线、照片裁切逐项看，不能靠全页平均数掩盖局部缺失。
5. 原生发光/文字特效缺少真实渲染验证时报告 `needs_review`。不放宽阈值来制造通过，不用代码预览替代最终文件。
6. 对合并后 PPT 再次实际渲染并逐页查看；尤其检查跨尺寸页的字、线宽与素材比例。
7. 交付 PPT 并简短说明：原生可编辑部分、保留为图片的部分、字体/背景修复的差异、尚未完成的验证。

## 维护与旧工具

- `build_pptx_from_layout.py` 继续支持旧 schema。`--strict-assets` 禁止缺失素材时临裁；批量入口强制启用。
- `remove_background.py` / `audit_transparency.py` 仅用于需要透明背景的独立对象，不是每个页面的必经步骤。
- 旧 `verify_reconstruction.py` 专用于旧“透明前景重建”验收，不能用它的背景删除/面积上限验证新照片底图模式。
- `render_offscreen.py` 仍是几何诊断工具，未覆盖所有新的 DrawingML 效果。
- 可用 `python -m pytest tests/test_batch_v110.py tests/test_layered_v110.py` 验证批量入口及新增原生对象行为。

辅助测量：`measure.py` 与 `pick_color.py` 量坐标/取色，`audit_icons.py` 检查素材比例与裁切，`complexity.py` 为手工元素清单打分；自动识别由 `describe_image.py` 完成。这些工具不替代视觉验收。
