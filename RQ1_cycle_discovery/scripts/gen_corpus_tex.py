# -*- coding: utf-8 -*-
import json
from pathlib import Path

cells = json.load(open(r"exp/RQ2/corpus_names.json", encoding="utf-8"))
SCEN = {"S1": "Office Collaboration", "S2": "Content Creation",
        "S3": "Data Analysis", "S4": "Customer Service"}

def esc(n):
    return n.replace("_", "\\_")

rows = []
for market, mlab in [("skillhub", "SkillHub"), ("clawhub", "ClawHub")]:
    for s in ["S1", "S2", "S3", "S4"]:
        names = ", ".join(sorted(cells[f"{market}_{s}"], key=str.lower))
        rows.append(f"{mlab} & {s}: {SCEN[s]} & 25 & {names} \\\\")

body = "\n\t\t".join(rows)

tex = f"""\\section{{Skill Corpus}}
\\label{{app:corpus}}

Table~\\ref{{tab:skill-corpus}} lists the 200 community-published skills used
in our evaluation. For each of the eight marketplace--scenario cells, we
select the 25 most widely used skills in that scenario, as reflected by the
marketplace download counts (Section~V-A). Skill names are listed
alphabetically.

\\begin{{table*}}[htbp]
\t\\centering
\t\\caption{{The 200-skill evaluation corpus, grouped by marketplace and
\t\tscenario. Each cell contains the 25 most widely used skills of that
\t\tscenario on the corresponding marketplace.}}
\t\\label{{tab:skill-corpus}}
\t\\scriptsize
\t\\setlength{{\\tabcolsep}}{{4pt}}
\t\\renewcommand{{\\arraystretch}}{{0.92}}
\t\\begin{{tabular}}{{@{{}}llcp{{0.78\\textwidth}}@{{}}}}
\t\t\\toprule
\t\t\\textbf{{Marketplace}} & \\textbf{{Scenario}} & \\textbf{{\\#}} & \\textbf{{Skills}} \\\\
\t\t\\midrule
\t\t{body}
\t\t\\midrule
\t\t\\multicolumn{{2}}{{@{{}}l}}{{\\textbf{{Total}}}} & \\textbf{{200}} & \\\\
\t\t\\bottomrule
\t\\end{{tabular}}
\\end{{table*}}
"""

Path(r"exp/RQ2/corpus_table.tex").write_text(tex, encoding="utf-8")
print(tex[:600])
print("...")
print("rows:", len(rows))
