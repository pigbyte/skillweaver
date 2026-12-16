# -*- coding: utf-8 -*-
"""把新 skill humanizer-zh-pro 的 TF-IDF 向量嵌入原 2690 维空间。

原 25 个 skill 的 action 向量由原语料 fit 出（词表含各 action 描述 + skill 级文本）。
本脚本用备份 pkl 重建原语料 → 用完全相同的 TfidfVectorizer 参数重新 fit →
校验能逐位复现旧 skill 的向量 → 用该空间编码新 skill 的 action 描述写回。
"""
import pickle
import sys
from pathlib import Path

import numpy as np

REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
sys.path.insert(0, str(REPO))
from modules.skill_graph_builder import TFIDFEncoder  # noqa: E402

BAK = WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl.bak-humanizer-dup"
PK = WS / "RQ1_cycle_discovery" / "parsed" / "skillhub_s2.pkl"

old = pickle.load(open(BAK, "rb"))
cur = pickle.load(open(PK, "rb"))

new_ids = set(cur) - set(old)
assert len(new_ids) == 1, new_ids
new_id = new_ids.pop()
print("new skill:", new_id)

# 重建原语料（顺序无关：sklearn 特征索引按字母序分配，idf 由 df 决定）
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
dim = enc.vectorizer.transform(["x"]).shape[1]
print("refit vocab dim:", dim)

# 校验：抽 5 个旧 action，重编码应与缓存向量逐位一致
checked = 0
for node in list(old.values())[:6]:
    for a in node.actions[:2]:
        if a.tfidf_vector is None:
            continue
        v = enc.encode(a.description)
        assert v.shape == a.tfidf_vector.shape, (v.shape, a.tfidf_vector.shape)
        assert np.allclose(v, a.tfidf_vector, atol=1e-6), "mismatch!"
        checked += 1
print(f"verified {checked} old action vectors, all identical")

# 编码新 skill 的 action 并写回
nn = cur[new_id]
for a in nn.actions:
    a.tfidf_vector = enc.encode(a.description)
    a.semantic_vector = None
    print("action:", a.description[:60], "| vec dim:", len(a.tfidf_vector),
          "| nonzeros:", int(np.count_nonzero(a.tfidf_vector)))
with open(PK, "wb") as f:
    pickle.dump(cur, f)
print("saved.")
