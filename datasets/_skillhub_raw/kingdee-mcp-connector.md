---
name: kingdee-mcp-connector
slug: kingdee-mcp-connector
displayName: 金蝶云星空 MCP 连接器
description: 连接并配置金蝶云星空 MCP Server 的 WorkBuddy 连接器（第三方开源 kingdee-mcp，非金蝶官方出品）。接入后可用自然语言查询/操作金蝶 ERP 单据：采购、销售、库存、生产、成本、固定资产等。
author: WaHaiLong
version: 1.0.1
category: 办公协作
platforms:
  - workbuddy
repository: https://github.com/WaHaiLong/KingdeeMCP
triggers:
  - 连接金蝶
  - 连接金蝶云星空
  - 配置金蝶 MCP
  - 接入金蝶 ERP
  - 用 AI 操作金蝶
  - 在 WorkBuddy 里用金蝶
agent_created: true
---

# 金蝶云星空 MCP 连接器

## Overview

> ⚠️ **第三方开源，非金蝶官方出品。** 本项目由社区开发者维护（GitHub: [WaHaiLong/KingdeeMCP](https://github.com/WaHaiLong/KingdeeMCP)，PyPI: `kingdee-mcp`），与金蝶软件公司无隶属、无授权关系。任何对外文案（技能标题、介绍、文章）均**不得**标注"金蝶官方""官方技术号"等表述，以免侵权投诉。

本技能将用户开发的金蝶云星空 MCP Server（GitHub：https://github.com/WaHaiLong/KingdeeMCP，PyPI 包 `kingdee-mcp`）接入 WorkBuddy。接入后，用户可在对话中对金蝶 ERP 说"查询本月已审核的采购订单""帮我新建一张销售订单""审核这几张入库单"等，WorkBuddy 自动调用金蝶 WebAPI 完成操作。

完整工具列表、支持的 form_id、环境变量与常见问题见 `references/kingdee_reference.md`。

## 触发场景

当用户说出以下任意意图时启用本技能：
- "连接金蝶" / "连接金蝶云星空" / "配置金蝶 MCP" / "接入金蝶 ERP"
- "让 AI 操作金蝶" / "在 WorkBuddy 里用金蝶" / "对接金蝶云星空"
- 提及需要对接金蝶云星空（Kingdee Cloud Star）系统

## 接入工作流

### 第 1 步：前置检查
- 确认用户机器已安装 `uv`（推荐，用于 `uvx kingdee-mcp` 免安装运行）。未安装时：macOS/Linux 用 `brew install uv`，或 `pip install uv`。
- 备用方案（未装 uv）：执行 `pip install kingdee-mcp`，之后 MCP 启动命令改用 `python -m kingdee_mcp.server`（见第 3 步说明）。

### 第 2 步：收集金蝶连接参数
向用户索取以下 4 个必填项（金蝶云星空账号，建议用专用集成账号，**不要用 Administrator**）：
1. `KINGDEE_SERVER_URL` — 金蝶服务器地址，**必须包含 `/k3cloud/` 后缀**，如 `http://your-server/k3cloud/`
2. `KINGDEE_ACCT_ID` — 账套 ID
3. `KINGDEE_USERNAME` — 金蝶账号（建议专用集成账号，非 Administrator）
4. `KINGDEE_PASSWORD` — 金蝶账号密码（采用账号密码 ValidateUser 登录，**无需 AppID/AppSecret**）

可选（SQL Server 数据库探查，用于理解金蝶库表结构）：`MCP_SQLSERVER_HOST / PORT / DATABASE / USER / PASSWORD`。

> 登录方式为「账号密码(ValidateUser)」，无需在金蝶后台创建第三方应用，也无需 AppID/AppSecret。该账号需分配对应模块的操作权限。详见 `references/kingdee_reference.md`。

### 第 3 步：写入 MCP 配置
运行本技能附带的配置脚本，将金蝶 MCP 合并写入 WorkBuddy 的 MCP 配置文件（保留已有其他 server 配置）：

```
python3 scripts/configure_kingdee_mcp.py \
  --server-url "http://your-server/k3cloud/" \
  --acct-id "你的账套ID" \
  --username "金蝶账号" \
  --password "金蝶账号密码"
```

脚本会读取（不存在则新建）`~/.workbuddy/mcp.json`，在 `mcpServers` 下写入：
```json
{
  "mcpServers": {
    "kingdee": {
      "command": "uvx",
      "args": ["kingdee-mcp"],
      "env": {
        "KINGDEE_SERVER_URL": "...",
        "KINGDEE_ACCT_ID": "...",
        "KINGDEE_USERNAME": "...",
        "KINGDEE_PASSWORD": "..."
      }
    }
  }
}
```

> 未安装 uv 的用户：将上面 `command` 改为 `"python"`、`args` 改为 `["-m", "kingdee_mcp.server"]`（前提是已 `pip install kingdee-mcp`）。配置脚本默认按 uvx 写入，写完后可由 WorkBuddy 用 Edit 工具调整该条目。

### 第 4 步：信任与启用
写入配置后，告知用户：
- 打开 WorkBuddy 的「连接器管理 / 自定义 MCP」页面，找到 `kingdee` 这个 server，点击「信任 / 启用」。
- 重启 WorkBuddy 或重连 MCP，使配置生效。

### 第 5 步：验证
建议用户在对话中测试一句自然语言，例如「查询最近 20 条已审核的采购订单」，确认 WorkBuddy 能调用金蝶工具并返回结果。若认证失败，检查金蝶账号与密码(KINGDEE_PASSWORD)是否正确、该账号是否有对应模块的操作权限；若连接超时，检查 `KINGDEE_SERVER_URL` 是否含 `/k3cloud/` 且服务器可访问（详见 `references/kingdee_reference.md` 的 FAQ）。

## 安全提示
- 金蝶账号密码属敏感凭据，仅写入本地 `~/.workbuddy/mcp.json`，不要外泄或提交到公开仓库。
- 金蝶集成用户应使用专用账号，分配最小必要权限，不要用 Administrator。

## Resources
- `scripts/configure_kingdee_mcp.py` — 将金蝶 MCP 配置合并写入 `~/.workbuddy/mcp.json` 的脚本。
- `references/kingdee_reference.md` — 完整工具列表、支持的单据类型（form_id）、环境变量说明、后台授权步骤与常见问题。
- `assets/icon-1024.png` — 本技能高清头像（1024x1024，AI 生成，蓝色渐变 AI 机器人主题）。`_icon.png` 为其 512x512 缩放版，作为展示用头像；如需高清大图（海报、文档配图等），使用 `assets/icon-1024.png`。
