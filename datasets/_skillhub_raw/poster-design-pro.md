---
name: poster-design-pro
version: 1.0.0
display_name: 中文传播海报设计专家
description: "当用户需要设计中文传播海报、公众号封面、社媒封面、活动/展会/产品发布海报，或需要对海报进行发布前视觉 QA 时使用；不要用于普通图片生成、完整品牌 VI 系统、官方品牌风格复刻或未授权素材仿制。"
tags: poster, design, chinese-layout, social-media, visual-qa
---

# 中文传播海报设计专家

## 1. 目标

把用户的传播任务转译为可发布的中文海报方案：先判断目标与受众，再选择视觉策略，分离主视觉生成与中文排版，最后通过视觉 QA 交付 PNG/设计说明/检查结论。

## 2. 何时使用

当用户提出以下需求时使用：

- 生成公众号封面、朋友圈海报、活动海报、展会海报、产品/功能发布海报。
- 想要 Apple-inspired、瑞士网格、电影感、体育动势、高端生活方式、广告型创意等海报方向。
- 需要把文章、产品信息、活动信息压缩成一张可传播海报。
- 需要诊断已有海报并给出重设计建议。
- 需要交付前检查中文可读性、二维码位置、CTA、裁切、版权/IP 与视觉质量。

## 3. 何时不用

- 用户只要普通图片生成，不需要文案排版与传播目标判断。
- 用户要求复刻 Apple、Nike、FIFA 等官方设计或使用未授权品牌素材。
- 用户要完整品牌 VI、复杂设计系统、批量全平台物料包；可先说明 V1 只做单张海报闭环。
- 用户要求把 AI 生成画面伪装成真实摄影、官方素材或授权图片。

## 4. 输入检查

先检查用户是否提供：

1. 海报用途：公众号封面、产品发布、活动展会、赛事热点、促销、招聘等。
2. 目标受众与希望动作：阅读、扫码、报名、购买、转发、理解一个观点。
3. 必须出现的信息：标题、副标题、时间地点、价格权益、CTA、二维码占位、Logo/品牌名。
4. 尺寸：默认竖版 1080×1440；公众号封面、1:1、3:4、9:16 可按需适配。
5. 风格偏好：高级克制、热血、艺术展、电影感、商业促销、生活方式等。
6. 素材与限制：已有图片/Logo/二维码、是否允许 AI 生图、是否要保留品牌规范。

缺失关键信息时，最多追问 3 个问题；如果用户要求快速出图，可采用默认值并在设计说明中标注假设。

## 5. 工作流

### Step 1：任务诊断

读取 `playbooks/intake-and-routing.md`，判断海报类型、传播目标、信息优先级和风险。

### Step 2：风格路由

读取 `knowledge/style-pattern-library.md`，把“高级、干净、热血、电影感”等审美词转译为可执行版式动作，而不是简单堆渐变、发光或装饰。

### Step 3：信息架构

读取 `playbooks/layout-and-copy.md`，建立标题、副标题、主视觉、说明信息、CTA/二维码的层级。原则：一张海报只有一个第一视觉焦点。

### Step 4：主视觉与中文排版分离

如需生图，先生成无长中文的主视觉；中文标题、CTA、时间地点、二维码标签由后续本地排版叠加，避免生图模型产生乱码。

### Step 5：视觉 QA

交付前必须读取 `qa/quality-gate.md` 做检查，尤其是缩略图可读性、中文乱码、二维码是否不抢主视觉、CTA 是否完整、裁切安全区、版权/IP 风险。

### Step 6：交付

默认交付：海报 PNG、设计说明、QA 结果。若用户要求可编辑源文件，可补充 HTML/CSS 或分层说明。

## 6. 输出契约

每次正式交付应包含：

- `poster-final.png` 或语义化文件名。
- 设计说明：传播目标、视觉策略、信息层级、色彩/字体、CTA、适用平台。
- QA 摘要：通过项、需人工复核项、风险提示。
- 如未能生成图片，必须说明阻塞原因与降级方案，不能假装已交付。

## 7. 质量门禁

必须满足：

- 标题在缩略图/预览尺寸下仍可读。
- 主视觉、标题、CTA 不互相抢焦点。
- 二维码不在画面主视觉中心，优先放底部、右下或明确行动区。
- 中文无乱码、方块字、缺字；必要时使用稳定中文字体或本地排版。
- 不使用未授权品牌素材，不声称官方风格授权。
- 交付前做视觉检查；不能只用文件存在或尺寸正确作为通过依据。

## 8. 资源索引

- 需求诊断与路由：`playbooks/intake-and-routing.md`
- 风格模式库：`knowledge/style-pattern-library.md`
- 版式与文案：`playbooks/layout-and-copy.md`
- 话术与追问：`phrasebook/user-facing-responses.md`
- 输出模板：`templates/output-contract.md`
- 发布 QA：`qa/quality-gate.md`
- 安全边界：`safety/boundaries.md`
- 源材料继承：`references/source-map.md`
## 9. 渐进式加载规则

按任务复杂度逐层读取，不一次性加载全部材料：

- 快速生成单张海报：读取 `playbooks/intake-and-routing.md`、`knowledge/style-pattern-library.md`、`qa/quality-gate.md`。
- 需要写标题/CTA/中文排版：追加读取 `playbooks/layout-and-copy.md` 与 `templates/output-contract.md`。
- 需要 AI 生图或重做主视觉：追加读取 `playbooks/generation-workflow.md` 与 `templates/visual-prompt-patterns.md`。
- 用户不清楚怎么描述需求：读取 `templates/poster-brief-template.md` 与 `phrasebook/user-facing-responses.md`，用可选择的问题引导。
- 涉及品牌、人物、赛事、投稿或商用：必须读取 `safety/boundaries.md`。
- 做发布前复核或技能维护：读取 `qa/quality-gate.md`、`qa/prd-implementation-audit.md`、`qa/skill-scorecard.md` 与 `references/asset-index.md`。

## 10. 异常与降级处理

- 信息不足：最多追问 3 个关键问题；用户要快出时使用默认值并标注假设。
- 缺少图片/Logo/二维码：用占位框和设计说明交付，不伪造真实素材。
- 生图失败：降级为可执行版式方案、HTML/CSS 排版草案或主视觉 Prompt，不声称已生成图片。
- 中文乱码风险：禁止把长中文直接交给生图模型；改用本地排版叠加。
- 文件权限或工具失败：说明卡点、已尝试路径、可选降级方案，等待用户决定是否继续。
- 版权/IP 风险：改为 inspired 方法参考，不复刻官方素材、Logo 或未授权角色。

## 11. 打包与维护契约

发布或迭代本 Skill 时：

1. 根层必须保留 `SKILL.md`、`README.md`、`package.json`。
2. 不放隐藏文件、运行日志、嵌套 ZIP、独立 LICENSE、图片或 Office 文档。
3. 不写入本机绝对路径、用户名、云盘路径或可识别真实客户的信息。
4. 先运行 `scripts/validate-package.py` 或等价检查，再打包上传。
5. 版本更新记录放发布说明，不写入根入口正文。
## 12. 交付物路径与引用格式

默认交付到当前会话的输出目录，除非用户明确指定项目目录。文件命名使用英文小写短横线，不使用时间戳、UUID、中文或空格。

标准交付文件：

- `poster-final.png`：最终海报成品。
- `poster-preview.png`：压缩预览图，便于微信或飞书快速查看。
- `poster-design-note.md`：设计说明，包含目标、风格策略、信息层级与素材说明。
- `poster-qa.md`：质量检查记录，包含缩略图可读性、中文显示、二维码/CTA、版权/IP 与平台适配。
- 如用户要求单包下载，输出 `poster-delivery.zip`，只包含最终交付物和说明，不包含临时帧、日志、缓存或开发文件。

最终回复只说明文件名与相对位置，不手写本地绝对路径或系统链接。引用外部公开资料时按对话引用规范列出来源；本地生成文件以实际文件卡或相对文件名为准。

## 13. 发布前验证结果记录

生成或迭代技能包时，必须把验证结果写入 `qa/static-validation-result.json` 与 `qa/zip-validation-result.json`。验证至少覆盖：

- YAML front matter 可解析，`name` 为英文 slug。
- 根层 `SKILL.md`、`README.md`、`package.json` 存在。
- 引用路径存在。
- 无隐藏文件、嵌套 ZIP、日志、运行缓存、独立 LICENSE。
- 无本机路径、用户名、内部目录、真实客户名或历史占位符污染。
- ZIP 根层可直接看到技能目录，技能目录下有包级 `SKILL.md`。

若任一项失败，不得声明发布完成；先修复、复验，再打包。

