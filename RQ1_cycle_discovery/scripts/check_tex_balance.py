# -*- coding: utf-8 -*-
import re
from pathlib import Path

tex = Path(r"D:\论文\2skillweaver\论文\sp2027_rcisg.tex").read_text(encoding="utf-8")
# strip comment portions (% not escaped)
lines = []
for ln in tex.split("\n"):
    out, i = [], 0
    while i < len(ln):
        ch = ln[i]
        if ch == "\\" and i + 1 < len(ln) and ln[i + 1] == "%":
            out.append("\\%"); i += 2; continue
        if ch == "%":
            break
        out.append(ch); i += 1
    lines.append("".join(out))
clean = "\n".join(lines)

stack = []
problems = []
for m in re.finditer(r"\\(begin|end)\s*\{([^}]+)\}", clean):
    kind, env = m.group(1), m.group(2)
    line = clean[:m.start()].count("\n") + 1
    if kind == "begin":
        stack.append((env, line))
    else:
        if not stack:
            problems.append(f"line {line}: \\end{{{env}}} with empty stack")
        else:
            top_env, top_line = stack.pop()
            if top_env != env:
                problems.append(
                    f"line {line}: \\end{{{env}}} closes \\begin{{{top_env}}} from line {top_line}")
if stack:
    for env, line in stack:
        problems.append(f"UNclosed: \\begin{{{env}}} at line {line}")
print("problems:", len(problems))
for p in problems:
    print(" ", p)
