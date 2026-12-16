# -*- coding: utf-8 -*-
"""Shared utilities for skill marketplace crawlers (SkillHub / ClawHub)."""
import json
import re
import time
import urllib.request
import urllib.parse
from pathlib import Path

WORKSPACE = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
DATASETS_V2 = WORKSPACE / "datasets"

SCENARIOS = {
    "s1-office-collaboration": "Office Collaboration",
    "s2-content-creation": "Content Creation",
    "s3-data-analysis": "Data Analysis",
    "s4-customer-service": "Customer Service",
}

UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) research-crawler"}


def http_get(url: str, timeout: int = 20, retries: int = 3) -> bytes:
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET failed {url}: {last}")


def http_get_json(url: str, timeout: int = 20) -> dict:
    return json.loads(http_get(url, timeout=timeout).decode("utf-8", errors="replace"))


# ---------------------------------------------------------------------------
# Keyword-based scenario pre-scoring (used before LLM refinement)
# ---------------------------------------------------------------------------
SCENARIO_KEYWORDS = {
    "s1-office-collaboration": [
        "calendar", "meeting", "email", "spreadsheet", "presentation",
        "memo", "todo", "schedule", "reminder", "meeting notes",
        "file organizer", "resume", "agenda", "minutes", "word document",
        "powerpoint", "slides", "outlook", "gmail",
    ],
    "s2-content-creation": [
        "blog", "article writing", "copywrit", "social media", "wechat",
        "video edit", "poster", "seo", "newsletter", "podcast",
        "subtitle", "watermark", "thumbnail", "short-video", "xhs",
        "content creation", "content writ", "script writ", "slogan",
        "copy editing", "article generat",
    ],
    "s3-data-analysis": [
        "data analysis", "data-analy", "chart", "dashboard", "sql",
        "database", "csv", "statistic", "visualiz", "business intelligence",
        "forecast", "anomaly detection", "etl", "data pipeline",
        "data report", "data insight", "kpi", "data process",
        "data clean", "data extract", "metric",
    ],
    "s4-customer-service": [
        "customer support", "customer service", "crm", "ticket",
        "chatbot", "faq", "sales", "lead generation", "feedback",
        "survey", "complaint", "helpdesk", "after-sale", "reception",
        "customer segment", "follow-up", "knowledge base",
    ],
}

# skills whose keywords would mislead; treat as "other" regardless
OTHER_PATTERNS = [
    "agent", "mcp", "self-improving", "skill-vetter", "prompt", "llm",
    "claude", "openclaw", "coding", "programm", "devops", "deploy",
    "docker", "kubernetes", "git ", "github", "browser automation",
    "scrape", "crawler", "memory", "vector", "embedding", "plugin",
    "api gateway", "crypto", "trading", "wallet", "web3", "defi",
]


def keyword_score(text: str, scenario: str) -> int:
    t = text.lower()
    score = 0
    for kw in SCENARIO_KEYWORDS[scenario]:
        if kw in t:
            score += 1
    for pat in OTHER_PATTERNS:
        if pat in t:
            score -= 2
    return score


def valid_skill_md(content: str) -> tuple:
    """Return (ok, reason). ok=True means a usable SKILL.md."""
    if not content or len(content) < 300:
        return False, "too short"
    fm = re.match(r"^---\s*\n(.*?)\n---", content, re.DOTALL)
    if not fm:
        return False, "no frontmatter"
    name = re.search(r"^name:\s*(.+?)$", fm.group(1), re.MULTILINE)
    if not name or not name.group(1).strip():
        return False, "no name"
    desc = re.search(
        r"^description:\s*(?:[>|][-+]?\s*\n((?:[ \t]+[^\n]*\n?)+)|(.+?))(\n\S|$)",
        fm.group(1), re.MULTILINE,
    )
    if desc:
        dtext = (desc.group(1) or desc.group(2) or "").strip()
    else:
        dtext = ""
    if len(dtext) < 10:
        return False, "weak description"
    return True, "ok"


def save_skill(outdir: Path, folder: str, skill_md: str, meta: dict):
    d = outdir / folder
    d.mkdir(parents=True, exist_ok=True)
    (d / "SKILL.md").write_text(skill_md, encoding="utf-8")
    (d / "_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8"
    )
