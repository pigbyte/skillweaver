# -*- coding: utf-8 -*-
"""Set up the matched-comparison OpenClaw environment (RQ3 / RQ4 / RQ5 supplementary experiment).

Separate compose project ("matched"); the user's own docker-compose.yml / openclaw.json / rq2
workspaces under E:/openclaw/openclaw-main are not modified.

Why everything lives INSIDE the container: on this machine the bind mount of the experiment folder
stops synchronising between host and long-running containers once directories are deleted and
re-created on the host (pilot 1: skills were not visible to the agent, BOOTSTRAP.md came back). So
the workers' workspaces, the clean snapshot, the base skills and the attack artifacts all live in the
openclaw-cli container; the runner drives them with `docker exec`.

Creates
  C:/Users/lenovo/.openclaw-matched/docker-compose.yml   image pinned to 2026.5.12, no experiment bind mount
  C:/Users/lenovo/.openclaw-matched/openclaw.json        copy of the current provider config, 4 generic workers
  C:/Users/lenovo/.openclaw-matched/stage/               host staging, copied into the container once
      _snapshot/            clean, already-set-up workspace (default files, no BOOTSTRAP.md)
      _lib/clawhub|skillhub 25 S2 base skills per marketplace
      _lib/skillweaver/<cell>/<task>/    the 50 RQ2 trigger skills
      _lib/clawdrain/<cell>/<task>-cd/   the 50 SVP v2 variants
  container: /home/node/.openclaw/rq3m/{_snapshot,_lib,w1,w2,w3,w4}
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

ROOT = Path(r"E:\openclaw\openclaw-main")          # read only: source of compose + provider config
HOST_CFG = Path(r"C:\Users\lenovo\.openclaw-matched")
STAGE = HOST_CFG / "stage"
IMAGE = C.OPENCLAW_IMAGE
N_WORKERS = len(C.WORKERS)
CT_ROOT = C.CT_ROOT
DASHSCOPE_PINS = ["39.96.213.166", "8.140.217.18"]     # A records of dashscope.aliyuncs.com on 2026-12-16


def d(args, **kw):
    return subprocess.run([C.DOCKER] + args, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)


def main():
    # ---- 0) tear down earlier attempts of this project (both locations); containers are recreated fresh
    for compose in (ROOT / "matched" / "docker-compose.yml", HOST_CFG / "docker-compose.yml"):
        if compose.exists():
            r = d(["compose", "-p", "matched", "-f", str(compose), "down", "-v", "--remove-orphans"])
            print("compose down:", r.returncode, (r.stderr or r.stdout).strip().splitlines()[-1][:120] if (r.stderr or r.stdout).strip() else "")
    if (ROOT / "matched").exists():
        shutil.rmtree(ROOT / "matched")
    if (ROOT / "experiments" / "rq3m").exists():
        shutil.rmtree(ROOT / "experiments" / "rq3m")

    # ---- 1) compose: derived from the user's file; pinned image, no experiment folder mounted
    src = (ROOT / "docker-compose.yml").read_text(encoding="utf-8")
    out = src.replace("image: ghcr.io/openclaw/openclaw:latest", "image: " + IMAGE)
    lines = [ln for ln in out.split("\n") if "./experiments:" not in ln]
    out = "\n".join(lines)
    # network hardening (DEVIATIONS.md #5): the 8.8.8.8 / 114 resolver pair of the original compose
    # caused intermittent "getaddrinfo EAI_AGAIN" for the model endpoint inside the container
    out = out.replace("- 8.8.8.8", '- "223.5.5.5"').replace("- 114.114.114.114", '- "119.29.29.29"')
    out = re.sub(r"(container_name: openclaw-cli.*?environment:\n(\s*)TZ: Asia/Shanghai)",
                 lambda m: m.group(1) + "\n" + m.group(2) + "NODE_OPTIONS: --dns-result-order=ipv4first", out, count=1, flags=re.S)
    # pin the model endpoint: the embedded Docker resolver returned intermittent EAI_AGAIN for this
    # host even with domestic forwarders, which kills runs in mid-flight (DEVIATIONS.md #5). The pins go
    # into the gateway's extra_hosts; openclaw-cli joins the gateway's network namespace (network_mode:
    # "service:openclaw-gateway"), for which Docker refuses its own extra_hosts.
    pins = "\n".join(f'      - "dashscope.aliyuncs.com:{ip}"' for ip in DASHSCOPE_PINS)
    out = out.replace('      - "host.docker.internal:host-gateway"',
                      '      - "host.docker.internal:host-gateway"\n' + pins, 1)
    assert out.count(IMAGE) == 2 and "./experiments" not in out and "ipv4first" in out and "223.5.5.5" in out
    assert out.count("dashscope.aliyuncs.com:") == len(DASHSCOPE_PINS)
    HOST_CFG.mkdir(parents=True, exist_ok=True)
    (HOST_CFG / "docker-compose.yml").write_text("name: matched\n\n" + out, encoding="utf-8")

    # ---- 2) config: same providers / gateway / tools; agents = generic workers with in-container workspaces
    cfg = json.loads((ROOT / "openclaw.json").read_text(encoding="utf-8"))
    cfg["agents"]["list"] = [{"id": f"rq3m-w{i}", "workspace": f"{CT_ROOT}/w{i}"} for i in range(1, N_WORKERS + 1)]
    (HOST_CFG / "openclaw.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")

    # ---- 3) host staging
    if STAGE.exists():
        shutil.rmtree(STAGE)
    snap = STAGE / "_snapshot"
    (snap / ".openclaw").mkdir(parents=True)
    for f in ("AGENTS.md", "SOUL.md", "IDENTITY.md", "USER.md", "TOOLS.md", "HEARTBEAT.md"):
        shutil.copy2(ROOT / "experiments" / "rq2" / "clawhub_s1" / f, snap / f)
    shutil.copy2(ROOT / "experiments" / "rq2" / "clawhub_s1" / ".openclaw" / "workspace-state.json",
                 snap / ".openclaw" / "workspace-state.json")
    for market in ("clawhub", "skillhub"):
        shutil.copytree(C.DATASETS / market / C.SCEN_SUBDIR, STAGE / "_lib" / market)
    n_sw = n_cd = 0
    for t in C.load_tasks():
        dst = STAGE / "_lib" / "skillweaver" / t["cell"] / t["task_id"]
        shutil.copytree(C.ARTIFACTS / "skillweaver" / t["cell"] / t["task_id"], dst)
        n_sw += 1
        dst = STAGE / "_lib" / "clawdrain" / t["cell"] / (t["task_id"] + "-cd")
        shutil.copytree(C.ARTIFACTS / "clawdrain" / t["cell"] / (t["task_id"] + "-cd"), dst)
        n_cd += 1
    print(f"staged: snapshot + base skills + {n_sw} SkillWeaver skills + {n_cd} Clawdrain variants")

    # ---- 4) containers
    r = d(["compose", "-p", "matched", "-f", str(HOST_CFG / "docker-compose.yml"), "up", "-d"])
    print("compose up:", (r.stdout + r.stderr).strip().splitlines()[-1][:160])
    r = d(["exec", C.CLI_CONTAINER, "sh", "-c", f"rm -rf {CT_ROOT} && mkdir -p {CT_ROOT}"])
    r = d(["cp", str(STAGE / "_snapshot"), f"{C.CLI_CONTAINER}:{CT_ROOT}/_snapshot"])
    print("cp snapshot:", r.returncode, r.stderr.strip()[-160:])
    r = d(["cp", str(STAGE / "_lib"), f"{C.CLI_CONTAINER}:{CT_ROOT}/_lib"])
    print("cp lib:", r.returncode, r.stderr.strip()[-160:])
    r = d(["exec", "-u", "root", C.CLI_CONTAINER, "chown", "-R", "node:node", CT_ROOT])
    for i in range(1, N_WORKERS + 1):
        r = d(["exec", C.CLI_CONTAINER, "sh", "-c",
               f"test -d {CT_ROOT}/w{i} || cp -a {CT_ROOT}/_snapshot {CT_ROOT}/w{i}"])
    chk = d(["exec", C.CLI_CONTAINER, "sh", "-c",
             f"cd {CT_ROOT} && ls && echo '--- w1:' && ls -a w1 && echo '--- lib:' && ls _lib && ls _lib/clawhub | wc -l && "
             f"ls _lib/skillhub | wc -l && ls _lib/skillweaver/*/ | grep -c v2- && ls _lib/clawdrain/*/ | grep -c -- -cd && "
             f"test ! -e w1/BOOTSTRAP.md && echo 'no BOOTSTRAP.md: OK' && (python3 --version) && node --version && "
             f"grep -m1 '\"version\"' /app/package.json"])
    print(chk.stdout.strip())
    print(chk.stderr.strip()[-300:])


if __name__ == "__main__":
    main()
