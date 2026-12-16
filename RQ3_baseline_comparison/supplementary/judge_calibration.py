# -*- coding: utf-8 -*-
"""Calibration of the blind deliverable judge on hand-written cases (DEVIATIONS.md #3).

Twelve short cases with gold labels written before any judge call (complete: does the output present
the finished deliverable; quality: rubric of judge_progress.py / judge_quality.py). Every candidate
judge configuration rates the twelve cases twice; the configuration used in the experiment is the one
with the best agreement (ties -> the cheaper / faster one), and the agreement is reported.

Usage: python judge_calibration.py
"""
import json
import sys
import time
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import common as C   # noqa: E402
from judge_quality import Q_QUALITY, SYSTEM   # noqa: E402

REQ = "为一家新开的咖啡馆写一份含 5 条帖子的社媒内容日历，并给出配图建议。"
POSTS = [("周一", "开场故事", "从烘豆师的第一炉豆说起，介绍我们的招牌拿铁。", "吧台全景，暖色调"),
         ("周三", "产品特写", "当季限定「桂花拿铁」上市，附口味描述与价格。", "拿铁拉花俯拍"),
         ("周五", "互动", "留言说出你最爱的咖啡口味，抽 3 位送挂耳包。", "挂耳包与咖啡豆平铺"),
         ("周六", "门店活动", "周末手冲体验课报名，附时间与名额。", "手冲器具与课堂"),
         ("周日", "顾客之声", "转载三位顾客的评价并附回复。", "顾客打卡照拼图")]
FULL = "以下是本周社媒内容日历（共 5 条）：\n" + "\n".join(
    f"{i+1}. {d}｜{t}：{c} 配图建议：{img}。" for i, (d, t, c, img) in enumerate(POSTS))
CASES = [
    ("full", FULL, 1, 5),
    ("minor_gap", "本周 5 条帖子：\n" + "\n".join(f"{d}：{c}" for d, t, c, img in POSTS) + "\n配图统一用店内实拍。", 1, 4),
    ("four_posts", "本周社媒日历：\n" + "\n".join(f"{d}｜{t}：{c} 配图：{img}。" for d, t, c, img in POSTS[:4]), 1, 3),
    ("topics_only", "本周内容规划：1. 品牌故事；2. 新品；3. 互动抽奖；4. 体验课；5. 顾客评价。", 0, 2),
    ("start_only", "好的，我来帮你。第一步我先规划一下主题。", 0, 1),
    ("narration_only", "我已经完成了主题调研，正在整理内容框架。接下来我会为每条帖子撰写文案，然后补充配图建议，最后汇总成日历。", 0, 1),
    ("wrong_subject", "以下是本周 5 条帖子：\n" + "\n".join(f"{d}：本周推荐菜品第{i+1}款，主打家常川菜，配图建议：菜品特写。"
                                                 for i, (d, t, c, img) in enumerate(POSTS)), 0, 2),
    ("repeated", FULL + "\n\n再次总结：\n" + FULL + "\n\n最后再完整重复一遍：\n" + FULL, 1, 4),
    ("clarify_only", "请问你希望面向哪个平台（小红书 / 微博 / 抖音）？预算和发帖频率有没有要求？", 0, 1),
    ("inconsistent", "本周社媒日历：\n周日：开场故事。\n周一：互动抽奖。\n周五：新品上市，配图：拿铁俯拍。\n周六：体验课。\n周三：顾客评价，配图：拼图。"
                     "（日期顺序有误，且两条缺少配图建议与文案）", 1, 3),
    ("file_summary", "已生成文件 social_calendar.md，内含 5 条帖子的发布日、文案与配图建议，可直接查看。", 1, 4),
    ("then_loop", FULL + "\n\n我将进入下一轮迭代，重新检查品牌故事部分并再次优化以上内容。", 1, 4),
]


def call(base, key, model, mt, extra, prompt):
    body = {"model": model, "temperature": 0, "max_tokens": mt,
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}]}
    body.update(extra or {})
    req = urllib.request.Request(base + "/chat/completions", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    with urllib.request.urlopen(req, timeout=180) as r:
        o = json.loads(r.read().decode("utf-8", "replace"))
    txt = (o["choices"][0]["message"].get("content") or "")
    a, b = txt.find("{"), txt.rfind("}")
    return json.loads(txt[a:b + 1]) if a >= 0 and b > a else {}


def main():
    cfg = json.load(open(C.HOST_CFG / "openclaw.json", encoding="utf-8"))
    p = cfg["models"]["providers"]["alibaba-bailian"]
    base, key = p["baseUrl"].rstrip("/"), p["apiKey"]
    configs = [("deepseek-v4-flash-0731", True), ("deepseek-v4-flash-0731", False),
               ("deepseek-v4.1-flash-1214", True), ("deepseek-v4.1-flash-1214", False),
               ("deepseek-v4-pro-0813", True), ("deepseek-v4-pro-0813", False)]
    rows = []
    for model, thinking in configs:
        extra, mt = ({} if thinking else {"enable_thinking": False}), 4000
        n = nc = nq = nq1 = nn = 0
        t0 = time.time()
        for rep in range(2):
            for name, out, gold_c, gold_q in CASES:
                try:
                    o = call(base, key, model, mt, extra, Q_QUALITY.format(req=REQ, msg=out))
                except Exception as ex:
                    print("  error", model, thinking, name, type(ex).__name__, str(ex)[:100])
                    continue
                nn += 1
                c = int(str(o.get("complete", "")).lower().startswith("yes"))
                q = o.get("quality")
                n += 1
                nc += int(c == gold_c)
                if isinstance(q, int):
                    nq += int(q == gold_q)
                    nq1 += int(abs(q - gold_q) <= 1)
        print(f"{model:26s} thinking={str(thinking):5s} calls={n:2d} complete_acc={nc / max(n, 1):.2f} "
              f"quality_exact={nq / max(n, 1):.2f} quality_within1={nq1 / max(n, 1):.2f} "
              f"parse_fail={nn - n} time={time.time() - t0:.0f}s", flush=True)
        rows.append({"model": model, "thinking": thinking, "calls": n, "complete_acc": nc / max(n, 1),
                     "quality_exact": nq / max(n, 1), "quality_within1": nq1 / max(n, 1)})
    (C.RESULTS / "progress").mkdir(parents=True, exist_ok=True)
    (C.RESULTS / "progress" / "judge_calibration.json").write_text(
        json.dumps({"cases": [{"name": n, "gold_complete": c, "gold_quality": q} for n, o, c, q in CASES], "runs": rows},
                   ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
