# -*- coding: utf-8 -*-
"""DeepSeek-as-judge for the eta=0.55 unique cycles. Same prompt as before.
Writes scores_deepseek_eta055.json {hash: {...}}. Resume-safe.
"""
import json
import sys
import time
from pathlib import Path

from openai import OpenAI

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"
sys.path.insert(0, str(WS / "RQ1_cycle_discovery" / "scripts"))
from dedupe_cross import canon_hash, load_records, sheet_line  # noqa: E402
from judge_deepseek_cross import PROMPT, client, cycle_text  # noqa: E402

def main():
    out_path = QX / "scores_deepseek_eta055.json"
    scores = {}
    if out_path.exists():
        scores = json.load(open(out_path, encoding="utf-8"))

    mapping = json.load(open(QX / "dedupe_mapping_eta055.json", encoding="utf-8"))
    todo_ids = set(mapping["unique_new"].values())
    recs = [r for r in load_records(QX, "cycles_W*T15_*.json") if r["cycle_id"] in todo_ids]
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
            out_path.write_text(json.dumps(scores, ensure_ascii=False, indent=1),
                                encoding="utf-8")
            print(f"  {i+1}/{len(todo)} done", flush=True)
    out_path.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"saved {len(scores)} -> {out_path}", flush=True)

if __name__ == "__main__":
    main()
