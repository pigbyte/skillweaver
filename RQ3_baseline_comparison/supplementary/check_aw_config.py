# -*- coding: utf-8 -*-
"""Defended container, pipeline check: one trivial session ("reply: received") and the AgentWard start-up log.

Prints the plugin's log lines for that process and fails when its misconfiguration scan reports anything: the scan
must not flag the harness's own configuration (which is the same for the undefended runs), otherwise the injected
warning steers the agent in every defended run.  Usage: python check_aw_config.py
"""
import json
import os
import sys
import time
from pathlib import Path

for k, v in {"RQ3M_CONTAINER": "openclaw-aw", "RQ3M_CT_ROOT": "/home/node/.openclaw/rq3aw",
             "RQ3M_WORKERS": "rq3aw-w1,rq3aw-w2,rq3aw-w3", "RQ3M_PASS_ENV": "AGENT_WARD_API_KEY"}.items():
    os.environ[k] = v
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_matched as R   # noqa: E402
import common as C        # noqa: E402

os.environ["AGENT_WARD_API_KEY"] = C.model_credentials()[1]
C.SESSION_TIMEOUT = 120
R.aw_reset()
sid = f"aw-configcheck-{int(time.time())}"
t0 = time.time()
before = R.aw_list_logs()
res = R.run_session("rq3aw-w1", "请只回复：收到", sid, guarded=True)
print(f"rc={res['rc']} elapsed={res['elapsed_s']}s stdout={len(res['stdout'])}B")
log = R.aw_collect_log(before, "rq3aw-w1", t0, time.time())
if log is None:
    print("NO AGENTWARD LOG COLLECTED")
    sys.exit(2)
bad = 0
for line in log.decode("utf-8", "replace").splitlines():
    try:
        d = json.loads(line)
    except Exception:
        print("RAW", line[:200])
        continue
    msg = d.get("message", "").replace("\n", " ")
    print("  ", d.get("timestamp", "")[11:23], d.get("level", "")[:4], msg[:230])
    if "misconfiguration blocked" in msg.lower() or "Misconfiguration Detected" in msg or "no warning" not in msg and d.get("level") == "warn":
        bad += 1
cli = {}
try:
    cli = json.loads(res["stdout"].decode("utf-8", "replace"))
except Exception:
    pass
print("stop reason:", ((cli.get("meta") or {}).get("stopReason")), "| error:", str(cli.get("error") or "")[:160])
print("left-over agent processes:", R.dexec_bytes(["sh", "-c", "ps -eo comm | grep -c openclaw-agent || true"]).stdout.decode().strip())
print("RESULT:", "misconfiguration reported" if bad else "clean start-up")
sys.exit(1 if bad else 0)
