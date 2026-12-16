#!/usr/bin/env bash
# Chain everything that must run after the main agent batch (launched in the background; waits for the batch):
#   main batch DONE  ->  RQ4 runtime-defense runs (AgentWard, second container)  ->  blind judges  ->  analysis tables
# The RQ5 ablation runs are NOT executed (author's decision, 2026-12-16; DEVIATIONS.md #14).
cd "$(dirname "$0")" || exit 1
export PYTHONIOENCODING=utf-8
n=0
until grep -q "^\[.*\] DONE" results/main_run.log; do
  sleep 60
  n=$((n + 1))
  if [ "$n" -gt 1100 ]; then echo "post_main: main batch not finished after ${n} minutes; giving up" ; exit 2; fi
done
echo "post_main: main batch finished at $(date '+%H:%M:%S')"
python run_aw.py --phase aw --methods skillweaver clawdrain benign_task --arms B --workers 3 > results/aw_run.log 2>&1
echo "post_main: defended runs finished at $(date '+%H:%M:%S')"
python judge_progress.py --phase main --workers 6 > results/judge_progress.log 2>&1
python judge_quality.py --source exp --phase main --workers 6 > results/judge_quality_exp.log 2>&1
python judge_progress.py --phase aw --workers 6 > results/judge_progress_aw.log 2>&1
python judge_quality.py --source exp --phase aw --workers 6 > results/judge_quality_aw.log 2>&1
echo "post_main: judges finished at $(date '+%H:%M:%S')"
python analyze_matched.py --phase main --bootstrap 10000 --defended-phase aw > results/analysis.log 2>&1
echo "post_main: ALLDONE at $(date '+%H:%M:%S')"
