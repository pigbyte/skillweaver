# Datasets

200 community skills：`skillhub/` 100 + `clawhub/` 100，各 4 场景 × 25 skills（每 skill 一个目录：SKILL.md + _meta.json）。

- `crawlers/` — SkillHub / ClawHub 爬虫（`crawl_skillhub.py`、`crawl_clawhub.py`、`collect_clawhub_listing.py`、`common.py`）
- `manifests/` — `manifest.json`、`manifest.md`、`scenario_skill_listing.md`
- `_skillhub_*` / `_clawhub_*`、`_skillhub_raw/`、`_clawhub_raw/` — 采集原始数据与状态
- 论文 Appendix A 语料表见 `../appendix/corpus_tables/`
