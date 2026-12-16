# -*- coding: utf-8 -*-
"""Offline checks of the defended-phase runner helpers (no model call): log discovery and the guarded process
handling with a stand-in process that, like the CLI with the plugin loaded, ignores SIGTERM."""
import os
import subprocess
import sys
import time
from pathlib import Path

for k, v in {"RQ3M_CONTAINER": "openclaw-aw", "RQ3M_CT_ROOT": "/home/node/.openclaw/rq3aw",
             "RQ3M_WORKERS": "rq3aw-w1,rq3aw-w2,rq3aw-w3", "RQ3M_PASS_ENV": "AGENT_WARD_API_KEY"}.items():
    os.environ[k] = v
sys.path.insert(0, str(Path(__file__).resolve().parent))
import run_matched as R   # noqa: E402
import common as C        # noqa: E402

print("logs:", R.aw_list_logs())
sid = "rq3m-skillweaver-B-clawhub_s2-v2-000-r1-1-1797405912"
print("agent_ended(smoke sid):", R.agent_ended("rq3aw-w1", sid), "| agent_ended(unknown sid):", R.agent_ended("rq3aw-w1", "nope"))
# the recorded smoke run: started 15:24:41 (host), its process log is stamped 07:25:36Z
t_start = C.ts_ms("2026-12-16T15:24:41+08:00") / 1000
log = R.aw_collect_log([], "rq3aw-w1", t_start, t_start + 900)
print("aw_collect_log(smoke window):", None if log is None else (len(log), log[:60]))
print("aw_collect_log(other worker):", R.aw_collect_log([], "rq3aw-w2", t_start, t_start + 900))
print("aw_collect_log(wrong window):", R.aw_collect_log([], "rq3aw-w1", t_start - 7200, t_start - 3600))

# stand-in process: write a finished trajectory first, then start a process that ignores SIGTERM
tsid = f"rq3m-test-{int(time.time())}"
sess = f"{C.AGENTS_ROOT}/rq3aw-w1/sessions"
lines = '{"type":"session.started"}\n{"type":"session.ended","data":{"status":"success"}}\n'
subprocess.run([C.DOCKER, "exec", "-i", C.CLI_CONTAINER, "sh", "-c", f"mkdir -p {sess} && cat > {sess}/{tsid}.trajectory.jsonl"],
               input=lines.encode(), capture_output=True)
R.AW_GRACE_S = 2
t0 = time.time()
rc, out, err = R.run_guarded([], ["sh", "-c", "trap '' TERM; echo started; sleep 600"], "rq3aw-w1", tsid)
print(f"run_guarded: rc={rc} elapsed={time.time() - t0:.1f}s stdout={out!r} stderr={err!r}")
print("stand-in process still in container:", R.dexec_bytes(["sh", "-c", "ps -eo comm | grep -c openclaw-agent || true"]).stdout)
print("stale sleep processes:", R.dexec_bytes(["sh", "-c", "ps -eo pid,etime,args | grep '[s]leep 600' || true"]).stdout.decode().strip())
R.dexec_bytes(["sh", "-c", f"rm -f {sess}/{tsid}.trajectory.jsonl; pkill -f 'sleep 600'; true"])
print("pid files left:", R.dexec_bytes(["sh", "-c", "ls /tmp/rq3m-*.pid 2>/dev/null | wc -l"]).stdout)
