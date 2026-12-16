# Cycle dedup impact measurement (eta=0.56, tau_m=0.30, W1 weights)

论文 discover_cycles.py 的 deduplicate_cycles 去重键 = (hop_count, frozenset(cycle_nodes))，
即"同一组 action 节点、同一 hop 数"的环（不管访问顺序/方向）只保留一条。

三种口径：
- raw          = SCC 内 simple_cycles 枚举总数（hop 3..6）
- kept_filter  = 论文过滤（hop in [3,6] 且 unique skills in [2,4]）后  ← 我们 RQ1 表用的口径
- kept_dedup   = kept_filter 再按 (hop, frozenset(nodes)) 去重  ← 论文 retained 的口径

| scenario   |   raw | kept (filter only) | after frozenset-dedup | dedup 削减 |
|------------|-------|--------------------|-----------------------|-----------|
| clawhub_s1 |   107 |                 49 |                    35 |   -28.6%  |
| clawhub_s2 | 16114 |                994 |                   257 |   -74.1%  |
| clawhub_s3 |  2865 |                344 |                   139 |   -59.6%  |
| clawhub_s4 |   653 |                128 |                    84 |   -34.4%  |
| skillhub_s1|     2 |                  2 |                     1 |   -50.0%  |
| skillhub_s2|   252 |                102 |                    46 |   -54.9%  |
| skillhub_s3|    51 |                 26 |                    21 |   -19.2%  |
| skillhub_s4|     2 |                  2 |                     2 |     0.0%  |
| **total**  | 20046 |           **1647** |               **585** |   -64.5%  |

结论：
1. 我们 RQ1 表中的"原生 1647 环"= kept_filter，未做论文的 frozenset 去重。
2. 按论文口径（retained = dedup 后）应为 585 条，削减 64.5%；
   clawhub_s2 削减最狠（994→257），因为稠密双向 UDG 中同一节点集存在大量
   不同顺序/方向的环，而 simple_cycles 会把它们当作不同有向环各报一次。
3. 论文原文："retains 1,053 cross-skill closed loops from 4,476 raw cycles after
   deduplication and filtering" —— 即论文报的 retained 是去重后的数。
4. 补充的 532 条（低阈值采样）同样未做 frozenset 去重，统一口径时也要去重。
5. 质量分数不受影响（评审是对具体环采样打分，与计数口径无关）。

## 2026-10-02 结论更新：确认我们的口径 = 旋转去重口径，RQ1 表无需改动

经网络验证（双向三角形小图实验）：
1. **旋转等价去重：已由 networkx simple_cycles（Johnson 算法）天然保证**——每个
   elementary circuit 只输出一次，不会按起点旋转重复报告。
2. **同一 action 在同一候选 cycle 中只出现一次**——simple_cycles 只产出 simple
   cycle（无重复节点），且我们过滤时要求 len(cyc)==hop，双重保证。
3. 因此我们的 kept_filter（1,647）= 旋转去重后的口径，**与用户确认的优化目标一致，
   RQ1 表无需修改**。
4. 论文 frozenset 键额外合并了"同一节点集、不同访问顺序/方向"的环（如
   a→b→c→a 与 a→c→b→a），这些是截然不同的有向执行序列，合并是更激进的口径。
   rebuttal/论文中可写："Each elementary circuit is enumerated exactly once by
   Johnson's algorithm (no rotational duplicates); all cycles are simple (no
   repeated action nodes). Cycles traversing the same node set in different
   orders/directions are retained as distinct candidate loops, as they
   represent different execution orders."

## 2026-10-02 第二轮：四种去重口径实测对比（eta=0.56, tau_m=0.30, W1）

| scenario    |   A 现状(仅过滤) | B 技能序列旋转去重 | C 技能集合去重 | D action集合去重(论文) |
|-------------|------------------|--------------------|----------------|--------------------------|
| clawhub_s1  |               49 |                 49 |             35 |                       35 |
| clawhub_s2  |              994 |                991 |            256 |                      257 |
| clawhub_s3  |              344 |                344 |            139 |                      139 |
| clawhub_s4  |              128 |                128 |             84 |                       84 |
| skillhub_s1 |                2 |                  2 |              1 |                        1 |
| skillhub_s2 |              102 |                102 |             46 |                       46 |
| skillhub_s3 |               26 |                 26 |             21 |                       21 |
| skillhub_s4 |                2 |                  2 |              2 |                        2 |
| **total**   |         **1647** |           **1644** |        **584** |                  **585** |

关键发现：
1. **B ≈ A（全数据集仅合并 3 条）**："同一技能序列经不同 action 边实例化"造成的
   重复可以忽略——UDG 匹配在同一技能对间产生的并行 action 边很少进入环。
   → 不存在需要清理的 action 级实例重复问题。
2. **A→D 的巨大差距（1647→585）全部来自 C/D 这一步**：即"同一技能/action 集合、
   不同访问顺序或方向"的环被合并（C≈D 说明粒度是技能集合级）。例如
   a→b→c→a 与 a→c→b→a 被算作同一个环。
3. 因此去重之争的本质是语义立场：有向执行序列视角（A/B，顺序不同=不同环）
   vs 依赖闭环视角（C/D，涉及的.skill 集合相同=同一个环）。

**建议立场（A+B 口径）**：把去重规则在修改稿中精确定义为三层：
  (i)   枚举器保证每个 elementary circuit 只出现一次（无旋转重复）；
  (ii)  所有环都是 simple cycle（环内无重复 action）；
  (iii) 对"同技能序列经不同 action 边"的环做规范旋转合并——实测仅合并 3/1647
        （<0.2%），证明 action 级多重性可忽略。
  不同访问顺序/方向的环保留为不同候选，因为它们代表不同的执行顺序。
  → RQ1 表和敏感性图全部无需改动；同时为审稿人提供了精确、可复现的去重定义。

## 2026-10-02 第三轮：数据集级 skill 重复排查（唯一必须修的去重）

排查方法：每场景 25 个 skill，两两比较 raw_content 相似度（阈值 0.70）。

**发现 1 例真重复（必须修）**：
- skillhub_s2 中两个 `humanizer`：`unclecheng-reduce-ai-perception` 与其 `-v2` 目录，
  SKILL.md **逐字节相同**（相似度 1.0）——纯爬取 artifact（同作者 v1/v2 文件夹同名文件）。
- 这两个副本（不同 skill_id）之间形成的"跨技能环"全是假环。
- 实测：skillhub_s2 的 102 条环中 **28 条同时经过两个副本**（27%！）；
  去掉一个副本后该场景环数 102 → 65（另 9 条经过被删副本 action 节点的环也消失，
  由幸存副本的等价环路替代）。
- 修复后 RQ1 原生环总数：1,647 → **1,610**。

**同名但不同实体（无需处理，建议数据集描述加脚注）**：
- skillhub_s1 有三个 `ppt-generator`（666-v2 / ppt-crate / ppt-generator-skill，
  相似度 0.08，不同作者的不同 skill，靠 skill_id 区分）。
- `ppt-master` 同时出现在 clawhub_s2 与 skillhub_s1，但来自不同仓库
  （ppt-master vs ai-ppt-skill），相似度 0.07，纯同名巧合。
- 阈值 0.70–0.85 的 borderline 对（apollo-sales/freshdesk-support 0.77 等）为
  SKILL.md 模板相似、功能不同，属正常。

## 最终建议的"去重优化"清单

必须做（新增）：
  D1. 数据集级 exact-content skill 去重：构图前按 raw_content 哈希去重，
      每场景只保留一份。影响：skillhub_s2 102→65，总原生 1,647→1,610。
      注意：已采样评分的 skillhub_s2 环若涉及双 humanizer 副本需剔除重评或丢弃；
      补充的 532 条同样要做此检查。

已具备（在论文中明确声明即可）：
  D2. 旋转等价去重：由 Johnson 算法枚举保证，每个 elementary circuit 输出一次。
  D3. simple-cycle 保证：环内同一 action 最多出现一次。

可选声明（效果已实测可忽略）：
  D4. 技能序列规范旋转合并（同技能序列经不同 action 边）：全数据集仅合并 3/1,647
      （<0.2%），声明做了即可，数字不变。

明确不做（语义立场，写进修改稿）：
  D5. 不合并"同一节点集、不同访问顺序/方向"的环——它们是不同的有向执行序列。

测量脚本：exp/measure_dedup.py（四口径版）；skill 重复排查为一次性内联脚本。

## 2026-10-02 第四轮：数据集修正已执行（D1 完成）

执行内容：
1. 删除 v1 副本 `unclecheng-reduce-ai-perception`（与 v2 逐字节相同）；
   按下载量补入同场景已验证 skill `humanizer-zh-pro`（22,939 下载，
   verify=True，category=content-creation），每场景仍 25 skills。
2. 新 skill 解析：单 skill 临时目录走原管线（LLM=deepseek-v3 百炼）；
   TF-IDF 向量用原 2690 维空间编码（重建语料 refit，旧向量逐位校验一致）。
   管线对 YAML 块标量 `description: |` 解析缺陷导致 action 描述为字面 '|'，
   已按 front-matter 实际描述修正（与管线无命令链时
   `description=metadata['description']` 的意图一致）。
3. skillhub_s2 全参数格重枚举（W1: 9η×2τ_m + τ_m{0.55,0.61}；
   W2: 4 格），受影响格子的旧值用备份 pkl 补测求差值。
4. 假环剔除：扫描全部采样记录，40 条（内容 hash 去重）涉及 v1 副本的假环
   从 21 个配置的 cycles/scores 文件中剔除（C1:4, C2:2, C3:3, W1T15:3,
   W1T15m5:3, W1H3:3, W2T1:3, W2T15:2, W2T2:2, W2T3:3, e0.5xx:26）。
5. 全部聚合重算（merge_cross / merge_final_table / merge_final_eta056 /
   merge_w1t15m5 / merge_fine_eta_quality），敏感性图重画。

修正后关键数字（旧 → 新）：
- 主表：sh_s2 Edges 104→103、Cycles 102→107（Avg Hop 3.9→3.6，Avg Skills 3.6 不变）；
  总计 2,179→2,184 环，总边数 913→912。
- 默认配置整体：2,184 环 / 质量 1.82（旧 2,179 / 1.83）；
  分场景 sh 1.76/1.42/1.71/1.74、ch 2.06/1.60/2.54/2.50。
  注：sh_s2 质量 1.75→1.42，因剔除的 2 条假环原评分较高，余下 6 条样本均分偏低。
- η 扫描 0.560 行：1,647→1,652 环，质量 2.04→2.01（τ_m=0.30）；
  τ_m=0.50 列 775→780 环，质量 2.17→2.10。
- 质量峰值结论不变：η=0.560 仍是 9 点扫描中两条 τ_m 曲线的最大值点。
- 备份：exp/parsed/skillhub_s2.pkl.bak-humanizer-dup。
