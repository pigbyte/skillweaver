# -*- coding: utf-8 -*-
"""仅解析新补的 humanizer-zh-pro 一个 skill，并外科式更新 skillhub_s2.pkl。

- 删除重复副本 skill_humanizer_2807e58f（v1 目录已删）
- 插入新 skill humanizer-zh-pro（与原始解析完全相同的 LLM 设置）
- 其余 23 个 skill 的节点原封不动
"""
import os
import pickle
import sys
import time
from pathlib import Path

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))

from modules.skill_graph_builder import SkillGraphBuilder  # noqa: E402

TMP = WS / "RQ1_cycle_discovery" / "parsed" / "_tmp_parse_new_skill"
(TMP / "humanizer-zh-pro").mkdir(parents=True, exist_ok=True)
src = WS / "datasets" / "skillhub" / "s2-content-creation" / "humanizer-zh-pro" / "SKILL.md"
(TMP / "humanizer-zh-pro" / "SKILL.md").write_bytes(src.read_bytes())

builder = SkillGraphBuilder(
    use_llm_io_extraction=True,
    api_key=os.environ.get("DASHSCOPE_API_KEY", ""),
    model="deepseek-v3",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1",
)
t0 = time.time()
nodes = builder.parse_skill_directory(str(TMP))
print(f"parsed {len(nodes)} skill(s) in {time.time()-t0:.0f}s", flush=True)
assert len(nodes) == 1, nodes
new_node = nodes[0]
print("new skill_id:", new_node.skill_id, "| name:", new_node.name,
      "| actions:", len(new_node.actions), flush=True)

pk = WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl"
nm = pickle.load(open(pk, "rb"))
removed = nm.pop("skill_humanizer_2807e58f", None)
print("removed:", None if removed is None else removed.name, flush=True)
nm[new_node.skill_id] = new_node
with open(pk, "wb") as f:
    pickle.dump(nm, f)
print("saved:", pk, "| skills:", len(nm), flush=True)
