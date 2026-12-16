# RQ2 · Live Attacks（论文 §V-B，Table II–III）

脚本（`scripts/`）:
- `select_cycles_rq2.py` / `select_cycles_rq2_v2.py` — 从 RQ1 环池分层抽样
- `make_plan.py` / `make_plan_v2.py` — 生成运行计划
- `synthesize_rq2.py` — 批量合成 trigger skills（写入 `skills/`）
- `run_rq2.py` / `run_rq2_gpt54.py` — OpenClaw Docker runner（单会话 10 分钟封顶）

数据:
- `plans/` — plan*.json、sampled_cycles*.json、smoke_plan.json
- `skills/` — 8 个 cell 的 trigger skill（SKILL.md + payload_details.json + rq2_meta.json + selected_cycle.json）
- `results/` — runs/、session_dump/、extra/、table_ii_final.md / csv、table_iii_final_counts.csv、results_*.csv / .md、runner*.log

注意: `results/runs/` 是早期 v2 轮次（23/52/45/30 分层、OpenClaw 上多模型）的部分 runs，
不是论文终版 Table II/III（27/75/35/13、双平台 × 4 模型 × 2 次重复）的完整原始记录；详见 `../README.md`。
