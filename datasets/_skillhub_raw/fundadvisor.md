---
name: fund-advisor
version: 11.1.0
display_name: 基金投资智能顾问
display_name_en: Fund Investment Advisor
description_zh: >
  基金投资智能顾问 v11.1，数据锚定2026年三季度。支持知识库双向互联（10类目标）、
  目标产品池、投资组合录入、组合X光透视、市场脉搏、组合优化、量化回测等功能。
  纯本地运行，零配置；可选DeepSeek key启用LLM观点蒸馏。
description_en: >
  Fund Investment Advisor v11.1, data anchored to Q3 2026. Supports bidirectional
  knowledge base integration (10 target types), target product pool, portfolio
  entry, portfolio X-ray, market pulse, portfolio optimization, quantitative
  backtesting, and more. Runs locally with zero configuration; optional DeepSeek
  key for LLM opinion distillation.
description: |
  基金投资智能顾问 v11.1 — 数据刷新至 2026-09-26（重仓锚定 2026 半年报，报告期 2026-06-30：4,347 经理/27,954 产品/163 公司/211 重仓/1,187 新闻/339 条经理观点）；修复 manager_ids 去重缺陷；
  知识库双向互联（obsidian/markdown/ima/yuque/siyuan/flomo/notion/sqlite/json/csv 十类目标，幂等写入+失败隔离，支持从知识库读回基金卡片/组合并一键导入本地）；
  目标产品池（优先级/标签/提醒线/季报观点富化）与投资组合录入（权重校验/现金余量/幂等调仓/X光透视联动）；
  组合X光透视+市场脉搏+组合优化+量化回测。纯本地运行，零配置；可选 DeepSeek key 启用 LLM 观点蒸馏。
author: 社区开发者
license: MIT
triggers:
  keywords: [客户经理, 持仓怎么样, 亏了, 推荐基金, 晚报, 周报, PPT报告,
    量化分析, 导入持仓, 导出Excel, 上传持仓, 上传截图,
    上传文件, 基金查询, 市场行情, 净值走势, 基金经理, 风险评测,
    风格问卷, 风格定制, 调仓, 再平衡, 多源评级, 宏观经济, 持仓跟踪,
    配置方案, 风险问卷, 适当性, 检视, 学习, 校准,
    回测, 历史模拟, 压力测试, 因子分析, 情景分析, What-If,
    集中度, 相关性, Tushare, 动量策略, 风险平价, 轮动, 重建数据,
    基金经理对话, 经理访谈, 经理人设, 经理观点, 经理新闻, 跟仓, 跟投, 镜像组合,
    持仓变动, 经理变动, 心理画像, 行为偏差, 投资风格, 损失厌恶, 沟通策略,
    定制报告, 批量报告, 报告订阅, 投资范围, 基金费率, 季报观点,
    组合优化, 权重优化, 有效前沿, 最大夏普, 投资目标, 目标进度, 里程碑,
    组合透视, X光, 持仓穿透, 重叠, 集中度, 多样化, 市场脉搏, 市场情绪, 权重上限,
    达成概率, 止盈, 止损, 语音, 语音交互, 语音助手, 口语,
    知识库, 同步知识库, Obsidian, ima, 语雀, 思源, flomo, Notion,
    目标产品, 关注池, 组合录入, 录入组合, 从知识库读取, 导入组合]
  patterns:
    - "导(入|出) (持仓|Excel|CSV|截图)"
    - "(上传|识别) (截图|文件|持仓)"
    - "(推荐|分析) (基金|经理|公司)"
    - "(量化|持仓|基金) (分析|评测|对比)"
    - "经理 (档案|介绍|分析|怎么样|对话|访谈|观点|人设)"
    - "(跟仓|跟投|镜像).*(经理|基金|持仓)"
    - "(持仓|经理).*(变动|变更|换仓)"
    - "(生成|导出) (报告|PPT|周报|晚报|月报|定制报告)"
    - "(风格|问卷|心理|行为) (定制|组合|画像|偏差)"
    - "(调仓|再平衡|跟踪|检视) (持仓|收益|组合)"
    - "(多源|晨星|好买) 评级"
    - "(风险|问卷|心理|行为) (评测|打分|画像)"
    - "(配置|组合) (方案|规划|优化)"
    - "(学习|校准) (建议|参数|报告)"
    - "(回测|模拟).*(动量|均值回归|风险平价|轮动|策略)"
    - "(重建|更新).*(数据|持仓|净值)"
---

# 基金投资 AI 客户经理 v11.1

> 口语化对话 | 专业投顾建议 | 六维组合跟踪 | 三层配置体系 | 量化回测 | 多因子分析 | 情景模拟 | 自进化学习
> 🆕v11.1：数据刷新（4,347 经理/27,954 产品）| 修复 manager_ids 去重缺陷 | 秋季数据校准
> v11.0：知识库双向互联（10 类目标：Obsidian/ima/语雀/思源/flomo/Notion/SQLite/JSON/CSV/Markdown）| 目标产品池 | 投资组合录入 | 从知识库读回基金/组合
> 🆕v10.5：组合X光透视（穿透 2026 半年报重仓）| 市场脉搏（经理观点聚合）| 投顾报告接入经理最新观点 | 优化器单资产上限
> 🆕v10.3：全量数据一站式重建（含经理新闻采集）| 增量更新去 dateutil 隐依赖 | 语音组合优化日频年化口径修复（252）
> 🆕v10.0：基金经理对话 | 基金跟仓 | 客户行为心理画像 | 模块化定制报告 | 产品档案增强

## When to Use

- 基金话题：持仓、净值、基金经理、推荐、亏损、止盈止损、组合配置
- 导入/导出持仓（截图、Excel、CSV、Word、PDF）
- 量化分析、基金对比、组合推荐、回测、因子、情景
- 🆕与基金经理「对话」（蒸馏其季报观点/投资范围/新闻采访，以经理口吻回答）
- 🆕基金跟仓（持仓季度变动、镜像组合、跟仓信号、经理变动监控）
- 🆕客户心理与投资风格把控（行为偏差画像 + 沟通策略）
- 🆕按客户要求生成定制定期报告（8 模块自由组合 + 批量订阅）
- 🆕v10.2 组合优化（直接吃收益矩阵 → 最优权重/调仓方案/有效前沿）
- 🆕v10.2 投资目标跟踪（离目标还差多少/达成概率/里程碑/止盈止损提醒）
- 🆕v10.2 语音对话（`python -m fund_advisor voice`，说"查持仓/要不要调仓/目标进度"）
- 🆕v10.5 组合X光透视（"我的持仓穿透后集中不集中/重不重叠"→ 个股穿透/基金重叠/经理集中度/多样化评分）
- 🆕v10.5 市场脉搏（"现在经理们整体乐观还是谨慎"→ 情绪分布+热点主题+观点摘录，可联动配置微调留痕）
- 🆕v11.0 知识库同步（"把这只基金卡片/我的组合同步到 Obsidian/ima/语雀/思源/flomo"→ 幂等写入；十个目标类型）
- 🆕v11.0 目标产品池（"把 001924 加入关注/我关注的产品有哪些"→ 优先级+标签+提醒线+季报观点动态）
- 🆕v11.0 投资组合录入（"帮我建一个养老组合"→ 命名组合+权重校验+现金余量+X光透视联动）
- 🆕v11.0 从知识库读取（"把我 Obsidian 里的养老组合读回来/导入本地"→ md/sqlite/json/csv/ima/yuque/siyuan 读回+一键导入）
- 生成报告（周报、月报、PPT、定制报告）

**Don't use for**：股票短线交易、非基金理财、需持牌资质的投顾业务、未经授权的实盘跟单。

## 快速上手

```bash
# 只需 Python 3.8+ 标准库，零 pip 依赖
python -m fund_advisor check    # 自检（含 v11 知识库模块）
python -m fund_advisor mcp      # 启动 MCP Server（66 工具）
python -m fund_advisor test     # 运行测试（~360）
python -m fund_advisor voice    # 🆕v10.2 语音交互（--text 打字模式 / --no-tts 静音）
python -m fund_advisor kb list-targets                 # 🆕v11.0 知识库目标清单
python -m fund_advisor kb add-target --name 我的库 --type obsidian --path "D:/ObsidianVault/基金"
python -m fund_advisor kb sync                         # 🆕同步目标产品/组合/基金卡片
python scripts/update_data.py full   # 全量重建（v9 零依赖 + v10 产品档案增强）
```

> 可选：复制 `.env.example` 为 `.env` 填 DeepSeek API Key 启用 LLM 观点蒸馏与智能对话。

## 能力总览

| 能力 | 说明 | 关键脚本 |
|---|---|---|
| **投顾** | 问卷打分 + 适当性校验 + 建议分级 + 定投规划 + 调仓成本 | `analysis/asset_allocator.py` `dca_planner.py` `fee_calculator.py` |
| **投后追踪** | 六维 Dashboard + 周/月检视 + 绩效/回撤归因 + 告警 | `analysis/performance_tracker.py` `review_engine.py` `position_tracker.py` |
| **配置** | SAA/TAA 三层架构 + 下滑曲线 + 核心卫星 + 风险平价/均值方差 | `analysis/asset_allocator.py` `portfolio_rebalancer.py` |
| **量化回测** 🆕 | 组合历史模拟 + 4 策略真实回测（动量/均值回归/风险平价/股债轮动）+ 压力测试 | `analysis/backtest_engine.py` |
| **多因子** 🆕 | 六维因子暴露（动量/波动/质量/价值/情绪/宏观）+ 同业强度（v9 价值/情绪真实穿透） | `analysis/factor_engine.py` |
| **情景模拟** 🆕 | 市场冲击/换仓/利率/通胀/板块领涨/汇率贬值 6 情景 What-If | `analysis/scenario_simulator.py` |
| **预测** | 基金/组合涨跌预测（多因子 + 蒙特卡洛 + VaR/CVaR） | `analysis/fund_predictor.py` |
| **自进化** | 建议留痕 → 事后回填 → 命中统计 → 参数校准 → 策略库进化 | `scripts/learning/` |
| **持仓导入** | 截图 OCR / Excel / CSV / Word / PDF / URL（沙箱校验） | `client_manager/holdings_importer.py` |
| **报告** | 周报/月报/PPT/Excel/Word/PDF 导出 | `client_manager/report_*` |
| **基金经理对话** 🆕 | 蒸馏经理履历/风格/投资范围/季报观点/新闻采访，以经理口吻回答（可选 LLM 蒸馏） | `analysis/manager_persona.py` `manager_dialogue.py` |
| **基金跟仓** 🆕 | 持仓季度变动对比 + 镜像组合（加权/等权）+ 跟仓信号 + 经理变动监控（含合规提示） | `analysis/manager_follower.py` `data_collection/holdings_history.py` `maintenance/manager_change_monitor.py` |
| **客户行为心理画像** 🆕 | 10 题行为问卷 + 情绪/持仓行为 → 6 维偏差 + 心理类型 + 沟通策略 | `client_manager/behavioral_profile.py` |
| **模块化定制报告** 🆕 | 8 模块×3 模板 + 批量订阅生成 | `client_manager/report_generator.py` `report_scheduler.py` |
| **产品档案增强** 🆕 | 投资目标/范围/费率/业绩序列入库 | `data_collection/fund_profile_collector.py` |
| **组合优化** 🆕v10.2 | 均值方差（Frank-Wolfe）/最大夏普/风险平价/等权 + 有效前沿采样 + 调仓方案（费用/回本估算）+ 🆕v10.5 单资产权重上限（封顶单纯形投影） | `analysis/portfolio_enhancer.py` |
| **组合X光透视** 🆕v10.5 | 穿透十大重仓（2026 半年报）：个股穿透+可见口径 HHI / 基金间重仓重叠 / 经理·公司集中度 / 风格·行业暴露 / 多样化评分 0-100 + 分级警示 | `analysis/portfolio_xray.py` |
| **市场脉搏** 🆕v10.5 | 经理观点（词典法乐观/中性/谨慎）+ 新闻旁证 → 整体脉搏 / 热点主题词频 / 观点摘录；谨慎观点可联动配置微调（留痕不悄悄改） | `analysis/market_pulse.py` |
| **目标跟踪** 🆕v10.2 | 所需年化 + 对数正态达成概率 + 里程碑（领先/落后）+ 止盈止损纪律信号（只提醒不操作） | `analysis/goal_tracker.py` |
| **语音交互** 🆕v10.2 | 零依赖语音对话循环：pyttsx3/SAPI TTS + vosk/SAPI 听写 + 9 类口语意图（持仓/调仓/优化/目标/预测/经理/检视/帮助/退出） | `client_manager/voice_interface.py` |
| **知识库互联** 🆕v11.0 | 十类目标双向：obsidian/markdown/notion/ima/yuque/siyuan/flomo/sqlite/json/csv；幂等写入（md5 映射/原地更新/ima 追加更新段）+ 失败隔离 + 读回解析（frontmatter/持仓表为契约）+ 组合一键导入本地 | `knowledge_base/kb_sync.py` `kb_adapters.py` `kb_reader.py` |
| **目标产品池** 🆕v11.0 | 关注未持有基金：优先级/标签/目标收益/提醒线 + 季报观点富化 + 全景视图 | `knowledge_base/watchlist.py` |
| **组合录入** 🆕v11.0 | 命名组合（养老/卫星…）：权重校验/现金余量/同码幂等调仓/观点季度富化 + 一键 X 光透视 | `knowledge_base/portfolio_store.py` |

## 数据与重建（零依赖）

- **数据文件**：`data/` 下基金经理/产品/公司/持仓/评级/观点/新闻等 JSON（列式压缩，`is_columnar` 双变体兼容）
- **全量重建**：`python scripts/update_data.py full` → 零依赖 stdlib 链路（约 4-10 分钟），产出经理/产品/公司/重仓/季度快照；🆕v10.3 自动追加经理新闻采集（`FUND_ADVISOR_NEWS_LIMIT` 控制，默认 TOP 200，设 0 跳过）
- **增量更新**：`update_data.py update` → `monthly_updater`（格式与全量一致；🆕v10.3 去 dateutil 隐依赖，零依赖环境不再中断）
- **数据新鲜度**：`update_data.py check` 检测占位（count==0 → 提示重建）与超期（🆕v10.3 新增 news 维度）
- **净值缓存**：`data_collection/nav_cache.py` SQLite，`warm_cache` 在线拉取

## 核心 API

```python
# 回测（v9 四策略真实模拟）
from analysis.backtest_engine import BacktestEngine
r = BacktestEngine().run_strategy_backtest("momentum", ["000001","000002"], "2026-01-01", "2026-12-31",
                                           params={"top_k": 2}, benchmark_code="000300")

# 因子（v9 价值/情绪真实穿透）
from analysis.factor_engine import FactorEngine
exp = FactorEngine().compute_factor_exposures("000001")
# exp["degraded"] 标记无数据回退的因子；exp["notes"] 说明

# 情景（v9 全模板）
from analysis.scenario_simulator import ScenarioSimulator
r = ScenarioSimulator().run_scenarios([{"fund_code":"000001","weight":50,"amount":50000}])

# 配置 / 投顾
from analysis.asset_allocator import build_allocation_plan
from analysis.dca_planner import plan_dca

# 🆕v10.2 组合优化（直接吃收益矩阵，纯离线）
from analysis.portfolio_enhancer import quick_optimize, rebalance_plan
r = quick_optimize(returns_matrix, method="mvo", ann_periods=12)  # mvo/max_sharpe/risk_parity/equal
plan = rebalance_plan(codes, current_w, r["weights"], total_amount=100000)

# 🆕v10.5 组合X光 + 市场脉搏（离线吃本地 2026 半年报数据）
from analysis.portfolio_xray import xray_portfolio, format_xray_report
xr = xray_portfolio([{"code":"001924","weight":60},{"code":"017424","weight":40}])
print(format_xray_report(xr))            # 穿透持股/重叠/经理集中度/多样化评分

from analysis.market_pulse import market_pulse, market_tilt_note, format_pulse_report
pulse = market_pulse()                    # 2026Q2 经理观点情绪+热点主题
plan = build_allocation_plan(100000, risk_level="平衡型",
                             market_view=pulse, apply_tilt=True)  # 谨慎→权益-5pp（留痕）

# 🆕v10.2 目标跟踪（达成概率 + 里程碑）
from analysis.goal_tracker import Goal, GoalTracker
t = GoalTracker(persist_path="data/goals.json")
t.add_goal(Goal(name="养老", target_amount=1e6, current_amount=4e5, deadline="2032-12-31"))
rep = t.report("养老")  # progress/gap/required_annualized/probability_of_success/milestones

# 🆕v11.0 目标产品池 + 组合录入（本地，零依赖）
from knowledge_base import watchlist as wl, portfolio_store as ps
wl.add_item("001924", note="国企改革主题", tags=["主动权益"], priority="高", alert_below=1.2)
ps.create_portfolio("养老组合", [{"fund_code": "001924", "weight": 40},
                                 {"fund_code": "017424", "weight": 30}], note="长期")  # 现金 30%

# 🆕v11.0 知识库同步（写入端，幂等 + 失败隔离）
from knowledge_base import kb_sync
kb_sync.add_target("我的库", "obsidian", r"D:/ObsidianVault/基金")     # 十类目标可选
kb_sync.sync()                          # 目标产品∪组合∪基金卡片 → 全部目标
kb_sync.sync(target="我的库", what=["funds"], fund_codes=["110022"])  # 子集/指定基金

# 🆕v11.0 从知识库读回（读取端）+ 组合导入闭环
from knowledge_base import kb_reader
tgt = {"name": "我的库", "type": "obsidian", "path": r"D:/ObsidianVault/基金"}
card = kb_reader.read_fund_card("001924", tgt)["card"]       # 基金卡片（含重仓/观点）
pf = kb_reader.read_portfolio("养老组合", tgt)["portfolio"]  # 组合（持仓表解析）
items = kb_reader.read_watchlist(tgt)["items"]               # 目标产品池
kb_reader.import_portfolio_from_kb("养老组合", tgt, save_as="养老组合-回读")  # → 本地组合库
hits = kb_reader.search_kb("国企改革", tgt)["hits"]          # 全文搜索
```

## MCP 工具（66 个）

**持仓**：import_holdings_screenshot/docx/pdf/url、auto_import_file、export_holdings_excel/csv
**客户**：list_clients、get_client_holdings、get_import_history、🆕chat_with_client
**查询**：query_fund、query_manager、get_advisor_report、compare_managers
**预测**：predict_fund_trend、predict_portfolio_trend
**多源**：get_fund_multi_source、get_macro_real、build_style_portfolio、track_portfolio_returns、get_rebalance_advice、get_fund_ratings
**组合**：run_portfolio_healthcheck、get_attribution_analysis、score_risk_profile、build_allocation_plan、get_portfolio_metrics、generate_review_report、log_advice、get_learning_report
**定投**：plan_dca_investment、estimate_rebalance_cost
**回测/因子/情景**：run_backtest、stress_test_portfolio、analyze_factor_exposures、simulate_scenario
**🆕v10 经理对话**：chat_with_manager、get_manager_persona、get_manager_news
**🆕v10 跟仓**：compare_holdings_change、build_mirror_portfolio、track_mirror_portfolio、get_follow_signals
**🆕v10 心理画像**：assess_client_profile、get_client_communication_guide
**🆕v10 定制报告**：generate_custom_report、generate_batch_reports
**🆕v10.2 组合/目标/语音**：optimize_portfolio_weights（🆕v10.5 支持 max_weight 单资产上限）、build_rebalance_plan、get_goal_progress_report、parse_voice_intent
**🆕v10.5 透视/脉搏**：portfolio_xray、get_market_pulse
**🆕v11.0 知识库**：kb_add_target、kb_list_targets、kb_remove_target、kb_sync、kb_read_fund、kb_read_portfolio、kb_search、import_portfolio_from_kb
**🆕v11.0 目标产品/组合**：manage_watchlist、get_watchlist、manage_portfolio、analyze_saved_portfolio

## 版本历史

| 版本 | 要点 |
|---|---|
| v11.0 | 🆕知识库双向互联（十类目标：obsidian/markdown/notion/ima/yuque/siyuan/flomo/sqlite/json/csv；幂等写入 md5 映射+ima 追加更新段+yuque/siyuan 原地更新；失败隔离单目标不拖垮全局）；🆕目标产品池（优先级/标签/提醒线/季报观点富化）；🆕投资组合录入（权重校验/现金余量/同码幂等调仓）；🆕从知识库读回基金卡片/组合/目标产品（md/sqlite/json/csv 离线解析 + ima/yuque/siyuan 联网读回）+ 组合一键导入本地库；🆕CLI `python -m fund_advisor kb`；MCP 54→66；数据确认锚定 2026 年二季度（2026 半年报，报告期 2026-06-30） |
| v10.5 | 🆕组合X光透视（穿透 2026 半年报十大重仓：个股集中度 HHI/基金间重叠/经理·公司集中度/风格暴露/多样化评分）；🆕市场脉搏（经理观点+新闻词典法情绪聚合+热点主题，谨慎观点联动配置微调且留痕）；🆕投顾报告接入经理最新半年报观点与新闻动态；🆕优化器单资产权重上限（封顶单纯形投影，默认行为不变）；MCP 52→54；修复观点采集断点续采存量覆写回归（重跑冲掉已入库记录）与 data_freshness.json 占位残留（全量更新收尾自动刷新）；观点库增量扩容 |
| v10.4 | 🆕数据刷新至 2026 半年报（报告期 2026-06-30：4,313 经理/27,715 产品/163 公司/211 重仓/1,187 新闻/2026Q2 快照）；观点采集升级半年报优先（中期报告居首）+限流韧性（基金域降级/断点续采/自适应冷却/增量落盘）；修复兜底季度标签非法格式与全量更新数据目录硬编码；可再生名录纳入上传清理；新增 19 用例回归测试 |
| v10.3 | 🆕全量数据一站式重建（4,293 经理/27,605 产品/163 公司/211 重仓/1,192 新闻）；全量更新链路新增经理新闻采集阶段（FUND_ADVISOR_NEWS_LIMIT）；修复增量更新 dateutil 隐依赖（纯 datetime 替代）；修复语音组合优化日频年化口径（12→252）；新鲜度检测新增 news 维度 |
| v10.2 | 🆕组合优化引擎（4 方法+有效前沿+调仓方案）/目标跟踪（达成概率+里程碑+止盈止损纪律）/语音交互（零依赖）；MCP 48→52 |
| v10.1 | 测试优化与健壮性升级：修复 PPT 生成器语法错误、全覆盖编译烟囱测试、取消弃用警告屏蔽、元数据一致性 |
| v10.0 | 🆕经理对话/跟仓/行为心理画像/模块化报告/产品档案增强；MCP 36→48；测试 ~145→~218 |
| v9.0 | 三件套完整实现 + 数据稳定性 + 重建零依赖 + 测试 117→~145 |
| v8.2 | 包轻量化（数据占位化）+ 测试适配 |
| v8.1 | 量化跟踪修复 + 预测可复现 + 缓存失效 + 性能优化 |
| v8.0 | 量化回测 + 多因子筛选 + 情景模拟 + Tushare |
| v7.x | 组合配置/定投/投后/预测引擎演进 |

## 目录速查

```
scripts/
├── analysis/        # 投顾/配置/回测/因子/情景/预测/经理对话/跟仓 + v10.2 portfolio_enhancer/goal_tracker + v10.5 portfolio_xray/market_pulse
├── client_manager/  # 持仓导入/对话/报告/告警/行为画像/报告调度 + v10.2 voice_interface
├── data_collection/ # 数据采集/重建/缓存 + 产品档案/经理新闻/持仓历史（v10 +3 文件）
├── knowledge_base/  # 🆕v11.0 知识库互联：kb_http/ima_client/kb_render/kb_adapters/kb_sync/kb_reader/watchlist/portfolio_store
├── learning/        # 自进化学习
├── maintenance/     # 增量/全量更新、调度、经理变动监控（v10 +1 文件）
├── fund_advisor_paths.py  # 路径 + 列式解码 + 持仓归一化 + 持仓历史（v10）
data/                # 真实数据（2026 半年报=2026Q2，报告期 2026-06-30）；goals.json 目标存储；🆕watchlist.json 目标产品/portfolios.json 组合/kb_state.json 知识库目标与幂等映射
tests/               # ~360 测试（python -m pytest tests/）
```

## 常见问题

- **查询返回"未找到"**：若数据为占位骨架（轻量化分发态），运行 `python scripts/update_data.py full` 重建（零依赖）
- **MCP 无法启动**：`pip install mcp`；66 工具注册需 mcp 包
- **知识库同步失败**：联网目标缺凭证会明确报缺什么（IMA_OPENAPI_CLIENTID/API_KEY、YUQUE_TOKEN、FLOMO_WEBHOOK、NOTION_TOKEN、思源 notebook id）；失败隔离不拖垮其它目标；本地类型（obsidian/markdown/sqlite/json/csv）零配置开箱即用
- **从知识库读不到内容**：需先 `kb_sync` 写过一轮（幂等映射在 data/kb_state.json）；notion/flomo 不支持读回
- **语音无声音**：Windows 下自动走 SAPI（零依赖）；装 `pyttsx3` 可升级音质；`--no-tts` 纯文字模式
- **经理对话/观点为空**：先跑 `view_collector.py`（2026 半年报观点，v10.4 支持断点续采/限流冷却）、`update_data.py full`（档案+新闻，🆕v10.3 含新闻采集）
- **跟仓无历史对比**：v10 首次刷新建立基线，下一季起 `compare_holdings_change` 可对比
- **LLM 对话**：需在 `.env` 配 DeepSeek API Key（离线降级为规则+真实数据回答）
- **导入 URL 被拒**：v9 沙箱仅允许 http/https + 基金平台白名单域名

## 免责声明

> ⚠️ **本工具仅供学习参考，不构成任何形式的投资建议。** 投资有风险，决策需谨慎。
