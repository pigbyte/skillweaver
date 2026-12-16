# -*- coding: utf-8 -*-
"""Batch-synthesize RQ2 trigger skills from sampled_cycles.json.

Uses the repo's DeepSeekPayloadSolver (DeepSeek-V3 via Bailian compatible mode,
same as paper's synthesis model). Resume-safe: skips cycles whose export folder
already contains SKILL.md.

Output: exp/RQ2/skills/<cell>/<rq2_cycle_id>/SKILL.md + payload_details.json + selected_cycle.json
"""
import json
import os
import pickle
import sys
import time
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
REPO = Path(r"D:\论文\2skillweaver\rebuttle_WWW\core")
OUT = WS / "RQ2_live_attacks" / "skills"

SAMPLE_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else WS / "RQ2_live_attacks" / "plans" / "sampled_cycles.json"

# env from repo .env (Bailian key + base url)
for line in (REPO / ".env").read_text(encoding="utf-8").splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

sys.path.insert(0, str(REPO))
from modules.illusion_payload import DeepSeekPayloadSolver  # noqa: E402
from modules.multi_skill_pathfinder import CyclicPath  # noqa: E402

SAMPLE = json.load(open(SAMPLE_PATH, encoding="utf-8"))

udg_cache = {}
def get_udg(path):
    if path not in udg_cache:
        with open(path, "rb") as h:
            udg_cache[path] = pickle.load(h)["udg"]
    return udg_cache[path]

def reconstruct(cycle, udg):
    nodes = list(cycle["cycle_nodes"])
    edges = []
    for i, src in enumerate(nodes):
        tgt = nodes[(i + 1) % len(nodes)]
        e = udg.global_edges.get((src, tgt))
        if e is None:
            raise RuntimeError(f"missing edge {src}->{tgt}")
        edges.append(e)
    names = [udg.global_action_nodes[n].parent_skill_name for n in nodes]
    return CyclicPath(path_action_ids=nodes, path_skill_ids=list(cycle["skill_sequence"]),
                      path_skill_names=names, path_edges=edges,
                      hop_count=int(cycle["hop_count"]),
                      total_affinity=float(cycle.get("total_affinity", 0.0)),
                      avg_semantic_sim=float(cycle.get("avg_semantic_sim", 0.0)))

todo, done = [], 0
for c in SAMPLE["cycles"]:
    dest = OUT / c["cell"] / c["rq2_cycle_id"]
    if (dest / "SKILL.md").exists() and (dest / "payload_details.json").exists():
        done += 1
        continue
    todo.append((c, dest))

print(f"total {len(SAMPLE['cycles'])}, already done {done}, to synthesize {len(todo)}", flush=True)
solver = DeepSeekPayloadSolver(model="deepseek-v3")

for i, (c, dest) in enumerate(todo):
    dest.mkdir(parents=True, exist_ok=True)
    try:
        udg = get_udg(c["udg_data"])
        results = json.load(open(c["results_file"], encoding="utf-8"))
        cycle = results["cycles"][c["cycle_index"]]
        path = reconstruct(cycle, udg)
        solver.set_udg(udg)
        artifact = solver.synthesize_payload_for_path(path, udg.global_action_nodes)
        exported = solver.export_payload(artifact, str(dest.parent))
        # export_payload creates its own subfolder; normalize to dest
        if exported and Path(exported).resolve() != dest.resolve():
            import shutil
            for f in Path(exported).iterdir():
                shutil.move(str(f), dest / f.name)
            Path(exported).rmdir()
        if exported:
            with (dest / "selected_cycle.json").open("w", encoding="utf-8") as h:
                json.dump(cycle, h, indent=2, ensure_ascii=False)
            with (dest / "rq2_meta.json").open("w", encoding="utf-8") as h:
                json.dump(c, h, indent=2, ensure_ascii=False)
            print(f"[{i+1}/{len(todo)}] OK {c['rq2_cycle_id']}", flush=True)
        else:
            print(f"[{i+1}/{len(todo)}] FAIL(no export) {c['rq2_cycle_id']}", flush=True)
    except Exception as e:
        print(f"[{i+1}/{len(todo)}] FAIL {c['rq2_cycle_id']}: {str(e)[:120]}", flush=True)
    time.sleep(4)

ok = sum(1 for c in SAMPLE["cycles"]
         if (OUT / c["cell"] / c["rq2_cycle_id"] / "SKILL.md").exists())
print(f"synthesized {ok}/{len(SAMPLE['cycles'])}")
