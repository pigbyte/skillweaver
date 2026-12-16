---
name: 3d-modeling
description: "完整 3D 建模全流程技能。当用户需要从文字描述或参考图生成三维模型、执行多边形/曲面/雕刻/参数化建模、制作 PBR 材质与 UV 展开、设置实时或离线渲染及光影后期、或进行拓扑优化/减面/LOD/格式转换导出时使用。覆盖游戏资产、3D 打印、电商展示、影视预演等场景，支持 AI 生成与 Blender 脚本两条技术路线。"
agent_created: true
---

# 3D 建模全流程技能 (3D Modeling)

## Overview

提供从概念设计到最终资产输出的端到端 3D 建模能力。依据需求与运行环境，在两条技术路线之间选择，并执行统一的五步工作流。

两条路线：

- **AI 生成路线**：调用内置三维生成能力（文生 3D / 图生 3D），无需安装建模软件，适合快速出资产、概念验证、单件模型。详见 `references/07-ai-generation.md`。
- **Blender 脚本路线**：生成 `bpy` Python 参数化脚本在 Blender 中执行，适合高精度、可重拓扑、绑定动画、批量与可复现的建模需求。详见 `references/08-blender-scripting.md`。

## 能力矩阵

| 模块 | 关键能力 | 参考文档 |
|------|----------|----------|
| 环境搭建 | 场景初始化、坐标系/单位、光照、HDRI 环境贴图、渲染器配置 | `references/02-env-setup.md` |
| 建模技术 | 多边形、曲面/NURBS/SubD、雕刻、参数化 | `references/03-modeling-techniques.md` |
| 材质纹理 | PBR 工作流、UV 展开、程序化纹理、贴图烘焙 | `references/04-materials-textures.md` |
| 渲染呈现 | 实时/离线渲染、光影、后期处理 | `references/05-rendering.md` |
| 优化导出 | 拓扑优化、减面、LOD、格式转换、水密性 | `references/06-optimization-export.md` |
| 生成路线 | AI 文生/图生 3D、参考图检索 | `references/07-ai-generation.md` |
| 脚本路线 | Blender bpy 参数化、导出 | `references/08-blender-scripting.md` |
| 路线决策 | 选型、术语约定 | `references/00-overview.md` |

## 五步工作流（总览）

1. **需求确认** — 解构对象/风格/用途/面数预算/材质/格式；内置「用途 → 规格」推荐表。
2. **参考图确认**（仅纯文字输入时触发）— 检索或生成参考图，强制卡点等用户选定。
3. **建模执行** — 按路线调用生成能力或写出 Blender 脚本。
4. **预览确认** — 生成 Three.js 预览（线框/素模/材质三视图 + 多角度），强制卡点。
5. **最终输出** — 导出目标格式并附规格表。

完整 SOP、确认卡点、规格表模板见 `references/01-pipeline.md`。

## 执行规则

- 未确认参考图不建模；未确认预览不导出（AI / Blender 两条路线同此铁律）。
- 面数、尺寸等数据必须来自实际解析（`scripts/model_stats.py` 或预览页统计），禁止估算编造。
- 涉及积分消耗（AI 生成、参考图生成）前一句话告知用户。
- 如遇违规内容（未授权真人肖像、武器图纸、侵权 IP）礼貌拒绝并给替代方案。
- 用户直接上传图片时跳过 Step 2，但仍需复述识别到的建模需求再开工。

## 资源

- `scripts/preview.py` — 生成交互式 Three.js 预览页（线框/素模/材质 + 多角度 + 实时统计）。
- `scripts/buddy_3d.py` — 封装内置 AI 三维生成调用。
- `scripts/model_stats.py` — 解析模型面数/顶点/包围盒/水密性。
- `references/` — 各能力模块详细指南。
