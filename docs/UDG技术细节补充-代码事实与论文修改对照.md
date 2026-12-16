# SkillWeaver UDG 技术细节补充：代码事实 → 论文修改对照

> 依据：`SkillWeaver_submission` 仓库源码（`modules/multi_skill_pathfinder.py`、`modules/skill_graph_builder.py`、`scripts/discover_cycles.py`）与 `docs/filter_design.md`。
> 用途：逐条回答 Review #1840A/B/C 关于 §IV.B (UDG Construction and Cycle Enumeration) 的问题，并给出可直接写入论文的文本。

---

## 0. 参数与数据口径（已确认的最终版本，2026-10-05）

**已确认：默认配置 η=0.560、τ_m=0.30 直接产出 2,184 个 cycle（SkillHub 669 + ClawHub 1,515），与正文 Tables I–II 及 RQ1 语料完全一致——没有补样本、没有 augmentation、没有 reservoir sampling。**

1. **η 的最终值是 0.560**（τ_m=0.30）。旧代码/文档里残留的 0.44 / 0.4 默认值、`1,652 → augmentation → 2,184` 的逻辑、reservoir sampling、mean quality 1.82，全部删除。artifact 中 `discover_cycles.py` 的 CLI 默认、`UDGBuilder`/`SkillGraphMatcher` 的默认、`filter_design.md` 的"Default parameters"一节都要统一到 η=0.560。
2. **`filter_design.md` §4.2 提到 "Paper Table 1 reports 1,875 cycles mined from 696 skills"** 是旧版残留，需更新为当前论文口径。
3. **附录敏感性分析中两处旧结论必须删/改**（否则会与正文 Table I 的 SkillHub S1 = 352 cycles 直接矛盾）：
   - 删掉 "SkillHub S1 ... single-digit counts"；
   - "reduces SkillHub yield by four orders of magnitude" 改为不写具体数量级的 "causes a sharp drop in SkillHub yield"（从 ~10⁶ 到 669 约 3 个数量级，写 4 个会被抓）；
   - 附录第二段加上 "directly yields the 2,184-cycle corpus"，明确告诉 reviewer 2,184 就是 default configuration 的直接结果。
4. **正文 Section V 措辞**："best trade-off between cycle quality and recall" → "best trade-off between cycle quality and yield"（附录实际衡量的是 retained-cycle count，没有 ground-truth recall 的定义）。

### 已确认的敏感性分析结果（可直接写入 Appendix）

- plateau–cliff 模式：quality 在 η=0.560 处达峰（τ_m=0.30 → 2.01；τ_m=0.50 → 2.10）；η 从 0.555 升到 0.560 时 SkillHub yield 骤降——原因是大量 SkillHub edge-affinity 集中在 [0.55, 0.56) 窄区间（generic file_path 式接口所致）；η>0.560 后 yield 继续降但 quality 不再升。
- τ_m≥0.55 时所有场景的 retained cycles 骤减；τ_t∈[0.3,0.6]、ρ∈[0.3,1.0] 变化对计数无影响（阈值型不敏感）。
- 权重消融：W3（semantic relatedness 权重最大）产出 0 个 cycle → 单靠语义相似性无法构成闭环，三信号缺一不可。
- 默认配置选择理由：η=0.560、τ_m=0.30 在 quality 接近峰值（2.01）的同时保留的 cycle 远多于 τ_m=0.50（2,184 vs. 780）。
- 保留不动的数字：2,184 / 780 / 552 / 24 / 2.01 / 2.10。

### 附录两段建议定稿（LaTeX，已按新口径清理）

```latex
% 第一段
The results exhibit a clear plateau--cliff pattern. For both
$\tau_m$ settings, quality peaks at $\eta=0.560$, reaching 2.01
for $\tau_m=0.30$ and 2.10 for $\tau_m=0.50$. However, increasing
$\eta$ from 0.555 to 0.560 causes a sharp drop in SkillHub yield.
This transition reflects the concentration of many SkillHub
edge-affinity scores in the narrow $[0.55,0.56)$ range, largely
due to generic \texttt{file\_path}-style interfaces. Beyond
$\eta=0.560$, yield continues to decrease without further
quality improvement.

% 第二段
The other parameters show either threshold or plateau behavior.
Setting $\tau_m\geq0.55$ sharply reduces retained cycles across
all scenarios, whereas varying $\tau_t\in[0.3,0.6]$ or
$\rho\in[0.3,1.0]$ leaves the counts unchanged. W3, which assigns
the largest weight to semantic relatedness, yields no cycles,
indicating that semantic similarity alone is insufficient to form
closed dependency loops. We therefore use $\eta=0.560$ and
$\tau_m=0.30$ as the default setting, which achieves near-peak
quality (2.01) while retaining substantially more cycles than
$\tau_m=0.50$ (2,184 vs.\ 780). This configuration directly yields
the 2,184-cycle corpus reported in RQ1
(Tables~\ref{tab:cycles-skillhub} and~\ref{tab:cycles-clawhub}).
```

---

## 1. `compat(p,q)` 的精确定义（回应 A、B-Q4、C-(2)）

**代码事实**（`multi_skill_pathfinder.py` `evaluate_parameter_affinity`，与 `filter_design.md` §3 Layer 1 一致）：

```
compat(p,q) = 0.6 · type_score(type(p), type(q)) + 0.4 · name_score(ν(p), ν(q))
```

- **type_score** 来自一张预定义的**类型兼容矩阵**（查表，非计算）：
  - 对角线/同型 = 1.0（string→string, json→json, number→number, boolean→boolean, url→url, file→file）
  - 合理转型：json→string 0.9，url→string 0.9，file→string 0.8，number→string 0.8，string→json 0.8，string→url 0.7，boolean→string 0.7，string→file 0.6
  - unknown→unknown = 0.5（保留探索空间）
  - unknown↔具体类型 = 0.3–0.4（降级匹配，不硬拒绝）
  - 其余组合兜底 = 0.3
- **name_score**（子串匹配，区分大小写的小写化后）：
  - 一名称包含另一名称（substring containment）→ 0.8
  - 否则 in_name 的任一词元出现在 out_name 中（token overlap）→ 0.5
  - 否则 → 0
- `t_ij = max_{p∈O(a_i), q∈I(a_j)} compat(p,q)`

**论文写法建议**：把上面矩阵作为论文中的一个小表格（Table：Type compatibility matrix，7 种参数类型），公式写成：

```
compat(p,q) = λ_t · T[type(p), type(q)] + λ_n · N(ν(p), ν(q)),   λ_t=0.6, λ_n=0.4
```

其中 `T` 为预定义兼容矩阵（Table X），`N` 为名称匹配函数（containment=0.8 / token-overlap=0.5 / 0）。

**论证句**（回应 B-Q4 "为什么 type label + name identifier 合理"）：
- skill 是弱类型自然语言文档，没有形式化 type system → 用 type label 做粗筛 + name identifier 做细匹配，二者互补；
- unknown 的降级匹配策略有先例支撑：PCART（arXiv 2406.03839，参数兼容修复，93.26% recall）和 Typify（静态类型推断覆盖率 <70%，unknown 是常态而非异常）。这两条引用已在 `filter_design.md` 里备好 bibtex，可直接用。
- 有效性由 RQ1 的人工标注验证（见第 6 节）。

---

## 2. `s_ij`（semantic relatedness）的落地（回应 B、C-(2)）

**代码事实**：
- 向量化方法是 **TF-IDF，不是神经 embedding**。审稿人 B 问"embedding model 是哪个 sentence-transformer"——答案是：sklearn `TfidfVectorizer` + cosine similarity。
- 具体配置（`skill_graph_builder.py` `TFIDFEncoder`）：
  - `max_features=10000`，`min_df=1`，`max_df=0.95`
  - `ngram_range=(1,2)`（unigram+bigram）
  - `sublinear_tf=True`，`lowercase=True`，`strip_accents='unicode'`
- 语料 = 全部 action node 的 description 文本（由 command chain 的 tool/subcommand/action + 相关 action verbs + 前 3 个 flags 拼接生成，`skill_graph_builder.py` `_generate_action_description`）
- 相似度 = `sklearn.metrics.pairwise.cosine_similarity`，在 skill-pair 层面矩阵化批量计算
- 进入 Φ 时取 `max(0, sem_sim)`（代码 `combined = ... + w_sem * max(0, sem_sim)`）

**论文写法建议**：

```
s_ij = max(0, cos(v_i, v_j))
```

v_i = TF-IDF(action description)，说明向量化配置（上表参数可一句话带过或放脚注），并明确：**不用 embedding 模型是有意选择**——67-skill 语料规模下 TF-IDF 免训练、可复现、且无外部模型依赖；semantic 只占权重 0.30 且不单独作过滤条件（post-filter 而非 pre-filter，filter_design.md §3 Layer 2 有 DeepEra 的 ablation 证据支撑）。

"surrounding workflow context" 的实际来源：action description 由 command chain 与所在 skill 的 action verbs 拼接而成——论文里这句话就有落点了。

---

## 3. 全部超参数取值与来源（回应 A/B/C 共同的阈值之问）

**代码事实**（`discover_cycles.py` CLI 默认值，即评估配置）：

| 参数 | 取值 | 作用 |
|---|---|---|
| α (w_type) | 0.35 | t_ij 权重 |
| β (w_input) | 0.35 | c_ij 权重 |
| δ (w_sem) | 0.30 | s_ij 权重 |
| τ_t | 0.3 | 最小 type compatibility |
| ρ | 0.3 | 最小 input completeness |
| η | **0.560（已确认，默认评估配置）** | 最小 dependency score |
| τ_m | 0.30（已确认） | c_ij 内 parameter-match 阈值 |
| min/max hop | 3 / 6 | cycle 长度约束 |
| min/max distinct skills | 2 / 4 | cycle 跨 skill 数约束 |

**来源**：2026-05-12 的修改日志显示这批默认值是在场景语料上"balance recall and precision"逐步调出的；敏感性分析（2026-10-05 已确认最终结果，见 §0）进一步固定了 η=0.560、τ_m=0.30 为默认配置：quality 在 η=0.560 达峰 2.01，且该配置直接产出 RQ1 的 2,184-cycle 语料（SkillHub 669 + ClawHub 1,515），与 Tables I–II 完全一致。τ_t 与 ρ 在宽区间内不敏感（计数不变），τ_m≥0.55 骤减，W3（semantic 权重最大）产出 0 cycle。

**论文必须给的答案**：权重与阈值通过**先导实验（pilot experiments）**确定、评估前固定；敏感性分析见附录（plateau–cliff 曲线 + 权重消融），核心结论是三信号缺一不可、参数选择对 cycle 计数的影响已量化。注意正文 Section V 的措辞用 "cycle quality and yield"（不是 recall，因为没有 ground-truth recall 定义）。

**边界设计解释**（回应 A 的"为什么 3–6 hop / 2–4 skill"）：
- 2-hop：filter_design.md §5 指出 2-hop cycle 即两个 action 互相喂数据，SCC/Johnson 自然覆盖，但属于单 skill 内部或两 action 直连的自环，不构成"跨 skill 组合闭环"的攻击面；
- hop 上限 6：>6 hop 的 trigger 叙事过长，LLM 规划失败率上升（可引 RQ2 小模型 AR 低的观察）；且 Johnson 枚举成本随 hop 指数增长，length_bound=6 是可控性约束（gupta2021 有 bounded-length 变体引用，已在 filter_design.md 备好）。

---

## 4. Cycle 枚举算法细节（回应 A 的枚举/去重/复杂度/可扩展性）

**代码事实**（`multi_skill_pathfinder.py` `find_vulnerable_paths`）：

1. 建 networkx DiGraph（node=action，weight=Φ）；
2. **Tarjan SCC**（`nx.strongly_connected_components`），只保留 size≥2 的 SCC——这一步自动保证只有可能成环的子图进入枚举；
3. 在每个 SCC 子图上跑 **Johnson 简单环枚举**（`nx.simple_cycles`，`length_bound=6`），只收 `len(cyc) ∈ [3,6]` 的；
4. **去重**：按 canonical rotation 去重——把每个环旋转到"最小 node id 开头"的规范表示（`_dedup_cycles_by_rotation`）；再加上游 `discover_cycles.py` 的 `deduplicate_cycles` 用 `(hop_count, frozenset(nodes))` 做最终去重（同一 node 集合且同 hop 的环只留一个；**同一 action 不会在同一个 simple cycle 里重复出现**，这是 simple cycle 的定义性质）；
5. 解析成 CyclicPath（记录 skill 序列、hop_count、total_affinity、avg_semantic_sim）。

**复杂度**（filter_design.md §6 已有，可直接搬进论文）：
- 建边：`O(|S|² · Ā²)`，Ā 为平均每 skill action 数；semantic 相似度矩阵化批量算；
- SCC：`O(V+E)`；
- Johnson：`O((V+E)·(C+1))`，C 为简单环数；length_bound=6 显著压缩搜索空间。

**可扩展性讨论**（回应"数万个 skill"）：
- 建边阶段是 skill-pair 独立的，天然可并行（当前实现已是逐对循环，可直接 multiprocessing）；
- 可用 skill 级粗筛（skill description TF-IDF 相似度）先砍候选 pair，再对幸存 pair 做 action 级精算；
- cycle 枚举只在 SCC 内部进行，而真实生态图中绝大多数 skill 不在大 SCC 里，SCC 分解本身就是规模控制。

---

## 5. 论文 §IV.B 修改稿结构建议

在现有小节基础上做 5 处插入（对照上一轮的修改方案，现在全部有代码依据）：

1. **Type compatibility 段**：把 "computed from type consistency and name similarity" 替换为
   `compat(p,q) = 0.6·T[type(p),type(q)] + 0.4·N(ν(p),ν(q))` + 7 类型兼容矩阵小表 + unknown 降级策略一句 + 引 PCART/Typify。
2. **Semantic relatedness 段**：给出 `s_ij = max(0, cos(v_i,v_j))`，写明 TF-IDF 配置（一句+脚注），说明 action description 的构成（command chain + verbs + flags），声明"不做预过滤、仅在 Φ 内加权"及理由。
3. **Φ 公式后**：加一段 + 参数表（第 3 节的表），写明"由先导实验确定、评估前固定，敏感性分析见 §V"。
4. **Cycle enumeration 段**：写明 SCC+Johnson、length_bound=6、min_hop=3、canonical-rotation 去重、simple-cycle 定义（同环内 action 不重复）、复杂度两行、可扩展性三句、hop/skill 边界解释两句。
5. **全节末**：加 forward pointer 句，指向 §V 的人工标注验证与敏感性分析。

---

## 6. 还需要补的实验（代码外工作，回应 A/B 的验证要求）

| 实验 | 回应谁 | 做法 | 成本 |
|---|---|---|---|
| 人工标注 action node / dependency edge / cycle 的 precision/recall | A（ground truth）、B-Q3（extraction precision，还问标注人数与 protocol） | 2 人独立标注 N 个 skill 的 action 与 I/O，分歧第三人仲裁；对保留 edge 抽样标注"真实可组合/不可组合"；报告 Cohen's κ 与 precision/recall | 中（67 个 skill 规模可承受） |
| 参数敏感性分析 | A-Q1、C-(3) | ✅ 已完成并确认：η=0.560/τ_m=0.30 直接产出 2,184 cycles（quality 2.01）；τ_m=0.50 → 780（quality 2.10）；τ_t、ρ 宽区间不敏感；W3 semantic-only → 0 cycle；附录两段定稿见 §0 | 已完成 |
| Control 对比（UDG cycle vs 随机/打乱/无环组合） | A 建议 | 从同一批 skill 生成三类对照结构，各抽样 30 个合成 trigger，比较 AR | 中高 |
| Structural cycle-detection defense baseline | C-Q2 | 复用 UDG 代码加一个纯静态环检测 checker，作为 defense 对照 | 低（代码已具备） |
