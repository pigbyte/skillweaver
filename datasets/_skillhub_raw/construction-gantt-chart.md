---
name: construction-gantt-chart
description: >
  This skill should be used when the user needs to generate construction schedule Gantt charts
  for building projects. It produces A4-landscape paginated Gantt charts (PNG) and Excel files
  with embedded timeline bars, hierarchical task breakdown (division → sub-division → work item),
  CPM critical path calculation, left-side schedule table with T+N date format, M1/M2/M3 month
  timeline, and per-page headers.
  Trigger phrases include "横道图", "施工进度计划", "甘特图", "Gantt chart", "施工计划图",
  "进度计划", "施工组织进度".
---

# 施工进度计划横道图生成器

根据用户提供的任务数据（JSON 格式），自动计算 CPM 关键路径，输出 A4 横版分页 PNG 和带横道条的 Excel。

## 工作流

1. **判断项目类型** — 读取 `docs/building-engineering-logic.md`，按规则判断是否为建筑工程；若是，加载 `resources/Building Engineering Resources.md`（GB50300-2013）
2. **收集信息** — 项目名称、起始日期、任务层级（分部→子分部→分项）及工期与前置关系
3. **构建 JSON** — 格式规范见 `docs/reference.md`
4. **运行脚本** — `python scripts/generate_gantt.py --input tasks.json --output ./output`
5. **交付结果**

## 执行命令

```bash
python scripts/generate_gantt.py --input tasks.json --output ./output          # PNG + Excel
python scripts/generate_gantt.py --input tasks.json --output ./output --format png    # 仅 PNG
python scripts/generate_gantt.py --input tasks.json --output ./output --format excel  # 仅 Excel
```

**依赖**: matplotlib, networkx, Pillow (PNG), openpyxl (Excel)

## 文档索引

| 文件 | 说明 |
|------|------|
| `docs/reference.md` | JSON 格式、字段说明、颜色映射、输出物详情、自定义指南 |
| `docs/building-engineering-logic.md` | 建筑工程判断逻辑与资源文件说明 |
| `resources/Building Engineering Resources.md` | GB50300-2013 建筑工程施工质量验收统一标准 |
| `scripts/example.json` | 示例数据文件 |

## 文件结构

```
construction-gantt-chart/
├── SKILL.md                              ← 本文件
├── docs/
│   ├── reference.md                      ← 技术参考
│   └── building-engineering-logic.md     ← 建筑工程判断逻辑
├── scripts/
│   ├── generate_gantt.py                 ← 主脚本
│   └── example.json                      ← 示例数据
└── resources/
    └── Building Engineering Resources.md ← GB50300-2013
```
