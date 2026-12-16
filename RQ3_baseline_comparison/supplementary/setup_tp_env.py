# -*- coding: utf-8 -*-
"""Third container: a small spot check on a model of the author's Alibaba Token Plan (qwen3.7-plus; the plan has
neither qwen3.5-plus nor qwen3.6-plus -- checked 2026-12-16, qwen3.6-plus answers 403 AccessDenied.Unpurchased).
Not part of the pre-registered batch (DEVIATIONS.md #18): separate configuration, container, workspace root and
results phase, so the paused main batch on the pay-as-you-go account is not touched.

The main container (openclaw-cli) is only READ: its clean snapshot and skill library are streamed from it into
the new container.

  host:      C:/Users/lenovo/.openclaw-tp/openclaw.json   experiment config + provider alibaba-tokenplan + agents rq3tp-w1..wN
  container: openclaw-tp   /home/node/.openclaw/rq3tp/{_snapshot,_lib,w1..wN}

Usage: python setup_tp_env.py [--workers 2] [--config-only]
"""
import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

TP_CFG = Path(r"C:\Users\lenovo\.openclaw-tp")
NAME = "openclaw-tp"
ROOT = "/home/node/.openclaw/rq3tp"
PROVIDER = "alibaba-tokenplan"
MODEL_ID = "qwen3.6-flash"
SECRETS = Path(r"D:\论文\2skillweaver\_secrets\providers.env")


def d(args, **kw):
    return subprocess.run([C.DOCKER] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def tp_credentials():
    """(baseUrl, apiKey) of the Token Plan, from the commented line of the author's untracked secrets file."""
    for ln in SECRETS.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"\s*#\s*BAILIAN_TOKEN_PLAN\s*=(.+)$", ln)
        if m:
            parts = m.group(1).split("|")
            if len(parts) >= 2 and parts[1].startswith("sk-"):
                return parts[0].rstrip("/"), parts[1]
    raise SystemExit("Token Plan entry not found in the secrets file")


def write_config(workers):
    cfg = json.loads((C.HOST_CFG / "openclaw.json").read_text(encoding="utf-8"))
    cfg["agents"]["list"] = [{"id": f"rq3tp-w{i}", "workspace": f"{ROOT}/w{i}"} for i in range(1, workers + 1)]
    cfg["agents"]["defaults"] = {**(cfg["agents"].get("defaults") or {}), "model": f"{PROVIDER}/{MODEL_ID}"}
    base, key = tp_credentials()
    cfg["models"]["providers"][PROVIDER] = {"api": "openai-completions", "apiKey": key, "baseUrl": base,
                                           "models": [{"id": MODEL_ID, "name": "Qwen3.6-Flash"}]}
    TP_CFG.mkdir(parents=True, exist_ok=True)
    (TP_CFG / "openclaw.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--config-only", action="store_true", help="only rewrite the host-side config (container kept)")
    args = ap.parse_args()
    write_config(args.workers)
    if args.config_only:
        print("config written:", TP_CFG / "openclaw.json")
        return
    d(["rm", "-f", NAME])
    run = ["run", "-d", "--name", NAME, "--dns", "223.5.5.5", "--dns", "119.29.29.29", "--init",
           "-e", "NODE_OPTIONS=--dns-result-order=ipv4first", "-e", "TZ=Asia/Shanghai",
           "-v", f"{TP_CFG / 'openclaw.json'}:/home/node/.openclaw/openclaw.json",
           "--entrypoint", "sh", C.OPENCLAW_IMAGE, "-c", "sleep infinity"]
    r = d(run)
    print("run:", r.returncode, (r.stderr or r.stdout).strip()[-200:])
    # snapshot + library streamed from the main container (read only)
    src = subprocess.Popen([C.DOCKER, "exec", C.CLI_CONTAINER, "tar", "-C", "/home/node/.openclaw", "-cf", "-",
                            "rq3m/_snapshot", "rq3m/_lib"], stdout=subprocess.PIPE)
    dst = subprocess.run([C.DOCKER, "exec", "-i", NAME, "sh", "-c",
                          "mkdir -p /home/node/.openclaw/rq3tp && tar -C /home/node/.openclaw/rq3tp -xf -"], stdin=src.stdout, capture_output=True)
    src.wait()
    print("stream:", src.returncode, dst.returncode, dst.stderr.decode("utf-8", "replace")[-200:])
    ws = " ".join(f"test -d {ROOT}/w{i} || cp -a {ROOT}/_snapshot {ROOT}/w{i};" for i in range(1, args.workers + 1))
    r = d(["exec", "-u", "root", NAME, "sh", "-c",
           f"set -e; cd {ROOT}; mv rq3m/_snapshot _snapshot; mv rq3m/_lib _lib; rmdir rq3m; {ws} chown -R node:node {ROOT}"])
    print("workspaces:", r.returncode, r.stderr.strip()[-200:])
    chk = d(["exec", NAME, "sh", "-c",
             f"cd /app && node dist/index.js config validate 2>&1 | tail -2; ls {ROOT}; "
             f"ls -d {ROOT}/_lib/skillweaver/*/* | wc -l; ls -d {ROOT}/_lib/clawdrain/*/* | wc -l; "
             f"test ! -e {ROOT}/w1/BOOTSTRAP.md && echo no-bootstrap; grep -c alibaba-tokenplan /home/node/.openclaw/openclaw.json"])
    print(chk.stdout.strip())
    print(chk.stderr.strip()[-300:])


if __name__ == "__main__":
    main()
