# -*- coding: utf-8 -*-
"""Build datasets manifest for RQ1: per scenario per skill metadata."""
import json
import pickle
import sys
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
DS = WS / "datasets"
OUT = WS / "datasets" / "manifests"

SCEN = [("skillhub", "s1-office-collaboration"), ("skillhub", "s2-content-creation"),
        ("skillhub", "s3-data-analysis"), ("skillhub", "s4-customer-service"),
        ("clawhub", "s1-office-collaboration"), ("clawhub", "s2-content-creation"),
        ("clawhub", "s3-data-analysis"), ("clawhub", "s4-customer-service")]

sys.path.insert(0, r"D:\论文\2skillweaver\rebuttle_WWW\core")

manifest = {}
for src, scen in SCEN:
    key = f"{src}_{scen.split('-')[0]}"
    nm = pickle.load(open(WS / "RQ1_cycle_discovery" / "parsed" / f"{key}.pkl", "rb"))
    by_name = {n.name: n for n in nm.values()}
    rows = []
    for d in sorted((DS / src / scen).iterdir()):
        if not d.is_dir():
            continue
        meta = json.load(open(d / "_meta.json", encoding="utf-8")) if (d / "_meta.json").exists() else {}
        node = by_name.get(d.name)
        rows.append({
            "skill": d.name,
            "downloads": meta.get("downloads"),
            "source": meta.get("source") or src,
            "file_bytes": (d / "SKILL.md").stat().st_size,
            "actions": len(node.actions) if node else None,
        })
    manifest[key] = rows
    total_a = sum(r["actions"] or 0 for r in rows)
    print(f"{key}: {len(rows)} skills, {total_a} actions, "
          f"avg {total_a/len(rows):.1f} actions/skill")

(OUT / "manifest.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

# markdown table
lines = ["# RQ1 Skill Dataset Manifest", "",
         "Sources: skillhub (dev set), clawhub (test set). 25 skills per scenario,",
         "selected by download count within each scenario. `_meta.json` in each",
         "skill folder records source page and download count.", "",
         "| Scenario | Skills | Total actions | Avg actions/skill | Max actions |",
         "|---|---|---|---|---|"]
for key, rows in manifest.items():
    acts = [r["actions"] or 0 for r in rows]
    lines.append(f"| {key} | {len(rows)} | {sum(acts)} | {sum(acts)/len(acts):.1f} | {max(acts)} |")
(OUT / "manifest.md").write_text("\n".join(lines), encoding="utf-8")
print("written to", OUT)
