# -*- coding: utf-8 -*-
from pathlib import Path
import json

base = Path(r"datasets")
cells = {}
special = set()
SPECIAL = set("#$%&_{}~^\\")
for market in ["skillhub", "clawhub"]:
    for s, label in [("s1-office-collaboration", "S1"),
                     ("s2-content-creation", "S2"),
                     ("s3-data-analysis", "S3"),
                     ("s4-customer-service", "S4")]:
        d = base / market / s
        names = sorted(p.name for p in d.iterdir() if p.is_dir())
        cells[f"{market}_{label}"] = names
        for n in names:
            if any(ch in SPECIAL for ch in n):
                special.add(n)
print({k: len(v) for k, v in cells.items()})
print("special:", sorted(special))
Path(r"exp/RQ2/corpus_names.json").write_text(
    json.dumps(cells, ensure_ascii=False, indent=1), encoding="utf-8")
