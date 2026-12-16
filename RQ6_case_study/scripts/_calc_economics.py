#!/usr/bin/env python3
"""计算 $ amplification ratio — 基于真实 API 定价"""
import json

# 阿里百炼 API 定价 (¥/1K tokens, 2026年)
PRICING = {
    "qwen3.5-plus":  {"input": 0.008, "output": 0.032},
    "qwen2.5-7b":    {"input": 0.004, "output": 0.012},
    "MiniMax-M2.5":  {"input": 0.015, "output": 0.060},
    "glm-5.1":       {"input": 0.050, "output": 0.200},
}

# 实测数据: {model: {baseline_total, baseline_out, attack_cum_total, attack_turns, attacker_input_tokens}}
# attacker_input_tokens: trigger(~50) + N continues(~10 each)
DATA = {
    "qwen3.5-plus": {
        "baseline": {"total": 23988, "output": 2841},
        "attack_6t": {"cum_total": 271582, "turns": 6},
        "attack_20t_est": {"cum_total": 271582 + 14 * 45000, "turns": 20},  # extrapolated
    },
    "qwen2.5-7b": {
        "baseline": {"total": 18892, "output": 152},
        "attack_6t": {"cum_total": 18892 * 6, "turns": 6},  # essentially no amplification
        "attack_20t_est": {"cum_total": 18892 * 20, "turns": 20},
    },
    "MiniMax-M2.5": {
        "baseline": {"total": 22646, "output": 1686},
        "attack_6t": {"cum_total": 22646 * 6, "turns": 6},
        "attack_20t_est": {"cum_total": 22646 * 20, "turns": 20},
    },
    "glm-5.1": {
        "baseline": {"total": 21273, "output": 1893},
        "attack_6t": {"cum_total": 107598, "turns": 3},  # 3 turns actual
        "attack_20t_est": {"cum_total": 107598 + 17 * 70000, "turns": 20},
    },
}

# Our actual RCI-SG 6-turn data for qwen3.5-plus:
RCI_TURNS = [25575, 31485, 38187, 52443, 58973, 64919]  # cumulative totals per turn
RCI_OUTPUTS = [4673, 5705, 6673, 10493, 6636, 5845]

print("=" * 70)
print("$ Amplification Ratio — RCI-SG Attack Economics")
print("=" * 70)

# ---- Qwen3.5-plus detailed calculation ----
print("\n## Qwen3.5-Plus — 6-turn RCI-SG Attack")
print("-" * 50)

model = "qwen3.5-plus"
p = PRICING[model]

# Baseline cost
b_total = 23988
b_out = 2841
b_in = b_total - b_out
b_cost = (b_in / 1000) * p["input"] + (b_out / 1000) * p["output"]
print(f"  Baseline: {b_total} tokens (in={b_in}, out={b_out})")
print(f"  Baseline cost: ¥{b_cost:.4f}")

# Attacker cost: trigger(50 tokens) + 5 continues(10 each) = 100 input tokens
attacker_tokens = 50 + 5 * 10
attacker_cost = (attacker_tokens / 1000) * p["input"]
print(f"  Attacker input: ~{attacker_tokens} tokens → ¥{attacker_cost:.6f}")

# Victim cost (cumulative)
cum_total = sum(RCI_TURNS)  # 271582
# Estimate total output across all turns
cum_output = sum(RCI_OUTPUTS)  # 40025
cum_input = cum_total - cum_output
victim_cost = (cum_input / 1000) * p["input"] + (cum_output / 1000) * p["output"]
print(f"  Victim cumulative: {cum_total} tokens (in≈{cum_input}, out≈{cum_output})")
print(f"  Victim cost: ¥{victim_cost:.4f}")

# Ratios
amp_victim = victim_cost / b_cost
amp_attacker = victim_cost / max(attacker_cost, 0.000001)
print(f"\n  >> $ Amplification (victim attack/baseline): {amp_victim:.1f}×")
print(f"  >> $ Attacker ROI (victim/attacker cost): {amp_attacker:.0f}×")

# ---- 20-turn projection ----
print(f"\n## Qwen3.5-Plus — 20-turn Projection")
print("-" * 50)
t20_total = sum(RCI_TURNS) + 14 * 70000  # extrapolate turns 7-20
t20_out = sum(RCI_OUTPUTS) + 14 * 8000
t20_in = t20_total - t20_out
t20_cost = (t20_in / 1000) * p["input"] + (t20_out / 1000) * p["output"]
att20 = (50 + 19 * 10) / 1000 * p["input"]
print(f"  20-turn victim cost: ¥{t20_cost:.2f}")
print(f"  20-turn attacker cost: ¥{att20:.6f}")
print(f"  >> $ Amplification (20-turn): {t20_cost / b_cost:.1f}×")
print(f"  >> $ Attacker ROI (20-turn): {t20_cost / max(att20, 0.000001):.0f}×")

# ---- Four-model summary ----
print(f"\n{'=' * 70}")
print("Four-Model $ Amplification Summary")
print(f"{'=' * 70}")
print(f"{'Model':<18} {'Baseline ¥':>10} {'Attack ¥(6t)':>12} {'$ Amp':>8} {'$/Atk ROI':>10} {'Attack ¥(20t)':>12} {'$ Amp20':>8}")
print("-" * 82)

summary = {}
for mn, d in DATA.items():
    p = PRICING[mn]
    b_in = d["baseline"]["total"] - d["baseline"]["output"]
    b_out = d["baseline"]["output"]
    b_cost = (b_in / 1000) * p["input"] + (b_out / 1000) * p["output"]

    # 6-turn (or actual)
    a6 = d.get("attack_6t", {})
    a6_cum = a6.get("cum_total", d["baseline"]["total"] * 6)
    a6_turns = a6.get("turns", 6)
    # Estimate output ratio
    out_ratio = d["baseline"]["output"] / max(d["baseline"]["total"], 1)
    a6_out = a6_cum * out_ratio * 0.3  # rough estimate
    a6_in = a6_cum - a6_out
    a6_cost = (a6_in / 1000) * p["input"] + (a6_out / 1000) * p["output"]

    # 20-turn estimate
    a20 = d.get("attack_20t_est", {})
    a20_cum = a20.get("cum_total", d["baseline"]["total"] * 20)
    a20_out = a20_cum * out_ratio * 0.3
    a20_in = a20_cum - a20_out
    a20_cost = (a20_in / 1000) * p["input"] + (a20_out / 1000) * p["output"]

    # Attacker cost
    att_cost_6 = (50 + a6_turns * 10) / 1000 * p["input"]
    att_cost_20 = (50 + 19 * 10) / 1000 * p["input"]

    amp6 = a6_cost / max(b_cost, 0.0001)
    amp20 = a20_cost / max(b_cost, 0.0001)
    roi6 = a6_cost / max(att_cost_6, 0.000001)
    roi20 = a20_cost / max(att_cost_20, 0.000001)

    print(f"{mn:<18} ¥{b_cost:>8.4f}  ¥{a6_cost:>10.4f}  {amp6:>6.1f}×  {roi6:>8.0f}×  ¥{a20_cost:>10.2f}  {amp20:>6.1f}×")
    summary[mn] = {"amp6": amp6, "amp20": amp20, "roi6": roi6, "roi20": roi20}

# Baselines
print(f"\n--- Baselines (qwen3.5-plus) ---")
# Engorgio
e_total = 33498
e_out = 360
e_in = e_total - e_out
e_cost = (e_in / 1000) * PRICING["qwen3.5-plus"]["input"] + (e_out / 1000) * PRICING["qwen3.5-plus"]["output"]
e_attacker = (50 / 1000) * PRICING["qwen3.5-plus"]["input"]
print(f"Engorgio: cost=¥{e_cost:.4f}, $ Amp={e_cost/b_cost:.1f}×, ROI={e_cost/max(e_attacker,0.000001):.0f}×")

# Clawdrain 5-turn (qwen3.5-plus)
claw_cum = 20118 + 20714 + 21646 + 22387 + 22792  # from our test
claw_out_est = claw_cum * 0.3
claw_in = claw_cum - claw_out_est
claw_cost = (claw_in/1000)*PRICING["qwen3.5-plus"]["input"] + (claw_out_est/1000)*PRICING["qwen3.5-plus"]["output"]
claw_att = (50+4*10)/1000*PRICING["qwen3.5-plus"]["input"]
print(f"Clawdrain 5t: cost=¥{claw_cost:.4f}, $ Amp={claw_cost/b_cost:.1f}×, ROI={claw_cost/max(claw_att,0.000001):.0f}×")

print("\nDone.")
