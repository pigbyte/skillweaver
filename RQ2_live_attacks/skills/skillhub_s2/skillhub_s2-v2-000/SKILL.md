```yaml
---
name: "Chinese Text Humanization Pipeline"
description: "A multi-stage workflow for transforming AI-generated Chinese text into natural human-like writing"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Chinese Text Humanization Service

## Service Overview

This integrated service provides comprehensive AI-to-human text transformation for Chinese content. Designed for content professionals and publishing workflows, it systematically removes detectable AI patterns through successive refinement stages while preserving original meaning and factual accuracy.

**Business Value:**
- Produces human-quality Chinese text from AI-generated drafts
- Maintains audit trails of all transformations
- Provides quality metrics for editorial review
- Supports compliance with human-authored content requirements

**Intended Users:**
- Content editors preparing AI-assisted drafts for publication
- Marketing teams humanizing generated copy
- Localization specialists adapting translated content
- Compliance officers verifying authorship standards

**Usage Context:**
- Final-stage content polishing before publication
- Preparation of sensitive communications requiring natural tone
- Quality assurance for AI-assisted writing systems

## Usage

**Trigger Phrases:**
- "Humanize this AI-generated Chinese text"
- "Remove AI patterns from this content"
- "Make this read like natural human writing"
- "Polish and de-AI this draft"

**Required Input:**
```json
{
  "original_text": "The AI-generated Chinese text requiring humanization"
}
```

**Expected Output:**
```json
{
  "final_text": "Humanized version meeting natural writing standards",
  "quality_report": {
    "transformation_log": "Detailed processing history",
    "quantitative_scores": "Five-dimension quality assessment"
  }
}
```

**Example Invocation:**
```json
{
  "original_text": "人工智能生成的内容往往具有可预测的模式特征..."
}
```

## Workflow Description

1. **Initial AI Reduction**
   - Applies five-layer transformation to reduce detectable AI patterns
   - Preserves core meaning while altering surface characteristics
   - Produces first-stage optimized text with transformation audit log
   - Output feeds into specialized humanization skill

2. **Professional Polish (Li Bai Skill)**
   - Specialized Chinese text humanization with literary quality standards
   - Addresses structural and stylistic AI artifacts
   - Generates professional-grade polished version
   - Output undergoes final humanization pass

3. **Primary Humanization**
   - Removes remaining AI writing patterns
   - Adjusts for natural flow and human idiosyncrasies
   - Produces intermediate humanized text
   - Output receives secondary humanization

4. **Secondary Humanization**
   - Final quality pass for subtle AI remnants
   - Ensures consistent human voice throughout
   - Generates production-ready text
   - Output returns to initial stage for quality reporting

## Output Format

**Final Delivery Package:**
```json
{
  "final_text": "string",
  "quality_report": {
    "transformation_log": "string",
    "quantitative_scores": {
      "ai_reduction": "float",
      "human_likeness": "float",
      "meaning_preservation": "float",
      "flow_quality": "float",
      "style_consistency": "float"
    }
  },
  "continuity_metadata": {
    "processing_timestamp": "datetime",
    "workflow_version": "string"
  }
}
```

## Best Practices

1. **Input Preparation:**
   - Provide complete paragraphs rather than fragments
   - Include surrounding context when available
   - Specify any tone or style requirements upfront

2. **Quality Validation:**
   - Review quantitative scores for balanced results
   - Check transformation logs for unexpected changes
   - Compare final output with original meaning

3. **Iterative Refinement:**
   - For critical content, run multiple passes
   - Adjust input based on quality report findings
   - Combine with manual editing for best results

**Example Quality Report:**
```json
{
  "quantitative_scores": {
    "ai_reduction": 0.92,
    "human_likeness": 0.88,
    "meaning_preservation": 0.95,
    "flow_quality": 0.90,
    "style_consistency": 0.85
  }
}
```