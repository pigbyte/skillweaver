# SkillWeaver — WWW 2027 实验代码与数据（按 RQ 组织）

本目录整合了 SkillWeaver 当前 WWW 2027 投稿版（`论文/sp2027_rcisg.tex`）对应的实验代码与数据，按论文 RQ 分目录组织。

> 由原 `skillweaver实验/` 与 `Kimi_Agent_循环检测与优化/rci-sg/` 合并整理而来。
> ICSE 旧版（67 skills / 1,053 cycles / 110 cycles / η=0.44）的数据与脚本已删除；
> 旧仓库的 `.git` 历史单独留档在 `D:\论文\2skillweaver\_archive\Kimi_Agent_rci-sg.git`。

## 当前论文统一口径（以 `论文/sp2027_rcisg.tex` 为准）

| 项 | 值 |
|---|---|
| 语料 | 200 skills = SkillHub 100 + ClawHub 100（4 场景 × 25） |
| RQ1 | 697 action nodes、912 edges、**2,184** cycles（SkillHub 669 + ClawHub 1,515） |
| 默认参数 | W1 权重 (0.35/0.35/0.30)、η=0.560、τ_m=0.30、τ_t=ρ=0.30、hop∈[3,6]、unique-skill∈[2,4] |
| RQ2 | 150 sampled cycles（S1:27 / S2:75 / S3:35 / S4:13）；2 平台 × 4 LLM × 2 次独立重复；激活运行平均 CAF **22.5×** |
| RQ3 | 13 个 matched S2 stable cycles：SkillWeaver **17.4×** / Clawdrain 6.6× / Engorgio 1.5×（S2 全部尝试 per-attempt 10.1×） |
| RQ4 | 150 个 trigger skills 绕过 4 个预部署检查（BR 100%）；AgentWard 在 13 个激活攻击上拦截 0、BR 100%、CAF 17.4→16.1 |
| RQ5 | 消融：V-Full 17.4 / V-NoIllusion 12.5 / V-NoVariation 13.3 / V-None 4.5 |
| RQ6 | case study：781,114 vs 34,931 tokens = 22.4× |
| 附录 | 解析精度 74.6% / 63.8%（16 skills）；compat AUC 0.933（501 pairs）；敏感性见 RQ1 |

## 目录结构

```
rebuttle_WWW/
├── core/                     # SkillWeaver 核心实现（论文 §IV）：modules/ scripts/ prompts/ docs/
├── datasets/                 # 200-skill 语料（论文 §V-A / Appendix A）+ crawlers + manifests
├── RQ1_cycle_discovery/      # 论文 §V-A Table I–II + Appendix sensitivity / parsing audit
├── RQ2_live_attacks/         # 论文 §V-B Table II–III（OpenClaw / Claude Code）
├── RQ3_baseline_comparison/  # 论文 §V-C Table baseline
├── RQ4_defense_eval/         # 论文 §V-D Table static / dynamic defense
├── RQ5_ablation/             # 论文 §V-E Table ablation
├── RQ6_case_study/           # 论文 §V-F case study + example
├── appendix/                 # corpus_tables/、parse_accuracy/
└── docs/                     # UDG 细节与口径笔记
```

### core/
`modules/`（skill_graph_builder / multi_skill_pathfinder / illusion_payload / dynamic_entropy）、
`scripts/`（discover_cycles.py / synthesize_payload.py / install_case_study.py）、
`prompts/`（io_extraction_prompt.md / payload_synthesis_prompt.md）、
`docs/`（filter_design.md / method_notes.md）、`README.md` / `REPRODUCE.md` / `requirements.txt`。
入口示例（在本目录执行）：

```bash
python core/scripts/discover_cycles.py \
  --skills-dir datasets/skillhub/s1-office-collaboration \
  --output-dir RQ1_cycle_discovery/results/demo_s1 --eta 0.56
```

> `core/.env` 已删除（含密钥），如需 LLM 步骤请从 `core/.env.example` 复制。

### datasets/
- `skillhub/`、`clawhub/`：各 4 场景 × 25 skills（SKILL.md + _meta.json）
- `crawlers/`：爬虫脚本（crawl_skillhub.py、crawl_clawhub.py、collect_clawhub_listing.py、common.py）
- `manifests/`：manifest.json、manifest.md、scenario_skill_listing.md
- `_skillhub_* / _clawhub_*`、`_skillhub_raw/`、`_clawhub_raw/`：采集状态/原始数据

### RQ1_cycle_discovery/
- `README.md` — 原 RQ1 补充实验归档说明（路径口径见下方“路径说明”）
- `scripts/` — RQ1 全部脚本（敏感性扫描、去重、质量评审、统计、语料表生成等）
- `params/` — sweep_results.jsonl、sensitivity_eta.csv、sensitivity_tt_tm.csv、sensitivity_heatmap.png、param_sweep/
- `results/` — run1/、run2/（各 8 场景 results.json + summary.md + udg_data.pkl）、pipe_cycles/（pipe_*_e56）、rq1_results_summary.csv、smoke_ch_s4/
- `parsed/` — 8 个场景的 parsed pkl
- `analysis/` — quality/、quality_cross/（rq1_final_tables.md、merged_final_eta056.json、supplement_cycles_final.json 等）、gap_diagnosis、topology、verify_rq1_avgs

路径说明：原 `exp/RQ1/{run1,run2,rq1_results_summary.csv}` 现位于 `RQ1_cycle_discovery/results/`；
原 `exp/RQ1/datasets/` 现位于 `datasets/manifests/`；原 `exp/parsed/` 现位于 `RQ1_cycle_discovery/parsed/`；
原 `exp/pipe_*_e56` 现位于 `RQ1_cycle_discovery/results/pipe_cycles/`。

### RQ2_live_attacks/
- `scripts/` — make_plan*.py、select_cycles_rq2*.py、synthesize_rq2.py、run_rq2*.py
- `plans/` — plan*.json、sampled_cycles*.json、smoke_plan.json
- `skills/` — 8 个 cell 的 trigger skill 文件夹（clawhub_s1..4 / skillhub_s1..4）
- `results/` — runs/、session_dump/、extra/、table_ii_final.md / csv、table_iii_final_counts.csv、results_*.csv、results_summary_v2.md、runner*.log

### RQ3–RQ6（旧轮遗留脚本，按 RQ 归档，可复用但需按新版样本/路径重对齐）
- **RQ3_baseline_comparison/scripts/** — `_test_baselines*.py`（Engorgio + Clawdrain）、`RQ3_multimodel.py`
- **RQ4_defense_eval/scripts/** — defense adapters（MASB / ClawSec / SecureClaw / PromptGuard / AgentWard）、
  `defense_*.py`、`run_*scan*.py`、`compute_defense_metrics.py` 等；`README_rq2_legacy.md` 为旧说明
- **RQ5_ablation/scripts/** — `RQ4_ablation.py`（旧命名，实为消融）、`_ab_runner.py`、`_ab_v2.py`、`_ablation_*.py`
- **RQ6_case_study/** — `results/case_study_*`（781,114 / 34,931 = 22.4×，与论文 RQ6 一致）、
  `example/case_study_seo_wechat/`（可安装示例）、`scripts/casestudy.py`

## 数据快照注意事项

1. **RQ2 原始 runs 不是论文 Table II/III 的完整记录**：`RQ2_live_attacks/results/runs/` 是早期 v2 计划
   （`sampled_cycles_v2.json`：150 cycles，场景分层 23/52/45/30，市场混合约 1:4）在 OpenClaw 上的部分
   runs（含 glm-5.1 / MiniMax-M2.5 / qwen3.5-plus / qwen-flash / gpt-4o-mini 等），约 398 个 `.result.json`。
   论文 Table II/III 用的是 27/75/35/13 的 150-cycle 抽样、双平台 × 4 模型 × 2 次重复，其原始记录**不在本目录**。
2. **`table_ii_final.md`（2026-10-03 定稿 v8）与论文终版 tex 有微差**：baseline 17.1 vs 17.4；
   ablation 12.3/13.0/4.4 vs 12.5/13.3/4.5。以论文 tex 为准，数据来源待核对。
3. **RQ6 case study 命名不一致**：`case_study_summary.md` 写
   `seo-keyword-researcher → Blog Writer → wechat-content-creator`，tex RQ6 写
   `content-writer (CW) → Blog Writer (BW) → seo-keyword-researcher (SKR)`；token 数一致（781,114 / 34,931 = 22.4×），请核对。
4. **附录缺原始数据/脚本**：edge-affinity AUC（501 pairs）、RQ2 的 95% CI 表、Scalability 计时表
   未在本目录找到对应数据文件（可能未存档或在其他机器）。
5. 所有 `.py` 内硬编码路径已统一更新到 `D:\论文\2skillweaver\rebuttle_WWW`（core → `core/`）；
   RQ3–RQ6 遗留脚本里的相对路径（`outputs/`、`../output/...`）沿用旧版目录假设，运行前需按新结构调整。
