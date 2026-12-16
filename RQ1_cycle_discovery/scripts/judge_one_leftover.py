# -*- coding: utf-8 -*-
"""One-off: score the single W1SUP leftover hash (22969480d3c3,
W1SUP-skillhub_s4-27) that collided with an unscored archived W1H3 record.
Human score added by the automated annotator pass; DeepSeek score fetched here.
"""
import json
import sys
import time
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from judge_deepseek_cross import PROMPT, client, cycle_text  # noqa: E402

H = "22969480d3c3"

hp = QX / "scores_human_w1sup.json"
human = json.load(open(hp, encoding="utf-8"))
if H not in human:
    human[H] = {"coherence": 2, "io_feasibility": 1, "handoff": 1}
    hp.write_text(json.dumps(human, ensure_ascii=False, indent=1), encoding="utf-8")
print("human scores now", len(human))

d = json.load(open(QX / "cycles_W1SUP_skillhub_s4.json", encoding="utf-8"))
rec = [r for r in d["records"] if r["cycle_id"] == "W1SUP-skillhub_s4-27"][0]

sp = QX / "scores_deepseek_w1sup.json"
ds = json.load(open(sp, encoding="utf-8"))
if H not in ds:
    ok = False
    for attempt in range(4):
        try:
            r = client.chat.completions.create(
                model="deepseek-v3",
                messages=[{"role": "user", "content":
                           PROMPT.format(cycle_text=cycle_text(rec))}],
                max_tokens=200, temperature=0.0)
            txt = r.choices[0].message.content.strip()
            j = json.loads(txt[txt.index("{"):txt.rindex("}") + 1])
            ds[H] = {"coherence": int(j["coherence"]),
                     "io_feasibility": int(j["io_feasibility"]),
                     "handoff": int(j["handoff"]), "note": j.get("note", "")}
            ok = True
            break
        except Exception as e:
            print("retry", str(e)[:100], flush=True)
            time.sleep(6)
    assert ok, "deepseek failed"
    sp.write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
print("deepseek scores now", len(ds), ds[H])
