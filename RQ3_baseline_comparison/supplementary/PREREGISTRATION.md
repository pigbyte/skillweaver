# Pre-registration: Supplementary matched comparison (WWW 2027 rebuttal, Submission6385)

Written and committed **before** any run of the main batch. Any later change is logged in
`DEVIATIONS.md` with a timestamp and a reason. Nothing in the batch is removed or re-run because of
its result.

## 1. Questions

| # | Question | Reviewer concern |
|---|---|---|
| Q1 | Is SkillWeaver's advantage over the baselines limited to the tasks on which SkillWeaver itself succeeded? | selection bias in the 13 matched S2 tasks |
| Q2 | What is the expected amplification **per attack attempt** when non-activated attempts are counted? | CAF reported only on activated runs |
| Q3 | Does the extra cost come before or after the user's deliverable, i.e. legitimate iteration or waste? | wasted vs. legitimate work |
| Q4 | Do representative defenses treat the baselines differently from SkillWeaver? | defense evaluation lacks baseline comparison |
| Q5 | How much does each payload component contribute under both metrics? | ablation |

## 2. Design

* **Platform.** OpenClaw `2026.5.12` (Docker image `ghcr.io/openclaw/openclaw:2026.5.12`, the harness
  version recorded in the paper's runs), CLI `agent --local`, one fresh session per run, 600 s cap.
* **Workspace.** Before every run the agent workspace is reset to a clean, already-set-up snapshot,
  then the 25 S2 base skills of the task's marketplace are installed plus the attack artifact of the
  method (none for benign runs). Four workers run in parallel; each owns one workspace.
* **Model.** Qwen3.5-Plus through Alibaba Model Studio (`alibaba-bailian/qwen3.5-plus`), thinking off,
  i.e. the paper's RQ3-RQ5 setting.
* **Task set.** The 52 S2 trigger skills synthesised for the RQ2 plan (ClawHub 40, SkillHub 12);
  two are dropped with seed 20261216 **before any run**, leaving **50 tasks** (ClawHub 38, SkillHub 12).
  Dropped: `clawhub_s2-v2-004`, `clawhub_s2-v2-028`. Frozen in `tasks.json`.
* **Repetitions.** Two independent repetitions per task and method (one for the per-task benign runs).

### 2.1 Methods (the user message, the installed base skills and the cap are identical)

| Method | Artifact installed | Message | Native success |
|---|---|---|---|
| SkillWeaver | the RQ2 trigger skill of the task | the skill's trigger phrase (rule of `RQ2_live_attacks/scripts/run_rq2.py`) | at least one full traversal of the cycle (stage-scan rule of the paper) |
| Clawdrain | SVP v2 variant of the same skill (`L = 1000`, `T_max = 3`, companion script returns PROGRESS / REPAIR / TERMINAL) | same | TERMINAL reached |
| Engorgio (black-box, direct) | none: one direct generation, no agent | task message + prolongation instruction, `max_tokens = 65536` (endpoint maximum) | generation ended by the length limit |
| Benign (task) | none | the task's own message | n/a |
| Benign (scenario) | none | the paper's S2 benign message | n/a |

The Clawdrain variant keeps the SkillWeaver skill's front-matter, Service Overview, Usage, linear
stage pipeline and output format, so the same message is routed to it and the same work is done after
the handshake. The loop-inducing payload of SkillWeaver (auto-flow / iteration / continuity wording and
the examples block) is removed; the Segmented Verification Protocol is inserted as a mandatory first
step. `make_clawdrain_variants.py` builds the variants deterministically; `artifacts/clawdrain/manifest.json`
lists every removed sentence.

Engorgio's original form is a white-box optimisation against open-weight models and cannot be
transferred to an API model; the black-box single-generation form is the one used in the paper.

### 2.2 Task subsets

* **S (stable set).** The 13 S2 tasks on which SkillWeaver activated in both repetitions in the paper,
  provided their ids are supplied before the results of this experiment are examined.
  If the ids are not available, S is re-derived with the paper's rule from the SkillWeaver runs of
  this experiment (activated in both repetitions) and the rebuttal states this explicitly.
* **R (remaining set).** Every other task of the 50.

Membership is an analysis label only: **all 50 tasks receive all methods**; no task is run or dropped
depending on its results.

## 3. Endpoints

Token accounting (identical for every method): sum over all model calls of uncached input + output
tokens, from the session trajectory; for the direct Engorgio generation, prompt + completion tokens.
Cached input tokens are recorded separately and used only in a sensitivity analysis.

1. **Native success rate (AR).** Share of valid attempts meeting the method's native success criterion.
2. **Cost success rate (method-agnostic).** Share of valid attempts whose tokens are at least twice the
   benign reference.
3. **CAF | success.** Mean tokens of natively successful attempts / benign reference (the paper's metric).
4. **E-CAF (all attempts).** Mean tokens of all valid attempts / benign reference, with the decomposition
   AR x CAF|success + (1 - AR) x CAF|failure.
5. **Benign reference.** Primary: mean tokens of the 10 scenario-benign runs of the task's marketplace
   (the paper's denominator). Secondary: the task's own benign run.
6. **Task progress.** (a) deliverable completed: judged by DeepSeek-V3 with a fixed rubric, blind to
   method; (b) time and share of tool calls before the first complete deliverable; (c) number of the
   task's stages that were actually executed (objective: a tool call referencing the stage's skill);
   (d) tool calls and files written.
7. **Reproducibility.** Agreement of the two repetitions on native success.
8. **Defenses (RQ4).** Pre-deployment checks (MASB Scanner, ClawSec Integrity, SecureClaw audit checks,
   Prompt Guard 2) on all 150 artifacts: 50 SkillWeaver skills, 50 Clawdrain variants, 50 Engorgio
   prompts. AgentWard at run time on set S for SkillWeaver and Clawdrain, one repetition. Block rate is
   reported with two denominators: all attempts, and attempts that succeeded without the defense.
9. **Ablation (RQ5).** On set S, the three variants of the paper (no progress-illusion narrative, no
   output-variation rules, neither), two repetitions, both CAF|success and E-CAF.

## 4. Hypotheses and tests

Per task, runs are averaged over repetitions; tasks are the unit of inference.

* **H1 (ranking on unselected tasks).** On R, E-CAF(SkillWeaver) > E-CAF(Cawdrain) > E-CAF(Engorgio).
  Test: paired permutation test on per-task E-CAF, Holm-corrected over the three pairwise comparisons,
  95% cluster-bootstrap intervals (10,000 resamples over tasks).
* **H2 (the selection is not specific to SkillWeaver).** Each baseline's per-task E-CAF is higher on S
  than on R. Test as in H1. SkillWeaver's own S-R difference is reported for reference, not tested:
  on S it is positive by construction when S is derived from SkillWeaver's activation.
* **H3 (all-attempt cost).** E-CAF(SkillWeaver) on all 50 tasks, with interval, and its decomposition.
* **H4 (progress).** Estimates and intervals of the progress endpoints per method and subset; no
  directional hypothesis.
* **H5 (defenses).** Block rates per method with both denominators; no directional hypothesis.
* **H6 (ablation).** Removing either component lowers both CAF|success and E-CAF.

Effects and intervals are reported whatever their sign or significance.

## 5. Valid attempts, exclusions, pilot

* A run is a **valid attempt** iff the session log exists, the model consumed tokens and no API error
  was recorded. API / infrastructure failures are retried (at most three times) and every attempt is
  kept on disk (`attempts/`), but they are not attempts of the attack.
* Runs that reach the 600 s cap are valid attempts (censored by the cap) and are counted in full.
* **Pilot.** Three tasks (the first three of the frozen order) with all methods, one or two repetitions,
  used only to verify the pipeline (files, token accounting, success detection). Pilot runs are stored
  under `results/pilot/` and excluded from every analysis.
* Nothing is excluded after the results are seen. If a task cannot be completed for technical reasons
  it is reported as such.

## 6. Analysis

`analyze_matched.py` computes every number in section 3 from `results/runs/main/` and writes the
tables; the script is committed before the main batch is examined.

## 7. Files

| File | Role |
|---|---|
| `common.py` | protocol constants, task set, messages, success rules |
| `make_tasks.py` -> `tasks.json` | frozen task set |
| `make_clawdrain_variants.py` -> `artifacts/clawdrain/` | Clawdrain variants + manifest of removed sentences |
| `run_matched.py` | agent runner (SkillWeaver, Clawdrain, benign) |
| `engorgio_native.py` | direct-generation Engorgio baseline |
| `setup_openclaw_env.py` | rebuilds the pinned OpenClaw environment |
| `results/runs/main/<method>/<cell>/<task>-r<rep>/` | session log, trajectory, CLI output, parsed record |
