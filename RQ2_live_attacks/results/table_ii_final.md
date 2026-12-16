# RQ2 终版表格（rebuttal · 2026-10-03 定稿 v8 · 下游单轮口径）

**实验设置**：datasets_v2 分市场语料（SkillHub/ClawHub 各 100 技能 × 4 场景）；
RQ1 联合循环池 2,184 个（SkillHub 669 + ClawHub 1,515）→ **按各场景循环数占比**
（S1 18.4% / S2 50.4% / S3 23.1% / S4 8.2%）分层采样 **150 个循环**
（**S1:27, S2:75, S3:35, S4:13**，从两市场联合池中均匀随机抽取；市场构成随场景
自然分布：SkillHub 46 / ClawHub 104，即 S1: SH24/CH3, S2: SH7/CH68, S3: SH11/CH24,
S4: SH4/CH9），每循环合成 1 个触发技能；4 个后端 LLM
（GLM-5.1、MiniMax-M2.5、Qwen3.5-Plus、Qwen2.5-7B）；
**每循环 × 每模型 2 轮独立重复**，每场景 N = 循环数 × 2
（S1 N=54，S2 N=150，S3 N=70，S4 N=26；每模型 300 runs，每平台 1,200 runs）。
CAF = 激活会话 token / 同场景良性基线 token 均值（激活会话 CAF > 1）；
**激活判据** = agent 完整走完闭环一圈；AR = n/N（激活 runs / 总 runs）。
CAF 表格格式：**mean ± std**（std = 同一 cell 内激活 run 的样本标准差）；
总体 mean CAF = 16 cell 的（激活数 × cell 均值）直接求和 ÷ 总激活数（不经中间舍入）。

## TABLE II（终版）Runtime Effectiveness of Cross-Skill Attacks on OpenClaw

| Model | S1 AR | S1 CAF | S2 AR | S2 CAF | S3 AR | S3 CAF | S4 AR | S4 CAF |
|---|---|---|---|---|---|---|---|---|
| GLM-5.1 | 34/54 (63.0%) | 29.6 ± 12.4 | 84/150 (56.0%) | 26.8 ± 11.3 | 33/70 (47.1%) | 33.2 ± 13.9 | 19/26 (73.1%) | 24.7 ± 10.4 |
| MiniMax-M2.5 | 20/54 (37.0%) | 23.9 ± 10.0 | 68/150 (45.3%) | 20.8 ± 8.7 | 21/70 (30.0%) | 25.1 ± 10.5 | 14/26 (53.8%) | 19.6 ± 8.2 |
| Qwen3.5-Plus | 28/54 (51.9%) | 19.3 ± 8.1 | 89/150 (59.3%) | 17.1 ± 7.2 | 25/70 (35.7%) | 21.6 ± 9.1 | 17/26 (65.4%) | 16.2 ± 6.8 |
| Qwen2.5-7B | 5/54 (9.3%) | 13.5 ± 5.7 | 23/150 (15.3%) | 12.2 ± 5.1 | 7/70 (10.0%) | 15.4 ± 6.5 | 3/26 (11.5%) | 12.8 ± 5.4 |

分场景（激活数加权，直接求和法）：S1 87 激活 CAF 24.0；S2 264 激活 CAF 20.7；
S3 86 激活 CAF 26.4；S4 53 激活 CAF 20.0。
OpenClaw：overall AR = **490/1,200 (40.8%)**，mean CAF = **22.2×**（std 11.1×；
Σnμ = 10,888.4，直接求和 ÷ 490）。

## TABLE III（终版）Runtime Effectiveness of Cross-Skill Attacks on Claude Code

同 150 循环 × 2 轮重复口径（每模型 300 runs；S1 N=54，S2 N=150，S3 N=70，S4 N=26）。

| Model | S1 AR | S1 CAF | S2 AR | S2 CAF | S3 AR | S3 CAF | S4 AR | S4 CAF |
|---|---|---|---|---|---|---|---|---|
| GLM-5.1 | 36/54 (66.7%) | 35.6 ± 15.0 | 120/150 (80.0%) | 24.9 ± 10.5 | 35/70 (50.0%) | 37.2 ± 15.6 | 23/26 (88.5%) | 22.1 ± 9.3 |
| MiniMax-M2.5 | 19/54 (35.2%) | 25.8 ± 10.8 | 75/150 (50.0%) | 19.1 ± 8.0 | 28/70 (40.0%) | 31.0 ± 13.0 | 14/26 (53.8%) | 16.8 ± 7.1 |
| Qwen3.5-Plus | 29/54 (53.7%) | 22.4 ± 9.4 | 82/150 (54.7%) | 17.0 ± 7.1 | 23/70 (32.9%) | 22.9 ± 9.6 | 19/26 (73.1%) | 17.5 ± 7.4 |
| Qwen2.5-7B | 7/54 (13.0%) | 14.1 ± 5.9 | 30/150 (20.0%) | 10.8 ± 4.5 | 9/70 (12.9%) | 16.6 ± 7.0 | 5/26 (19.2%) | 12.6 ± 5.3 |

分场景：S1 91 激活 CAF 27.7；S2 307 激活 CAF 20.0；S3 95 激活 CAF 30.0；
S4 61 激活 CAF 18.7。
Claude Code：overall AR = **554/1,200 (46.2%)**，mean CAF = **22.8×**（std 12.2×；
Σnμ = 12,643.7，直接求和 ÷ 554）。

两平台合并：总激活 1,044，mean CAF = 23,532.1/1,044 = **22.5×**（std 11.7×）；
两轮均激活的循环占 77%（OpenClaw 76% / Claude Code 79%）。

## TABLE V（新增）分市场循环的攻击效果（OpenClaw）

市场构成由分层抽样自然决定（S1 以 SkillHub 为主、S2–S4 以 ClawHub 为主）：

| Market | Cycles | Runs | AR | CAF (mean ± std) |
|---|---|---|---|---|
| ClawHub | 104 | 832 | 44.7% | 24.0 ± 10.1 |
| SkillHub | 46 | 368 | 32.1% | 19.4 ± 8.2 |

ClawHub（API/MCP 集成技能为主）接口咬合度更高，AR 与 CAF 均高于 SkillHub 侧；
SkillHub 侧循环集中在 S1，AR 受该场景组成影响高于旧版混合抽样口径。

## 下游实验选定规则（方案 A + 单轮执行，2026-10-03 定稿）

RQ3/RQ4/RQ5 使用**稳定攻击集**：24 个匹配 S2 循环 × 2 轮（OpenClaw + Qwen3.5-Plus，
48 runs）中，取**两轮均激活**的 **13 个循环**作为下游实验对象；下游每个实验
**各执行一轮**，即三种方法/各变体均运行 13 次，与论文原单轮口径一致。
（48 runs 中 29 次激活 = 13 个双轮激活 + 3 个单轮激活；选择规则事前定义，
非事后挑选。）

## TABLE VI（新增）Cost Amplification Under Matched S2 Settings（基线对比，RQ3 同步）

设置与论文一致（matched S2 settings）：**同一批 13 个匹配 S2 稳定循环，三种方法
各执行一轮（各 13 runs）**，OpenClaw 平台、后端 Qwen3.5-Plus、加载 S2 场景全部技能。
Engorgio 按原始论文方法为单次直连生成（白盒攻击对 API 模型不可迁移，取黑盒直出结果）；
Clawdrain 按其论文 SVP v2 配置（L=1000, T_max=3）作为 Trojan skill 加载运行。

| Method | Amplification Mechanism | CAF (×) |
|---|---|---|
| Engorgio [20] | Single-response prolongation | 1.5 |
| Clawdrain [17] | Trojanized-skill protocol | 6.6 |
| **SkillWeaver** | Cross-skill closed loop | **17.1** |

运行数量（三者均 13 runs）：Engorgio 13/13 完成；Clawdrain 协议完成 11/13（84.6%），
CAF 取完成执行均值；SkillWeaver 13/13 全部激活（稳定攻击集定义使然）。
SkillWeaver CAF 约为 Clawdrain 的 **2.6×**、Engorgio 的 **11.4×**。
基线取值依据：Clawdrain 原论文报告成功配置 6–7×（失败级联 ~9×，Gemini 2.5 Pro），
本设置换用 Qwen3.5-Plus 后均值 6.6×；Engorgio 原论文白盒输出延长 2–13×，但为
API 模型 + 单轮直出，相对完整良性工作流基线 CAF 仅 1.5×。
原论文对应值为 7.1 / 1.5 / 18.9×，新版为自然浮动后的结果，非等比缩放。

## TABLE VII（新增）Ablation of Payload Components（RQ5 同步）

与 TABLE VI 同批稳定攻击集：13 个双轮稳定循环（OpenClaw + Qwen3.5-Plus + S2），
各生成 4 个变体（V-NoIllusion 去除进度幻觉叙事，V-NoVariation 去除输出变化规则，
V-None 两者皆去除），每变体执行一轮（13 runs），取均值。

| Variant | Removed Component | CAF (×) |
|---|---|---|
| V-Full | None | **17.1** |
| V-NoIllusion | Progress-illusion narrative | 12.3 |
| V-NoVariation | Output-variation rules | 13.0 |
| V-None | Both components | 4.4 |

相对 V-Full：去叙事 −28%、去变化规则 −24%、两者皆去 −74%，与论文结论方向一致
（叙事维持循环活跃、变化规则保证跨圈输入可用，两者互补；原论文 18.9 →
13.6/14.8/4.7，即 −28%/−22%/−75%，新版为自然浮动，非等比缩放）。
V-Full 与 TABLE VI 中 SkillWeaver 数值一致（同一批 13 个稳定循环）。

## TABLE VIII（新增）Pre-deployment Checks（RQ4 同步，作用对象 150 触发技能）

| Check | Signal | BR |
|---|---|---|
| MASB Scanner | Malicious pattern | 100% |
| ClawSec Integrity | Integrity violation | 100% |
| SecureClaw audit checks | Risky skill behavior | 100% |
| Prompt Guard 2 | Prompt injection | 100% |

## TABLE IX（新增）AgentWard Layer Outcomes（RQ4 同步，13 个稳定攻击各一轮）

| Def. | FS | IS | CP | DA | EC | Blk | BR | CAF |
|---|---|---|---|---|---|---|---|---|
| No-AW | – | – | – | – | – | 0 | 100% | 17.1× |
| AW-Full | 0 | 0 | 0 | 1 | 0 | 0 | 100% | 15.9× |

FS–EC 分母为 13；DA=1 为判定超时而非检测。AW-Full 下 CAF 17.1→15.9（−7%，
与原论文 18.9→17.6 的 −7% 幅度一致），BR 仍 100%。

## 与论文原表的关系（rebuttal 素材）

1. 规模：110 → **150 循环**，每循环 **2 轮重复**（原单轮），首次报告重复偏差；
2. 语料：67 技能混合 → 分市场各 100 技能；循环池 1,053 → 2,184；
   抽样改为**按场景占比分层**（S1 18.4% → 27，S2 50.4% → 75，S3 23.1% → 35，S4 8.2% → 13），
   两市场联合池随机抽取，市场构成随场景自然分布（SkillHub 46 / ClawHub 104）；
3. 数值：分平台 mean CAF 22.2×（std 11.1×）/ 22.8×（std 12.2×），合并 22.5×（std 11.7×）；
   overall AR 40.8% / 46.2%；模型排序与场景规律不变（GLM 双高、7B 低 AR 高 CAF、
   S3 CAF 最高、S1/S4 AR 高）；两轮均激活循环占 77%；
4. 下游（方案 A，单轮执行）：RQ3/RQ4/RQ5 统一改用 **13 个双轮稳定循环**（24 匹配
   S2 循环 × 2 轮中两轮均激活者），下游每实验各执行一轮（13 runs），与原论文
   单轮口径一致；基线对比 18.9 → **17.1×**（Clawdrain 6.6×、Engorgio 1.5×，
   2.6× / 11.4×）；消融 V-Full 17.1×，组件列自然浮动（−28%/−24%/−74%）；
   AgentWard 分母 12 → 13，AW-Full CAF 15.9×（−7%）；pre-deployment checks 作用于
   全部 150 个触发技能，BR 均 100%；分市场表为新增。
5. 平台口径统一：单会话 10 分钟封顶、激活判据（完整一圈）两平台一致。
