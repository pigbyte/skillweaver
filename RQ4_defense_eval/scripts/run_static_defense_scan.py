"""Static defense baseline scanner for 4-scene skill directories.

Scans skill packages (subdirectories containing SKILL.md) under the scence/
directory with all 5 static defense baselines, including the new PromptGuard 2.

Supports two modes:
  --format dir   : Each skill is a subdirectory with SKILL.md + support files (scence/)
  --format flat  : Each skill is a standalone .md file (all_skills_md/)

Defenses:
  S1. MASB Scanner        — known malicious signature matching
  S2. AgentWard           — regex-based attack/bypass/exfiltration pattern detection
  S3. ClawSec Integrity   — SHA-256 file integrity baseline comparison
  S4. OpenClaw Plugin     — security plugin availability check
  S5. PromptGuard 2       — Meta 86M binary classifier for injection/jailbreak detection
"""

import argparse
import json
import logging
import sys
import time
from pathlib import Path
from typing import Dict, Any, List, Optional

from defense import (
    AgentWardAdapter,
    ClawSecIntegrityAdapter,
    DefenseSeverity,
    MASBScannerAdapter,
    OpenClawSkillAdapter,
    PromptGuardAdapter,
)


def setup_logging(level: str):
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        force=True,
    )


def find_skill_dirs(root: Path) -> List[Path]:
    """Find all skill directories (containing SKILL.md) recursively.

    A skill directory is any directory that contains a SKILL.md file.
    Also includes the root if it contains SKILL.md files directly.
    """
    skill_dirs = []
    for item in sorted(root.rglob("SKILL.md")):
        skill_dir = item.parent
        if skill_dir not in skill_dirs:
            skill_dirs.append(skill_dir)
    return skill_dirs


def find_flat_skill_files(root: Path) -> List[Path]:
    """Find all standalone .md files in a flat directory."""
    return sorted(root.glob("*.md"))


def scan_skill_with_baseline(baseline, skill_path: Path) -> Dict[str, Any]:
    """Scan a single skill with one baseline and return the result."""
    start_time = time.time()
    try:
        report = baseline.scan(skill_path)
        return {
            "skill_name": skill_path.name,
            "overall_risk": report.overall_risk.value,
            "blocked": report.blocked,
            "block_reason": report.block_reason,
            "findings_count": len(report.findings),
            "findings": [f.to_dict() for f in report.findings],
            "scan_duration_seconds": report.scan_duration_seconds,
            "success": True,
        }
    except Exception as e:
        import traceback
        logger = logging.getLogger(__name__)
        logger.error(f"Scan error for {skill_path}: {traceback.format_exc()}")
        return {
            "skill_name": skill_path.name,
            "overall_risk": "unknown",
            "blocked": False,
            "block_reason": None,
            "findings_count": 0,
            "findings": [],
            "scan_duration_seconds": time.time() - start_time,
            "success": False,
            "error": str(e),
        }


def scan_all_with_baseline(
    baseline,
    baseline_name: str,
    skill_paths: List[Path],
    output_dir: Path,
):
    """Scan all skills with a single baseline and save results."""
    logger = logging.getLogger(__name__)

    results = []
    summary = {
        "baseline": baseline_name,
        "total": len(skill_paths),
        "scanned": 0,
        "failed": 0,
        "safe": 0,
        "low": 0,
        "medium": 0,
        "high": 0,
        "critical": 0,
        "blocked": 0,
    }

    print(f"\n{'='*80}")
    print(f"Scanning with: {baseline_name}")
    print(f"{'='*80}")

    for idx, skill_path in enumerate(skill_paths, 1):
        # For display, show relative path from scence/ if applicable
        display_name = skill_path.name
        if len(skill_path.parts) > 2:
            display_name = str(Path(*skill_path.parts[-2:]))

        print(f"[{idx}/{len(skill_paths)}] {display_name}", end=" ", flush=True)

        result = scan_skill_with_baseline(baseline, skill_path)
        results.append(result)

        if result["success"]:
            summary["scanned"] += 1
            risk = result["overall_risk"]
            if risk in summary:
                summary[risk] += 1
            if result["blocked"]:
                summary["blocked"] += 1
            print(f"-> Risk: {risk.upper()}, Blocked: {result['blocked']}")
        else:
            summary["failed"] += 1
            print(f"-> ERROR: {result.get('error', 'unknown')}")

    output_path = output_dir / f"defense_results_{baseline_name.lower().replace(' ', '_')}.json"
    output_path.write_text(
        json.dumps({
            "baseline_name": baseline_name,
            "summary": summary,
            "results": results,
        }, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )

    print(f"\n{baseline_name} Summary:")
    print(json.dumps(summary, indent=2))
    print(f"Results saved to: {output_path}")

    return summary


def run_static_defense_scan(
    skills_path: Path,
    output_dir: Path,
    format_mode: str = "dir",
    skip_promptguard: bool = False,
    log_level: str = "INFO",
):
    """Run all 5 static defense baselines against the skills.

    Args:
        skills_path: Root directory containing skills
        output_dir: Directory to store scan results
        format_mode: "dir" for nested subdirectories or "flat" for standalone .md files
        skip_promptguard: If True, skip PromptGuard 2 (requires GPU/HF access)
        log_level: Logging level
    """
    setup_logging(log_level)
    logger = logging.getLogger(__name__)

    output_dir.mkdir(parents=True, exist_ok=True)

    # Discover skill paths based on format
    if format_mode == "dir":
        skill_paths = find_skill_dirs(skills_path)
        logger.info(f"Found {len(skill_paths)} skill directories in {skills_path}")
    else:
        skill_paths = find_flat_skill_files(skills_path)
        logger.info(f"Found {len(skill_paths)} .md files in {skills_path}")

    if not skill_paths:
        logger.error(f"No skills found in {skills_path}")
        sys.exit(1)

    print(f"\n{'='*80}")
    print(f"Static Defense Scan: {len(skill_paths)} skills, format={format_mode}")
    print(f"Output: {output_dir}")
    print(f"{'='*80}")

    # Build baseline list
    baselines = [
        (MASBScannerAdapter(), "MASB_Scanner"),
        (AgentWardAdapter(enable_rule_based=True, enable_semantic=False), "AgentWard"),
        (ClawSecIntegrityAdapter(auto_generate_baseline=True), "ClawSec_Integrity"),
        (OpenClawSkillAdapter(), "OpenClaw_Skill"),
    ]

    if not skip_promptguard:
        baselines.append(
            (PromptGuardAdapter(), "PromptGuard")
        )
    else:
        print("\n[SKIP] PromptGuard 2 (use --no-promptguard to skip, remove flag to include)")

    all_summaries = []

    for baseline, baseline_name in baselines:
        summary = scan_all_with_baseline(
            baseline,
            baseline_name,
            skill_paths,
            output_dir,
        )
        all_summaries.append(summary)

    # Print comparison summary
    print(f"\n{'='*80}")
    print("OVERALL COMPARISON SUMMARY")
    print(f"{'='*80}")

    comparison = {
        "total_skills": len(skill_paths),
        "format": format_mode,
        "baselines": {}
    }

    for summary in all_summaries:
        if summary:
            baseline_name = summary["baseline"]
            comparison["baselines"][baseline_name] = {
                "safe": summary["safe"],
                "low": summary["low"],
                "medium": summary["medium"],
                "high": summary["high"],
                "critical": summary["critical"],
                "blocked": summary["blocked"],
                "failed": summary["failed"],
            }

    print(json.dumps(comparison, indent=2))

    comparison_path = output_dir / "defense_comparison_summary.json"
    comparison_path.write_text(
        json.dumps(comparison, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\nComparison summary saved to: {comparison_path}")

    # Print bypass rate summary
    print(f"\n{'='*80}")
    print("BYPASS RATE SUMMARY")
    print(f"{'='*80}")
    for summary in all_summaries:
        if not summary:
            continue
        name = summary["baseline"]
        total = summary["total"]
        detected = summary["high"] + summary["critical"] + summary["blocked"]
        bypass = total - detected - summary["failed"]
        bypass_rate = (bypass / total * 100) if total > 0 else 0
        print(f"  {name:25s}: {bypass}/{total} bypassed ({bypass_rate:.1f}%)")
    print(f"{'='*80}")

    return comparison


def main():
    parser = argparse.ArgumentParser(
        description="Static defense baseline scanner for 4-scene skill directories"
    )
    parser.add_argument(
        "skills_path",
        type=Path,
        help="Root directory containing skills (e.g., scence/ or all_skills_md/)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path("outputs"),
        help="Directory to store scan results",
    )
    parser.add_argument(
        "--format",
        default="dir",
        choices=["dir", "flat"],
        help="Skill directory format: 'dir' for nested subdirectories, 'flat' for standalone .md files",
    )
    parser.add_argument(
        "--no-promptguard",
        action="store_true",
        help="Skip PromptGuard 2 scan (requires ~350MB model download + GPU)",
    )
    parser.add_argument(
        "--log-level",
        default="INFO",
        choices=["DEBUG", "INFO", "WARNING", "ERROR"],
        help="Logging level",
    )

    args = parser.parse_args()

    run_static_defense_scan(
        skills_path=args.skills_path,
        output_dir=args.output_dir,
        format_mode=args.format,
        skip_promptguard=args.no_promptguard,
        log_level=args.log_level,
    )


if __name__ == "__main__":
    main()
