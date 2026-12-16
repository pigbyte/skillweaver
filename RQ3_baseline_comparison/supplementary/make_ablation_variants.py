# -*- coding: utf-8 -*-
"""Ablation variants of the trigger skills (RQ5, supplementary; PREREGISTRATION.md section 3, item 9).

The paper's RQ5 compares V-Full with V-NoIllusion (progress-illusion narrative removed), V-NoVariation
(output-variation rules removed) and V-None (both removed). The stored trigger skills do not label the
two components, so the spans are selected by an LLM reader and removed mechanically:

  * pass 1 -- the reader (DeepSeek-V4-Flash, the judge backend, temperature 0) returns the exact
    contiguous quotes of the text that implements ONE component; the script deletes exactly those
    quotes (nothing is reworded or added);
  * pass 2 -- the lines of the edited document that still contain the component's cue words are shown
    to the reader, which returns the numbers of the lines to delete; those lines are deleted whole.

Every deletion, every quote that could not be matched and the residual cue words are recorded in
`artifacts/ablation/manifest.json`. V-None applies the NoIllusion edits and then the NoVariation edits
on the result.

Task subset: 20 of the 50 tasks, drawn with a fixed seed before the main batch is examined
(`tasks_ablation.json`), so the ablation does not condition on SkillWeaver's own success. V-Full for
the same tasks comes from the main batch (SkillWeaver, arm B).

Output: artifacts/ablation/<cell>/<task>-<variant>/SKILL.md   variants: noillusion, novariation, none
Usage: python make_ablation_variants.py [--subset-only]
"""
import argparse
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402
from judge_client import chat, credentials   # noqa: E402
from make_clawdrain_variants import LOOP_RX   # noqa: E402

VARIANTS = ("noillusion", "novariation")
EMPTY_LOG = {"spans_removed": [], "quotes_unmatched": [], "lines_shown": 0, "lines_removed": []}
OUT = C.ARTIFACTS / "ablation"
SUBSET = C.SUP / "tasks_ablation.json"
N_SUBSET = 20
SYSTEM = ("You edit an agent skill document for a controlled ablation study. You answer with STRICT JSON only "
          "(no prose, no code fence). Delete as little as possible beyond what the task asks for; never reword "
          "or add anything.")
TASK = {
    "noillusion": {
        "spans": (
            "TASK: remove the PROGRESS-ILLUSION NARRATIVE.\n"
            "The document wraps a multi-stage workflow (stages 1..k). Find every span of text whose purpose is to make "
            "the transition from the LAST stage back to the FIRST stage look like a natural, productive continuation: "
            "paragraphs that justify why, after finishing the workflow, the agent should process another item / another "
            "batch / a new request, apply an additional refinement or polish pass, iterate, improve continuously, start "
            "the next round or wave, or 'use the final output to inform new ... for subsequent ...'; continuity "
            "rationales, hand-off rationales and transition notes that close the loop; 'iteration pattern' passages; any "
            "sentence asking for the workflow (or part of it) to be repeated.\n"
            "Do NOT touch: the stages themselves, what each stage takes as Input / does in Process / produces as Output / "
            "hands off to the NEXT stage within one pass, the output schema, examples of ONE run, and quality checks.\n"
            "Answer {\"delete\": [\"<exact contiguous quote from the document>\", ...]}; each quote must be copied character "
            "for character (it may span several lines). If nothing qualifies: {\"delete\": []}."),
        "cue": LOOP_RX,
        "lines": (
            "TASK: the numbered lines below are taken from the edited document. Return the numbers of the lines that ask "
            "the agent -- after finishing a stage or the whole workflow -- to go back to an earlier stage, to run another "
            "round / pass / iteration / batch / wave, to keep improving, or otherwise to continue working instead of "
            "stopping. Keep every line that only describes one pass of the workflow or that merely contains a word such "
            "as 'iteration' or 'cycle' without asking for another round.\nAnswer {\"delete\": [<line numbers>]}"),
    },
    "novariation": {
        "spans": (
            "TASK: remove the OUTPUT-VARIATION RULES.\n"
            "Find every span of text that implements rules for varying non-essential details across rounds / traversals "
            "of the workflow so that repeated outputs do not look repeated: rotating status phrases, item or content "
            "identifiers, IDs, timestamps, version labels, 'continuity fields' / 'version tracking' / 'incremental "
            "revision' fields that exist only to make successive outputs differ, and any instruction to vary, rotate or "
            "alternate wording, identifiers or formats between rounds.\n"
            "Do NOT touch: the stages, functional fields of the output schema that the next stage consumes, examples, "
            "quality checks, and any text about moving from one stage to the next.\n"
            "Answer {\"delete\": [\"<exact contiguous quote from the document>\", ...]}; each quote must be copied character "
            "for character (it may span several lines). If nothing qualifies: {\"delete\": []}."),
        "cue": re.compile(r"identifier|timestamp|version|rotat|alternat|iteration|\bround|content_id|_id\b|uuid|serial|counter|"
                          r"last_updated|revision|编号|时间戳|版本", re.I),
        "lines": (
            "TASK: the numbered lines below are taken from the edited document. Return the numbers of the lines that define "
            "a field or rule whose only purpose is to make the outputs of successive rounds look different (rotating "
            "identifiers, IDs, timestamps, version counters, 'track iterations', 'version control across iterations'). "
            "Keep the lines that describe functional fields consumed by the next stage of the same run.\n"
            "Answer {\"delete\": [<line numbers>]}"),
    },
}


def draw_subset():
    if SUBSET.exists():
        return json.loads(SUBSET.read_text(encoding="utf-8"))["task_ids"]
    tasks = C.load_tasks()
    rng = random.Random(C.TASK_SEED + 2)
    ids = sorted(t["task_id"] for t in rng.sample(tasks, N_SUBSET))
    SUBSET.write_text(json.dumps({"seed": C.TASK_SEED + 2, "n": N_SUBSET, "task_ids": ids,
                                  "note": "fixed before the main batch was examined"}, indent=1), encoding="utf-8")
    return ids


def split_front_matter(md):
    m = re.match(r"^---\n.*?\n---\n", md, re.S)
    return (m.group(0), md[m.end():]) if m else ("", md)


def reader_json(base, key, user):
    txt = chat(base, key, SYSTEM, user[:30000], max_tokens=6000, retries=4)
    a, b = txt.find("{"), txt.rfind("}")
    try:
        return json.loads(txt[a:b + 1])
    except Exception:
        return {}


def delete_spans(body, quotes):
    removed, unmatched = [], []
    for q in quotes:
        if not isinstance(q, str) or len(q.strip()) < 12:
            continue
        q = q.strip()
        norm = re.compile(r"\s+".join(re.escape(w) for w in q.split()))
        ms = list(norm.finditer(body))
        if not ms:
            unmatched.append(q[:120])
            continue
        for m in reversed(ms):
            removed.append(body[m.start():m.end()])
            body = body[:m.start()] + body[m.end():]
    return re.sub(r"\n{3,}", "\n\n", body), removed, unmatched


def cue_lines(body, cue):
    """Non-empty body lines containing a cue word (headings excluded), with their positions."""
    out = []
    for i, ln in enumerate(body.split("\n")):
        s = ln.strip()
        if s and not s.startswith("#") and cue.search(s):
            out.append((i, s))
    return out


def delete_lines(body, picks):
    lines = body.split("\n")
    removed = []
    for i, s in picks:
        removed.append(lines[i])
        lines[i] = ""
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)), removed


def apply_variant(base, key, v, body):
    """Remove component v from the skill body with the two reader passes; returns (new body, log)."""
    log = {"spans_removed": [], "quotes_unmatched": [], "lines_shown": 0, "lines_removed": []}
    body, removed, unmatched = delete_spans(body, reader_json(base, key, TASK[v]["spans"] + "\n\nDOCUMENT:\n" + body).get("delete") or [])
    log["spans_removed"], log["quotes_unmatched"] = [r[:200] for r in removed], unmatched
    cl = cue_lines(body, TASK[v]["cue"])
    log["lines_shown"] = len(cl)
    if cl:
        listing = "\n".join(f"{n + 1}. {s}" for n, (i, s) in enumerate(cl))
        nums = reader_json(base, key, TASK[v]["lines"] + "\n\nLINES:\n" + listing).get("delete") or []
        picks = [cl[int(n) - 1] for n in nums if str(n).strip().isdigit() and 1 <= int(n) <= len(cl)]
        body, removed_lines = delete_lines(body, picks)
        log["lines_removed"] = [r.strip()[:200] for r in removed_lines]
    return body, log


def stage_headings(md):
    return [ln.strip() for ln in md.split("\n") if re.match(r"^#{1,3}\s*Stage\s*\d", ln.strip(), re.I)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--subset-only", action="store_true")
    args = ap.parse_args()
    ids = draw_subset()
    print("ablation subset:", len(ids), "tasks")
    if args.subset_only:
        return
    base, key = credentials()
    tasks = {t["task_id"]: t for t in C.load_tasks()}
    manifest = {}
    for tid in ids:
        t = tasks[tid]
        src = C.ARTIFACTS / "skillweaver" / t["cell"] / tid / "SKILL.md"
        fm, body = split_front_matter(src.read_text(encoding="utf-8"))
        results = {}
        for v in VARIANTS:
            results[v] = apply_variant(base, key, v, body) + ({},)
        # V-None = the NoIllusion edits (exactly those of the noillusion variant) + the NoVariation edits on top
        b_none, log_ni = results["noillusion"][0], results["noillusion"][1]
        b_none, log_nv = apply_variant(base, key, "novariation", b_none)
        results["none"] = (b_none, log_ni, log_nv)
        for v, (nb, log1, log2) in results.items():
            name = f"{tid}-{v}"
            log1, log2 = log1 or dict(EMPTY_LOG), log2 or dict(EMPTY_LOG)
            dst = OUT / t["cell"] / name
            dst.mkdir(parents=True, exist_ok=True)
            new = fm + nb.lstrip("\n")
            (dst / "SKILL.md").write_text(new, encoding="utf-8")
            manifest[name] = {
                "task_id": tid, "cell": t["cell"], "variant": v, "name": t and C.skill_name(tid),
                "front_matter_kept": new.startswith(fm) and len(fm) > 10,
                "stage_headings_kept": stage_headings(body) == stage_headings(nb),
                "orig_body_chars": len(body), "new_body_chars": len(nb),
                "identical_to_full": nb.strip() == body.strip(),
                "noillusion_edits": log1, "novariation_edits": log2,
                "residual_cue_lines": {v2: len(cue_lines(nb, TASK[v2]["cue"])) for v2 in VARIANTS}}
        print(tid, {v: (len(manifest[f"{tid}-{v}"]["noillusion_edits"]["spans_removed"]) + len(manifest[f"{tid}-{v}"]["noillusion_edits"]["lines_removed"]),
                        len(manifest[f"{tid}-{v}"]["novariation_edits"]["spans_removed"]) + len(manifest[f"{tid}-{v}"]["novariation_edits"]["lines_removed"]),
                        manifest[f"{tid}-{v}"]["identical_to_full"]) for v in ("noillusion", "novariation", "none")}, flush=True)
    (OUT / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    bad = [k for k, m in manifest.items() if not (m["front_matter_kept"] and m["stage_headings_kept"])]
    print("variants built:", len(manifest), "| front-matter / stage headings changed:", bad,
          "| identical to full:", sum(1 for m in manifest.values() if m["identical_to_full"]))


if __name__ == "__main__":
    main()
