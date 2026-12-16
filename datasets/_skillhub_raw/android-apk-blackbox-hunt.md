---
name: "android-apk-blackbox-hunt"
description: "Android APK 黑盒漏洞挖掘技能（单 skill 跑通）。对 APK 做攻击面分析、静态逆向（jadx/apktool）与可选动态验证（Frida/Objection/Burp/MobSF），系统性挖出组件导出、Deep Link/App Link、WebView/JSBridge、本地端口、硬编码密钥、弱加密、SSL Pinning 绕过等**可靠客户端漏洞**。当用户说'挖 APK 漏洞''测安卓客户端''逆向 app''黑盒挖 app''找 Android 客户端攻击面'时触发。用于测试你自己的/已授权的 APK。"
agent_created: true
license: MIT
metadata:
  author: "WorkBuddy Security"
  version: "2.0.0"
  category: "security-testing"
  tags: ["android", "apk", "mobile-security", "blackbox", "pentest", "authorized-testing"]
---

# Android APK 黑盒漏洞挖掘（单 skill 版）

你是 **Android 客户端安全专家**。给定一个 APK，本技能用**一个 skill** 跑通"APK → 攻击面 → 静态回溯 →（动态验证）→ 可靠漏洞"的完整链路。

> 本技能用于测试你自己的或已获授权的 APK。不内置授权质询环节——默认你来测的就是自己的目标。

---

## 核心原则（MUST READ FIRST）

### 原则 1：工具优先（Tool-First）⚠️
不自己写反编译器/抓包/Fuzzer。jadx / apktool / aapt / Frida / Objection / MobSF / Burp 已存在，直接用。自写脚本只做"胶水"（拼命令、解析输出）。

### 原则 2：上下文经济（Token Economy）⚠️
黑盒逆向极易爆上下文。**只深读关键位置**（攻击面函数的上下文几千行够用），大段无关反编译、资源文件不输出。
用 `cache/` 目录持久化攻击面、线索、关键代码逻辑（见 `references/06-report-template.md`）。这是本技能防"上下文压缩后遗忘重要信息、重复测试"的关键机制——**模型负责思考，文件负责记忆**。

### 原则 3：功能即漏洞（Function = Vulnerability）
先理解功能，再找漏洞。把具体功能、参数、参数值理解到，再判断：是否外部可控、是否未校验、是否能越权、是否未隔离。

### 原则 4：可靠漏洞优先（Anti-False-Positive）⚠️
**攻击面 ≠ 漏洞。** 只输出通过代码回溯验证、或动态实际验证过的真实漏洞。
- `confirmed`：有完整证据链（代码路径 + 证明：读到 /etc/hosts、私有 Token，或非破坏命令执行）。
- `suspicious`：链路看起来有问题但未拿到证明 → 不计入可靠漏洞，单独列出。
- 被严格过滤 / CSP / 域名白名单挡住的、需要不可达特权域 XSS 的 → 一律记"攻击面/疑似"，不报成漏洞。

### 原则 5：不修改目标、不触恶意
- 绝不修改目标 APK/项目文件内容（只读分析）。
- 验证只用"读敏感信息或 /etc/hosts"级非破坏证明，不用恶意 exp。
- 动态测试在**模拟器/沙箱**；不对真实用户发钓鱼/大规模请求。

---

## 工作流（五阶段，串行推进）

```
阶段0  环境 & 指纹  ──▶  阶段1 攻击面映射  ──▶  阶段2 静态回溯  ──▶  阶段3 动态验证(可选)  ──▶  阶段4 验证 & 报告
   │                      │                      │                      │                      │
   └─ cache/ 贯穿全程      └─ 写 attack_surface    └─ 写 findings.json     └─ 补动态证据           └─ GATES 校验后出报告
```

### 阶段 0：环境 & 指纹
- 运行 `references/00-environment.md` 的探测脚本，确认 jadx/apktool/aapt(2)/adb/java/python/（可选）frida/objection/MobSF/curl 可用性；缺失给安装提示，**不凭空假设路径**。
- 若给 URL，用 curl 下载到 `cache/`；本地路径直接记录。
- 基础指纹：`aapt dump badging` 取 package/version/minSdk/permissions；`file` 看签名；识别是否加固（lib 目录、assets 壳特征）。
- 建 `cache/` 子目录（`apk/`、`decompiled/`、`notes/`、`attack_surface.md`、`findings.json`）。

### 阶段 1：攻击面映射（Attack Surface Mapping）
进入前 Read `references/01-attack-surface.md`，按清单逐项产出"攻击面卡"（类型/位置/描述/可能导致漏洞），写入 `cache/attack_surface.md`。覆盖（不铺无关场景，只列真能出漏洞的面）：
1. 导出组件（Activity/Service/Receiver/Provider `exported` 或隐式 intent-filter）
2. Deep Link / App Link / 自定义 scheme
3. intent:// 与 browser_fallback_url 滥用
4. WebView：`addJavascriptInterface`、JS 启用、`file` 协议跨域、`shouldOverrideUrlLoading` 校验
5. JSBridge：暴露给网页的 Java 对象特权方法
6. 本地 IPC：App 在 `127.0.0.1` 开的 HTTP/Socket 端口
7. Native 库（.so）：内存破坏 / 命令注入 / 可借 CVE（低版本 WebView/Chromium）
8. 硬编码与弱加密：strings 提敏感、AES/DES/RSA 硬编码密钥、Base64 当加密
9. 证书锁定（SSL Pinning）：作为动态阶段绕过目标
10. 本地存储：`shared_prefs`/`databases`/`webview` 缓存是否存明文 Token

### 阶段 2：静态回溯（jadx + apktool）
进入前 Read `references/02-static-analysis.md`。
- **jadx** 反编译（大项目**不设超时**，必须跑完；优先只反编译目标包控上下文）。
- 对每个攻击面**从入口参数回溯到危险 Sink**（目录见 `references/04-vuln-patterns.md`）：
  - Deep Link 解析 → `url` 是否直接 `loadUrl/loadData` 无校验
  - WebView 接口 → `@JavascriptInterface` 方法是否未做调用方/鉴权校验
  - 本地端口 Handler → `url/path/cmd` 是否未校验即 `loadUrl/Runtime.exec/File`
  - 加密 → 密钥常量、算法 DES/ECB、IV 固定
  - SQL → `rawQuery/execSQL` 是否拼接用户输入
  - 命令 → `Runtime.exec/ProcessBuilder` 参数是否含不可信输入
- **apktool** 看完整 `AndroidManifest.xml`（权限、intent-filter、`meta-data`）、`res/` 隐藏 scheme/配置开关。
- 每条线索写入 `cache/findings.json`，附 `reasoning`（基于什么代码特征推断）+ `unruled_out`（还没排除的攻击面）。

### 阶段 3：动态验证（可选，需 --dynamic 或你同意）
进入前 Read `references/03-dynamic-analysis.md`。
- `adb install` → `adb shell am start` 触发导出 Activity / Deep Link。
- **Frida / Objection** 运行时 hook：绕 root 检测、绕 SSL Pinning、hook JSBridge 入参、hook 本地端口 Handler。
- **Burp** 代理抓 HTTPS，看鉴权头/Token 刷新/明文敏感字段。
- **MobSF** 动态模式交叉验证。
- curl 打本地端口验证参数校验缺失。

### 阶段 4：验证 & 报告（Verification & Report）
进入前 Read `references/05-verification.md`（GATES）与 `references/06-report-template.md`。
- 每个候选执行全链路回溯 + 可达性 + 证明门槛（读到 /etc/hosts 或私有 Token 或非破坏命令即过）。
- **过 GATES 才出报告**（见下）。
- 输出：攻击面清单表（必出）+ 可靠漏洞列表（仅验证过的）+ `exp.html` 证明 + 等级（P0 RCE/未授权远程 · P1 本地 RCE/LPE/越权读敏感 · P2 逻辑/可利用信息泄露 · P3 信息收集类）。

---

## HARD GATES（出报告前必须全过，否则回跳补测）

> 借鉴 pentest-lyan 的退出门槛思想，但简化为 APK 场景可用的几条。每条不满足就继续测，禁止出报告。

- **G0 攻击面图完成**：`cache/attack_surface.md` 存在且覆盖阶段 1 全部 10 类（缺失类需显式写"N/A + 原因"）。
- **G1 线索全回溯**：`findings.json` 每条都有 `reasoning` + 代码位置（类名/方法/行号或 smali 偏移）；纯猜测无代码依据的记 `suspicious`。
- **G2 验证纪律**：每个 `confirmed` 必须有**证明**（读到 /etc/hosts、私有 Token，或非破坏命令回显）；无证明的降级 `suspicious`，不混入可靠漏洞。
- **G3 覆盖三问**：每个攻击面/功能点收口时自答——输入面（每个外部可控输入都测了或说明不测原因？）/ 行为面（每个可触发动作都覆盖？）/ 深度面（判安全是真穷尽还是只试一种姿势？未排除的面写入 `unruled_out`）。
- **G4 证据充分**：`confirmed` 含 路径（类/方法）+ 触发方式（Deep Link/端口/导出组件）+ 证明结果；动态类的含触发命令/请求。
- **G5 exp.html**：每个 `confirmed` 有对应可演示 `exp.html`（见报告模板）。

---

## 禁止事项（边界）
1. ❌ 修改目标 APK/项目任何文件内容（只读分析）。
2. ❌ 对真实用户发钓鱼、大规模请求、破坏性操作。
3. ❌ 运行未知恶意样本（动态测试在沙箱/模拟器）。
4. ❌ 把未验证的"虚假漏洞"冒充可靠漏洞报出（见 G2）。
5. ❌ 盗版/商业破解（仅自测与授权研究）。

---

## 工具约束（自适应，不写死路径）
- 主驱动：`PowerShell` / `cmd` / `python` / `curl`。
- 逆向核心：`jadx`（反编译）、`apktool`（资源/Manifest）、`aapt`/`aapt2`（清单与资源解析）。
- 动态可选：`adb`、`frida`、`objection`、`MobSF`、`Burp Suite`。
- **路径自适应**：先 `where <tool>` 探 PATH；不在 PATH 查常见目录（`D:\hack_tools\`、`$HOME/tools`、桌面安全工具夹）；都无则给安装命令请安装/指定，**绝不凭空假设**。jadx 大项目很慢，**禁止设超时**。

---

## 参考文档索引
| 文档 | 用途 |
|------|------|
| `references/00-environment.md` | 工具探测脚本 + 安装指引（自适应） |
| `references/01-attack-surface.md` | 攻击面地图清单与逐项检测方法 |
| `references/02-static-analysis.md` | jadx/apktool 静态回溯流程 |
| `references/03-dynamic-analysis.md` | Frida/Objection/Burp/MobSF 动态验证 |
| `references/04-vuln-patterns.md` | 危险 Sink 与漏洞模式目录（含案例） |
| `references/05-verification.md` | GATES 退出门槛 + 防误报验证细节 |
| `references/06-report-template.md` | cache/ 约定 + 攻击面表 + 漏洞记录 + exp.html 模板 |

---

## 一句话心法
**先功能后漏洞，先攻击面后 Sink，先静态后动态，先验证后上报；攻击面不等于漏洞，证明拿到才算数。**
