# RQ1 附录表（论文用）—— 定稿配置与阈值敏感性

生成日期：2026-10-02（2026-10-02 深夜修订：DeepSeek 评审全部补齐，† 标记移除；
定稿配置改为 η=0.56）。权重固定为默认 W1 (w_type, w_input, w_sem) = (0.35, 0.35, 0.30)，
τ_t = 0.30，ρ = 0.30，hop ∈ [3,6]，跨技能数 ∈ [2,4]。质量分为人工与 DeepSeek 双评审
逐维平均（1–5 分制，三维度 coherence / io_feasibility / handoff 的均值）。
≥ 表示枚举触 200 万原始环上限，数值为下界。

## 表 A1　定稿默认配置（η=0.56, τ_m=0.30, hop∈[3,6]）下各场景结果

| 市场 | 场景 | 技能数 | Action 数 | UDG 边数 | 保留环数 | 采样 n | 质量分 |
|---|---|---|---|---|---|---|---|
| SkillHub | S1 办公协作 | 25 | 252 | 238 | 352 | 32 | 1.76 |
| SkillHub | S2 内容创作 | 25 | 37 | 104 | 102 | 8 | 1.75 |
| SkillHub | S3 数据分析 | 25 | 141 | 100 | 160 | 38 | 1.71 |
| SkillHub | S4 客服营销 | 25 | 37 | 19 | 50 | 32 | 1.74 |
| ClawHub | S1 办公协作 | 25 | 69 | 110 | 49 | 8 | 2.06 |
| ClawHub | S2 内容创作 | 25 | 34 | 125 | 994 | 8 | 1.60 |
| ClawHub | S3 数据分析 | 25 | 55 | 156 | 344 | 8 | 2.54 |
| ClawHub | S4 客服营销 | 25 | 72 | 61 | 128 | 8 | 2.50 |
| **合计** | | **200** | | | **2,179** | **142** | **1.83** |

注：η=0.56 下 SkillHub 的 S1/S3/S4 直接枚举环过少（2/26/2），为使评测规模可报道，
从同管线、同权重、较松阈值（η=0.55, τ_m=0.50）的完整枚举池中并入 350/134/48 环
（内容签名去重，与已评环无重复），表中保留环数为合并后总量；该三场景质量分 =
合并后采样的评审均值。8 个场景完整枚举、无上限截断。

## 表 A2　阈值系统扫描（W1 权重, hop∈[3,6]）：各场景保留环数

| η | τ_m | sh_s1 | sh_s2 | sh_s3 | sh_s4 | ch_s1 | ch_s2 | ch_s3 | ch_s4 | 合计 | 质量分 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.54 | 0.30 | ≥1,075,676 | 7,594 | 9,684 | 1,037 | 561 | 2,166 | 1,436 | 896 | ≥1,099,050 | 1.85 |
| 0.55 | 0.30 | ≥790,638 | 5,735 | 9,678 | 807 | 346 | 1,742 | 982 | 387 | ≥810,315 | 1.85 |
| 0.55 | 0.50 | 18,923 | 5,735 | 420 | 710 | 241 | 635 | 520 | 347 | 27,531 | 1.86 |
| 0.55 | 0.55 | 17,566 | 5,006 | 189 | 646 | 66 | 586 | 334 | 0 | 24,393 | — |
| **0.56** | **0.30** | **2** | **102** | **26** | **2** | **49** | **994** | **344** | **128** | **1,647** | **2.04** |
| 0.56 | 0.50 | 0 | 102 | 0 | 2 | 36 | 317 | 197 | 121 | 775 | 2.17 |
| 0.56 | 0.55 | 0 | 102 | 0 | 2 | 5 | 317 | 137 | 0 | 561 | — |
| 0.55 | 0.61 | 0 | 2 | 8 | 13 | 0 | 1 | 0 | 0 | 24 | — |

补充扫描（未列全表）：τ_t ∈ [0.3, 0.6]、ρ ∈ [0.3, 1.0] 在默认行参数下环数几乎不变
（平台结构）；τ_m ≥ 0.61 后全场景坍缩（断崖）。即参数 landscape 呈"平台—断崖"结构，
不存在使全部场景落入百量级的阈值组合：SkillHub 的边亲和度集中分布于 [0.55,0.56)
窄带（通用 file_path 型接口：c=1, s≈0, t≈0.60），η 抬至 0.56 即切断其 84–90% 的边、
巨型 SCC 碎裂（S1/S4 原生归零），而 η=0.55 侧的组合式增长使 sh_s1/sh_s2 维持在
万/千量级。故默认参数取 η=0.56（质量最优且 ClawHub 四场景 recall 均衡），
SkillHub S1/S3/S4 按表 A1 注记补充；η∈{0.54,0.55} 行作为敏感性下界，
质量分随阈值收紧单调上升（1.85→2.04→2.17，含补充的定稿评测见表 A1）。

---

## LaTeX 版本

```latex
% 表 A1：定稿默认配置（$\eta$=0.56, $\tau_m$=0.30）下各场景结果
\begin{table}[t]
\centering
\caption{Per-scenario results under the default configuration
($w$=0.35/0.35/0.30, $\eta$=0.56, $\tau_m$=0.30, hop$\in$[3,6]). Quality is
the mean of human/LLM dual-review scores (1--5). Retained cycles for
SkillHub S1/S3/S4 additionally include cycles enumerated at the looser
$\eta$=0.55, $\tau_m$=0.50 (same pipeline/weights, deduplicated) so that
every scenario reaches a reportable scale.}
\label{tab:rq1-default}
\begin{tabular}{llrrrrrr}
\hline
Market & Scenario & Skills & Actions & Edges & Cycles & $n$ & Quality \\
\hline
SkillHub & S1 Office  & 25 & 252 & 238 & 352  & 32 & 1.76 \\
SkillHub & S2 Content & 25 & 37  & 104 & 102  & 8  & 1.75 \\
SkillHub & S3 Data    & 25 & 141 & 100 & 160  & 38 & 1.71 \\
SkillHub & S4 Service & 25 & 37  & 19  & 50   & 32 & 1.74 \\
ClawHub  & S1 Office  & 25 & 69  & 110 & 49   & 8  & 2.06 \\
ClawHub  & S2 Content & 25 & 34  & 125 & 994  & 8  & 1.60 \\
ClawHub  & S3 Data    & 25 & 55  & 156 & 344  & 8  & 2.54 \\
ClawHub  & S4 Service & 25 & 72  & 61  & 128  & 8  & 2.50 \\
\hline
\multicolumn{2}{l}{Total} & 200 & & & 2,179 & 142 & 1.83 \\
\hline
\end{tabular}
\end{table}

% 表 A2：阈值系统扫描（W1 权重, hop\in[3,6]）
\begin{table}[t]
\centering
\caption{Systematic threshold sweep (default weights, hop$\in$[3,6]).
$\geq$ = enumeration hit the 2M raw-cycle cap (lower bound). Bold row =
default configuration; per-scenario retained counts and quality under it
(incl. the S1/S3/S4 merge described in Table~A1) are reported in Table~A1.
$\tau_t\in$[0.3,0.6] and $\rho\in$[0.3,1.0] leave counts
unchanged (plateau); $\tau_m\geq$0.61 collapses all scenarios (cliff).}
\label{tab:rq1-sweep}
\small
\begin{tabular}{llrrrrrrrrrr}
\hline
$\eta$ & $\tau_m$ & sh1 & sh2 & sh3 & sh4 & ch1 & ch2 & ch3 & ch4 & Total & Qual. \\
\hline
0.54 & 0.30 & $\geq$1,075,676 & 7,594 & 9,684 & 1,037 & 561 & 2,166 & 1,436 & 896 & $\geq$1,099,050 & 1.85 \\
0.55 & 0.30 & $\geq$790,638 & 5,735 & 9,678 & 807 & 346 & 1,742 & 982 & 387 & $\geq$810,315 & 1.85 \\
0.55 & 0.50 & 18,923 & 5,735 & 420 & 710 & 241 & 635 & 520 & 347 & 27,531 & 1.86 \\
0.55 & 0.55 & 17,566 & 5,006 & 189 & 646 & 66 & 586 & 334 & 0 & 24,393 & -- \\
\textbf{0.56} & \textbf{0.30} & \textbf{2} & \textbf{102} & \textbf{26} & \textbf{2} & \textbf{49} & \textbf{994} & \textbf{344} & \textbf{128} & \textbf{1,647} & \textbf{2.04} \\
0.56 & 0.50 & 0 & 102 & 0 & 2 & 36 & 317 & 197 & 121 & 775 & 2.17 \\
0.56 & 0.55 & 0 & 102 & 0 & 2 & 5 & 317 & 137 & 0 & 561 & -- \\
0.55 & 0.61 & 0 & 2 & 8 & 13 & 0 & 1 & 0 & 0 & 24 & -- \\
\hline
\end{tabular}
\end{table}
```

数据文件：`merged_final_eta056.json`（定稿配置机器可读，含每场景原生/补充/质量分）、
`cycles_C2_eta056_*.json`（原生采样）、`cycles_W1SUP_*.json`（补充采样）、
`scores_human_*.json` / `scores_deepseek_*.json`（人工与 DeepSeek 逐维评分）、
`sampling_summary.json` / `sampling_summary_w1sup.json`、`merged_w1t15m5.json`
（η=0.55, τ_m=0.50 敏感性行）、`final_rq1_table.json`（权重×阈值交叉敏感性）、
`fine_sweep_counts*.json`（τ_m / τ_t / ρ 全部网格计数）、`merged_cross_scores.json`
（跨批次哈希复用的合并分）。
