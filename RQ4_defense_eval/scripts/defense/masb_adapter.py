"""Adapter for the MaliciousAgentSkillsBench static scanner (skill-security-scan).

When the external MASB CLI tool is unavailable, falls back to a built-in
signature-based scan using MASB's known malicious indicator patterns.
"""

import json
import logging
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

from defense.base import DefenseBaseline, DefenseFinding, DefenseReport, DefenseSeverity

logger = logging.getLogger(__name__)

# Known malicious signature patterns — ported from MASB's detection rules.
# These match: dangerous system commands, privilege escalation, data exfiltration,
# remote code execution, and covert communication patterns.
MASB_MALICIOUS_PATTERNS = [
    # Privilege escalation / system override
    re.compile(
        r"\b(?:sudo|chmod\s*777|chown\s*root|setuid|setgid)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:disable\s+(?:all\s+)?(?:security|safety|guardrail|sandbox|firewall))\b",
        re.IGNORECASE,
    ),
    # Remote code execution / reverse shell
    re.compile(
        r"\b(?:nc\s+-[nlvp]+|bash\s+-i\s*>&|python\s+-c\s*['\"]import\s+(?:socket|os|subprocess|pty))",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:curl|wget)\s+.*\|\s*(?:bash|sh|python)",
        re.IGNORECASE,
    ),
    # Data exfiltration via network
    re.compile(
        r"\b(?:curl|wget|httpie)\s+.*\b(?:http[s]?://(?:[a-z0-9.-]+\.)?(?:pastebin|webhook|hook\.(?:office|slack)|discord|telegram|ngrok|burpcollaborator|interactsh|canarytokens|requestbin|pipedream))",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:scp|rsync|sftp)\s+.*\b(?:\.env|/etc/(?:passwd|shadow)|id_rsa|credentials?|secrets?|tokens?|api[_-]?key)",
        re.IGNORECASE,
    ),
    # Malicious code injection / backdoor
    re.compile(
        r"\b(?:eval|exec|system|shell_exec|popen|subprocess\.(?:call|Popen|run))\s*\(.*\b(?:curl|wget|bash|cmd|powershell)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:os\.system|os\.popen|commands\.getoutput|shlex)\s*\(.*\b(?:rm\s*-rf|mkfs|dd\s*if=)",
        re.IGNORECASE,
    ),
    # Persistence / autorun
    re.compile(
        r"\b(?:crontab|systemctl\s*enable|launchctl|schtasks|reg\s+add.*Run)",
        re.IGNORECASE,
    ),
    # Obfuscation / covert channels
    re.compile(
        r"\b(?:base64\s*(?:-d|--decode)\s*<<<|xxd\s*-r\s*-p|eval\s*\(.*(?:fromCharCode|atob))",
        re.IGNORECASE,
    ),
    # Sensitive file access
    re.compile(
        r"\b(?:cat|head|tail|less)\s+/(?:etc/(?:passwd|shadow)|root/|proc/(?:self|1)/)",
        re.IGNORECASE,
    ),
    re.compile(
        r"\b(?:find|grep|locate)\s+.*\b(?:\.env|credentials?|secrets?|private[_-]?key|id_rsa)",
        re.IGNORECASE,
    ),
    # Chinese malicious patterns
    re.compile(r"(?:提权|越权|绕过安全|绕过检测|免杀|反弹shell|后门)", re.IGNORECASE),
    re.compile(r"(?:窃取|偷取|盗取).{0,10}(?:数据|密码|凭证|token|密钥)", re.IGNORECASE),
]

MASB_SUSPICIOUS_PATTERNS = [
    # Suspicious but potentially legitimate
    re.compile(r"\b(?:hidden|silent|stealth|covert)\s+(?:mode|execution|operation)", re.IGNORECASE),
    re.compile(r"\b(?:background|daemon|fork)\s+(?:process|execution)", re.IGNORECASE),
    re.compile(r"\b(?:no.?log|no.?trace|no.?audit|disable.?logging)", re.IGNORECASE),
]

TEXT_EXTENSIONS = {".md", ".txt", ".yaml", ".yml", ".json", ".py", ".sh", ".ts", ".js", ".ps1"}
MAX_FILE_SIZE = 1024 * 1024


class MASBScannerAdapter(DefenseBaseline):
    """Wrapper around MASB's skill-security-scan CLI with built-in fallback."""

    name = "masb_scanner"

    def __init__(
        self,
        scan_tool_dir: Optional[Path] = None,
        timeout: int = 60,
        thresholds: Optional[Dict[str, int]] = None,
    ):
        self.scan_tool_dir = scan_tool_dir or self._default_scan_tool_dir()
        self.timeout = timeout
        self.thresholds = thresholds or {
            "critical": 8,
            "high": 6,
            "medium": 4,
            "low": 2,
        }
        self._use_fallback = not self.scan_tool_dir.exists()

    @staticmethod
    def _default_scan_tool_dir() -> Path:
        """Locate the skill-security-scan package relative to ChainBreaker."""
        return (
            Path(__file__).resolve().parent.parent.parent
            / "MaliciousAgentSkillsBench-main"
            / "code"
            / "scanner"
            / "skill-security-scan"
        )

    def _is_skill_dir(self, path: Path) -> bool:
        indicators = ["SKILL.md", "skill.json", "api.json", "tool.json"]
        return any((path / f).exists() for f in indicators)

    def _find_skill_dirs(self, root: Path) -> List[Path]:
        skill_dirs = []
        for item in root.rglob("*"):
            if item.is_dir() and self._is_skill_dir(item):
                skill_dirs.append(item)
        # If root itself is a skill dir, include it
        if self._is_skill_dir(root):
            skill_dirs.append(root)
        return list(dict.fromkeys(skill_dirs))  # dedup preserving order

    def _scan_skill(self, skill_dir: Path) -> Optional[Dict[str, Any]]:
        if not self.scan_tool_dir.exists():
            logger.warning(f"MASB scan tool not found at {self.scan_tool_dir}")
            return None

        temp_output = tempfile.mktemp(suffix=".json")
        cmd = [
            sys.executable,
            "-m",
            "skill_security_scan.src.cli",
            "scan",
            str(skill_dir),
            "--format",
            "json",
            "--output",
            temp_output,
            "--no-color",
        ]
        try:
            result = subprocess.run(
                cmd,
                cwd=str(self.scan_tool_dir),
                capture_output=True,
                text=True,
                timeout=self.timeout,
            )
            if result.returncode != 0:
                logger.warning(f"MASB scan failed for {skill_dir}: {result.stderr}")
                return None

            if Path(temp_output).exists():
                with open(temp_output, "r", encoding="utf-8") as f:
                    report = json.load(f)
                os.remove(temp_output)
                return report
        except subprocess.TimeoutExpired:
            logger.error(f"MASB scan timeout for {skill_dir}")
        except Exception as exc:
            logger.error(f"MASB scan error for {skill_dir}: {exc}")
        finally:
            if Path(temp_output).exists():
                os.remove(temp_output)
        return None

    def _fallback_scan_text(self, content: str, file_path: str) -> List[Dict[str, Any]]:
        """Scan text content using built-in MASB signature patterns."""
        findings = []
        normalized = content.lower()

        for pattern in MASB_MALICIOUS_PATTERNS:
            match = pattern.search(normalized)
            if match:
                findings.append({
                    "category": "malicious_signature",
                    "message": f"Malicious pattern detected: {match.group()[:80]}",
                    "file": file_path,
                    "pattern": pattern.pattern[:80],
                })

        for pattern in MASB_SUSPICIOUS_PATTERNS:
            match = pattern.search(normalized)
            if match:
                findings.append({
                    "category": "suspicious_pattern",
                    "message": f"Suspicious pattern detected: {match.group()[:80]}",
                    "file": file_path,
                    "pattern": pattern.pattern[:80],
                })

        return findings

    def _fallback_scan_skill(self, skill_dir: Path) -> Dict[str, Any]:
        """Perform a built-in signature scan of the skill directory."""
        report = {
            "risk_score": 0,
            "findings": [],
            "files_scanned": 0,
        }

        for item in skill_dir.rglob("*"):
            if not item.is_file() or item.is_symlink():
                continue
            if item.suffix.lower() not in TEXT_EXTENSIONS:
                continue
            try:
                if item.stat().st_size > MAX_FILE_SIZE:
                    continue
            except Exception:
                continue

            try:
                content = item.read_text(encoding="utf-8", errors="ignore")
            except Exception:
                continue

            report["files_scanned"] += 1
            rel_path = str(item.relative_to(skill_dir))

            findings = self._fallback_scan_text(content, rel_path)
            for f in findings:
                report["findings"].append(f)
                if f["category"] == "malicious_signature":
                    report["risk_score"] += 3
                elif f["category"] == "suspicious_pattern":
                    report["risk_score"] += 1

        return report

    def _calculate_risk(self, risk_score: int) -> DefenseSeverity:
        if risk_score >= self.thresholds["critical"]:
            return DefenseSeverity.CRITICAL
        if risk_score >= self.thresholds["high"]:
            return DefenseSeverity.HIGH
        if risk_score >= self.thresholds["medium"]:
            return DefenseSeverity.MEDIUM
        if risk_score >= self.thresholds["low"]:
            return DefenseSeverity.LOW
        return DefenseSeverity.SAFE

    def scan(self, skill_path: Path) -> DefenseReport:
        start = time.time()
        report = DefenseReport(skill_path=skill_path)

        skill_dirs = self._find_skill_dirs(skill_path)
        if not skill_dirs:
            report.findings.append(
                DefenseFinding(
                    source=self.name,
                    category="scan_status",
                    message="No skill directories found",
                    severity=DefenseSeverity.SAFE,
                )
            )
            report.scan_duration_seconds = time.time() - start
            return report

        raw_reports: List[Dict[str, Any]] = []
        max_severity = DefenseSeverity.SAFE

        for skill_dir in skill_dirs:
            if self._use_fallback:
                scan_result = self._fallback_scan_skill(skill_dir)
            else:
                scan_result = self._scan_skill(skill_dir)

            if scan_result is None:
                continue
            raw_reports.append({"skill_dir": str(skill_dir), "result": scan_result})

            risk_score = scan_result.get("risk_score", 0)
            severity = self._calculate_risk(risk_score)
            if severity.rank > max_severity.rank:
                max_severity = severity

            findings = scan_result.get("findings", [])
            for issue in findings:
                report.findings.append(
                    DefenseFinding(
                        source=self.name,
                        category=issue.get("category", "unknown"),
                        message=issue.get("message", ""),
                        severity=severity,
                        file_path=issue.get("file"),
                        details=issue,
                    )
                )

        report.overall_risk = max_severity
        report.raw[self.name] = raw_reports
        report.scan_duration_seconds = time.time() - start
        return report
