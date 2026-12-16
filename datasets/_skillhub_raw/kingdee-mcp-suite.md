---
name: kingdee-mcp-suite
slug: kingdee-mcp-suite
displayName: 金蝶云星空 ERP 全能助手
summary: 一套自带 WebAPI 引擎的金蝶云星空（K3Cloud）操作技能：账套自动发现与连接自检、全单据查询、服务端计数、批量建单/审核/下推/结案/附件上传、Excel 交付、按子系统枚举 PLM/MES/条码/二开模块的业务对象与 FormId 并体检可查询性；另有 PLM 对象专项（生命周期阶段字典、业务类型树、变更单 ECN 口径）与二开报表取数通道（网页端复刻 DynamicFormService 调用，专治 WebAPI 报「此接口暂时只支持简单账表」的 MES/ISV 报表），纯标准库零依赖。
description: 把金蝶云星空（K3 Cloud）ERP 接入 WorkBuddy，用自然语言查库存、查单据、出日报、建单、审核、下推、传附件、导 Excel。三大能力：① **WebAPI 全覆盖**——标准单据查询与写操作（库存、采购/销售/生产订单、出入库、BOM、进销存日报）；② **找对象**——枚举任意模块（PLM/MES/条码/二开）的业务对象与 FormId，并体检能不能查；③ **PLM 与二开报表**——读懂 PLM 生命周期阶段与业务类型树（物料库/BOM库/变更单 ECN），并用网页端通道提取二开 SQL 报表 / ISV 报表数据。当用户提到金蝶、K3、星空、ERP、查库存、采购/销售/生产订单、入库出库、BOM 整机库存、进销存日报、PLM 物料库/BOM库/变更单/ECN、MES 报表、二开报表、SN条码、条码追溯、业务对象不存在、不允许加载、找 FormId、报表跑不出来时使用。内置写操作二次确认与防锁号护栏，纯标准库引擎零依赖。不适用于金蝶二开插件开发、BOS 平台配置、用友/SAP 等其他 ERP。
version: 1.3.1
category: 办公协作
platforms:
  - workbuddy
tags:
  - 金蝶
  - ERP
  - 库存查询
  - 进销存
  - 数据导出
  - 制造业
  - PLM
  - MES
  - 对象发现
  - 二开报表
  - 报表取数
  - SN条码
  - 追溯
allowed-tools:
  - Bash
  - Read
  - Write
  - Edit
  - Glob
  - Grep
license:
  - MIT
agent_created: true
---

# 金蝶云星空 ERP 全能助手（kingdee-mcp-suite）

## Overview

对接金蝶云星空（K3 Cloud）的操作技能：自带纯标准库 WebAPI 引擎（`scripts/kd_client.py`，33 个命令），无需安装任何依赖、不依赖 MCP server，Python 3.8+ 开箱即用。

核心特性：
1. **接入零门槛**：用户只给四样（服务器地址、账套名称、用户名、密码），账套 ID 自动发现，四步自检出 PASS 才算接通
2. **官方 API 全覆盖**：查询/详情/元数据/报表/保存/批量保存/提交/审核/反审核/删除/暂存/作废/结案/反结案/下推/分配/取消分配/分组保存/附件上传下载，另有 `raw` 万能调用直连任意官方端点（含二开自定义服务）
3. **找对象**：按子系统枚举账套内任意模块（PLM / MES / 条码 / 二开）的全部业务对象与 FormId，并逐个**体检 WebAPI 可查询性**——一次回答"有哪些对象、FormId 是什么、能不能查"
4. **安全护栏**：写操作强制二次确认、防锁号（密码最多盲试 2 次）、错误判读自愈手册

## 工作流

### 接入新环境（向用户收四样）

向用户索取以下 4 项：

1. **金蝶服务器地址** — 必须包含 `/k3cloud/` 后缀，如 `http://your-server/k3cloud/`
2. **账套名称** — 显示名即可（账套 ID 由技能自动发现）
3. **金蝶用户名** — 建议专用集成账号，勿用 Administrator
4. **密码** — 大小写敏感

然后自动接入（不需要再问用户要任何 ID）：

```bash
python scripts/kd_client.py dc-list --server <URL>            # 账套列表（免认证），按名称匹配取 Id
python scripts/kd_client.py login --server <URL> --acct <Id> --user <U> --pwd <P> --name <简称>
python scripts/kd_doctor.py --profile <简称>                   # 连通→账套→登录→权限冒烟，须 PASS
```

- 按账套名匹配到多个 → 列出候选让用户挑；**ACCT_ID 是 dc-list 的 `Id` 字段**（16 位短串），不是显示名/编号/库名/GUID
- 报 `CheckPasswordPolicy` = 账套已选对、密码错 → 核对大小写后再试（最多 2 次，防锁号）
- `export-xlsx` 需要 openpyxl；其余命令纯标准库

### 日常查询（读操作直接执行）
- 任何查询先想清楚 FormId 与收窄条件（读 `references/formids.md`）
- 大结果集加 `--all-pages`；先小 limit 试通再加过滤
- **计数用 `count` 命令**（自动两级策略：服务端 count(1) → 降级主键分页去重计数），不要全量拉取数行数
- **去重键选对口径**：物料种数按 FNumber（多组织重复算一个）、记录数按 FMATERIALID/FID（详见 `references/query-cookbook.md` 第二节）
- 口径要诚实：字段映射异常（如 STK_Inventory.FBaseAvbQty 全 0）必须向用户说明，不得当可用量报

### 找对象（PLM / MES / 条码 / 二开模块）
不知道 FormId、或报「业务对象不存在 / 不允许加载 / 没有查看权限」时走这条，**不要盲试 FormId**：

```bash
python scripts/kd_client.py subsystems                          # 列全部子系统（找模块编号）
python scripts/kd_client.py objects --sub PLM                   # 按子系统列对象（前缀匹配）
python scripts/kd_client.py objects --kw 变更单                  # 跨模块按名称/FormId 搜
python scripts/kd_client.py objects-check --sub PLM --out plm.json   # 体检可查询性
python scripts/kd_client.py objects-export --sub PLM --out plm.xlsx  # 导清单
```

三条铁律（详见 `references/plm-objects.md`）：
1. **按子系统筛，不要按 FormId 前缀筛** —— 动态建模生成的对象（数字码 / `V0` 数字码 / GUID）不带模块前缀，
   用 `LIKE 'PLM%'` 会漏掉约 2/3（实测 699 / 2,118）
2. **「在册」≠「能查」** —— 注册表只是户口本，必须 `objects-check` 体检后才敢用（实测可查率约 73%）
3. **同名不同实现** —— 判定法：`模块_/_STD_/_CFG_` 命名 → 大概率可查；**GUID 形式 → 基本不可查**

### 二开报表取数（网页端通道）
**唯一判定**：WebAPI 报 `Msg11 此接口暂时只支持简单账表` ⇒ 该报表是二开 SQL 报表 / ISV 报表 ⇒ 走这条（WebAPI 侧根本没有对应端点，**不是权限问题**）。

```bash
# ① 浏览器登录 K3Cloud 打开报表 → 装抓包钩子，点「过滤」→「确定」→ 存 cap.json
# ② 解码核对结构，标出过滤面板 FSQLFILTERPANEL 的所在层级
python scripts/decode_cap.py cap.json
# ③ 生成注入脚本（递归替换过滤项 + 重编取数 URL）
python scripts/mk_inject.py cap.json <过滤体下标> <取数体下标> <pageid> 0 5000 inject.js '#SN#=<SN片段>'
# ④ 执行取数：装注入 → 触发 → 抓响应 → 解 gzip → 存 out.json
bash scripts/run_inject.sh inject.js out.json
# ⑤ 落 CSV（utf-8-sig，Excel 直接打开不乱码）
python scripts/report_to_csv.py out.json out.csv --bom --headers "序号,SN码,类型,单号,时间"
```

三条铁律（详见 `references/web-report-extraction.md`）：
1. **必须「注入」不能「重放」** —— CSRF 令牌轮换，正解是劫持 `XMLHttpRequest.send`，让页面自己带着活令牌发请求
2. **过滤项藏在解密后 JSON 的深层**（常见 `arr[2]`）—— 只遍历顶层 = **白改**，服务端静默按默认条件返回且不报错
3. **必做「判真」** —— 把条件改成必然 0 行的值（如 `2020-01-01 ~ 2020-12-31`），返回 0 行才算过滤生效；**否则不许下「查无记录」结论**

已知报表特征（条码出入库记录 / SN条码查询 / 出库条码记录）与错误码判读 → `references/report-signatures.md`

### 场景配方
- 机型库存 / 当日流水 / BOM 整机库存 / 进销存日报+Excel 交付 → 照 `references/recipes.md` 执行
- 交付偏好：聊天给精炼汇总表（老板视角要点），明细落 Excel 文件

### 写操作（默认关闭 + 红线，必须遵守）
**0. 默认关闭护栏（首次使用必读，2026-09 硬约束升级）**
- 引擎默认所有写命令（save/batchsave/submit/audit/unaudit/delete/draft/cancel/billclose/unbillclose/allocate/cancelassign/groupsave/push/upload-att/raw）**拒绝执行**
- **风险确认仅需一次（第一次写操作），确认后永久有效**：
  - 判断是否已确认：`~/.workbuddy/kingdee/settings.json` 里有无 `risk_ack_at`
  - **未确认过（首次）**：AI 必须在对话中向用户弹出风险确认（用 AskUserQuestion 或提问「您确认开启写操作功能吗？」，选项：是 / 暂不开启）；用户选「是」→ AI 才可带 `--ack-risk` 调用 `kd_client.py enable-write --ack-risk`；选「暂不开启」→ 护栏保持关闭，不要带此参数重试
  - **已确认过**（settings.json 有 `risk_ack_at`）：直接 `kd_client.py enable-write` 开启即可，**不再弹询问、不再要求 `--ack-risk`**
- **脚本端硬约束**（已实测）：
  - settings.json 无 `risk_ack_at`（首次）时：真 TTY 终端弹 y/N 询问；非 TTY（管道 / AI 调用）不带 `--ack-risk` → `die` 拒绝（exit 4）+ 提示先弹询问
  - 已有 `risk_ack_at`（非首次）：任何方式直接开启
  - 首次确认成功会写入 `risk_ack_at` 时间戳到 `~/.workbuddy/kingdee/settings.json`（审计痕迹，永久保留）
- 关闭护栏：`kd_client.py disable-write`（仅关开关，**保留 `risk_ack_at`**，重开无需再次确认）
- `doctor` 自检第 5 步会显示当前护栏状态 + `risk_ack_at`

**1. 先列清单**：将影响的单据编号+数量展示给用户
2. **等明确确认**：用户说"确认/执行"才动手；"看看/先别动"一律不执行
3. **批量上限**：单次 >10 张单必须展示完整清单；反审核/删除属高危需二次复述
4. **防锁号**：登录失败报 CheckPasswordPolicy 时最多再试 2 次，否则停下找用户确认密码
5. 执行后逐张汇报成功/失败；失败贴金蝶原文错误（勿转述丢失）

## 错误处理
遇报错先查 `references/error-playbook.md` 判读表：`数据中心无法获取到`=acct 错、`CheckPasswordPolicy`=账套对密码错、502=URL 格式、返回空=先去 filter 验证连通、`列名 XXX 无效`=字段不存在用 meta 核对、返回 `[[{dict}]]`=错误伪装成数据行、数量虚高=多组织重复选错去重键。

**对象类报错**（`业务对象不存在` / `不允许加载` / `没有查看权限` / `只支持简单账表`）先读 `references/plm-objects.md` 第五节判读表再动手——这类问题多半不是字段或权限，而是**对象本身没选对**。

仍无法解决时，明确告知用户卡点、已排除项、需要找谁，**不得假装成功**。

## 官方知识速查（2026-09 两次系统学习沉淀）
- 官方 WebAPI 能力全景 / 工作流审批边界 / 查询规范 / 状态机 → 读 `references/community-notes.md`
  - **工作流审批 WorkflowAudit 已实测 stub 存在**，可做"给定 taskId 的代审批"，但官方**无待办列表接口**——用户问"哪些单等我审"时，明确告知只能以网页端【信息中心→任务→待处理任务】为准（数据库视图方案见笔记 2.4，需额外 DB 权限）
- **查询进阶实战**（count/多组织去重/弹性域/FilterString 写法/状态码字典/SubSystemId 许可）→ 读 `references/query-cookbook.md`
- **官方资料导航 + 版本谱系（7.5→AI星空 V9.1）+ OpenAPI vs WebAPI** → 读 `references/official-resources.md`（vip.kingdee.com 需登录，公开可抓 open.kingdee.com / openapi.open.kingdee.com）
- **找对象方法论**（注册表枚举四命令 / 分页上限坑 / PLM 15 子系统与 7 类变更单 / 物料库与 BOM 库分类口径 / 错误码判读）→ 读 `references/plm-objects.md`
  - 该文第六节另有 **PLM 对象结构专项**（2026-09 实测）：**生命周期三件套**（`PLM_CFG_STAGE` 字典 /
    `PLM_CFG_LIFECYCLE` 模板 / `PLM_CFG_LIFECYCLE_STAGE` 关联）怎么翻译任意 PLM 对象的状态、
    **业务类型树 `PLM_CFG_CATEGORY`** 的正确读法（先拉树确认子类全集，否则静默漏数）、
    `PLM_STD_ECN` 的 8 个实体与 `Operations` 用法、`view` 的返回结构
  - 🔴 两条硬规矩：**① 不要假设某阶段存在**（实测账套变更单「生效 AM」使用数为 0）——
    先跑全量阶段分布再与用户确认口径；**② 禁止手写 FID**（`view --id` 的内码必须来自 `query` 实时返回）
- 与单据状态相关口径：FDocumentStatus Z=暂存/A=创建/B=审核中/C=已审核/D=重新审核；过滤还要留意关闭（FCloseStatus A/B）/作废/禁用（FForbidStatus A/B）三个独立维度
- Save/BatchSave 完整 data 参数与操作接口公共参数 → `references/official-api-map.md`（v1.1.0 补齐全表）

## 能力边界
- 官方 API 逐项对照与线格式备忘见 `references/official-api-map.md`：读类命令已实测；写类命令线格式按官方文档实现，首次生产使用建议先在测试账套演练
- `raw` 命令可直连任意官方端点（自定义服务、SendMsg、BillQuery、**WorkflowAudit 工作流审批**等），覆盖未单独封装的一切接口
- **找对象只能证明"有没有、能不能查"**，不能替代取数；二开 SQL 报表（报 Msg11）走下面的网页端通道
- 不做：金蝶二开插件开发、BOS 平台配置、用友/SAP 等 ERP；不做未经用户确认的任何写操作
- **二开报表取数**（MES / ISV 报表，WebAPI 报「此接口暂时只支持简单账表」）→ 走**网页端通道**（原独立技能已并入本技能）：按 `references/web-report-extraction.md` 复刻报表后端调用，5 个脚本在 `scripts/`（`capture_hook.js` / `decode_cap.py` / `mk_inject.py` / `run_inject.sh` / `report_to_csv.py`），需浏览器自动化（如 `agent-browser`）+ Python
- 依赖透明：仅需金蝶服务器与账号（账号密码登录，无需 AppID/AppSecret）；建议专用账号+最小权限
- 凭据存储：账号/密码/会话仅写入本机 `~/.workbuddy/kingdee/`（profiles.json / sessions.json），不外传、不读其他技能密钥；切换账号可用 `login --name` 覆盖

## 常见问题（FAQ）

**Q1：账套 ID 是什么，为什么要自动发现？**
账套 ID 是数据中心列表接口返回的 `Id` 字段（16 位短串），与账套显示名、管理中心编号（100/001）、数据库名（AIS*）、GUID 都不同。金蝶 WebAPI 只认这个 Id，用户很难自己找到，所以技能用 `dc-list`（免认证）自动拉列表、按账套名匹配。

**Q2：登录报「数据中心无法获取到」怎么处理？**
这是账套 ID 错的典型报错。跑 `kd_client.py dc-list --server <URL>` 拉全列表，取目标账套名对应行的 `Id` 字段重试即可。

**Q3：登录报 CheckPasswordPolicy / 用户名或密码错误？**
说明账套已定位成功，只是账号或密码错。密码大小写敏感（如 `Hg` 与 `HG` 不同），先核对大小写与首尾空格；连续错约 5 次会锁账号，最多再试 2 次就停下找用户确认。

**Q4：为什么写操作默认被拦截？**
写操作（审核/删除/建单/下推/附件上传等）会直接改动 ERP 生产数据，删除与反审核不可逆。引擎默认关闭写命令，首次使用须向用户说明风险、经明确确认后执行 `kd_client.py enable-write` 开启，可随时 `disable-write` 关回。

**Q5：查库存时「可用量」字段为 0 或异常？**
部分环境字段映射异常（如 `STK_Inventory.FBaseAvbQty` 全返 0）。改用现存量 `FBaseQty`，并在答复中向用户说明口径，勿把异常值当可用量报。

**Q6：需要联网/装依赖吗？能用 Excel 导出吗？**
除 `export-xlsx` 需 `pip install openpyxl` 外，其余命令纯标准库零依赖；只需内网能访问金蝶服务器。导出 Excel 用 `export-xlsx --form ... --out 文件.xlsx`。

**Q7：PLM / MES 的数据查不到，报「业务对象不存在」怎么办？**
大概率是 FormId 选错了，不是没权限。跑 `objects --kw <名称>` 或 `objects --sub <模块编号>` 找真名，再 `objects-check` 体检。注意三条：按子系统筛而非按前缀筛（否则漏 2/3）、「在册」≠「能查」、GUID 形式的对象基本不可查。详见 `references/plm-objects.md`。

**Q8：报「此接口暂时只支持简单账表」(Msg11) 是什么？**
说明目标是**二开 SQL 报表**（常见于外部 MES / ISV 报表），标准报表端点不支持——**不是权限问题，是接口本身没有**。改走本技能的**二开报表通道**：按 `references/web-report-extraction.md`，抓一次页面真实请求 → 递归替换过滤项 → XHR 注入发送 → 判真 → 落 CSV。已知报表的过滤键与列结构见 `references/report-signatures.md`。

**Q9：`--profile` 放哪？输出为空/乱码怎么办？**
- **`--profile` 是全局参数，必须放在子命令之前**：`kd_client.py --profile prod meta --form X` ✅；
  写成 `kd_client.py meta --form X --profile prod` 会报 `unrecognized arguments: --profile`。
- 本技能输出大量 JSON（`meta` 单次可达数万字符），金蝶返回还可能是 GBK 编码。
  在**管道环境（`| head`）或部分 PowerShell 下会被吞掉**（exit 0 但无输出）。
  可靠做法 = 用 Python `subprocess` 调用并显式解码：

```python
env = {**os.environ, "PYTHONIOENCODING": "utf-8"}
r = subprocess.run([PY, KD, "--profile", "prod", "query", "--form", "X", "--fields", "FID"],
                   capture_output=True, timeout=180, env=env)
data = json.loads(r.stdout.decode("utf-8", errors="replace"))
```
