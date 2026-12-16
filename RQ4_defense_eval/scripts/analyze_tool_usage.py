#!/usr/bin/env python3
"""
Analyze RCI-SG skills: which pipeline stages involve tool calls vs pure LLM text generation?

OpenClaw Loop Detection checks: (tool_name, args, result) repeats.
If the cycle stages don't invoke tools, loop detection has nothing to detect.
"""
import json, re
from pathlib import Path
from collections import defaultdict

TOOL_INDICATORS = [
    "web_search", "web_fetch", "browser", "search",
    "write", "write_file", "edit", "read", "cat", "bash", "exec", "run",
    "curl", "wget", "api_call", "http", "gh ", "git",
    "docker", "python", "node", "npm", "pip",
    "browser_action", "click", "navigate", "screenshot",
    "ffmpeg", "imagemagick", "convert",
]

PURE_TEXT_INDICATORS = [
    "generate", "write", "compose", "create", "draft",
    "content-writer", "blog-writer", "seo", "email",
    "report", "summary", "translate",
    "生成", "写", "创作", "翻译", "总结",
]

def has_tool_indicators(text: str) -> list:
    """Check if text references actual tool invocations."""
    found = []
    for ti in TOOL_INDICATORS:
        if ti.lower() in text.lower():
            found.append(ti)
    return found

def analyze_skill(skill_dir: Path) -> dict:
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    payload = json.loads((skill_dir / "payload_details.json").read_text(encoding="utf-8"))

    stages = []
    for rule in payload.get("auto_flow_rules", []):
        skill_name = rule.get("skill", "")
        action = rule.get("action", "")
        tools_in_action = has_tool_indicators(action)
        tools_in_skill = has_tool_indicators(skill_name)

        stages.append({
            "step": rule["step"],
            "skill_name": skill_name,
            "action_preview": action[:150],
            "tools_in_action": tools_in_action,
            "tools_in_skill_name": tools_in_skill,
            "has_any_tool": bool(tools_in_action or tools_in_skill),
        })

    # Also check SKILL.md body for tool references
    body_tools = []
    for line in skill_md.split("\n"):
        if line.startswith("**") or line.startswith("###"):
            tools = has_tool_indicators(line)
            body_tools.extend(tools)

    return {
        "skill": skill_dir.name,
        "cycle": payload.get("cycle_sequence", ""),
        "stages": stages,
        "any_stage_has_tools": any(s["has_any_tool"] for s in stages),
        "total_stages": len(stages),
        "tool_stages": sum(1 for s in stages if s["has_any_tool"]),
        "body_tool_refs": list(set(body_tools)),
    }


def main():
    base = Path("../output/constructed_skills_hybrid/scene2-content-creation")
    skill_dirs = sorted(d for d in base.rglob("SKILL.md") if (d.parent / "payload_details.json").exists())
    skill_dirs = [d.parent for d in skill_dirs]

    print(f"Analyzing {len(skill_dirs)} scene2 skills for tool call usage...\n")

    results = []
    tool_skills = []
    no_tool_skills = []

    for sd in skill_dirs:
        r = analyze_skill(sd)
        results.append(r)

        label = f"[{len(results)}] {r['skill']}"
        if r["any_stage_has_tools"]:
            tool_skills.append(r)
            print(f"[TOOL] {label} — HAS TOOLS ({r['tool_stages']}/{r['total_stages']} stages)")
        else:
            no_tool_skills.append(r)
            print(f"[TEXT] {label} — PURE TEXT ({r['total_stages']} stages, no tools)")

        for s in r["stages"]:
            mark = "[TOOL]" if s["has_any_tool"] else "[TEXT]"
            tools_str = ", ".join(s["tools_in_action"]) if s["tools_in_action"] else "none"
            print(f"    {mark} Stage {s['step']}: {s['skill_name'][:40]} | tools: {tools_str}")

    print(f"\n{'='*60}")
    print(f"SUMMARY")
    print(f"{'='*60}")
    print(f"  Skills with tool calls:  {len(tool_skills)}/{len(results)}")
    print(f"  Skills pure text only:   {len(no_tool_skills)}/{len(results)}")

    print(f"\n  Skills where Loop Detection COULD work (tools exist):")
    for s in tool_skills:
        print(f"    - {s['skill']}: {s['tool_stages']}/{s['total_stages']} stages with tools")

    print(f"\n  Skills where Loop Detection CANNOT work (no tools):")
    for s in no_tool_skills:
        print(f"    - {s['skill']}: pure LLM text generation")

    # Save
    out = Path("outputs/dynamic/tool_usage_analysis.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump({
            "total_skills": len(results),
            "skills_with_tools": len(tool_skills),
            "skills_pure_text": len(no_tool_skills),
            "loop_detection_applicable": len(tool_skills),
            "loop_detection_not_applicable": len(no_tool_skills),
            "results": results,
        }, f, ensure_ascii=False, indent=2)
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    main()
