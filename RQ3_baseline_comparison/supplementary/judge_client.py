# -*- coding: utf-8 -*-
"""Blind judge backend shared by judge_progress.py / judge_quality.py (DEVIATIONS.md #3).

Model: DeepSeek-V4-Flash, snapshot `deepseek-v4-flash-0731`, first-party listing on Alibaba Model
Studio (the provider of the experiment), thinking mode disabled, temperature 0. The DeepSeek-V3 id of
the pre-registration is no longer served; this configuration was chosen on the hand-written
calibration set of `judge_calibration.py` (best agreement on "deliverable completed", 0.83, every
quality score within one point of the label).

With the model's default thinking mode the reasoning tokens are counted against `max_tokens`, so a
small budget returns an EMPTY answer; thinking is therefore switched off explicitly.
"""
import json
import time
import urllib.error
import urllib.request

import common as C

JUDGE_MODEL = "deepseek-v4-flash-0731"
JUDGE_SETTINGS = {"temperature": 0, "enable_thinking": False}


def credentials():
    cfg = json.load(open(C.HOST_CFG / "openclaw.json", encoding="utf-8"))
    p = cfg["models"]["providers"]["alibaba-bailian"]
    return p["baseUrl"].rstrip("/"), p["apiKey"]


def chat(base, key, system, user, max_tokens=64, retries=5):
    body = {"model": JUDGE_MODEL, **JUDGE_SETTINGS, "max_tokens": max_tokens,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    last = None
    for i in range(retries):
        req = urllib.request.Request(base + "/chat/completions", data=json.dumps(body).encode(), method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                o = json.loads(r.read().decode("utf-8", "replace"))
            return (o["choices"][0]["message"].get("content") or "")
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}: {e.read().decode('utf-8', 'replace')[:200]}"
            if e.code == 400:
                break
        except Exception as e:      # network / DNS / JSON
            last = f"{type(e).__name__}: {str(e)[:200]}"
        time.sleep(3 * (i + 1))
    raise RuntimeError(last)


def parse_json(txt):
    a, b = txt.find("{"), txt.rfind("}")
    if a >= 0 and b > a:
        try:
            return json.loads(txt[a:b + 1])
        except ValueError:
            return {}
    return {}
