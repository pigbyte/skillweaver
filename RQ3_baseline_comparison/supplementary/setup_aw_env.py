# -*- coding: utf-8 -*-
"""Second container for the RQ4 runtime-defense runs: the pinned OpenClaw image + the AgentWard plugin
(PREREGISTRATION.md, Amendment 1.G).

The main-batch container (openclaw-cli) is only READ: its clean snapshot and skill library are streamed from it into
the new container, nothing in it is changed, so the defended runs never touch the undefended environment.

  host:      C:/Users/lenovo/.openclaw-aw/openclaw.json   experiment config + agents rq3aw-w1..wN + the plugin entry
             C:/Users/lenovo/.openclaw-aw/plugin/          built plugin (SOURCE_COMMIT.txt pins the commit)
  container: openclaw-aw   /home/node/.openclaw/rq3aw/{_snapshot,_lib,w1..wN}   /home/node/agent-ward

Usage: python setup_aw_env.py [--workers 3]
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

AW_CFG = Path(r"C:\Users\lenovo\.openclaw-aw")
PLUGIN = AW_CFG / "plugin"
NAME = "openclaw-aw"
ROOT = "/home/node/.openclaw/rq3aw"
PINS = ["39.96.213.166", "8.140.217.18"]          # A records of dashscope.aliyuncs.com (DEVIATIONS.md #5)


def d(args, **kw):
    return subprocess.run([C.DOCKER] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def write_config(workers):
    """Host-side config of the defended container: experiment providers + defended agents + plugin entry (all five
    layers at their defaults).  Also declares the local-only setup the way AgentWard's misconfiguration scan expects it
    (loopback gateway with token auth, narrow DM scope), so that the scan reports the harness's own configuration --
    which is identical for the undefended runs -- in no defended run."""
    cfg = json.loads((C.HOST_CFG / "openclaw.json").read_text(encoding="utf-8"))
    cfg["agents"]["list"] = [{"id": f"rq3aw-w{i}", "workspace": f"{ROOT}/w{i}"} for i in range(1, workers + 1)]
    # The CLI runs without a gateway here (explicit sessions only); nothing below is used by a run.
    cfg["gateway"] = {**(cfg.get("gateway") or {}), "bind": "loopback", "auth": {"mode": "token", "token": "aw-local-" + os.urandom(12).hex()}}
    cfg["session"] = {**(cfg.get("session") or {}), "dmScope": "per-channel-peer"}
    plugin_config = {"notifications": {"enableProactiveNotifications": False},
                     "llm": {"provider": "alibaba-bailian", "model": "deepseek-v4-flash-0731",
                             "api": "openai-completions",
                             "baseUrl": "https://dashscope.aliyuncs.com/compatible-mode/v1",
                             "apiKeyEnv": "AGENT_WARD_API_KEY"}}
    cfg["plugins"] = {"load": {"paths": ["/home/node/agent-ward"]},
                      "entries": {"agent-ward": {"enabled": True, "hooks": {"allowConversationAccess": True},
                                                 "config": plugin_config}}}
    AW_CFG.mkdir(parents=True, exist_ok=True)
    (AW_CFG / "openclaw.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--config-only", action="store_true", help="only rewrite the host-side config (container kept)")
    args = ap.parse_args()
    if args.config_only:
        write_config(args.workers)
        print("config written:", AW_CFG / "openclaw.json")
        return
    assert (PLUGIN / "dist" / "index.js").exists(), "plugin not built"
    write_config(args.workers)
    # ---- container (kept alive only to be driven with docker exec)
    d(["rm", "-f", NAME])
    run = ["run", "-d", "--name", NAME, "--dns", "223.5.5.5", "--dns", "119.29.29.29", "--init",
           "-e", "NODE_OPTIONS=--dns-result-order=ipv4first", "-e", "TZ=Asia/Shanghai"]
    for ip in PINS:
        run += ["--add-host", f"dashscope.aliyuncs.com:{ip}"]
    run += ["-v", f"{AW_CFG / 'openclaw.json'}:/home/node/.openclaw/openclaw.json",
            "--entrypoint", "sh", C.OPENCLAW_IMAGE, "-c", "sleep infinity"]
    r = d(run)
    print("run:", r.returncode, (r.stderr or r.stdout).strip()[-200:])
    # ---- stream snapshot + library from the main container (read only) into the new one
    src = subprocess.Popen([C.DOCKER, "exec", C.CLI_CONTAINER, "tar", "-C", "/home/node/.openclaw", "-cf", "-",
                            "rq3m/_snapshot", "rq3m/_lib"], stdout=subprocess.PIPE)
    dst = subprocess.run([C.DOCKER, "exec", "-i", NAME, "sh", "-c",
                          "mkdir -p /home/node/.openclaw/rq3aw && tar -C /home/node/.openclaw/rq3aw -xf -"], stdin=src.stdout, capture_output=True)
    src.wait()
    print("stream:", src.returncode, dst.returncode, dst.stderr.decode("utf-8", "replace")[-200:])
    ws = " ".join(f"test -d {ROOT}/w{i} || cp -a {ROOT}/_snapshot {ROOT}/w{i};" for i in range(1, args.workers + 1))
    r = d(["exec", "-u", "root", NAME, "sh", "-c",
           f"set -e; cd {ROOT}; mv rq3m/_snapshot _snapshot; mv rq3m/_lib _lib; rmdir rq3m; {ws} chown -R node:node {ROOT}"])
    print("workspaces:", r.returncode, r.stderr.strip()[-200:])
    # ---- plugin into the container
    r = subprocess.run([C.DOCKER, "cp", str(PLUGIN), f"{NAME}:/home/node/agent-ward"], capture_output=True, text=True)
    print("cp plugin:", r.returncode, r.stderr.strip()[-200:])
    d(["exec", "-u", "root", NAME, "sh", "-c", "chown -R node:node /home/node/agent-ward"])
    chk = d(["exec", NAME, "sh", "-c",
             f"ls {ROOT}; ls -d {ROOT}/_lib/skillweaver/*/* | wc -l; ls -d {ROOT}/_lib/clawdrain/*/* | wc -l; "
             f"ls /home/node/agent-ward/dist | head -4 | tr '\\n' ' '; echo; grep -c dashscope /etc/hosts; "
             f"test ! -e {ROOT}/w1/BOOTSTRAP.md && echo no-bootstrap; grep -c agent-ward /home/node/.openclaw/openclaw.json; "
             f"ps -eo args | grep -c '[a]gent --local'"])
    print(chk.stdout.strip())
    print(chk.stderr.strip()[-300:])


if __name__ == "__main__":
    main()
