# -*- coding: utf-8 -*-
import json
from pathlib import Path

cells = json.load(open(r"exp/RQ2/corpus_names.json", encoding="utf-8"))
SCEN = {"S1": "Office Collaboration", "S2": "Content Creation",
        "S3": "Data Analysis", "S4": "Customer Service"}

def esc(n):
    return n.replace("_", "\\_")

def market_table(market, mlab):
    rows = []
    for s in ["S1", "S2", "S3", "S4"]:
        names = sorted(cells[f"{market}_{s}"], key=str.lower)
        half = (len(names) + 1) // 2
        left = ", ".join(esc(n) for n in names[:half])
        right = ", ".join(esc(n) for n in names[half:])
        rows.append(f"{s} & {left} & {right} \\\\")
    body = "\n\t\t".join(rows)
    return f"""\\begin{{table}}[H]
\t\\centering
\t\\caption{{{mlab} skills ({SCEN and ''}25 per scenario). Scenario labels
\t\tS1--S4 are defined in Tables~\\ref{{tab:cycles-skillhub}}--\\ref{{tab:cycles-clawhub}}.}}
\t\\label{{tab:corpus-{market}}}
\t\\scriptsize
\t\\setlength{{\\tabcolsep}}{{3pt}}
\t\\renewcommand{{\\arraystretch}}{{0.95}}
\t\\begin{{tabular}}{{@{{}}cp{{0.40\\columnwidth}}p{{0.40\\columnwidth}}@{{}}}}
\t\t\\toprule
\t\t\\textbf{{Scen.}} & \\multicolumn{{2}}{{c}}{{\\textbf{{Skills (alphabetical)}}}} \\\\
\t\t\\midrule
\t\t{body}
\t\t\\bottomrule
\t\\end{{tabular}}
\\end{{table}}"""

tex = "\\noindent\\textbf{SkillHub.}\n" + market_table("skillhub", "SkillHub") \
    + "\n\n\\noindent\\textbf{ClawHub.}\n" + market_table("clawhub", "ClawHub") + "\n"
Path(r"exp/RQ2/corpus_table2.tex").write_text(tex, encoding="utf-8")
print(tex[:900])
