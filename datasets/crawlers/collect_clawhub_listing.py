# -*- coding: utf-8 -*-
"""Resumable ClawHub listing collector (run repeatedly until target reached)."""
import json
import sys
import time
import urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import DATASETS_V2, http_get_json  # noqa: E402

LIST_URL = "https://clawhub.ai/api/v1/skills"
TARGET = 6000

DATASETS_V2.mkdir(parents=True, exist_ok=True)
state_path = DATASETS_V2 / "_clawhub_collect_state.json"

if state_path.exists():
    state = json.loads(state_path.read_text(encoding="utf-8"))
    items, cursor = state["items"], state["cursor"]
    print(f"resuming: {len(items)} collected")
else:
    items, cursor = [], None

deadline = time.time() + 260
while len(items) < TARGET and time.time() < deadline:
    q = {"limit": 100, "sort": "downloads", "order": "desc"}
    if cursor:
        q["cursor"] = cursor
    url = LIST_URL + "?" + urllib.parse.urlencode(q)
    try:
        d = http_get_json(url, timeout=15)
    except Exception as e:  # noqa: BLE001
        print("page error:", e)
        time.sleep(2)
        continue
    batch = d.get("items", [])
    if not batch:
        break
    items.extend(batch)
    cursor = d.get("nextCursor")
    state_path.write_text(
        json.dumps({"items": items, "cursor": cursor}), encoding="utf-8"
    )
    print(f"collected {len(items)}", flush=True)
    if not cursor:
        break
    time.sleep(0.15)

print(f"total now: {len(items)}")
if len(items) >= TARGET or not cursor:
    (DATASETS_V2 / "_clawhub_listing.json").write_text(
        json.dumps(items, ensure_ascii=False), encoding="utf-8"
    )
    print("listing complete -> _clawhub_listing.json")
else:
    print("not finished; run again to resume")
