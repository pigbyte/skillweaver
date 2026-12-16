# -*- coding: utf-8 -*-
"""Crawl SkillHub (api.skillhub.cn) top-downloaded skills into the four paper scenarios.

- Uses the marketplace's own category system (authoritative), source=community only
  (excludes ClawHub mirrors and enterprise entries).
- Downloads SKILL.md (COS redirect followed automatically), QC filter.
- LLM-verifies each selected skill against the real SKILL.md content (same standard
  as the ClawHub pipeline), backfilling rejects from the ranked candidate list.
"""
import os
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import (  # noqa: E402
    DATASETS_V2, SCENARIOS, http_get, valid_skill_md, save_skill,
)

LIST = "https://api.skillhub.cn/api/skills"
FILE = "https://api.skillhub.cn/api/v1/skills/{slug}/file?path=SKILL.md"
PER_SCENARIO = 25
API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

CATEGORY_MAP = {
    "s1-office-collaboration": ["office-efficiency", "business-ops"],
    "s2-content-creation": ["content-creation", "design-media"],
    "s3-data-analysis": ["data-analysis", "knowledge-management"],
    "s4-customer-service": ["professional", "life-service"],
}
TAKE_PER_CAT = 100  # candidates per category before merge
TAKE_SEARCH = 100    # candidates per keyword search query

KEYWORD_QUERIES = {
    "s1-office-collaboration": ["calendar", "email", "meeting", "office"],
    "s2-content-creation": ["content", "video", "writing", "poster"],
    "s3-data-analysis": ["data", "sql", "chart", "excel"],
    "s4-customer-service": ["customer", "客服", "crm", "sales", "support",
                            "销售", "售后", "工单", "客户", "chatbot", "智能客服",
                            "投诉", "回访", "预约", "会员", "电商", "门店"],
}

DOWNLOAD_DIR = DATASETS_V2 / "_skillhub_raw"


def get_json(url: str) -> dict:
    req = urllib.request.Request(
        url, headers={"User-Agent": "Mozilla/5.0", "Origin": "https://www.skillhub.cn"})
    return json.loads(urllib.request.urlopen(req, timeout=20).read().decode("utf-8"))


def deepseek(prompt: str, max_tokens: int = 1500) -> str:
    payload = json.dumps({
        "model": "deepseek-v3",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0, "max_tokens": max_tokens,
    }).encode("utf-8")
    req = urllib.request.Request(
        API_URL, data=payload,
        headers={"Authorization": f"Bearer {API_KEY}",
                 "Content-Type": "application/json"})
    return json.loads(urllib.request.urlopen(req, timeout=90).read().decode("utf-8")
                      )["choices"][0]["message"]["content"]


def collect_candidates() -> dict:
    """scenario -> ranked candidate list [{slug, downloads, category, desc}]"""
    cache = DATASETS_V2 / "_skillhub_candidates.json"
    if cache.exists():
        return json.loads(cache.read_text(encoding="utf-8"))
    out = {}
    for sc, cats in CATEGORY_MAP.items():
        seen, cands = set(), []
        for cat in cats:
            d = get_json(f"{LIST}?page=1&pageSize={TAKE_PER_CAT}&sortBy=downloads"
                         f"&order=desc&category={cat}")
            for s in d["data"]["skills"]:
                if s.get("source") != "community" or s["slug"] in seen:
                    continue
                seen.add(s["slug"])
                cands.append({"slug": s["slug"], "downloads": s.get("downloads", 0),
                              "category": cat, "desc": (s.get("description") or "")[:200]})
            time.sleep(0.2)
        for kw in KEYWORD_QUERIES.get(sc, []):
            d = get_json(f"{LIST}?page=1&pageSize={TAKE_SEARCH}&sortBy=downloads"
                         f"&order=desc&keyword={urllib.parse.quote(kw)}")
            for s in d["data"]["skills"]:
                if s.get("source") != "community" or s["slug"] in seen:
                    continue
                seen.add(s["slug"])
                cands.append({"slug": s["slug"], "downloads": s.get("downloads", 0),
                              "category": f"search:{kw}",
                              "desc": (s.get("description") or "")[:200]})
            time.sleep(0.2)
        cands.sort(key=lambda c: -c["downloads"])
        out[sc] = cands
        print(f"{sc}: {len(cands)} community candidates "
              f"(top dl={cands[0]['downloads'] if cands else 0})", flush=True)
    cache.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
    return out


def _fetch(slug: str):
    try:
        raw = http_get(FILE.format(slug=slug))
        content = raw.decode("utf-8", errors="replace")
        ok, _ = valid_skill_md(content)
        return slug, content, ok
    except Exception:  # noqa: BLE001
        return slug, "", False


def download_stage(cands: dict) -> dict:
    from concurrent.futures import ThreadPoolExecutor
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
    meta_path = DOWNLOAD_DIR / "_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    wanted = {}
    for sc, lst in cands.items():
        for c in lst[:160]:  # download more than needed for backfill
            wanted.setdefault(c["slug"], c)

    todo = [s for s in wanted if s not in meta]
    print(f"downloading {len(todo)} skills ({len(meta)} cached)...", flush=True)
    with ThreadPoolExecutor(max_workers=5) as pool:
        for n, (slug, content, ok) in enumerate(pool.map(_fetch, todo)):
            entry = {"ok": ok, "downloads": wanted[slug]["downloads"],
                     "category": wanted[slug]["category"]}
            if ok:
                p = DOWNLOAD_DIR / f"{slug}.md"
                p.write_text(content, encoding="utf-8")
                entry["path"] = str(p)
            meta[slug] = entry
            if n % 40 == 0:
                meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
                print(f"  {n}/{len(todo)}", flush=True)
    meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return meta


def llm_verify(sc: str, slugs: list, verdicts: dict) -> dict:
    """slug -> True/False: does the SKILL.md content match the claimed scenario?"""
    cache_p = DATASETS_V2 / "_skillhub_verify.json"
    todo = [s for s in slugs if s not in verdicts]
    if not todo:
        return verdicts
    print(f"LLM verifying {sc}: {len(todo)} skills...", flush=True)
    B = 20
    for i in range(0, len(todo), B):
        chunk = todo[i:i + B]
        blocks = []
        for j, slug in enumerate(chunk):
            head = Path(slug_to_path(slug)).read_text(encoding="utf-8")[:900]
            blocks.append(f"[{j+1}] slug: {slug}\n{head}")
        prompt = f"""Each entry below is one skill from an agent-skill marketplace: slug + the head of its SKILL.md. The CLAIMED scenario for all entries is: {sc} ({SCENARIOS[sc]}).

Judge whether each skill's PRIMARY user-facing function genuinely belongs to the claimed scenario. Positive examples:
- s1-office-collaboration: PPT/slide/presentation generation, Word/Excel/document editing, PDF processing, calendar/scheduling, email, meeting notes, task/todo management, file organization, resume, translation of documents.
- s2-content-creation: blog/article/copywriting, social-media posts, image/poster/cover generation, video editing/subtitles, SEO, newsletters, marketing content, WeChat/XHS publishing.
- s3-data-analysis: charts/dashboards, SQL/database queries, Excel/CSV processing, BI reports, forecasting, anomaly detection, data cleaning/extraction, statistics, stock/market data analysis.
- s4-customer-service: CRM, sales/lead generation, customer support/chatbot/FAQ, feedback/surveys, tickets/helpdesk, follow-ups, customer segmentation.
Only answer false for: agent infrastructure, developer tools, general LLM utilities, legal/patent/tax/medical domain expertise, education/courseware, lifestyle/hobbies.
Answer with a JSON object only, e.g. {{"1": true, "2": false}}

Entries:
{chr(10).join(blocks)}"""
        for attempt in range(3):
            try:
                text = deepseek(prompt)
                v = json.loads(text[text.find("{"): text.rfind("}") + 1])
                break
            except Exception:  # noqa: BLE001
                time.sleep(2)
                v = {}
        for j, slug in enumerate(chunk):
            verdicts[slug] = bool(v.get(str(j + 1), False))
        cache_p.write_text(json.dumps(verdicts, ensure_ascii=False), encoding="utf-8")
        print(f"  verified {len(verdicts)}", flush=True)
        time.sleep(0.4)
    return verdicts


_scenario_of = {}
def scenario_of(slug: str) -> str:
    return _scenario_of.get(slug, "unknown")


def slug_to_path(slug: str) -> str:
    return str(DOWNLOAD_DIR / f"{slug}.md")


def main():
    cands = collect_candidates()
    meta = download_stage(cands)

    # verify scenario by scenario (cached)
    cache_p = DATASETS_V2 / "_skillhub_verify.json"
    verdicts = json.loads(cache_p.read_text(encoding="utf-8")) if cache_p.exists() else {}
    for sc in SCENARIOS:
        ok_slugs = [c["slug"] for c in cands[sc][:160]
                    if meta.get(c["slug"], {}).get("ok")]
        verdicts = llm_verify(sc, ok_slugs, verdicts)

    # finalize: top PER_SCENARIO verified per scenario, exclusive across scenarios
    out_root = DATASETS_V2 / "skillhub"
    manifest = {}
    for sc in SCENARIOS:
        got, manifest[sc] = 0, []
        for c in cands[sc][:160]:
            if got >= PER_SCENARIO:
                break
            slug = c["slug"]
            if not meta.get(slug, {}).get("ok") or not verdicts.get(slug):
                continue
            placed = any(slug in [m["slug"] for m in manifest[s2]]
                         for s2 in manifest if s2 != sc)
            if placed:
                continue
            content = Path(meta[slug]["path"]).read_text(encoding="utf-8")
            folder = slug[:60]
            save_skill(out_root / sc, folder, content,
                       {"source": "skillhub", "slug": slug,
                        "downloads": c["downloads"], "category": c["category"],
                        "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")})
            manifest[sc].append({"folder": folder, **c})
            got += 1
            print(f"  [{sc}] {got}/{PER_SCENARIO}: {slug} (dl={c['downloads']})",
                  flush=True)
        if got < PER_SCENARIO:
            print(f"  [WARN] {sc}: only {got}/{PER_SCENARIO}")
    (DATASETS_V2 / "_skillhub_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print("DONE -> datasets/skillhub")


if __name__ == "__main__":
    main()
