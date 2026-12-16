# -*- coding: utf-8 -*-
"""Count deduped cycle pool across all RQ1 run sources."""
import json, glob, collections

pool = collections.defaultdict(set)
for f in glob.glob('pipe_*/results.json') + glob.glob('RQ1/run[12]/*/results.json'):
    d = json.load(open(f, encoding='utf-8'))
    sd = d['config']['skills_dir'].replace('\\', '/')
    market = 'clawhub' if 'clawhub' in sd else 'skillhub'
    scen = sd.split('/')[-1][:2]
    for c in d.get('cycles', []):
        pool[(market, scen)].add(tuple(c['skill_names']))

tot = 0
for k in sorted(pool):
    print(k[0], k[1], 'dedup cycles:', len(pool[k]))
    tot += len(pool[k])
print('TOTAL (union, all param sources):', tot)
