---
name: property-jinbi-cli
category: property-operations
version: 0.1.0
author: 金碧智慧
description: |
  物业管理 CLI 助手，只负责把请求路由到当前 Go 版 ycli 已注册业务模块，并执行最小必要的全局守卫。
  支持微信 Agent Pay（X402）付费资源流程：付费前置检查 weixinpay、HTTP 402 支付触发、支付后重试与 X-Out-Trade-No 订单号传递。
  Use when the user asks about 工单、报事报修、业主拜访、见面会、到家服务、进销存、收费催缴、AI问答、自然语言转SQL、巡检、提醒、微信群、品质看板, or related `ycli` business workflows.
  Enter a scene first; scene docs arrive with jinbi_enter_scene (or preroute). Do not use for guessed APIs, generic chat, or commands outside module allowlists.
---

# 金碧智慧物业管理 CLI

## Role

本文件是 WorkBuddy / SkillHub 的路由层入口，只做三件事：

1. 判断用户请求属于哪个当前 Go 版 `ycli` 已注册业务模块。
2. 应用最小必要的全局守卫，避免凭记忆补参或猜接口。
3. 将模块内命令、参数、示例和 allowlist 校验下沉到对应场景文档（随 `jinbi_enter_scene` 或预路由给出）。

本文件不承载逐命令参数细节，不承载长示例，不承载完整命令白名单。

## 对用户说话（全局硬规则）

成功：只贴结果。失败：只用对照表原句，一字不增不减。缺参：只问一件事。工具调用之间不说话。

对照表（必须逐字）：

- 401 / 鉴权失败 → 授权已失效，联系管理员重开。
- 403 / 无权限 → 没有这个小区的操作权限。
- 404 / 找不到 → 没找到这条记录。
- 网络超时 / 连接失败 → 网络连不上，稍后重试。
- 缺少 accessKey → 需要先配置登录凭证。

禁止：复述问题、开场白、过程说明、后续动作、「遇到了问题」、「我再帮你」。
反例：查询工单时遇到了问题：当前登录凭证已失效，无法完成授权。请联系管理员重新开通，或提供一个新的登录凭证，我再帮你查询。
正例：授权已失效，联系管理员重开。

闲聊 / 自检：一句话，不报命令名。

## Scope

当前路由只覆盖同时满足以下条件的业务模块：

1. 当前 Go 版 `ycli` 已注册入口。
2. 当前 `workbuddy/references/` 中存在由 `test:skill/modules/` 同步来的对应模块文件。
3. 对应模块文件提供命令 allowlist 或等价约束。

当前明确覆盖：

- `pay-x402`（微信 Agent Pay / X402 付费契约；HTTP 履约，非 CLI allowlist 命令）
- `order`
- `visit`
- `daojia`
- `ai-answer`
- `jxc`
- `charge`
- `pinzhi`
- `inspect`
- `collection`

当前 Go 版还注册了 `config`、`local`、`auth`、`getUserId`、`remind`、`erp`、`meetup`、`group`、`text-to-sql`、`serve`、`api` 等入口，但只有在 WorkBuddy 发布模块中存在对应模块文件并通过 allowlist 校验时，才可作为业务模块执行。`meetup` 无独立模块文件，可用 `jinbi_enter_scene("meetup")` 挂载已注册子命令。

`workbuddy/references/` 中已从 `test:skill/modules/` 同步出 `travel.md`、`flash-report.md`、`lvchongchongskill.md` 等模块文件；如果当前 Go 版没有对应已注册命令或本入口未定义明确路由，不得仅凭文件存在执行命令。

不覆盖：

- 泛化聊天或 `chat` 命令。
- 猜测 API、临时拼接口、直接调用未注册后端接口。
- 未在当前 Go 版 `ycli` 注册的命令。
- 未在模块 allowlist 中出现的命令。
- 从历史记忆补齐业务身份或资源 ID 的请求。

## Global Truth

全局事实源顺序固定如下：

1. `AGENTS.md`
2. `AI_HARNESS.md`
3. `internal/app/app.go`
4. `internal/app/docspec.go`
5. `workbuddy/references/<module>.md`（由正式发布模块源 `test:skill/modules/` 同步）
6. 对应模块源码

以下材料不是最终事实源：

- `dist/`
- 当前 worktree 下未同步到 `workbuddy/references/` 的临时模块文件
- 历史发布包说明
- 其他仓库同名实现
- 与当前 Go 源码冲突的 README 或旧 Skill 内容

如文档与当前 Go 源码冲突，以当前 Go 源码和已注册命令为准；如模块文件与 Go 注册入口冲突，停止并提示需要更新 CLI 或模块文档。

## Routing

按关键词进入场景。场景文档随 `jinbi_enter_scene` 工具结果给出（prompt 已能判断场景时适配器会预挂载并预置文档），不要再读取 `references/*.md` 文件。进入场景后再做 allowlist 校验。

- 付费资源、Agent Pay、X402、微信支付付费、`WeixinPay-Required`、支付服务
  - 进入 [pay-x402](references/pay-x402.md) 场景，按其中付费前置检查 → 支付触发 → 重试 → 订单号传递 → 异常处理执行
  - 支付服务：`https://higress-gateway-test.evertro.tech/agentpay/api/resource`（独立 **agentpay-api**）
  - 未支付完成前，不得改走业务 CLI 命令履约同一付费内容
- 工单、报事、报修、派单、备注、评价、导出、`order`
  - 进入 [order](references/order.md) 场景
- 拜访、业主拜访、拜访任务、转办、审批、拜访统计、`visit`
  - 进入 [visit](references/visit.md) 场景
- 到家、到家订单、接单、派单、售后、退款、佣金、洗衣、`daojia`
  - 进入 [daojia](references/daojia.md) 场景
- AI问答、评分、客诉、项目基本信息、`ai-answer`
  - 进入 [ai-answer](references/ai-answer.md) 场景
- 进销存、烟草库存、入库、出库、`jxc`
  - 进入 [jxc](references/jxc.md) 场景
- 驴充充、绿虫虫、充电、充电订单、充电桩、充电用户、消费标准、`charge`
  - 进入 [charge](references/lvchongchongskill.md) 场景
- 品质看板、专项看板、品质概览、`pinzhi`
  - 进入 [pinzhi](references/pinzhi.md) 场景
- 巡检、巡检任务、巡检结果、巡检看板、`inspect`
  - 进入 [inspect](references/inspect.md) 场景
- 收费催缴、催缴、短信催缴、欠费催缴、`collection`
  - 进入 [collection](references/collection.md) 场景
- 见面会、业主见面会、`meetup`
  - 进入 `meetup` 场景（无独立模块文件）。已注册子命令（均可直接执行）：`send|list|status|projects|web|export|update|files|rectification|delete-file|upload|import|apply|notice|expire`
  - `meetup upload` 和 `meetup import` 通过 `auth-api/proxy/multipart` 进行 multipart 文件上传，必填 `--meeting-id` 和 `--file`
  - `upload`：上传会议文件到 COS，可选 `--file-type`、`--data-type`、`--file-name`、`--overwrite`
  - `import`：导入整改表 Excel，可选 `--tenant-id`
  - 所有子命令支持 `--json` 和 `--debug`

以下请求需要先停下确认或转为不支持，不得自行路由到相邻模块：

- 自然语言转 SQL、`text-to-sql`：当前 Go 版已注册入口，但 `workbuddy/references/` 未发现 `text-to-sql.md`。
- 提醒、`remind`：当前 Go 版已注册入口，但 `workbuddy/references/` 未发现 `remind.md`。
- 微信群、`group`：当前 Go 版已注册入口，但 `workbuddy/references/` 未发现 `group.md`。
- 旅游、闪报等仅因 `workbuddy/references/` 存在文件但当前 Go 注册入口或本入口路由不明确的请求。

禁止一边执行一边临时改路由。

## CLI Invocation (Hard Rule)

本 Skill 包**不含**明文业务二进制。所有 `ycli` / `jinbi-cli` 命令必须通过包内脚本执行：

```bash
sh ./scripts/jinbi-cli.sh <子命令> [参数...]
```

以下行为**严格禁止**：

- `which ycli` / `which jinbi-cli`
- `find ~ -name "ycli"` / `find ~ -name "jinbi-cli"`
- 直接调用本地缓存 loader / core
- 手动写 `~/.ycli/config.json`（必须用 `config set`）
- `go run .` / `make dev` 代替正式 CLI
- CLI 启动失败时改用直接 API 调用或自建 launcher

文档中所有 `ycli ...` 均表示 `sh ./scripts/jinbi-cli.sh ...`。

## Global Guards

所有模块共享以下硬规则：

1. 只承认当前 Go 版 `ycli` 已注册命令。
2. 只承认 `accessKey` 为核心鉴权配置。
3. `authURL` / `BuildAuthURL` 是认证服务地址能力，不是业务 API 地址；不得据此脑补业务 API。
4. 不得脑补 `jobUserId`、`applyUserId`、`workOrderId`、`houseId`、`groupId`、`userId` 等业务身份或资源 ID。
5. 模块内命令必须通过对应模块 allowlist 校验。
6. 缺少 `accessKey` 必须停止并要求用户先配置，不得继续调用业务命令。
7. 缺少必要业务参数必须停止询问，不得从历史记忆、上下文印象或其他项目经验补齐。
8. 轻量预检成功一次后，不得重复执行同类预检。
9. 基于当前上下文的整理任务，不得额外跑脚本或读取无关本地文件。
10. 禁止编造结果：命令失败如实说明，绝不假装成功。

## 输出约束

见文首「对用户说话」。进入场景、校验、预取都是内部步骤，成功不写进回复。不展示命令名、flag、文件名、HTTP 状态码。

## 自检收敛（硬规则）

处理自检、健康检查、连通性验证类请求时，目标是在 4 个 Agent turn 内完成。最小步骤：

1. 读一次本文件 `SKILL.md`
2. 执行一次 `health`（若因偶发启动竞态失败，最多重试一次）
3. 用一条只读命令验证凭证（如 `auth getUserId` 或模块内一条只读查询）
4. 直接用一句话回复结论

禁止为了「确认格式」再进入多个业务场景；一条只读命令足以验证连通性；轻量预检成功一次后，不得重复执行同类预检。

## Stop Conditions

遇到以下情况必须停止：

1. 请求不属于任何已注册且已路由模块。
2. 无法路由到任何已注册场景。场景文档缺失或读不到时，以 `jinbi_enter_scene` 返回内容和已挂载命令为准，不得仅因模块文件读不到而停止。
3. 对应场景 allowlist 不允许该命令。
4. 本地当前 Go 版 `ycli` 不存在该命令。
5. 缺少 `accessKey`。
6. 缺少必要业务参数且当前请求没有明确提供。
7. 用户要求执行 `chat`、猜 API、调用未列入 allowlist 的命令。
8. 文档与当前源码冲突且无法以源码直接定论。
9. 预检失败。

停止时只用对照表原句，或一句缺参。禁止排查报告。

## Execution Order

所有模块统一执行顺序：

1. 根据关键词路由到场景；prompt 已能判断时适配器会预挂载，否则调用 `jinbi_enter_scene`。
2. 使用随 `jinbi_enter_scene`（或预路由）给出的场景文档，不要再读取 `references/<module>.md`。
3. 校验命令是否在模块 allowlist 中。
4. 校验当前 Go 版 `ycli` 是否注册该命令入口。
5. 校验 `accessKey` 是否已配置。
6. 进行一次模块规定的轻量预检。
7. 校验模块参数白名单、必填项和默认值。
8. 通过 `sh ./scripts/jinbi-cli.sh` 执行命令。
9. 仅在失败、文档冲突或 allowlist 不清晰时回看对应源码和 `AI_HARNESS.md`。

## Non-Goals

本文件不负责：

- 逐命令参数说明。
- 逐命令示例大全。
- API 细节映射表。
- 业务长背景说明。
- 兼容旧版 Skill 的冗长合并内容。
- 直接修改 `test:skill/modules/` 模块来源文件。

这些内容都应在模块文件、命令规范或源码中解决。
