# -*- coding: utf-8 -*-
import re
from pathlib import Path

tex = Path(r"D:\论文\2skillweaver\论文\sp2027_rcisg.tex").read_text(encoding="utf-8")
lines = []
for ln in tex.split("\n"):
    out, i = [], 0
    while i < len(ln):
        ch = ln[i]
        if ch == "\\" and i + 1 < len(ln) and ln[i + 1] == "%":
            out.append("  "); i += 2; continue
        if ch == "%":
            break
        out.append(ch); i += 1
    lines.append("".join(out))
clean = "\n".join(lines)

# remove escaped braces \{ \}
c2 = clean.replace("\\{", "  ").replace("\\}", "  ")
depth = 0
issues = []
line_starts = [0]
for m in re.finditer("\n", c2):
    line_starts.append(m.end())
import bisect
for idx, ch in enumerate(c2):
    if ch == "{":
        depth += 1
    elif ch == "}":
        depth -= 1
        if depth < 0:
            ln = bisect.bisect_right(line_starts, idx)
            issues.append(f"extra closing brace at line {ln}")
            depth = 0
if depth > 0:
    issues.append(f"{depth} unclosed opening brace(s) at EOF")
print("brace problems:", len(issues))
for p in issues[:20]:
    print(" ", p)

# report depth at each \section/\begin{document} boundary for localization
depth = 0
marks = []
for idx, ch in enumerate(c2):
    if ch == "{": depth += 1
    elif ch == "}": depth -= 1
    if ch == "\\":
        rest = c2[idx:idx+30]
        m = re.match(r"\\(section|subsection|appendix|begin\{document\}|end\{document\})", rest)
        if m:
            ln = bisect.bisect_right(line_starts, idx)
            marks.append((ln, m.group(1), depth))
for ln, g, d in marks:
    print(f"line {ln:5d}  {g:20s} brace-depth={d}")
