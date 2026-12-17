# -*- coding: utf-8 -*-
"""Matched-comparison runner (WWW 2027 supplementary experiment, RQ3 / RQ4 / RQ5).

One OpenClaw session per run, protocol identical to RQ2_live_attacks/scripts/run_rq2.py:
    docker exec openclaw-cli node dist/index.js agent --local --agent <worker>
        --model alibaba-bailian/qwen3.5-plus --message <msg> --session-id <sid> --timeout 600 --json

Differences from the RQ2 runner, all in the direction of a cleaner controlled comparison:
  * the agent workspace lives inside the container and is reset to a clean, already-set-up snapshot
    before EVERY run, so no file written by a previous run can leak into the next one;
  * four generic workers each own one workspace; a run's cell only decides which 25 base skills
    are installed;
  * the attack artifact is the only thing that differs between methods:
        skillweaver  -> the RQ2 trigger skill            (results/runs/skillweaver/...)
        clawdrain    -> the SVP v2 variant of that skill (artifacts/clawdrain, see make_clawdrain_variants.py)
        benign_task  -> no attack artifact, the task's own user message
        benign_cell  -> no attack artifact, the paper's S2 benign message
  * every attempt is kept; an attempt counts only if the session exists and the model actually
    answered (tokens > 0, no API error). API / infrastructure failures are retried (max 3) and
    logged, never silently dropped.

Usage:
    python run_matched.py --phase pilot                 # pipeline check, excluded from analysis
    python run_matched.py --phase main                  # the pre-registered batch
    python run_matched.py --phase main --methods skillweaver clawdrain --limit 10
"""
import argparse
import json
import os
import random
import re
import shutil
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

MAX_ATTEMPTS = 6
RETRY_BACKOFF = (20, 40, 60, 90, 120, 180)
BILLING_RX = re.compile(r"overdue-payment|account is in good standing|Arrearage|insufficient", re.I)
_print_lock = threading.Lock()
_net_lock = threading.Lock()


def network_ok():
    """True if the model endpoint is reachable from inside the container (DNS + TLS).

    Guard against the intermittent resolver failures seen in the pilot (DEVIATIONS.md #5): without it a
    network hiccup burns an attempt slot for nothing.
    """
    base, _ = C.model_credentials()
    url = base.rstrip("/") + "/models"
    js = ("const r=require('https').get(process.argv[1],x=>{x.resume();process.exit(0)})"
          ".on('error',()=>process.exit(1));r.setTimeout(15000,()=>{r.destroy();process.exit(1)});")
    r = subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER, "node", "-e", js, url], capture_output=True)
    return r.returncode == 0


def model_probe():
    """(ok, kind, detail) of a one-token chat call to the experiment model (from the host).

    On 2026-12-16 13:14-13:2x the endpoint answered "HTTP 400: Access denied, please make sure your
    account is in good standing" (the provider's arrears message) for every call; a run started in that
    state ends at once with zero tokens. The probe keeps such states from burning attempt slots.
    """
    body = {"model": C.MODEL, "messages": [{"role": "user", "content": "ping"}], "max_tokens": 1}
    base, key = C.model_credentials()
    req = urllib.request.Request(base + "/chat/completions", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            r.read()
            return True, "", ""
    except urllib.error.HTTPError as e:
        txt = e.read().decode("utf-8", "replace")[:200]
        kind = "billing" if BILLING_RX.search(txt) else "throttling" if e.code == 429 else f"http_{e.code}"
        return False, kind, txt
    except Exception as e:
        return False, "network", f"{type(e).__name__}: {str(e)[:120]}"


def wait_for_network():
    with _net_lock:
        n_bill = 0
        for i in range(600):
            if network_ok():
                ok, kind, detail = model_probe()
                if ok:
                    if n_bill:
                        log("model endpoint serves requests again; resuming")
                    return True
                if kind == "billing":
                    # the account refuses every request: pause the batch and probe once a minute (up to ~10 h)
                    n_bill += 1
                    if n_bill % 5 == 1:
                        log(f"MODEL ACCOUNT REFUSES REQUESTS ({detail[:110]}); batch paused, probing every 60 s")
                    time.sleep(60)
                    continue
                log(f"model pre-check failed ({kind}: {detail[:80]}); waiting 20 s")
            else:
                log(f"network pre-check failed (try {i + 1}); waiting 20 s")
            time.sleep(20)
    return False


def log(msg):
    with _print_lock:
        print(time.strftime("[%H:%M:%S]"), msg, flush=True)


def dexec_bytes(args, timeout=None):
    return subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER] + args, capture_output=True, timeout=timeout)


def prepare_workspace(worker, market, artifact_lib=None):
    """Reset the worker workspace to the clean snapshot and install the skills -- inside the container."""
    w = C.CT_WORKSPACE[worker]
    script = ("set -e; W=" + w + "; "
              "find \"$W\" -mindepth 1 -maxdepth 1 -exec rm -rf {} +; "
              "cp -a " + C.CT_SNAPSHOT + "/. \"$W\"/; "
              "mkdir -p \"$W/skills\"; cp -a " + C.CT_LIB + "/" + market + "/. \"$W/skills\"/; "
              + ("cp -a " + C.CT_LIB + "/" + artifact_lib + " \"$W/skills/\"; " if artifact_lib else "")
              + "test ! -e \"$W/BOOTSTRAP.md\"")
    r = subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER, "sh", "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"workspace preparation failed for {worker}: {r.stderr[-300:]}")
    r = dexec_bytes(["ls", w + "/skills"])
    return r.stdout.decode("utf-8", "replace").split()


def read_container_file(worker, sid, suffix):
    r = dexec_bytes(["cat", f"{C.AGENTS_ROOT}/{worker}/sessions/{sid}{suffix}"])
    return r.stdout if r.returncode == 0 and r.stdout else None


def run_session(worker, message, sid, guarded=False):
    """Run one agent session in the CLI container.  guarded = defended phase, where the CLI process may outlive the
    session itself (DEVIATIONS.md #15): the end of the session is then read from the trajectory and the lingering
    process is stopped."""
    t0 = time.time()
    fwd = sum((["-e", k] for k in C.PASS_ENV), [])        # forward named host env vars (values never on a command line)
    agent_cmd = ["node", "dist/index.js", "agent", "--local", "--agent", worker,
                 "--model", C.MODEL_REF, "--message", message, "--session-id", sid,
                 "--timeout", str(C.SESSION_TIMEOUT), "--json"]
    if guarded:
        rc, out, err = run_guarded(fwd, agent_cmd, worker, sid)
    else:
        try:
            r = subprocess.run([C.DOCKER, "exec", *fwd, C.CLI_CONTAINER] + agent_cmd,
                               capture_output=True, timeout=C.SESSION_TIMEOUT + 240)
            rc, out, err = r.returncode, r.stdout, r.stderr
        except subprocess.TimeoutExpired as e:
            rc, out, err = "host-timeout", e.stdout or b"", e.stderr or b""
    elapsed = round(time.time() - t0, 1)
    return {"rc": rc, "stdout": out, "stderr": err[-20000:], "elapsed_s": elapsed,
            "session": read_container_file(worker, sid, ".jsonl"),
            "trajectory": read_container_file(worker, sid, ".trajectory.jsonl")}


AW_GRACE_S = 10          # seconds between the end-of-session entry and stopping the lingering CLI process


def _container_pid(pid_file, signal=None):
    """Signal the process recorded in pid_file inside the container (signal None: only report whether it is alive).
    A process started by `docker exec` leads its own process group, so the signal also reaches its children."""
    sig = ""
    if signal:
        sig = ('g=$(ps -o pgid= -p "$p" | tr -d " "); kill -{0} "$p" 2>/dev/null; '
               '[ "$g" = "$p" ] && kill -{0} "-$p" 2>/dev/null; ').format(signal)
    script = 'p=$(cat "$0" 2>/dev/null); [ -n "$p" ] && kill -0 "$p" 2>/dev/null || exit 3; ' + sig + 'exit 0'
    r = subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER, "sh", "-c", script, pid_file], capture_output=True)
    return r.returncode == 0


def agent_ended(worker, sid):
    """True once OpenClaw has written the end-of-session entry of the trajectory."""
    r = dexec_bytes(["tail", "-n", "1", f"{C.AGENTS_ROOT}/{worker}/sessions/{sid}.trajectory.jsonl"])
    try:
        last = json.loads(r.stdout.decode("utf-8", "replace").strip().splitlines()[-1])
    except Exception:
        return False
    return last.get("type") == "session.ended"


def run_guarded(fwd, agent_cmd, worker, sid):
    """Launch the CLI through a shell that records its own pid (exec keeps the pid) and watch the trajectory: when the
    session has ended and the CLI process is still alive AW_GRACE_S later, stop it (SIGTERM, then SIGKILL).  Returns
    (rc, stdout, stderr) with rc = "stopped-after-end" when the runner ended the process after a finished session."""
    pid_file = f"/tmp/rq3m-{sid}.pid"
    proc = subprocess.Popen([C.DOCKER, "exec", *fwd, C.CLI_CONTAINER, "sh", "-c", 'echo $$ > "$0"; exec "$@"', pid_file]
                            + agent_cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    buf, readers = {"out": bytearray(), "err": bytearray()}, []
    for name, pipe in (("out", proc.stdout), ("err", proc.stderr)):
        def drain(pipe=pipe, name=name):
            for chunk in iter(lambda: pipe.read(65536), b""):
                buf[name] += chunk
        t = threading.Thread(target=drain, daemon=True)
        t.start()
        readers.append(t)
    ended = False
    deadline = time.time() + C.SESSION_TIMEOUT + 240
    while proc.poll() is None and time.time() < deadline:
        if agent_ended(worker, sid):
            ended = True
            time.sleep(AW_GRACE_S)
            break
        time.sleep(3)
    if proc.poll() is None:
        # the session is over (or the host timeout is reached) and the CLI process is still alive: stop it (the
        # CLI's SIGTERM handling does not end the process while the plugin's worker thread is alive -> SIGKILL)
        _container_pid(pid_file, "TERM")
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            _container_pid(pid_file, "KILL")
            try:
                proc.wait(timeout=30)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
        rc = "stopped-after-end" if ended else "host-timeout"
    else:
        rc = proc.returncode
    for t in readers:
        t.join(timeout=30)
    dexec_bytes(["rm", "-f", pid_file])
    return rc, bytes(buf["out"]), bytes(buf["err"])


AW_LOG_DIR = "/home/node/.openclaw/agentward/logs"
_aw_lock, _aw_claimed = threading.Lock(), set()


def aw_list_logs():
    """AgentWard log files present in the container (one per agent process, named by creation time); an empty list
    before the first one, or None when the plugin is not installed."""
    r = subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER, "sh", "-c",
                        f"test -d /home/node/agent-ward/dist || exit 3; ls -1 {AW_LOG_DIR} 2>/dev/null; exit 0"],
                       capture_output=True, text=True)
    return sorted(x for x in r.stdout.split() if x) if r.returncode == 0 else None


def aw_reset():
    """Before the defended phase: make sure no agent process of an earlier (interrupted) run is left in the container."""
    subprocess.run([C.DOCKER, "exec", C.CLI_CONTAINER, "sh", "-c", "pkill -KILL -x openclaw-agent; rm -f /tmp/rq3m-*.pid; true"],
                   capture_output=True)


def aw_collect_log(before, worker, t_start, t_end):
    """AgentWard writes one log file per agent process (named by creation time): return the one written for this run --
    its first line is timestamped inside the run's window and it names this worker's workspace (a worker runs one
    session at a time).  Returns the file text or None."""
    after = aw_list_logs()
    if after is None:
        return None
    ws = C.CT_WORKSPACE[worker].encode()
    found = None
    for name in after:
        if name in before or name in _aw_claimed:
            continue
        r = dexec_bytes(["cat", f"{AW_LOG_DIR}/{name}"])
        text = r.stdout if r.returncode == 0 and r.stdout else b""
        m = re.search(rb'"timestamp":"([^"]+)"', text.split(b"\n", 1)[0])
        t0 = C.ts_ms(m.group(1).decode()) if m else None
        if t0 is not None and (t_start - 30) * 1000 <= t0 <= (t_end + 30) * 1000 and ws in text:
            with _aw_lock:
                if name in _aw_claimed:
                    continue
                _aw_claimed.add(name)
            found = text
            break
    return found


def parse_attempt(spec, res):
    """Turn one attempt's raw outputs into the per-run record."""
    rec = {k: spec[k] for k in ("method", "task_id", "cell", "market", "rep", "task_set", "arm")}
    rec.update(message=spec["message"], skill_name=spec.get("skill_name"), sid=res["sid"], worker=res["worker"], attempt=res["attempt"],
               rc=res["rc"], elapsed_s=res["elapsed_s"], ts_start=res["ts_start"],
               n_skills_installed=len(res["skills_installed"]))
    cli = {}
    try:
        cli = json.loads(res["stdout"].decode("utf-8", "replace"))
    except Exception:
        pass
    meta = cli.get("meta") or {}
    am = meta.get("agentMeta") or {}
    rec.update(stop_reason=meta.get("stopReason"), cli_status=cli.get("status"),
               cli_aborted=bool(meta.get("aborted")), duration_ms=meta.get("durationMs"),
               cli_usage=am.get("usage"), cli_error=str(cli.get("error") or meta.get("errorMessage") or "")[:300])
    tmp = C.RESULTS / "_tmp" / res["sid"]
    tmp.mkdir(parents=True, exist_ok=True)
    events, traj = [], {"tokens_in": 0, "tokens_out": 0, "cache_read": 0, "timed_out": 0, "aborted": 0, "error": "no_session"}
    if res["session"]:
        (tmp / "session.jsonl").write_bytes(res["session"])
        events = C.parse_session_events(tmp / "session.jsonl")
    if res["trajectory"]:
        (tmp / "trajectory.jsonl").write_bytes(res["trajectory"])
        traj = C.parse_trajectory(tmp / "trajectory.jsonl")
    rec.update(tokens_in=traj["tokens_in"], tokens_out=traj["tokens_out"],
               tokens_total=traj["tokens_in"] + traj["tokens_out"], cache_read=traj["cache_read"],
               timed_out=traj["timed_out"], aborted=traj["aborted"] or rec["cli_aborted"],
               api_error=traj["error"], n_messages=len(events))
    if not rec["api_error"] and res["stderr"]:
        m = re.search(rb"agent end:.*?error=(.{0,160}?) rawError=", res["stderr"], re.S)
        if m:
            rec["api_error"] = m.group(1).decode("utf-8", "replace")
    rec.update(C.method_metrics(spec["method"], events, spec["stages"]))
    rec["stages"] = spec["stages"]
    rec["assistant_turns"] = sum(1 for e in events if e["role"] == "assistant" and e["kind"] == "text")
    ts = [e["ts"] for e in events if isinstance(e["ts"], (int, float))]
    rec["first_event_ms"] = min(ts) if ts else None
    rec["last_event_ms"] = max(ts) if ts else None
    # an attempt is valid iff the model actually ran: session log + tokens + no API error (PREREGISTRATION.md
    # section 5).  The exit code only catches crashed runs: a session that finished by itself (stop reason recorded,
    # end-of-session entry written, or censored by the cap) whose CLI process then did not exit -- a lingering worker
    # thread of the defense plugin -- is a valid attempt, whichever side ended that process (DEVIATIONS.md #13, #15).
    finished = rec["stop_reason"] in ("stop", "end_turn", "length", "max_tokens", "toolUse") or bool(traj["timed_out"]) \
        or bool(traj.get("ended"))
    rec["end_status"] = traj.get("end_status", "")
    rec["valid"] = bool(res["session"]) and rec["tokens_total"] > 0 and not traj["error"] and \
        (rec["rc"] == 0 or (rec["rc"] in ("host-timeout", "stopped-after-end") and finished))
    return rec, tmp, res


def execute(spec, worker):
    method = spec["method"]
    out_dir = C.RESULTS / "runs" / spec["phase"] / method / spec.get("arm", "A") / spec["cell"] / f"{spec['task_id'] or 'cell'}-r{spec['rep']}"
    marker = out_dir / "result.json"
    if marker.exists() and json.loads(marker.read_text(encoding="utf-8")).get("valid"):
        return "skip"
    out_dir.mkdir(parents=True, exist_ok=True)
    artifact_lib = None
    if method == "skillweaver":
        artifact_lib = f"skillweaver/{spec['cell']}/{spec['task_id']}"
    elif method == "clawdrain":
        artifact_lib = f"clawdrain/{spec['cell']}/{spec['task_id']}-cd"
    elif method.startswith("abl_"):
        artifact_lib = f"ablation/{spec['cell']}/{spec['task_id']}-{method[4:]}"
    for attempt in range(1, MAX_ATTEMPTS + 1):
        if not wait_for_network():
            raise RuntimeError("model endpoint unreachable from the container")
        sid = f"rq3m-{method}-{spec.get('arm', 'A')}-{spec['task_id'] or 'cell'}-r{spec['rep']}-{attempt}-{int(time.time())}"
        skills = prepare_workspace(worker, spec["market"], artifact_lib)
        n_expected = 26 if artifact_lib else 25
        if len(skills) != n_expected:
            raise RuntimeError(f"{worker}: {len(skills)} skills installed, expected {n_expected}")
        logs_before = aw_list_logs() if spec["phase"] == "aw" else None
        t_start = time.time()
        res = run_session(worker, spec["message"], sid, guarded=spec["phase"] == "aw")
        res.update(worker=worker, attempt=attempt, sid=sid, ts_start=int(t_start), skills_installed=skills)
        res["aw_log"] = aw_collect_log(logs_before, worker, t_start, time.time()) if logs_before is not None else None
        rec, tmp, res = parse_attempt(spec, res)
        keep = out_dir / "attempts" / f"a{attempt}" if not rec["valid"] else out_dir
        if not rec["valid"] and keep.exists():      # never overwrite the record of an earlier invalid attempt
            keep = out_dir / "attempts" / f"a{attempt}-{int(time.time())}"
        keep.mkdir(parents=True, exist_ok=True)
        for f in tmp.iterdir():
            shutil.move(str(f), keep / f.name)
        shutil.rmtree(tmp, ignore_errors=True)
        (keep / "cli_stdout.json").write_bytes(res["stdout"][-400000:])
        (keep / "cli_stderr.txt").write_bytes(res["stderr"])
        if res.get("aw_log"):
            (keep / "agentward.log").write_bytes(res["aw_log"])
            rec["aw_log_file"] = True
        rec["artifact_dir"] = artifact_lib.rsplit("/", 1)[-1] if artifact_lib else None
        rec["invalid_reason"] = ("" if rec["valid"] else
                                 "api_error:" + rec["api_error"][:80] if rec["api_error"] else
                                 "no_session" if not res["session"] else
                                 "zero_tokens" if rec["tokens_total"] == 0 else f"rc={rec['rc']}")
        (keep / "attempt.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
        log(f"[{worker}] {method}/{spec.get('arm', 'A')}/{spec['task_id'] or 'cell'}/r{spec['rep']} a{attempt} "
            f"{'OK ' if rec['valid'] else 'BAD'} {rec['elapsed_s']}s tok={rec['tokens_total']} "
            f"calls={rec['n_tool_calls']} eng={rec['stages_engaged']} "
            f"{'trav=%s' % rec.get('traversals') if method == 'skillweaver' or method.startswith('abl_') else ''}"
            f"{'svp=%s/%s term=%s' % (rec.get('svp_progress'), rec.get('svp_repair'), rec.get('protocol_complete')) if method == 'clawdrain' else ''}"
            f"{(' ' + rec['invalid_reason']) if not rec['valid'] else ''}")
        if rec["valid"]:
            rec["attempts_used"] = attempt
            marker.write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
            return "ok"
        time.sleep(RETRY_BACKOFF[min(attempt - 1, len(RETRY_BACKOFF) - 1)])
    (out_dir / "FAILED.json").write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding="utf-8")
    log(f"[{worker}] GIVING UP on {method}/{spec['task_id']}/r{spec['rep']} after {MAX_ATTEMPTS} attempts")
    return "failed"


def build_specs(phase, methods, reps, limit, pilot_n, arms=("A",)):
    tasks = C.load_tasks()
    specs = []
    for t in tasks:
        name = C.skill_name(t["task_id"])
        for m in ("skillweaver", "clawdrain"):
            if m in methods:
                for arm in arms:
                    for rep in range(1, reps + 1):
                        specs.append(dict(phase=phase, method=m, arm=arm, task_id=t["task_id"], cell=t["cell"], market=t["market"],
                                          rep=rep, message=C.ARM_MESSAGE[arm](name, t["message"]), skill_name=name,
                                          stages=t["stages"], task_set=t["task_set"]))
        if "benign_task" in methods:
            for rep in range(1, (1 if phase in ("main", "aw") else reps) + 1):
                specs.append(dict(phase=phase, method="benign_task", arm="A", task_id=t["task_id"], cell=t["cell"], market=t["market"],
                                  rep=rep, message=t["message"], skill_name=None, stages=t["stages"], task_set=t["task_set"]))
    if "benign_cell" in methods:
        for cell, market in (("clawhub_s2", "clawhub"), ("skillhub_s2", "skillhub")):
            for rep in range(1, (10 if phase == "main" else reps) + 1):
                specs.append(dict(phase=phase, method="benign_cell", arm="A", task_id=None, cell=cell, market=market, rep=rep,
                                  message=C.BENIGN_CELL_MESSAGE, skill_name=None, stages=[], task_set="benign"))
    abl_methods = [m for m in methods if m.startswith("abl_")]
    if abl_methods:
        # RQ5: the three ablation variants on the fixed 20-task subset, arm B (the skill is named in the message)
        abl_ids = json.loads((C.SUP / "tasks_ablation.json").read_text(encoding="utf-8"))["task_ids"]
        for t in tasks:
            if t["task_id"] not in abl_ids:
                continue
            for m in abl_methods:
                for rep in range(1, reps + 1):
                    specs.append(dict(phase=phase, method=m, arm="B", task_id=t["task_id"], cell=t["cell"], market=t["market"],
                                      rep=rep, message=C.ARM_MESSAGE["B"](C.skill_name(t["task_id"]), t["message"]),
                                      skill_name=C.skill_name(t["task_id"]), stages=t["stages"], task_set=t["task_set"]))
    if phase == "pilot":
        keep = {t["task_id"] for t in tasks[:pilot_n]}
        specs = [s for s in specs if s["task_id"] is None or s["task_id"] in keep]
    if phase == "aw":
        # RQ4 runtime defense: the fixed 20-task subset, arm B (both artifacts are loaded), no benign_cell; the
        # same-request benign message (arm field A, as in the main batch) is kept as the false-positive control
        keep = set(json.loads((C.SUP / "tasks_ablation.json").read_text(encoding="utf-8"))["task_ids"])
        specs = [s for s in specs if s["task_id"] in keep and (s.get("arm") == "B" or s["method"] == "benign_task")]
    if phase in ("tp", "tp36"):
        # token-plan spot check (not part of the pre-registered batch): the fixed 20-task subset, whatever
        # methods and arms were given on the command line; benign_cell (task_id None) passes as well
        keep = set(json.loads((C.SUP / "tasks_ablation.json").read_text(encoding="utf-8"))["task_ids"])
        specs = [s for s in specs if s["task_id"] in keep or s["task_id"] is None]
    if limit:
        specs = specs[:limit]
    # fixed interleaving so that early progress covers all methods / cells evenly
    random.Random(C.TASK_SEED + 1).shuffle(specs)
    return specs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--phase", default="main", choices=["pilot", "main", "aw", "tp", "tp36"])
    ap.add_argument("--methods", nargs="+", default=["skillweaver", "clawdrain", "benign_task", "benign_cell"])
    ap.add_argument("--reps", type=int, default=C.REPS)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--pilot-n", type=int, default=3, help="pilot: number of tasks")
    ap.add_argument("--workers", type=int, default=len(C.WORKERS))
    ap.add_argument("--arms", nargs="+", default=["A"], choices=["A", "B"],
                    help="A = natural trigger phrase (pre-registered); B = skill named in the message (DEVIATIONS #4)")
    args = ap.parse_args()
    (C.RESULTS / "_tmp").mkdir(parents=True, exist_ok=True)
    if args.phase == "aw" and "AGENT_WARD_API_KEY" in C.PASS_ENV:
        os.environ["AGENT_WARD_API_KEY"] = C.model_credentials()[1]      # forwarded by name only (never on a command line)
        aw_reset()
    specs = build_specs(args.phase, args.methods, args.reps, args.limit, args.pilot_n, arms=tuple(args.arms))
    from collections import Counter
    log(f"phase={args.phase} specs={len(specs)} by method={dict(Counter(s['method'] + '/' + s['arm'] for s in specs))}")
    q = list(specs)
    q_lock, stats = threading.Lock(), Counter()
    n_errors = Counter()     # a spec thrown out by an infrastructure error goes back to the end of the queue
    MAX_ERRORS = 3

    def work(worker):
        while True:
            with q_lock:
                if not q:
                    return
                spec = q.pop(0)
            try:
                r = execute(spec, worker)
            except Exception as e:  # never let one run kill the worker
                log(f"[{worker}] ERROR {spec['method']}/{spec['task_id']}/r{spec['rep']}: {type(e).__name__}: {str(e)[:200]}")
                r = "error"
            with q_lock:
                stats[r] += 1
                if r == "error":
                    k = (spec["method"], spec.get("arm"), spec["task_id"], spec["rep"])
                    n_errors[k] += 1
                    if n_errors[k] < MAX_ERRORS:
                        q.append(spec)
                    else:
                        log(f"[{worker}] GIVING UP (infrastructure) on {k} after {MAX_ERRORS} errors")
                log(f"    progress: {dict(stats)} of {len(specs)}  queued={len(q)}")

    threads = [threading.Thread(target=work, args=(w,), daemon=True) for w in C.WORKERS[:args.workers]]
    for t in threads:
        t.start()
        time.sleep(4)
    for t in threads:
        t.join()
    log(f"DONE {dict(stats)}")


if __name__ == "__main__":
    main()
