---
name: ma-due-diligence-cn
description: 验收运行环境并编排或单独执行中国股权收购、资产收购、合并或少数股权投资项目的法律尽调，包括首次部署检查、材料安全摄入、PDF/Office/OCR规范化、数据室审查、事实证据链、外部信息核验、法律风险分析、法律依据有效性核验、尽调问题清单及报告交付。用户提出“验收或检查尽调Skill环境”“做并购尽调”“开始尽调事项”“导入或脱敏数据室”“批量审查合同”“建立事实证据链”“核验目标公司外部风险”“核验法律依据”“形成尽调问题清单或报告”时使用；诉讼策略、与交易无关的单份合同普通审阅或自动签发法律意见时不使用。
---

# 中国并购法律尽调总控

## 总原则

1. Skill 只负责专业能力；稳定性来自阶段编排、状态和检查点。
2. 确定性操作交给脚本，法律判断交给模型。
3. 每个结论都能回到事实、证据和法律来源。
4. 核心事实或核心法律依据不可核验时阻断正式交付，只保留内部待核验稿和律师任务。
5. 本地处理优先；材料外发与主体查询分别授权，未经对应明确授权，不把可识别材料或查询发送给外部服务。

## 先读取

- 完整项目读取 `references/workflow.md`。
- 创建台账前读取 `references/data-contracts.md`。
- 机械校验使用 `schemas/workspace.schema.json` 作为字段与枚举的唯一机器契约；说明文档不得另设冲突枚举。
- 涉及解析、脱敏或外部工具时读取 `references/security-and-redaction.md` 与 `references/tool-adapters.md`。
- 涉及法律、企业或类案核验时读取 `references/legal-verification.md`；涉及元典、北大法宝、企查查或外部数据库接口时同时读取 `references/commercial-database-adapters.md`。
- 选择条线时读取 `references/diligence-checklist.md`。
- 生成成果时读取 `references/deliverables.md`。
- 首次部署、环境变化或用户要求验收时读取 `references/environment-acceptance.md`。

## 环境验收前置

首次调用、Skill指纹或运行环境变化、上次验收未通过，或者本次任务新增数据库能力时，先自动运行：

`python3 scripts/environment_acceptance.py --profile full-local`

宿主能够执行本地命令时直接运行，用户无需手动复制命令；Windows使用`py -3`。验收器只执行本地只读探测、合成数据测试和MinerU已有运行时自检，不安装软件、不联网下载模型、不查询付费数据库。状态为`action-required`时读取报告中的单一`next_action`，先向用户说明影响并取得必要同意，完成一组处理后重跑原命令；同一问题连续超过两次仍存在时停止自动重试并转人工。状态为`blocked`时不得开始真实事项。

环境、宿主和任务采用分层验收：默认`full-local`验证核心流程及MinerU；对外宣称某桌面智能体完整兼容前使用`deployment`并提交五类宿主行为记录；真实事项依赖商用数据库时使用`task-ready`并逐项声明所需数据库能力。不得因为核心环境通过，就推定宿主触发、数据库覆盖、材料授权或事项门禁已经通过。

执行具体阶段前，必须调用并完整遵循对应专业子 Skill：

- G0 事项立项：`g0-matter-setup.md`
- G1 安全摄入：`g1-secure-intake.md`
- G2 文档规范化：`g2-document-normalize.md`
- G3 数据室审查：`g3-dataroom-review.md`
- G4 事实证据台账：`g4-evidence-ledger.md`
- G5 外部信息核验：`g5-external-verification.md`
- G6 问题与风险处置分析：`g6-diligence-issue-analysis.md`
- G7 法律依据有效性核验与门禁：`g7-legal-validity-gate.md`
- G8 成果与律师审批：`g8-diligence-delivery.md`

用户只要求其中一个阶段时，直接执行该阶段，不强制从 G0 重跑；但必须检查它依赖的前序台账是否存在、可靠且属于同一事项。缺少前序条件时，只补最少必要步骤或提出最少必要问题。

## 确定性脚本

先确认宿主智能体能够访问本地文件并执行兼容Python；如果缺少Python，按`references/installation-guide.md`展示平台对应的官方安装来源、命令和系统影响，取得用户同意后安装或引导手动安装并重检。宿主不能执行命令时，给出命令并让用户在本地运行，不得假装脚本已经执行。

- 能力预检：`python3 scripts/preflight.py --json`
- 一键环境验收、失败方案和重检收敛：`python3 scripts/environment_acceptance.py --profile <core|full-local|deployment|task-ready>`
- MinerU 3.0.9运行时检测、经授权安装、本地OCR冒烟测试及单文件解析：`python3 scripts/mineru_runtime.py <probe|install|self-test|parse> ...`
- MinerU失败后的显性替代探测、选择记录、本地执行和在线披露方案：`python3 scripts/ocr_fallback.py <probe|plan|run-local|remote-plan> ...`
- MinerU批量规范化：`zsh scripts/mineru_batch_convert.sh <input-directory> <output-directory>`
- 初始化独立事项工作区：按用户确认的参数运行 `python3 scripts/init_matter.py ...`
- 原件只读盘点：`python3 scripts/inventory.py <source> --workspace <workspace>`
- 文本敏感信息扫描或生成脱敏副本：按需运行 `python3 scripts/sanitize_text.py ...`，不得覆盖原件
- 商用数据库接口只读探测、实测能力记录和事项回退计划：`python3 scripts/external_verification.py <probe|plan|record-provider|matter-plan> ...`
- 阶段门禁：`python3 scripts/validate_workspace.py <workspace> --stage <intake|evidence|legal|delivery>`。其中外部查询计划、模块结果和对账状态纳入 `legal` 门禁，不得因无独立 `external` 参数而省略 G5。

这些脚本只负责确定性建档、文档解析和机械核验。系统Python或MinerU安装必须先展示系统修改、资源、联网和许可证影响并取得用户同意；MinerU仅在兼容Python、固定3.0.9、完整pipeline模型和当前本地冒烟测试均通过时放行。首选无法落地时，替代路线必须先向用户说明工具、位置、联网和质量差异并取得明确选择；在线OCR还需逐文件脱敏及外发审批。宿主缺少命令执行、PDF、Office、OCR、MCP 或联网能力时，按 `references/tool-adapters.md` 生成待人工处理任务，不得降低法律门禁。

## 九阶段编排

### G0 事项立项

按照 `references/workflow.md` 的 G0 执行。分开保存组织级执业画像与单交易参数，并把每个尽调范围项写入 `scope_items.jsonl`；未确认代表方、交易结构、基准日、范围、排除项、重要性标准、抽样或保密边界时，不进入会受其影响的实质分析。

### G1 安全摄入

按照 `references/workflow.md` 的 G1 执行。原件与后续输出隔离，每个用户指定文件必须进入材料清单；关键文件不可读时停止依赖该文件的分析。

### G2 文档规范化

按照 `references/workflow.md` 的 G2 执行。把“脚本是否运行”“文本质量”“人工抽查”“能否作为证据”分开记录；以原件哈希、规范化件哈希和规范化记录 ID 锁定派生链；缺页、乱码、OCR 或表格错误不能标记完成。

### G3 数据室审查

按照 `references/workflow.md` 的 G3 执行。每份非重复材料必须有且只有一个主覆盖条线，同时可关联其他次要条线；每个已确认范围项必须映射到覆盖记录并明确完成、缺口或不适用。条线未完成或仍有未归类材料时不得进入无保留交付。批量审查先建立类型化 schema，用 3—5 份文件校准并确认。

### G4 事实证据台账

按照 `references/workflow.md` 的 G4 执行。先形成事实、逐字引文、时间范围、矛盾和缺口，再形成风险；摘要或推断不能作为已确认事实。

### G5 外部信息核验

按照 `references/workflow.md` 的 G5 执行。先按本次任务能力探测用户已接入的元典、北大法宝、企查查或其他明确声明的适配器：已覆盖则直接使用；一个接口都没有时才给出择一接入指引；覆盖不足时把补充接入与联网初查加人工核验方案交给用户选择。允许按模块使用一个或多个既有接口，不把配置存在当成实测通过。公开网页“未检出”不得写成“不存在风险”；重大风险线索尽可能回到主体唯一标识、原始详情和律师人工复核。完成后回到 G4，把外部结果与内部事实、矛盾和缺口对账。

### G6 问题与交易处置分析

按照 `references/workflow.md` 的 G6 执行。先形成问题骨架和待核验法律命题，调用 G7 后再回到 G6 回填完整分析。每个重大问题必须形成相应风险处置措施，并进入交易文件或交割安排。上游事实、外部记录或法律主张未核验时，问题只能标为 `qualified`、`open` 或 `blocked`，不得标为 `substantiated`；法律分析按以下结构形成：

`事实 → 证据 → 法律问题 → 要件对应 → 法律后果 → 原始风险及定级理由 → 交易影响 → 处置建议 → 剩余风险 → 缺口 → 复核状态`

结论状态、原始风险等级和剩余风险等级分别记录。风险等级使用中国法律尽调中的专业表述，以交易目的、权利基础、控制权、核心资产、估值、持续经营、责任承担和交割确定性为定级核心；证据充分程度通过结论状态表达。

建议落到整改、第三方同意、陈述与保证、特别赔偿、价格调整、先决条件、交割后承诺或退出等交易动作。

### G7 法律有效性和红队门禁

按照 `references/workflow.md` 的 G7 执行。盘点全部重大法律判断，对法律依据正文、版本、时效和适用日期逐项检查，记录相反或限制性依据和三态结果，并输出核验覆盖率。

### G8 成果与律师审批

按照 `references/workflow.md` 的 G8 执行。先生成内部风险底稿，再根据已核验台账汇总正式报告；不得直接把过程稿改名为正式稿。每项报告断言均登记事实、问题和法律主张引用，调查方法只列实际执行且有日志证据的步骤。`delivery_manifest.json` 必须保存输出哈希，律师批准同时绑定输出哈希和交付清单哈希。只有交付脚本返回“允许正式交付”（`formal_delivery_allowed: true`）且律师对当前哈希版本真实批准时才能标记为正式稿（`final`）；否则保持内部工作稿（`internal-draft`）、待律师批准稿（`reviewed-draft`）或阻断状态（`blocked`）。

## 交付物

- 材料清单、读取质量和数据室覆盖矩阵；
- 事实证据台账、矛盾日志和未决事项；
- 外部核验、法律依据核验和律师人工核验任务；
- 尽调问题清单、风险矩阵、管理层访谈和补充材料清单；
- 尽调报告草稿和交割前事项清单；
- 门禁报告及真实律师审批记录。

始终分开内部版和客户可见版。产品研发来源说明和技术工具日志不进入竞赛演示成果或客户版，但内部事实、证据和法律可追溯链必须完整。不得自动发送、签发、公开或执行交易。
