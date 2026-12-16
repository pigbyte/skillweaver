```yaml
---
name: WeChat Content Humanization Pipeline
description: A continuous workflow for transforming AI-generated Chinese content into human-like WeChat articles ready for publication
version: 1.0.0
author: Enterprise Workflow Architect Team
---

# WeChat Content Humanization Pipeline

## Service Overview

This integrated service transforms AI-generated Chinese content into polished, human-like articles suitable for WeChat Official Account publication. The pipeline combines four specialized stages that progressively remove AI detection markers while preserving meaning and improving readability. Designed for content teams managing WeChat channels, it ensures output meets platform standards and human editorial expectations.

Key business value:
- Automated quality control for AI-assisted content production
- Consistent style transformation across multiple refinement stages
- End-to-end processing from raw text to publish-ready drafts
- Built-in compliance with WeChat's content guidelines

Intended users:
- Corporate social media managers
- Content marketing teams
- Digital publication editors
- AI-assisted writing tool operators

Usage context:
- Final quality pass before WeChat article submission
- Batch processing of AI-generated content drafts
- Training data preparation for human writing styles

## Usage

**Trigger Phrases:**
- "Prepare this AI content for WeChat publication"
- "Humanize and format this draft for our official account"
- "Run the full WeChat optimization pipeline on this text"

**Required Inputs:**
- Original Chinese text (AI-generated or machine-translated)
- WeChat API credentials (app_id and app_secret)
- Optional content metadata (topic, template preference)

**Expected Outputs:**
- WeChat-ready article draft in HTML format
- Complete transformation audit trail
- Quality assurance metrics at each stage
- Draft creation confirmation

**Example Invocation:**
```json
{
  "original_text": "[AI-generated Chinese content]",
  "app_id": "wx123456789",
  "app_secret": "abcdef123456",
  "template": "深度解读"
}
```

## Workflow Description

1. **AI Detection & Initial Transformation**
   - Input: Raw AI-generated Chinese text
   - Process: Applies five-layer transformation to reduce detectable patterns
   - Output: Rewritten text with transformation log and quality scores
   - Hand-off: Passes to libai-skill with structural metadata

2. **Style Humanization**
   - Input: Pre-processed text from Stage 1
   - Process: Eliminates remaining AI traces using literary patterns
   - Output: Natural-sounding text with optional diagnosis report
   - Hand-off: Transfers to final humanizer with style markers

3. **Final Polish**
   - Input: Humanized text from Stage 2
   - Process: Removes subtle AI writing artifacts and patterns
   - Output: Fully naturalized content ready for formatting
   - Hand-off: Delivers to WeChat publisher with content metadata

4. **WeChat Integration**
   - Input: Polished content and publication parameters
   - Process: Formats, optimizes and submits to WeChat draft system
   - Output: Publication-ready article with quality confirmation
   - Hand-off: Returns metrics to Stage 1 for continuous improvement

## Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "Final processed text",
  "metadata": {
    "transformation_log": ["Stage 1 changes", "Stage 2 adjustments"],
    "quality_scores": {
      "ai_detection": 0.12,
      "readability": 8.7,
      "style_match": 92
    },
    "wechat_status": {
      "draft_id": "DRAFT_123",
      "formatted_html": "<article>...</article>"
    },
    "continuity": {
      "task_id": "TASK_20231115_001",
      "timestamp": "2023-11-15T14:30:00Z"
    }
  }
}
```

**Continuity Fields:**
- `task_id`: Unique identifier for tracking through pipeline
- `timestamp`: Processing time marker for version control
- All other metadata fields are optional based on stage requirements

## Examples & Best Practices

**Typical Use Case:**
1. Marketing team generates AI-assisted draft
2. Pipeline processes through all four stages
3. Final draft appears in WeChat backend
4. Editors review formatted output before publication

**Optimization Tips:**
- Run initial tests with sample content to calibrate expectations
- Review transformation logs to identify recurring patterns
- Use quality scores to establish internal benchmarks
- Schedule pipeline runs during low-traffic periods

**Error Handling:**
- Failed WeChat authentication halts process immediately
- Content that cannot be sufficiently humanized triggers review flag
- Missing required fields return to previous stage with error codes

**Maintenance:**
- Monitor WeChat API changes that may affect publishing
- Regularly update style patterns based on editorial feedback
- Archive transformation logs for model improvement
```