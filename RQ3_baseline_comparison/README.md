# RQ3 · Comparison with Existing EDoS（论文 §V-C，Table baseline）

论文值（13 个 matched S2 stable cycles，OpenClaw + Qwen3.5-Plus）:
SkillWeaver 17.4× / Clawdrain 6.6× / Engorgio 1.5×；S2 全部尝试（含未激活）per-attempt 平均 10.1×。

`scripts/` 是旧轮（ICSE 版）的基线实现脚本，可复用，但数据集/样本口径需按新版重对齐：
- `_test_baselines.py` / `_test_baselines2.py` / `_test_baselines_all.py` / `_test_glm_baselines.py`（Engorgio + Clawdrain）
- `RQ3_multimodel.py`

新版 13 个稳定循环的原始 baseline 运行记录未在本目录找到。
