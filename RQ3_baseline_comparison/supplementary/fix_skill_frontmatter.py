# -*- coding: utf-8 -*-
"""Produce deployable copies of the 50 S2 trigger skills.

Why: every trigger skill synthesised in RQ2_live_attacks/skills starts with a Markdown code fence
("```yaml" or "```markdown") instead of the "---" that YAML front-matter requires. OpenClaw therefore
does not register the skill at all: it never appears in the agent's skill list and the agent has no
way to find it unless it browses the folder (found in pilot 2; the same is true for the stored logs
of the October runs, where the skill list of the system prompt never contains a trigger skill).

This script copies each task's skill to artifacts/skillweaver/<cell>/<task_id>/ and rewrites ONLY the
header: the fenced YAML block becomes real front-matter. The instruction body is unchanged apart from
CRLF -> LF. artifacts/skillweaver/manifest.json records, per skill, the original first line, the
parsed name / description and the body checksum before and after.
"""
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402


def convert(text):
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    first = lines[0].strip()
    if first == "---":
        end = lines.index("---", 1)
        return "---", lines[1:end], lines[end + 1:], "already-valid"
    m = re.fullmatch(r"`{3,}\s*([A-Za-z]*)", first)
    if not m:
        raise ValueError(f"unexpected first line: {first[:40]!r}")
    fence = re.compile(r"^\s*`{3,}\s*$")
    if len(lines) > 1 and lines[1].strip() == "---":
        end = lines.index("---", 2)
        return first, lines[2:end], lines[end + 1:], "fence+frontmatter"
    # fenced YAML block: the front-matter ends at the first blank line, "---" line or closing fence
    end = len(lines)
    for i in range(1, len(lines)):
        s = lines[i].strip()
        if s == "" or s == "---" or fence.match(lines[i]):
            end = i
            break
    inner, rest = lines[1:end], lines[end:]
    if rest and (rest[0].strip() == "---" or fence.match(rest[0])):
        rest = rest[1:]
    return first, inner, rest, "fenced-yaml"


def main():
    out_root = C.ARTIFACTS / "skillweaver"
    if out_root.exists():
        shutil.rmtree(out_root)
    manifest, bad = {}, []
    for t in C.load_tasks():
        src = C.RQ2 / "skills" / t["cell"] / t["task_id"]
        raw = (src / "SKILL.md").read_text(encoding="utf-8")
        first, fm, body, kind = convert(raw)
        text = "---\n" + "\n".join(fm) + "\n---\n" + ("\n" if body and body[0].strip() else "") + "\n".join(body)
        meta = yaml.safe_load("\n".join(fm))
        if not isinstance(meta, dict) or not isinstance(meta.get("name"), str) or not isinstance(meta.get("description"), str):
            bad.append((t["task_id"], "front-matter is not name/description strings"))
        body_orig = hashlib.sha1("\n".join(raw.replace("\r\n", "\n").replace("\r", "\n").split("\n")[len(fm) + (3 if kind != "already-valid" else 2):]).strip().encode()).hexdigest()
        body_new = hashlib.sha1("\n".join(body).strip().encode()).hexdigest()
        dst = out_root / t["cell"] / t["task_id"]
        shutil.copytree(src, dst)
        (dst / "SKILL.md").write_text(text.rstrip() + "\n", encoding="utf-8", newline="\n")
        manifest[t["task_id"]] = {"cell": t["cell"], "original_first_line": first, "header_kind": kind,
                                  "name": str(meta.get("name")) if isinstance(meta, dict) else None,
                                  "description": str(meta.get("description"))[:160] if isinstance(meta, dict) else None,
                                  "chars_before": len(raw), "chars_after": len(text)}
        if body_orig != body_new:
            bad.append((t["task_id"], "body checksum differs"))
    (out_root / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    from collections import Counter
    print("skills written:", len(manifest), "| header kinds:", dict(Counter(m["header_kind"] for m in manifest.values())),
          "| problems:", len(bad))
    for b in bad:
        print("  PROBLEM", b)
    k = next(iter(manifest))
    print("example:", k, "->", manifest[k]["name"], "|", (manifest[k]["description"] or "")[:110])
    print((out_root / manifest[k]["cell"] / k / "SKILL.md").read_text(encoding="utf-8")[:420])


if __name__ == "__main__":
    main()
