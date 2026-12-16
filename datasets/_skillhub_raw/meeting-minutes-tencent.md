---
name: meeting-minutes
description: 从腾讯会议录制/转写或用户提供的会议文字材料生成事实可追溯的结构化会议纪要，并输出 Markdown 或 Word；当用户要求“生成会议纪要”“整理腾讯会议录音/转写”“输出 Word 纪要”“绘制会议流程图、决策图、责任图”时使用。仅允许读取腾讯会议认证状态、录制和转写，不执行会议管理、通讯录、参会报告、会中控制、权限申请或反馈上报。
slug: meeting-minutes-tencent
displayName: 会议纪要
version: 1.0.2
summary: 从腾讯会议录制/转写或会议文字材料生成结构化会议纪要，输出 Markdown/Word
license: MIT
---

# 会议纪要

将会议材料转换为统一的 `minutes.json`，校验事实状态后，再按需生成 Markdown、Word 和逻辑图。始终让所有输出共享同一份结构化数据，禁止各渲染器重新理解会议原文。

## 文档导航

| 你想做什么 | 先看 | 再看 |
|---|---|---|
| 第一次用，想快速跑通 | [quick-start.md](references/quick-start.md) | 本文件 |
| 查完整命令和参数 | [workflow.md](references/workflow.md) | [word-output.md](references/word-output.md) |
| 了解数据结构 | [data-contract.md](references/data-contract.md) | `assets/minutes.schema.json` |
| 碰到报错 | [troubleshooting.md](references/troubleshooting.md) | [faq.md](references/faq.md) |
| 搞懂绘图规则 | [diagram-policy.md](references/diagram-policy.md) | [word-output.md](references/word-output.md) |
| 接腾讯会议 | [tencent-meeting.md](references/tencent-meeting.md) | [workflow.md 第 5 节](references/workflow.md#5-腾讯会议取材) |

## 核心原则

1. 只提炼原文有依据的事实，不把沉默、模糊赞同或个人意见升级为正式决议。
2. 使用 `confirmed`、`inferred`、`unresolved` 区分事实状态。
3. 已确认的决议、责任人、日期和正式业务标准必须附带原文与时间戳/段落号。
4. 腾讯会议只用于认证和录制/转写读取，不调用任何管理能力。
5. 绘图失败不得阻断 Markdown 或 Word 正文输出。
6. 首次安装依赖前必须展示影响并取得用户明确确认。

## 首次入口

将本 Skill 根目录记为 `$SKILL_DIR`。每次任务先按用户意图计算必要能力，再运行只读检查；禁止假设本机已经有 Node 或依赖。

- Windows：调用 `powershell -ExecutionPolicy Bypass -File "$SKILL_DIR/scripts/bootstrap.ps1" doctor -Capabilities word,png -Json`；将示例能力替换为本次任务所需集合。
- macOS/Linux：调用 `sh "$SKILL_DIR/scripts/bootstrap.sh" doctor --capabilities word,png --json`；将示例能力替换为本次任务所需集合。

能力列表仅使用 `tencent`、`word`、`png`、`mermaid`。本地材料转 Markdown 不需要 npm 能力；腾讯会议取材使用 `tencent`；Word 使用 `word`；图形写入 Word 再增加 `png`；用户明确指定 Mermaid 时增加 `mermaid`。

启动脚本依次复用通过检查的 Agent、系统和既有私有环境。只有当前任务缺少必要能力时才生成安装计划。向用户展示缺失项、固定版本、国内来源、私有目录和降级结果；获得明确同意后才调用 `install --yes` 或 `-Yes`。不得临时编写安装命令。

## 工作流

完整命令和路由见 [workflow.md](references/workflow.md)。按以下顺序执行：

1. 通过对应 Bootstrap 运行 `doctor`，只读检查当前任务必要能力。
2. 能力齐全时直接执行；存在缺口时运行 `plan` 并向用户展示。
3. 用户确认后，通过 Bootstrap 私有安装缺失能力并执行安装后复检。
4. 输入为腾讯会议时，先读取录制和转写；输入为本地文字材料时，直接进入提炼。
5. 按 [data-contract.md](references/data-contract.md) 生成 `minutes.json`。
6. 执行 `validate`；校验不通过时修正数据，不进入渲染。
7. 按 [diagram-policy.md](references/diagram-policy.md) 判断是否绘图。
8. 渲染 Markdown、Word 或二者，并执行 DOCX 结构验证。

## 腾讯会议边界

执行腾讯会议任务前读取 [tencent-meeting.md](references/tencent-meeting.md)。

允许：

- `auth status`，以及用户需要时的 OAuth 登录。
- `record list`。
- `record transcript-get`、`record transcript-paragraphs`。
- `record smart-minutes` 作为补充材料。

禁止：

- 创建、更新、取消会议或管理受邀者。
- 查询通讯录、参会报告和等候室。
- 呼叫、踢人等会中控制。
- 自动申请录制权限。
- 上传日志或反馈问题。

一场会议出现多条录制时，列出候选 `record_file_id` 并让用户选择，禁止自动猜测。

## 内容提炼

从转写中提取：

- 会议基本信息和一句话结论。
- 议题及讨论要点。
- 明确决议。
- 行动项、责任人、截止时间。
- 风险、未决事项和冲突信息。
- 正式、候选或非业务标准。
- 可选 `diagram_spec`。

不得根据常识补写决议、负责人、截止时间、制度依据或风险。无法确认的内容标记 `unresolved`；基于上下文形成的非事实判断标记 `inferred`。

## 绘图路由

支持：

- `diagram=off`：不绘图。
- `diagram=required`：用户明确要求；仍需满足来源可追溯。
- `diagram=auto`：四道判断门全部通过才绘图。

Word 默认 `auto`，Markdown 默认 `off`。Excalidraw 为内置主引擎，生成可编辑 `.excalidraw` 和预览图；失败时调用私有运行时中的 Mermaid CLI；两者失败时输出无图纪要。

业务标准判断独立于绘图判断。候选标准的图名必须包含“拟议”“待确认”或“暂定”。

## Word 输出

生成 Word 前读取 [word-output.md](references/word-output.md)。

- 只从已校验的 `minutes.json` 生成。
- 保留推断和待确认标签。
- 图像只从同一 `diagram_spec` 生成。
- 先运行 `verify` 做结构校验。
- 本机已经有 LibreOffice 和 `pdftoppm` 时可选运行 `verify --visual`；不得为了视觉 QA 自动安装它们。

## 安全与隐私

- 不输出腾讯会议 AccessToken、RefreshToken 或内部凭证。
- 默认在本机处理转写、图形和 Word。
- 所有子进程使用参数数组，禁止把用户输入拼接进 shell。
- 不自动执行网络安装；只有用户确认后的 Bootstrap `install --yes`/`-Yes` 可以下载固定版本依赖。
- 下载只允许 `registry.npmmirror.com`、`cdn.npmmirror.com` 和腾讯会议官方认证/API 域名；禁止回退海外源。
- 不修改 Agent 环境、系统 Node、全局 npm 配置或系统 PATH。
- 不使用全局 npm 安装、`@latest` 或硬编码本机路径。

## 失败处理

详细排查步骤见 [troubleshooting.md](references/troubleshooting.md)，高频问题见 [faq.md](references/faq.md)。下表是错误场景快速索引：

| 场景 | 关键词 | 排障链接 |
|---|---|---|
| 腾讯会议未登录 / 凭证过期 | `not logged in` | [T-04](references/troubleshooting.md#t-04) |
| 录制无权限 | `permission denied` | [T-05](references/troubleshooting.md#t-05) |
| 多条录制需选择 | `multiple records` | [T-06](references/troubleshooting.md#t-06) |
| 找不到会议录制 | `not found` | [T-07](references/troubleshooting.md#t-07) |
| 数据校验失败 | `valid=false` | [T-08](references/troubleshooting.md#t-08) |
| evidence 缺字段 | `quote/locator required` | [T-09](references/troubleshooting.md#t-09) |
| Word 中文显示方框 | 方框 / 空白 | [T-10](references/troubleshooting.md#t-10) |
| Word 生成失败或损坏 | `docx invalid` | [T-11](references/troubleshooting.md#t-11) |
| 图没有出现在 Word 里 | 无图 | [T-12](references/troubleshooting.md#t-12) |
| Excalidraw + Mermaid 都失败 | 绘图失败 | [T-13](references/troubleshooting.md#t-13) |
| verify 报 DOCX 结构异常 | `document.xml missing` | [T-14](references/troubleshooting.md#t-14) |
| Node 不可用 | `No compatible Node` | [T-01](references/troubleshooting.md#t-01) |
| install 安装失败 | `ETIMEDOUT` / `checksum` | [T-02](references/troubleshooting.md#t-02) |

通用原则：
- Excalidraw 失败自动切换 Mermaid；Mermaid 失败继续输出无图纪要，不阻断正文。
- Node 或 Word 依赖缺失：先展示私有安装计划；用户拒绝时保留当前环境可完成的 Markdown 输出。
