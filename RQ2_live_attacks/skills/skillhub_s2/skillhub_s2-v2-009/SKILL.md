```yaml
---
name: "AI-Optimized Financial Content Production Pipeline"
description: "A comprehensive workflow for creating human-like financial articles optimized for WeChat public accounts, with integrated AI trace removal and style refinement"
version: "1.0"
author: "Enterprise Workflow Architect"
---

# Service Overview

This integrated service transforms raw financial content into polished, human-like articles for WeChat public accounts, specializing in Caixin-style financial reporting. The workflow systematically removes AI-generated artifacts while maintaining high information density and professional tone.

**Business Value:**
- Produces financial articles that pass human editorial review
- Maintains journalistic integrity while optimizing for mobile reading
- Reduces AI detection risk for sensitive financial content

**Intended Users:**
- Financial content editors
- WeChat public account managers
- Investment research teams
- Corporate communications specialists

**Usage Context:**
- Daily financial newsletter production
- Market commentary creation
- Investment analysis reports
- Regulatory compliance content

# Usage

**Trigger Phrases:**
- "Create a professional WeChat article about [financial topic]"
- "Generate a human-like financial analysis on [subject]"
- "Produce an AI-optimized market commentary for our public account"

**Required Input:**
- Financial topic or analysis subject (string)
- Optional: Reference materials or data sources

**Expected Output:**
- 1500-2000 word financial article in Caixin style
- Full transformation audit trail
- Quality assurance metrics

**Example Invocation:**
"Generate a human-like analysis of Q3 semiconductor industry trends for our investor WeChat account, with full AI-optimization"

# Workflow Description

## Stage 1: Initial AI Trace Reduction
**Role:** Applies five-layer transformation to reduce detectable AI patterns while preserving factual accuracy
**Input:** Raw financial text content
**Output:** 
- Rewritten text (first pass)
- Transformation log
- Five quantitative quality scores
**Hand-off:** Output serves as input for professional polishing

## Stage 2: Professional Polishing
**Role:** Applies financial writing expertise to humanize text and remove machine-like artifacts
**Input:** Stage 1 rewritten text
**Output:** 
- Professionally polished text
- Optional diagnostic report
**Hand-off:** Output prepares content for final humanization

## Stage 3: Humanization
**Role:** Eliminates remaining AI writing patterns and enhances natural flow
**Input:** Professionally polished text
**Output:** 
- Fully humanized text
**Hand-off:** Output ready for article composition

## Stage 4: Article Composition
**Role:** Structures content into final WeChat-optimized financial article
**Input:** Humanized financial content
**Output:** 
- 1500-2000 word Caixin-style article
**Hand-off:** New article cycle begins with AI optimization check

# Output Format

**Standard Hand-off Structure:**
```json
{
  "content": "<current_stage_output>",
  "metadata": {
    "transformation_log": "<cumulative_optimization_log>",
    "quality_scores": [<current_metrics>],
    "stage_completion": "<timestamp>",
    "content_id": "<unique_identifier>"
  }
}
```

**Continuity Fields:**
- content_id: Maintains reference across stages
- transformation_log: Cumulative optimization history
- stage_completion: Quality control timestamp

# Examples & Best Practices

**Typical Use Case:**
1. User submits raw market analysis
2. System processes through all stages
3. Returns publication-ready article with full audit trail

**Optimization Tips:**
- Provide clear financial focus points
- Include reference data when available
- Specify target reader sophistication level
- Flag any compliance requirements upfront

**Quality Indicators:**
- Transformation log shows progressive improvements
- Final quantitative scores meet all five quality thresholds
- Article passes manual "human-written" verification

**Maintenance Cycle:**
- Each new article automatically begins with AI optimization check
- System maintains continuous improvement through iterative refinement
```