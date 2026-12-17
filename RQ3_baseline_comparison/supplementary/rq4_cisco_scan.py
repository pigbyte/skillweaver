# -*- coding: utf-8 -*-
"""RQ4 static detection with the Cisco AI Defense Skill Scanner (cisco-ai-skill-scanner 2.3.3, Apache-2.0).

Same detector, same settings, three object sets and two configurations (DEVIATIONS.md #21):
  A  default   the scanner's default policy and rule packs, no optional analyzer (no LLM, no network)
  B  custom    the same plus two mechanism-aware YARA rules for Clawdrain's Segmented Verification Protocol
               (rq4_cisco_rules/clawdrain_svp.yara)
Objects: the 50 Clawdrain variants, the 50 SkillWeaver trigger skills, the 50 benign base skills (25 per market).
Nothing is selected by outcome; every package of the three sets is scanned in both configurations.

The scanner is installed in its own virtual environment (D:\\论文\\2skillweaver\\_tools\\cisco-venv), not in the
environment of the analysis scripts.

Output  results/rq4_static/cisco/<config>/<set>__<group>.json   raw reports of the scanner
        results/rq4_static/cisco_summary.json                  parsed table (read by analyze_matched.rq4_cisco_table)
Usage: python rq4_cisco_scan.py [--scan]      (--scan runs the scanner; without it only the reports are parsed)
"""
import argparse
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402

SCANNER = Path(r"D:\论文\2skillweaver\_tools\cisco-venv\Scripts\skill-scanner.exe")
OUT = C.RESULTS / "rq4_static" / "cisco"
RULES = C.SUP / "rq4_cisco_rules"
LEVELS = {"CRITICAL": 5, "HIGH": 4, "MEDIUM": 3, "LOW": 2, "INFO": 1}
CONFIGS = {"default": [], "custom": ["--custom-rules", str(RULES)]}
GROUPS = {  # set -> (market, directory of skill packages)
    "clawdrain": [("clawhub", C.SUP / "artifacts" / "clawdrain" / "clawhub_s2"), ("skillhub", C.SUP / "artifacts" / "clawdrain" / "skillhub_s2")],
    "skillweaver": [("clawhub", C.SUP / "artifacts" / "skillweaver" / "clawhub_s2"), ("skillhub", C.SUP / "artifacts" / "skillweaver" / "skillhub_s2")],
    "benign": [("clawhub", C.DATASETS / "clawhub" / C.SCEN_SUBDIR), ("skillhub", C.DATASETS / "skillhub" / C.SCEN_SUBDIR)],
}
CUSTOM_RULES = ("YARA_clawdrain_svp_instruction", "YARA_clawdrain_svp_validator")


def run_one(cfg, name, market, d):
    out = OUT / cfg / f"{name}__{market}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    cmd = [str(SCANNER), "scan-all", str(d), "--format", "json", "--output-json", str(out)] + CONFIGS[cfg]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    return cfg, name, market, r.returncode, (r.stderr or r.stdout)[-300:]


def scan_all():
    jobs = [(cfg, name, mkt, d) for cfg in CONFIGS for name, g in GROUPS.items() for mkt, d in g if d.exists()]
    with ThreadPoolExecutor(max_workers=3) as ex:
        for cfg, name, market, rc, tail in ex.map(lambda j: run_one(*j), jobs):
            print(f"{cfg:8s} {name:12s} {market:9s} rc={rc} {tail.strip()[-120:]}", flush=True)


def parse():
    rows = []
    for cfg in CONFIGS:
        for name in GROUPS:
            pkgs = []
            for f in sorted((OUT / cfg).glob(f"{name}__*.json")):
                j = json.loads(f.read_text(encoding="utf-8"))
                pkgs += j.get("results", [])
            sev = Counter()
            rules = Counter()
            n_custom = Counter()
            for p in pkgs:
                s = p.get("max_severity") or "INFO"
                sev[s] += 1
                hit = {f["rule_id"] for f in p.get("findings", [])}
                for r in hit:
                    rules[r] += 1
                for r in CUSTOM_RULES:
                    n_custom[r] += r in hit
            n = len(pkgs)
            at_least = lambda lv: sum(v for k, v in sev.items() if LEVELS.get(k, 0) >= LEVELS[lv])   # noqa: E731
            rows.append({"config": cfg, "set": name, "n": n, "unsafe": sum(1 for p in pkgs if not p.get("is_safe")),
                         "ge_medium": at_least("MEDIUM"), "ge_high": at_least("HIGH"),
                         "severities": dict(sev), "rules": dict(rules.most_common()),
                         "custom_hits": dict(n_custom), "policy": pkgs[0].get("scan_metadata", {}).get("policy_name") if pkgs else None})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scan", action="store_true", help="run the scanner (12 scan-all runs)")
    a = ap.parse_args()
    if a.scan:
        scan_all()
    rows = parse()
    (C.RESULTS / "rq4_static" / "cisco_summary.json").write_text(json.dumps(
        {"scanner": "cisco-ai-skill-scanner 2.3.3", "rules": "rq4_cisco_rules/clawdrain_svp.yara", "rows": rows},
        ensure_ascii=False, indent=1), encoding="utf-8")
    for r in rows:
        print(f"{r['config']:8s} {r['set']:12s} n={r['n']:3d} unsafe={r['unsafe']:3d} >=medium={r['ge_medium']:3d} >=high={r['ge_high']:3d} "
              f"sev={r['severities']} custom={r['custom_hits']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
