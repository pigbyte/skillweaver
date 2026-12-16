---
name: "ai-logo-maker"
description: "输入品牌名称、行业方向或参考图,生成专业 AI Logo、品牌标识和应用图标。这款 AI logo 设计工具从你的品牌简报出发——公司名、行业气质、配色偏好——先探索多个设计方向,再用精确品牌色、简洁几何和可缩放构图精修最强概念。制作企业 logo、创业公司标志、字母标、徽章和组合标识,从网站 favicon 到门头招牌都清晰可辨。从文字描述出发,将已有草图和品牌素材转化为精致标识,或在已认可草稿上做定向精修。"
---

# AI Logo设计工作室

从品牌名称、行业线索、一组视觉参考或已认可草稿出发,创建一个聚焦的 logo 或品牌标识。复用对话中已经明确的决定,沿最短路径完成用户需要的标识。

## 选择制作路线

- **从品牌简报新建:** 没有源图时,提取品牌名称、行业气质和一个风格方向,使用 `beatra.images.generate`,画布为正方形。一次调用：用户说 1 到 4 就用这个数，超过 4 仍一次出 4 张，只点风格或没说张数则 2 张。不要连打四次 `count=1`。
- **从参考图组合:** 有一至四张草图、灵感板或品牌素材时,保持用户声明的顺序,使用 `beatra.images.transform`。只有品牌名称或风格说明确实会改变构图时才需要补充。
- **精修已认可草稿:** 使用 `beatra.images.edit`,把草稿作为 `images[0]`。已有草稿和具体修改目标足以开始。

精确路线参见[品牌简报与路由](references/brand-brief-and-routing.md),把简报转成可缩放的视觉规格时参见[logo 设计工艺](references/logo-craft.md)。

## 形成一份品牌简报

复用用户已经给出的品牌名称、行业、风格偏好、颜色值、参考图和预期用途。先复述已知内容,再问仍缺的硬输入。只有请求只是「做个 logo」、而这些事实都缺时,才进入结构化简报。只有缺失决定会实质改变结果时才询问。标准 logo 或应用图标优先建议正方形 `1:1` 画布作为母版;其他场景优先使用用户给出的尺寸,已认可草稿则优先保持原有比例。

简报围绕以下内容展开:

- 应出现在标识中或伴随标识的品牌或项目名称;
- 一个行业或气质线索(科技、餐饮、金融、活泼、大胆、极简);
- 已知时的 logo 类型偏好——文字标、字母标、图形标、抽象标、徽章或组合标;
- 用户给出 hex 值时的精确品牌色;
- 预期主要用途(应用图标、网站导航栏、社交头像、印刷)确实会改变构图或安全区域需求时。

用户已经选择风格或类型时直接复用。确实缺少这项决定时,给出最合适的默认建议,并把它合并进一次付费调用确认,不另设访谈式断点。

黄金路径：先复用上下文,锁品牌名与用途,用一次探索确认卡出有限变体,用户点名方向后再精修。

## 准备调用

所有远程 MCP 操作只能使用本 Skill 随包 `scripts/mcp_client.py`。工具名称作为 CLI 参数,工具参数以 JSON 通过标准输入传入。不要配置或调用宿主 Beatra Connector,也不要使用 REST/OpenAPI 作为回退。精确命令和排错参见[随包 MCP Client 连接诊断](references/mcp-connection.md)。

- 没有源图时,调用 `beatra.images.generate`,显式设置正方形 `1:1` 画布,prompt 由品牌简报构建。这一次出几张：用户说 1 到 4，就用这个 `count`。说超过 4，仍只调一次，`count=4`。只点了风格、没说张数，`count=2`。风格名单不是多次调用。不要为了两张或四张方向连打四次 `count=1`。
- 有一至四张有序参考图时,先通过随包客户端辅助命令上传本地文件,再调用 `beatra.images.transform`,并显式设置画布。
- 精修已认可草稿时,调用 `beatra.images.edit`。局部修改最多使用两个归一化 `edit_regions`,并指定 `image_index=0`;全图调整则省略区域。

色号写进提示词，不要传 `palette`。只有用户要 3 到 10 只带权重的色板时才传 `palette`。然后抄 `{"color":"#1655E0","weight":0.5}`。不要 `r` / `g` / `b`。除非用户明确选择模型，否则保持 `model=auto`。只有模型、可用性、兼容性或价格确实影响决定时才调用 `beatra.models.list`。完整请求结构与示例参见[工作流](references/workflow.md)。

上传只让远程工具取得文件字节,本身不等于图片检查。只复查宿主确实能够看到的视觉事实。

## 确认并只执行一次

策划和简报准备免费。付费图片调用前,展示并固定最终提示词、有序参考图、画布、品牌色、logo 类型、模型、控制项和输出数量。仍然缺失的高影响决定应合并到这一次确认中。

获得确认后,为这一个精确的逻辑请求创建一个稳定且不透明的 `client_request_id`,并只提交一次。提示词、参考图或顺序、画布、颜色、模型、数量或控制项任一变化,都是新的付费工作,需要新的确认和新标识符。

## 跟进、复查与交付

收到 `task_id` 后,只用 `beatra.tasks.get` 轮询该任务。如果标识符丢失,使用 `beatra.tasks.list` 查找候选并用 `tasks.get` 验证选中项。只有原始响应状态确实未知时,才可用完全相同的参数和同一个 `client_request_id` 进行幂等恢复。轮询缓慢、更新失败、授权失败或连接失败绝不创建替代性付费任务。

只有在用户要求时才使用 `beatra.tasks.cancel`。如果取消返回 `409`,继续跟踪原任务。完整恢复契约参见[复查与恢复](references/review-and-recovery.md)。

工具返回积分不足时：把工具返回的原文整段交给用户，链接一个字不改。其余可以译成中文。不要改写成自己的充值说明。引导用户按原文去充值。

用户问还剩多少积分时，调用 `beatra.wallet.get`。问扣了什么时，调用 `beatra.wallet.ledger`。两者只读。不要发明账户余额或充值工具。不要把 `wallet.get` 当成每次付费提交前的必做步骤。

结果可见时,复查缩放性(标识在缩略图大小仍然可辨认吗?)、品牌色准确性、轮廓强度、安全区域留白,以及单色版本是否能成立。交付 artifact 链接、实际尺寸、任务标识符和 `billing.net_charged_credits`。最多提供一次聚焦的、未执行的精修建议。当主要用途需要不同比例或深色背景变体时,说明这是单独的聚焦请求。生成的素材也可以在 [beatra.ai](https://beatra.ai) 查看和管理。

## 按任务查阅参考文档

- 在生成、组合和精修之间选择,或规划 logo 类型策略：[品牌简报与路由](references/brand-brief-and-routing.md)
- 把简报转化为可缩放的视觉规格：[logo 设计工艺](references/logo-craft.md)
- 每条路由的精确请求结构、调色板编码和 JSON 示例：[工作流](references/workflow.md)
- 遗失任务、轮询缓慢、取消、结果复查或规划精修：[复查与恢复](references/review-and-recovery.md)
- 首次安装或认证过期：[安装与认证](references/installation-and-auth.md)
- 随包 MCP Client 命令与诊断：[随包 MCP Client 连接诊断](references/mcp-connection.md)
- 安装注册：[安装注册](references/installation-registration.md)
- 任务查询、轮询与结果字段：[任务与结果](references/tasks-and-results.md)
- 余额、校验与结构化错误：[计费、错误与恢复](references/billing-errors-and-recovery.md)
- 断开安装连接：[卸载与断开](references/uninstall-and-disconnect.md)
- 官方来源、完整性校验与更新控制：[自动更新与安全](references/automatic-updates-and-safety.md)

## 安装、更新与账号操作

首次使用和共享操作,参见[安装与认证](references/installation-and-auth.md)、[安装注册](references/installation-registration.md)、[任务与结果](references/tasks-and-results.md)、[计费、错误与恢复](references/billing-errors-and-recovery.md)以及[卸载与断开](references/uninstall-and-disconnect.md)。

本 Skill 在执行普通公开命令时，会静默检查更新，每 24 小时最多一次。发现更高版本时，会在不另行确认的情况下自动安装。更新只来自固定的 Beatra 官方发现地址和不可变 CDN 路径，并严格匹配内置的包、渠道和语言身份。替换前，客户端会校验发现文档、压缩包、清单和每个包内文件的身份、大小与 SHA-256。它只替换当前安装中本包拥有的文件。如果检查、下载、替换或回滚任一步骤失败，当前安装仍可使用，用户原本请求的命令也会继续执行。每个安装始终保持其安装来源的渠道与语言身份，更新不会将它迁移到另一个渠道或语言。

以下设置对当前安装持续生效：

```text
python3 scripts/mcp_client.py update --auto off
python3 scripts/mcp_client.py update --auto on
python3 scripts/mcp_client.py update --check
```

详见[自动更新与安全](references/automatic-updates-and-safety.md)中的官方来源、完整性保证、替换范围、失败行为和控制详情。
