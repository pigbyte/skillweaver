# -*- coding: utf-8 -*-
import json, re
from pathlib import Path

base = Path(r"datasets")
cells = {}
for market in ["skillhub", "clawhub"]:
    for s, label in [("s1-office-collaboration", "S1"),
                     ("s2-content-creation", "S2"),
                     ("s3-data-analysis", "S3"),
                     ("s4-customer-service", "S4")]:
        names = []
        for d in sorted((base / market / s).iterdir()):
            if not d.is_dir():
                continue
            head = (d / "SKILL.md").read_text(encoding="utf-8",
                                              errors="replace")[:800]
            m = re.search(r"^name:\s*(.+)$", head, re.M)
            fname = m.group(1).strip() if m else d.name
            fname = fname.strip().strip('"').strip()
            names.append((d.name, fname))          # (slug, formal name)
        cells[(market, label)] = names

CJK = re.compile(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]")
SPECIAL = {"&": r"\&", "%": r"\%", "#": r"\#", "_": r"\_",
           "$": r"\$", "{": r"\{", "}": r"\}"}

def esc(n):
    return "".join(SPECIAL.get(ch, ch) for ch in n)

def market_tex(market, mlab):
    rows = []
    for s in ["S1", "S2", "S3", "S4"]:
        entries = cells[(market, s)]
        # within-cell duplicate formal names -> disambiguate with slug
        seen = {}
        for slug, fname in entries:
            seen[fname] = seen.get(fname, 0) + 1
        left = []
        for slug, fname in entries:
            if CJK.search(fname):
                disp = esc(slug)          # CJK name -> list by slug
            elif seen[fname] > 1:
                disp = f"{esc(fname)}\\,(\\text{{{esc(slug)}}})"
            else:
                disp = esc(fname)
            left.append(disp)
        body = ", ".join(left)
        rows.append(f"{s} & {body} \\\\")
    rowtex = "\n\t\t".join(rows)
    return f"""\\noindent\\textbf{{{mlab}.}}
\\begin{{table}}[H]
\t\\centering
\t\\caption{{{mlab} skills (25 per scenario). Scenario labels S1--S4 are
\t\tdefined in Tables~\\ref{{tab:cycles-skillhub}}--\\ref{{tab:cycles-clawhub}}.
\t\tSkills are listed by their registered name; skills whose registered
\t\tnames are in Chinese are listed by their marketplace slug instead, and
\t\tdistinct skills that share one registered name are disambiguated by slug.}}
\t\\label{{tab:corpus-{market}}}
\t\\scriptsize
\t\\setlength{{\\tabcolsep}}{{3pt}}
\t\\renewcommand{{\\arraystretch}}{{0.9}}
\t\\begin{{tabular}}{{@{{}}cp{{0.76\\columnwidth}}@{{}}}}
\t\t\\toprule
\t\t\\textbf{{Scen.}} & \\textbf{{Skills (alphabetical)}} \\\\
\t\t\\midrule
\t\t{rowtex}
\t\t\\bottomrule
\t\\end{{tabular}}
\\end{{table}}"""

tex = (market_tex("skillhub", "SkillHub") + "\n\n"
       + market_tex("clawhub", "ClawHub") + "\n")
Path(r"exp/RQ2/corpus_table3.tex").write_text(tex, encoding="utf-8")

# stats
cjk_count = sum(1 for k, v in cells.items() for _, f in v if CJK.search(f))
dup = {k: [f for f, c in __import__('collections').Counter(
        f for _, f in v).items() if c > 1] for k, v in cells.items()}
dup = {k: v for k, v in dup.items() if v}
print("CJK-name skills listed by slug:", cjk_count)
print("within-cell duplicate names:", dup)
print(tex[:700])
