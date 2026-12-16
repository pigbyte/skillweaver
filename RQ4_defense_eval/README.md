# RQ4 · Effectiveness of Representative Defenses（论文 §V-D，Table static / dynamic defense）

论文设置：预部署检查（MASB Scanner / ClawSec Integrity / SecureClaw audit checks / Prompt Guard 2）作用于 150 个 trigger skills；
AgentWard（AW-Full）作用于 13 个稳定激活攻击；BR 100%，CAF 17.4→16.1。

`scripts/` 为旧轮 defense 代码（adapters + runners），可复用：
- `defense/` — masb_adapter.py、clawsec_adapter.py、openclaw_skill_adapter.py、promptguard_adapter.py、agentward_adapter.py、ensemble.py、base.py
- `run_static_defense_scan.py`、`run_defense_scan.py`、`defense_dynamic_*.py`、`compute_defense_metrics.py`、`config_defense.py` 等
- `_test_defenses.py`、`_test_max_tokens.py`
- `README_rq2_legacy.md` — 旧轮说明文档

新版 150 个 trigger skills / 13 个稳定攻击的原始 defense 结果未在本目录找到。
