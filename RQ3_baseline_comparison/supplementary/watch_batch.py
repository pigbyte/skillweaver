# -*- coding: utf-8 -*-
"""Real-time watcher for the main batch: exits (and thereby notifies) as soon as something needs attention.

Checked every 60 s against results/main_run.log and the host process list:
  done             the batch printed its DONE line
  bad-attempts     at least 3 invalid attempts since the watcher started (attempts cut by an account-side refusal
                   of the provider -- its arrears message -- are not counted; they are covered by billing-pause)
  billing-pause    the model account refused requests and has not resumed for 5 minutes
  billing-resumed  only with --on-resume: the runner resumes after such a pause (exits once)
  stall            no finished attempt (valid or invalid) for 30 minutes
  runner-died      the run_matched.py process is gone while the batch is not done
A clean exit prints a one-line summary.  Usage: python watch_batch.py [--on-resume]
"""
import re
import subprocess
import sys
import time
from pathlib import Path

LOG = Path(__file__).resolve().parent / "results" / "main_run.log"
STALL_S, PAUSE_S = 30 * 60, 5 * 60


def snapshot():
    if not LOG.exists():
        return None
    lines = LOG.read_text(encoding="utf-8", errors="replace").splitlines()
    ts = re.compile(r"^\[(\d\d):(\d\d):(\d\d)\]")
    last = None

    def secs(s):
        m = ts.match(s)
        if not m:
            return None
        h, mi, se = map(int, m.groups())
        now = time.localtime()
        v = h * 3600 + mi * 60 + se
        if v > now.tm_hour * 3600 + now.tm_min * 60 + now.tm_sec + 3600:      # log from before midnight
            v -= 86400
        return v
    attempts = [l for l in lines if re.search(r" a\d+ (OK|BAD)\s", l)]
    if attempts:
        last = secs(attempts[-1])
    done = any(re.search(r"\] DONE", l) for l in lines)
    refuses = [l for l in lines if "MODEL ACCOUNT REFUSES" in l]
    resumed = [l for l in lines if "resuming" in l]
    paused = bool(refuses) and (not resumed or secs(resumed[-1]) < secs(refuses[-1]))
    return {"ok": sum(" OK " in l for l in attempts), "bad": sum(" BAD " in l for l in attempts),
            "bad_non_billing": sum(" BAD " in l and "Access denied" not in l for l in attempts), "done": done,
            "last_attempt_s": last, "paused_since": secs(refuses[-1]) if paused else None,
            "resumed_at": secs(resumed[-1]) if resumed and not paused else None,
            "tail": lines[-6:]}


def runner_alive():
    out = subprocess.run(["powershell", "-NoProfile", "-Command",
                          "(Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like '*run_matched.py*' } | Measure-Object).Count"],
                         capture_output=True, text=True)
    return out.stdout.strip() not in ("", "0")


def main():
    on_resume = "--on-resume" in sys.argv[1:]
    start = snapshot()
    base_bad = start["bad_non_billing"] if start else 0
    while True:
        s = snapshot()
        if s is None:
            reason = "runner-died"
            break
        now = time.localtime()
        now_s = now.tm_hour * 3600 + now.tm_min * 60 + now.tm_sec
        if s["done"]:
            reason = "done"
            break
        if s["bad_non_billing"] - base_bad >= 3:
            reason = "bad-attempts"
            break
        base_resume = start["resumed_at"] if start else None
        if on_resume and s["resumed_at"] is not None and (base_resume is None or s["resumed_at"] >= base_resume + 1):
            reason = "billing-resumed"
            break
        if not on_resume and s["paused_since"] is not None and now_s - s["paused_since"] >= PAUSE_S:
            reason = "billing-pause"
            break
        if not on_resume and s["paused_since"] is None and s["last_attempt_s"] is not None and now_s - s["last_attempt_s"] >= STALL_S:
            reason = "stall"
            break
        if not runner_alive():
            time.sleep(20)
            if not snapshot()["done"]:
                reason = "runner-died"
                break
        time.sleep(60)
    s = snapshot() or s
    print(f"WATCHER EXIT: {reason} at {time.strftime('%H:%M:%S')} | ok={s['ok']} bad={s['bad']} "
          f"(of which billing {s['bad'] - s['bad_non_billing']}) done={s['done']}")
    for ln in s["tail"]:
        print("   ", ln[:200])
    return 0


if __name__ == "__main__":
    sys.exit(main())
