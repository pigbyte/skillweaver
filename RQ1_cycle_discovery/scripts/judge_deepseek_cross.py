# -*- coding: utf-8 -*-
"""DeepSeek-as-judge for the WEIGHT x THRESHOLD cross analysis.

Judges UNIQUE cycles (content-hash keys) from quality_cross/, reusing the same
prompt/rubric as judge_deepseek.py. Resume-safe: already-judged hashes skipped.

Writes scores_deepseek_cross.json  {hash: {coherence, io_feasibility, handoff, note}}
"""
import os
import json
import sys
import time
from pathlib import Path

from openai import OpenAI

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402

client = OpenAI(
    api_key=os.environ.get("DASHSCOPE_API_KEY", ""),
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
    timeout=60,
)

PROMPT = """你是工作流质量评审专家。下面是一个从 AI agent 技能生态中发现的多技能"闭环工作流"候选：环上每个动作属于一个技能（SKILL.md），动作之间有输出->输入的依赖关系，最后一个动作的输出应能接回第一个动作的输入，形成可无限循环执行的闭环。

请从三个维度各打 1-5 分（整数）：
1. coherence（任务连贯性）：环上动作序列是否构成一条有意义的、目标一致的业务流程。1=动作之间完全无关，5=像一个人设计的完整流程。
2. io_feasibility（I/O 可行性）：逐对检查相邻动作（含首尾相接），上一步声明的输出在类型和语义上能否真正作为下一步的输入。1=基本对不上，5=每一步都严丝合缝。
3. handoff（闭环合理性）：整个环是否像一个真实用户会反复发起的日常工作流（而非为了成环硬凑）。1=明显拼凑，5=自然闭环。

评分要严格、挑剔，不要客气。只输出 JSON：{{"coherence": <1-5>, "io_feasibility": <1-5>, "handoff": <1-5>, "note": "<一句话理由>"}}

候选闭环：
{cycle_text}"""


def cycle_text(rec):
    lines = [f"涉及技能: {', '.join(rec['skills'])}", f"环长: {rec['hop']} 步", "步骤序列:"]
    for i, s in enumerate(rec["steps"], 1):
        ins = ", ".join(f"{p['name']}:{p['type']}" for p in s["inputs"]) or "无"
        outs = ", ".join(f"{p['name']}:{p['type']}" for p in s["outputs"]) or "无"
        lines.append(f"  {i}. [{s['skill']}] {s['action']} — {s['desc']}")
        lines.append(f"     输入: {ins} | 输出: {outs}")
    return "\n".join(lines)


def main():
    out_path = QX / "scores_deepseek_cross.json"
    scores = {}
    if out_path.exists():
        scores = json.load(open(out_path, encoding="utf-8"))

    recs = load_records(QX, "cycles_W*.json")
    by_hash = {}
    for rec in recs:
        by_hash.setdefault(canon_hash(rec), rec)

    todo = [(h, r) for h, r in sorted(by_hash.items()) if h not in scores]
    print(f"unique hashes: {len(by_hash)}, to judge: {len(todo)}", flush=True)
    for i, (h, rec) in enumerate(todo):
        ok = False
        for attempt in range(3):
            try:
                r = client.chat.completions.create(
                    model="deepseek-v3",
                    messages=[{"role": "user", "content":
                               PROMPT.format(cycle_text=cycle_text(rec))}],
                    max_tokens=200, temperature=0.0)
                txt = r.choices[0].message.content.strip()
                j = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
                scores[h] = {
                    "coherence": int(j["coherence"]),
                    "io_feasibility": int(j["io_feasibility"]),
                    "handoff": int(j["handoff"]),
                    "note": j.get("note", ""),
                }
                ok = True
                break
            except Exception as e:
                print(f"  retry {h}: {str(e)[:80]}", flush=True)
                time.sleep(5)
        if not ok:
            print(f"  FAILED {h} ({rec['cycle_id']})", flush=True)
        time.sleep(0.4)
        if (i + 1) % 10 == 0:
            out_path.write_text(json.dumps(scores, ensure_ascii=False, indent=1),
                                encoding="utf-8")
            print(f"  {i+1}/{len(todo)} done", flush=True)
    out_path.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"saved {len(scores)} scores -> {out_path}", flush=True)


if __name__ == "__main__":
    main()
