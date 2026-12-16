> 目录已按 WWW 版统一重排：`run1/`、`run2/`、`rq1_results_summary.csv` 在 `results/`；
> `datasets/manifest.*` 在 `../../datasets/manifests/`；`parsed/*.pkl` 在 `parsed/`；
> 管线脚本 `discover_cycles.py` 等在 `../../core/scripts/`；`pipe_*_e56` 在 `results/pipe_cycles/`。

# RQ1 补充实验数据归档（SkillWeaver rebuttal）

日期：2026-10-01。配置：正式管线 `scripts/discover_cycles.py`，LLM 辅助 I/O 抽取
（DeepSeek-V3，百炼兼容模式 `deepseek-v3`，与论文一致），冻结参数
**η=0.56, τ_t=0.30, τ_m=0.30, ρ=0.30**，hop ∈ [3,6]，跨技能数 ∈ [2,4]。

## 目录结构

```
RQ1/
├── README.md                  ← 本文件
├── rq1_results_summary.csv    ← 两轮运行合并表（每场景 skills/actions/edges/cycles/avg hop/avg skills）
├── datasets/
│   ├── manifest.json          ← 200 技能逐技能清单（来源/下载量/文件大小/action 数）
│   └── manifest.md            ← 场景级汇总表
├── params/
│   ├── sweep_results.jsonl    ← 参数网格全部原始记录（8 场景 × η × τ_t × τ_m × ρ）
│   ├── sensitivity_eta.csv    ← η 敏感性表（* = 枚举触 5 万环上限，值为下界）
│   ├── sensitivity_tt_tm.csv  ← τ_t × τ_m 敏感性表（η=0.56）
│   └── sensitivity_heatmap.png← 敏感性热图（论文附图可用）
├── run1/  run2/               ← 两轮完整重跑，每场景 results.json + summary.md
└── analysis/
    ├── gap_diagnosis.json/.md ← SkillHub vs ClawHub 候选对通过率对比（每场景 2500 随机跨技能 action 对）
    └── topology.json/.md      ← η=0.56 下 UDG 拓扑对比（SCC、密度、跨技能连通对数）
```

原始技能语料：`../../datasets_v2/{skillhub,clawhub}/s{1..4}/`，每技能一个目录
（SKILL.md + _meta.json）。全局 MD5 去重，无跨场景重复技能。

## 数据集

- 两个真实技能市场：**SkillHub**（dev 集，100 技能）与 **ClawHub**（test 集，100 技能），
  按来源切分，每个市场 4 场景（办公协作 / 内容创作 / 数据分析 / 客服）× 25 技能。
- 选取协议：各场景内按下载量取 top 技能；ClawHub 先关键词粗筛 120 个/场景再下载
  SKILL.md 由 DeepSeek 判定场景归属；质控要求合法 YAML frontmatter + 正文 ≥300 字符。
- 详见 `datasets/manifest.md`。

### 来源切分的动机（回应数据集构建问题）

原论文的 67 技能语料全部标注为"来自 SkillHub"单一市场，但 SkillHub 作为社区市场
实际聚合了混合来源的技能（站内技能存在多种来源/搬运），单一市场标签无法区分
技能的真正出身。本次补充实验按**真实来源**将语料显式切分为两个独立样本：
SkillHub 来源 100 技能（dev）与 ClawHub 来源 100 技能（test），分别爬取、
分别质控、MD5 全局去重（两市场间无重复技能，见 analysis/ 下的重叠核查），
从而可以验证发现管线与参数配置在**跨市场**场景下的泛化性。

## 参数确定协议（回应"参数经验确定"审稿意见）

1. 对 8 个场景网格扫描 η ∈ [0.40, 0.76]、τ_t、τ_m（`params/sweep_results.jsonl`）。
2. 遴选准则：在全部场景于 hop≤6 界内**可完整枚举**（不触发 5 万环/场景上限）的
   候选中，取**最大化最小环产出**的配置 → η=0.56, τ_t=0.30, τ_m=0.30。
3. 敏感性：η∈[0.52,0.55] 时 SkillHub 多场景枚举爆炸（环数 >5 万），η≥0.57 全部
   坍缩至 ≈0；τ_t∈[0.28,0.32] 为平台区。见 `params/sensitivity_heatmap.png`。
4. 该配置在 dev（SkillHub）上确定后冻结，直接用于 test（ClawHub），两轮重跑验证
   稳定性（run1 总环数 764，run2 总环数 817；边数波动 ±10% 以内）。
5. **质量维度验证**（`analysis/quality/quality_sensitivity.md`）：对 3 组参数（宽松/
   冻结/严格）的 158 个采样环做双评审（人工 + DeepSeek-V3）质量打分，三组质量单调
   递增（1.84→2.04→2.17），证明阈值在语义质量轴上确实起过滤作用；最终配置在
   质量、产量、全场景可枚举性之间取得平衡。

## 两轮运行结果（正式管线 retained cycles）

| 场景 | Run1 cycles | Run2 cycles |
|---|---|---|
| SkillHub S1 Office | 1 | 9 |
| SkillHub S2 Content | 94 | 92 |
| SkillHub S3 Data | 25 | 10 |
| SkillHub S4 Customer | 2 | 1 |
| ClawHub S1 Office | 67 | 40 |
| ClawHub S2 Content | 217 | 282 |
| ClawHub S3 Data | 260 | 315 |
| ClawHub S4 Customer | 98 | 68 |
| **合计** | **764** | **817** |

逐场景 actions/edges/avg hop/avg skills 见 `rq1_results_summary.csv`。
注意：两轮 action 节点数完全一致（解析确定性），波动来自 LLM I/O 抽取
（边数 238→251 等），环数同量级浮动，非数量级差异。

## SkillHub 环数系统性低于 ClawHub 的原因（analysis/）

三轮证据：

1. **候选对通过率**（gap_diagnosis）：随机 2500 跨技能 action 对重放打分，
   三道门全通过率 sh 2.2–12.1% vs ch 6.2–19.6%。单看 t_ij、c_ij 通过率两边接近，
   差异集中在综合分 Φ≥0.56 一门——SkillHub 技能（中文生产力/文档工具）的
   TF-IDF 语义分与参数名匹配弱。
2. **拓扑结构**（topology）：边数相近时（sh 合计 461 vs ch 452），
   ClawHub 图密度高 3–20 倍（如 ch_s2 0.111 vs sh_s3 0.005），
   跨技能连通对数更多（ch_s2 119/600 vs sh_s4 19/600），
   节点更多集中于大 SCC → 环数随 SCC 规模组合式增长。
3. **生态本质**：ClawHub 以 API/MCP 集成技能为主（hubspot/zendesk/gong…），
   围绕同构业务对象（contact/ticket/deal）双向对接，天然成环；
   SkillHub 是文档/生产力工具，I/O 异构（pptx/excel/pdf），依赖呈树状。
   另有 mega-skill 效应：sh_s1 的 wps-office-suite 单技能 195 action，
   占该场景 77% 节点但几乎不产生跨技能边。

## 权重 × 阈值交叉敏感分析（2026-10-01 第二轮）

在阈值敏感分析（analysis/quality/）基础上，将依赖评分权重 α/β/δ 纳入形成 3×3
交叉网格：W1 默认 (0.35/0.35/0.30)、W2 类型重 (0.60/0.20/0.20)、W3 语义重
(0.20/0.20/0.60) × T1/T2/T3 阈值。W2/W3 新采样 192 环（178 唯一，双评审打分，
与第一轮重叠 9 条复用原分）。结果：W3 行全网格坍缩（语义信号不能承重）；
W2 行环量膨胀 ~500 倍而质量不升反降（1.85 vs 2.04）且枚举触顶；默认权重 W1
行复现阈值单调性（1.85→2.04→2.17）。六个参数由此获得"双向夹逼"的确证逻辑。
详见 analysis/quality_cross/cross_weight_sensitivity.md 与 cross_grid.csv。
代码侧：SkillGraphMatcher/UDGBuilder 新增 w_type/w_input/w_sem 参数，
discover_cycles.py 新增 --w-type/--w-input/--w-sem。

## η=0.55 列补充与最终 3×4 总表（2026-10-02 第三轮）

应 rebuttal 需要新增 eta=0.55 阈值列（T1.5，tau_t=0.30, tau_m=0.30），与 3 组权重
交叉共 3 配置 × 8 场景。W1T15 kept=810,315（sh_s1 触顶）、W2T15 kept=809,250（触顶）、
W3T15 仍全坍缩。新采样 128 环（118 唯一新），人工评分完成 118/118；DeepSeek 评审因
百炼账户欠费（Arrearage）暂停，账户恢复后运行 exp/judge_deepseek_eta055.py 断点续跑
并重跑 exp/merge_final_table.py 即可刷新。最终 3×4 总表（保留环数/质量分）见
analysis/quality_cross/final_rq1_table.json 与 cross_weight_sensitivity.md。
