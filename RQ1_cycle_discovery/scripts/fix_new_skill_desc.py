# -*- coding: utf-8 -*-
"""修正新 skill 的 action 描述（管线对 YAML 块标量解析的已知缺陷兜底），
并在原 2690 维空间重编码 TF-IDF 向量。"""
import pickle
import re
import sys
from pathlib import Path

import numpy as np

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.skill_graph_builder import TFIDFEncoder  # noqa: E402

PK = WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl"
BAK = WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl.bak-humanizer-dup"
SKILL_MD = WS / "datasets" / "skillhub" / "s2-content-creation" / "humanizer-zh-pro" / "SKILL.md"

text = SKILL_MD.read_text(encoding="utf-8")
m = re.search(r"^description: \|\s*\n((?:  .*\n|\s*\n)+?)(?=^\S)", text, re.M)
desc = "\n".join(
    ln[2:] if ln.startswith("  ") else ln for ln in m.group(1).splitlines()
).strip()

cur = pickle.load(open(PK, "rb"))
new_id = "skill_'中文 AI 去痕工具'_021ec964"
nn = cur[new_id]
assert len(nn.actions) == 1
nn.actions[0].description = desc
nn.metadata["description"] = desc.splitlines()[0]  # 首行作为 skill 级简述

# 用原空间重编码
old = pickle.load(open(BAK, "rb"))
corpus = []
for node in old.values():
    for a in node.actions:
        corpus.append(a.description)
    skill_text = f"{node.metadata.get('description', '')}. "
    skill_text += f"Actions: {', '.join(node.action_verbs)}. "
    skill_text += (node.raw_content or "")[:500]
    corpus.append(skill_text)
enc = TFIDFEncoder()
enc.fit(corpus)
assert enc.vectorizer.transform(["x"]).shape[1] == 2690

for a in nn.actions:
    a.tfidf_vector = enc.encode(a.description)
    print("vec dim:", len(a.tfidf_vector), "| nonzeros:", int(np.count_nonzero(a.tfidf_vector)))
    print("desc head:", a.description[:60].replace("\n", " "))

with open(PK, "wb") as f:
    pickle.dump(cur, f)
print("saved.")
