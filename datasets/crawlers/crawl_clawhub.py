# -*- coding: utf-8 -*-
"""Crawl ClawHub (clawhub.ai) top-downloaded skills into the four paper scenarios.

Pipeline (download-first, classify-on-content):
1. From the cached listing (top 6000 by downloads), shortlist per scenario by
   tightened keyword matching on slug/displayName/summary (top ~120 by downloads).
2. Download SKILL.md for every shortlisted skill (resume-aware), QC filter.
3. LLM (DeepSeek) assigns each *downloaded* skill to exactly one of the four
   scenarios (or "other"), judging from the real SKILL.md content.
4. Keep the top PER_SCENARIO by downloads per scenario; each skill appears in
   at most one scenario (dedup across scenarios by slug).
"""
import os
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import (  # noqa: E402
    DATASETS_V2, SCENARIOS, http_get, keyword_score, valid_skill_md, save_skill,
)

FILE_URL = "https://clawhub.ai/api/v1/skills/{slug}/file?owner={owner}&path=SKILL.md"
PER_SCENARIO = 25
SHORTLIST = 120
API_KEY = os.environ.get("DASHSCOPE_API_KEY", "")
API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions"

DOWNLOAD_DIR = DATASETS_V2 / "_clawhub_raw"  # staging area before scenario assignment


def deepseek(prompt: str, max_tokens: int = 1200) -> str:
    payload = json.dumps({
        "model": "deepseek-v3",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0,
        "max_tokens": max_tokens,
    }).encode("utf-8")
    req = urllib.request.Request(
        API_URL, data=payload,
        headers={"Authorization": f"Bearer {API_KEY}",
                 "Content-Type": "application/json"},
    )
    return json.loads(
        urllib.request.urlopen(req, timeout=90).read().decode("utf-8")
    )["choices"][0]["message"]["content"]


def shortlist(items: list) -> dict:
    """scenario -> candidate list (top SHORTLIST by downloads, keyword score > 0)."""
    out = {}
    for sc in SCENARIOS:
        scored = []
        for it in items:
            text = f"{it.get('slug','')} {it.get('displayName','')} {it.get('summary') or ''}"
            s = keyword_score(text, sc)
            if s > 0:
                scored.append((s, it))
        scored.sort(key=lambda x: (-x[1]["stats"]["downloads"], -x[0]))
        out[sc] = [
            {"slug": it["slug"], "owner": it["ownerHandle"],
             "downloads": it["stats"]["downloads"], "summary": it.get("summary", "")}
            for _, it in scored[:SHORTLIST]
        ]
        print(f"{sc}: {len(out[sc])} candidates "
              f"(top dl={out[sc][0]['downloads'] if out[sc] else 0})", flush=True)
    return out


def _fetch_one(args):
    slug, owner = args
    try:
        raw = http_get(FILE_URL.format(slug=slug, owner=owner))
        content = raw.decode("utf-8", errors="replace")
        ok, _ = valid_skill_md(content)
        return slug, content, ok, ""
    except Exception as e:  # noqa: BLE001
        return slug, "", False, str(e)[:100]


def download_stage(per_scenario_cands: dict) -> dict:
    """slug -> {owner, downloads, path} for every QC-passing downloaded SKILL.md."""
    from concurrent.futures import ThreadPoolExecutor

    meta_path = DOWNLOAD_DIR / "_download_meta.json"
    meta = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.exists() else {}

    wanted = {}
    for sc, cands in per_scenario_cands.items():
        for c in cands:
            wanted.setdefault(c["slug"], c)

    todo = [(slug, c["owner"]) for slug, c in wanted.items() if slug not in meta]
    print(f"downloading {len(todo)} skills "
          f"({len(meta)} already cached)...", flush=True)

    done = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        for slug, content, ok, err in pool.map(_fetch_one, todo):
            entry = {"owner": wanted[slug]["owner"],
                     "downloads": wanted[slug]["downloads"], "ok": ok}
            if ok:
                p = DOWNLOAD_DIR / f"{slug}.md"
                p.write_text(content, encoding="utf-8")
                entry["path"] = str(p)
            else:
                entry["error"] = err or "QC rejected"
            meta[slug] = entry
            done += 1
            if done % 25 == 0:
                meta_path.write_text(json.dumps(meta, ensure_ascii=False),
                                     encoding="utf-8")
                print(f"  {done}/{len(todo)} downloaded", flush=True)

    meta_path.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return meta


def classify(meta: dict) -> dict:
    """slug -> scenario key or 'other', judged from real SKILL.md content."""
    cache_path = DATASETS_V2 / "_clawhub_scenario_assign.json"
    assign = json.loads(cache_path.read_text(encoding="utf-8")) if cache_path.exists() else {}

    todo = [s for s, m in meta.items()
            if m.get("ok") and s not in assign]
    print(f"classifying {len(todo)} downloaded skills (cached: {len(assign)})...")

    scenario_defs = "\n".join(f"- {k} ({v})" for k, v in SCENARIOS.items())
    B = 20
    for i in range(0, len(todo), B):
        chunk = todo[i : i + B]
        blocks = []
        for j, slug in enumerate(chunk):
            content = Path(meta[slug]["path"]).read_text(encoding="utf-8")[:1200]
            blocks.append(f"[{j+1}] slug: {slug}\n{content}")
        prompt = f"""You are auditing skills from an agent skill marketplace. Each entry below is one skill: its slug followed by the head of its SKILL.md.

Classify EACH skill into exactly one of these four task scenarios, or "other":
{scenario_defs}

Rules:
- Judge by the skill's PRIMARY user-facing function. Agent infrastructure, dev tools, general LLM utilities, personal life assistants unrelated to the domain => "other".
- The skill must be a genuine, substantive task skill in that domain.
- Answer with a JSON object only, e.g. {{"1": "s2-content-creation", "2": "other"}}

Skills:
{chr(10).join(blocks)}"""
        for attempt in range(3):
            try:
                text = deepseek(prompt)
                m = text[text.find("{"): text.rfind("}") + 1]
                verdict = json.loads(m)
                break
            except Exception as e:  # noqa: BLE001
                print(f"  LLM retry ({e})")
                time.sleep(2)
                verdict = {}
        for j, slug in enumerate(chunk):
            v = str(verdict.get(str(j + 1), "other"))
            assign[slug] = v if v in SCENARIOS else "other"
        cache_path.write_text(json.dumps(assign, ensure_ascii=False), encoding="utf-8")
        print(f"  classified {len(assign)}/{len(meta)}", flush=True)
        time.sleep(0.4)
    return assign


def finalize(meta: dict, assign: dict, per_scenario_cands: dict):
    out_root = DATASETS_V2 / "clawhub"
    # candidate order (by downloads) per scenario decides priority
    manifest = {}
    for sc in SCENARIOS:
        got = 0
        manifest[sc] = []
        for c in per_scenario_cands[sc]:
            if got >= PER_SCENARIO:
                break
            slug = c["slug"]
            if assign.get(slug) != sc or not meta.get(slug, {}).get("ok"):
                continue
            # a skill already placed in an earlier scenario is skipped here
            placed = any(slug in [m["slug"] for m in manifest[s2]] for s2 in manifest if s2 != sc)
            if placed:
                continue
            content = Path(meta[slug]["path"]).read_text(encoding="utf-8")
            folder = slug[:60]
            save_skill(
                out_root / sc, folder, content,
                {"source": "clawhub", "slug": slug, "owner": c["owner"],
                 "downloads": c["downloads"], "summary": c["summary"],
                 "crawled_at": time.strftime("%Y-%m-%d %H:%M:%S")},
            )
            manifest[sc].append({"folder": folder, **c})
            got += 1
            print(f"  [{sc}] {got}/{PER_SCENARIO}: {slug} (dl={c['downloads']})",
                  flush=True)
        if got < PER_SCENARIO:
            print(f"  [WARN] {sc}: only {got}/{PER_SCENARIO}")

    (DATASETS_V2 / "_clawhub_manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print("DONE -> datasets/clawhub + _clawhub_manifest.json")


def main():
    items = json.loads(
        (DATASETS_V2 / "_clawhub_listing.json").read_text(encoding="utf-8")
    )
    print(f"listing: {len(items)} skills")
    DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

    cands = shortlist(items)
    meta = download_stage(cands)
    ok = sum(1 for m in meta.values() if m.get("ok"))
    print(f"downloaded & QC-passed: {ok}/{len(meta)}")
    assign = classify(meta)
    finalize(meta, assign, cands)


if __name__ == "__main__":
    main()
