---

name: workbuddy-meeting-assistant

description: |-

  WorkBuddy 会议助手——会议价值不该散会就流失。它把会议的采集、提炼、确认、分发串成一条流水线：从腾讯会议 / 飞书 / 钉钉 / IMA / 企业微信多端取料，按 15 类场景模板自动提炼成结构化纪要，你过目确认后一键分发到钉钉（群或文档）、飞书（群或文档）、腾讯文档或企业微信。已适配最新「人机双写」：纪要推到腾讯文档后，你和 Buddy 同文档并肩编辑——你框选校准，它按批注或选中内容接力修改，多人可同屏协作。纪要自动沉淀本地，行动项可一键落成钉钉/飞书待办并回写状态，还能针对单场会议直接提问。全程由 workflow 工作流编排驱动，只抽取不编造、先预览后推群、自动去重。

version: 2.0.1

author: 该影

license: MIT

agent_created: true

category: productivity

platforms:

  - workbuddy

  - ima

requires:

  - tmeet

  - dws

  - lark-cli

  - ima-mcp

  - tencent-docs

  - wecom

display_name: "WorkBuddy 会议助手"

display_name_en: "WorkBuddy Meeting Assistant"

visibility: "public"

---



# WorkBuddy 会议助手（Meeting Assistant）v2.0.1



> **这个技能是什么？** 帮你把会议价值留住的纪要助手。把会议的**采集、提炼、确认、分发**串成流水线：自动拉取腾讯会议/飞书/钉钉/IMA 录音或企业微信纪要，套 15 类场景模板提炼成结构化纪要，你确认后一键分发到钉钉、飞书（群或文档）、腾讯文档或企业微信。

>

> **它能帮你解决什么？**

> - 省时间：不用手动听录音敲纪要

> - 有重点：固定模板产出结构一致

> - 放心发：敏感内容先预览再发，同场会不重复推

> - 不割裂：腾讯会议、钉钉、飞书间搬运活替你串起来

>

> **遇到问题？** → 跳到 [反模式与 FAQ](#反模式与-faq) 查答案，或说"进度"看断点



## 快速开始



- `开完会了` / `整理一下` → 拉最近会议（默认腾讯会议，无新会议探测其他源并询问）→ 套场景模板 → 预览确认 → 推送

- `整理飞书会议` / `把飞书那场会整一下` → feishu-minutes 源取料（智能纪要优先/妙记兜底）→ 拉逐字稿提炼 → 预览确认 → 推送

- `整理钉钉会议` / `把钉钉那场会整一下` → dingtalk-minutes 源取料（听记）→ 拉逐字稿提炼 → 预览确认 → 推送

- `发钉钉` / `发飞书` / `发腾讯文档` / `发飞书文档` / `发钉钉文档` / `落到钉钉知识库` → 取内容 → 加工 → 预览 → 确认后推群/建文档

- `整理企业微信里的会议纪要` / `把企业微信这场会发一下` → 读企业微信纪要文档/群消息 → 套模板 → 预览 → 推送

- `按 XX 模板整理` → 指定场景（面试/复盘/周会…）→ 套模板加工

- `发到腾讯文档让我手动改` → 取内容 → 加工 → 创建智能文档 → 返回文档链接 → WorkBuddy 内打开进「人机双写」校准（需 V5.3.5+）



> 首次用需一次性 OAuth 授权（tmeet/dws/lark-cli/wecom）；无录制可粘贴智能纪要走手动模式。飞书取料需额外 scope（详见自检清单）。



### 简化说法识别表



| 简化说法 | 识别为 | 说明 |

|---------|--------|------|

| "整理一下" / "做一下" | 取料 + 加工 | 默认拉最近会议 |

| "发一下" / "推一下" | 推送 | 默认推到上次用的平台 |

| "整理钉钉会议" / "把钉钉那场会整一下" | 取料 + 加工 | 拉钉钉听记逐字稿独立提炼 |

| "发钉钉文档" / "落到钉钉知识库" | 推送（建文档） | dingtalk-doc-create 建钉钉文档，免闸门 |

| "发钉钉" / "推钉钉群" | 推送（发群） | dingtalk-send 发钉钉群，须过闸门 |

| "简版" / "快一点" | 精简模式 | 只出待办 + 决策 |

| "建待办" / "顺带建待办" | 待办闭环 | 行动项落成钉钉/飞书真实待办 |

| "发腾讯文档让我改" | 人机双写校准 | 创建智能文档 → 进编辑器框选/批注让 Buddy 接力改（V5.3.5+） |

| "问这场会" / "上次会议说的XX" | 单会议问答 | 对已沉淀纪要二次提问 |

| "继续" / "接着干" | 断点续跑 | 从 checkpoint 恢复 |

| "进度" | 查看断点 | 显示当前 checkpoint 状态 |

| "从 Step X 重来" | 回退 | 回退到指定节点接着跑 |



## 定位



**纯编排器**：获取/转写/推送委托外部 CLI 与连接器，本 Skill 只做**调度+模板加工+隐私闸门+去重**。

- **获取**：`tmeet`（腾讯会议）、`dws`（钉钉听记/妙记）、`ima-mcp`（IMA）、`wecom`（企业微信纪要文档/群消息）

- **推送**：`dws`（钉钉群/文档）、`lark-cli`（飞书）、`tencent-docs`（腾讯文档）、`wecom`（企业微信文档/群消息）

- **加工**：15 类场景模板固化在 `references/templates/`



---



## 场景模板体系



内置 **15 类场景模板**（含兜底），Agent 自动识别并套用对应模板。



### 场景索引表



| 场景 | 触发关键词 |

|------|-----------|

| 内部周会/站会 | 周会、周报、进度、同步、阻塞、站会 |

| 项目例会/启动 | 项目、里程碑、风险、迭代、sprint、交付 |

| 需求/技术评审 | 评审、方案、架构、设计、PRD、技术选型 |

| 战略/规划 | 战略、规划、方向、OKR、路线图 |

| 事故/危机复盘 | 故障、事故、P0、宕机、回滚、根因 |

| 客户/销售 | 客户、报价、续约、客诉、POC、合同 |

| 用户访谈/调研 | 用户访谈、调研、可用性、痛点 |

| 面试 | 面试、候选人、offer、实习、校招、社招 |

| 1v1/绩效 | 1on1、绩效、成长、反馈、职业发展 |

| 头脑风暴/研讨 | 头脑风暴、创意、脑暴、研讨 |

| 复盘/回顾 | 复盘、retro、迭代改进 |

| 培训/讲座/党课 | 培训、讲座、党课、分享、读书 |

| 正式/董事会 | 董事会、决议、动议、表决 |

| 通用/兜底 | 无特定关键词，默认兜底 |

| 全员大会 | 全员、all-hands、全体会、季度会 |



> **场景识别依据**：详见 references/scene-decision-tree.md，置信度 ≤ 70% 主动询问。



### 场景识别与确认



1. 自动选场景：标题+内容关键词匹配；用户显式指定优先

2. 预览即确认：Step 4 可见场景是否选对

3. 无匹配兜底：默认 `generic.md`



---



## 降级模式



**取料前先自检**：按「自检清单」核查选定源，再决定怎么取，不打断心流——



| 情况 | 处理方式 |

|------|----------|

| 源已就绪 | 真实数据，正常输出 |

| 默认源无新会议 | 按优先级链探测其他源，发现候选询问确认；全无则手动粘贴 |

| 部分源未登录 | **能取的源先取**，缺的标【待补充】；**最后统一提醒授权**，说"继续"补齐 |

| 全部源不可用/无录制 | 提示"没开录制"，给手动粘贴选项 |

| 只给主题 | 通用纪要框架待补充 |



> 降级原则：宁产半成品（带【待补充】），不卡死。



## 输出模式选择



- **精简**：说「简版」「只要待办」「快速」，或短会/少人/单议题 → 仅基本信息 + 决策 + 待办。

- **完整**：复盘、多议题或明确要求 → 7 段式（信息/要点/决策/待办/待澄清/跟进/复盘）。



> 默认完整；明确要求精简时切换。



---



## 新手引导：依赖自检



### 依赖自检清单

| 工具 | 用途 | 检查方式 | 就绪判定 |

|------|------|----------|----------|

| `tmeet` | 拉取腾讯会议录制/转写 | `command -v tmeet` 且 `tmeet auth status` 正常 | 已安装且登录态有效 |

| `ima-mcp` | 拉取 IMA 录音转写 | WorkBuddy 连接器市场已启用 `ima-mcp` 且已登录 | 连接器显示 connected |

| `dws` | 拉钉钉听记 / 推钉钉群 / 建钉钉文档 | `command -v dws` 且 `dws auth status` 已认证；取料再跑 `dws minutes +list-mine --limit 1` 可返回 | 已安装且已认证 |

| `lark-cli` | 推送到飞书 | `command -v lark-cli` 且 `lark-cli auth status --json --verify` 的 `verified:true` | 已登录且含 `im:message.send_as_user` scope |

| `lark-cli`（飞书取料/文档） | 拉飞书会议产物、建文档 | 同上 + 取料需 `minutes:minutes.basic:read`/`artifacts:read`/`vc:meeting.search:read`/`vc:note:read`，建文档需 `docx:document:create` | **仅用飞书源/文档时要求** |

| `tencent-docs` | 推送到腾讯文档 | `mcporter list tencent-docs`（shim 坏时 node 直调） | 输出 `1 server healthy` 即就绪，跳过 setup.sh 授权流程；非 healthy 回退 setup.sh |

| `wecom-cli` | 读/推企业微信纪要文档、群消息 | `wecom-cli --version` 且 `wecom-cli auth show --auth-status` 已授权 | 已安装且授权有效 |



### 未就绪时的授权引导



**腾讯会议** → `tmeet auth login`

**IMA** → 连接器市场启用 `ima-mcp`

**钉钉** → `dws auth login`

**飞书** → `lark-cli auth login --scope "im:message.send_as_user"`

**腾讯文档** → 连接器市场启用 `tencent-docs` 并登录

**企业微信** → `npm install -g @wecom/cli@0.1.9` 后 `wecom-cli init --noninteractive` 授权



**交互原则**：按选定源检查、列清单不阻塞；未就绪不进取内容，连好后复检。



## 首次配置（去硬编码）



环境相关值首次运行时提供并缓存到 `config.json`：`ima_kb_id`/`ima_type`（默认 `KBT_MINE_KB`）/`feishu_default_group`/`dingtalk_default_group`/`dingtalk_default_workspace`/`wecom_default_chat`/`output_format`。状态目录 `~/.workbuddy/workbuddy-meeting-assistant/`，首次运行 `python scripts/init_state.py` 自动创建。



---



## 飞书授权固定流程



飞书推送走 `--as user`，必须命中 `im:message.send_as_user` scope（仅登录不够，缺则报 `missing_scope`）。



**补齐步骤**：

1. `lark-cli auth login --scope "im:message.send_as_user" --no-wait --json` 取 verification_url + device_code

2. `lark-cli auth qrcode "<verification_url>" --output feishu_auth_qr.png` 生成二维码给用户

3. `lark-cli auth login --device-code "<device_code>"` 轮询至授权完成

4. 重跑 `auth status` 确认 scope 已含 `im:message.send_as_user`



> device_code 约 10 分钟有效，过期重走第 1 步；**不跨会话缓存** url / device_code。



---



## 参考文档索引（L1）



| 文件 | 一句话职责 |

|------|-----------|

| `references/workflow.json` | 节点/连线声明（DAG 结构源） |

| `references/workflow-engine.md` | 节点字段规范与节点手册 |

| `references/scene-decision-tree.md` | 场景识别决策树（Step 3） |

| `references/todo-loop.md` | 待办闭环设计（Step 5b） |

| `references/meeting-qa.md` | 单会议问答设计（Step 7） |

| `references/faq.md` | FAQ 详录（症状→分类） |

| `references/naming-conventions.md` | 命名规范 |

| `references/templates/` | 15 类场景模板 |



---



## 架构总览



本 Skill 用**工作流编排**组织执行：每个处理步骤是一个**节点（Node）**，节点间的数据流向由**连线（Edge）**显式声明。



```

源(Step1)          加工(Step2/3)              闸门(Step4)     推送(Step5)

tmeet-record     ─┐

feishu-minutes   ┤

dingtalk-minutes ┤

ima-media        ┤

wecom-doc        ┼─► dedup-check ─► split-chunks ─► scene-classify

wecom-msg        ┤      │                                   │

manual-paste     ┘   (已处理→终止)                    template-render

                                                     │    ▲

                                              fact-discipline │

                                                     │    │ (纠正场景回边)

                                              privacy-gate ─┘

                                                     │ preview_confirmed

        ┌──────────────┬──────────────┬──────────────┬──────────────┬──────────────┬──────────────┬──────────────┐

        ▼              ▼              ▼              ▼              ▼              ▼              ▼

  dingtalk-send  feishu-send  feishu-doc-  tencent-docs-  wecom-doc-   wecom-msg-send  dingtalk-doc-

                             create        create         create                       create

        └──────────────┴──────────────┴──────────────┴──────────────┴──────────────┴──────────────┴──────────────┘

                                                                   ▼

                                                     state-writer (写 processed.json, Step6)

```



- **三类节点**：source（取料）→ processor（加工）→ sink（推送/写状态）

- **共享上下文**：`config.json`（静态配置）+ `processed.json`（去重状态）

- **唯一回边**：privacy-gate 的场景纠正回到 template-render



---



## 工作流编排



> **执行方式**：按 `references/workflow.json` 的 DAG 拓扑序逐节点执行；Step 0~6 为**阶段别名**。每个节点的完整命令、参数、失败处理见 `references/workflow-engine.md`。



### 节点简表



| 阶段别名 | 节点 id | 类型 | 一句话职责 |

|---------|---------|------|-----------|

| Step 0 | （收敛到 needs 自检） | — | 每个节点的 `needs` 字段即对应「自检清单」一行 |

| Step 1 | `tmeet-record` / `feishu-minutes` / `dingtalk-minutes` / `ima-media` / `wecom-doc` / `wecom-msg` / `manual-paste` | source | 7 个取料源（默认 tmeet，无新会议探测其他源询问），产出 `raw_transcript` + `source_id` |

| Step 1 | `dedup-check` | processor | 读 processed.json 按 source_id 查重，已处理→终止 |

| Step 2 | `split-chunks` | processor | 条件节点：转写 >6000 字符才分段 |

| Step 3 | `scene-classify` → `template-render` → `fact-discipline` | processor | 识别场景→套模板→标来源/置信度 |

| Step 4 | `privacy-gate` | processor | 人工断点：含敏感内容先本人预览，确认才进 Step 5 |

| Step 5 | `dingtalk-send` / `feishu-send` / `feishu-doc-create` / `tencent-docs-create` / `wecom-doc-create` / `wecom-msg-send` / `dingtalk-doc-create` | sink | 每轮选一个目标推送（发群须过闸门，建文档免闸门） |

| Step 5b | `todo-create` | sink | 从行动项表建钉钉/飞书待办，可追踪可回写（复用 privacy-gate 闸门） |

| Step 6 | `state-writer` | sink | 推送成功才写 processed.json，防重复推送 |

| Step 7 | `meeting-qa` | processor | 独立入口：对已沉淀纪要二次提问，不过闸门 |



### 关键规则（节点执行时遵守）



- **缺依赖或缺认证不往下走**：任一节点 `needs` 未就绪，先给「新手引导」授权引导，连好后复检。

- **只抽取不臆造**：template-render 失败/原料为空即停；fact-discipline 强制标 `[来源]` + 置信度 ✅/⚠️/❓，缺失留 `[待填写]`。

- **隐私闸门是硬规则**：`privacy_gate_required=true` 的 sink（dingtalk-send/feishu-send/wecom-msg-send）发群前必须本人预览确认；`false` 的（tencent-docs-create/wecom-doc-create/feishu-doc-create/dingtalk-doc-create）免闸门。

- **查询优化**：`tmeet` 默认 `--compact` 降上下文；展示用 `meeting_code` 不暴露 `meeting_id`；多结果必用户确认。

- **文件沉淀（自动）**：纪要产出后自动沉淀 `output/`，供问答检索；无需手动说"存一下"。



### 扩展指南



新增源/推送平台/加工器，只需在 `workflow.json` 加一个节点 + 若干连线 + 自检清单加一行。详细三步法见 `references/workflow-engine.md` 第 5 节。



---



## 待办闭环（Step 5b）



纪要确认后，把【行动项】表落成钉钉/飞书待办，可追踪回写。



**触发**：`建待办`；`建钉钉/飞书待办` 显式指定平台

**平台**：随推送目标，显式指定优先，不双写

**流程**：privacy-gate 确认 → 解析行动项 → `dws todo task create` / `lark-cli task +create` → 返回 task_id 清单

**回写**：说 `更新待办状态` → 读 todo_cache.json 按 platform 分派同步

**降级**：CLI 未登录 → 改投另一平台；或生成待办清单文本手动创建



> 详见 [`references/todo-loop.md`](references/todo-loop.md)。



---



## 人机双写校准（Step 5 腾讯文档分支，可选）



**纪要推到腾讯文档，进「人机双写」校准：你手动改，Buddy 接力（需 ≥V5.3.5，已验证至 V5.4.5）。**



**两种改法**：

- **框选改**：选中段落/表格 → 点「AI编辑」→ 一句指令（框选即边界）。

- **批注改**：文档里写批注 → 说「按批注改」，自动逐条执行。



**常用提示词**：

1. 说话人替换：`把"说话人01"替换为"张三"，"说话人02"替换为"李四"`

2. 按批注修正：`按批注把行动项负责人和截止时间改过来`

3. 补总结段：`在文档最后加一段总结，并排版全文`



**多人分校区**：邀请同事进文档，各自框选段落呼叫同一 AI，互不干扰。



**口径**：双写修改**不回流** output/ 快照，终版以腾讯文档为准。



---



## 单会议问答（Step 7）



对已沉淀到 output/ 的纪要二次提问，不重取料、不重加工。



**触发**：`问这场会` / `上次会议说的XX是什么` / `那场面试谁提了反对意见`

**流程**：按 source_id 定位 output/<source_id>.md → 检索相关段落 → 基于缓存回答，标注[来源]

**边界**：仅答已缓存内容；未沉淀的会提示先走主流水线



> 详细设计见 [`references/meeting-qa.md`](references/meeting-qa.md)。



---



## 无权限处理（腾讯会议录制权限申请）



`smart-minutes` 返回无权限时：

1. `permission-apply-prepare --meeting-record-id "<id>"` 拉预览

2. **完整展示**并询问是否同意

3. 确认后 `permission-apply-commit` 展示 `approval_url`；未确认/取消 → 终止



---



## 错误处理



任何步骤失败都**不静默跳过、不编造纪要**。错误提示统一为**定位→原因→方案**三步：



### 断点续跑（checkpoint）



复杂流程（多平台推送 / 长会议分段）中途出错，**不需要从头再来**：



- 每个节点成功后写入 `checkpoint.json`，失败后从最近断点**接着跑**

- 说"进度"查看断点；说"从 Step X 重来"回退到指定节点



> **checkpoint vs processed.json**：后者是最终去重记录（推送成功才写）；前者是中间断点，用于失败恢复。



### 常见错误



- **Step 1 取料失败**：接口超时 → 说"重试"；权限/未登录不重试，引导授权；多源未就绪 → 能取的源先取，缺的标【待补充】，最后提醒补授权

- **Step 1 无录制预判**：`tmeet record list` 先确认；无录制提示"没开录制"给手动粘贴

- **Step 3 加工失败**：原料空/解析异常 → 停止说明问题，重试

- **腾讯会议无权限**：走「无权限处理」申请

- **飞书/钉钉无权限**：`missing_scope` → 补 scope；钉钉 → `dws auth login`

- **Step 5 推送失败**：网络超时 → 保留全文，改发本人或换平台，恢复后重推



> **自动重试**：网络超时指数退避重试（最多 2 次）；权限/配置错误不重试。**被动续跑**：修复后**等你说"继续"才恢复**，不自动续跑。



### 错误速查表



| 阶段 | 常见错误 | 快速修复 |

|------|---------|---------|

| Step 1 取料 | 接口超时 / 网络波动 | 说"重试"；或换一场会议 |

| Step 1 取料 | 未登录 / 未安装 | 引导授权；多源可先取其他源，标【待补充】 |

| Step 1 取料 | 无录制（预判） | 先查录制列表；无录制给手动粘贴选项 |

| Step 1 取料 | 无权限 | 手动粘贴智能纪要；或走「无权限处理」申请 |

| Step 1 取料 | 钉钉听记无转写 | 提示"该听记无转写"，给 manual-paste 选项 |

| Step 3 加工 | 原料为空 / 解析异常 | 确认输入源，重新触发 |

| Step 5 推送 | 网络超时 | 指数退避重试（最多 2 次）后改发本人 |

| Step 5 推送 | 飞书 missing_scope | 补 scope 后说"继续"断点续跑 |

| Step 5 推送 | 钉钉群 ID 搜不到 | 用短片段关键词（"AI""协作"）搜索 |

| Step 5b 待办 | dws/lark-cli 未登录 | 改投另一平台；或降级生成待办清单文本手动创建 |

| Step 7 问答 | 无缓存会议 | 提示"先走主流水线沉淀"，不静默失败 |

| 全流程 | 中途出错想重来 | 说"从 Step X 重来" |

| 全流程 | 修复后想接着跑 | 说"继续"从 checkpoint 恢复（不自动续跑） |



## 输出示例



> 场景模板全文见 `references/templates/`，以下仅展示最终产出形态：



```markdown

# 产品周会 · 周会纪要

📅 2026-07-13 10:00 · 👥 产品组

## 本周完成 - 支付链路 v1 灰度，错误率降至 0.3%

## 下周计划 - v2 全量上线（目标 7/20）

## 阻塞/风险 - 风控接口文档未对齐（待补充）

## 行动项

| 任务 | 负责人 | 截止 | 优先级 |

| 补齐风控文档 | 待定 | 2026-07-17 | 高 |

📎 来源：rec_20260713_abc123

```



---



## 操作示例



### 示例 1：降级 + 断点续跑



```

用户：整理今天的周会，发钉钉和飞书

Agent：tmeet 未登录 → 走手动粘贴 → 识别「周会」→ 预览 → 推钉钉成功；推飞书 missing_scope 失败

Agent：提示钉钉已成功、飞书缺 scope，补授权后说"继续"

用户：补授权 → 继续

Agent：读 checkpoint 从 feishu-send 接着跑 → 成功

```



→ 不卡死：源不可用给手动粘贴回退；出错从最近成功节点接着干。



### 示例 2：飞书推送报 missing_scope → 补授权



```

用户：把这场复盘发飞书

Agent：`lark-cli im +messages-send --chat-id "oc_xxx" --markdown "..." --as user` → 报 missing_scope

Agent：引导补 scope → 生成二维码 → 用户扫码授权 → 重跑成功

```



→ 飞书须 `--as user` + 对应 scope。



### 示例 3：超 3 个月窗口 → 用 meeting_code 单独查询



```

用户：整理 3 月 15 日那场面试

Agent：`tmeet record list` 仅回溯近 3 个月 → 提示提供 meeting_code

用户：ABC-DEF-GHI

Agent：`meeting get` 单独查 → 录制 → 模板 → 预览 → 推送

```



→ 超窗口需 `meeting_code`。



---



## 去重记录格式



`processed.json` 每条含 `source`/`source_id`/`scene`/`title`/`pushed_to`/`pushed_at`；`source_id` 为去重主键，同条不重推。



---



## 不触发场景（交给其他 Skill）



- 腾讯会议**管理/预约/取消** → `tmeet`

- 钉钉**文档/审批/考勤** → `dingtalk-unified`/`dws`

- 钉钉**听记/妙记管理、文档编辑/删除** → `dws` 直接操作（本技能只取料/建文档）

- 钉钉**待办管理/删除/批量** → `dws` 直接操作

- 飞书**任务管理/删除/批量** → `lark-cli task` 直接操作

- 飞书**妙记管理/改标题/替换说话人/VC 会议管理** → `lark-minutes`/`lark-vc`（本技能只取料不管理）

- 飞书**文档/审批/日历** → `lark-im`/`lark-cli`

- IMA **问答/检索** → `ima-skills`

- 腾讯文档**编辑/修改/删除** → `tencent-docs`

- 企业微信**会议预约/取消、通讯录/表格/待办、文档编辑** → `wecom-unified`



---



## 依赖安装指引



本 Skill 为纯编排器，依赖外部 CLI / 连接器（需自行安装登录）。安装与授权命令见「新手引导自检清单」的授权引导列；`command -v <cli>` 检测不到时先装好再跑。



---



## 反模式与 FAQ



### 反模式（不要做）



| # | 反模式 | 正确做法 |

|---|--------|----------|

| 1 | 硬编码群/知识库 ID | `config.json` 动态配置 |

| 2 | 未确认就推群 | 必须先本人预览确认 |

| 3 | 静默编造纪要 | 立即停止，说明错误 |

| 4 | 暴露 `meeting_id` | 仅展示 `meeting_code` |

| 5 | 飞书发消息不加 `--as user` | 必须显式 `--as user` |

| 6 | 多结果自行猜测选择 | 必须用户确认 |

| 7 | 未检查 tencent-docs 状态就 create | 先 `mcporter list tencent-docs` 确认 `1 server healthy`（非 healthy 回退 setup.sh） |

| 8 | 未检查 wecom 授权就读写 / 误用 meeting 域拉转写 | 先 `wecom-cli auth show --auth-status`，取料走 doc/msg 域 |



### FAQ



> **卡点先看症状速查表；不确定分类，看主题索引的"覆盖症状"列**。

> 完整问答见 [`references/faq.md`](references/faq.md)。



#### 症状速查表（直接给答案）



| 症状 | 一句话答案 |

|------|-----------|

| **没反应/推不出** | 先跑依赖自检清单查未装工具；再看错误速查表；missing_scope 补授权；群搜不到用短关键词 |

| **场景选错** | Step 4 预览时说"这是X不是Y"，回 Step 3 换模板重做 |

| **说话人01匿名** | 需你指认，指认前不猜测；人多先标 A/B/C |

| **中途卡住/报错** | 说"进度"看断点；"从 Step X 重来"回退 |

| **结果少一段** | 某源未登录走了降级，补授权后说"继续"补齐 |

| **重复推了** | 按 `source_id` 去重，重推会提示 |



#### 主题索引（按症状找分类）



| 分类 | 覆盖症状 |

|------|----------|

| 快速诊断 | 没反应/推不出/卡住/结果少/重复推 |

| 常见误解 | 没发出/少一段/改格式/是否自动继续 |

| 边界情况速查 | 跨天/多平台/太长/群无消息/历史补发 |

| 取料与识别 | 超3月找不到/多场选哪个/纪要与转写冲突 |

| 加工与输出 | 简版/场景选错/说话人01/超长爆token/存本地 |

| 推送与去重 | 重复推/失败/要确认/群ID搜不到/chat_id |

| 授权与连接 | 无权限/missing_scope/定时任务/CLI检测不到 |

| 腾讯文档 | 授权/连接器/文档位置/指定文件夹/推送后改 |

| 企业微信 | 拉转写/文档链接用法/回推/CLI检测不到 |

| 飞书会议 | 取料/妙记无权限/推到飞书文档 |

| 钉钉会议 | 取料/听记边界/落知识库/发文档还是发群 |

| 工作流节点 | 执行到哪/失败/跳节点/自动重试 |



## 已知坑位（实测）



1. `tmeet record list` 已含 `record_file_id`，无需再走 `record address`

2. `dws chat search` 整名搜不到群，改用短片段关键词

3. 钉钉本人 ID 从 `dws auth status` 顶层动态取

4. `openConversationId` 含 `/` 与 `==`，参数须加引号

5. IMA `fetch_media_content` 传 `media_id` 即返回转写全文

6. `lark-cli` 发消息在 `im` 域，须显式 `--as user`

7. 超长转写必用 `split_transcript.py --max-chars 4000 --overlap-chars 200`

8. 临时目录用 `tempfile.mkdtemp()`，不写死 `/tmp`

9. `create_smartcanvas_by_mdx` 不支持 `parent_id`（改用 `manage.create_file`）；腾讯文档/IMA 连接器面板启用即登录，tencent-docs 免闸门

10. 企业微信 `meeting` 域需企业授权，多数未开通；取料只走 doc/msg 域

11. `wecom-cli doc get_doc_content` 传 `type:2` 返回 Markdown

12. 飞书会议产物两链路独立：智能纪要自动授权（优先），妙记需申请（兜底）

13. 飞书取料需 `minutes:minutes.basic:read`（不止 artifacts）；shim 报 `d:\c\...` 错改 `node <path>/run.js` 直调

14. **腾讯文档连接器 connected 时勿重授权**：Git Bash 下 `setup.sh` 会误报 AUTH_REQUIRED（shim 路径损坏），实际 token 一直有效——`mcporter list` 直测输出 `1 server healthy` 即直接推送（node 直调兜底与完整路径见 §3.3）

15. IMA `get_knowledge_base_list` 需显式传 `type: KBT_MINE_KB`（默认 `KBT_UNUSE` 报 `code:51`）；录音按「知识库→子文件夹」逐层钻取

16. 钉钉取料对象是「听记」（taskUuid 标识，AI 听记/妙记/闪记），不是腾讯会议 recording 模型；禁止照搬 AI summary，必须从 transcript 逐字稿独立提炼

17. dws minutes/doc 中文参数须 Python subprocess 传参数列表 + `LC_ALL=UTF-8` 包装，避免 Windows 编码乱码

