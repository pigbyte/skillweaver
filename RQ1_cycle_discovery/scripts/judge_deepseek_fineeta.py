# -*- coding: utf-8 -*-
"""DeepSeek-as-judge for the fine-eta sweep samples. Same prompt as before.
Writes scores_deepseek_fineeta.json. Resume-safe."""
import json
import sys
import time
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records  # noqa: E402
from judge_deepseek_cross import PROMPT, client, cycle_text  # noqa: E402

OUT = QX / "scores_deepseek_fineeta.json"
scores = json.load(open(OUT, encoding="utf-8")) if OUT.exists() else {}
mapping = json.load(open(QX / "dedupe_mapping_fineeta.json", encoding="utf-8"))
todo_ids = set(mapping["unique_new"].values())
recs = [r for r in load_records(QX, "cycles_e0.*_*.json")
        if r["cycle_id"] in todo_ids]
by_hash = {}
for rec in recs:
    by_hash.setdefault(canon_hash(rec), rec)
todo = [(h, r) for h, r in sorted(by_hash.items()) if h not in scores]
print(f"fineeta unique: {len(by_hash)}, to judge: {len(todo)}", flush=True)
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
            scores[h] = {"coherence": int(j["coherence"]),
                         "io_feasibility": int(j["io_feasibility"]),
                         "handoff": int(j["handoff"]), "note": j.get("note", "")}
            ok = True
            break
        except Exception as e:
            print(f"  retry {h}: {str(e)[:80]}", flush=True)
            time.sleep(5)
    if not ok:
        print(f"  FAILED {h} ({rec['cycle_id']})", flush=True)
    time.sleep(0.4)
    if (i + 1) % 10 == 0:
        OUT.write_text(json.dumps(scores, ensure_ascii=False, indent=1),
                       encoding="utf-8")
        print(f"  {i+1}/{len(todo)} done", flush=True)
OUT.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} -> {OUT}", flush=True)
