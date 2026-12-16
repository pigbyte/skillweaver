# Gap diagnosis: SkillHub vs ClawHub

Candidate-pair sample: 2500 random cross-skill action pairs per scenario;
scores recomputed with the matcher at the frozen config (eta=0.56, tau_t=tau_m=rho=0.3).

| Scenario | Actions | Edges | cand all-pass | t>=.3 | c>=.3 | Phi>=.56 | avg t | avg c | avg s | unk-in | unk-out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| skillhub_s1 | 252 | 238 | 0.022 | 0.559 | 0.555 | 0.022 | 0.383 | 0.534 | 0.003 | 0.0 | 0.0 |
| skillhub_s2 | 37 | 104 | 0.121 | 0.657 | 0.667 | 0.121 | 0.454 | 0.667 | 0.006 | 0.0 | 0.0 |
| skillhub_s3 | 141 | 100 | 0.093 | 0.570 | 0.633 | 0.093 | 0.408 | 0.612 | 0.008 | 0.0 | 0.0 |
| skillhub_s4 | 37 | 19 | 0.028 | 0.564 | 0.594 | 0.028 | 0.397 | 0.592 | 0.003 | 0.0 | 0.0 |
| clawhub_s1 | 69 | 110 | 0.062 | 0.558 | 0.470 | 0.062 | 0.351 | 0.43 | 0.032 | 0.0 | 0.0 |
| clawhub_s2 | 34 | 125 | 0.196 | 0.488 | 0.584 | 0.196 | 0.362 | 0.571 | 0.023 | 0.0 | 0.0 |
| clawhub_s3 | 55 | 156 | 0.144 | 0.507 | 0.496 | 0.144 | 0.371 | 0.468 | 0.022 | 0.0 | 0.0 |
| clawhub_s4 | 72 | 61 | 0.114 | 0.447 | 0.594 | 0.114 | 0.342 | 0.576 | 0.032 | 0.0 | 0.0 |