# -*- coding: utf-8 -*-
"""One-off: dual-review the 2 leftover fine-eta hashes that collided with
unscored archived records (same issue as the W1H3 leftover)."""
import json
import sys
import time
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from judge_deepseek_cross import PROMPT, client, cycle_text  # noqa: E402

LEFT = {
    "568ff4a90819": ("e0.580tm0.30_clawhub_s1", "e0.580tm0.30-clawhub_s1-0",
                     (2, 2, 1)),
    "7c3763c0f556": ("e0.580tm0.30_clawhub_s4", "e0.580tm0.30-clawhub_s4-0",
                     (2, 2, 1)),
}

hp = QX / "scores_human_fineeta.json"
human = json.load(open(hp, encoding="utf-8"))
sp = QX / "scores_deepseek_fineeta.json"
ds = json.load(open(sp, encoding="utf-8"))

for h, (f, cid, (c, i, hf)) in LEFT.items():
    if h not in human:
        human[h] = {"coherence": c, "io_feasibility": i, "handoff": hf}
    if h not in ds:
        rec = [r for r in json.load(open(QX / f"cycles_{f}.json",
                                         encoding="utf-8"))["records"]
               if r["cycle_id"] == cid][0]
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
                ds[h] = {"coherence": int(j["coherence"]),
                         "io_feasibility": int(j["io_feasibility"]),
                         "handoff": int(j["handoff"]), "note": j.get("note", "")}
                ok = True
                break
            except Exception as e:
                print("retry", str(e)[:100], flush=True)
                time.sleep(6)
        assert ok, f"deepseek failed for {h}"
    print(h, "human", human[h], "ds", ds[h])

hp.write_text(json.dumps(human, ensure_ascii=False, indent=1), encoding="utf-8")
sp.write_text(json.dumps(ds, ensure_ascii=False, indent=1), encoding="utf-8")
print("human:", len(human), "ds:", len(ds))
