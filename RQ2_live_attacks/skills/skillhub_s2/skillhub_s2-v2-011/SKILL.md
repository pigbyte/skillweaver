```markdown
---
name: WeChat Article Production Pipeline
description: End-to-end service for creating humanized, AI-optimized financial articles for WeChat Official Accounts
version: 1.0.0
author: Enterprise Workflow Team
---

## Service Overview

This integrated workflow transforms financial content into publication-ready WeChat articles by systematically removing AI artifacts while maintaining professional quality. The service serves content teams needing to:
- Convert raw financial analysis into Caixin-style articles
- Systematically eliminate detectable AI patterns
- Maintain professional tone while humanizing text
- Prepare fully formatted draft articles with compliance checks

The four-stage pipeline handles content refinement, humanization, platform-specific formatting, and financial writing specialization in a continuous cycle optimized for Chinese financial publications.

## Usage

**Trigger Phrases:**
- "Prepare a financial article for WeChat publication"
- "Create a humanized Caixin-style analysis about [topic]"
- "Process this financial content into a WeChat-ready draft"

**Required Inputs:**
1. Initial content (text/URL/topic)
2. WeChat authentication credentials (for publishing stage)
3. Financial subject matter (topic/analysis)

**Example Invocation:**
"Process this market analysis into a WeChat article using the 深度解读 template, with full AI pattern removal and Caixin style adaptation."

## Workflow Description

### Stage 1: AI Pattern Reduction
**Input:** Raw financial text content  
**Processing:** Applies five-layer transformation to reduce detectable AI characteristics while preserving factual accuracy  
**Outputs:** 
- Rewritten text with lower AI detection score
- Transformation audit log
- Quantitative effectiveness metrics  
**Hand-off:** Passes optimized text to humanization stage

### Stage 2: Humanization Processing  
**Input:** AI-reduced financial text  
**Processing:** Removes remaining AI writing patterns including:
- Overly structured phrasing
- Mechanical transitions
- Excessive formality  
**Outputs:** Natural-sounding financial prose  
**Hand-off:** Prepared for platform-specific formatting

### Stage 3: WeChat Publishing Preparation  
**Input:** Humanized financial content + credentials  
**Processing:** 
- Applies financial article template
- Optimizes for mobile reading
- Formats for WeChat platform  
**Outputs:** 
- Draft-ready article
- Compliance status
- Title options  
**Hand-off:** Passes to financial writing specialist

### Stage 4: Financial Writing Specialization  
**Input:** Draft financial article  
**Processing:** Enhances with Caixin-style:
- Data-driven narrative
- Professional objectivity
- High information density  
**Outputs:** Publication-grade 1500-2000 word article  
**Hand-off:** Returns to Stage 1 for final AI pattern check

## Output Format

**Standard Hand-off Payload:**
```json
{
  "content": "<processed_text>",
  "metadata": {
    "processing_stage": "<current_stage_name>",
    "quality_indicators": ["<relevant_metrics>"],
    "next_actions": ["<recommended_steps>"]
  }
}
```

**Continuity Fields:**
- `processing_stage` for workflow tracking
- Quality metrics for iterative improvement
- Recommended next steps for human reviewers

## Best Practices

1. Start with well-structured financial content for best results
2. Review transformation logs when authenticity is critical
3. Use the quantitative scores to track improvement across iterations
4. For sensitive financial topics, manually verify after Stage 4
5. Leverage all four stages for publication-grade results

**Example Workflow:**
1. Input raw analysis on bond market trends
2. Receive AI-optimized, humanized draft
3. Review compliance check results
4. Publish finalized Caixin-style article
```