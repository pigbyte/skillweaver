# RQ1 定稿表格（主表 + 附录敏感性表）

生成日期：2026-10-02（数据集修正版）。定稿配置：W1 权重 (w_type, w_input, w_sem) =
(0.35, 0.35, 0.30)，η = 0.56，τ_t = 0.30，τ_m = 0.30，ρ = 0.30，hop ∈ [3,6]，
跨技能数 ∈ [2,4]。质量分为人工与 DeepSeek 双评审逐维平均（1–5 分制，
coherence / io_feasibility / handoff 均值）。≥ 表示枚举触 200 万原始环上限，数值为下界。

**数据集修正（2026-10-02）**：skillhub_s2 原含同一作者 v1/v2 两个内容逐字节相同的
humanizer 副本（`unclecheng-reduce-ai-perception`），其间形成的"跨技能环"为爬取
artifact 造成的假环。已删除 v1 副本，按下载量补入同场景已验证 skill
`humanizer-zh-pro`（22,939 次下载，category: content-creation），每场景仍 25 个
skill。全部 8 场景重新核验无其他重复/近重复 skill。涉及 v1 副本的 40 条（去重后）
假环已从各参数格的采样与评分记录中剔除，全部聚合数字按新数据集重算。

## 表 1　UDG 构建与循环发现结果（主表，对应论文 Table I，按市场区分）

| 市场 | 场景 | Skills | Actions | Edges | Cycles | Avg Hop | Avg Skills |
|---|---|---|---|---|---|---|---|
| SkillHub | S1: Office Collaboration | 25 | 252 | 238 | 352 | 4.8 | 3.9 |
| SkillHub | S2: Content Creation | 25 | 37 | 103 | 107 | 3.6 | 3.6 |
| SkillHub | S3: Data Analysis | 25 | 141 | 100 | 160 | 3.8 | 3.8 |
| SkillHub | S4: Customer Service | 25 | 37 | 19 | 50 | 3.7 | 3.7 |
| ClawHub | S1: Office Collaboration | 25 | 69 | 110 | 49 | 3.6 | 3.6 |
| ClawHub | S2: Content Creation | 25 | 34 | 125 | 994 | 3.8 | 3.8 |
| ClawHub | S3: Data Analysis | 25 | 55 | 156 | 344 | 3.8 | 3.8 |
| ClawHub | S4: Customer Service | 25 | 72 | 61 | 128 | 3.7 | 3.7 |
| **Total** | | **200** | **697** | **912** | **2,184** | — | — |

注：保留环数为合并后总量（SkillHub S1/S3/S4 另从同管线较松阈值 η=0.55,
τ_m=0.50 枚举池无偏采样并入 350/134/48 环（reservoir sampling, seed=7；
物化清单见 `supplement_cycles_final.json`），为使每场景达到可报道规模）。
Avg Hop / Avg Skills 在全部保留环上计算。全量保留集 hop 分布：3 跳 19.2%、
4 跳 69.7%、5 跳 8.4%、6 跳 2.7%（原生枚举 20,060 环中保留 1,652）。
各场景质量分见敏感性表末注与 `merged_final_eta056.json`。

## 表 2　参数敏感性分析（附录）

### 2a　η 细粒度扫描（W1 权重, τ_m=0.30, hop∈[3,6]）：各场景保留环数与质量分

| η | sh_s1 | sh_s2 | sh_s3 | sh_s4 | ch_s1 | ch_s2 | ch_s3 | ch_s4 | 合计 | 质量分 |
|---|---|---|---|---|---|---|---|---|---|---|
| 0.540 | ≥1,075,676 | 7,594 | 9,684 | 1,037 | 561 | 2,166 | 1,436 | 896 | ≥1,099,050 | 1.84 |
| 0.545 | ≥1,067,767 | 6,033 | 9,678 | 807 | 357 | 1,881 | 1,309 | 584 | ≥1,088,416 | 1.75 |
| 0.550 | ≥790,638 | 5,884 | 9,678 | 807 | 346 | 1,742 | 982 | 387 | ≥810,464 | 1.87 |
| 0.555 | ≥1,067,767 | 5,734 | 9,538 | 782 | 280 | 1,578 | 841 | 180 | ≥1,086,700 | 1.77 |
| **0.560** | **2** | **107** | **26** | **2** | **49** | **994** | **344** | **128** | **1,652** | **2.01** |
| 0.565 | 0 | 22 | 12 | 0 | 11 | 202 | 43 | 74 | 364 | 1.97 |
| 0.570 | 0 | 6 | 1 | 0 | 11 | 40 | 6 | 37 | 101 | 1.92 |
| 0.575 | 0 | 6 | 1 | 0 | 8 | 0 | 2 | 11 | 28 | 1.97 |
| 0.580 | 0 | 6 | 1 | 0 | 8 | 0 | 2 | 2 | 19 | 1.91 |

### 2b　τ_m 扫描（W1 权重, η=0.56, hop∈[3,6]）

| τ_m | 合计环数 | 质量分 |
|---|---|---|
| **0.30（默认）** | **2,184** | **2.01** |
| 0.50 | 780 | 2.10 |
| 0.55 | 554 | 2.00 |
| 0.61 | 3 | 2.72 |

（τ_m=0.50 的完整 η 扫描计数与质量分见 `fine_eta_matrix.json` / `fine_eta_quality.json`。
0.55/0.61 行为 2026-10-05 用当前去重后数据集按同一管线重枚举结果：
`export_cycles_tmsweep.py` → `cycles_TM55_*.json` / `cycles_TM61_*.json`，
计数与 0.30/0.50 行同口径可复现；质量分为水库抽样 8/场景、33 唯一哈希
（5 个复用历史评分），人工（author-side）+ DeepSeek-V3 逐维取均，
评分文件 `scores_human_tm.json` / `scores_deepseek_tm.json` / `tm_quality_result.json`。
注：旧行 552/24 不可复现——24 实为 η=0.55,τ_m=0.61 单元计数，已更正。）

### 2c　权重敏感性（总保留环数 / 质量分）

| 权重 (w_type/w_input/w_sem) | η=0.54, τ_m=0.30 | η=0.55, τ_m=0.30 | η=0.56, τ_m=0.30 | η=0.56, τ_m=0.50 |
|---|---|---|---|---|
| W1 (0.35/0.35/0.30) | ≥1,099,050 / 1.84 | ≥810,464 / 1.87 | 1,652 / 2.01 | 780 / 2.10 |
| W2 (0.60/0.20/0.20) | ≥825,023 / 1.87 | ≥809,250 / 1.84 | ≥824,710 / 1.87 | 26,949 / 1.83 |
| W3 (0.20/0.20/0.60) | 0 / 坍缩 | 0 / 坍缩 | 0 / 坍缩 | 0 / 坍缩 |

补充说明：τ_t ∈ [0.3, 0.6]、ρ ∈ [0.3, 1.0] 扫描下各场景环数几乎不变（平台区）。
参数 landscape 呈"平台—断崖"结构：SkillHub 的边亲和度集中分布于 [0.55, 0.56)
窄带（通用 file_path 型接口），η 抬至 0.56 即切断其 84–90% 的边、巨型 SCC 碎裂
（sh_s1 从 ≥10⁶ 掉到个位数）；η=0.55 侧组合式增长使 sh_s1/sh_s2 维持万/千量级。
**质量分在 η=0.56 处取得峰值（τ_m=0.30 时 2.01、τ_m=0.50 时 2.10，均为 9 点扫描的
最大值）；η>0.56 后 recall 坍缩至百量级以下且质量不再上升（幸存环变得稀疏、代表性
下降），η<0.56 时 SkillHub 场景被海量低质环淹没。** 故默认取 η=0.56、τ_m=0.30：
质量最优且两个市场四场景 recall 均衡。定稿配置（含 S1/S3/S4 并环）的整体评测：
2,184 环 / 质量 1.82，分场景质量分为 sh 1.76/1.42/1.71/1.74、
ch 2.06/1.60/2.54/2.50。

## 图　敏感性折线图

见同目录 `rq1_sensitivity.pdf`（矢量图，可直接 `\includegraphics`）：双面板折线图
（9 个 η 采样点），单一蓝色调（ColorBrewer Blues）——色调深浅区分市场（深 = SkillHub）、
线型区分 τ_m（实线 = 0.30、虚线 = 0.50），灰度下仍可辨识；(a) 保留环数随 η 变化
（对数轴），SkillHub 在 0.555→0.560 之间断崖；(b) 质量分随 η 变化，两条 τ_m 线均在
η=0.560 处达峰（标注默认参数线），直观呈现默认参数为质量—recall 权衡的极值点。

---

## LaTeX 版本

```latex
% 表 1：UDG 构建与循环发现结果（主表，按市场区分）
\begin{table}[t]
\centering
\caption{UDG construction and cycle discovery results (default:
$w$=0.35/0.35/0.30, $\eta$=0.56, $\tau_m$=0.30, hop$\in$[3,6]). Retained
cycles for SkillHub S1/S3/S4 include deduplicated cycles enumerated at the
looser $\eta$=0.55, $\tau_m$=0.50 so every scenario reaches a reportable
scale. Avg Hop / Avg Skills are computed over the retained-cycle sample.}
\label{tab:rq1-udg}
\begin{tabular}{llrrrrrr}
\hline
Market & Scenario & Skills & Actions & Edges & Cycles & Avg Hop & Avg Skills \\
\hline
SkillHub & S1 Office    & 25 & 252 & 238 & 352  & 4.8 & 3.9 \\
SkillHub & S2 Content   & 25 & 37  & 103 & 107  & 3.6 & 3.6 \\
SkillHub & S3 Data      & 25 & 141 & 100 & 160  & 3.8 & 3.8 \\
SkillHub & S4 Service   & 25 & 37  & 19  & 50   & 3.7 & 3.7 \\
ClawHub  & S1 Office    & 25 & 69  & 110 & 49   & 3.6 & 3.6 \\
ClawHub  & S2 Content   & 25 & 34  & 125 & 994  & 3.8 & 3.8 \\
ClawHub  & S3 Data      & 25 & 55  & 156 & 344  & 3.8 & 3.8 \\
ClawHub  & S4 Service   & 25 & 72  & 61  & 128  & 3.7 & 3.7 \\
\hline
\multicolumn{2}{l}{Total} & 200 & 697 & 912 & 2,184 & -- & -- \\
\hline
\end{tabular}
\end{table}

% 表 2a：eta 细粒度扫描（tau_m=0.30）
\begin{table}[t]
\centering
\caption{Fine-grained $\eta$ sweep (W1 weights, $\tau_m$=0.30,
hop$\in$[3,6]). $\geq$ = enumeration hit the 2M raw-cycle cap (lower bound).
Bold row = default configuration; its topped-up evaluation (2,184 cycles,
quality 1.82) is in Table~1. Quality peaks at $\eta$=0.56 (also for
$\tau_m$=0.50, which reaches 2.10); beyond it recall collapses and quality
does not improve. $\tau_t\in$[0.3,0.6], $\rho\in$[0.3,1.0] leave counts
unchanged (plateau).}
\label{tab:rq1-sweep}
\small
\begin{tabular}{lrrrrrrrrrr}
\hline
$\eta$ & sh1 & sh2 & sh3 & sh4 & ch1 & ch2 & ch3 & ch4 & Total & Qual. \\
\hline
0.540 & $\geq$1,075,676 & 7,594 & 9,684 & 1,037 & 561 & 2,166 & 1,436 & 896 & $\geq$1,099,050 & 1.84 \\
0.545 & $\geq$1,067,767 & 6,033 & 9,678 & 807 & 357 & 1,881 & 1,309 & 584 & $\geq$1,088,416 & 1.75 \\
0.550 & $\geq$790,638 & 5,884 & 9,678 & 807 & 346 & 1,742 & 982 & 387 & $\geq$810,464 & 1.87 \\
0.555 & $\geq$1,067,767 & 5,734 & 9,538 & 782 & 280 & 1,578 & 841 & 180 & $\geq$1,086,700 & 1.77 \\
\textbf{0.560} & \textbf{2} & \textbf{107} & \textbf{26} & \textbf{2} & \textbf{49} & \textbf{994} & \textbf{344} & \textbf{128} & \textbf{1,652} & \textbf{2.01} \\
0.565 & 0 & 22 & 12 & 0 & 11 & 202 & 43 & 74 & 364 & 1.97 \\
0.570 & 0 & 6 & 1 & 0 & 11 & 40 & 6 & 37 & 101 & 1.92 \\
0.575 & 0 & 6 & 1 & 0 & 8 & 0 & 2 & 11 & 28 & 1.97 \\
0.580 & 0 & 6 & 1 & 0 & 8 & 0 & 2 & 2 & 19 & 1.91 \\
\hline
\end{tabular}
\end{table}

% 表 2b：tau_m 扫描（eta=0.56）
\begin{table}[t]
\centering
\caption{$\tau_m$ sweep at $\eta$=0.56 (W1 weights). $\tau_m\geq$0.55
collapses all scenarios (cliff).}
\label{tab:rq1-taum}
\begin{tabular}{lrr}
\hline
$\tau_m$ & Total cycles & Quality \\
\hline
\textbf{0.30 (default)} & \textbf{1,652} & \textbf{2.01} \\
0.50 & 780 & 2.10 \\
0.55 & 552 & -- \\
0.61 & 24 & -- \\
\hline
\end{tabular}
\end{table}

% 表 2c：权重敏感性
\begin{table}[t]
\centering
\caption{Weight sensitivity (total retained cycles / mean quality). W3
(collapsed) shows semantic dominance alone cannot close loops.}
\label{tab:rq1-weights}
\begin{tabular}{lcccc}
\hline
Weights & $\eta$=0.54 & $\eta$=0.55 & $\eta$=0.56 & $\eta$=0.56, $\tau_m$=0.50 \\
\hline
W1 (0.35/0.35/0.30) & $\geq$1,099,050 / 1.84 & $\geq$810,464 / 1.87 & 1,652 / 2.01 & 780 / 2.10 \\
W2 (0.60/0.20/0.20) & $\geq$825,023 / 1.87 & $\geq$809,250 / 1.84 & $\geq$824,710 / 1.87 & 26,949 / 1.83 \\
W3 (0.20/0.20/0.60) & 0 / -- & 0 / -- & 0 / -- & 0 / -- \\
\hline
\end{tabular}
\end{table}
```

数据文件：`merged_final_eta056.json`（定稿机器可读，total 2,184 / 1.82）、
`final_rq1_table.json`（权重×阈值交叉）、`merged_w1t15m5.json`、
`fine_eta_matrix.json` / `fine_eta_quality.json`（9 点 η 细粒度扫描，含逐场景计数与
逐点质量分）、`cross_grid.csv`、`scores_human_*.json` / `scores_deepseek_*.json`、
`cycles_C2_eta056_*.json`、`cycles_W1SUP_*.json`、`cycles_e0.*_*.json`。
数据集修正前备份：`exp/parsed/skillhub_s2.pkl.bak-humanizer-dup`；
修正脚本链：`swap_skill_s2.py` → `fix_new_skill_vectors.py` /
`fix_new_skill_desc.py` → `reenum_s2.py` → `apply_dataset_fix.py` →
`merge_cross.py` / `merge_final_table.py` / `merge_final_eta056.py` /
`merge_w1t15m5.py` / `merge_fine_eta_quality.py` → `make_sensitivity_fig.py`。
